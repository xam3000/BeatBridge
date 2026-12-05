"""Read the frozen Run03 package and report eight-count positions at the handover."""

from collections import Counter
from functools import lru_cache
import hashlib
import json
from pathlib import Path

import soundfile as sf


RUN = Path("output/review_jp_20261118/p11_hoerversuch/run03")
PACKAGE = Path("output/institut_hoertest/run03_rotation")
RECEIPT = Path("docs/masterarbeit/review_jp_20261118/p11/run03_rotation_verified.json")
SELECTORS = ("ssl", "rule", "random")
CONDITIONS = {"E", "D", "anchor"}


def read(path):
    return json.loads(path.read_bytes())


def sha(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


@lru_cache
def track_grid(path, track_hash, analysis_id, grid_hash):
    assert sha(Path(path)) == track_hash
    rate = sf.info(path).samplerate
    cache = read(RUN / "cache/analysis/v2" / track_hash / analysis_id / "analysis.json")
    assert cache["source_audio"]["sha256"] == track_hash and cache["analysis_id"] == analysis_id
    frames = cache["result"]["beat_frames"]
    assert hashlib.sha256(json.dumps(frames, separators=(",", ":")).encode()).hexdigest() == grid_hash
    downbeats = [i for i, (_, count, _) in enumerate(frames) if count == 1]

    # Matched beats keep their native indices. Unmatched aufTAKT beats have only times.
    diagnostics = cache["diagnostics"]
    full = [(sample / rate, i, count, meter) for i, (sample, count, meter) in enumerate(frames)]
    full.extend((m["time_seconds"], -1, m["count_in_bar"], m["beats_in_bar"])
                for m in diagnostics["missing_beats"]["auftakt"])
    full.sort()
    assert len(full) == diagnostics["merge"]["sequence_counts"]["auftakt"]
    for left, right in zip(full, full[1:]):
        assert left[0] < right[0] and right[2] == left[2] % left[3] + 1
    origin = next(j for j, (_, _, count, _) in enumerate(full) if count == 1)
    phase_index = {i: j - origin for j, (_, i, _, _) in enumerate(full) if i >= 0}
    return frames, rate, downbeats, phase_index


def positions(candidate, role, geometry):
    track, grid, cut = (candidate[role + suffix] for suffix in ("_track", "_grid", "_cutpoint"))
    assert not grid["fallback_used"] and grid["grid_source"] == "auftakt_matched_to_librosa_partial_v2"
    frames, rate, downbeats, phase = track_grid(track["path"], track["sha256"], grid["analysis_id"],
                                               grid["beat_grid_sha256"])
    cue = cut["beat_index"]
    assert downbeats[cut["bar_index"]] == cue and cut["count_in_bar"] == 1 and cut["beats_in_bar"] == 4
    ratio = geometry["sample_rate"] / rate
    assert round(frames[cue][0] * ratio) == cut["sample"]
    first = cue if role == "source" else cue - 16
    end = first + 16
    scale = 1.0 if role == "source" else geometry["target_sample_scale"]
    window = frames[first:end + 1]
    assert [f[1:] for f in window] == [[i % 4 + 1, 4] for i in range(17)]
    assert [round(round(f[0] * ratio) * scale) for f in window] == geometry[role + "_beats"]
    assert phase[end] - phase[first] == 16 and downbeats.index(end) - downbeats.index(first) == 4
    bar = downbeats.index(end)
    return bar, 1 + 4 * (bar % 2), 1 + phase[end] % 8


def main():
    receipt = read(RECEIPT)
    keyfile = PACKAGE / "study_key.json"
    assert sha(keyfile) == receipt["study_key_sha256"]
    panels = read(keyfile)["panels"]
    assert set(panels) == {p["pair"] for p in receipt["source_pairs"]} and len(panels) == 7
    index_counts, pulse_counts = Counter(), Counter()
    media = set()
    print("pair selector  bars_at_handover(A/B, zero-based)  Run03(A/B)  pulses(A/B)  "
          "last_A_to_first_B(Run03)  last_A_to_first_B(pulses)  max_offset_ms  span_error_ms")
    for pair, assets in sorted(panels.items()):
        folder = RUN / pair
        protocol_file = folder / "stimuli/protocol.json"
        protocol = read(protocol_file)
        panel = read(folder / "panel.json")
        assert panel == protocol["panel"] and sha(folder / "panel.json") == protocol["panel_sha256"]
        assert panel["revision"] == "cue_grid_regression_v3" and panel["split"] == "final"
        assert sha(folder / "selection.json") == panel["pair_manifest_sha256"]
        selected = read(folder / "selection.json")
        candidates = {c["candidate_id"]: c for c in selected["candidate_generation"]["candidates"]}
        assert selected["selectors"] == panel["selectors"] and len(set(panel["selectors"].values())) == 3
        renders = read(folder / "stimuli/results.json")
        delivered = {(a["selector"], a["condition"]): a for a in assets}
        assert len(renders) == len(delivered) == len(assets) == 9
        for selector in SELECTORS:
            rows = [r for r in renders if r["selector"] == selector]
            assert {r["condition"] for r in rows} == CONDITIONS
            geometry = rows[0]["geometry"]
            candidate = candidates[panel["selectors"][selector]]
            assert candidate["transition_length_beats"] == 16 and candidate["transition_length_bars"] == 4
            for row in rows:
                asset = delivered[selector, row["condition"]]
                assert row["candidate_id"] == candidate["candidate_id"] and row["geometry"] == geometry
                assert row["protocol_sha256"] == sha(protocol_file)
                assert sha(PACKAGE / asset["path"]) == asset["sha256"] == row["wav_sha256"]
                media.add(asset["sha256"])
                assert row["bridge_samples"] == geometry["source_grid_end_sample"] - geometry["source_cut_sample"]
            assert geometry["source_beats"][-1] == geometry["source_grid_end_sample"]
            assert geometry["target_beats"][-1] == geometry["target_cut_sample"]
            a, b = (positions(candidate, role, geometry) for role in ("source", "target"))
            index_counts[a[1], b[1]] += 1
            pulse_counts[a[2], b[2]] += 1
            timing = geometry["tempo_alignment"]
            start_deviation = (geometry["target_cut_sample"] - geometry["transition_samples"]
                               - geometry["target_grid_start_sample"])
            assert abs(1000 * abs(start_deviation) / geometry["sample_rate"] - timing["span_error_ms"]) < 0.05
            print(pair, selector, f"{a[0]}/{b[0]}", f"{a[1]}/{b[1]}", f"{a[2]}/{b[2]}",
                  f"{(a[1] - 2) % 8 + 1}/{b[1]}", f"{(a[2] - 2) % 8 + 1}/{b[2]}",
                  round(timing["beat_offset_ms"], 3), round(timing["span_error_ms"], 3))
    assert len(media) == receipt["masters"] == 63
    print("Run03 boundary pairs:", sorted(index_counts.items()))
    print("Continuous pulse boundary pairs:", sorted(pulse_counts.items()))


if __name__ == "__main__":
    main()

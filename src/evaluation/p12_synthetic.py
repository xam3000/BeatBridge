"""Generate deterministic, artificial P11 export fixtures without reading any study data."""

import json

from hoertest.procedure import PROTOCOL, WINDOW_FILE, WINDOW_VERSION, assigned_windows
from hoertest.session import (CURRENT_ROTATING, RATING_PROTOCOL, SELECTORS, WEB_VERSION,
                             digest, file_sha256, layout, public_layout, web_protocol)
from src.evaluation.p11_session import neutral_check


def write_json(path, value):
    with path.open("x", encoding="utf-8", newline="\n") as stream:
        json.dump(value, stream, indent=2, ensure_ascii=False, allow_nan=False)
        stream.write("\n")


def generate(root, *, split="development", pair_ids=None):
    """Seven fictitious pairs, three on-time submissions, one late, one incomplete."""
    root.mkdir()
    originals = root / "originale"
    originals.mkdir()
    pairs = list(pair_ids) if pair_ids is not None else [f"SYN-P{i+1:02}" for i in range(7)]
    key = dict(version=WEB_VERSION, split=split, synthetic=True, material=CURRENT_ROTATING,
               seed="P12-SYNTHETISCH", protocol_sha256=digest("P12-SYNTHETISCH"),
               panels={}, groups={}, practice=[])
    key["procedure_sha256"] = file_sha256(web_protocol(key))
    for i, pair in enumerate(pairs):
        key["groups"][pair] = [pair + "-A", pair + "-B"]
        panel = []
        for j, selector in enumerate(SELECTORS):
            for condition in ("E", "D", "anchor"):
                asset = dict(selector=selector, condition=condition, frames=44100,
                             sha256=digest([pair, selector, condition]))
                if condition != "anchor":
                    asset["metrics"] = dict(proxy=float(j) - int(condition == "D"),
                                            rule=-j, ssl=(1, 0, 2)[j], render=0 if i == 0 else j)
                panel.append(asset)
        key["panels"][pair] = panel
    key["practice"] = [dict(sha256=digest(["SYN-practice", j]), frames=44100) for j in range(2)]
    write_json(root / "study_key.json", key)
    assets = [a for panel in key["panels"].values() for a in panel]
    clips = {a["sha256"]: dict(frames=44100, window_frames=[4410, 35280]) for a in assets}
    for asset in key["practice"]:
        clips[asset["sha256"]] = dict(frames=44100, window_frames=[0, 44100])
    windows = dict(version=WINDOW_VERSION, study_key_digest=digest(key), practice="complete",
                   sample_rate=44100, context_seconds=2, clips=clips)
    write_json(originals / WINDOW_FILE, windows)
    window_sha = file_sha256(originals / WINDOW_FILE)
    records, hashes = [], {}
    for seat in range(4):
        sid = f"SYN-S{seat+1}"
        stamp = f"2000-01-01T{10+seat:02}:00:00+00:00"
        mapping = layout(key, seat, sid)
        ratings = {}
        for code, a in mapping.items():
            value = 2
            if "pair" in a and a["condition"] != "anchor":
                index = pairs.index(a["pair"]) + 1
                value = 3 + (index + seat) % 2 + {"ssl":1, "rule":0, "random":-1}[a["selector"]]
                if a["condition"] == "D":
                    value += 1 if index % 3 else -1
                if seat == 1 and a["selector"] == "ssl":
                    value += 1 if index % 2 else -1
            ratings[code] = value
        # Two independent omissions exercise the separate anchor / factorial denominators.
        if seat == 1:
            for pair, condition in ((pairs[0], "anchor"), (pairs[1], "E")):
                code = next(c for c, a in mapping.items() if a.get("pair") == pair and a["condition"] == condition)
                del ratings[code]
        profile = dict(music_practice="lt1", dj_practice="none_or_rare", edm_listening="weekly",
                       hearing="keine Angabe", setting=("Institut", "anderer Hörplatz")[seat % 2])
        state = dict(split=key["split"], procedure_sha256=key["procedure_sha256"],
                     protocol_sha256=key["protocol_sha256"], finished=stamp, ratings=ratings,
                     plays=dict.fromkeys(mapping, 1), heard=list(mapping), rating_scale=[1, 7],
                     rating_protocol_sha256=file_sha256(RATING_PROTOCOL), profile_version=2, profile=profile,
                     profile_protocol_sha256=file_sha256(PROTOCOL), playback_mode="window",
                     playback_protocol_sha256=file_sha256(PROTOCOL), listening_windows=assigned_windows(windows, mapping),
                     window_manifest_sha256=window_sha, listened={c:[[0., 1.]] for c in mapping})
        events = [dict(kind="rating", time=stamp, code=c, page=int(c[:2]), previous=None, value=v)
                  for c,v in ratings.items()]
        events.append(dict(kind="next", page=7, time=stamp))
        record = dict(version=WEB_VERSION, sid=sid, person=sid, ordinal=seat, state=state,
                      key_hash=digest(mapping), pages=public_layout(mapping), events=events)
        records.append(record)
        path = originals / (sid + ".json")
        write_json(path, record)
        hashes[path.name] = file_sha256(path)
    write_json(originals / "neutral_check.json", neutral_check(records))
    write_json(originals / "receipt.json", dict(
        created="2000-01-01T14:00:00+00:00", deadline="2000-01-01T12:00:00+00:00",
        files=hashes, incomplete=[dict(sid="SYN-S5", person="SYN-S5")], window_manifest_sha256=window_sha,
        neutral_check_sha256=file_sha256(originals / "neutral_check.json"),
        study_key_sha256=file_sha256(root / "study_key.json")))

"""Decode sealed P11 v2 originals and summarize the seven independent track pairs."""

import argparse
from collections import Counter, defaultdict
import json
from pathlib import Path

import numpy as np
from scipy.stats import rankdata

from src.evaluation.p11_session import FINAL_PAIRS, SELECTORS, VERSION, aware_time, digest, layout, neutral_check, public_layout, read
from hoertest.session import (LISTENING_SETTINGS, RATING_PROTOCOL, RATING_SCALE, WEB_VERSION,
                             playback_complete, playback_mode, rating_scale, valid_rating, web_protocol)
from hoertest.procedure import (PROTOCOL as WINDOW_PROTOCOL, WINDOW_FILE, PROFILE_VERSION,
                               questions, valid_profile, validate_windows, verify_record_windows)
from src.features.p07_mert import file_sha256
from src.evaluation.recording_groups import recording_components


CELLS = tuple((s, c) for s in SELECTORS for c in ("E", "D"))
NAMES = ("ssl_minus_rule", "top_minus_random", "direct_minus_equal", "absolute_where_minus_how")
# The original −5-point H3 margin spans 5% of the scale, or 0.3 of the six steps from 1 to 7.
H3_REFERENCE_POINTS = -0.3
BOOTSTRAP_SEED = 20261121
BOOTSTRAP_DRAWS = 10000
METRICS = ("proxy", "rule", "render", "ssl")


def effects(values):
    """Last dimension is (ssl/E, ssl/D, rule/E, rule/D, random/E, random/D)."""
    ssl, rule, random = (values[..., i:i+2].mean(-1) for i in (0, 2, 4))
    where = (ssl + rule)/2 - random
    how = (values[..., 1::2] - values[..., ::2]).mean(-1)
    return np.stack((ssl-rule, where, how, np.abs(where)-np.abs(how)), axis=-1)


def numbers(values):
    return dict(zip(NAMES, map(float, values), strict=True))


def read_neutral(originals):
    receipt = read(originals / "receipt.json")
    expected_names = set(receipt["files"]) | {"receipt.json", "neutral_check.json"}
    if receipt.get("window_manifest_sha256"):
        expected_names.add(WINDOW_FILE)
    if {p.name for p in originals.glob("*.json")} != expected_names:
        raise ValueError("Sealed JSON inventory differs from the receipt")
    records = []
    for name, claimed in receipt["files"].items():
        path = originals / name
        if path.name != name or file_sha256(path) != claimed:
            raise ValueError("Sealed original checksum differs")
        record = read(path)
        if record["version"] not in (VERSION, WEB_VERSION) or name != record["sid"] + ".json" or not record["state"]["finished"]:
            raise ValueError("Invalid or unfinished original")
        records.append(record)
    audit = originals / "neutral_check.json"
    if file_sha256(audit) != receipt["neutral_check_sha256"] or read(audit) != neutral_check(records):
        raise ValueError("Blind validation report differs from the sealed originals")
    if any(r["state"].get("playback_mode") == "window" for r in records):
        path = originals / WINDOW_FILE
        expected = receipt.get("window_manifest_sha256")
        if not path.is_file() or file_sha256(path) != expected:
            raise ValueError("Sealed listening-window index differs")
        verify_record_windows(records, read(path), expected)
    return records, receipt["incomplete"]


def decode(records, key):
    data, anchors, excluded = {}, [], []
    rating_protocols = {file_sha256(RATING_PROTOCOL), file_sha256(RATING_PROTOCOL.with_name("BEWERTUNG_20261125_V1.md"))}
    people = Counter(r["person"] for r in records)
    ordinals = Counter(r["ordinal"] for r in records)
    for r in records:
        person, state = r["person"], r["state"]
        bounds = rating_scale(state)
        playback_mode(state)
        if state.get("profile_version", 1) == PROFILE_VERSION and (
                state.get("profile_protocol_sha256") != file_sha256(WINDOW_PROTOCOL)
                or not valid_profile(state.get("profile"), PROFILE_VERSION, r["version"] == WEB_VERSION)):
            raise ValueError("Experience questionnaire differs from the saved session")
        if bounds == RATING_SCALE and state.get("rating_protocol_sha256") not in rating_protocols:
            raise ValueError("Rating procedure differs from the saved session")
        if people[person] != 1 or ordinals[r["ordinal"]] != 1:
            excluded.append(dict(person=person, reason="duplicate participant or seat"))
            continue
        mapping = layout(key, r["ordinal"], r["sid"])
        if r["version"] != key["version"] or state.get("procedure_sha256") != key.get("procedure_sha256"):
            raise ValueError("Listening procedure differs from the saved session")
        if (state["split"] != key["split"] or state["protocol_sha256"] != key["protocol_sha256"]
                or r["key_hash"] != digest(mapping) or public_layout(mapping) != r["pages"]):
            raise ValueError("Wrong assignment, protocol, split or clip SHA for sealed session")
        for page in r["pages"][1:]:
            cells, anchor = {}, None
            missing = []
            pair = mapping[page[0]["code"]]["pair"]
            for clip in page:
                code = clip["code"]
                a = mapping[code]
                value = state["ratings"].get(code)
                problems = []
                if value is None:
                    problems.append("missing rating")
                elif not valid_rating(value, bounds):
                    problems.append("invalid rating")
                played = playback_complete(state, code)
                if not played:
                    problems.append("incomplete playback")
                if problems:
                    missing.append(dict(code=code, selector=a["selector"], condition=a["condition"],
                                        playback_complete=played, problems=problems))
                    continue
                if bounds == (0, 100):
                    value = 1 + 6 * value / 100
                if a["condition"] == "anchor":
                    anchor = dict(person=person, pair=pair, selector=a["selector"], score=value)
                else:
                    cells[a["selector"], a["condition"]] = value
            if anchor is None:
                excluded.append(dict(person=person, pair=pair, reason="missing anchor",
                                     cells=[c for c in missing if c["condition"] == "anchor"]))
            else:
                anchors.append(anchor)
            if cells.keys() != set(CELLS):
                excluded.append(dict(person=person, pair=pair, reason="incomplete factorial panel",
                                     cells=[c for c in missing if c["condition"] != "anchor"]))
                continue
            data[person,pair] = [cells[c] for c in CELLS]
    return data, anchors, excluded


def pair_means(data):
    pairs = sorted({pair for _,pair in data})
    return pairs, np.asarray([np.mean([row for (_,p),row in data.items() if p == pair], axis=0)
                              for pair in pairs])


def by_listening_setting(records, data, components):
    result = {}
    for setting in LISTENING_SETTINGS:
        participants = [r["person"] for r in records if r["state"]["profile"]["setting"] == setting]
        members = set(participants)
        panels = {(p, pair): scores for (p, pair), scores in data.items() if p in members}
        pairs, means = pair_means(panels)
        result[setting] = dict(
            completed_sessions=len(participants),
            sessions_with_valid_panels=len({p for p, _ in panels}),
            valid_panels=len(panels),
            independent_pairs=sum(bool(set(component).intersection(pairs)) for component in components),
            valid_pairs=len(pairs),
            pairs=[dict(pair=pair, sessions=sum(k == pair for _, k in panels), effects=numbers(effects(row)))
                   for pair, row in zip(pairs, means, strict=True)],
            pair_weighted_effects=numbers(effects(means.mean(0))) if pairs else None,
        )
    return result


def profile_summary(records):
    result = {}
    for record in records:
        version = record["state"].get("profile_version", 1)
        group = result.setdefault(str(version), dict(participants=0, questions=questions(version, record["version"] == WEB_VERSION), counts={}))
        group["participants"] += 1
        for field, value in record["state"]["profile"].items():
            counts = group["counts"].setdefault(field, {})
            counts[value] = counts.get(value, 0) + 1
    return result


def correlation(left, right):
    if any(v is None or not np.isfinite(v) for v in right):
        return None
    a, b = np.asarray(left), np.asarray(right)
    if np.ptp(a) == 0 or np.ptp(b) == 0:
        return None
    return float(np.corrcoef(rankdata(a), rankdata(b))[0, 1])


def anchor_report(pairs, anchors, exclusions):
    result = {}
    for pair in sorted(pairs):
        values = [a for a in anchors if a["pair"] == pair]
        by_selector = {}
        for selector in SELECTORS:
            ratings = [a["score"] for a in values if a["selector"] == selector]
            missing = [c for e in exclusions if e.get("pair") == pair and e["reason"] == "missing anchor"
                       for c in e["cells"] if c["selector"] == selector]
            by_selector[selector] = dict(n=len(ratings), mean=float(np.mean(ratings)) if ratings else None,
                                         assigned=len(ratings) + len(missing), missing=len(missing),
                                         heard=len(ratings) + sum(c["playback_complete"] for c in missing))
        result[pair] = dict(scores=values, n=len(values),
                            mean=float(np.mean([a["score"] for a in values])) if values else None,
                            by_selector=by_selector)
    return result


def group_report(panels, groups):
    pairs = sorted(panels)
    if groups is None:  # Older development fixtures contain no recording IDs.
        return dict(components=[[p] for p in pairs], recordings=None, max_reuse=None)
    if set(groups) != set(pairs) or any(len(groups[p]) != 2 for p in pairs):
        raise ValueError("Missing or invalid recording-group assignment")
    edges = [groups[p] for p in pairs]
    usage = Counter(g for edge in edges for g in set(edge))
    members = recording_components(edges, {g: g for g in usage})
    return dict(components=[[pairs[i] for i in component] for component in members],
                recordings=len(usage), max_reuse=max(usage.values(), default=0))


def bootstrap_means(by_pair, components):
    """Keep all valid edges of a sampled component, weighting each edge equally."""
    blocks = [[by_pair[p] for p in component if p in by_pair] for component in components]
    blocks = [block for block in blocks if block]
    n = len(blocks)
    if n < 2:
        return n, None
    draws = np.random.default_rng(BOOTSTRAP_SEED).integers(n, size=(BOOTSTRAP_DRAWS, n))
    sums = np.array([np.sum(block, axis=0) for block in blocks])[draws].sum(axis=1)
    sizes = np.array([len(block) for block in blocks])[draws].sum(axis=1)
    return n, sums / (sizes[:, None] if sums.ndim == 2 else sizes)


def analyse(originals, key_path, expected_split, *, excluded_sessions=None):
    records, incomplete = read_neutral(originals)
    receipt = read(originals / "receipt.json")
    completed_total = len(records)
    excluded_sessions = excluded_sessions or {}
    all_sessions = {r["sid"]: r["person"] for r in [*records, *incomplete]}
    if set(excluded_sessions) - all_sessions.keys():
        raise ValueError("Blind exclusions must identify registered session IDs")
    late = []
    if "deadline" in receipt:
        cutoff = aware_time(receipt["deadline"])
        on_time = []
        for record in records:
            finished = record["state"]["finished"]
            if aware_time(finished) <= cutoff:
                on_time.append(record)
            else:
                late.append(dict(sid=record["sid"], finished=finished, reason="after submission deadline"))
        records = on_time
    eligible = [r for r in records if r["sid"] not in excluded_sessions]
    key = read(key_path)
    if receipt.get("window_manifest_sha256"):
        validate_windows(read(originals / WINDOW_FILE), key, digest(key))
    if key["split"] != expected_split or key["version"] not in (VERSION, WEB_VERSION):
        raise ValueError("Study split or application version differs")
    if key["version"] == WEB_VERSION and key.get("procedure_sha256") != file_sha256(web_protocol(key)):
        raise ValueError("Institute study protocol differs")
    sealed_key = receipt.get("study_key_sha256")
    if (sealed_key or key["version"] == WEB_VERSION) and sealed_key != file_sha256(key_path):
        raise ValueError("Institute study key differs from the sealed originals")
    if expected_split == "final":
        groups = key["groups"]
        if (set(key["panels"]) != FINAL_PAIRS or groups.keys() != FINAL_PAIRS
                or any(len(g) != 2 for g in groups.values())
                or len({g for pair in groups.values() for g in pair}) != 14):
            raise ValueError("Final analysis requires seven pairs and fourteen disjoint recording groups")
    graph = group_report(key["panels"], key.get("groups"))
    data, anchors, excluded = decode(eligible, key)
    excluded.extend(dict(sid=sid, person=all_sessions[sid], reason=reason)
                    for sid, reason in sorted(excluded_sessions.items()))
    on_time_count = len(records)
    records = eligible
    counts = Counter(r["person"] for r in records)
    profiles = {r["person"]:r["state"]["profile"] for r in records if counts[r["person"]]==1}
    input_scales = Counter("-".join(map(str, rating_scale(r["state"]))) for r in records)
    procedures = Counter((playback_mode(r["state"]), r["state"].get("profile_version", 1),
                          tuple(rating_scale(r["state"])), r["state"].get("rating_protocol_sha256")) for r in records)
    base = dict(version=key["version"], split=expected_split, analysis="descriptive", profiles=profiles,
                profile_summary=profile_summary(records),
                sessions_by_procedure=[dict(playback_mode=mode, profile_version=profile,
                                           rating_scale=list(scale), rating_protocol_sha256=protocol, sessions=n)
                                       for (mode, profile, scale, protocol), n in procedures.items()],
                procedure_warning="Unterschiedliche Versuchsfassungen: gemeinsame Kontraste nicht als einheitliche Erhebung interpretieren."
                                  if len(procedures) > 1 else None,
                sessions_by_rating_scale=dict(input_scales), analysis_scale=list(RATING_SCALE),
                completed_sessions=on_time_count, eligible_sessions=len(eligible), incomplete_sessions=incomplete,
                available_panels=on_time_count * len(key["panels"]), valid_panels=len(data),
                group_graph=graph, bootstrap=dict(seed=BOOTSTRAP_SEED, draws=BOOTSTRAP_DRAWS),
                exclusions=excluded, anchors=anchor_report(key["panels"], anchors, excluded),
                raw_receipt_sha256=file_sha256(originals / "receipt.json"))
    if "deadline" in receipt:
        base.update(deadline=receipt["deadline"], late_submissions=late, all_submitted_sessions=completed_total)
    if key["version"] == WEB_VERSION:
        positions = {pair: [0] * len(key["panels"]) for pair in key["panels"]}
        for record in records:
            mapping = layout(key, record["ordinal"], record["sid"])
            for position, page in enumerate(record["pages"][1:]):
                positions[mapping[page[0]["code"]]["pair"]][position] += 1
        base.update(material=key.get("material", "v2"), started_sessions=completed_total + len(incomplete), completed_pair_positions=positions,
                    procedure_sha256=key["procedure_sha256"],
                    by_listening_setting=by_listening_setting(records, data, graph["components"]))
    if not data:
        return dict(**base, independent_pairs=0, valid_pairs=0, people=0, pair_weighted_effects=None, pairs=[],
                    descriptive_95={}, leave_one_person_out={}, omitted_denominators={},
                    secondary_spearman={}, person_panels=[])
    pairs, means = pair_means(data)
    people = sorted({person for person,_ in data})
    contrasts = effects(means.mean(0))
    n, sampled = bootstrap_means(dict(zip(pairs, means)), graph["components"])
    intervals = {}
    if sampled is not None:
        intervals = dict(zip(NAMES, np.percentile(effects(sampled), [2.5,97.5], axis=0).T.tolist()))
    per_pair = []
    secondary = defaultdict(dict)
    for pair, values in zip(pairs, means):
        cells = {f"{s}_{c}":float(v) for (s,c),v in zip(CELLS,values,strict=True)}
        scores = {(a["selector"],a["condition"]):a.get("metrics") for a in key["panels"][pair]}
        for name in METRICS:
            secondary[name][pair] = correlation(values, [(scores[c] or {}).get(name) for c in CELLS])
        per_pair.append(dict(pair=pair, people=sum(p==pair for _,p in data), cells=cells,
                             effects=numbers(effects(values))))
    rho = {}
    for metric, by_pair in secondary.items():
        valid = {p:v for p,v in by_pair.items() if v is not None}
        groups, sampled = bootstrap_means(valid, graph["components"])
        bounds = np.percentile(sampled, [2.5, 97.5]).tolist() if sampled is not None else None
        rho[metric] = dict(pairs=by_pair, valid=len(valid), components=groups,
                           mean=float(np.mean(list(valid.values()))) if valid else None,
                           descriptive_interval=bounds)
    omitted, denominators = {}, {}
    if len(people) > 1:
        for person in people:
            remaining_data = {k:v for k,v in data.items() if k[0] != person}
            kept, remaining = pair_means(remaining_data)
            denominators[person] = dict(pairs=len(kept), panels=len(remaining_data))
            omitted[person] = numbers(effects(remaining.mean(0)))
    return dict(**base,
                recording_groups={pair:key["groups"][pair] for pair in pairs} if expected_split == "final" else None,
                independent_pairs=n, valid_pairs=len(pairs), people=len(people),
                cell_order=[list(c) for c in CELLS], pairs=per_pair,
                person_panels=[dict(person=p,pair=k,cells=row,effects=numbers(effects(np.array(row))))
                               for (p,k),row in sorted(data.items())],
                pair_weighted_effects=numbers(contrasts), descriptive_95=intervals,
                h3_reference_points=H3_REFERENCE_POINTS, h3_distance_points=float(contrasts[2] - H3_REFERENCE_POINTS),
                pair_effect_range=dict(zip(NAMES,np.stack((effects(means).min(0),effects(means).max(0)),axis=1).tolist())),
                leave_one_person_out=omitted, omitted_denominators=denominators, secondary_spearman=rho)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("originals", type=Path)
    parser.add_argument("key", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--split", choices=("final", "development"), required=True)
    parser.add_argument("--technical-replay", action="store_true", help="Explicit pilot or technical replay on final stimuli")
    args = parser.parse_args()
    if args.split == "final" and not args.technical_replay:
        from src.evaluation.p11_session import RUN02_DOCS
        if file_sha256(args.key) == read(RUN02_DOCS / "run03_rotation_verified.json")["study_key_sha256"]:
            parser.error("Use p12_report main for the closed Run03 cohort, or --technical-replay for the separate pilot")
    result = analyse(args.originals, args.key, args.split)
    with args.output.open("x", encoding="utf-8") as stream:
        json.dump(result, stream, indent=2, ensure_ascii=False, allow_nan=False)

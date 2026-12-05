import csv
import json
import sys

import numpy as np
import pytest

from hoertest.session import file_sha256, read
from src.evaluation import p12_report as report
from src.evaluation.p11_session import FINAL_PAIRS
from src.evaluation.p12_descriptive import analyse, bootstrap_means, effects, group_report
from src.evaluation.p12_synthetic import generate


@pytest.fixture
def inputs(tmp_path):
    root = tmp_path / "synthetic"
    generate(root)
    return root / "originale", root / "study_key.json"


def overwrite(path, obj):
    path.write_text(json.dumps(obj), encoding="utf-8")


def test_synthetic_contrasts_denominators_and_native_units(inputs):
    originals, key = inputs
    before = {p.name:file_sha256(p) for p in originals.iterdir()}
    report.check_history(originals)
    r = analyse(originals, key, "development")
    assert (r["started_sessions"], r["all_submitted_sessions"], r["completed_sessions"]) == (5, 4, 3)
    assert (r["available_panels"], r["valid_panels"], r["independent_pairs"]) == (21, 20, 7)
    assert r["pair_weighted_effects"] == pytest.approx(dict(
        ssl_minus_rule=23/21, top_minus_random=65/42, direct_minus_equal=3/7,
        absolute_where_minus_how=47/42))
    assert r["leave_one_person_out"]["SYN-S2"]["ssl_minus_rule"] == pytest.approx(1)
    assert sum(a["n"] for a in r["anchors"].values()) == 20
    anchors = [s for a in r["anchors"].values() for s in a["by_selector"].values()]
    assert sum(s["assigned"] for s in anchors) == sum(s["heard"] for s in anchors) == 21
    assert r["h3_distance_points"] == pytest.approx(3/7 + .3)
    assert [r["secondary_spearman"][m]["valid"] for m in report.METRICS] == [7, 7, 6, 7]
    assert r["secondary_spearman"]["rule"]["mean"] > 0 > r["secondary_spearman"]["ssl"]["mean"]
    assert r["secondary_spearman"]["render"]["pairs"]["SYN-P01"] is None
    assert {p.name:file_sha256(p) for p in originals.iterdir()} == before


def test_connected_components_and_nonlinear_interval():
    groups = {"A":["a", "b"], "B":["c", "a"], "C":["d", "c"], "D":["e", "f"]}
    graph = group_report(groups, groups)
    assert graph == dict(components=[["A", "B", "C"], ["D"]], recordings=6, max_reuse=2)
    # B is absent from the valid metric. A and C still belong to its component.
    by_pair = {"A": np.array([4, 4, 3, 3, 1, 1]), "C": np.array([4, 4, 3, 3, 1, 1]),
               "D": np.array([1, 1, 2, 2, 6, 6])}
    n, sampled = bootstrap_means(by_pair, graph["components"])
    assert n == 2
    balanced = (2 * by_pair["A"] + by_pair["D"]) / 3
    expected = {tuple(row) for row in (by_pair["A"], by_pair["D"], balanced)}
    assert {tuple(row) for row in sampled} == expected
    assert effects(balanced)[3] == pytest.approx(1/6)
    assert np.percentile(effects(sampled)[:, 3], [2.5, 97.5]) == pytest.approx([1/6, 4.5])
    assert bootstrap_means({"A":1, "C":2}, graph["components"]) == (1, None)


def test_neutral_release_before_key_and_pilot_accounting(inputs, tmp_path, monkeypatch):
    originals, key = inputs
    receipt = read(originals / "receipt.json")
    closeout = tmp_path / "closeout.json"
    release = dict(cohort="run03_main", deadline_source="synthetic test document", deadline=receipt["deadline"],
                   closed_at=receipt["deadline"], receipt_sha256=file_sha256(originals / "receipt.json"),
                   excluded_sessions={"SYN-S2":"pilot", "SYN-S4":"technical test", "SYN-S5":"previous exposure"})
    overwrite(closeout, dict(release, closed_at="2099-01-01T10:00:00+00:00"))
    with pytest.raises(ValueError, match="before sealing"):
        report.verify_closeout(originals, tmp_path / "unopened.json", closeout)
    overwrite(closeout, release)
    with pytest.raises(ValueError, match="rotating Run03"):
        report.verify_closeout(originals, key, closeout)
    # A test-only reference fingerprint permits exercising the positive closeout branch.
    monkeypatch.setattr(report, "RUN02_DOCS", tmp_path)
    overwrite(tmp_path / "run03_rotation_verified.json", {"study_key_sha256":file_sha256(key)})
    excluded, _ = report.verify_closeout(originals, key, closeout)
    r = analyse(originals, key, "development", excluded_sessions=excluded)
    assert (r["completed_sessions"], r["eligible_sessions"], r["valid_panels"]) == (3, 2, 14)
    assert {e["sid"]:e["reason"] for e in r["exclusions"]} == excluded
    single = analyse(originals, key, "development", excluded_sessions=dict(excluded, **{"SYN-S1":"pilot"}))
    assert single["people"] == 1 and single["leave_one_person_out"] == {}
    none = analyse(originals, key, "development", excluded_sessions={p:"pilot" for p in ("SYN-S1", "SYN-S2", "SYN-S3")})
    assert none["people"] == 0 and none["pair_weighted_effects"] is None
    report.export_tables(tmp_path, none, report.SYNTHETIC, [])
    assert "kein auswertbares" in (tmp_path / "BERICHT.md").read_text(encoding="utf-8")


def test_reporting_rejects_extra_originals_and_divergent_events(inputs):
    originals, _ = inputs
    extra = originals / "undeclared.json"
    overwrite(extra, {})
    with pytest.raises(ValueError, match="inventory"):
        report.check_history(originals)
    extra.unlink()
    path = originals / "SYN-S1.json"
    raw = read(path)
    raw["events"][0]["value"] = -1
    overwrite(path, raw)
    receipt = read(originals / "receipt.json")
    receipt["files"][path.name] = file_sha256(path)
    overwrite(originals / "receipt.json", receipt)
    with pytest.raises(ValueError, match="Blind state"):
        report.check_history(originals)


def test_cli_labels_all_outputs_and_preserves_existing_run(tmp_path, monkeypatch):
    root = tmp_path / "run"
    monkeypatch.setattr(sys, "argv", ["p12_report", "synthetic", str(root)])
    report.main()
    for path in root.glob("*.csv"):
        with path.open(encoding="utf-8-sig", newline="") as stream:
            assert all(row["Datenbasis"] == report.SYNTHETIC for row in csv.DictReader(stream))
    assert len(list(root.glob("*.png"))) == 2
    assert read(root / "auswertung.json")["datenbasis"] == report.SYNTHETIC
    with pytest.raises(FileExistsError):
        report.main()


def test_closed_final_schema_from_seal_to_report(tmp_path, monkeypatch):
    root = tmp_path / "synthetic_final_schema"
    generate(root, pair_ids=sorted(FINAL_PAIRS), split="final")
    key = root / "study_key.json"
    originals = root / "originale"
    receipt = originals / "receipt.json"
    closeout = root / "closeout.json"
    overwrite(closeout, dict(cohort="run03_main", deadline_source="synthetic test document",
                             deadline=read(receipt)["deadline"], closed_at=read(receipt)["deadline"],
                             receipt_sha256=file_sha256(receipt), excluded_sessions={"SYN-S2":"pilot"}))
    # Isolated trusted reference, artificial data only; the production fingerprint rejects this key.
    monkeypatch.setattr(report, "RUN02_DOCS", tmp_path)
    overwrite(tmp_path / "run03_rotation_verified.json", {"study_key_sha256":file_sha256(key)})
    monkeypatch.setattr(report, "MAIN", report.SYNTHETIC)
    out = root / "bericht"
    monkeypatch.setattr(sys, "argv", ["p12_report", "main", *map(str, (originals, key, closeout, out))])
    report.main()
    result = read(out / "auswertung.json")
    assert result["closeout_sha256"] == file_sha256(closeout)
    assert result["split"] == "final" and result["people"] == 2 and result["valid_panels"] == 14
    assert result["group_graph"]["recordings"] == 14 and result["group_graph"]["max_reuse"] == 1

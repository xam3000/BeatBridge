"""Publish the prespecified Run03 descriptive tables and figures after blind closeout."""

import argparse
import csv
from datetime import datetime, timezone
import json
from pathlib import Path
import shutil
from tempfile import TemporaryDirectory

from hoertest.procedure import WINDOW_FILE
from hoertest.session import file_sha256, read
from src.evaluation.p11_session import RUN02_DOCS, aware_time, seal
from src.evaluation.p12_descriptive import (CELLS, H3_REFERENCE_POINTS, METRICS, NAMES,
                                           analyse, read_neutral)
from src.features.p08_pairs import publish_dataset


LABELS = ("H1 · SSL − Regel", "H2 · Top − Zufall", "H3 / H2 · D − E", "H2 · Betrag Stelle − Betrag Kurve")
METRIC_LABELS = ("−Proxy-Loss", "Regelscore", "Render-Score", "SSL-Score")
SYNTHETIC = "SYNTHETISCHE TESTDATEN"
MAIN = "Run03 · Haupterhebung"
# The author's 5 December receipt binds the SQLite snapshot, rotating key and final seal.
CONFIRMATION_SHA256 = "6520638c469041f0f67ef04a90984960adb494f4b6381408b7a0cc47eed1b54e"


def verify_closeout(originals, key_path, closeout_path):
    """Verify cohort, snapshot, submission deadline and neutral review before decoding."""
    receipt = read(originals / "receipt.json")
    closeout = read(closeout_path)
    if (closeout.get("cohort") != "run03_main" or not closeout.get("deadline_source", "").strip()
            or closeout.get("receipt_sha256") != file_sha256(originals / "receipt.json")):
        raise ValueError("A blind main-cohort release bound to this receipt and deadline source is required")
    if "deadline" not in receipt or aware_time(closeout["deadline"]) != aware_time(receipt["deadline"]):
        raise ValueError("Missing or inconsistent prespecified deadline")
    cutoff, closed, sealed = map(aware_time, [receipt["deadline"], closeout["closed_at"], receipt["created"]])
    if not cutoff <= closed <= sealed <= datetime.now(timezone.utc):
        raise ValueError("Close the study before sealing and releasing the originals")
    verified = read(RUN02_DOCS / "run03_rotation_verified.json")
    if receipt.get("study_key_sha256") != verified["study_key_sha256"] or file_sha256(key_path) != verified["study_key_sha256"]:
        raise ValueError("Expected the verified rotating Run03 stimulus key")
    excluded = closeout.get("excluded_sessions")
    reasons = {"pilot", "technical test", "previous exposure", "design knowledge", "duplicate participant"}
    if not isinstance(excluded, dict) or set(excluded.values()) - reasons:
        raise ValueError("Use blind participation reasons for session exclusions")
    deviations = closeout.get("deviations", [])
    if not isinstance(deviations, list) or not all(isinstance(d, str) and d.strip() for d in deviations):
        raise ValueError("List dated deviations separately")
    return excluded, deviations


def check_history(originals):
    records, incomplete = read_neutral(originals)
    receipt = read(originals / "receipt.json")
    submitted = {r["sid"] for r in records}
    unfinished = [r["sid"] for r in incomplete]
    if submitted.intersection(unfinished) or len(unfinished) != len(set(unfinished)):
        raise ValueError("Conflicting completed and incomplete session IDs")
    for r in records:
        last = {}
        for event in r["events"]:
            if event["kind"] == "rating":
                code = event["code"]
                if last.get(code) != event["previous"]:
                    raise ValueError(f"Inconsistent blind rating history in {r['sid']}")
                last[code] = event["value"]
        end = r["events"][-1] if r["events"] else {}
        finished = aware_time(r["state"]["finished"])
        if (last != r["state"]["ratings"] or end.get("kind") != "next"
                or end.get("page") != len(r["pages"]) - 1 or aware_time(end["time"]) != finished
                or finished > aware_time(receipt["created"])):
            raise ValueError(f"Blind state and recorded submission differ in {r['sid']}")


def csv_table(path, label, fields, rows):
    with path.open("x", encoding="utf-8-sig", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(["Datenbasis", *fields])
        for row in rows:
            writer.writerow([label, *(f"{v:.2f}" if isinstance(v, float) else v for v in row)])


def figures(root, label, contrasts, correlations):
    from matplotlib.figure import Figure
    for filename, rows, title, xlabel in (
        ("kontraste.png", contrasts, "Geplante Kontraste", "Differenz in Punkten (Bewertung 1–7)"),
        ("korrelationen.png", correlations, "Korrelationen innerhalb der Trackpaare", "Mittleres Spearman-ρ"),
    ):
        fig = Figure(figsize=(8, 3.8), layout="constrained")
        ax = fig.subplots()
        ax.axvline(0, color="0.55", linewidth=1)
        for i, (_, value, lo, hi) in enumerate(rows):
            if value is None:
                ax.text(.02, i, "nicht bestimmt", transform=ax.get_yaxis_transform(), va="center")
                continue
            if lo is not None:
                ax.plot([lo, hi], [i, i], color="#376781", linewidth=2)
            ax.plot(value, i, "o", color="#163a50")
        ax.set_yticks(range(len(rows)), [r[0] for r in rows])
        ax.set_ylim(len(rows) - .5, -.5)
        if filename == "korrelationen.png":
            ax.set_xlim(-1.06, 1.06)
        ax.set_xlabel(xlabel)
        ax.set_title(f"{label}\n{title} mit deskriptivem 95-%-Intervall")
        fig.savefig(root / filename, dpi=150)


def export_tables(root, result, label, deviations):
    def table(name, header, rows):
        csv_table(root / name, label, header, rows)

    n = result["independent_pairs"]
    people = result["people"]
    sums = result["pair_weighted_effects"] or {}
    contrasts, correlations, matrix = [], [], []
    for name, title in zip(NAMES, LABELS, strict=True):
        lo, hi = result["descriptive_95"].get(name, (None, None))
        value = sums.get(name)
        contrasts.append((title, value, lo, hi))
        threshold = H3_REFERENCE_POINTS if name == "direct_minus_equal" else 0 if name != "top_minus_random" else None
        matrix.append((title, "geplant", result["valid_pairs"], n, people, value, lo, hi, threshold, "deskriptiv"))
    for metric, title in zip(METRICS, METRIC_LABELS, strict=True):
        row = result["secondary_spearman"].get(metric, {})
        lo, hi = row.get("descriptive_interval") or (None, None)
        correlations.append((title, row.get("mean"), lo, hi))
        valid = {p for p, v in row.get("pairs", {}).items() if v is not None}
        sessions = len({panel["person"] for panel in result["person_panels"] if panel["pair"] in valid})
        matrix.append((title, "sekundär", row.get("valid", 0), row.get("components", 0), sessions,
                       row.get("mean"), lo, hi, None, "deskriptiv"))
    table("matrix.csv", ["Kontrast oder Metrik", "Plan", "gültige Paare", "Komponenten", "Sitzungen mit Panel",
                         "Schätzwert", "95 % unten", "95 % oben", "Bezugswert", "Aussage"], matrix)
    cell_names = [f"{s}_{c}" for s,c in CELLS]
    table("paare.csv", ["Paar", "Sitzungen", *cell_names, *NAMES],
          [(p["pair"], p["people"], *(p["cells"][c] for c in cell_names), *(p["effects"][k] for k in NAMES))
           for p in result["pairs"]])
    table("personenpanels.csv", ["Sitzungspseudonym", "Paar", *cell_names, *NAMES],
          [(p["person"], p["pair"], *p["cells"], *(p["effects"][k] for k in NAMES))
           for p in result["person_panels"]])
    table("sensitivitaet.csv", ["weggelassenes Sitzungspseudonym", "verbleibende Paare", "verbleibende Panels", *NAMES],
          [(p, result["omitted_denominators"][p]["pairs"], result["omitted_denominators"][p]["panels"],
            *(values[k] for k in NAMES)) for p, values in result["leave_one_person_out"].items()])
    table("rho_je_paar.csv", ["Paar", *METRIC_LABELS],
          [(p["pair"], *(result["secondary_spearman"][m]["pairs"][p["pair"]] for m in METRICS))
           for p in result["pairs"]])
    table("schnittanker.csv", ["Paar", "Stelle", "zugeteilt", "Hörregel erfüllt", "gültige Anker", "fehlend", "Mittelwert"],
          [(pair, s, r["assigned"], r["heard"], r["n"], r["missing"], r["mean"])
           for pair, a in result["anchors"].items() for s,r in a["by_selector"].items()])
    table("hoerorte.csv", ["Hörort", "zugelassene Abgaben", "gültige Panels", *NAMES],
          [(setting, r["completed_sessions"], r["valid_panels"], *((r["pair_weighted_effects"] or {}).get(k) for k in NAMES))
           for setting,r in result["by_listening_setting"].items()])
    table("ausschluesse.csv", ["Sitzungs-ID oder Pseudonym", "Paar", "Grund", "Betroffene Clips"],
          [(r.get("sid") or r["person"], r.get("pair"), r["reason"],
            " / ".join(f"{c['code']} ({c['selector']}, {c['condition']}): {', '.join(c['problems'])}"
                       for c in r.get("cells", []))) for r in result["exclusions"] + result.get("late_submissions", [])]
          + [(r["sid"], None, "unvollständige Sitzung", "") for r in result["incomplete_sessions"]])
    figures(root, label, contrasts, correlations)
    scope = ("Explorative Einzelsitzung." if people == 1 else
             "Es liegt kein auswertbares Sechserpanel vor." if people == 0 else
             "Die Auswertung ist auf die beteiligten Sitzungen bedingt.")
    if "deadline" in result:
        counts = (f"{result['started_sessions']} Starts, {result['all_submitted_sessions']} Abgaben, "
                  f"{result['completed_sessions']} fristgerecht. {result['valid_panels']} von "
                  f"{result['available_panels']} fristgerecht abgegebenen Panels gehen ein.")
    else:
        counts = (f"Im ausgewerteten Abzug liegen {result['completed_sessions']} abgeschlossene Sitzungen "
                  f"bei {result['started_sessions']} Starts vor. {result['valid_panels']} von "
                  f"{result['available_panels']} abgegebenen Panels gehen ein.")
    report = [
        f"# {label}", "", f"{counts} {people} Sitzungskennungen tragen dazu bei. "
        f"{result['valid_pairs']} gültige Paare bilden {n} unabhängige Komponenten. {scope}", "",
        "| Geplanter Kontrast oder sekundäre Metrik | Paare | Schätzwert | Deskriptives 95-%-Intervall |",
        "|---|---:|---:|---:|",
        *[f"| {title} | {pairs} | {formatted(value)} | {formatted(lo)} bis {formatted(hi)} |"
          for title, _, pairs, _, _, value, lo, hi, _, _ in matrix], "",
        "Die sechs Zellen stehen in `paare.csv`. Die Kontraste gewichten jedes gültige Paar gleich. "
        "Bei mindestens zwei Komponenten stammen die Intervalle aus 10.000 Ziehungen mit Seed 20261121. "
        "H2 vergleicht die Beträge der gemittelten Effekte. Die Bezugsgröße für H3 ist −0,3 Punkte. "
        "Mit höchstens sieben Paaren greift der vorab festgelegte deskriptive Pfad. "
        "Das Modell Bewertung ~ Cue × Kurve mit zufälligen Interzepten für Trackpaar und Person entfällt. "
        "H1–H3 bleiben offen, auch hinsichtlich Gleichwertigkeit und Nichtunterlegenheit.", "",
        "Die Skala reicht von 1 bis 7. Die vier sekundären Rangkorrelationen verwenden die sechs Zellmittel "
        "innerhalb jedes Paars. Leere Felder bezeichnen nicht bestimmbare Werte oder Intervalle. "
        "Die Webanwendung zählt Sitzungen. Aus deren Codes allein lässt sich die Zahl verschiedener Menschen "
        "nicht bestimmen.", "", "## Abweichungen und Ausfälle", "",
        *[f"- {note}" for note in deviations], "",
        "Die Ausschlüsse stehen mit Grund in `ausschluesse.csv`. Die Quittung ist im JSON-Bericht per SHA-256 gebunden.",
        "", "## Nachträgliche Beobachtungen", "", "In diesem Lauf wurden keine zusätzlichen Analysen durchgeführt.", ""]
    if result["procedure_warning"]:
        position = report.index("## Nachträgliche Beobachtungen")
        report[position:position] = [result["procedure_warning"], ""]
    (root / "BERICHT.md").write_text("\n".join(report), encoding="utf-8")
    with (root / "auswertung.json").open("x", encoding="utf-8") as stream:
        json.dump(dict(datenbasis=label, deviations=deviations, **result), stream,
                  indent=2, ensure_ascii=False, allow_nan=False)


def formatted(value):
    return "–" if value is None else f"{value:.2f}".replace(".", ",")


def replay_confirmed_snapshot(source, originals, key, closeout_path, output):
    """Reproduce the dated exception from its sealed data and the confirmed standalone DB."""
    if file_sha256(closeout_path) != CONFIRMATION_SHA256:
        raise ValueError("Expected the original 5 December 2026 confirmation")
    closeout = read(closeout_path)
    if file_sha256(originals / "receipt.json") != closeout["receipt_sha256"]:
        raise ValueError("Original seal differs from the confirmed receipt")
    if file_sha256(key) != closeout["study_key_sha256"]:
        raise ValueError("Study key differs from the confirmed rotating key")
    if any(source.with_name(source.name + suffix).exists() for suffix in ("-wal", "-shm", "-journal")):
        raise ValueError("Expected the standalone final SQLite snapshot")
    if output.exists():
        raise FileExistsError(output)

    check_history(originals)
    with TemporaryDirectory(prefix="BeatBridge-P12-") as temp:
        package = Path(temp)
        snapshot = package / "responses.sqlite"
        shutil.copyfile(source, snapshot)
        if file_sha256(snapshot) != closeout["source_sha256"]:
            raise ValueError("SQLite snapshot differs from the confirmed source")
        shutil.copyfile(key, package / "study_key.json")
        shutil.copyfile(originals / WINDOW_FILE, package / WINDOW_FILE)
        replay = package / "originale"
        seal(package, replay)
        # Compare records and incomplete sessions. A fresh seal has its own timestamp.
        if read_neutral(replay) != read_neutral(originals):
            raise ValueError("SQLite events or session states differ from the sealed originals")

    result = analyse(originals, key, "final")
    deviations = closeout.pop("deviations")
    if result["raw_receipt_sha256"] != closeout.pop("receipt_sha256"):
        raise ValueError("Analysis used a different receipt")
    result["abschluss"] = closeout
    with publish_dataset(output) as stage:
        export_tables(stage, result, "Run03 · Endauswertung · 05.12.2026", deviations)
        shutil.copyfile(closeout_path, stage / "abschlussnachweis.json")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    synthetic = commands.add_parser("synthetic", help="Generate isolated artificial inputs and reports")
    synthetic.add_argument("output", type=Path)
    main_study = commands.add_parser("main", help="Analyse the closed institute main cohort")
    confirmed = commands.add_parser("confirmed-20261205", help="Replay the author-confirmed Run03 snapshot")
    confirmed.add_argument("source", type=Path, help="Standalone final responses.sqlite")
    for command in (main_study, confirmed):
        for arg in ("originals", "key", "closeout", "output"):
            command.add_argument(arg, type=Path)
    args = parser.parse_args()
    if args.command == "synthetic":
        from src.evaluation.p12_synthetic import generate
        with publish_dataset(args.output) as stage:
            inputs = stage / "synthetische_eingaben"
            generate(inputs)
            check_history(inputs / "originale")
            result = analyse(inputs / "originale", inputs / "study_key.json", "development")
            export_tables(stage, result, SYNTHETIC, ["Alle Eingaben einschließlich der Ausfälle wurden künstlich erzeugt."])
    else:
        if args.output.resolve().is_relative_to(args.originals.resolve()):
            parser.error("Choose an output directory outside the sealed originals")
        if args.command == "confirmed-20261205":
            replay_confirmed_snapshot(args.source, args.originals, args.key, args.closeout, args.output)
            return
        excluded, deviations = verify_closeout(args.originals, args.key, args.closeout)
        check_history(args.originals)
        result = analyse(args.originals, args.key, "final", excluded_sessions=excluded)
        result["closeout_sha256"] = file_sha256(args.closeout)
        with publish_dataset(args.output) as stage:
            export_tables(stage, result, MAIN, deviations)


if __name__ == "__main__":
    main()

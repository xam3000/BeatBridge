NEUE Session · Sonnet · Thinking: medium

Umgebung: /Users/jp/dev/Eberhardt/Master Thesis/BeatBridge

# Neon liefert über `agy` ein unabhängiges Review der Masterarbeit und danach eine Gegenprüfung des vorhandenen Reviews

Du bist Laufbursche, nicht Gutachter. Du startest zwei Läufe der Antigravity CLI (`agy`) mit fertigen Prompts, fängst die Antworten vollständig ein und legst sie ab. Du liest, kürzt, bewertest und vergleichst die Antworten **nicht**. Den Abgleich macht danach die Cowork-Sitzung, die das erste Review geschrieben hat.

## Rahmen

- **Erste Handlung:** `git rev-parse --show-toplevel` mit der Zeile „Umgebung“ vergleichen. Stimmt es nicht: nichts lesen, nichts starten, JP in einem Satz sagen, in welchem Ordner die Session neu zu starten ist.
- **Zweites Netz:** `git rev-parse --short HEAD` muss `19a3344` sein, `git -C overleaf rev-parse --short HEAD` muss `f9aca6b` sein. Sonst anhalten und melden.
- Laufzeit stempeln: `date "+%Y-%m-%d %H:%M:%S %Z"` am Anfang und am Ende, je Lauf die eigene Dauer.
- Tagesarbeit ohne Bildschirm. Kein Wachhalter nötig. Ein aktiver VPN-Tunnel wird nur gemeldet.
- **Bezahlte Modellaufrufe:** Die `agy`-Aufrufe sind Modellaufrufe. Du startest sie nur, wenn JP in diesem Chat wörtlich freigegeben hat, zum Beispiel: „agy mit Neon freigegeben: Probeaufrufe und Lauf 1 und 2.“ Fehlt der Satz, erledige nur den Vorflug und Punkt 4 und frag danach.
- Nach jedem Anhalten beginnt der Vorflug von vorn.

## Offen sein darf beim Start

`git status --short` darf genau das zeigen: geändert `review_jp/PROBELAUF_20261126.md`, `review_jp/README.md`, `review_jp/RUECKMELDUNG_20261125.md`, `review_jp/TESTLAEUFE.md`; nicht verfolgt `review_jp/PRUEFNOTIZEN_20261206.md`, `review_jp/RUECKMELDUNG_20261206.md`, `review_jp/zweitmeinung/`, `.DS_Store`, `overleaf.zip`; dazu ein Eintrag für das Untermodul `overleaf`. Alles andere: anhalten und melden. Den Stand als Datei sichern (siehe Vorflug).

## Revier und Tabu

- **Revier, nur neue Dateien:** `review_jp/zweitmeinung/ANTWORT_*`, `review_jp/zweitmeinung/LAUFBERICHT_20261207.md`, `review_jp/logs/pytest_q_19a3344.log`, dazu ein eigener Ordner unter `$TMPDIR`.
- **Tabu:** alles andere im Repository. Insbesondere die drei Prompt-Dateien in `review_jp/zweitmeinung/`, alle übrigen Dateien unter `review_jp/`, `overleaf/`, `src/`, `docs/`, `hoertest/`. Du änderst keine `agy`-Einstellung.
- Nichts committen, kein `git add`, kein `git stash`, kein `git checkout` auf Dateien. Git-Kommandos mit `GIT_OPTIONAL_LOCKS=0`.

## Punkte

### 0. Vorflug

1. Repo und Commits prüfen wie oben, Uhr lesen.
2. `GIT_OPTIONAL_LOCKS=0 git status --short > "$TMPDIR/bb_status_vorher.txt"`.
3. `agy --version` und `agy --help` lesen. Notiere: Gibt es `-p`, `--output-format`, `--sandbox`? Benutze **nie** `--dangerously-skip-permissions`.
4. Modell prüfen, nur lesend: Steht in `~/.gemini/antigravity-cli/settings.json` unter `model` ein Eintrag mit „Neon“? Wenn nicht: anhalten, JP den gefundenen Eintrag nennen. Er stellt das Modell selbst um.

### 1. Einfangweg finden (nach Freigabe)

`agy -p` liefert in Umgebungen ohne Terminal teils eine leere Ausgabe oder hängt. Miss das, bevor der teure Lauf startet. Probe jeweils mit dem Prompt `Antworte nur mit dem Wort PONG.` und höchstens 90 Sekunden:

- a) `agy -p "…" > datei 2>&1`
- b) `script -q datei agy -p "…"`
- c) `python3 -c 'import pty,sys; pty.spawn(sys.argv[1:])' agy -p "…" > datei 2>&1`
- d) wie a) mit `--output-format json`, falls vorhanden

Nimm den ersten Weg, dessen Datei „PONG“ enthält. Trag in den Laufbericht ein, welche Wege was geliefert haben. Geht keiner: anhalten und melden.

### 2. Lauf 1: unabhängiges Review, in einer blinden Kopie

Neon darf das vorhandene Review nicht sehen. Deshalb läuft Lauf 1 nicht im Repository, sondern in einer Kopie ohne die Review-Dateien:

```bash
REPO="/Users/jp/dev/Eberhardt/Master Thesis/BeatBridge"
OUT="$REPO/review_jp/zweitmeinung"
BLIND="$(mktemp -d)/BeatBridge"
mkdir -p "$BLIND"
GIT_OPTIONAL_LOCKS=0 git -C "$REPO" archive HEAD | tar -x -C "$BLIND"
rsync -a --exclude .git "$REPO/overleaf/" "$BLIND/overleaf/"
rm -rf "$BLIND/review_jp" "$BLIND/four_models_shared_20pairs_validation_20260930" \
  "$BLIND"/docs/REVIEW_JP_* "$BLIND"/docs/masterarbeit/REVIEW_JP_* \
  "$BLIND/docs/masterarbeit/review_jp_20261118/reviews" \
  "$BLIND/docs/Bemerkungen.md" "$BLIND/docs/STATUS.md" \
  "$BLIND"/docs/GESAMTAUDIT_* "$BLIND"/docs/masterarbeit/THESIS_ADVERSARIAL_AUDIT_*
```

Prüfe danach: `$BLIND/overleaf/chapters/05_results.tex` existiert, `$BLIND/review_jp` existiert nicht, `grep -rl "review_jp/RUECKMELDUNG" "$BLIND" | wc -l` in den Bericht.

Start im Ordner `$BLIND`, mit dem gefundenen Einfangweg, Prompt aus `$OUT/PROMPT_1_UNABHAENGIGES_REVIEW_20261207.md` als ein Argument (`"$(cat …)"`), Rohausgabe nach `$OUT/ANTWORT_1_ROH_20261207.txt`. Wenn `--sandbox` vorhanden ist, benutze es. Im Hintergrund starten und alle zwei Minuten nachsehen, höchstens 45 Minuten.

- Fragt `agy` nach Vertrauen für den Ordner oder nach einer Freigabe und bleibt stehen: nicht raten, anhalten, JP sagen, was auf dem Bildschirm steht.
- Fertig ist der Lauf, wenn der Prozess endet. Brauchbar ist er, wenn die Ausgabe die Überschrift `# Unabhängiges Review vom 7.12.2026` und den Abschnitt `## 9.` enthält.
- Lege daneben `$OUT/ANTWORT_1_20261207.md` an: dieselbe Ausgabe ohne Steuerzeichen und Terminal-Farbcodes, sonst Zeichen für Zeichen gleich. Nichts kürzen, nichts umformulieren.

### 3. Lauf 2: Gegenprüfung des vorhandenen Reviews, im Repository

Erst nach Lauf 1. Start im Ordner `$REPO`, Prompt aus `$OUT/PROMPT_2_GEGENPRUEFUNG_20261207.md`, Rohausgabe nach `$OUT/ANTWORT_2_ROH_20261207.txt`, sonst wie Lauf 1. Brauchbar ist die Ausgabe, wenn sie `# Zweitmeinung zum Review vom 6.12.2026` und `## 8.` enthält. Saubere Fassung nach `$OUT/ANTWORT_2_20261207.md`.

Danach: `GIT_OPTIONAL_LOCKS=0 git status --short` mit `$TMPDIR/bb_status_vorher.txt` vergleichen. Neu dürfen nur Dateien aus deinem Revier sein. Hat `agy` etwas anderes geändert: nicht zurückdrehen, die Dateien im Bericht nennen.

### 4. Testsuite auf `19a3344` (kein Modellaufruf, braucht keine Freigabe)

```bash
cd "$REPO" && WANDB_MODE=disabled QT_QPA_PLATFORM=offscreen PYTHONDONTWRITEBYTECODE=1 \
  review_jp/.venv/bin/python -m pytest -q -p no:cacheprovider \
  --basetemp="$TMPDIR/bb_pytest" > review_jp/logs/pytest_q_19a3344.log 2>&1
```

`git status` davor und danach vergleichen. Zahl der bestandenen, übersprungenen und fehlgeschlagenen Tests und die Dauer in den Bericht. Bei Fehlschlägen die Namen nennen, nichts reparieren.

## Bericht

`review_jp/zweitmeinung/LAUFBERICHT_20261207.md`, im Kopf Start, Ende, Dauer. Darin:

- Tabelle: Schritt, Befehl, Dauer, Ergebnis.
- `agy`-Version, gefundener Modelleintrag, benutzter Einfangweg, benutzte Schalter.
- Für beide Läufe: Größe der Antwort in Zeilen, ob die Pflichtüberschriften da sind, ob der Lauf von selbst endete.
- Was **nicht** verifiziert werden konnte.
- Ergebnis von Punkt 4.

Im Chat am Ende, ausdrücklich für JP:

1. Ein Satz, ob beide Antworten vollständig vorliegen.
2. Durchklick: „Sag der Cowork-Sitzung: Die Antworten liegen unter `review_jp/zweitmeinung/`.“ Mehr ist von dir nicht zu tun.

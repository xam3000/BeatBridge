NEUE Session · Sonnet · Thinking: medium

Umgebung: /Users/jp/dev/Eberhardt/Master Thesis/BeatBridge

# Neon liefert über `agy` eine Zweitmeinung zur Lesbarkeit der aktuellen Thesis

Du bist Laufbursche, nicht Gutachter. Du startest einen Lauf der Antigravity CLI (`agy`) mit einem fertigen Prompt, fängst die Antwort vollständig ein und legst sie ab. Du liest, kürzt, bewertest und vergleichst die Antwort **nicht**. Den Abgleich macht danach die Cowork-Sitzung, die das erste Review geschrieben hat.

## Rahmen

- **Erste Handlung:** `git rev-parse --show-toplevel` mit der Zeile „Umgebung“ vergleichen. Stimmt es nicht: nichts lesen, nichts starten, JP in einem Satz sagen, in welchem Ordner die Session neu zu starten ist.
- **Stand festhalten, nicht ändern:** `git rev-parse --short HEAD` und `git -C overleaf rev-parse --short HEAD` notieren. Kein `git pull`, außer JP schreibt in diesem Chat wörtlich „vorher pullen“. Dann in beiden Ordnern `git pull --ff-only` und die Hashes neu notieren.
- Laufzeit stempeln: `date "+%Y-%m-%d %H:%M:%S %Z"` am Anfang und am Ende, dazu die Dauer des Laufs.
- Tagesarbeit ohne Bildschirm. Kein Wachhalter nötig. Ein aktiver VPN-Tunnel wird nur gemeldet.
- **Bezahlter Modellaufruf:** Der `agy`-Aufruf ist ein Modellaufruf. Du startest ihn nur, wenn JP in diesem Chat wörtlich freigegeben hat, zum Beispiel: „agy mit Neon freigegeben: Probeaufruf und Lauf 3.“ Fehlt der Satz, erledige nur den Vorflug und frag danach.
- Nach jedem Anhalten beginnt der Vorflug von vorn.

## Revier und Tabu

- **Revier, nur neue Dateien:** `review_jp/zweitmeinung/ANTWORT_3_20261208.md`, `review_jp/zweitmeinung/ANTWORT_3_ROH_20261208.txt`, `review_jp/zweitmeinung/LAUFBERICHT_20261208.md`, dazu ein eigener Ordner unter `$TMPDIR`.
- **Tabu:** alles andere im Repository, auch die Prompt-Dateien und `KOMMENTARE_BETREUUNG_20261208.md` in `review_jp/zweitmeinung/`. Du änderst keine `agy`-Einstellung.
- Nichts committen, kein `git add`, kein `git stash`, kein `git checkout` auf Dateien. Git-Kommandos mit `GIT_OPTIONAL_LOCKS=0`.
- Im Repository arbeiten heute weitere Sessions. `git status` wird deshalb nicht gegen eine feste Liste geprüft, sondern vorher gesichert und nachher verglichen.

## Punkte

### 0. Vorflug

1. Repo prüfen wie oben, Uhr lesen, beide Hashes notieren.
2. `GIT_OPTIONAL_LOCKS=0 git status --short > "$TMPDIR/bb_status_vorher.txt"`.
3. Prüfen, dass diese drei Dateien existieren: `review_jp/zweitmeinung/PROMPT_3_LESBARKEIT_20261208.md`, `review_jp/zweitmeinung/KOMMENTARE_BETREUUNG_20261208.md`, `angepasste_aufgabenstellung_masterarbeit.pdf`. Fehlt eine: anhalten und melden.
4. `agy --version`. Benutze **nie** `--dangerously-skip-permissions`.
5. Modell prüfen, nur lesend: Steht in `~/.gemini/antigravity-cli/settings.json` unter `model` ein Eintrag mit „Neon“? Wenn nicht: anhalten, JP den gefundenen Eintrag nennen. Er stellt das Modell selbst um.

### 1. Probeaufruf (nach Freigabe)

Am 7.12. hat dieser Weg funktioniert: `agy --sandbox -p "…" > datei 2>&1`. Der erste Versuch scheiterte damals je Lauf mit „plan model not specified“, der zweite lief.

Probe mit dem Prompt `Antworte nur mit dem Wort PONG.`, höchstens 90 Sekunden. Enthält die Datei „PONG“, weiter. Bei „plan model not specified“ einmal wiederholen. Geht es dann nicht: anhalten und melden, was in der Datei steht.

### 2. Lauf 3: Zweitmeinung zur Lesbarkeit, in einer Kopie nur mit der Thesis

Neon soll die Arbeit lesen wie ein Gutachter ohne Repository. Der Lauf findet deshalb in einem Ordner statt, der nur die Thesis, die Aufgabenstellung und die Kommentarliste enthält:

```bash
REPO="/Users/jp/dev/Eberhardt/Master Thesis/BeatBridge"
OUT="$REPO/review_jp/zweitmeinung"
BLIND="$(mktemp -d)/thesis"
mkdir -p "$BLIND"
rsync -a --exclude .git --exclude .DS_Store "$REPO/overleaf/" "$BLIND/overleaf/"
cp "$REPO/angepasste_aufgabenstellung_masterarbeit.pdf" "$BLIND/"
cp "$OUT/KOMMENTARE_BETREUUNG_20261208.md" "$BLIND/"
```

Prüfe danach und trag es in den Bericht ein:

- `$BLIND/overleaf/chapters/05_results.tex` existiert.
- `ls "$BLIND"` zeigt genau drei Einträge.
- `grep -rlI "review_jp" "$BLIND" | wc -l` (erwartet: 0).
- `grep -c "TODO" "$BLIND"/overleaf/chapters/*.tex` (nur notieren).

Start im Ordner `$BLIND`, Prompt aus `$OUT/PROMPT_3_LESBARKEIT_20261208.md` als ein Argument (`"$(cat …)"`), Rohausgabe nach `$OUT/ANTWORT_3_ROH_20261208.txt`. Im Hintergrund starten und alle zwei Minuten nachsehen, höchstens 45 Minuten.

- Fragt `agy` nach Vertrauen für den Ordner oder nach einer Freigabe und bleibt stehen: nicht raten, anhalten, JP sagen, was auf dem Bildschirm steht.
- Fertig ist der Lauf, wenn der Prozess endet. Brauchbar ist er, wenn die Ausgabe die Überschrift `# Zweitmeinung zur Lesbarkeit vom 8.12.2026` und den Abschnitt `## 10.` enthält. Fehlt `## 10.`: einmal neu starten, danach so ablegen, wie es ist, und im Bericht sagen, bis wohin die Antwort reicht.
- Lege daneben `$OUT/ANTWORT_3_20261208.md` an: dieselbe Ausgabe ohne Steuerzeichen und Terminal-Farbcodes, sonst Zeichen für Zeichen gleich. Nichts kürzen, nichts umformulieren.

Danach: `GIT_OPTIONAL_LOCKS=0 git status --short` mit `$TMPDIR/bb_status_vorher.txt` vergleichen. Neu dürfen aus deiner Hand nur Dateien aus deinem Revier sein. Zeigt der Vergleich etwas anderes: nicht zurückdrehen, die Dateien im Bericht nennen. Es kann von einer anderen Session stammen.

## Bericht

`review_jp/zweitmeinung/LAUFBERICHT_20261208.md`, im Kopf Start, Ende, Dauer. Darin:

- Beide Hashes (Repository und `overleaf/`), auf denen der Lauf stand.
- Tabelle: Schritt, Befehl, Dauer, Ergebnis.
- `agy`-Version, gefundener Modelleintrag, benutzte Schalter, Zahl der Versuche.
- Ergebnis der vier Prüfungen an der Kopie.
- Größe der Antwort in Zeilen, ob die Pflichtüberschriften da sind, ob der Lauf von selbst endete.
- Was **nicht** verifiziert werden konnte.

Im Chat am Ende, ausdrücklich für JP:

1. Ein Satz, ob die Antwort vollständig vorliegt und auf welchem Stand der Thesis sie beruht.
2. Durchklick: „Sag der Cowork-Sitzung: Neons Antwort 3 liegt unter `review_jp/zweitmeinung/`.“ Mehr ist von dir nicht zu tun.

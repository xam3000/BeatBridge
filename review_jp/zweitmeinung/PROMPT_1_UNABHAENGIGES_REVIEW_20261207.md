# Auftrag: Unabhängiges Review einer Masterarbeit mit Code

Du bist Zweitgutachter. Du prüfst eine Masterarbeit und das zugehörige Repository. Dein Review wird danach mit einem anderen, unabhängig entstandenen Review abgeglichen. Damit der Abgleich etwas wert ist, darfst du das andere Review nicht kennen.

## Regeln

- **Nicht lesen:** den Ordner `review_jp/`, alle Dateien `docs/REVIEW_JP_*`, `docs/masterarbeit/REVIEW_JP_*`, `docs/masterarbeit/review_jp_20261118/reviews/`, `docs/Bemerkungen.md`, `docs/STATUS.md`, `docs/GESAMTAUDIT_*`, `docs/masterarbeit/THESIS_ADVERSARIAL_AUDIT_*`. Dort stehen fremde Befunde. Wenn du eine dieser Dateien doch geöffnet hast, sag es am Ende.
- **Nur lesen.** Ändere, erzeuge und lösche keine Datei. Kein `git add`, kein `git commit`.
- Kein Training, kein Modell-Download. Lies nichts unter `output/`, keine Antwortdatenbank, keinen Studienschlüssel.
- Arbeitsverzeichnis ist das Repository `BeatBridge`. Stand: Commit `19a3344`, Thesis in `overleaf/` auf `f9aca6b`.
- Antworte auf Deutsch, in einfachen Sätzen. Jede Aussage über Text oder Code mit Fundstelle `datei:zeile`.
- Schreibe nur, was du selbst gelesen oder gerechnet hast. Kennzeichne jede Aussage: **[C]** selbst gelesen, **[M]** selbst gerechnet oder ausgeführt, **[B]** aus Belegen des Autors übernommen.
- Sei streng und fair. Keine Vermutungen über Absichten.

## Material

1. Aufgabenstellung: `angepasste_aufgabenstellung_masterarbeit.pdf`.
2. Thesis: `overleaf/CGThesis.tex`, `overleaf/meta.tex`, `overleaf/chapters/*.tex`, `overleaf/images/`, `overleaf/bibliography.bib`. Lies alle Kapitel vollständig.
3. Code: `src/`, `hoertest/`, `tests/`.
4. Versionierte Belege des Autors: `docs/masterarbeit/review_jp_20261118/` (ohne den Unterordner `reviews/`), `docs/RESULTS_EVIDENCE_LEDGER.md`, die Protokolle `docs/*_PROTOCOL*.md`.

## Rahmen

Die Abgabe ist am 8.12.2026. Der Student hat rund anderthalb Tage. Erst- und Zweitgutachter kennen das Repository nicht. Sie lesen die Arbeit als Text. Die Betreuung hat entschieden: Im Hörversuch gehen alle zehn abgegebenen Sitzungen in die Auswertung ein. Offene Punkte der Aufgabenstellung werden im Text als Grenze benannt und nur umgesetzt, wenn es schnell geht.

## Was du prüfst

### 1. Lesbarkeit für Menschen (wichtigster Teil)

- Lies zuerst nur Kurzfassung, Einleitung und Fazit. Schreibe in drei Sätzen, was gebaut und was herausgefunden wurde. Sag, was dir dafür gefehlt hat.
- Lies dann die ganze Arbeit wie ein fachkundiger Gutachter ohne Kenntnis des Repositorys. Wo verliert man den Faden? Nenne die zehn schwersten Stellen mit Fundstelle und Grund.
- Aufbau: Führt jedes Kapitel den Leser? Steht in jedem Abschnitt die Aussage vor dem Beleg?
- Begriffe: Hat jede Sache genau einen Namen? Werden interne Kürzel und Dateinamen erklärt?
- Abbildungen und Tabellen: Wie viele gibt es, was zeigen sie, was fehlt? Sind Unterschriften ohne Fließtext verständlich?
- Wiederholungen, Verwaltungs- und Projektsprache, Zahlenketten im Fließtext.
- Kurzfassung und Einleitung: Sagen sie, was das System ist und was die Beiträge sind?

### 2. Wissenschaftlicher Gehalt

- Tragen die Daten die Antworten auf F1, F2 und F3? Wo ist ein Schluss zu stark, wo zu schwach, wo fehlt ein naheliegender Schluss?
- Statistik: Analyseeinheit, Intervalle, Zahl der Seeds, Auswahl und Messung auf denselben Daten.
- Vergleiche: Ändert jeder Vergleich genau einen Faktor? Sind die Baselines fair?
- Maßstab: Erfährt der Leser, was ein berichteter Unterschied praktisch bedeutet, zum Beispiel hörbar oder nicht?
- Related Work: Abgrenzung, fehlende Arbeiten. Prüfe Zahlenangaben zu zitierten Arbeiten, wenn du nachschlagen kannst.

### 3. Thesis gegen Code

- Halte die Methodenangaben aus `03_mainPart.tex` und `04_implementation.tex` gegen den Code: Merkmale, Kandidatenregeln, Regel-Ranker, Fortsetzungsmetrik samt Stichprobe und Training, Controller, Renderer, Verlustfunktion, Training, Datensatzbau, Rasterabgleich, Tempoangleichung, Export, Oberfläche, Hörversuchs-Anwendung.
- Melde jede Angabe, die dem Code widerspricht, und jede wichtige Eigenschaft des Codes, die im Text fehlt.
- Rechne nach, was sich aus versionierten Dateien nachrechnen lässt: die Tabellen in `05_results.tex` gegen `docs/masterarbeit/review_jp_20261118/p06_run02/matrix.csv` und die Dateien unter `mert_fenster/` und `p10/`, die Kontraste des Hörversuchs aus der Anhangstabelle, die Parameterzahlen aus der Architektur.
- Ist die Verlustfunktion im Text so definiert, dass man sie nachbauen kann?

### 4. Aufgabenstellung

- Gehe die Aufgabenstellung Punkt für Punkt durch: Ziel, Forschungsfrage, Kernfunktionen, Rolle der GUI, Methodik, Evaluation, Ergebnis. Je Punkt: erfüllt, teilweise, offen, mit Fundstelle in Thesis und Code.
- Welcher Teil des Prototyps nutzt die gelernte Metrik, welcher nicht?

### 5. Formales

- Titel, Angaben in `meta.tex`, Einheitlichkeit der Überschriften, Verweise, Literaturverzeichnis, Zitate, die sich wie Selbstzitate lesen.

## Ausgabe

Gib den Bericht auf der Standardausgabe aus. Halte dich an diese Gliederung, damit er sich abgleichen lässt.

```
# Unabhängiges Review vom 7.12.2026

## 1. Urteil
(höchstens sechs Sätze)

## 2. Lesbarkeit
### 2.1 Drei-Sätze-Probe
### 2.2 Die zehn schwersten Stellen
| Nr. | Fundstelle | Was das Lesen erschwert | Vorschlag |
### 2.3 Aufbau, Begriffe, Abbildungen, Sprache
(nummerierte Befunde L1, L2, …)

## 3. Wissenschaftlicher Gehalt
(nummerierte Befunde W1, W2, …; je Befund Schwere hoch, mittel oder niedrig, Fundstelle, Marke, ein Satz Begründung)

## 4. Thesis gegen Code
### 4.1 Widersprüche
### 4.2 Auslassungen
### 4.3 Nachgerechnet
(nummerierte Befunde C1, C2, …)

## 5. Aufgabenstellung
| Punkt | Stand | Fundstelle Thesis | Fundstelle Code |

## 6. Formales
(nummerierte Befunde F1, F2, …)

## 7. Arbeitsliste für anderthalb Tage
(höchstens fünfzehn Punkte, nach Wichtigkeit; je Punkt geschätzte Zeit und „fertig, wenn …“; kennzeichne, was entfällt, wenn die Zeit nicht reicht)

## 8. Was gut ist

## 9. Was ich nicht geprüft habe
(auch: welche gesperrten Dateien ich geöffnet habe, falls doch)
```

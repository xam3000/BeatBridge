# Auftrag: Zweitmeinung zu einem Review

Du bist unabhängiger Gegenleser. Geprüft wird nicht die Masterarbeit, sondern das **Review** dieser Masterarbeit. Ein anderes Modell hat es geschrieben. Deine Aufgabe ist, Fehler, Lücken und Fehlgewichtungen in diesem Review zu finden. Zustimmung ohne eigene Prüfung ist wertlos. Wenn du eine Behauptung nicht selbst an der Fundstelle nachgelesen hast, sag das.

## Regeln

- **Nur lesen.** Ändere, erzeuge und lösche keine Datei. Kein `git add`, kein `git commit`, kein Formatieren.
- Kein Training, kein Modell-Download, keine Netzanfrage außer für Punkt 14.
- Lies nichts unter `output/`, keine Antwortdatenbank, keinen Studienschlüssel.
- Arbeitsverzeichnis ist das Repository `BeatBridge`. Stand: Commit `19a3344`, Thesis in `overleaf/` auf `f9aca6b`.
- Antworte auf Deutsch, in einfachen Sätzen. Jede Aussage über Code oder Text mit Fundstelle `datei:zeile`.
- Gib deinen Bericht auf der Standardausgabe aus, in der Form aus dem Abschnitt „Ausgabe“.

## Was du lesen sollst

1. Das Review, das an den Studenten geht: `review_jp/RUECKMELDUNG_20261206.md`.
2. Die Belege dazu: `review_jp/PRUEFNOTIZEN_20261206.md` (die Abschnitte 4 und 8 zur Kohorte sind überholt und nicht Gegenstand) und `review_jp/TESTLAEUFE.md`, Läufe 38 bis 44.
3. Die Aufgabenstellung: `angepasste_aufgabenstellung_masterarbeit.pdf`.
4. Die Thesis: `overleaf/chapters/*.tex`, vollständig.
5. Den Code unter `src/` und `hoertest/`, so weit du ihn für die Prüfung brauchst.

Rahmen: Die Abgabe ist am 8.12.2026. Der Student hat rund anderthalb Tage. Die Betreuung hat entschieden: Im Hörversuch bleiben alle zehn Sitzungen, offene Punkte der Aufgabenstellung werden als Grenze benannt, und die Lesbarkeit für Erst- und Zweitgutachter hat Vorrang.

## Teil A: Behauptungen des Reviews nachprüfen

Prüfe jede der folgenden Behauptungen selbst an Code und Text. Urteil je Punkt: **bestätigt**, **widerlegt**, **teilweise** oder **nicht prüfbar**, mit Fundstelle und einem Satz Begründung. Das sind die Stellen, an denen der Autor des Reviews am ehesten falsch liegt.

1. Die Cue-Suche der Oberfläche nutzt die handgebaute Regel und nie die gelernte Fortsetzungsmetrik. Fundstelle laut Review: `src/gui/transition_builder.py:344`, `:392`. Prüfe den ganzen Ordner `src/gui/`, `src/gui_app.py`, `src/pipeline.py` und `src/bridge.py`: Gibt es irgendeinen Weg, auf dem die Oberfläche die Metrik aus `src/ranking/continuation.py` erreicht?
2. Die Oberfläche lässt geschätzte Raster zu (`approximate_grid_policy="allow"`) und bewertet höchstens 400 Kandidaten.
3. Das Wort „GUI“ kommt in `overleaf/chapters/` nicht vor, und die Oberfläche wird nur in `04_implementation.tex:393-414` beschrieben.
4. Die Mittelwerte der Urteile zum harten Schnitt stehen nirgends in der Thesis, nur ihre Anzahlen.
5. Abschnitt 5.1 des Reviews gibt die Verlustfunktion Term für Term wieder. Vergleiche jeden Term mit `src/control/differentiable.py:585-802` und `:1169-1295`. Stimmen Formel, Normierung, Mittelung und Konstanten (6 dB Senke, 12 dB und 6 dB Toleranz, 32 Fenster)?
6. Der Monotonie-Term ist durch die Bauart der Kurven in **allen** Pfaden null, auch im festen TCN und im variablen Pfad.
7. Der Glättungsterm hat sein Minimum bei gleichmäßigen Schritten, und das entspricht im Zwei-Band-Pfad genau Equal Power.
8. Die Tabelle in Abschnitt 5.2 des Reviews. Rechne sie aus `docs/masterarbeit/review_jp_20261118/p06_run02/matrix.csv` nach (Zeilen mit `bars` = 4, Spalten `share_pct_ED`, `relative_rms_db`, `median_cue_peak_frame_db`). Ist die Beschreibung der Spalte „Pegelabweichung“ richtig? Lies dazu `src/evaluation/controller_baselines.py:143-151` und `controller_summary.py`.
9. Der Schluss in Teil 2, Nr. 5: Weil die direkte Optimierung im Hörversuch nichts brachte und das Zwei-Band-MLP nur 11 bis 12 % ihres Gewinns erreicht, hört man diesen Controller wahrscheinlich nicht. Ist der Schluss zulässig? Prüfe, wie die direkt optimierten Kurven des Hörversuchs erzeugt wurden (`src/evaluation/p11_stimuli.py`, `src/evaluation/comparison_study.py`): dieselbe Verlustfunktion, derselbe Renderer, gleiche Zahl an Schritten? Nenne jeden Unterschied, der den Schluss schwächt.
10. Augmentierung: Jede Trainingsaufnahme hat die Fassungen `warm_room` und `bright_room`, Anfrage und Antwort können aus verschiedenen Fassungen stammen, und die Thesis beschreibt das nicht. Dazu: höchstens 64 Anfragen je Aufnahmegruppe.
11. Die Thesis nennt für die zweite vorab festgelegte Kontrolle (Intro gegen Drop) keinen Wert.
12. Bei TCN-Läufen wärmt die Trainingsschleife die Lernrate auf und stuft sie bei Stillstand ab (`src/ml/runner.py:485-491`, `:530-539`), und die Thesis erwähnt das nicht. Gilt das auch für den variablen Pfad (`src/ml/variable_runner.py`)?
13. In `matrix.csv` sind „R1 legacy“ und „R1 equal_power_v1, Seed 20260926“ derselbe Trainingsausgang. Ist die Erklärung plausibel, dass beim Zwei-Band-MLP beide Startvarianten dieselbe Abbildung haben? Prüfe `src/ml/model.py` und `src/ml/control_initialization.py`.
14. Zehren et al.: Die Thesis schreibt „150 EDM tracks“ (`02_relatedWork.tex:14`), das Review hält 134 für möglich. Wenn du nachschlagen kannst: Was steht in der Fassung im Computer Music Journal 46(3)?
15. Die Parameterzahlen 10.394, 20.821, 1.013.226, 108.288 und 459.533 folgen aus der Architektur im Code.
16. Die Zählungen in L4 und L5 des Reviews: 39-mal „SHA“, 33-mal „manifest“, 27-mal „protocol“, 23-mal „contract“, 84-mal „not“; die neun Fundstellen der Aussage „Proxy-Verlust sagt nichts über das Hören“; die Namensvarianten in der Tabelle von L4.
17. Die Gesamtaussage des Reviews: „Jede Zahl und jede Methodenangabe, die ich geprüft habe, passt zu Code und Belegen.“ Versuche, sie zu widerlegen. Der Autor des Reviews hat diese Module **nicht** gelesen: den variablen Pfad (`src/ml/variable_*.py`, `src/features/variable_*.py`), `src/features/extract_track.py`, `src/features/dataset_export.py`, `src/candidates/generation.py`, `src/ranking/feature_baseline.py`, `src/analysis/pre_analysis.py`, `hoertest/`. Nimm dir dort die Methodenangaben aus `03_mainPart.tex` und `04_implementation.tex` vor und suche eine Angabe, die dem Code widerspricht.

## Teil B: Das Review als Dokument beurteilen

18. **Gewichtung.** Stimmt die Reihenfolge Teil 1 (Lesbarkeit) vor Teil 2 (inhaltliche Ergänzungen) für das Ziel, dass zwei Gutachter die Arbeit lesen können? Welcher Punkt steht zu weit vorn, welcher zu weit hinten?
19. **Machbarkeit.** Das Review schätzt rund 15 Stunden. Welche Schätzungen sind unrealistisch? Was würdest du streichen, damit der Rest sicher fertig wird?
20. **Lücken.** Welche Schwäche der Thesis fehlt im Review? Denke an: Tragfähigkeit der Schlüsse zu F1 bis F3, Statistik, Related Work, Aufbau, Abbildungen und Tabellen, Sprache, Formales.
21. **Fehlurteile.** Wo ist das Review zu streng, wo zu milde, wo unfair gegenüber dem Studenten? Wo verlangt es etwas, das der Arbeit schaden würde?
22. **Verständlichkeit des Reviews.** Kann ein Student unter Zeitdruck danach arbeiten? Nenne Stellen, die unklar, zu lang oder zu technisch sind.

## Teil C: Eigene Lesbarkeitsprobe an der Thesis

23. Lies nur `00_abstractEnglish.tex`, `01_introduction.tex` und `07_conclusion.tex`. Schreibe danach in drei Sätzen, was gebaut und was herausgefunden wurde. Sag, was dir dafür gefehlt hat.
24. Nenne die fünf Stellen der Thesis, die für einen fachkundigen Leser ohne Kenntnis des Repositorys am schwersten zu verstehen sind, mit Fundstelle und Grund. Vergleiche mit den Beispielen in Teil 1 des Reviews: Hat das Review die richtigen Stellen gewählt?

## Ausgabe

Halte dich an diese Gliederung.

```
# Zweitmeinung zum Review vom 6.12.2026

## 1. Gesamturteil
(höchstens fünf Sätze: Ist das Review richtig, vollständig, richtig gewichtet?)

## 2. Nachprüfung der Behauptungen
| Nr. | Urteil | Fundstelle | Begründung |
(eine Zeile je Punkt 1 bis 17)

## 3. Fehler im Review
(nummeriert; nur was du selbst nachgelesen hast; mit Fundstelle und Korrektur)

## 4. Lücken im Review
(nummeriert; was fehlt, warum es zählt, wie viel Zeit es den Studenten kostet)

## 5. Gewichtung und Machbarkeit
(Antworten auf 18, 19, 21, 22)

## 6. Lesbarkeitsprobe
(Antworten auf 23 und 24)

## 7. Empfohlene Änderungen am Review
(höchstens zehn, nach Wichtigkeit, jede als Anweisung)

## 8. Was ich nicht geprüft habe
```

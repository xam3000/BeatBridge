# Prüfnotizen vom 6. Dezember zur Endauswertung und zur Thesis

> **Status:** Arbeitsfassung mit allen Belegen und Fundstellen, in vier Durchgängen gewachsen. Maßgeblich für die Nacharbeit ist die [Rückmeldung vom 7.12.](./RUECKMELDUNG_20261207.md). **Berichtigt am 7.12.** nach der Zweitmeinung, siehe [Abgleich](./zweitmeinung/ABGLEICH_20261207.md), Abschnitt 5: „SHA“ steht in den Kapiteln 1 bis 7 siebenmal, nicht 39-mal; die berichteten TCN-Läufe nutzten keine Aufwärmphase und keinen Scheduler; `approximate_grid_policy="allow"` steht in `transition_builder.py:374`, die Grenze von 400 in `:384-391`; „interface“ steht im Unterabschnitt zum Export zweimal; die Oberfläche zeigt Taktanfänge, keine einzelnen Schläge; der Schluss zu R1 in Abschnitt 12.3 lautet richtig: ein hörbarer Gewinn an Qualität ist unwahrscheinlich; die Reihenfolge in Abschnitt 12.5 ist durch die Rückmeldung vom 7.12. ersetzt. **Überholt:** Die Abschnitte 4 und 8 zur Kohorte. Die Betreuung hat am 6.12. entschieden, dass alle zehn Sitzungen in die Hauptauswertung eingehen. Diese Datei hieß bis zur Übergabe `RUECKMELDUNG_20261206.md`.

Rückmeldung vom 6. Dezember 2026. Geprüfter Stand: Commit `19a3344` vom 5. Dezember, Thesis im Ordner `overleaf/` auf `f9aca6b` vom 5. Dezember, 19:02 Uhr. Bezug: [Rückmeldung vom 25.11.](./RUECKMELDUNG_20261125.md), [Notiz zum Probelauf](./PROBELAUF_20261126.md) und dein [Abschlussaudit](../docs/REVIEW_JP_ABSCHLUSSAUDIT.md). Einstieg in alle Review-Dokumente: [README](./README.md).


## 1. Kurzfassung

Die Zahlen der Thesis stimmen mit Code und Belegen überein. Alle acht Zeilen des Hörversuchs samt Intervallen und alle Werte der Controller-Tabelle habe ich nachgerechnet. Der Text ist an den Stellen vorsichtig, an denen das Review vom 13.11. Fehler gefunden hatte.

Ein Punkt ist nicht in Ordnung, und er betrifft jede Zahl des Hörversuchs:

1. **Die Auswertung rechnet mit zehn Sitzungen. Zwei davon sind die Probeläufe vom 26.11.** Die Betreuung hat sie am 26.11. der Probe zugeordnet und am 28.11. von der Auswertung ausgeschlossen. Du hast sie am 2.12. selbst wieder zugelassen. Eine der beiden Personen ist die Betreuung.
2. **Die Zahl der Starts stimmt nicht.** Die Thesis nennt 16. Darin stecken die drei Starts vom 26.11., und ein Start vom Endtag fehlt.
3. **Der Methodenteil beschreibt die Kohorte nicht.** Zulassung, Vorwissen und frühe Entblindung stehen nur in der Diskussion.

Dazu kommen drei kleine Punkte (Abschnitt 6). Unabhängig vom Hörversuch ist die Arbeit als Text schwer zu lesen: zwei Abbildungen, keine Definition der Verlustfunktion, Sprache eines Prüfprotokolls (Abschnitt 11). Aus dem Code kommen drei weitere Punkte: Die Oberfläche sucht Stellen mit der Regel und nicht mit der gelernten Metrik, der Maßstab für die Controller-Ergebnisse steht in deiner Matrix und fehlt in der Arbeit, und Augmentierung und Architektur sind im Methodenteil unvollständig (Abschnitt 12). Offen bei der Betreuung ist weiter die Frage zur Aufgabenstellung (Abschnitt 8).

## 2. Wie geprüft wurde

| Marke | Bedeutung |
|---|---|
| **[C]** | von mir selbst im Code oder Text gelesen |
| **[M]** | von mir ausgeführt und gerechnet, siehe [Testläufe](./TESTLAEUFE.md), Nr. 38 bis 43 |
| **[B]** | aus deinen versionierten Belegen, nicht neu gerechnet |
| **[D]** | nur laut Doku |

Stand der ersten Fassung, vollständige Liste nach dem zweiten Durchgang in Abschnitt 12.1. Gelesen **[C]**: `src/evaluation/p12_descriptive.py`, `p12_report.py` und `recording_groups.py` vollständig, `hoertest/PROTOKOLL.md`, die P12-Übergabe, dein Abschlussaudit, aus der Thesis die Kurzfassung, die Abschnitte zu Controllern, Objective und Hörversuch in Kapitel 3, die Kapitel 5 bis 7 und den Anhang.

Nicht ausgeführt: die Testsuite. Die Review-Umgebung liegt auf dem Mac, diese Runde lief in einer Linux-Umgebung ohne PyTorch. Details in Abschnitt 9.

Die privaten Daten unter `output/` und die Antwortdatenbank habe ich nicht gesehen. Einzelne Wertungen kenne ich nicht.

## 3. Was stimmt

- **Hörversuch, alle acht Zahlen [M].** Aus den sechs Zellmitteln je Paar in der Anhangstabelle `tab:appendix-listening-cells` ergeben sich mit eigenem Code: Selektormittel 4,73 / 4,27 / 4,51, H1 +0,46, gewählt minus Zufall −0,01, direkt minus Equal Power −0,04, Betragsdifferenz −0,02. Die vier Intervalle kommen mit 10.000 Ziehungen der sieben Paare und Seed 20261121 auf zwei Stellen genau heraus: [−0,12; +1,14], [−0,42; +0,32], [−0,20; +0,19], [−0,14; +0,33]. Mit zwei anderen Seeds ändert sich höchstens die zweite Stelle um 0,02. Auch die Einzelaussagen stimmen: P01 +2,30, P03 −0,50, P09 −0,45, fünf von sieben Paaren mit Vorsprung der gelernten Stelle.
- **Controller-Tabelle `tab:results-paired-controls` [M].** Alle 35 Werte gegen `docs/masterarbeit/review_jp_20261118/p06_run02/matrix.csv`: E, F, M, D und S−M stimmen in jeder Zeile, ebenso 0,41502 ± 0,00039 für R1 und 0,33142 ± 0,00673 für R2.
- **Auswertungscode gegen Protokoll [C].** Gewichtung erst je Paar, dann gleich über Paare; Betragsbildung nach der Mittelung in jeder Ziehung (`p12_descriptive.py:29-34`, `:210-220`, `:300-304`); Bezugswert −0,3 (`:23`); Umrechnung alter 0-bis-100-Eingaben (`:113-114`).
- **Methodenteil gegen Code [C].** Gewichte der beiden Verlustfunktionen (`src/control/differentiable.py:84-92`, `:124-128`), Lernrate, Weight Decay, Batchgröße, Patience, Mindestverbesserung und Clipping (`src/ml/runner.py:72-77`), Ducking-Grenze 0,75 (`src/ml/model.py:86`). Die Schrittgrenze 0,099644 bei 32 Stützstellen habe ich nachgerechnet.
- **Die Befunde vom 13.11. sind im Text angekommen [C].** Der alte TCN startet nicht bei Equal Power und gibt für alle 50 Stellen dieselbe Kurve aus. Das Ducking ohne Stems wirkt auf das Mittenband. Die vier Pfade werden nicht gegeneinander gereiht. Kein Satz behauptet, dass ein Controller hörbar besser mischt.
- **Die Auswertung kann jetzt Sitzungen gezielt ausschließen [C].** `p12_report.py:42-45` nimmt Sitzungskennungen mit Grund an, darunter `pilot` und `design knowledge`. Das war der offene Punkt aus der Entscheidung vom 28.11.

## 4. Befund 1: Die Kohorte

### Was vorliegt

- 26.11., Notiz zum Probelauf, Abschnitt 2, im Repository seit `94d1126`: „Beide Personen kennen die Clips und nehmen an der Erhebung nicht teil.“ **[C]**
- 26.11., dein eigenes Journal: „Beide Personen und ihre Wertungen scheiden für die Haupterhebung aus.“ (`docs/Bemerkungen.md:318`, ebenso `docs/STATUS.md:63-65`) **[C]**
- 28.11., Entscheidung der Betreuung: Die Plätze 0 bis 2 werden nicht ausgewertet (Rückmeldung vom 25.11., Abschnitt 10). **Dieser Nachtrag war bis heute nur lokal bei der Betreuung gespeichert und nicht übergeben.** Das ist unser Versäumnis.
- 2.12., dein Journal: „Der Autor hat die zwei vollständigen Vorab-Sitzungen mit den endgültigen Clips für die Auswertung zugelassen.“ (`docs/Bemerkungen.md:186`) Am selben Tag hast du den Zwischenstand entblindet (`:163-169`). **[C]**
- Der Lauf, aus dem die Zahlen der Thesis stammen, ruft die Auswertung ohne Ausschlüsse auf: `src/evaluation/p12_report.py:230`. Der Weg mit Ausschlüssen (`:266-268`) wurde nicht benutzt. **[C]**

### Warum das zählt

Die Zuordnung zur Probe stand fest, bevor eine Wertung angesehen wurde. Die Zulassung kam danach und von dir als Autor. Unabhängig von der Absicht ist das eine nachträgliche Änderung der Stichprobe durch die Person, die das Ergebnis berichtet. Dazu kommt: Eine der beiden Personen ist die Betreuung und kennt Design und Hypothesen.

### Wie groß der Effekt ist

Dein Abschlussaudit nennt die Zahlen ohne die beiden Sitzungen (`docs/REVIEW_JP_ABSCHLUSSAUDIT.md:243`) **[B]**:

| Kontrast | zehn Sitzungen | acht Sitzungen |
|---|---:|---:|
| H1, gelernt minus Regel | +0,46 | +0,375 |
| gewählt minus Zufall | −0,01 | −0,089 |
| direkt minus Equal Power | −0,04 | −0,101 |
| Betragsdifferenz | −0,02 | −0,012 |

Die Aussage der Arbeit ändert sich nicht: H1 positiv mit breitem Intervall, die beiden anderen Kontraste nahe null. Intervalle, Korrelationen, Zellmittel und die Besetzung der Schnitte für acht Sitzungen kenne ich nicht. Diese Rechnung steht nur im Audit, nicht in der Thesis. Dort gibt es nur das Weglassen je einer Sitzung (`05_results.tex:174`).

### Was zu tun ist (Pflicht, vorbehaltlich Abschnitt 8)

1. Hauptauswertung mit den acht Sitzungen der Erhebung. Die Plätze 0 und 2 bekommen den Ausschlussgrund `pilot`, Platz 1 ist ohnehin unvollständig. Der Lauf muss das im Abschlussnachweis festhalten. Der jetzige Sonderweg `confirmed-20261205` bindet einen festen Nachweis ohne Ausschlüsse (`p12_report.py:24`, `:203`); dafür braucht es einen neuen datierten Einstieg oder ein Feld für Ausschlüsse.
2. Die Auswertung mit zehn Sitzungen bleibt als ausgewiesene Zusatzrechnung in der Arbeit, mit einem Satz zur Herkunft der beiden Sitzungen.
3. Im Text ändern sich: Kurzfassungen (`00_abstractEnglish.tex:4` und die deutsche), `01_introduction.tex:39`, `05_results.tex:121`, `:147`, die Tabelle der Kontraste (`tab:results-listening-contrasts`) mit Unterschrift, `:165`, `:174`, die Tabelle der Korrelationen (`tab:results-listening-rho`), die Abbildung `fig:results-pair-contrasts` mit Unterschrift, `06_discussion.tex:7`, `:9`, `:18`, `:34`, `:40`, `07_conclusion.tex:6-8`, die Anhangstabelle `tab:appendix-listening-cells` mit Unterschrift („ten ratings“).
4. Die Diskussion nennt weiter die frühe Entblindung am 2.12. Sie nennt zusätzlich, dass die Betreuung am Endtag um 16:31 Uhr die Kontraste der acht Sitzungen gesehen hat (Testlauf 36). Danach kam nur noch ein Start ohne Abgabe.

## 5. Befund 2 und 3: Starts und Methodenteil

**Starts.** `05_results.tex:121` schreibt „Of 16 session starts, ten ended in submission“ und „Six incomplete sessions“. Nach den Abzügen der Betreuung vom 4. und 5.12. (Testläufe 36 und 37) gilt für die Erhebung ab dem 27.11.: 14 Starts, 8 Abgaben, 6 unvollständig. Darin ist Platz 16 enthalten, gestartet am Endtag um 17:05 Uhr, ohne Abgabe. Dein Bestand hat die Prüfsumme des Abzugs vom 2.12. (`docs/Bemerkungen.md:161`) und enthält diesen Platz nicht **[B]**. Den Abzug vom 5.12. bekommst du von der Betreuung. Die Kontraste ändert er nicht.

**Methodenteil.** Der Abschnitt zum Hörversuch in Kapitel 3 (`03_mainPart.tex:269-284`) sagt nicht, wer eingeladen war, wann die Erhebung lief, dass es einen Probelauf mit dem endgültigen Material gab und nach welcher Regel Sitzungen eingehen. `:282` schreibt nur „conditional on the submitted sessions“. Ein Leser erfährt die Abweichungen erst in `06_discussion.tex:34`. Pflicht: drei bis vier Sätze im Methodenteil zu Zeitraum, Probelauf, Ausschlussregel und Zeitpunkt der Entblindung.

## 6. Kleinere Punkte

| Nr. | Punkt | Fundstelle | Einordnung |
|---|---|---|---|
| 1 | In der Tabelle `tab:results-paired-controls` sind die Zeilen „R1 Legacy“ und der R1-Lauf mit Equal-Power-Start und Seed 20260926 derselbe Trainingsausgang: M = 0,41520835 in beiden, S = 0,42382485 in beiden **[M]**. Der Satz „for the original MLP and all three repeat runs“ zählt ihn doppelt. Es sind drei unabhängige Läufe, nicht vier. | `p06_run02/matrix.csv:5`, `:14`; `05_results.tex:80` | benennen, ein Satz |
| 2 | Der Anhang verweist für den Ablauf auf `hoertest/PROTOKOLL.md`. Dort steht noch die Skala 0 bis 100 (`:13`). Die Arbeit berichtet 1 bis 7. Der Nachtrag `hoertest/BEWERTUNG_20261125.md` fehlt im Verzeichnis des Anhangs. | `A0_appendixA.tex:14` | ergänzen |
| 3 | Die Arbeit sagt nirgends, wie stark sich das Audio eines trainierten Controllers von Equal Power unterscheidet. **Korrigiert am 6.12.:** In der ersten Fassung stand hier, gemessen seien nur die August-Läufe. Das war falsch. Deine eigene Matrix enthält die Werte für alle aktuellen Läufe, siehe Abschnitt 12.3. Ebenso fehlt die Zahl der Kanäle, die für alle Beispiele gleich sind (13 von 54 im alten Datensatz). | `sec:results-controller`, Kapitel 3 | berichten, die Zahlen liegen vor |

## 7. Zu deinem Abschlussaudit

Das Audit ist gründlich und nennt seine Grenzen. Drei Anmerkungen:

- Es führt die Zulassung der Erstabgaben als „bleibende Verfahrensabweichung“ (Zeilen 56, 190, 213). Es ordnet sie nicht als Widerspruch zur Zuordnung vom 26.11. ein. Das ist der Kern von Befund 1.
- F16-2 (Aufgabenstellung) und F16-6 (menschliche Prüfungen) stehen richtig als offen. F16-6 kannst nur du schließen: GUI-Durchlauf, Anhören beider Kanten des Drei-Song-Exports, Mitzählen bei P02 und P07.
- F16-7 (Sichtungsmaterial mit dem alten Kopf) und F16-8 (Ursache der Differenz 63,51 gegen 63,59 %) habe ich nicht nachgeprüft **[D]**. Für F16-8 steht der alte Satz noch in `05_results.tex:112`.

## 8. Entscheidungen der Betreuung

Vorschlag, noch zu bestätigen:

- Die Entscheidung vom 28.11. gilt weiter: Hauptauswertung ohne die Plätze 0 bis 2. Die Rechnung mit zehn Sitzungen ist Zusatz.
- Der Endtag umfasst den ganzen 4.12. Platz 16 zählt als Start.

Weiter offen:

- Die Frage zur Aufgabenstellung aus der Rückmeldung vom 22.11., Abschnitt 9 (mehrere Beispiel-Mashups, Korrekturaufwand, Nutzbarkeit für Tanz). Dein Audit führt sie als F16-2.

## 9. Was nicht geprüft werden konnte

- **Testsuite auf `19a3344`.** Nicht gelaufen. `review_jp/.venv` ist eine macOS-Umgebung, und in der Linux-Umgebung dieser Runde ließ sich PyTorch nicht installieren. Schon der Import von `tests/test_p12_report.py` braucht über `src/features/__init__.py` PyTorch. Das muss auf dem Mac nachgeholt werden.
- **Alles unter `output/`.** Endbericht, Abschlussnachweis, Einzelwertungen, die Zahlen für acht Sitzungen jenseits der vier Kontraste.
- **Parameterzahlen** der Modelle: in der ersten Fassung als ungeprüft geführt, inzwischen aus der Architektur im Code nachgerechnet, alle fünf stimmen (Abschnitt 12.1, Testlauf 43) **[M]**.
- **Zählzeiten.** „nine of the 21 selected handovers“ (`06_discussion.tex:36`) stammt aus `scripts/audit_run03_zaehlraster.py`. Das Skript braucht die privaten Daten. Ich habe nur den Anfang gelesen.
- **Kapitel 1, 2 und 4** der Thesis habe ich nur stellenweise gelesen. Literaturangaben habe ich nicht geprüft. Ein PDF lag nicht vor.
- **Retrieval-Tabelle `tab:results-continuation`.** Nicht neu gerechnet. Die Intervalle hatte ich in Testlauf 19 nachgerechnet, die übrigen Werte sind **[B]**.

## 10. Was aus den früheren Rückmeldungen weiter gilt

- Rückmeldung vom 22.11., Abschnitt 8: die Tabelle „umsetzen oder benennen“.
- Rückmeldung vom 25.11., Abschnitt 10: alle Entscheidungen, einschließlich der Nachträge vom 28.11.

## 11. Die Thesis als Text: Aufbau, Abbildungen, Verständlichkeit

Nachtrag vom selben Tag. Gelesen **[C]**: beide Kurzfassungen, Kapitel 1 bis 7 und den Anhang vollständig. Beide Abbildungen habe ich als Bild angesehen. In der Prüfumgebung fehlen `biblatex` und die deutsche Silbentrennung. Mit einem Platzhalter für die Zitate ließ sich die Arbeit trotzdem setzen (Testlauf 43): 72 Seiten ohne Literaturverzeichnis, keine überbreite Zeile außer auf der Titelseite, die erste Abbildung steht auf Druckseite 27. Das Literaturverzeichnis im Satz und die Literaturangaben selbst sind nicht geprüft.

### Urteil

Inhaltlich ist die Arbeit ehrlich und genau. Jede geprüfte Angabe stimmt mit dem Code überein (Abschnitt 3, dazu Testlauf 42). Als Text ist sie in diesem Stand schwer zu lesen. Sie ist für jemanden geschrieben, der das Repository kennt und jede Aussage anzweifelt. Ein Prüfer, der das System nicht kennt, erfährt spät und nur in Bruchstücken, was gebaut wurde, wie es aussieht und wie es klingt.

### Die größten Hebel

| Nr. | Befund | Fundstelle | Was zu tun ist |
|---|---|---|---|
| 1 | **Zwei Abbildungen in der ganzen Arbeit.** Eine zeigt den Datenfluss beim Training, eine die Kontraste des Hörversuchs. Keine einzige zeigt das Ergebnis des Systems: keine Mischkurve, kein Übergang als Wellenform oder Spektrogramm, kein Energieverlauf. | `04_implementation.tex:14`, `05_results.tex:169` | Mindestens: (a) Geometrie eines Übergangs mit Stelle A, Stelle B, Brücke und Kontext; (b) die Fortsetzungsaufgabe mit Anfrage, Lücke und Antwort; (c) Kurven eines Übergangs für Equal Power, feste Kurve, Modell und direkte Optimierung; (d) Energieverlauf mit Zielform; (e) Lernverläufe; (f) Oberfläche des Hörversuchs; (g) Oberfläche des Programms. Für (c) und (d) gibt es Vorlagen unter `review_jp/plots/`. Unter `docs/figures/flowcharts/` liegen außerdem 23 fertige Abbildungen von dir, darunter die Gesamtpipeline (01), der feste TCN/BiLSTM (07), Energie- und Randterm der Verlustfunktion (18) und die Vocal-Terme (21). Keine davon steht in der Arbeit. |
| 2 | **Die Verlustfunktion ist nicht definiert.** Kapitel 3 gibt die Gewichte in einer Tabelle und beschreibt die Terme in zwei Sätzen. Der Energie-Term hat Gewicht 1 und trägt laut Kapitel 5 den größten Teil der Unterschiede. Seine Formel und seine Zielform stehen nirgends. Dasselbe gilt für Rand-, Transienten- und Vocal-Terme. | `03_mainPart.tex:199-229`, `04_implementation.tex:285` | Jeden Term mit Formel, Zielgröße und Einheit angeben, den Energie-Term mit Skizze. Ohne das lassen sich Kapitel 5.5 und F3 nicht nachvollziehen. |
| 3 | **Die Oberfläche kommt nicht vor.** Das Wort „GUI“ fällt in den Kapiteln 1 bis 7 nicht, „interface“ dreimal in einem Unterabschnitt. Die Aufgabenstellung nennt die Oberfläche ausdrücklich. | `04_implementation.tex:393-414` | Ein Abschnitt mit Bildschirmfoto: was die Nutzerin auswählt, was sie hört, was sie exportiert. Die Oberfläche ist vorhanden und umfangreich, siehe Abschnitt 12.2. Hängt an der offenen Frage zur Aufgabenstellung (Abschnitt 8). |
| 4 | **Sprache eines Prüfprotokolls.** In den Kapiteln 1 bis 7 stehen 39-mal „SHA“, 33-mal „manifest“, 27-mal „protocol“, 23-mal „contract“ **[M]**. Dazu interne Namen ohne Einführung für den Leser: R1 bis R4, P01 bis P10, format 1 und 2, v4 und v5, `feature_baseline_v3`, `tcn_bilstm_transition_control_v1`. Sätze wie „Strongest evidence in this checkout“, „A manual acceptance test of the interface has yet to be documented“ und „formal acceptance of the remaining assignment scope is undocumented“ gehören in ein Projektjournal. | `04_implementation.tex:38-58`, `:414`, `06_discussion.tex:47` | Herkunftsnachweise in den Anhang. Im Fließtext eine Bezeichnung je Sache, beim ersten Auftreten erklärt. Projektstand und Abnahme aus dem Text nehmen. |
| 5 | **Zu viele Verneinungen.** 84-mal „not“ und 14-mal „cannot“ in den Kapiteln 1 bis 7 **[M]**. Die Grenzen der Aussagen stehen in 3.1, 3.3, 3.9, 3.10, 5.1, 5.3, 6.4, 6.5 und 6.6, oft mit demselben Inhalt. Der Leser erfährt häufiger, was ein Ergebnis nicht zeigt, als was es zeigt. | `03_mainPart.tex:4-13`, `:287-306`, `05_results.tex:4-9`, `06_discussion.tex:31-54` | Jede Grenze einmal nennen, an der Stelle des Ergebnisses. Kapitel 6.4 fasst zusammen. Positiv formulieren, was gemessen wurde. |
| 6 | **Die Einleitung führt nicht.** Die Leitfrage im Zitatblock ist ein Satz, den man zweimal lesen muss. Titel und Aufgabenstellung sprechen von selbstüberwachtem Lernen für Übergänge, die Leitfrage vergleicht Stelle und Kurve. Der Abschnitt „Approach and Contributions“ zählt Ergebnisse auf und keine Beiträge. Ein Überblick über die Kapitel fehlt. | `01_introduction.tex:18-22`, `:34-41` | Leitfrage in einfachen Worten. Drei bis vier Beiträge als Liste. Ein Absatz zum Aufbau. Ergebniszahlen gehören in Kurzfassung und Kapitel 5. |
| 7 | **Die Kurzfassung sagt nicht, was BeatBridge ist.** Sie beginnt mit einer Frage und nennt danach rund zwanzig Zahlen. Aufgabe, System und Schluss fehlen. | `00_abstractEnglish.tex`, `00_abstract.tex` | Zwei Sätze Aufgabe und System, drei Sätze Ergebnis mit höchstens vier Zahlen, ein Satz Schluss. |
| 8 | **Kapitel 3 und 4 überschneiden sich.** Die Kosinus-Sinus-Gewichte stehen dreimal als Gleichung, Rasterabgleich, Tempoangleichung, Renderer und Controller werden in beiden Kapiteln beschrieben. | `03_mainPart.tex:163`, `:238`, `04_implementation.tex` (Zwei-Band-Renderer) | Kapitel 3 erklärt die Methode, Kapitel 4 nur, was die Umsetzung darüber hinaus festlegt. Am deutlichsten in `04_implementation.tex:118-150` (Merkmale: 54 Kanäle, 16 globale Werte, T = 8L, ungültige Phrasenkanäle, beide Trennmodelle, fast wörtlich wie in Kapitel 3) und `:338-342` (Ablauf des Hörversuchs, zum dritten Mal). Die Liste in `:183-193` ist eine Aufzählung von Arbeitsschritten und kein Algorithmus. |
| 9 | **Ergebnisse ohne Maßstab.** Die Verluste stehen mit fünf bis sechs Nachkommastellen da. Was eine Differenz von 0,01 für das Audio bedeutet, sagt die Arbeit nicht. Tabelle `tab:results-paired-controls` verlangt, fünf Buchstaben und zwei Startverträge im Kopf zu behalten. | `05_results.tex:42-45`, `:61-78` | Drei Nachkommastellen. Ein Satz oder eine Abbildung, die einen Verlustunterschied in dB oder als Kurvenunterschied zeigt. Die Tabelle als Abbildung mit einer Zeile je Pfad. |

### Kleinere Punkte

- Der zitierte „Hein“ ist Michael Hein aus Princeton (`bibliography.bib:142-149`). Bei einem Autor namens Maximilian Hein liest man „In his undergraduate thesis, Hein predicts …“ (`02_relatedWork.tex:28`) als Selbstzitat. Vornamen oder Ort ergänzen.
- Überschriften in Kapitel 2 in Satzschreibung, sonst in Titelschreibung.
- `meta.tex`: `\studyProgram{}` ist leer.
- Kapitel 2 hat das Label `sec:related_work`, die anderen Kapitel `ch:…`.
- Für das erste MLP ist der beste Stand Epoche 1 (`05_results.tex:42`). Das ist ein Ergebnis und verdient einen Satz: Das Netz verbessert sich nach der ersten Epoche nicht mehr.

### Was gut ist

- Kapitel 2 ist klar gegliedert und ordnet jede Arbeit nach Aufgabe, Aufsicht, Ausgabe und Bewertung ein. Die Abgrenzung zu DJTransGAN, DJ AI und Fedorishin et al. ist sauber.
- Die Motivation in 1.1 ist anschaulich und vom Tanz her gedacht.
- Die Arbeit behauptet nichts, was die Daten nicht tragen. Negative Ergebnisse stehen offen da.
- Die Angaben zum Training in Kapitel 4 stimmen mit dem Code: eingeschränktes Laden der Checkpoints (`src/ml/runner.py:363`, `vocal_runner.py:299`, `variable_runner.py:740`), deterministische Algorithmen mit Warnung auf CUDA (`runner.py:407`), W&B standardmäßig aus (`src/ml/wandb_logging.py:68`, `:90`) **[C]**.
- Die Fortsetzungsaufgabe in 3.5 ist verständlich beschrieben, einschließlich der Auswahlregeln.

### Dein nächster Schritt

Zuerst die Abbildungen (Nr. 1) und die Definition der Verlustfunktion (Nr. 2). Beides macht die Arbeit für einen Außenstehenden lesbar, und beides lässt sich aus vorhandenem Material bauen. Danach Einleitung und Kurzfassung (Nr. 6 und 7), dann das Kürzen (Nr. 4, 5 und 8).

## 12. Zweiter Durchgang: Aufgabenstellung, Thesis und Code vollständig

Nachtrag vom selben Tag, nach einem zweiten Durchgang in fester Reihenfolge: Aufgabenstellung, Thesis ohne Auslassung, tragende Module des Codes, danach diese Rückmeldung Satz für Satz gegen Text und Code.

### 12.1 Was gelesen wurde und was an dieser Rückmeldung falsch war

Gelesen **[C]**:

- Aufgabenstellung (`angepasste_aufgabenstellung_masterarbeit.pdf`, drei Seiten).
- Thesis: alle Kapitel und der Anhang vollständig und ungekürzt.
- Code, vollständig: Verlustfunktionen und ihre Hilfsfunktionen (`src/control/differentiable.py:80-140`, `:585-802`, `:1107-1352`), beide Renderer für Zwei-Band und Full-Band (`:143-251`, `:390-440`), alle drei Modelle (`src/ml/model.py`), `src/ml/control_initialization.py`, `src/ml/training.py`, die Fortsetzungsmetrik mit Training, Stichprobe und Anwendung (`src/ml/p09_metric.py`, `p09_train.py`, `p08_contrastive.py`, `src/features/p08_pairs.py`, `src/ranking/continuation.py`), die MERT-Kodierung (`src/features/p07_mert.py`), die Controller-Diagnose (`src/evaluation/controller_baselines.py`, `controller_response.py`), `src/tempo/cue_alignment.py`, `src/mashup.py`.
- Code, in Teilen: `src/features/contract.py:1-212`, `src/features/p08_windows.py:40-105`, die Cue-Suche der Oberfläche (`src/gui/transition_builder.py:325-400`) und ihre Bedienelemente per Suche.
- Nicht gelesen: `runner.py`, `vocal_runner.py`, die Module des variablen Pfads, `extract_track.py`, `dataset_export.py`, `candidates/generation.py`, `feature_baseline.py` und `pre_analysis.py` (dort nur einzelne Konstanten per Suche), `p10_*`, `p11_*`, `hoertest/`, der Rest der Oberfläche. `differentiable.py`, `extract_track.py` und `contract.py` sind seit dem Code-Review vom 13.11. unverändert **[M]**.

Fehler in den Abschnitten 1 bis 11, die ich korrigiert habe:

1. Abschnitt 6, Nr. 3: „Gemessen sind bisher nur die August-Läufe.“ Falsch. Die Werte stehen in deiner Matrix (12.3).
2. Abschnitt 9: Die Parameterzahlen waren als ungeprüft geführt. Sie lassen sich aus dem Code nachrechnen und stimmen: 10.394, 20.821, 1.013.226, 108.288, 459.533.
3. Abschnitt 11: „nach dem ersten Schritt“ muss „nach der ersten Epoche“ heißen.
4. Abschnitt 11: „Ein PDF konnte ich nicht bauen.“ Mit einem Platzhalter für die Zitate ging es.
5. Abschnitt 11, Nr. 3: Die Zeile klang, als fehle die Oberfläche. Sie fehlt nur im Text. Im Code ist sie da (12.2).

Bestätigt hat sich: Die Arbeit beschreibt den Code richtig. Ich habe keine Angabe gefunden, die dem Code widerspricht. Was folgt, sind Auslassungen.

### 12.2 Befunde aus Code und Aufgabenstellung

| Nr. | Schwere | Befund | Fundstelle | Einordnung |
|---|---|---|---|---|
| 1 | Hoch | **Die Oberfläche sucht Übergangsstellen mit der handgebauten Regel, nicht mit der gelernten Metrik.** „Beste Cuepoints in Bereichen suchen“ ruft `rank_candidates` auf. Die Fortsetzungsmetrik kommt im gesamten Ordner `src/gui/` nicht vor. Sie läuft nur im Batch auf der Kommandozeile und verlangt dort eine GPU mit bfloat16. Szenario: Eine Nutzerin lädt zwei Songs, markiert Bereiche und lässt suchen. Sie bekommt die Stelle der Regel. Die Aufgabenstellung verlangt einen Prototyp, der „mögliche Übergänge mithilfe einer KI-basierten Metrik bewertet“. Die Arbeit sagt nicht, welcher Ranker in der Oberfläche läuft. | `src/gui/transition_builder.py:344`, `:392`; `src/ranking/continuation.py:144-147`; `04_implementation.tex:393-414` | Pflicht: im Text klar sagen. Anbinden nur, wenn die Betreuung es verlangt (Abschnitt 8). |
| 2 | Mittel | **Die Oberfläche lässt geschätzte Raster zu.** Die Arbeit schreibt, Kandidaten mit Fallback-Raster würden standardmäßig abgelehnt. Das gilt für den Batch. Die Oberfläche setzt `approximate_grid_policy="allow"` und bewertet höchstens 400 gleichmäßig ausgedünnte Kandidaten. | `transition_builder.py:373`, `:381-388`; `03_mainPart.tex:82`, `04_implementation.tex:87` | benennen |
| 3 | Mittel | **Die Augmentierung fehlt im Methodenteil.** Die Arbeit erwähnt nur, dass „augmented versions“ im selben Split bleiben. Im Code hat jede Trainingsaufnahme zwei weitere Fassungen (`warm_room`, `bright_room`: zwei Glockenfilter, kurzer Raum, Pegel), und Anfrage und Antwort können aus verschiedenen Fassungen stammen. Das ist die Maßnahme gegen das Wiedererkennen derselben Produktion und gehört zur Deutung von Recall@1. Ebenso fehlt die Obergrenze von 64 Anfragen je Aufnahmegruppe. | `src/features/p07_audio.py:28-33`; `src/ml/p08_contrastive.py:31-35`; `src/features/p08_pairs.py:24`, `:137`; `03_mainPart.tex:148` | Pflicht, drei Sätze |
| 4 | Mittel | **Die zweite vorab festgelegte Kontrolle wird ohne Zahl berichtet.** Kapitel 3 legt zwei Kontrollen fest: entfernte Stelle derselben Aufnahme und Intro gegen Drop. Kapitel 5 nennt 81,99 % für die erste und danach 76,94 % für eine dritte, zusätzliche Kontrolle. Der Wert für Intro gegen Drop steht nur in deinem Audit (85,02 %) **[B]**. | `03_mainPart.tex:150`; `05_results.tex:114`; `docs/REVIEW_JP_ABSCHLUSSAUDIT.md:29` | ergänzen |
| 5 | Mittel | **Die gelernte Metrik gilt nur für vier Takte.** Der Ranker bricht bei jeder anderen Länge ab. Die Aufgabenstellung nennt Übergänge von 1 bis 4 Takten. Baselines, Oberfläche und Export decken 1 bis 4 Takte ab, die Controller 4 beziehungsweise 2, 4, 6 und 8. Kapitel 1.4 nennt nur die Längen der Controller. | `src/ranking/continuation.py:95-96`; `src/mashup.py:96-97`; `transition_builder.py:796`; `01_introduction.tex:46` | benennen, als Tabelle „Länge je Baustein“ |
| 6 | Niedrig | **Der Monotonie-Term ist durch die Bauart der Kurven in allen Pfaden null.** Mix- und Bass-Kurve sind überall streng monoton konstruiert, auch im TCN (`src/ml/model.py:388-407`). Die Tabelle der Gewichte führt den Term mit 0,10, ohne das zu sagen. Der Glättungsterm misst die Abweichung von gleichmäßigen Schritten, sein Optimum ist im Zwei-Band-Pfad genau Equal Power. Transienten- und Vocal-Rand-Term sind linear in der Übergaberate. | `src/control/differentiable.py:648-661`, `:1147-1155`, `:1252-1287`; `03_mainPart.tex:199-229` | mit der Definition der Verlustfunktion erledigt (Abschnitt 11, Nr. 2) |
| 7 | Niedrig | **Architektur und Optimierung sind unvollständig angegeben.** Im Code, aber nicht im Text: Das MLP sieht je Schritt nur den Mittelwert zweier benachbarter Halbschläge beider Songs und die 16 globalen Werte, also keinen zeitlichen Zusammenhang (124 Eingänge). Der TCN hat drei Faltungen (64, 128, 128 Kanäle, Kern 3, eine mit Dilatation 2), eine Fusion auf 256 und zwei BiLSTM-Schichten mit 128. Feste Kurve und direkte Optimierung nutzen Adam mit Lernrate 0,06. Für TCN und variablen Pfad sieht der Code ein Aufwärmen der Lernrate über fünf Epochen und eine Halbierung bei Stillstand vor. Ob die berichteten Läufe das nutzten, steht in den Manifesten, die mir fehlen. | `src/ml/model.py:244-273`, `:317-354`; `src/evaluation/controller_baselines.py:68`, `:85`; `src/ml/runner.py:110-121`; `src/ml/variable_runner.py:75-82`; `03_mainPart.tex:159-173`, `:248` | ergänzen; Aufwärmen und Halbierung gegen die Manifeste prüfen |
| 8 | Niedrig | **Der Sequenzexport kann nur Baselines.** Ein trainierter Controller lässt sich in der Vorschau eines Paars hören, aber nicht in den exportierten Mashup schreiben. Die Arbeit sagt das in Tabelle 4.1 und in 4.7.1 richtig, aber leise. | `src/mashup.py:96-97`; `04_implementation.tex:56`, `:404` | in die Grenzen aufnehmen |

Was die Oberfläche kann **[C]**, und was davon in der Arbeit steht: Audiodateien laden, analysieren, eine Sequenz aus mehreren Songs bauen und umsortieren, je Song einen Abschnitt wählen, Wellenform mit Schlägen, Cuepoints per Klick, Suchbereiche per Ziehen, Länge 1 bis 4 Takte, drei Baselines, Auswahl eines trainierten Modells, Rendern mit technischer Bewertung, Vorschau, Export des Mashups (`src/gui/transition_builder.py:612-855`). In der Arbeit stehen dazu drei Absätze in 4.7.1 ohne Bild, und sie beschreiben vor allem den Export. Segmentgrenzen zeigt die Oberfläche nicht an, weil es keine geprüfte Segmentierung gibt. Die Aufgabenstellung nennt sie.

### 12.3 Der fehlende Maßstab steht in deiner eigenen Matrix

`docs/masterarbeit/review_jp_20261118/p06_run02/matrix.csv` enthält je Pfad und Bedingung den Anteil am direkt erreichbaren Gewinn und den Abstand des Audios zu Equal Power. Für vier Takte **[M]**:

| Pfad | Modell: Anteil am Gewinn der direkten Optimierung | Modell: Differenzsignal zu Equal Power | Modell: größte Pegelabweichung je Stelle, Median | Direkte Optimierung: dieselbe Pegelabweichung |
|---|---:|---:|---:|---:|
| R1, Zwei-Band-MLP | 11 bis 12 % | −23 bis −24 dB | 0,4 bis 0,5 dB | 2,4 dB |
| R2, Vocal-MLP | 17 bis 37 % | −17 bis −21 dB | 1,0 bis 1,3 dB | 2,1 dB |
| R3, TCN alt | 41 % | −9 dB | 5,6 dB | 7,1 dB |
| R3, TCN neu | 78 % | −9 dB | 6,4 dB | 7,1 dB |
| R4, variabler TCN | 77 % | −14 dB | 2,0 dB | 2,2 dB |

Diese Spalten gehören in die Tabelle `tab:results-paired-controls` oder in eine Abbildung. Sie beantworten die Frage, die ein Leser bei sechsstelligen Verlusten stellt: Hört man das? Für R1 heißt die Antwort: Das Netz verändert den Pegel um rund ein halbes Dezibel.

Daraus folgt ein Schluss, den die Arbeit nicht zieht. Im Hörversuch stand die direkte Optimierung je Stelle unter Objective v4 im Zwei-Band-Renderer gegen Equal Power, und sie brachte nichts (−0,04 Punkte). Die direkte Optimierung ist das Beste, was diese Verlustfunktion in diesem Renderer hergibt. R1 lernt dieselbe Verlustfunktion im selben Renderertyp und erreicht ein Zehntel davon. Der Hörversuch lief auf anderen Songs und bei 44,1 kHz statt 11,025 kHz, ein Beweis ist das also nicht. Für R1 spricht aber alles dafür, dass Menschen den Controller nicht hören. `07_conclusion.tex:12` schreibt dagegen allgemein, das bleibe offen. Offen ist es für R2 bis R4, die andere Renderer oder Verlustfunktionen nutzen. Die Diskussion sollte das trennen und für v4 sagen: Der Proxy belohnt etwas, das Hörende in diesem Versuch nicht belohnt haben.

### 12.4 Aufgabenstellung gegen Arbeit und Code

| Punkt der Aufgabenstellung | Stand | Beleg |
|---|---|---|
| Titel „KI-gestützte Generierung musikalischer Übergänge für Tanz-Mashups mittels Self-Supervised Learning“ | Die Arbeit trägt einen anderen Titel und stellt eine andere, engere Leitfrage. Die Forschungsfrage der Aufgabenstellung wird nicht wörtlich genannt. | `meta.tex`; `01_introduction.tex:18-22` |
| Mehrere Songs importieren; Tempo, Beats, Bars analysieren | erfüllt | Oberfläche, `src/analysis/` |
| Abschnitte in einer GUI auswählbar | im Code erfüllt, in der Arbeit nicht gezeigt | `transition_builder.py:702` |
| SSL-Repräsentationen lernen oder nutzen | erfüllt: eingefrorenes MERT, darauf trainierte Köpfe | `p07_mert.py`, `p09_metric.py` |
| Metrik zur Bewertung möglicher Übergänge | erfüllt für vier Takte, nur im Batch, nicht in der Oberfläche | 12.2 Nr. 1 und 5 |
| Übergänge automatisch erzeugen und vergleichen | erfüllt im Batch | `src/batch_render.py` |
| 1 bis 4 Takte | Baselines ja, gelernte Teile nein | 12.2 Nr. 5 |
| Harte Schnitte, Crossfades, tempoangepasste Übergänge | erfüllt | `src/cutting/`, `src/tempo/` |
| Mashup als Audiodatei exportieren | erfüllt, nur mit Baselines | 12.2 Nr. 8 |
| GUI: Beats, Bars und Segmentgrenzen anzeigen | Schläge ja, Segmentgrenzen nein | `src/gui/waveform.py:173` |
| Evaluation: Qualität der Repräsentationen, Aussagekraft der Metrik | erfüllt | Kapitel 5.6 |
| Evaluation: Qualität der Übergänge | erfüllt für direkte Optimierung und drei Arten der Stellenwahl, nicht für trainierte Controller | Kapitel 5.7 |
| Evaluation: Vergleich verschiedener Übergangsstrategien | teilweise. Der harte Schnitt wurde bewertet, seine Mittelwerte stehen nirgends in der Arbeit, nur die Zahl der Urteile. | `05_results.tex:121`, `:174`; `A0_appendixA.tex:32-48` |
| Evaluation: manueller Korrekturaufwand; Nutzbarkeit für Tanzperformances; mehrere Beispiel-Mashups | fehlt. Ein Export aus drei Songs, ohne Bewertung. Die Arbeit sagt das selbst. | `06_discussion.tex:47` |

Die Arbeit braucht diese Tabelle selbst, in Kapitel 6 oder im Anhang. Heute steht ihr Inhalt verstreut in Absätzen.

### 12.5 Was sich an der Reihenfolge ändert

1. Verlustfunktion definieren und Abbildungen einsetzen (Abschnitt 11, Nr. 1 und 2). Die Vorlagen liegen im Repository.
2. Die Spalten aus 12.3 in die Ergebnisse, und den Schluss für v4 in Diskussion und Fazit.
3. Oberfläche beschreiben, mit Bild, und sagen, welcher Ranker dort läuft (12.2 Nr. 1).
4. Methodenteil ergänzen: Augmentierung, Obergrenze je Gruppe, Architektur, Optimierer (12.2 Nr. 3 und 7).
5. Tabelle zur Aufgabenstellung (12.4) und Mittelwerte des harten Schnitts.
6. Erst danach Einleitung, Kurzfassung und Kürzen.

# Rückmeldung vom 6. Dezember: Was bis zur Abgabe am 8. Dezember zu tun ist

> **Status:** Momentaufnahme, seit dem 7.12. ersetzt durch die [Rückmeldung vom 7.12.](./RUECKMELDUNG_20261207.md). Diese Fassung ist die Grundlage der Zweitmeinung und bleibt deshalb unverändert stehen. Sie enthält acht Fehler, die im [Abgleich](./zweitmeinung/ABGLEICH_20261207.md), Abschnitt 5, benannt und in der neuen Fassung berichtigt sind: die Zählungen „39-mal SHA“ und „bridge (33-mal)“, der Prüfauftrag zur Lernrate der TCN-Läufe, der Schluss „man hört den Controller nicht“, der Satz „Du musst fast nichts neu zeichnen“, drei Einzelheiten in Abschnitt 5.1, einzelne Fundstellen, das zu breite Urteil „Deine Arbeit stimmt“ und der Vorbehalt zu Hein.

Rückmeldung vom 6. Dezember 2026. Geprüfter Stand: Commit `19a3344`, Thesis im Ordner `overleaf/` auf `f9aca6b` (5.12., 19:02 Uhr). Gelesen wurden die Aufgabenstellung, die Thesis vollständig und die tragenden Module des Codes. Belege und Rechnungen stehen in den [Prüfnotizen](./PRUEFNOTIZEN_20261206.md) und in den [Testläufen](./TESTLAEUFE.md), Nr. 38 bis 44. Einstieg in alle Review-Dokumente: [README](./README.md).

## 1. Das Wichtigste zuerst

**Deine Arbeit stimmt, aber man kann sie schwer lesen.** Jede Zahl und jede Methodenangabe, die ich geprüft habe, passt zu Code und Belegen. Das ist viel wert. Die Arbeit ist aber für jemanden geschrieben, der das Repository kennt und jede Aussage anzweifelt. Deine Gutachter kennen das Repository nicht. Sie wollen wissen: Was war die Aufgabe? Was hast du gebaut? Wie sieht es aus, wie klingt es? Was kam heraus? Darauf antwortet der Text spät, in Bruchstücken und fast ohne Bilder.

**Die Betreuung liest die Arbeit erst, wenn sie für Menschen überarbeitet ist.** Die Lesbarkeit hat deshalb Vorrang vor allen technischen Ergänzungen. Teil 1 dieser Rückmeldung kommt zuerst, Teil 2 danach.

Entscheidungen der Betreuung vom 6.12.2026:

1. Im Hörversuch gehen alle zehn abgegebenen Sitzungen in die Hauptauswertung ein, auch die beiden vom 26.11. Die Zahlen bleiben. Bedingung: Die Arbeit beschreibt die Herkunft dieser beiden Sitzungen offen (Teil 2, Nr. 1).
2. Offene Punkte der Aufgabenstellung werden im Text als Grenze benannt. Umgesetzt wird nur, was schnell geht.
3. Abgabe ist am 8.12.2026.

## 2. Teil 1: Die Arbeit für Menschen lesbar machen (zuerst, rund 10 Stunden)

Ein Gutachter liest zuerst Kurzfassung, Einleitung, Abbildungen und Fazit. Wenn diese vier tragen, trägt die Arbeit. Fang dort an.

### L1. Kurzfassung, Einleitung und Fazit neu schreiben (1,5 Stunden)

Die Kurzfassung beginnt mit einer Frage und nennt danach rund zwanzig Zahlen. Sie sagt nicht, was BeatBridge ist. Die Einleitung nennt unter „Contributions“ Ergebnisse statt Beiträge und hat keinen Überblick über die Kapitel.

So soll es sein:

- **Kurzfassung:** zwei Sätze zu Aufgabe und System, drei Sätze Ergebnis mit höchstens vier Zahlen, ein Satz Schluss. Zum Maßstab, der Anfang könnte so klingen: *“Dancers who build a mashup know which song sections they want. Joining them is the tedious part. BeatBridge is a prototype that suggests where to join two sections and how to mix across the join.”*
- **Einleitung:** die Leitfrage in einem Satz, den man beim ersten Lesen versteht. Dann drei bis vier Beiträge als Liste. Dann ein Absatz, was in welchem Kapitel steht. Die Ergebniszahlen aus Abschnitt 1.3 gehören in Kapitel 5.
- **Fazit:** mit dem Ergebnis in einfachen Worten beginnen, erst danach die Zahlen.

Fundstellen: `00_abstract.tex`, `00_abstractEnglish.tex`, `01_introduction.tex:18-41`, `07_conclusion.tex`.

### L2. Abbildungen einsetzen (2,5 Stunden)

Die Arbeit hat zwei Abbildungen. Die erste steht auf Druckseite 27. Keine zeigt, was dein System erzeugt. Ein Leser, der nie einen Übergang von dir gesehen hat, kann sich nichts vorstellen.

Mindestens diese sechs, jede mit einer Bildunterschrift, die ohne den Fließtext verständlich ist:

1. Das ganze System auf einen Blick, von zwei Songs bis zum exportierten Mashup. Gehört in die Einleitung oder an den Anfang von Kapitel 3.
2. Ein Übergang als Skizze: Stelle A, Stelle B, die Brücke dazwischen, der Kontext davor und danach.
3. Die Fortsetzungsaufgabe: vier Takte Anfrage, vier Takte Lücke, vier Takte Antwort, daneben die falschen Antworten.
4. Das Energieziel der Verlustfunktion als Kurve.
5. Ein echtes Beispiel: Mischkurven und Energieverlauf für Equal Power, feste Kurve, Modell und direkte Optimierung an derselben Stelle.
6. Die Oberfläche als Bildschirmfoto.

Wenn Zeit bleibt: Architektur des TCN, die Seite des Hörversuchs, Lernverläufe.

Du musst fast nichts neu zeichnen. Unter `docs/figures/flowcharts/` liegen 23 Abbildungen von dir (zum Beispiel 01 Gesamtpipeline, 07 TCN, 18 Energie- und Randterm, 21 Vocal-Terme), unter `review_jp/plots/` Kurven und Energieverläufe, unter `docs/masterarbeit/` die Lernverläufe. Prüfe vor dem Einsetzen, ob sie den heutigen Stand zeigen.

### L3. Jeder Abschnitt beginnt mit seiner Aussage (1,5 Stunden)

Heute beginnen viele Abschnitte mit der Tabelle oder mit einer Einschränkung. Der Leser muss das Ergebnis selbst suchen. Dreh die Reihenfolge um: erst die Aussage in einem Satz, dann der Beleg, dann einmal die Grenze.

Beispiel aus Abschnitt 5.4. Heute:

> *“Table 5.1 gives one completed real-data run per controller path. Each row compares its first recorded validation point with its declared best checkpoint. […] The rows use different proxy objectives or renderers, so the loss values are comparable only within each run.”*

Besser:

> *“All four controllers lowered their training loss. The two small networks improved by one and seven percent. The fixed TCN improved most, but it started far from equal power (Table 5.1). The four rows cannot be ranked against each other, because each uses a different loss, renderer or dataset.”*

Dasselbe gilt für Kapitel. Jedes Kapitel bekommt drei bis vier Sätze am Anfang: welche Frage es beantwortet und wie es aufgebaut ist. Kapitel 5 beginnt heute mit „The three comparisons use different references“. Wer F1 bis F3 nicht mehr im Kopf hat, ist hier verloren.

Fundstellen: `05_results.tex:7`, `:32`, `:57-59`, `:91`, `:121`; Anfänge von `03_mainPart.tex`, `04_implementation.tex`, `06_discussion.tex`.

### L4. Ein Wort für eine Sache (1 Stunde)

Dieselbe Sache hat in der Arbeit mehrere Namen. Der Leser hält sie für verschiedene Dinge.

| Gemeint ist | Namen in der Arbeit | Vorschlag |
|---|---|---|
| die gelernte Stellenwahl | learned cue, learned selector, MERT selector, continuation model, continuation ranker, learned metric | *continuation ranker* für das Modell, *learned cue* für die gewählte Stelle |
| die handgebaute Regel | feature rule, rule cue, rule-based, `feature_baseline_v3` | *feature rule* |
| eine Kurve für alle Übergänge | fixed curve, fixed train curve, fixed reference, fitted fixed curve, F | *fixed curve* |
| die beste Kurve für einen Übergang | direct optimisation, directly optimised curve, per-cue fit, D | *per-transition optimum* oder ein anderes Wort, aber nur eines |
| der Bereich, in dem beide Songs klingen | bridge (33-mal), transition window (9-mal), handover (11-mal) | *transition window*, wie in Abschnitt 2.1 eingeführt |

Dazu die Kürzel. R1 bis R4, E, F, M, S, D, „format 1“ und „format 2“, „v4“ und „v5“ sind Namen aus deinem Repository. Ersetze sie in Text und Tabellen durch Wörter. Abschnitt 5.5 verlangt heute, fünf Buchstaben und zwei Startvarianten gleichzeitig im Kopf zu behalten. Schreib stattdessen aus, welche vier Fragen der Vergleich beantwortet:

- Ist das Netz besser als Equal Power?
- Ist es besser als eine einzige Kurve für alle Übergänge?
- Spielt es eine Rolle, für welchen Übergang die Kurve vorhergesagt wurde?
- Wie weit ist es von der besten Kurve für diesen Übergang entfernt?

Fundstellen: `05_results.tex:59-84`, Tabellenköpfe in `tab:results-paired-controls` und `tab:results-training`.

### L5. Verwaltung in den Anhang, Wiederholungen streichen (1,5 Stunden)

In den Kapiteln 1 bis 7 steht 39-mal „SHA“, 33-mal „manifest“, 27-mal „protocol“ und 23-mal „contract“. Das ist die Sprache deines Prüfjournals. Im Hauptteil reicht ein Satz: Jede berichtete Zahl lässt sich auf einen gespeicherten Lauf zurückführen, die Einzelheiten stehen im Anhang.

In den Anhang gehören:

- Abschnitt 3.9 (Reproducibility and Artifact Provenance) bis auf zwei Sätze.
- Abschnitt 5.3 (Verified Technical Constraints) ganz. Beispiel: *“The completed exports establish contract-level checks rather than audible quality. Their manifests record transition lengths, feature dimensions, audio-SHA split assignments …”* Das beantwortet keine Frage des Lesers.
- Die Absätze zu Cache-Adressen, atomarem Schreiben, Lauf-Kennungen und Resume in 4.2.1, 4.5 und 4.6.
- Tabelle 4.1 mit der Spalte „Strongest evidence in this checkout“.

Streichen:

- Sätze über den Stand des Projekts: „A manual acceptance test of the interface has yet to be documented“, „formal acceptance of the remaining assignment scope is undocumented“.
- Wiederholungen. Die Aussage, dass ein niedriger Proxy-Verlust nichts über das Hören sagt, steht mindestens neunmal da (`01:13`, `02:56`, `03:229`, `03:254`, `04:37`, `05:9`, `05:52`, `05:57`, `05:84`). Einmal in Kapitel 3 und einmal in der Diskussion genügt. Die Kosinus-Sinus-Gleichung steht dreimal. Die 54 Merkmale werden in Kapitel 3 und fast wörtlich noch einmal in Kapitel 4 beschrieben.
- Zahlenketten im Fließtext. Ein Satz wie *“The batch enumerated 2,746,846 two- and four-bar rule-based candidates and marked all 321 pairs completed”* gehört in eine Tabelle oder in den Anhang. Faustregel: höchstens drei Zahlen je Absatz.

Die Arbeit sagt häufiger, was ein Ergebnis nicht zeigt, als was es zeigt: 84-mal „not“, 14-mal „cannot“. Formuliere positiv, was gemessen wurde, und nenne jede Grenze einmal an der Stelle des Ergebnisses.

Fundstellen: `03_mainPart.tex:287-294`, `05_results.tex:22-27`, `:18`, `04_implementation.tex:38-58`, `:91-96`, `:118-150`, `:303-311`, `:344-358`, `:414`, `06_discussion.tex:47`.

### L6. Die Oberfläche zeigen und die Verlustfunktion erklären (2 Stunden)

Zwei Dinge fehlen dem Leser ganz.

**Die Oberfläche.** Das Wort „GUI“ kommt in der Arbeit nicht vor. Die Aufgabenstellung nennt sie an drei Stellen. Du hast sie gebaut und zeigst sie nicht. Schreib einen Abschnitt mit Bildschirmfoto: Songs laden, analysieren, Reihenfolge festlegen, Abschnitt wählen, Stellen setzen oder suchen lassen, Länge und Mischart wählen, anhören, exportieren.

**Die Verlustfunktion.** Kapitel 3 nennt die Gewichte und beschreibt die Terme in zwei Sätzen. Der wichtigste Term, das Energieziel, hat keine Formel und kein Bild. Dabei hängt Kapitel 5 an ihm. Erkläre zuerst in Worten, was die Verlustfunktion belohnt: eine Senke von 6 dB in der Mitte des Übergangs, glatte Kurven, keine überlappenden Stimmen. Dann die Formeln. Sie stehen fertig in Abschnitt 5.1 dieser Rückmeldung.

Fundstellen: `04_implementation.tex:393-414`, `03_mainPart.tex:199-229`.

### Probe

Gib Kurzfassung, Einleitung und Fazit jemandem, der das Projekt nicht kennt. Wenn diese Person danach in drei Sätzen sagen kann, was du gebaut und was du herausgefunden hast, ist Teil 1 gelungen.

## 3. Teil 2: Inhaltliche Ergänzungen (danach, rund 5 Stunden)

Diese Punkte sind kurz. Jeder schließt eine Lücke zwischen dem, was du hast, und dem, was im Text steht.

1. **Kohorte des Hörversuchs im Methodenteil beschreiben** (45 min). Zeitraum der Erhebung. Drei Sitzungen vom 26.11. stammen aus einem Probelauf mit dem endgültigen Material. Zwei davon sind mit Zustimmung der Betreuung zugelassen. Eine dieser Personen ist die Betreuung und kannte das Design, nicht die Zuordnung der Clips. Der Zwischenstand wurde am 2.12. entblindet. Dazu die Rechnung ohne die beiden Sitzungen: H1 +0,375, gewählt minus Zufall −0,089, direkt minus Equal Power −0,101, Betragsdifferenz −0,012 (dein Audit, Zeile 243). Heute steht das nur in `06_discussion.tex:34`, der Methodenteil `03_mainPart.tex:269-284` schweigt.
2. **Zahl der Starts** (10 min). Am Endtag kam um 17:05 Uhr noch ein Start ohne Abgabe. Es sind 17 Starts, zehn Abgaben, sieben unvollständige. `05_results.tex:121`.
3. **Mittelwerte des harten Schnitts berichten** (30 min). Die 70 Urteile sind erhoben, in der Arbeit stehen nur ihre Anzahlen. Das ist dein einziges Ergebnis zum Vergleich der Übergangsarten, den die Aufgabenstellung verlangt. Daten in deiner `schnittanker.csv`.
4. **Sagen, wie stark die Controller das Audio ändern** (45 min). Deine Matrix enthält die Antwort, die Tabelle steht fertig in Abschnitt 5.2. Das kleinste Netz ändert den Pegel um ein halbes Dezibel. Verluste auf drei Nachkommastellen kürzen.
5. **Den Schluss für das kleinste Netz ziehen** (30 min). Im Hörversuch brachte die beste Kurve je Übergang unter derselben Verlustfunktion nichts (−0,04 Punkte). Das kleinste Netz erreicht 11 bis 12 % dieser besten Kurve. Für diesen Pfad spricht alles dafür, dass man den Controller nicht hört. Das Fazit schreibt pauschal „remains open“ (`07_conclusion.tex:12`). Offen ist es nur für die drei anderen Pfade. Einschränkung nennen: andere Songs, andere Abtastrate.
6. **Sagen, was in der Oberfläche läuft** (20 min). Die Suche nach Stellen nutzt dort die handgebaute Regel. Die gelernte Stellenwahl läuft nur auf der Kommandozeile, nur für vier Takte, und braucht eine GPU. Die Oberfläche lässt geschätzte Taktraster zu. Der Export schreibt nur die drei einfachen Mischarten. `src/gui/transition_builder.py:344`, `:373`, `:392`; `src/ranking/continuation.py:95-96`, `:144-147`; `src/mashup.py:96-97`.
7. **Tabelle „Aufgabenstellung gegen Arbeit“** (45 min). Je Punkt der Aufgabenstellung: erfüllt, teilweise, offen, mit Verweis. Vorlage in den Prüfnotizen, Abschnitt 12.4. Offen und als Grenze zu nennen: Segmentgrenzen in der Oberfläche, Korrekturaufwand, Nutzbarkeit für Tanz, mehrere bewertete Mashups, gelernte Stellenwahl nur für vier Takte und nicht in der Oberfläche. Dazu die Forschungsfrage der Aufgabenstellung im Wortlaut und ein Satz, warum deine Leitfrage enger ist.
8. **Fortsetzungsaufgabe vollständig beschreiben** (30 min). Es fehlen: die beiden zusätzlichen Fassungen jeder Trainingsaufnahme (Filter, Raum, Pegel) und dass Anfrage und Antwort aus verschiedenen Fassungen stammen können; die Obergrenze von 64 Anfragen je Aufnahme; der Wert der zweiten angekündigten Kontrolle, Intro gegen Drop (85,02 % laut deinem Audit). `03_mainPart.tex:148-150`, `05_results.tex:114`.
9. **Netze und Training vollständig beschreiben** (40 min). Das kleine Netz sieht je Zeitschritt nur den Mittelwert zweier benachbarter Halbschläge beider Songs und 16 globale Werte, also keinen zeitlichen Zusammenhang. Der TCN hat drei Faltungen (64, 128, 128 Kanäle), eine Fusion auf 256 und zwei BiLSTM-Schichten mit 128. Feste und beste Kurve werden mit Adam und Lernrate 0,06 angepasst. Bei den TCN-Läufen wärmt der Code die Lernrate auf und stuft sie bei Stillstand ab; bitte gegen deine Manifeste prüfen und angeben. Am besten als kleine Tabelle. `src/ml/model.py:244-273`, `:317-354`; `src/ml/runner.py:110-121`, `:485-491`.
10. **Acht Kleinigkeiten** (40 min).
    - „for the original MLP and all three repeat runs“ (`05_results.tex:80`): Originallauf und Wiederholung mit Seed 20260926 sind derselbe Trainingsausgang. Es sind drei unabhängige Läufe.
    - Der zitierte Hein ist Michael Hein aus Princeton. Bei deinem Namen liest man das als Selbstzitat, also Vornamen oder Ort ergänzen. Seine Arbeit ist zugangsbeschränkt: „The experiment used one training example“ nur behalten, wenn du es dort gelesen hast (`02_relatedWork.tex:28`).
    - Zehren et al.: „150 EDM tracks“ prüfen (`02_relatedWork.tex:14`). Die arXiv-Fassung nennt 134.
    - Letzter Satz von `05_results.tex:112`: Die Differenz 63,51 gegen 63,59 % wird allein dem „encoder forward pass“ zugeschrieben. Das ist dein eigener offener Befund F16-8.
    - Der Anhang verweist auf `hoertest/PROTOKOLL.md`, dort steht noch die Skala 0 bis 100. `hoertest/BEWERTUNG_20261125.md` ergänzen.
    - `\studyProgram{}` in `meta.tex` ist leer.
    - Überschriften in Kapitel 2 in Satzschreibung, sonst in Titelschreibung.
    - Für das kleinste Netz ist der beste Stand Epoche 1 (`05_results.tex:42`). Ein Satz dazu, dass es sich danach nicht mehr verbessert.

## 4. Was du nicht mehr umsetzt und was nur bei Restzeit

Als Grenze benennen, nicht mehr bauen:

- die gelernte Stellenwahl in der Oberfläche,
- gelernte Stellenwahl für 1 bis 3 Takte,
- Segmentgrenzen in der Oberfläche,
- Messung von Korrekturaufwand und Nutzbarkeit für Tanz,
- ein Hörvergleich zwischen trainiertem Controller und fester Kurve.

Nur wenn Zeit bleibt: zwei weitere Beispiel-Mashups mit anderen Songs exportieren und im Anhang auflisten (rund 1 Stunde). Das deckt „mehrere Beispiel-Mashups“ technisch ab. Eine Bewertung ersetzt es nicht, das im Text so sagen.

Wenn die Zeit nicht für alles reicht: Teil 1 geht vor. Aus Teil 2 sind die Nummern 1, 3, 4, 5 und 7 am wichtigsten.

## 5. Material zum Einsetzen

### 5.1 Die Verlustfunktion, wie sie im Code steht

Quelle: `src/control/differentiable.py:599-691` (v4), `:706-802` (v5), `:1169-1208`, `:1211-1295`. Gewichte in `:84-96` und `:124-128`.

Bezeichnungen: y gerenderte Brücke, a und b die Brücken von A und B, K = 32 Zeitfenster. L_k(x) = 20·log10 der RMS von x im Fenster k über beide Kanäle. p und q sind Mix- und Bass-Kurve an 32 Stützstellen, Δp_k = p_(k+1) − p_k, δ = 1/31.

- **Energieziel.** s = L_1(a), e = L_K(b), v = min(s, e) − 6 dB. Ziel T_k läuft linear in dB von s zur Senke v in der Mitte und linear von v zu e.
- **Energie-Term.** Mittel über k von ((L_k(y) − T_k) / 12 dB)².
- **Rand-Term.** Mittel aus ((L_1(y) − s) / 6 dB)² und ((L_K(y) − e) / 6 dB)².
- **Glättung.** Mittel über k von ((Δp_k − δ)/δ)² + ((Δq_k − δ)/δ)². Null bei gleichmäßigen Schritten.
- **Krümmung.** Mittel über k von ((Δp_(k+1) − Δp_k)/δ)² + dasselbe für q.
- **Monotonie.** Mittel von max(0, −Δp_k)² + max(0, −Δq_k)². Durch die Bauart der Kurven null.
- **Clipping.** Mittel über alle Samples von max(0, |y| − 1)².
- **Vocal-Stärke aus Merkmalen.** V = Aktivität · Prominenz · (0,5 + 0,5 · Konfidenz), nur wo die Vocal-Merkmale gültig sind.
- **Vocal-Überlappung (v4).** Mittel über k von V_A · V_B · (cos(πp_k/2) · sin(πp_k/2))².
- **Vocal-Rand (v4).** Mittel über k von (Δp_k/δ) · ½ · (c_A + c_B), mit c_A = V_A · (1 − Ende-Wahrscheinlichkeit) und c_B = V_B · (1 − Einsatz-Wahrscheinlichkeit) · (0,25 + 0,75 · Fortschritt in der Phrase), jeweils zwischen zwei Stützstellen gemittelt. Linear in der Übergaberate.
- **Transienten.** Mittel über k von m_k · (Δp_k/δ + 0,5 · Δq_k/δ), mit m_k = größerer Wert aus Flux und Onset beider Songs. Linear in der Übergaberate.
- **v5 zusätzlich**, mit S = V · auf das Maximum normierte RMS des Vocal-Stems und g_A, g_B den Vocal-Gains:
  - Stem-Überlappung: Mittel von S_A · S_B · (g_A · g_B)².
  - Hörbarkeit: Mittel von S_A · (1 − 0,75·S_B) · (1 − g_A)² + S_B · (1 − 0,75·S_A) · (1 − g_B)².
  - Gain-Änderung in der Phrase: Mittel von S_A · (1 − Ende-Wahrscheinlichkeit) · (Δg_A)² + S_B · (1 − Einsatz-Wahrscheinlichkeit) · (Δg_B)².

Im Full-Band-Pfad liest die Verlustfunktion den Gain von B als Mix-Kurve (`:435`). Das steht schon richtig in `05_results.tex:82`.

### 5.2 Maßstab der Controller-Ergebnisse, vier Takte

Aus `p06_run02/matrix.csv`, nachgerechnet in Testlauf 43. „Pegelabweichung“ ist der Median über die Stellen der größten Abweichung zwischen Modell und Equal Power in einem der 32 Zeitfenster.

| Pfad | Anteil des Modells am Gewinn der direkten Optimierung | Differenzsignal Modell zu Equal Power | Pegelabweichung Modell | Pegelabweichung direkte Optimierung |
|---|---:|---:|---:|---:|
| R1, Zwei-Band-MLP, drei Seeds | 11 bis 12 % | −23 bis −24 dB | 0,4 bis 0,5 dB | 2,4 dB |
| R2, Vocal-MLP, Original und drei Seeds | 17 bis 37 % | −17 bis −21 dB | 1,0 bis 1,3 dB | 2,1 dB |
| R3, fester TCN, alt | 41 % | −9 dB | 5,6 dB | 7,1 dB |
| R3, fester TCN, neu | 78 % | −9 dB | 6,4 dB | 7,1 dB |
| R4, variabler TCN | 77 % | −14 dB | 2,0 dB | 2,2 dB |

## 6. Was stimmt und was gut ist

- **Die Zahlen.** Alle acht Zeilen des Hörversuchs samt Intervallen lassen sich aus deiner Anhangstabelle nachrechnen. Alle 35 Werte der Controller-Tabelle stimmen mit deiner Matrix. Die fünf Parameterzahlen stimmen mit der Architektur im Code.
- **Die Methodenangaben.** Gewichte, Hyperparameter, Schwellen und die Größen der Fortsetzungsaufgabe stehen im Text wie im Code.
- **Die Ehrlichkeit.** Die Arbeit behauptet nichts, was die Daten nicht tragen. Negative Ergebnisse stehen offen da.
- **Kapitel 2.** Klar gegliedert, jede Arbeit nach Aufgabe, Aufsicht, Ausgabe und Bewertung eingeordnet. So lesbar soll der Rest werden.
- **Abschnitt 1.1.** Die Motivation ist anschaulich und vom Tanz her gedacht.

## 7. Was nicht geprüft wurde

- **Testsuite auf `19a3344`.** Aus der Prüfumgebung nicht ausführbar. Bitte selbst vor der Abgabe laufen lassen.
- **Code.** Nicht gelesen: der variable Pfad, `extract_track.py`, `dataset_export.py`, Kandidatenerzeugung, Regel-Ranker, Rasterabgleich, `p10_*`, `hoertest/`, der größte Teil der Oberfläche. Von `runner.py` und `p11_stimuli.py` nur die Trainingsschleife und die Auswahl der Stellen.
- **Literatur.** Nachgeschlagen: Kim et al. (stimmt), Argüello et al. (stimmt), Zehren et al. (siehe Teil 2, Nr. 10), Hein (Eintrag stimmt, Inhalt nicht prüfbar). Die übrigen Einträge sind nicht einzeln geprüft.
- **Satz.** Die Arbeit ließ sich mit einem Platzhalter für die Zitate setzen: 72 Seiten ohne Literaturverzeichnis, keine überbreite Zeile außer auf der Titelseite. Das Literaturverzeichnis im Satz ist nicht geprüft.
- **Private Daten** unter `output/` und einzelne Wertungen habe ich nicht gesehen.

## 8. Vor der Abgabe

1. Testsuite aus einem frischen Checkout.
2. PDF neu bauen, jede Seite mit neuer Abbildung oder Tabelle ansehen.
3. Alle Verweise auf Tabellen und Abbildungen nachziehen.
4. Hauptrepository und `overleaf/` zusammen committen, damit der Zeiger auf den abgegebenen Stand zeigt.

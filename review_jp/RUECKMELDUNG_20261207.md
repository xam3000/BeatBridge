# Rückmeldung vom 7. Dezember: Arbeitsliste bis zur Abgabe am 8. Dezember

> **Status:** Gilt. Ersetzt die [Fassung vom 6.12.](./RUECKMELDUNG_20261206.md). Wenn du die alte Fassung schon kennst: Abschnitt 9 sagt, was sich geändert hat.

Geprüfter Stand: Commit `19a3344`, Thesis im Ordner `overleaf/` auf `f9aca6b` (5.12., 19:02 Uhr). Gelesen wurden die Aufgabenstellung, die Thesis vollständig und die tragenden Module des Codes. Ein zweiter Leser hat Thesis und Code unabhängig geprüft und danach die Rückmeldung vom 6.12. gegengelesen. Jeden seiner Punkte habe ich an Text und Code nachgesehen. Der Abgleich steht in [zweitmeinung/ABGLEICH_20261207.md](./zweitmeinung/ABGLEICH_20261207.md), die Belege in den [Prüfnotizen](./PRUEFNOTIZEN_20261206.md) und in den [Testläufen](./TESTLAEUFE.md), Nr. 38 bis 47. Einstieg in alle Review-Dokumente: [README](./README.md).

## 1. Das Wichtigste zuerst

**Deine Zahlen stimmen, aber man kann die Arbeit schwer lesen.** Jede Zahl, die ich nachgerechnet habe, passt zu deinen Belegen. Die Testsuite läuft auf `19a3344` durch (453 bestanden, 5 übersprungen). Das ist viel wert. Die Arbeit ist aber für jemanden geschrieben, der das Repository kennt und jede Aussage anzweifelt. Deine Gutachter kennen das Repository nicht. Sie wollen wissen: Was war die Aufgabe? Was hast du gebaut? Wie sieht es aus? Was kam heraus? Darauf antwortet der Text spät, in Bruchstücken und fast ohne Bilder.

**Die Betreuung liest die Arbeit erst, wenn sie für Menschen überarbeitet ist.** Die Lesbarkeit hat deshalb Vorrang.

Entscheidungen der Betreuung vom 6.12.2026:

1. Im Hörversuch gehen alle zehn abgegebenen Sitzungen in die Hauptauswertung ein, auch die beiden vom 26.11. Die Zahlen bleiben. Bedingung: Die Arbeit beschreibt die Herkunft dieser beiden Sitzungen offen (A5, Nr. 1).
2. Offene Punkte der Aufgabenstellung werden im Text als Grenze benannt. Umgesetzt wird nur, was schnell geht.
3. Abgabe ist am 8.12.2026.

Entscheidung der Betreuung vom 7.12.2026:

4. Das Titelblatt trägt beide angemeldeten Titel, den englischen und den deutschen (A5, Nr. 6).

**So gehst du vor.** Abschnitt 2 ist Pflicht und braucht rund 12 Stunden. Arbeite ihn in der Reihenfolge A1 bis A5 ab. Abschnitt 3 kommt nur dran, wenn danach Zeit bleibt.

Wenn die Zeit knapp wird, kürze so:

- A5 fällt nie weg. Es sind kurze Punkte, und jeder schließt eine Lücke, die ein Gutachter sofort sieht.
- A3 auf die Systemübersicht kürzen. Das Bildschirmfoto aus A2 bleibt.
- A4 auf Abschnitt 5.5 und die ersten Sätze der anderen Abschnitte kürzen.

## 2. Pflicht, in dieser Reihenfolge

Ein Gutachter liest zuerst Kurzfassung, Einleitung, Abbildungen und Fazit. Wenn diese vier tragen, trägt die Arbeit.

### A1. Kurzfassung, Einleitung und Fazit neu schreiben (1,5 Stunden)

Die Kurzfassung beginnt mit einer Frage und nennt danach rund zwanzig Zahlen. Sie sagt nicht, was BeatBridge ist. Die Einleitung nennt unter „Contributions“ Ergebnisse statt Beiträge und hat keinen Überblick über die Kapitel. Das Fazit benutzt `F - M` und `S - M` ohne Erklärung und nennt ein Cache-Detail („fourteen exported validation examples“).

So soll es sein:

- **Kurzfassung:** zwei Sätze zu Aufgabe und System, drei Sätze Ergebnis mit höchstens vier Zahlen, ein Satz Schluss. Zum Maßstab, der Anfang könnte so klingen: *“Dancers who build a mashup know which song sections they want. Joining them is the tedious part. BeatBridge is a prototype that suggests where to join two sections and how to mix across the join.”*
- **Einleitung:** die Leitfrage in einem Satz, den man beim ersten Lesen versteht. Dann drei bis vier Beiträge als Liste. Dann ein Absatz, was in welchem Kapitel steht. Die Ergebniszahlen aus Abschnitt 1.3 gehören in Kapitel 5.
- **Ein Absatz zum Aufbau der Studie.** Kurzfassung und Einleitung stellen vier trainierte Controller vor. Im Hörversuch läuft aber keiner davon, sondern eine Kurve, die für jede Stelle einzeln optimiert wurde. Ein Leser stolpert darüber. Sag in zwei bis drei Sätzen, warum du so entschieden hast und was daraus folgt. Der Satz in `06_discussion.tex:18` („Nor does either comparison tell us …“) nennt die Folge, aber nicht den Grund, und er steht zu spät.
- **Fazit:** mit dem Ergebnis in einfachen Worten beginnen, erst danach die Zahlen. Keine Kürzel, kein Cache-Detail.

Fundstellen: `00_abstract.tex`, `00_abstractEnglish.tex`, `01_introduction.tex:18-41`, `07_conclusion.tex:10-14`.

### A2. Die Verlustfunktion erklären und die Oberfläche zeigen (3 Stunden)

Zwei Dinge fehlen dem Leser ganz.

**Die Verlustfunktion** (1,5 Stunden). Kapitel 3 nennt die Gewichte und beschreibt die Terme in zwei Sätzen. Der wichtigste Term, das Energieziel, hat keine Formel und kein Bild. Dabei hängt Kapitel 5 an ihm. Aus der Arbeit allein kann niemand die Verlustfunktion nachbauen. Erkläre zuerst in Worten, was sie belohnt: eine Senke von 6 dB in der Mitte des Übergangs, glatte Kurven, keine überlappenden Stimmen. Dann die Formeln. Sie stehen in Abschnitt 5.1 dieser Rückmeldung, so wie der Code sie rechnet. Die englischen Sätze dazu schreibst du selbst.

**Die Oberfläche** (1,5 Stunden). Das Wort „GUI“ kommt in der Arbeit nicht vor. Die Oberfläche erscheint zweimal als „the interface“. Die Aufgabenstellung nennt sie an drei Stellen. Du hast sie gebaut und zeigst sie nicht. Schreib einen Unterabschnitt mit Bildschirmfoto: Songs laden, analysieren, Reihenfolge festlegen, Abschnitt wählen, Stellen setzen oder suchen lassen, Länge und Mischart wählen, anhören, exportieren. Im selben Abschnitt sagst du, was die Oberfläche nicht kann (A5, Nr. 4).

Fundstellen: `03_mainPart.tex:197-229`, `04_implementation.tex:393-414`.

### A3. Drei Abbildungen (3 Stunden)

Die Arbeit hat zwei Abbildungen. Die erste steht auf Druckseite 27. Keine zeigt, was dein System erzeugt.

Diese drei, dazu das Bildschirmfoto aus A2. Jede bekommt eine Bildunterschrift, die ohne den Fließtext verständlich ist.

1. **Das ganze System auf einen Blick**, von zwei Songs bis zum exportierten Mashup: Analyse, Kandidaten, Stellenwahl, Controller und Renderer, Oberfläche und Export. Markiere, wo die gelernte Stellenwahl läuft und wo nicht. Gehört in die Einleitung oder an den Anfang von Kapitel 3.
2. **Ein Zeitstrahl.** Oben ein Übergang: Stelle in A, Stelle in B, das Fenster dazwischen, der Kontext davor und danach. Unten die Fortsetzungsaufgabe: vier Takte Anfrage, vier Takte Lücke, vier Takte Antwort. Heute steht beides nur als Prosa in `03_mainPart.tex:18-75` und `:135-153`.
3. **Das Energieziel an einem echten Beispiel.** Der Pegelverlauf für Equal Power und für die direkt optimierte Kurve an derselben Stelle, dazu die Zielkurve mit der Senke.

Zu den Vorlagen, ehrlicher als in der Fassung vom 6.12.: Die Abbildungen unter `docs/figures/flowcharts/` stammen aus der Zeit vor der Fortsetzungsaufgabe und vor dem Hörversuch. `01-overall-pipeline.svg` enthält weder MERT noch die Stellenwahl. Die Plots unter `review_jp/plots/` sind deutsch beschriftet und zeigen Läufe vom August. Beides taugt als Ausgangspunkt, nicht zum Einsetzen. Rechne mit einer Stunde je Abbildung.

Wenn Zeit bleibt, siehe B1.

### A4. Kapitel 5 lesbar machen (2 Stunden)

**Erst die Aussage, dann der Beleg.** Heute beginnen die Abschnitte mit der Tabelle oder mit einer Einschränkung. Dreh die Reihenfolge um: erst die Aussage in einem Satz, dann der Beleg, dann einmal die Grenze.

Beispiel aus Abschnitt 5.4. Heute:

> *“Table 5.1 gives one completed real-data run per controller path. Each row compares its first recorded validation point with its declared best checkpoint. […] The rows use different proxy objectives or renderers, so the loss values are comparable only within each run.”*

Besser:

> *“All four controllers lowered their training loss. The two small networks improved by one and seven percent. The fixed TCN improved most, but it started far from equal power (Table 5.1). The four rows cannot be ranked against each other, because each uses a different loss, renderer or dataset.”*

Der Abschnitt zum Hörversuch beginnt heute mit den Zahlen der abgebrochenen Sitzungen (`05_results.tex:121-143`). Beginne mit dem Ergebnis.

Kapitel 5 selbst beginnt mit „The three comparisons use different references“. Wer F1 bis F3 nicht mehr im Kopf hat, ist hier verloren. Drei bis vier Sätze an den Anfang: welche Frage das Kapitel beantwortet und wie es aufgebaut ist.

**Wörter statt Buchstaben in Abschnitt 5.5.** Der Leser muss dort vier Pfadkürzel (R1 bis R4), fünf Buchstaben (E, F, M, S, D) und zwei Startvarianten gleichzeitig im Kopf behalten. Schreib aus, welche vier Fragen der Vergleich beantwortet:

- Ist das Netz besser als Equal Power?
- Ist es besser als eine einzige Kurve für alle Übergänge?
- Spielt es eine Rolle, für welchen Übergang die Kurve vorhergesagt wurde?
- Wie weit ist es von der besten Kurve für diesen Übergang entfernt?

Die Legende für die Buchstaben gehört in die Unterschrift der Tabelle.

**Kürzel einführen, bevor sie vorkommen.** `R3` steht in `03_mainPart.tex:94`, `R4` in `:250`, `P5` in `:285`. Erklärt werden R1 bis R4 erst in Kapitel 5. `P5` meint den Vorversuch vom November und sieht aus wie eines der Songpaare P01 bis P10. Gib den Pfaden Namen aus Wörtern, zum Beispiel *two-band MLP*, und nenne `P5` *November pilot*.

**Der Maßstab.** Sag, wie stark die Controller das Audio ändern. Deine Matrix enthält die Antwort, die Tabelle steht fertig in Abschnitt 5.2. Das kleinste Netz ändert den Pegel um ein halbes Dezibel. Verluste auf drei Nachkommastellen kürzen.

Fundstellen: `05_results.tex:7`, `:32`, `:54-86`, `:91`, `:121`.

### A5. Kurze inhaltliche Pflichtpunkte (2,5 Stunden)

1. **Kohorte des Hörversuchs im Methodenteil beschreiben** (30 min). In den Methodenteil zum Hörversuch gehören: der Zeitraum der Erhebung, dass drei Sitzungen vom 26.11. aus einem Probelauf mit dem endgültigen Material stammen, dass zwei davon mit Zustimmung der Betreuung zugelassen sind, dass eine dieser Personen die Betreuung ist und das Design kannte, nicht aber die Zuordnung der Clips, und dass der Zwischenstand am 2.12. entblindet wurde. In Abschnitt 5.7 gehört die Rechnung ohne die beiden Sitzungen (Abschnitt 5.3 dieser Rückmeldung). Heute steht das nur in `06_discussion.tex:34`, der Methodenteil `03_mainPart.tex:269-284` schweigt. Dazu die Zahl der Starts: Die Betreuung hat auf dem Server 17 Starts gezählt. Am Endtag kam um 17:05 Uhr noch ein Start ohne Abgabe, der in deinem Abzug fehlt. Schreib 17 Starts, zehn Abgaben, sieben unvollständige (`05_results.tex:121`).
2. **Mittelwerte des harten Schnitts berichten** (30 min). Die 70 Urteile sind erhoben, in der Arbeit stehen nur ihre Anzahlen. Das ist dein einziges Ergebnis zum Vergleich der Übergangsarten, den die Aufgabenstellung verlangt. Daten in deiner `schnittanker.csv`.
3. **Das Ergebnis zur Stellenwahl aufschlüsseln** (15 min). „Gewählt minus Zufall = −0,01“ liest sich, als wäre die Stellenwahl egal. Die Zahl ist aber das Mittel aus zwei gegenläufigen Werten: gelernt minus Zufall +0,21, Regel minus Zufall −0,24. Beide Intervalle schließen null ein. Nenne beide Werte und sag, dass sich die Vorzeichen im Mittel aufheben. Zahlen in Abschnitt 5.3.
4. **Tabelle „Aufgabenstellung gegen Arbeit“ und die Grenzen der Oberfläche** (45 min). Je Punkt der Aufgabenstellung: erfüllt, teilweise, offen, mit Verweis. Die Vorlage steht in Abschnitt 5.4. Dazu die Forschungsfrage der Aufgabenstellung im Wortlaut und ein Satz, warum deine Leitfrage enger ist. Im Abschnitt zur Oberfläche (A2) sagst du:
   - Die Suche nach Stellen nutzt dort die handgebaute Regel. Die gelernte Stellenwahl läuft nur auf der Kommandozeile, nur für vier Takte, und braucht eine GPU (`src/gui/transition_builder.py:344`, `:392`; `src/ranking/continuation.py:95-96`, `:144-147`).
   - Die Oberfläche lässt geschätzte Taktraster zu (`transition_builder.py:374`), obwohl `03_mainPart.tex:82` und `04_implementation.tex:87` sagen, dass sie abgelehnt werden. Sie begrenzt die Suche auf 400 Kandidaten (`:384-391`).
   - Die Wellenform zeigt Taktanfänge, keine einzelnen Schläge und keine Segmentgrenzen (`transition_builder.py:1351`).
   - Trainierte Controller gibt es in der Oberfläche nur für die drei festen Modelle und nur für vier Takte (`src/gui/ml_transition.py:16-20`, `transition_builder.py:1137-1141`).
   - Der Export schreibt nur harten Schnitt, linearen Fade und Equal Power, für ein bis vier Takte (`src/mashup.py:96-97`).
5. **Den Text an acht Stellen an den Code angleichen** (30 min). Jede Korrektur ist ein Satz. Du baust nichts um.

   | Stelle im Text | Im Text steht | Im Code steht |
   |---|---|---|
   | `03_mainPart.tex:127` | Die Kennung eines Kandidaten leitet sich auch aus den Rastern ab. | Sie enthält Generator, Audio-Hashes, die beiden Samples und die Länge, keine Raster (`src/candidates/generation.py:472-487`). |
   | `03_mainPart.tex:125` | Durchgehende Takte und 4/4 sind harte Bedingungen. | Das gilt nur im Generator für variable Längen (`src/candidates/variable.py:125`, `:131`). Der Generator für das feste Format und für den Hörversuch prüft vollständige Takte und gleiche Schlagzahlen (`generation.py:69`, `:229-243`, `:338-342`). |
   | `04_implementation.tex:288-291` | Alle Terme sind über die Länge normiert. | Der Term für Gain-Änderungen in der Phrase wird nicht umgerechnet und schrumpft bei längeren Übergängen (`src/control/differentiable.py:784-787`). |
   | `03_mainPart.tex:205` | Der variable Pfad hat eine eigene Verlustfunktion, die Tabelle gilt dort nicht. | Er nutzt dieselben Gewichte wie v5 (`src/control/variable_differentiable.py:32-52`). Sag das. |
   | `04_implementation.tex:314-316` | Die Runner schalten deterministische Algorithmen ein. | Zwei von drei tun das (`src/ml/runner.py:407`, `src/ml/vocal_runner.py:344`). Der Runner für den variablen Pfad setzt nur den Seed (`src/ml/variable_runner.py:230`). |
   | `04_implementation.tex:137-138` | Der Hash der Modellgewichte ist Teil des Cache-Schlüssels. | Der Schlüssel enthält Backend, Version, Modellname und Audio-Hash (`src/features/vocal.py:90-99`, `:190-199`). Die Herkunft der Gewichte steht im Manifest (`:137`, `:153`). |
   | `04_implementation.tex:404` | Ältere Pläne können `tempo_fade` nutzen. | Der Export lehnt `tempo_fade` ab (`src/mashup.py:96`). Den Alias kennen nur die Kommandozeile für ein Paar (`src/pipeline.py:47`) und `src/variable_rendering.py:86`. |
   | `05_results.tex:50` | Der variable Lauf „completed epoch 40“, im Gegensatz zu den drei anderen, die „stopped“. | Auch dieser Lauf endete in Epoche 40 durch die Geduldsgrenze, bei einer Obergrenze von 100. So steht es in deinem `docs/RESULTS_EVIDENCE_LEDGER.md:198-201`. |

   Dazu ein Satz zu den Eingaben. Nach deiner `p06/evidence.json` sind im festen Format 13 der 54 zeitabhängigen Kanäle und 5 der 16 globalen Werte in allen Beispielen gleich. Dazu gehören die Phasen, die Phrasenmerkmale und `beat_pulse_confidence`, das im Code fest auf 1,0 steht (`src/features/extract_track.py:408`). `03_mainPart.tex:104` zählt diese Kanäle als Merkmale auf. Der Leser soll wissen, dass sie dem Netz nichts über den einzelnen Übergang sagen.
6. **Beide Titel aufs Titelblatt** (5 min). Die Arbeit ist mit einem englischen und einem deutschen Titel angemeldet. Auf dem Titelblatt steht heute nur „BeatBridge: Using Self-Supervised Learning for DJ-Style Transitions“ (`overleaf/meta.tex:7`). Der deutsche Titel der Aufgabenstellung fehlt: „KI-gestützte Generierung musikalischer Übergänge für Tanz-Mashups mittels Self-Supervised Learning“. Die Vorlage druckt bei einer Masterarbeit beide Titel untereinander, wenn beide gesetzt sind (`cg.cls:171-172`, `:408-411`). Ergänze in `meta.tex` die Zeile `\germantitle{…}` mit dem deutschen Titel im Wortlaut der Aufgabenstellung. Prüfe, dass `\title{…}` genau dem englischen Titel der Anmeldung entspricht, wie es `meta.tex:2-3` verlangt.

## 3. Wenn danach Zeit bleibt

In dieser Reihenfolge. Jeder Punkt steht für sich.

**B1. Zwei weitere Abbildungen** (je 1 Stunde). Erstens das Ergebnis aus Abschnitt 5.5 als Bild. Die Vorlage ist dein `docs/masterarbeit/review_jp_20261118/p06/controls.png`. Sie zeigt für jeden Lauf, welchen Anteil der direkten Optimierung das Netz erreicht. Die Beschriftung muss englisch werden. Zweitens ein Bild zu H1: gelernt, Regel und Zufall je Songpaar.

**B2. Wiederholungen streichen** (1 Stunde). Zwei Aussagen stehen sehr oft da:

- Ein niedriger Proxy-Verlust sagt nichts über das Hören: mindestens neunmal (`01:13`, `02:56`, `03:229`, `03:254`, `04:37`, `05:9`, `05:52`, `05:57`, `05:84`). Einmal in Kapitel 3 und einmal in der Diskussion genügt.
- Vierzehn Validierungsbeispiele hat der Cache abgelehnt: siebenmal (`04:327`, `05:25`, `05:50`, `05:201`, `06:29`, `07:14`, `A0:67`). Einmal in Kapitel 5 genügt.

Streiche auch Sätze über den Stand des Projekts („A manual acceptance test of the interface has yet to be documented“) und Zahlenketten im Fließtext. Faustregel: höchstens drei Zahlen je Absatz.

**B3. Ein Wort für eine Sache, zuerst in Kapitel 5 und in den Tabellenköpfen** (1 Stunde).

| Gemeint ist | Namen in der Arbeit | Vorschlag |
|---|---|---|
| die gelernte Stellenwahl | learned cue, learned selector, MERT selector, continuation model, continuation ranker, learned metric | *continuation ranker* für das Modell, *learned cue* für die gewählte Stelle |
| die handgebaute Regel | feature rule, rule cue, rule-based, `feature_baseline_v3` | *feature rule* |
| eine Kurve für alle Übergänge | fixed curve, fixed train curve, fixed reference, fitted fixed curve, F | *fixed curve* |
| die beste Kurve für einen Übergang | direct optimisation, directly optimised curve, per-cue fit, D | ein Wort, zum Beispiel *per-transition optimum* |
| der Bereich, in dem beide Songs klingen | bridge (10-mal), transition window (9-mal), handover (11-mal) | *transition window*, wie in Abschnitt 2.1 eingeführt |
| die Stelle des Übergangs | cue point, cutpoint, boundary | *cue point* |

Auch `FP1`, `FP2`, `Run03`, „format 1“, „format 2“, „v4“ und „v5“ sind Namen aus deinem Repository. Die Forschungsfragen heißen in einer englischen Arbeit besser RQ1 bis RQ3 als F1 bis F3.

**B4. Verwaltung in den Anhang** (1 Stunde). In den Kapiteln 1 bis 7 steht 33-mal „manifest“, 26-mal „protocol“ und 23-mal „contract“. Das ist die Sprache deines Prüfjournals. Im Hauptteil reicht ein Satz: Jede berichtete Zahl lässt sich auf einen gespeicherten Lauf zurückführen, die Einzelheiten stehen im Anhang. Verschiebe Abschnitt 3.9 bis auf zwei Sätze und Abschnitt 5.3 ganz. Mehr nicht, damit keine Verweise brechen. Im Anhang stehen interne Pfade mit den Initialen der Betreuung (`A0_appendixA.tex:13`, `:26`, `:55`, `:57`, `:60`). Ersetze sie durch eine Beschreibung in Worten.

**B5. Fortsetzungsaufgabe vollständig beschreiben** (30 min). Es fehlen: die beiden zusätzlichen Fassungen jeder Trainingsaufnahme (Filter, Raum, Pegel) und dass Anfrage und Antwort aus verschiedenen Fassungen stammen können (`src/features/p07_audio.py:25-36`, `src/ml/p08_contrastive.py:31-35`); die Obergrenze von 64 Anfragen je Aufnahmegruppe (`src/features/p08_pairs.py:24`); der Wert der zweiten angekündigten Kontrolle, Intro gegen Drop (85,02 % laut deinem Audit). Erkläre in einem Satz, warum `05_results.tex:91` von 54 Aufnahmen spricht und `:110` von 53 Gruppen. Sag einmal, dass der Vergleich MERT gegen klassische Merkmale mehr ändert als die Repräsentation: Der MERT-Kopf hat gut viermal so viele Parameter (459.533 gegen 108.288).

**B6. Netze und Training vollständig beschreiben** (30 min). Das kleine Netz sieht je Zeitschritt nur den Mittelwert zweier benachbarter Halbschläge beider Songs und 16 globale Werte, also keinen zeitlichen Zusammenhang. Der TCN hat drei Faltungen (64, 128, 128 Kanäle), eine Fusion auf 256 und zwei BiLSTM-Schichten mit 128. Feste und beste Kurve werden mit Adam und Lernrate 0,06 angepasst. Am besten als kleine Tabelle. `src/ml/model.py:244-273`, `:317-354`; `src/evaluation/controller_baselines.py:68`, `:85`. Dazu ein Satz zur Datengrundlage der drei festen Controller: Nach deiner `tempo/spannenfehler.json` bestehen dort 12 von 370 Trainingsfenstern und 1 von 50 Validierungsfenstern die neue 20-ms-Prüfung. `05_results.tex:142` nennt nur die 217 von 2.649 des variablen Pfads.

**B7. Kleinigkeiten** (je höchstens 5 Minuten).

- `\studyProgram{}` in `meta.tex` ist leer. Die Vorlage setzt dann „Informatik“ auf das Titelblatt (`cg.cls:214`). In `CGThesis.tex:84` ist das Datum auskommentiert.
- Der zitierte Hein ist Michael Hein aus Princeton. Bei deinem Namen liest man das als Selbstzitat. Ergänze Vornamen oder Ort (`02_relatedWork.tex:28`, `:62`, `06_discussion.tex:11`).
- `02_relatedWork.tex:24`: Die Abkürzung „DSP“ steht hinter „Differentiable digital signal processing“. Gemeint ist „digital signal processing“.
- „for the original MLP and all three repeat runs“ (`05_results.tex:80`): Originallauf und Wiederholung mit Seed 20260926 sind derselbe Trainingsausgang. Es sind drei unabhängige Läufe.
- Letzter Satz von `05_results.tex:112`: Die Differenz 63,51 gegen 63,59 % wird allein dem „encoder forward pass“ zugeschrieben. Das ist dein eigener offener Befund F16-8.
- Der Anhang verweist auf `hoertest/PROTOKOLL.md`, dort steht noch die Skala 0 bis 100. `hoertest/BEWERTUNG_20261125.md` ergänzen.
- Überschriften in Kapitel 2 in Satzschreibung, sonst in Titelschreibung. Vereinheitlichen.
- Für das kleinste Netz ist der beste Stand Epoche 1 (`05_results.tex:42`). Ein Satz dazu, dass es sich danach nicht mehr verbessert.
- Zehren et al., „150 EDM tracks“ (`02_relatedWork.tex:14`): Die arXiv-Fassung nennt 134 Tracks. Sieh in der Zeitschriftenfassung nach, die du zitierst.
- `03_mainPart.tex:110`: Flux und Onset werden vor der Normierung mit `log1p` gestaucht und danach auf 0 bis 1 begrenzt (`src/features/extract_track.py:376-386`, `:638-641`).

**B8. Zwei weitere Beispiel-Mashups** (1 Stunde). Mit anderen Songs exportieren und im Anhang auflisten. Das deckt „mehrere Beispiel-Mashups“ technisch ab. Eine Bewertung ersetzt es nicht, das im Text so sagen.

## 4. Was du nicht mehr umsetzt

Als Grenze benennen, nicht mehr bauen:

- die gelernte Stellenwahl in der Oberfläche,
- gelernte Stellenwahl für 1 bis 3 Takte,
- einzelne Schläge und Segmentgrenzen in der Oberfläche,
- Messung von Korrekturaufwand und Nutzbarkeit für Tanz,
- ein Hörvergleich zwischen trainiertem Controller und fester Kurve.

## 5. Material zum Einsetzen

### 5.1 Die Verlustfunktion, wie sie im Code steht

Quelle: `src/control/differentiable.py:599-691` (v4), `:706-802` (v5), `:1169-1208`, `:1211-1295`. Gewichte in `:84-96` und `:124-128`.

Bezeichnungen:

- y ist der gerenderte Übergang, a und b sind die Ausschnitte von A und B im selben Fenster.
- K ist die Zahl der Zeitfenster: 32 im festen Format, im variablen Pfad die Zahl der Stützstellen (16, 32, 48 oder 64).
- L_k(x) = 20 · log10 der RMS von x im Fenster k über beide Kanäle.
- p_k und q_k sind Mix- und Bass-Kurve an den K Stützstellen. Δp_k = p_(k+1) − p_k. δ = 1/(K − 1).
- mid(x)_k = (x_k + x_(k+1)) / 2, der Mittelwert zweier benachbarter Stützstellen.

Terme für Energie und Kurvenform:

- **Energieziel.** s = L_1(a), e = L_K(b), v = min(s, e) − 6 dB. Das Ziel T_k läuft linear in dB von s zur Senke v in der Mitte und linear von v zu e.
- **Energie.** Mittel über k von ((L_k(y) − T_k) / 12 dB)².
- **Rand.** Mittel aus ((L_1(y) − s) / 6 dB)² und ((L_K(y) − e) / 6 dB)².
- **Glättung.** Mittel über k von ((Δp_k − δ)/δ)² + ((Δq_k − δ)/δ)². Null bei gleichmäßigen Schritten. Im Zwei-Band-Renderer ist das genau Equal Power.
- **Krümmung.** Mittel über k von ((Δp_(k+1) − Δp_k)/δ)² + dasselbe für q.
- **Monotonie.** Mittel von max(0, −Δp_k)² + max(0, −Δq_k)². Durch die Bauart der Kurven immer null. Sag das im Text.
- **Clipping.** Mittel über alle Samples von max(0, |y| − 1)².

Terme aus den Merkmalen (v4 und v5):

- **Vocal-Stärke.** V = Aktivität · Prominenz · (0,5 + 0,5 · Konfidenz). In v4 zählt V nur dort, wo die Vocal-Merkmale beider Songs gültig sind: V_A und V_B werden beide mit `vocal_valid` von A mal `vocal_valid` von B multipliziert (`:1240-1245`).
- **Vocal-Überlappung.** Mittel über k von V_A · V_B · (cos(πp_k/2) · sin(πp_k/2))².
- **Vocal-Rand.** Mittel über k von (Δp_k/δ) · ½ · (mid(c_A)_k + mid(c_B)_k), mit c_A = V_A · (1 − Ende-Wahrscheinlichkeit) und c_B = V_B · (1 − Einsatz-Wahrscheinlichkeit) · (0,25 + 0,75 · Fortschritt in der Phrase). Linear in der Übergaberate.
- **Transienten.** Mittel über k von m_k · (Δp_k/δ + 0,5 · Δq_k/δ). Dabei ist m = mid(t · `audio_valid` von A · `audio_valid` von B), und t ist der größte Wert aus Flux und Onset beider Songs (`:1268-1282`). Linear in der Übergaberate.

Zusätzliche Terme in v5, mit den Vocal-Gains g_A und g_B:

- **Stem-Stärke.** S = V · `vocal_valid` des eigenen Songs · r. Anders als in v4 zählt hier die Gültigkeit je Song einzeln (`:745-752`). r ist die RMS des Vocal-Stems je Fenster, geteilt durch ihr Maximum über den ganzen Übergang. Ist der Stem durchgehend still, ist r null (`:1176-1187`).
- **Stem-Überlappung.** Mittel von S_A · S_B · (g_A · g_B)².
- **Hörbarkeit.** Mittel von S_A · (1 − 0,75 · S_B) · (1 − g_A)² + S_B · (1 − 0,75 · S_A) · (1 − g_B)².
- **Gain-Änderung in der Phrase.** Mittel über k von mid(S_A · (1 − Ende-Wahrscheinlichkeit))_k · (Δg_A,k)² + mid(S_B · (1 − Einsatz-Wahrscheinlichkeit))_k · (Δg_B,k)². Dieser Term teilt nicht durch δ (`:784-787`), siehe A5, Nr. 5.

Im Full-Band-Pfad liest die Verlustfunktion den Gain von B als Mix-Kurve (`:435`). Das steht schon richtig in `05_results.tex:82`.

### 5.2 Maßstab der Controller-Ergebnisse, vier Takte

Aus `p06_run02/matrix.csv`, nachgerechnet in Testlauf 43. „Pegelabweichung“ ist der Median über die Übergänge. Je Übergang zählt das Zeitfenster mit der größten Abweichung zu Equal Power. Die vorletzte Spalte gilt für das Modell, die letzte für die direkte Optimierung.

| Pfad | Anteil des Modells am Gewinn der direkten Optimierung | Differenzsignal Modell zu Equal Power | Pegelabweichung Modell | Pegelabweichung direkte Optimierung |
|---|---:|---:|---:|---:|
| R1, Zwei-Band-MLP, drei Seeds | 11 bis 12 % | −23 bis −24 dB | 0,4 bis 0,5 dB | 2,4 dB |
| R2, Vocal-MLP, Original und drei Seeds | 17 bis 37 % | −17 bis −21 dB | 1,0 bis 1,3 dB | 2,1 dB |
| R3, fester TCN, alt | 41 % | −9 dB | 5,6 dB | 7,1 dB |
| R3, fester TCN, neu | 78 % | −9 dB | 6,4 dB | 7,1 dB |
| R4, variabler TCN | 77 % | −14 dB | 2,0 dB | 2,2 dB |

Was du daraus schließen darfst: Im Hörversuch brachte die beste Kurve je Übergang unter derselben Verlustfunktion keinen Vorteil (−0,04 Punkte, Intervall −0,20 bis +0,19). Das kleinste Netz erreicht 11 bis 12 % dieser besten Kurve und ändert den Pegel um ein halbes Dezibel. Ein hörbarer Gewinn an Qualität ist für diesen Pfad deshalb unwahrscheinlich. Das Fazit schreibt pauschal „remains open“ (`07_conclusion.tex:12`). Trenne das: unwahrscheinlich für das kleinste Netz, offen für die drei anderen.

Was du daraus nicht schließen darfst: dass man den Controller nicht hört. Der Hörversuch hat nach Qualität gefragt, nicht nach Unterscheidbarkeit. Er lief außerdem auf anderen Songs, bei 44,1 kHz und mit angeglichener Lautheit. Nenne diese Einschränkungen.

### 5.3 Zahlen zum Hörversuch

**Stellenwahl aufgeschlüsselt** (A5, Nr. 3). Aus deiner Anhangstabelle gerechnet, mit demselben Verfahren wie deine Kontraste: 10.000 Ziehungen der sieben Paare, Seed 20261121 (Testlauf 47).

| Kontrast | Mittel | 95-%-Intervall |
|---|---:|---|
| gelernt minus Zufall | +0,21 | −0,43 bis +0,79 |
| Regel minus Zufall | −0,24 | −0,57 bis +0,09 |
| gewählt minus Zufall, wie in der Arbeit | −0,01 | −0,42 bis +0,32 |

Der mittlere Betrag des Unterschieds je Songpaar ist 0,41 Punkte für gewählt gegen Zufall, 0,23 für direkte Optimierung gegen Equal Power und 0,73 für gelernt gegen Regel. Diese Beträge enthalten auch Rauschen. Wenn du sie nennst, dann als nachträgliche Beschreibung, nicht als Test.

**Rechnung ohne die beiden Sitzungen vom 26.11.** (A5, Nr. 1). Aus deinem Audit, Zeile 243: H1 +0,375, gewählt minus Zufall −0,089, direkt minus Equal Power −0,101, Betragsdifferenz −0,012.

### 5.4 Vorlage für die Tabelle „Aufgabenstellung gegen Arbeit“

| Punkt der Aufgabenstellung | Stand |
|---|---|
| Mehrere Songs importieren; Tempo, Beats, Bars analysieren | erfüllt |
| Abschnitte in einer GUI auswählen | erfüllt |
| GUI zeigt Beats, Bars und Segmentgrenzen | teilweise: Taktanfänge ja, einzelne Schläge und Segmentgrenzen nein |
| SSL-Repräsentationen lernen oder nutzen | erfüllt: eingefrorenes MERT, darauf trainierte Köpfe |
| Metrik zur Bewertung möglicher Übergänge | teilweise: für vier Takte, auf der Kommandozeile, nicht in der Oberfläche |
| Übergänge automatisch erzeugen und vergleichen | erfüllt auf der Kommandozeile |
| Übergänge von 1 bis 4 Takten | teilweise: einfache Mischarten ja, gelernte Stellenwahl nur vier Takte |
| Harte Schnitte, Crossfades, tempoangepasste Übergänge | erfüllt |
| Mashup als Audiodatei exportieren | erfüllt, mit den einfachen Mischarten |
| Evaluation: Qualität der Repräsentationen, Aussagekraft der Metrik | erfüllt (Abschnitt 5.6) |
| Evaluation: Qualität der Übergänge | teilweise: drei Arten der Stellenwahl und direkte Optimierung, keine trainierten Controller |
| Evaluation: Vergleich der Übergangsstrategien | teilweise, sobald die Mittelwerte des harten Schnitts im Text stehen |
| Evaluation: Korrekturaufwand, Nutzbarkeit für Tanz, mehrere Beispiel-Mashups | offen: ein Export aus drei Songs, ohne Bewertung |

## 6. Was stimmt und was gut ist

- **Die Zahlen.** Alle acht Zeilen des Hörversuchs samt Intervallen lassen sich aus deiner Anhangstabelle nachrechnen. Alle 35 Werte der Controller-Tabelle stimmen mit deiner Matrix. Die fünf Parameterzahlen stimmen mit der Architektur im Code. Der zweite Leser hat das unabhängig bestätigt, dazu die Tabelle zur Fortsetzungsaufgabe.
- **Die Methodenangaben.** Gewichte, Hyperparameter, Schwellen und die Größen der Fortsetzungsaufgabe stehen im Text wie im Code. Die acht Ausnahmen stehen in A5, Nr. 5.
- **Die Ehrlichkeit.** Die Arbeit behauptet nichts, was die Daten nicht tragen. Negative Ergebnisse stehen offen da.
- **Die Kontrollen.** Der Tausch der Controls prüft, ob das Netz wirklich auf seine Eingabe reagiert. Die getrennten Fenster für MERT haben ein Leck aufgedeckt und behoben.
- **Kapitel 2.** Klar gegliedert, jede Arbeit nach Aufgabe, Aufsicht, Ausgabe und Bewertung eingeordnet. So lesbar soll der Rest werden.
- **Abschnitt 1.1.** Die Motivation ist anschaulich und vom Tanz her gedacht.
- **Verweise und Literatur.** Alle Verweise lösen auf, alle 31 Einträge werden zitiert.

## 7. Was nicht geprüft wurde

- **Code.** Von mir nicht vollständig gelesen: der variable Pfad, `extract_track.py`, `dataset_export.py`, der Regel-Ranker, der Rasterabgleich, `p10_*`, `hoertest/`, der größte Teil der Oberfläche. Aus diesen Modulen habe ich nur die Stellen nachgesehen, die der zweite Leser genannt hat.
- **Literatur.** Nachgeschlagen: Kim et al. (stimmt), Argüello et al. (stimmt), Hein (stimmt, die öffentliche Zusammenfassung nennt ein einzelnes Trainingsbeispiel), Zehren et al. (siehe B7). Die übrigen Einträge sind nicht einzeln geprüft.
- **Satz.** Die Arbeit ließ sich mit einem Platzhalter für die Zitate setzen: 72 Seiten ohne Literaturverzeichnis. Das Literaturverzeichnis im Satz ist nicht geprüft.
- **Private Daten** unter `output/` und einzelne Wertungen habe ich nicht gesehen.

## 8. Vor der Abgabe

1. Testsuite aus einem frischen Checkout.
2. PDF neu bauen, jede Seite mit neuer Abbildung oder Tabelle ansehen.
3. Alle Verweise auf Tabellen und Abbildungen nachziehen.
4. Die Probe: Gib Kurzfassung, Einleitung und Fazit jemandem, der das Projekt nicht kennt. Wenn diese Person danach in drei Sätzen sagen kann, was du gebaut und was du herausgefunden hast, ist A1 gelungen.
5. Hauptrepository und `overleaf/` zusammen committen, damit der Zeiger auf den abgegebenen Stand zeigt.

## 9. Was sich gegenüber der Fassung vom 6.12. geändert hat

Fehler in der alten Fassung, hier berichtigt:

- „39-mal SHA“ war falsch gezählt. Die Suche hat Wörter wie „shared“ und „shape“ mitgezählt. Richtig sind 7. „bridge“ steht 10-mal für das Übergangsfenster, nicht 33-mal. Die übrigen 23 Treffer sind „BeatBridge“. Die Zählung von „not“ ist gestrichen, sie sagt nichts aus.
- Die Lernrate der TCN-Läufe: Der Code hat einen Pfad mit Aufwärmen und Abstufen. Deine berichteten Läufe haben ihn nicht benutzt (`p05/p06_configs.json`, `p06/evidence.json`). Der Prüfauftrag entfällt.
- „Für diesen Pfad spricht alles dafür, dass man den Controller nicht hört“ ging zu weit. Der Hörversuch misst Qualität, nicht Hörbarkeit. Neue Fassung in Abschnitt 5.2.
- Die Vorlagen für die Abbildungen sind älter, als ich geschrieben hatte. Du musst mehr neu zeichnen. Deshalb drei Pflichtabbildungen statt sechs.
- In Abschnitt 5.1 fehlten drei Einzelheiten: die Mittelung zweier Stützstellen bei Transienten und Gain-Änderung, die Gültigkeitsmasken, und dass ein stiller Stem nicht zählt.
- Zeilennummern: `transition_builder.py:374` statt `:373`, `:384-391` statt `:381-388`. Die Obergrenze von 64 gilt je Aufnahmegruppe, nicht je Aufnahme. Die Oberfläche zeigt Taktanfänge, nicht alle Schläge.
- Hein: Die Angabe „one training example“ ist durch die öffentliche Zusammenfassung gedeckt. Der Vorbehalt entfällt.

Neu:

- A1: der Absatz, warum im Hörversuch kein trainierter Controller läuft; Kürzel und Cache-Detail im Fazit.
- A4: Kürzel vor ihrer Einführung (`R3`, `R4`, `P5`).
- A5, Nr. 3: die aufgeschlüsselte Stellenwahl.
- A5, Nr. 5: acht Stellen, an denen Text und Code auseinanderliegen, und die konstanten Eingabekanäle.
- A5, Nr. 6: beide angemeldeten Titel aufs Titelblatt, Entscheidung vom 7.12.
- B5 bis B7: 53 gegen 54, Parameterzahl der Köpfe, Raster der festen Controller, DSP, Vorgabe „Informatik“ auf dem Titelblatt.

Umgestellt: Verlustfunktion und Oberfläche stehen jetzt an zweiter Stelle. Die kurzen inhaltlichen Punkte sind Pflicht. Das Vereinheitlichen der Begriffe im ganzen Text und das Verschieben in den Anhang stehen hinter der Pflicht, weil sie viel Zeit kosten und Verweise brechen können.

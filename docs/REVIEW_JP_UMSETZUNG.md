# Review JP – Umsetzungsplan und Übergabe

## Betreuungsreview vom 8. Dezember 2026

Umgesetzt in Overleaf `ca9ef4b`. Die Kapitelangaben beziehen sich auf die [gesetzte Fassung](../output/thesis_review_20261208_r23/CGThesis.pdf). Grundlage sind die [Abnahme](../review_jp/ABNAHME_20261208.md) und der [Abgleich mit der Zweitmeinung](../review_jp/zweitmeinung/ABGLEICH_20261208.md).

| Punkt | Umsetzung im Manuskript |
|---|---|
| A1 | Kapitel 2.1 führt *proxy loss* als Fachbegriff für *mixing error* ein. Controller und *per-transition fit* haben in Text, Tabellen und Diagrammen dieselben Namen. |
| A2 | Die Abschnitte über Audioanalyse, Kandidaten, Training und Bewertung führen vom jeweiligen Eingang zur Frage und zum Ergebnis des Schritts. |
| A3 | Abschnitt 3.6 erklärt die vier Controller im Überblick. Auf die Basiskurven und Renderer folgen die Verlustfunktion und die einzelnen Modelle. |
| A4 | Kapitel 4 beginnt mit dem grafischen Editor. Die Komponententabelle hat zwei Spalten. Abschnitt 3.4.2 beschreibt den lokalen Tempotest. |
| A5 | Kapitel 3 führt die Scoring-Heads, Modellstarts und den Score für fertiges Audio ein. Kapitel 5 erklärt die über gemeinsame Aufnahmen verbundenen Paare. |
| A6 | Die früheren Datensätze, der Einpersonenversuch vom November und die doppelte Beschreibung des fehlgeschlagenen Laufs sind gekürzt. In 5.3 steht das Ergebnis mit isolierten Ausschnitten zuerst. |
| A7 | Abschnitt 3.3 nennt je Versuch Zähleinheit, Trainings- und Auswertungsumfang. Für die variable Validierung unterscheidet er 636 exportierte von 622 angenommenen Fenstern. |
| A8 | Audiobegriffe wie dBFS, True Peak und Chroma sind erklärt. Die vollständige Kanalliste ist im begleitenden Repository verortet. |
| A9 | Abschnitt 3.8.2 zeigt drei Formeln mit definierten Vorzeichen und Beträgen. Der Gesangs- und Transiententerm wird musikalisch eingeführt. Das Fazit nennt 72,24 % und 68,49 % als Grundwerte. |
| B1 | Abschnitt 5.6 vergleicht den Schnitt (3,92) mit Equal Power (4,50) und der angepassten Kurve (4,46). Jede Sitzung hörte je Paar nur einen Schnitt. |
| B2 | Abschnitt 3.8.2 nennt die Entscheidung über beide Pilotsitzungen vor der Entblindung und die spätere Zustimmung der Betreuung. |
| B3 und B4 | Kapitel 2 trennt verwendete Analysemethoden von Forschungsbeispielen und benennt die tatsächlich geprüften Modell-, Ranking- und Hörbedingungen. |
| B5 | Die Bildunterschrift zu Abbildung 4.1 weist den gezeigten Editor als deutschsprachig aus. |
| C | Kapitel 5 folgt der Reihenfolge Stellenwahl, Mischen, Hören. Die Kapitelleisten zeigen den Editorzweig. Die drei Tempoberechnungen stehen beisammen, die Methodengrenzen in Kapitel 6.4 und Abbildung 3.2 neben dem zugehörigen Text. |

**Entscheidung zur Abgabefrist.** Die Empfehlung aus dem Review, die Abgabe vom 6. Dezember auszuschließen, ist durch die ausdrückliche Freigabe der Betreuung überholt. Die Hauptanalyse umfasst elf abgeschlossene Sitzungen. Abschnitt 3.8.2 und Anhang A.1 nennen die zehn fristgerechten und die eine spätere Abgabe. [Prüfjournal](Bemerkungen.md#08122026--betreuungsreview-vom-8-dezember-und-freigegebene-hörstudienkohorte)

## Abnahme der Korrekturen zu A5.5, A1 und B2

Die drei Manuskriptbefunde der Gegenprüfung sind geschlossen. Für die Abgabe stehen die projektfremde Drei-Satz-Leseprobe sowie die Commits des Autors für Thesis und Hauptrepository aus. [Abgabefassung](../output/thesis_abgabe_20261207_korrigiert/CGThesis.pdf) · [Leseprobe](../output/thesis_abgabe_20261207_korrigiert/Leseprobe.pdf) · [Prüfjournal](Bemerkungen.md#07122026--prüfung-der-korrekturen-zu-a55-a1-und-b2)

## Gegenprüfung der Arbeitsliste vom 7. Dezember 2026

Die aktuelle Arbeitskopie erfüllt die technischen Abgabeschritte 1–3. Vor der Abgabe ist die Beschreibung der festen Trainer in A5.5 zu präzisieren. Auf CPU erzwingen sie deterministische Algorithmen, auf CUDA ist der Warnmodus aktiv. Das Fazit verwendet „MERT“ ohne Erläuterung im Kapitel. Zu B2 sind einzelne Formulierungen aus dem Projektjournal und Zahlenreihen übrig. Leseprobe und beide Autor-Commits stehen weiterhin aus. [Prüfung nach Arbeitspunkten](Bemerkungen.md#07122026--verifikation-von-b2a83fe-und-447200c)

## Schlusskorrektur vom 7. Dezember 2026

Die beiden Textbefunde aus der Nachprüfung und die redaktionellen Restpunkte B2, B3 und B7 sind in der [Abgabefassung](../output/thesis_abgabe_20261207/CGThesis.pdf) umgesetzt. Abschnitt 1.1 führt Abbildung 1.1 ein. Methoden- und Implementierungskapitel beschreiben die Rasterprüfung für die interaktive Suche. Der Zahlenabgleich umfasst die neuen Tabellen 5.6 und 5.8. Für die Abgabe bleiben die projektfremde Leseprobe und die beiden Commits des Autors. [Prüfjournal](Bemerkungen.md#07122026--schlussfassung-nach-b2-b3-und-b7)

## Nachprüfung der Übergabe vom 7. Dezember 2026

Die [Abnahme Punkt für Punkt](Bemerkungen.md#07122026--nachprüfung-der-betreuungscommits-am-arbeitsbaum) präzisiert die folgende Übergabe. Im Manuskript die GUI-Suche in A5.4 auf geschätzte Takte mit beobachteten Beats eingrenzen und die Systemübersicht im Einleitungstext aufrufen. Redaktionelle Reststellen betreffen B2, B3 und die Überschriftenschreibung aus B7. Ausstehende Abgabeschritte des Autors sind die Leseprobe mit einer projektfremden Person sowie die Commits mit allen neuen Abbildungen, den beiden zusätzlichen Plänen und dem aktualisierten Thesis-Gitlink.

## Übergabe der Manuskriptfassung vom 7. Dezember 2026

Die [Betreuungsrückmeldung vom 7.12.](../review_jp/RUECKMELDUNG_20261207.md) hat Vorrang vor den folgenden historischen Aufträgen. A1–A5 sind im Manuskript umgesetzt. Die Ergänzungen B1–B8 umfassen zwei Ergebnisgrafiken, die redaktionelle Straffung, ergänzte Methodendaten, die Quellenprüfung und zwei weitere technische Mashup-Exporte. F16-8 ist in der Ergebniseinordnung korrigiert. Die Entscheidung der Betreuung zum Umfang steht in Abschnitt 1 der Rückmeldung. Für die Abgabe stehen die menschliche Leseprobe und die beiden Autor-Commits aus. [Geprüfte PDF](../output/thesis_revision_20261207/CGThesis.pdf) · [Prüfläufe und offene empirische Fragen](Bemerkungen.md#07122026--umsetzung-der-letzten-beiden-betreuungscommits)

## Übergabe aus dem frischen P16-Gesamtaudit am 5. Dezember 2026

**Nächster Auftrag ist F.** Neun der zehn Modellclips im historischen P10-Sichtungspaket gehören zu anderen Cues als den Erstplätzen des isolierten Studienkopfs (F16-7). § 5.6 schreibt die Differenz der Kosinusreferenzen zu eng einer Rechenoperation zu (F16-8). Die Endstudie verwendete bei allen sieben Paaren den vorgesehenen Kopf. Die 13 P12-Berichtsdateien und der vollständige P14-Export sind bytegleich reproduziert. F16-2 und F16-6 bleiben extern bzw. persönlich offen. [Aktuelles Urteil und Abnahmekriterien](REVIEW_JP_ABSCHLUSSAUDIT.md#gesamturteil-am-aktuellen-arbeitsbaum)

## Abnahme von § 2.8 und § 5.1 am 5. Dezember 2026

Die beiden letzten Textstellen zu F16-4 sind im neuen Schluss-PDF gegen die historische R3-Tauschmatrix geprüft. Damit sind F16-1, F16-3, F16-4 und F16-5 abgenommen. Ausstehend sind die formale Entscheidung der Betreuung (F16-2) und die persönlichen Hör- und Bedienprüfungen (F16-6). [Abschlussaudit mit Seitenbelegen](REVIEW_JP_ABSCHLUSSAUDIT.md#schlussabnahme-der-beiden-textstellen-zu-f16-4)

## Unabhängiger Schlussreview der Vorfassung am 5. Dezember 2026

Für F16-4 bleiben die Aussagen in § 2.8 und § 5.1 zum Vergleich mit der festen Trainingskurve zu präzisieren. Diskussion, Fazit und Messwerte sind bestätigt. F16-5 ist behoben. F16-2 und F16-6 bleiben extern offen. [Fundstellen und Korrektur für F](REVIEW_JP_ABSCHLUSSAUDIT.md#unabhängiger-schlussreview-zu-f16-4-und-f16-5)

## Abnahme nach den beiden Restkorrekturen am 5. Dezember 2026

F16-4 und F16-5 sind im neuen Schlussbuild fachlich abgenommen. F16-1 und F16-3 waren bereits bestätigt. F16-2 bleibt bei der Betreuung. Bei F16-6 stehen die persönlichen Hör- und Bedienprüfungen aus. [Abnahme und Belege je Befund](REVIEW_JP_ABSCHLUSSAUDIT.md#abnahme-der-restkorrekturen-f16-4-und-f16-5)

## Unabhängige Nachprüfung nach F am 5. Dezember 2026

F16-1 (P12-Abschlusslauf) und F16-3 (Rotation) sind bestätigt. F16-4 und F16-5 benötigen zwei Textkorrekturen am Vergleich mit der festen Kurve und an der Darstellung der Verlustfunktion. F16-2 bleibt bei der Betreuung. Bei F16-6 fehlen die persönlichen Prüfungen. [Befunde und konkrete Abnahmekriterien](REVIEW_JP_ABSCHLUSSAUDIT.md#unabhängige-nachprüfung-des-f-korrekturstands)

## Meldung der Umsetzung vor der Nachprüfung am 5. Dezember 2026

Vier Befunde sind behoben. Der datierte P12-Einstieg reproduziert den Ausnahmeabschluss mit allen acht CSVs. Das Register führt die Rotationserhebung als gültigen Studienlauf. Die Thesis beschreibt den R3- und den MERT-Vergleich samt den Eingaben des Proxy-Loss. F16-2 bleibt bei der Betreuung. Bei F16-6 ist die technische P14-Kreuzprüfung zugeordnet. Die noch fehlenden menschlichen Prüfungen bleiben offen. [Entscheidung je Befund](REVIEW_JP_ABSCHLUSSAUDIT.md#korrekturstand-nach-f) · [Korrigierte Thesis](../output/review_jp_20261118/f_p16/run01/thesis_final/CGThesis.pdf)

## Ausgangsbefund von P16 vor F am 5. Dezember 2026

Der [Abschlussaudit](REVIEW_JP_ABSCHLUSSAUDIT.md) reproduziert die P12-Schlussmatrix aus den Ratingereignissen, die gepaarten Controllerwerte, die Retrievalwerte und den Drei-Song-Export. Für die Endauswertung gilt das rotierende Institutspaket. Der dokumentierte reguläre Berichtseinstieg akzeptiert den tatsächlichen Ausnahmeabschluss ohne belegte Fristuhrzeit nicht. **Nächster Auftrag ist F**, mit den sechs priorisierten Befunden des Audits. Die formale Aufgabenabdeckung und die menschlichen Sichtungen bleiben offen. [Eigene Prüfläufe](Bemerkungen.md#05122026--p16-unabhängiger-abschlussaudit)

## P15 abgeschlossen am 5. Dezember 2026

Die [Thesis, Run07](../output/review_jp_20261118/p15_thesis/run07/CGThesis.pdf) führt die drei Fragen bis zu den abgeschlossenen Versuchen. [Evidenzzuordnung](RESULTS_EVIDENCE_LEDGER.md#p15--antworten-nach-abschluss-von-run03-am-05122026) und Anhang A.3 verknüpfen die Aussagen mit P06, P09/P10 und Run03. P5 bleibt ein historischer Entwicklungsvergleich. Alle 76 Seiten sind gesichtet, 31 Literaturkeys und 266 interne PDF-Links sind geprüft. Der unabhängige Abschlussaudit P16 bleibt ein eigener Auftrag.

## P12 abgeschlossen am 5. Dezember 2026

Der Autor hat den Endbestand bestätigt. Die erneut versiegelten Abgaben und alle fachlichen Ergebnisfelder stimmen mit dem privaten Abzug vom 02.12. überein. Alle Abgaben liegen vor dem genannten Endtag. Die ausstehende Integration in die Thesis (P15) umfasst die deskriptiven Befunde und die protokollierten Abweichungen. [Abschluss und Übergabe](masterarbeit/review_jp_20261118/p12/auswertung.md)

## P12 am 2. Dezember 2026

Nach der verblindeten Bestandsaufnahme wurde der gesicherte Abzug auf ausdrücklichen Wunsch des Autors für ihn privat entblindet und ausgewertet. Für die Endfassung folgen der Abschlussabzug und die Dokumentation der frühen Einsicht. [Prüfjournal](Bemerkungen.md#02122026--private-entblindung-vor-erhebungsschluss)

Der reguläre Zwischenabzug umfasst 16 Starts und zehn vollständige Sitzungen mit 490 geprüften Wertungsclips. Darin sind beide zugelassenen Erstabgaben bereits enthalten. Die Erhebung läuft laut Autor bis Freitag, 04.12.2026. H1–H3 und die Metrikkorrelationen folgen nach Schließung und Versiegelung, anschließend P15. [Zwischenstand und Auswertungsweg](masterarbeit/review_jp_20261118/p12/auswertung.md)

## Rückmeldung vom 25. November 2026

| Auftrag von JP | Stand und Nachweis |
|---|---|
| § 9.1 · Rotation einschalten | Für die Erhebung ist `output/institut_hoertest/run03_rotation/` vorgesehen. Die 63 Run03-Master ergeben je Sitzung 42 reguläre Übergänge und sieben wechselnde harte Schnitte. Das feste Paket vom 23.11. ist archiviert. [Betrieb und Zuteilung](../hoertest/README.md) |
| § 9.2–3, A–F · Erhebung vorbereiten | Heimteilnahme ist laut Mitteilung des Autors vom 25.11. freigegeben. Ein fester Endtermin mit offener Teilnehmerzahl ist vereinbart, das Datum fehlt noch. Einladung und neutraler Tempo-Hörbogen liegen vor. Ausstehend sind die Urteile für die zwei Entwicklungspaare, die technische Durchhörkontrolle aller 63 Master, der externe Pilot über HTTPS, der Betriebsnachweis einschließlich Sicherung und Aufbewahrung sowie der Nutzercommit vor der Einladung. [Protokoll V2](EVALUATION_PROTOCOL_V2.md) · [Einladung](../hoertest/EINLADUNG.md) · [Hörbogen](../output/review_jp_20261118/cue_tempo/blind_20261125/hoeren/Hoerbogen.md) |
| § 9.4–6 · MERT und Tempo | Auf der Auswahl-Validation beträgt MERT minus klassisch im Mittel +3,75 Prozentpunkte, das gepaarte 95-%-Intervall über 53 Quellgruppen reicht von +1,65 bis +5,84. Die Normierung entfernt weitgehend den absoluten Fensterpegel. Kapitel 5 nennt die zulässigen Stellen für jedes Paar, darunter 13 für P06. [MERT-Bericht](masterarbeit/REVIEW_JP_MERT_FENSTER_20261123.md) · [Tempo-Bericht](masterarbeit/REVIEW_JP_TEMPO_20261123.md) |
| § 9.7–10 · Export und Belege | Der Einzelrenderer schützt die Eingaben, der Mashup-Export prüft das beobachtete Raster. Die Audioregression verwendet eine echte Tempodehnung. Die Tempofaktoren sind im manuellen Sequenzplan unbegrenzt, der gemeinsame Peak-Gain lässt Pegelunterschiede bestehen. Das Anhören des Drei-Song-Beispiels bleibt offen. Das Audit vom 23.11. ist als historisch markiert, die Zeilenenden der drei P09-/P10-Belege sind festgelegt. [P14](masterarbeit/review_jp_20261118/p14/mashup.md) · [Prüfjournal](Bemerkungen.md) |
| § 9.11–12 · Historische Modellpfade | Die CLI kennzeichnet den eingestellten Proxy-Lehrer. Die aktuellen Ranking-Ergebnisse stammen aus dem Fortsetzungsversuch. Kapitel 3 und 5 ordnen Feature-/Audio-Raster, das globale Tempo im Render-Score, das ältere Beatmatching, die Gewichtung der variablen Batches, R4-Resume und die Full-Band-Glättung ein. [Controllerprotokoll](DIFFERENTIABLE_CONTROL_PROTOCOL.md) · [Trainingsprotokoll](TCN_BILSTM_CONTROL_MODEL_PROTOCOL.md) |

Die folgenden datierten Einträge beschreiben den jeweiligen früheren Arbeitsstand. Nach P12 werden in Kapitel 5 die **tatsächlich besetzten** Schnittanker und Hörorte ausgewiesen. Die formale Aufgabenabdeckung bleibt bei der Betreuung offen. [Aktuelle Rückmeldung](../review_jp/RUECKMELDUNG_20261125.md)

**Reviewkorrekturen vom 24. November.** Die fünf Textbefunde aus R_P15_01 sind in § 3.8.3 und § 5.5 umgesetzt. Die neu gebaute Thesis, Tabellen 5.3/5.4 und die betroffenen Seiten sind geprüft. P15 bleibt bis zur Teilnehmerauswertung in P12 und zum anschließenden Gesamttextabgleich offen. [Review R_P15_01](masterarbeit/review_jp_20261118/reviews/R_P15_01.md) · [Prüfläufe](Bemerkungen.md#24112026--fünf-textkorrekturen-nach-r_p15_01)

**24. November 2026 · P15 vor P12.** Run03 für den Institutshörtest liegt vor. Kapitel 3–5 enthalten die Fortsetzungsaufgabe, die Auswahl-Validation, die gepaarten Controllerdiagnosen und den durchgehenden Baseline-Export. Der [Ledger](RESULTS_EVIDENCE_LEDGER.md#p15-vor-p12--zuordnung-der-leitfragen-am-24112026) ordnet F1–F3 den Experimenten zu. Für den Abschluss fehlen echte, gesicherte Teilnehmerbewertungen.

Nach P12 in Kapitel 3 bei `sec:methodology-institute` die tatsächliche Durchführung und Abweichungen nachtragen. In Kapitel 5 bei `sec:results-institute` Stichprobe, Ausschlüsse, Nenner, deskriptive H1–H3-Kontraste, Intervalle, Sensitivität, Ankerbesetzung und Korrelationen einsetzen. Dort schließt der Hörvergleich an die Offlinebefunde aus `sec:results-ranking` an. Danach Fragen und Beiträge in der Einleitung, Diskussion, Fazit, beide Abstracts und Anhang mit den belegten Antworten abgleichen. [Prüfläufe](Bemerkungen.md#24112026--p15-vor-den-teilnehmerbewertungen)

**Historischer Stand vom 23. November 2026 vor Run03.** Die Betreuung hat sieben Paare und eine deskriptive Auswertung festgelegt. Für die Erhebung gilt Protokollversion 2. Die Entscheidung über den neuen Studienkopf ist gefallen (isoliertes MERT, Stufe 2, Seed 20260926, Epoche 6). Die alten run01/run02-Player sind historische Pakete. Laut Autor bleibt die Tempo-Hörprobe offen. Danach folgen der finale Stimuluslauf und die Prüfung am Hörplatz. [Rückmeldung](../review_jp/RUECKMELDUNG_20261122.md) · [Protokoll V2](EVALUATION_PROTOCOL_V2.md) · [MERT-Gegenversuch und Auswahl](masterarbeit/REVIEW_JP_MERT_FENSTER_20261123.md)

**Nachweis zu den früheren Commitvorbehalten.** Der Autorencommit `4651e51` enthält den P06-Code, beide Prüfberichte, die korrigierte Komponentenmatrix und die P10-Auswahl vom 19. November. Er erfüllt damit F-8 für diesen Stand. Die revidierte Studienauswahl und Protokoll V2 sind inzwischen in `e61ae2d` enthalten, das Institutspaket in `69a5c59`. Die Berichte vom 19. November dokumentieren technische Kreuzprüfungen im Projekt.

**P01-Freeze am 19.11.2026:** Auf ausdrücklichen Commitauftrag des Autors
mit der konfigurierten menschlichen Git-Identität erstellt. Commit
`2a70dc185bbcf62806d5d426783e03f347c01dd6` enthält das Protokoll, die
korrigierte run04-Population, Herkunfts-/Expositionsnachweise und historische
Stände, den P01-Review sowie Auditcode und dessen neun bestandene Tests.
Elf disjunkte Paare aus 22 zulässigen Aufnahmen sind festgelegt.
Der [Freeze-Nachweis](masterarbeit/review_jp_20261118/p01/FREEZE_RECEIPT.json)
bindet die Git-Dateibytes per SHA-256. Der rohe Status `awaiting_user_commit`
in der unveränderten erzeugten Paarliste ist historisch; Commit und Nachweis
erfüllen den Freeze. Keine Audioverwendung oder Modellinstallation erfolgt.
Der gesonderte P06-Nutzercommit (F-8) bleibt davon unberührt.

## Auftrag und Entscheidungsstand

**Leitfrage.** Entscheidet bei einem kurzen EDM-Übergang eher die Wahl der Übergangspunkte (*Wo*) oder die Form der Mixing-Kurven (*Wie*)? Wählt eine selbstüberwacht gelernte Fortsetzungsmetrik die Übergangspunkte besser als Regeln und klassische Merkmale?

Der Autor beauftragt den vollständigen Aktionsplan. F1 untersucht Wo/Wie im Hörversuch. F2 vergleicht Repräsentationen offline und prüft die Cue-Wahl gegen Hörurteile. F3 untersucht, wie viel eingabeabhängige Controls über eine feste optimierte Kurve hinaus leisten. Zum Lieferumfang gehören außerdem Abschnittsauswahl, Mashup-Export und Baselineübergänge von **1, 2, 3 und 4 Takten**. Die frühere Empfehlung „zuerst nur Diagnose“ und die Beschränkung vom 11. November auf die damalige Thesisrevision sind als historische Entscheidungen erhalten. [Aktionsplan](../review_jp/ZUSAMMENFASSUNG_UND_AKTIONSPLAN.md) · [Arbeitsrahmen und Prompts](masterarbeit/UMSETZUNGSPROMPTS_REVIEW_JP_20261118.md) · [frühere Einordnung](masterarbeit/REVIEW_JP_EINORDNUNG_20261118.md) · [Autorenauftrag vom 11. November](masterarbeit/AUFTRAG_THESIS_UEBERARBEITUNG_20261111.md)

| Phase 0 | Entscheidung des Autors und Herkunft am 18.11. | Zuständiges Paket, Ergebnis und Abnahme |
|---|---|---|
| E1 · Leitfrage | Wo/Wie und SSL für die Cue-Wahl sind beauftragt. Laut Autor liegt keine datierte Betreuungsrückmeldung vor. | P01 legt die Kontraste zu F1/F2 fest. P15 ordnet F1–F3 je einer Untersuchung und einer belegten Antwort zu. |
| E2 · Pflichtteile | Abschnittsauswahl, Mashup und 1–4 Takte gehören zum Softwareumfang. Auf Nachfrage schließt der Autor in der Thesis die GUI-Darstellung sowie Nachweise zu manuellem Korrekturaufwand und Tanznutzen aus. P03/P13/P14 bearbeiten den bestehenden Bedienweg. Eine Zustimmung der Betreuung zur formalen Aufgabenabdeckung ist offen. | P13 weist vier Baselinelängen nach. P14 exportiert eine Sequenz aus mindestens drei Songs. P15 beschreibt das Verfahren und den Export gemäß Autorenumfang. P16 führt die formale Abdeckung separat. |
| E3 · Zugang zum Hörversuch | Der Autor hat am 18.11. die Nutzung aller Musik für Hörversuche und das Anhören durch weitere Personen ausdrücklich bestätigt, einschließlich der geplanten mindestens drei Hörenden. Bedingungen sind nichtöffentliche Durchführung und keine Weitergabe. Grundlage ist die Auskunft des Autors. Ein separater Lizenz- oder Rechtegeberbeleg wurde nicht vorgelegt. | P11 plant den geschlossenen Hörversuch auf dieser Grundlage und dokumentiert Material, Zugang und Auflagen. Der Autor organisiert den Zugang. P12 benötigt tatsächlich abgeschlossene menschliche Bewertungen. |
| E4 · Begriffe | „Selbstüberwacht“ gilt für das Lernen der Fortsetzung aus der Aufnahme. Der Controller optimiert label-frei gegen eine Proxy-Verlustfunktion. Keine datierte Betreuungsrückmeldung laut Autor. | P06 kennzeichnet Referenz und Objective, P09 dokumentiert Positivpaare/Negative und Lernziel. P15 prüft beide Abstracts und Kapitel auf konsistente Begriffe. |
| E5 · Gegenstand der Metrik | Zuerst die Fortsetzung über die Cue-Lücke. Eine Metrik für die Stem-Überlagerung bleibt Ausblick. Keine datierte Betreuungsrückmeldung laut Autor. | P08 prüft die Geometrie, P10 weist Fortsetzungs-Retrieval nach, P15 benennt die Grenze der Aussage. O1 erhält bei Zeitreserve einen eigenen Versuch. |

**Abgefragte Entscheidungen.** Zur Frage „Welche Pflichtteile bestätigt die Betreuung, und sind GUI, Korrekturaufwand oder Tanznutzen in der Thesis nachzuweisen?“ liegt die oben dokumentierte Autorenfestlegung vor. Für die Betreuung bleibt die kurze Frage offen: „Decken Abschnittsauswahl, Mashup und 1–4 Takte zusammen mit F1–F3 die Aufgabenstellung bei entfallender GUI-Darstellung und ohne Nachweise zu Korrekturaufwand und Tanznutzen ab?“ Eine datierte Antwort kann hier ergänzt werden. Nach der Erlaubnis für Material, mindestens drei Hörende und Zugang wurde ausdrücklich gefragt. Die Antwort zu E3 gilt für den geschlossenen Versuch. Ein unabhängiger Lizenznachweis bleibt als Beleglücke ausgewiesen. E1/E4/E5 laufen nach Autorenauftrag. Keine dieser formalen Rückmeldungen ist Voraussetzung für P01–P03.

**Termin.** Der **27.11.2026** ist der vom Autor genannte interne Zieltermin, um vor Abgabe Zeit für Reviews zu lassen. Er ist weder Datum eines Betreuungsbeschlusses noch belegter Abgabetermin. Der Aktionsplan schätzt den gesamten Umfang auf 18–21 Arbeitstage. Die vier Wochen unten beschreiben die fachliche Reihenfolge. Beim Zieltermin wird der tatsächlich erreichte und geprüfte Stand ausgewiesen.

## Lokaler Bestand als Ausgangspunkt

Inventur am 18.11. auf dem Autorenrechner. Grundlagen sind Dateimetadaten, JSON-Manifeste, Runhistorien und lokale Systemabfragen. Die Dataset- und Run-IDs dienen als Schlüssel für P02/P06. Zahl der Dateien, Zahl der exportierten Beispiele und Zahl unabhängiger Aufnahmen haben unterschiedliche Bedeutungen. [Prüfprotokoll](Bemerkungen.md) · [Evidence Ledger D1–D4, R1–R5, S1 und Hörsätze](RESULTS_EVIDENCE_LEDGER.md)

### Rechner, Analysemodelle und Audio

| Ressource | Lokaler Nachweis | Verwendung |
|---|---|---|
| Rechenplatz | Windows 11 Build 26200, Intel Core i9-10850K (10 Kerne/20 Threads), 63,9 GiB nutzbarer physischer RAM. NVIDIA GeForce RTX 5070 Ti, 16.303 MiB VRAM, Treiber 621.14. Laufwerk D: rund 2,94 TiB frei bei der Abfrage. | Projekt-venv Python 3.14.2, PyTorch 2.13.0+cu130, CUDA 13.0 zur Laufzeit verfügbar. P07 misst Speicherbedarf und Durchsatz seiner gewählten MERT-Variante separat. |
| HTDemucs | Demucs 4.1.0. Lokaler Hub-Snapshot `adefossez/HTDemucs`, Revision `bf35a81b663819a8255c8fefee17f9d812b786b5`. `955717e8.safetensors`, 84.025.440 Bytes, dokumentierte SHA-256 `d9fa14133cfcc034a6758923bb3a8ca9f8dfd0b582134643bbf83f72c17576dd`. | Vocal-Merkmale D1/D2. In P03 an den tatsächlichen Vertrag binden. [Modellprovenienz](PRETRAINED_MODELS.md) |
| BS-RoFormer | `bs-roformer-infer` 0.1.1. Unter `output/feature_cache/model_artifacts/roformer_models/roformer-model-bs-roformer-sw-by-jarredou/` liegen `BS-Rofo-SW-Fixed.ckpt` (699.412.152 Bytes) und die YAML-Konfiguration. Stem-Manifest meldet SHA-256 `24e7d35ee9c64415673d3fd33e06a67cac2c103c5df6267ba1576459c775916e` und Config-SHA `52df622c95ff3c1f4e1389f476ed737581a2c2dc12324d52c9763be9ccd2be2b`. | Vocal-Merkmale D3/D4. Gewichts- und Stemprovenienz sind über Cachemanifeste verknüpft. |
| MERT, optionale Modelle | `hf cache list --revisions` weist im lokalen Standardcache nur den fachlich relevanten HTDemucs-Snapshot aus. Kein MERT-Snapshot dort. In der Projekt-venv fehlen `transformers`, `torchaudio` und `beat-this`. All-In-One ist laut Modellprotokoll ein geprüfter, inaktiver Kandidat. `aufTAKTCl.exe` liegt im Repo. | P07 bestimmt MERT-Variante, kompatible Umgebung, offizielle Revision, Lizenz und Gewichtshash. O2 prüft Beat This! bei Reserve. |
| Audio und Recording-Gruppen | Unter `musik/` stehen 517 FLAC-Dateien (20 direkt, 99 Q-dance, 398 PRIVE/Scantraxx). `output/corpora/prive_scantraxx_extension_v2_20260923_run01/summary.json` meldet 484 Tracks und 473 Recording-Gruppen. Dazu gehören `recording_groups.json`, `corpus_manifest.json` und die Split-Autoritäten. Der ältere Ordner mit Suffix `failed_recording_conflict01` ist ein Fehlversuch. | Eingaben für P01. Erst der Abgleich mit allen historischen Verwendungen belegt neue Gruppen. Die 517 Dateien oder vorhandene Testzuordnungen sind kein Nachweis für 10–12 neue Paare. |

### Datensätze und Caches

Alle sieben Exportverzeichnisse unter `output/datasets/` enthalten ein eigenes `manifest.json`. Die Spalte Umfang zählt exportierte Beispiele in der Reihenfolge Train/Validation/Test.

| Bestand | Verzeichnis unter `output/datasets/` | Dataset-ID | Umfang und Vertrag |
|---|---|---|---|
| D1 | `feature_protocol_v1_top3_4bar_track_split_20260731` | `f9044dc259b7296c8b28` | 45/9/9, 4 Takte, Format/Featureprotokoll 1, Demucs. Test durch Direkt-Control-Hörsatz P2 exponiert. |
| D2 | `feature_protocol_v1_extended_bpm145_165_top10_4bar_split_20260805` | `52bc9d1cebfd1b82d2ea` | 370/50/60, 4 Takte, Format/Featureprotokoll 1, Demucs, 111 Trackzuordnungen. Trainingsbestand von R1–R3. |
| D3 | `variable_v2_strict_20260820_selected_roformer_run01` | `2a9679f687c50696692b` | Je Länge 105/12/21, insgesamt 552 bei 2/4/6/8 Takten, Format/Featureprotokoll 2, RoFormer. |
| D4 | `prive_scantraxx_extension_variable_v2_fp2_roformer_2-4-6-8bar_top1x3_split20260923_run02_local_four_four` | `2a124caf5625b4c8f683` | 663/159/0 je 2, 4, 6 Takte und 660/159/0 bei 8, insgesamt 3.285, Format/Featureprotokoll 2, RoFormer. R4 nutzt davon 3.271. |
| PRIVE-Vorläufer | `prive_scantraxx_extension_variable_v2_fp2_roformer_2-4-6-8bar_top1x3_split20260923_run01` | `6be39995e91c0063a933` | Je Länge 36/2/0. Eigener Export vor D4. |
| PRIVE-Smoke | `prive_scantraxx_extension_variable_v2_fp2_roformer_smoke_20260924_run01` | `9ca33e505ed2ce9ab3cc` | Je Länge 2/2/0. |
| Format-1-Smoke | `smoke_feature_protocol_v1_ghost_rebirth_20260731` | `91c79afaa53ab20230f6` | 3/0/0, 4 Takte. |

| Lokaler Cache unter `output/` | Nachweis und Anschluss |
|---|---|
| `pre_analysis/prive_scantraxx_extension_merge_v2_20260923_run01/` | 466 verschachtelte `v2/*/*/analysis.json`. Der Analysevertrag und die Fallback-Provenienz sind für P03 maßgeblich. Weitere historische Analyse-Roots stehen neben `pre_analysis/`. |
| Trackfeatures und Stems | In `feature_cache/` liegen 73 Track-Feature-Manifeste (72 Demucs, eines ohne Backend-Angabe). `feature_cache_variable_v2_roformer_20260821/` hat 54. Die PRIVE-Roots `feature_cache_prive_scantraxx_extension_fp2_roformer_20260923_run01/`, `feature_cache_prive_scantraxx_extension_fp2_roformer_20260923_run02_local_four_four/` und `feature_cache_prive_scantraxx_extension_fp2_roformer_smoke_20260924_run01/` haben 23, 287 und 6. `four_model_shared_feature_cache_20260927/` hat 5. Gezählt wurde `feature_protocol_v1/*/*/manifest.json`. Mehrere Cachekonfigurationen pro Track sind möglich. P07 prüft Raster, Tempo, Backend und Kanalvertrag vor Wiederverwendung. Die Stem-Manifeste stehen unter `model_artifacts/`. |
| `ml_cache/bridge_waveform_v1/` und `ml_cache/bridge_waveform_v2_vocal/` | 474 bzw. 534 `example-*`-Verzeichnisse mit konfigurationsabhängigen Unterordnern. P06 bindet R1 an Zwei-Band-, R2 an Vocal- und R3 an seine Full-Band-Renderkonfiguration. |
| `ml_cache/variable_bridge_waveform_v2/prive_scantraxx_extension_run02_wandb_full_20260926/` | Der R4-Vertrag bindet `manifest.json` und `index.json` (SHA-256 `902e53a8491354000adcc9acad9f94d39eceae2a96a662891190438881c4c30c`). `materialization_report.json` weist 2.649 Train-, 622 akzeptierte Validation- und 14 verworfene Validation-Beispiele aus. Der benachbarte Cache ohne `_full` hat einen anderen Index. |

### Die September-Controller

Fundort ist jeweils `output/training_runs/` **+** das unten angegebene Verzeichnis. Die vier Verträge nennen Seed **20260926**, 11.025 Hz, Filterkern 127 und Patience 6. Die Optimiererbeschreibung im Review ist daher für jeden Lauf am Manifest zu prüfen. Start/Best sind Validation-Proxys innerhalb der jeweiligen Zeile. P02 erfasst die vollständigen Verträge. P06 führt die experimentellen Vergleiche erst später aus.

| Lauf, Run-ID und Verzeichnis | Dataset, Renderer, Objective | Erste protokollierte Epoche → gewählte Referenz, Laufende |
|---|---|---|
| R1 · `a58a9c78fd7a0d82e326` · `prive_scantraxx_all_models_dataset_v1_time_shared_mlp_v1_20260926_run01` | D2, MLP v1, Zwei-Band, v4 | E0 0,421035 → Best E1 0,415208. Early Stop E7. |
| R2 · `a4dd5017c7adcc734f19` · `prive_scantraxx_all_models_dataset_v1_vocal_time_shared_mlp_v2_20260926_run01` | D2, Vocal-MLP v2, Stem-Renderer, v5 | E0 0,350723 → Best E34 0,324910. Early Stop E40. E38 liegt numerisch tiefer, die Auswahl verwendet `min_delta`. Vocal-Start mit geringem Ducking. |
| R3 · `a8472463aa58d06d4616` · `prive_scantraxx_all_models_dataset_v1_tcn_bilstm_transition_control_v1_20260926_run01` | D2, fester TCN/BiLSTM, Full-Band, zehn Regler, v4 | E0 1,938312 → Best E18 0,320778. Early Stop E24. Lineare Hauptgains, EQ/Ducking initial 0,5. |
| R4 · `627905c3371fdd8c8ea4` · `prive_scantraxx_all_models_dataset_v2_variable_tcn_bilstm_20260926_run01` | D4, variabler TCN/BiLSTM, Stem-Renderer, v5 zeitnormiert | E1 **nach Training** 0,252060 → Minimum E34 0,227169. Reguläres Ende E40. Eine historische E0 fehlt. `io_audit.json` weist null Testzugriffe aus. |

Für alle vier Läufe sind Historie, `checkpoints/best.pt` und `checkpoints/latest.pt` gegen die Manifesthashes geprüft. Weitere historische Bestände sind August-Controller, synthetische Cue-Ranker-Smokes und W&B-Sweeps. Der feste Sweep S1 ist im Ledger mit 92 CSV-Zeilen und 35 abgeschlossenen Läufen dokumentiert. Der korrigierte Hörsatz P5 vom November enthält 19 Fünffach-Gleichstände bei fünf gerichteten Trackpaaren und einem Rater. Ein weiteres gehörtes Beispiel blieb ohne Ranking. Der September-Hörsatz mit fehlerhaftem Variable-Render ist ausgemustert. [Hörtestanalyse](LISTENING_STUDY_ANALYSE_20261106.md)

## Welche Reviewfragen die Pakete entscheiden

| Reviewpunkt | Bearbeitung und geforderter Nachweis |
|---|---|
| B1/B2, N5 · Repräsentation und Metrik | P07–P10 lernen Fortsetzung aus derselben Aufnahme über eine zeitliche Lücke. Der Proxy-Lehrer des alten Rankers ist eingestellt. Regelformel, Render-Metrik und Objective teilen die Annahme einer 6-dB-Senke. P12 prüft ihren Bezug zu unabhängigen menschlichen Urteilen innerhalb der Paare. |
| B3, N3 · Eingabeabhängigkeit und Objective | P05/P06 prüfen neutrale Initialisierung, feste −6-dB-Energievorlage, praktisch inaktive Schutzterme, konstanten Transientenbeitrag, Randoptima und eingeschränkten Kurvenbereich je Pfad. Die 99,9 % des Reviews beziehen sich auf den gedämpften frischen Full-Band-TCN auf neun alten Validation-Beispielen und auf seinen eigenen Start als Nenner. Audioabweichungen und Lossanteile der August-Untersuchung sind Ausgangshypothesen für R1–R4. |
| B4, N7/N8 · Aufgabenstellung und Anwendung | P00 dokumentiert E2/E3. P03 prüft inverse Cue-Skalierung, Vocal-Backend des GUI- und Rankingpfads, Normalisierung sowie als Erfolg wiederverwendete Fallbacks. Absolute Windows-Pfade und aufTAKT-Abhängigkeit als Portabilitätsgrenzen prüfen/dokumentieren. P13/P14 prüfen Längen, Strategien und Kanten nach Umsortieren. |
| N1/N6 · Abhängigkeiten und Exposition | Wiederverwendete Cues/Tracks, kleine Validation, einzelne Seeds und alte Hör-/Testsplits begrenzen die historischen Befunde. P01 erfasst Recording-Gruppen und jede frühere Verwendung. P06/P09 berichten Seeds, P12 Unsicherheit über Paare und Personen. |
| N2 · Unvergleichbare Bedingungen | P02 trennt D2/D4, Protokolle 1/2, Backends, Renderer, Objective, Optimierer, Start und Auswahlregel. P04 kontrolliert die Renderbedingungen. Der historische P5-Export mit 44,1 kHz/Kern 511, gemeinsamem Peak-Gain und Format-1-Cues auch für R4 ist als solcher einzuordnen. |
| N4 · Eingaben | P06/P07 prüfen die 13 zwischen Beispielen gleichen der 54 Kanäle, die im größeren Bestand zusätzlich konstanten globalen Kanäle, schwache Tonartkonfidenz und fehlenden Außenkontext der Controller. Positions-/Phasenkanäle können zeitlich informativ sein. P07 definiert die 41 audiobezogenen Kanäle für den neuen Vergleich separat. |

## Regeln und Abnahmen für alle Experimente

| Grundsatz | Verantwortliche Pakete und Ergebnis | Überprüfbares Abschlusskriterium |
|---|---|---|
| G1 · Ein Faktor pro Kontrast | P01 spezifiziert, P02/P06/P09/P12 weisen pro Kontrast die konstante Konfiguration aus. | Vergleichszeilen nennen Faktor und Kontrollen. Mehrfachunterschiede tragen die Kennzeichnung „explorativ“. Beim faktoriellen Hörversuch sind die auszuwertenden Kontraste vorab benannt. |
| G2 · Finale Population einfrieren | P01 erstellt datiertes Protokoll und Hash-/Gruppenliste für 10–12 möglichst disjunkte Paare aus 20–24 neuen Recording-Gruppen. | Abgleich gegen Training, Validation, frühere Tests, Hören und Entwicklung dokumentiert. Autor committet Protokoll und Liste vor Experimenten der Phasen 2/3. Finale Tracks erst in den festgelegten Evaluationsschritten verwenden. |
| G3 · Gemeinsamer Auswertungspfad | P04 erzeugt eine Tabelle für alle Bedingungen, P11 nutzt denselben Renderpfad. | Abtastrate, Kernel, Fenster, Kontext und Gain stimmen je Vergleich überein. LUFS-Messfenster, Ziel, Peakbehandlung und Proxy vor/nach Normalisierung sind dokumentiert. Equal Power ist zweimal bitgleich. |
| G4 · Gepaarte Baselines | P04/P06 vergleichen Equal Power, auf Train optimierte feste Kurve, Modell und direkte Optimierung je Beispiel. | Je R1–R4 identische Beispiele, Renderer und Objective. Zwischen Pfaden nur relative Größen wie Gewinn gegenüber Equal Power und Anteil am direkt erreichten Gewinn. Nenner und undefinierte Anteile ausweisen. |
| G5 · Trackpaar als Einheit | P01 definiert Gruppen, P06/P09 planen mindestens drei Seeds für Hauptkonfigurationen, P12 berechnet Paar-Bootstrap. | Tabelle nennt Paare und Seeds, gemeinsame Tracks und Grenzen der Unabhängigkeit sind berücksichtigt. Einzelner TCN-Diagnoselauf und deterministischer Kosinus sind eigens ausgewiesen. |
| G6 · Qualität durch Hörurteil | P10 trennt Retrieval von Qualität, P11/P12 erheben und analysieren echte Urteile. | Jede perzeptuelle Aussage verweist auf echte Ratings und deren Population. Metrikkorrelationen stehen als sekundäre Ergebnisse. |
| G7 · Vorab festlegen | P01/P11 datieren Hypothesen, primäre Kennzahl, Kontraste, Ausschlüsse, Auswertung und Ausweichpfad. | Die Festlegungen sind vor der jeweiligen Auswertung, in P11 vor Finalrender und Ratings, nachweisbar. P12 listet Abweichungen und nachträgliche Beobachtungen gesondert. |
| G8 · Runvertrag bei Inferenz | P03/P04 binden Backend, Normalisierung, Modellkonfiguration, Tempo- und Cue-Skalierung an den tatsächlichen Run. | Fachliche Regressionen für beide BPM-Richtungen, gleiche BPM, Backend-Mismatch und Cache-Retry bestehen. Unverträgliche Verträge lösen eine nachvollziehbare Meldung aus. |
| G9 · Eine Vergleichsmatrix | P02 erweitert den bestehenden Ledger, P06/P10/P12/P15 ergänzen ihre Ergebnisse. | Jede empirische Kapitel-5-Zahl und jede neue Ergebnisbehauptung ist mit Fundstelle und Matrixzeile belegbar. Dataset, Split, Gruppen-/Track-/Paarzahl, Features, Backend, Renderer/Config, Objective, Abtastrate, Seed, Referenz, Checkpointregel und Artefakt sind eingetragen oder als fehlend belegt. |
| G10 · Pfade begrenzen | P00 grenzt den Arbeitsumfang ab, P16 prüft Änderungen dagegen. | Weitere Controllerarchitekturen und Hyperparametersweeps sind eingestellt. 6-/8-Takt-Daten, Caches, Checkpoints und Manifeste bleiben als historische Diagnose lesbar. Keine neuen Sweeps für diese Längen. Proxy-Lehrer eingestellt, Stem-Überlagerungsmetrik im Ausblick, kein Ausbau allgemeiner Provenienzwerkzeuge. |

## Arbeitspakete, Ergebnispfade und Abnahme

**Pfadreservierung vom 18.11.** Die Tabelle reserviert die erste Ausführung je Paket. Ein Verzeichnis in der Spalte „Lokales Ziel“ ist relativ zu `output/review_jp_20261118/`; z. B. heißt das P06-Ziel vollständig `output/review_jp_20261118/p06_controller/run01/`. Das Register reserviert Namen, die einzelnen Läufe legen ihre Verzeichnisse erst beim Schreiben an. Eine Korrektur erhält `run02` usw. Resume ist nur für denselben unvollständigen Lauf mit übereinstimmendem Vertrag vorgesehen. Mehrere Bedingungen/Seeds innerhalb eines Laufs erhalten eigene Unterverzeichnisse und Manifestzeilen. `output/` ist Git-ignoriert. Das P01-Protokoll, seine echte Hashliste und die in der Thesis zitierten Tabellen/Nachweise gehören an versionierbare Pfade. Originale, ältere Datensätze, Manifeste, Gewichte und Hörurteile bleiben unter den bestehenden Pfaden erhalten.

| Paket und Status | Abhängigkeit | Lokales Ziel | Dauerhafter Nachweis bzw. Liefergegenstand |
|---|---|---|---|
| P00 · abgeschlossen | Autorenauftrag | entfällt | Diese Aufgabenliste, [STATUS](STATUS.md), [Testprotokoll](Bemerkungen.md) |
| P01 · abgeschlossen und eingefroren am 19.11. | P00 | `p01_exposition/run04/` | Commit `2a70dc1`, 22 zulässige Gruppen, drei ungeklärt, elf disjunkte Paare. [Freeze-Nachweis](masterarbeit/review_jp_20261118/p01/FREEZE_RECEIPT.json) · [Review und Befundstatus](masterarbeit/review_jp_20261118/reviews/R_P01_01.md) · [Paarliste](masterarbeit/review_jp_20261118/p01/evaluation_population.json) |
| P02 · abgeschlossen am 18.11. | P00 | entfällt (Auswertung vorhandener Artefakte) | [Additive Matrix](RESULTS_EVIDENCE_LEDGER.md#p02--vergleichsmatrix-für-kapitel-5-2026-11-18), [Kapitelabdeckung](RESULTS_EVIDENCE_LEDGER.md#kapitel-5-abdeckung), [offene P06-Bedingungen](RESULTS_EVIDENCE_LEDGER.md#an-p06-übergebene-vergleichsbedingungen), [Prüfungen](Bemerkungen.md) |
| P03 · abgeschlossen am 18.11. | P00 | entfällt (Codekorrektur und Regression) | [Vertrag, Altartefakte und P04-Übergabe](masterarbeit/REVIEW_JP_P03_INFERENZ_20261118.md), 105 gezielte Tests, fünf Best-Checkpoint-Forwards |
| P04 · abgeschlossen am 18.11. | P01-Protokoll, Entwicklungsmaterial und P03 erfüllt | `p04_render/run02/` | [Vertrag, Smokes und Aufrufe für P06/P11](masterarbeit/REVIEW_JP_P04_RENDER_20261118.md). Vier native Profile, 16 Diagnosezeilen und sieben nachgemessene PCM24-Stimuli |
| P05 · abgeschlossen am 18.11. | P04 | `p05_initialisierung/run03/` | [Initialisierungsvertrag, Entwicklungsprobe und sieben benannte P06-Läufe](masterarbeit/REVIEW_JP_P05_INITIALISIERUNG_20261118.md). Fünf samplegleiche Starts mit wirksamem Gradienten, vier identische September-Replays und variable E0 |
| P06 · abgeschlossen am 18.11. | P02, P04, P05 | `p06_controller/run01/` | Sieben abgeschlossene Trainingsläufe, sieben native Profil-/Längenreferenzen, 14 Modell-/Längenauswertungen. [F3-Kapitel](masterarbeit/REVIEW_JP_P06_CONTROLLER_20261118.md), [historische Matrix mit überholten Paarintervallen](masterarbeit/review_jp_20261118/p06/matrix.csv), [Run-/Checkpointnachweis](masterarbeit/review_jp_20261118/p06/evidence.json). [Review R_P06_01](masterarbeit/review_jp_20261118/reviews/R_P06_01.md) abgeschlossen. F hat die Intervalle korrigiert. Der Autorencommit `4651e51` enthält die Korrektur. [Gültige Matrix run02](masterarbeit/review_jp_20261118/p06_run02/matrix.csv) |
| P07 · abgeschlossen am 19.11. | P01-Freeze durch Commit `2a70dc1` erfüllt | `p07/full/manifest.json` | 236 Train- und 54 Validation-Originale, 472 Train-Augmentierungen, beide Repräsentationen. Vollaudit und 38 Regressionen bestanden. [Vertrag](masterarbeit/REVIEW_JP_P07_REPRAESENTATIONEN_20261119.md) · [Prüfnachweis](masterarbeit/P07_VERIFIED_20261119.json) |
| P08 · abgeschlossen am 19.11. | P07 erfüllt | `p08_paare/run02/` | 12.999 Trainingsqueries, 2.830 feste Neunerpanels, 844 zusätzliche Intro↔Drop-Kontraste. [Taktschema und Samplingvertrag](masterarbeit/REVIEW_JP_P08_PAARE_20261119.md) · [Vollaudit](masterarbeit/P08_VERIFIED_20261119.json) · [beide Trainings-Smokes](masterarbeit/P08_SMOKE_20261119.json) |
| P09 · abgeschlossen am 19.11. | P08 erfüllt | `p09_metrik/run01/` | Zwei Referenzen, zwölf trainierte Köpfe, 360 Epochen. [Parameter, Ergebnistabelle und Lernverläufe](masterarbeit/REVIEW_JP_P09_METRIK_20261119.md) · [geprüfte Checkpoints](masterarbeit/P09_VERIFIED_20261119.json) |
| P10 · umgesetzt am 19.11. | P09 erfüllt | `p10_ranking/run01/` | [14 Offlinebedingungen, Kontrollfälle und Studienkopf](masterarbeit/REVIEW_JP_P10_RANKING_20261119.md), 26 Entwicklungspaare, reproduzierter CLI-Batch. [Zehn A/B-Paare für den Autor](../output/review_jp_20261118/p10_ranking/run02/autorensichtung/Sichtung.md). Autorensichtung offen. R_P10_01 und F abgeschlossen. |
| P09/P10 · Fensterrevision vom 23.11. | Identische P08-Panels, Seeds und Budgets | `mert_fenster/train01/` | Neu trainierte Stufe 2 erreicht im Mittel 72,24 % auf der Auswahl-Validation. Für Protokoll V2 gilt der Checkpoint aus Epoche 6, Studienseed 20260926. [Vergleich und Auswahl](masterarbeit/REVIEW_JP_MERT_FENSTER_20261123.md) |
| P11 · Rotationserhebung durchgeführt | Sieben disjunkte Paare, rotierender Schnitt nach Betreuungsentscheidung | `output/institut_hoertest/run03_rotation/` | 63 Master, je Sitzung 49 Wertungsclips auf der Skala 1–7. Erforderlich ist das abgespielte Übergangsfenster. `run03_49` mit festen Regel-Ankern ist der historische Stand vom 23.11. [Durchführung](../hoertest/PROTOKOLL.md) · [Hörregel](../hoertest/DURCHFUEHRUNG_20261125.md) |
| P12 · Endauswertung am 05.12. bestätigt und reproduziert | Autor bestätigt Endbestand, Fristuhrzeit und genaue Schließzeit unbekannt | `p12_auswertung/abschluss_20261205/` | Zehn abgegebene Sitzungen, 70 vollständige Panels, 21 besetzte Paar×Anker-Zellen. [Gültiger Abschlusslauf](masterarbeit/review_jp_20261118/p12/auswertung.md#abschlusslauf-für-den-bestätigten-run03-bestand) |
| P13 · technisch abgeschlossen am 19.11. | P03 erfüllt | `p13_laengen/run03/` | Vier geprüfte Entwicklungs-WAVs, Standardbatch jetzt simple/fade/equal_power (zuvor zusätzlich tempo_fade). Expliziter Alias samplegleich, feste Modelle auf vier Takte beschränkt. [Fenster und Dateihashes](masterarbeit/review_jp_20261118/p13/verified.json). Der manuelle GUI-Durchklick durch den Autor steht aus. |
| P14 · technisch umgesetzt am 23.11. | P13, unabhängig von Ratings | `p14_mashup/run01/` | [Drei Entwicklungsaufnahmen, Abschnittsauswahl, WAV und Kantenmanifest](masterarbeit/review_jp_20261118/p14/mashup.md). Zwei identische Exporte, 65,324 s. Manueller Durchklick offen. |
| P15 · abgeschlossen am 05.12. | P06, P09/P10, P12 und P13/P14 belegt | [Thesis, Run07](../output/review_jp_20261118/p15_thesis/run07/CGThesis.pdf) | Endauswertung und Verfahrensabweichungen integriert, Quellen verifiziert, Zahlen nachgerechnet, Schlussbuild und Sichtprüfung abgeschlossen. |
| P16 · Audit am 05.12. durchgeführt | P15, frische Reviewsitzung | `p16_audit/run01/` | [Abdeckung, unabhängige Stichproben und Korrekturliste für F](REVIEW_JP_ABSCHLUSSAUDIT.md). Formale Abnahme offen. |
| R · Technische Reviews zu P01, P06, P10, P11 und P14 | Nach den jeweiligen Paketen | Berichte und Prüfjournal | [P11-Erstreview](masterarbeit/review_jp_20261118/reviews/R_P11_01.md), [P11 run02](masterarbeit/review_jp_20261118/reviews/R_P11_02.md), [technischer P14-Kreuzreview vom 23.11.](Bemerkungen.md#23112026--unabhängige-technische-kreuzprüfung-des-mashup-exports) und [unabhängiger P16-Replay](REVIEW_JP_ABSCHLUSSAUDIT.md). Der manuelle GUI- und Höreindruck bleibt offen. |
| F · bei Befund | zugehöriges R oder P16 | nächster freier Lauf des betroffenen Pakets | P01: vier Befunde behoben. P06: [Review R_P06_01](masterarbeit/review_jp_20261118/reviews/R_P06_01.md), ein P2-Befund zu den Intervallen für überlappende Trackpaare. F-1 bis F-7 sind behoben. F-8 ist durch `4651e51` erfüllt. |
| O1 · Reserve | Pflichtphasen einschließlich Studie abgeschlossen, Zeitreserve nach Woche 3 ausgewiesen | `o1_kritiker/run01/` | Separater Machbarkeitsbericht zum gelernten Kritiker |
| O2 · Reserve | dokumentierte Zeitreserve ohne Verschiebung der Pflichtteile | `o2_beat_this/run01/` | Optionaler Backend-/Cachevertrag, Entwicklungsvergleich und Migrationsgrenzen |

### Phase 0 und Phase 1 · Protokoll, Vergleichbarkeit, Diagnose (Woche 1)

- **0 / P00** (Ansatz ½ Tag). Abschluss ist die datierte Zuordnung E1–E5 und G1–G10 samt Bestandsnachweisen, reservierten Pfaden und Übergabe. Externe Antworten werden mit Herkunft und Datum nachgetragen.
- **1.1 / P01** (1 Tag). Zuerst für die 10–12 Paare die Zulässigkeit, Kennzahlen, Kontraste, Seeds, Budget, Checkpointregel, Renderkonfiguration, Ausschlüsse und Auswertungseinheit festlegen. Dateihashes, Versionen derselben Aufnahme und jede frühere Verwendung anhand von Korpus-, Run-, Batch- und Studienmanifesten prüfen. Auswahl nur aus Metadaten. Fehlende neue Recording-Gruppen und Paare exakt beziffern und nur das fehlende Material anfordern. Protokoll und Expositionsprüfung sind auch bei Materialmangel zu liefern. **Abnahme:** Protokoll und vollständige, reale Hash-/Gruppenliste für den Autorcommit vorbereitet. Für den Freeze den tatsächlichen Nutzercommit eintragen. Bis dahin bleiben Phase-2/3-Experimente gesperrt. Diagnose auf Entwicklungsdaten bleibt möglich.
- **1.2 / P02** (½ Tag). Empirische Zahlen in `overleaf/chapters/05_results.tex` auf D1–D4, R1–R5, S1, T1/T2, C1 und die historischen Hörsätze zurückführen. Prozentangaben aus Rohwerten nachrechnen, Mehrfachnennungen verlinken. **Abnahme:** Jede Zahl lässt sich einer Zeile „kontrollierter Vergleich“, „innerhalb eines Laufs“ oder „explorativ“ zuordnen. Fehlende Referenzbedingungen für P06 sind pro Pfad benannt.
- **1.3 / P03–P05** (Reviewansatz 1½ Tage). P03 bestätigt die Ursachen in `src/gui/ml_transition.py` (Vocal-Auswahl und Ziel-Cue), Datasetanwendung und `src/analysis/pre_analysis.py` (aufTAKT-Fehler, Cachetreffer und erneuter Versuch). Tests decken beide BPM-Richtungen, gleiche BPM, Backendabweichung und „Fallback → erfolgreicher Retry“ ab. P04 testet Zwei-Band mit linearer Positionsrampe gegen `EqualPowerFadeCut`, zweimal bitgleiches Equal Power und führt einen kleinen realen Entwicklungslauf durch. P05 prüft für jeden Controller Gain-Endpunkte, neutrales EQ/Ducking, gerendertes Startaudio und wirksame endliche Gradienten. Variable Runs protokollieren künftig eine echte E0. **Abnahme:** Drei getrennte Nachweise für Inferenzvertrag, Rendergleichheit und trainierbaren Equal-Power-Start. Alte Checkpoints sind über den Legacy-Vertrag lesbar.
- **1.4 / P06** (Reviewansatz 1–1½ Tage). Die [Review-Skripte](../review_jp/scripts/) an die vier tatsächlichen September-Verträge anbinden. Gepaarte Bedingungen gemäß G4, Eingaben vertauschen, Kurven-, komponentenweise Loss- und Audioabweichungen messen. MLP v1 und Vocal-MLP v2 jeweils mit drei vorab festgelegten Seeds wiederholen. Den festen TCN mindestens einmal mit echtem Equal-Power-Start trainieren und Daten, Budget und Objective für den Initialisierungsvergleich festhalten. R4 zunächst mit dem historischen Checkpoint diagnostizieren. **Abnahme:** Ergebnisse aller vier Pfade mit Referenz, Nenner, tatsächlichen Seeds, Streuung soweit schätzbar, Checkpoint und Legacy-/Neuvertrag. Direkte Optimierung mit endlichem Budget ist die erreichte Referenz. Der F3-Entwurf erklärt die gemessenen Unterschiede samt Grenzen.

### Phase 2 · Selbstüberwachte Fortsetzungsmetrik (Woche 2, 6–8 Arbeitstage)

- **2.1 / P07.** Unverändertes Originalaudio in 24 kHz mono, eingefrorenes MERT, alle Hidden Layers über tatsächliche Taktgrenzen mitteln. Parallel die 41 explizit benannten Audiokanäle mittels Mittelwert und Streuung über acht Halbbeats pro Takt aggregieren. Skalierung nur auf Train fitten. Zwei bis drei Produktionsvarianten je Track mit EQ, Pegel und leichtem Hall vorrechnen, Tonhöhe erhalten. **Abnahme:** Echte Caches beider Familien, Taktgrenzen, Cacheidentität und gemeinsame Gruppenzuordnung aller Fassungen getestet. Revision, Gewichts-SHA, Lizenz, Laufzeit und Speicherbedarf liegen vor.
- **2.2 / P08.** B ab Ziel-Cue T setzt dort ein, wo A bei S+L fortgesetzt würde. Positivbeispiel sind k Takte vor Downbeat d und k Takte ab d+L desselben Songs. Geometrie gegen Renderer und reale Metadaten prüfen. Zuerst L=4, L als explizite Eingabe für die späteren 1–4 Takte vorsehen und deren Gültigkeit beim Längenausbau prüfen. Negative kommen aus anderen Batchtracks, tempoähnlichen Tracks (höchstens 5 % Differenz) und strukturell abweichenden Stellen desselben Songs (>16 Takte Abstand). Falsche Negative in repetitiver Musik mit begründeter Debiased-Contrastive-Learning-Korrektur behandeln. **Abnahme:** Formel an Primärquelle geprüft, k/Seeds/Budget fixiert, reale gruppengetrennte Paare, reproduzierbare Validationnegative und erfolgreicher technischer Batch beider Familien.
- **2.3 / P09.** Gleiche Daten, Budgets, Seeds und Auswahlregel für MERT und klassische Merkmale. Leiter aus Stufe 0 (roher Kosinus, 0 Parameter), 1 (niedrigrangig bilinear, Richtwert 0,1 Mio.) und 2 (gerichtete Türme, je eine versteckte Schicht, Ausgabe 128, für MERT lernbare Schichtgewichte, Richtwert 0,5 Mio.). InfoNCE mit P08-Korrektur, Auswahl per Validation-Recall@1. **Abnahme:** Stufen 0–2 für beide Familien tatsächlich ausgeführt, trainierte Stufen je mit drei Seeds, deterministische Nullvariante einmal pro Familie. Tabelle nennt tatsächliche Parameter und Checkpoints. **Option Stufe 3:** Kreuz-Encoder auf `[a,b,a−b,a·b]` (Richtwert 0,5 Mio.) nur nach dokumentierter Notwendigkeit anhand Stufe 2 und bei Reserve. Nachweis ist entweder der begründete Verzicht oder eine separat markierte Ergebniszeile unter demselben Protokoll.
- **2.4 / P10.** Retrieval unter festen harten Negativen mit Recall@1 und MRR. Identitätsabkürzung anhand vorab definierter Muster, Same-Track-Negativen und Intro-/Drop-Kontrasten prüfen. Top-1-Übereinstimmung und Rangkorrelation mit `feature_baseline_v3` berichten. Widersprüchliche **Entwicklungsfälle** für etwa eine Stunde Sichtung durch den Autor bereitstellen und tatsächliches Anhören getrennt protokollieren. **Abnahme:** Offlinetabelle enthält beide Repräsentationen, Stufen/Seeds, Fallzahlen und Abkürzungstest.
- **2.5 / P10.** Nur eine gelernte Metrik mit bestandener Abkürzungsprüfung für die Studie auswählen. Bei Fehlschlag im festgelegten Budget Negative nachschärfen. Ansonsten rohen MERT-Kosinus als Nullvariante ohne neu trainierten Kopf dokumentieren. Klassischen Kosinus/Vergleich separat ausweisen. **Abnahme:** Auswahl, Ablehnungen und ggf. Nullvariante sind aus Validation allein reproduzierbar. Auch ein Ergebnis zugunsten der Regelformel beantwortet F2.
- **2.6 / P10.** Eigenen Ranker in `src/ranking/` über `ranking_method` in `src/batch_render.py` anbinden. **Abnahme:** Ein echter Entwicklungsbatch erzeugt Kandidaten, Rangfolge und Render mit der ausgewählten Methode. Der Hörversuch behält SSL/Regel/Zufall als Cue-Faktor.

### Phase 3 · Ein Hörversuch für beide Fragen (Woche 3, 3–4 Arbeitstage)

- **P11, Vorbereitung.** Vor Finalrender und Ratings H1 (SSL-Cues besser als Regel-Cues), H2 (Cue-Effekt größer als Kurveneffekt mit vorab beziffertem Kontrast) und H3 (direkt optimiert gegenüber Equal Power nicht unterlegen, vorab begründete Marge) festschreiben. Primäre Kennzahl, Umgang mit identischen Top-1-Cues, technischen Ausschlüssen, fehlenden Ratings und Ausweichanalyse datieren. Protokolländerungen nachvollziehbar halten.
- **P11, Material.** 10–12 Paare aus dem eingefrorenen Set, sechs gekreuzte Bedingungen aus SSL-Top-1/Regel-Top-1/Zufall unter den gefilterten Kandidaten × Equal Power/direkt optimiert (v4, Zwei-Band). Dazu ein eindeutig definierter harter Schnitt als Anker. Je Paar sieben Clips von rund 20 s mit gemeinsamem LUFS-Abgleich, blind und randomisiert. Player nach MUSHRA-Art, Skala 0–100, Kommentar optional. Erst mit Entwicklungsstimuli prüfen. **Abnahme:** Protokoll, funktionsfähiger Export, vollständiges Stimulusmanifest und für Hörende verborgene Zuordnung. Nach Review organisiert der Autor das nichtöffentliche Anhören für mindestens drei Personen, je etwa 30–40 min. Keine Weitergabe der Ausschnitte.
- **P12.** Nach tatsächlichem Abschluss Rohdaten sichern, Identitäten, Vollständigkeit, Ausschlüsse und Zuordnung prüfen, dann entblinden. Bewertung ~ Cue × Kurve mit zufälligen Effekten für Paar und Person. Ankerrolle separat behandeln, Bootstrap über unabhängige Trackpaare bzw. Gruppen mit geteilten Tracks. H1–H3 anhand der vorab festgelegten Kontraste auswerten. Sekundär die Korrelation von jeweils Proxy, Regel-, Render- und SSL-Metrik mit Ratings innerhalb der Paare untersuchen. **Abnahme:** Unveränderte Rohbewertungen lokal, Skript, Tabellen, Abbildungen und Abweichungsprotokoll reproduzieren die geplante Analyse. Bei Singularität greift der vorab definierte deskriptive Pfad. Falls später nur Eigenhören zulässig ist, vorab mehr unabhängige Paare einplanen und den Befund als explorativ kennzeichnen. Fehlen echte Exporte, ist nur das Werkzeug mit klar getrennten synthetischen Daten prüfbar.

### Phase 4 · Übergangslängen, Abschnittsauswahl und Export (parallel zu Phase 3, 2–3 Arbeitstage)

- **P13.** 1/2/3/4 Takte durch Kandidatenfilter, Konfiguration, Baseline-Renderer und vorhandene GUI führen. Takt-/Samplegrenzen, zu kurze Abschnitte, GUI-Modellbeschränkung und Legacy-Konfigurationen testen, je Länge einen Entwicklungsrender erzeugen. Feste Vier-Takt-Checkpoints bleiben auf vier Takte beschränkt. Die alten variablen 2/4/6/8-Verträge bleiben lesbar. Für `tempo_fade` zuerst das Aliasverhalten prüfen. Bei identischer Umsetzung den alten Konfigurationsnamen als Alias akzeptieren und nur eine Strategie ausweisen. Eine echte Tempokurve erfordert eine dokumentierte Variantenentscheidung. **Abnahme:** Vier technisch nutzbare Baselinelängen mit überprüften Fenstern, eindeutiger Strategieliste und dokumentiertem Stand der GUI-Bedienprüfung. Ein neuer ML-Längensweep ist für diese Abnahme entbehrlich.
- **P14.** Start-/Endgrenzen der ausgewählten Abschnitte sowie Cues und Kanten nach Umsortieren konsistent halten. Tempo über die ganze Sequenz führen, ursprüngliches Audio je Zielkoordinate einmal strecken. Paarvorschau und finaler Export nutzen die bestehenden Renderer. **Abnahme:** Mindestens drei Songs mit unterschiedlichen BPM und gemischten Übergangslängen im Bereich 1–4 als **eine** Datei exportiert. Tests decken alle vier Längen, Umsortieren, kurze Abschnitte, erwartete Gesamtdauer, exakte Kanten ohne doppelte/fehlende Samples und deterministischen Export ab.

### Phase 5 · Schreiben und Abschlussprüfung (Woche 4)

- **P15.** Zuordnung F1 → P12, F2 → P09/P10/P12, F3 → P06, jeweils mit Matrixzeilen und Grenzen. Kapitel 3–7 sowie Einleitung, Beiträge, deutsche/englische Zusammenfassung und Anhang angleichen. Related Work anhand von Fedorishin et al. (Audio Match Cutting, 2024), CPC, Debiased Contrastive Learning, MARBLE und SUPERB an Primärquellen prüfen. Historischen P5-Hörsatz und neue Studie getrennt berichten. E2 gilt auch für den Schreibumfang. **Abnahme:** Jede zentrale Antwort hat eine nachprüfbare Matrixzeile, negative Befunde sind berichtet. Gesamtbuild und Sichtprüfung der geänderten Seiten, Tabellen, Abbildungen und Verweise abgeschlossen.
- **P16.** Frischer Reviewer prüft alle Pflichtphasen, E/G, tatsächliche Rohartefakte, Stichproben zur Recording-Trennung/Exposition, Seeds, Baselines, Rendergleichheit, Randomisierung, echte Ratings/Hypothesen, Mashup und Thesisbuild. **Abnahme:** Priorisierter Bericht mit Fundstellen, geprüften Invarianten, offenen Formalia und Korrekturliste. Offene Pflichtteile bleiben offen.
- **R / F.** Je Review zwei bis drei tragende Behauptungen unabhängig an Code, Verträgen und Rohartefakten prüfen. Ergebnis sind Befunde mit Fundstelle, Auswirkung und Korrekturanforderung oder die konkret geprüften Invarianten. F überprüft jeden Befund und dokumentiert „behoben“, „widerlegt“ oder „offen“ mit Nachweis/Abhängigkeit. Geänderte Ergebnisse erhalten neue Pfade und die betroffenen Tests einen Eintrag in Bemerkungen.

### Reserven und Zeitrisiko

| Option | Voraussetzung und Arbeitspaket | Abschlusskriterium |
|---|---|---|
| Phase 6 · O1 | Bei Vorsprung nach Woche 3 und abgeschlossenen Pflichtphasen einschließlich Studie. Eingefrorene SSL-Fortsetzungsmetrik als differenzierbaren Kritiker für gerendertes Audio statt V-Vorlage prüfen. | Geometrie geeignet, Gradienten durch Renderer, Resampling und Encoder geprüft, kleiner Vergleich mit altem Proxy bei gleichen Daten/Starts/Budgets. Rechenkosten und mögliche Ausnutzung durch Lautheit, Spektralverformung oder Artefakte dokumentiert. Für einen neuen perzeptuellen Nachweis wären eine eigene Präregistrierung und echte Urteile erforderlich. |
| Beat This! · O2, Phase 4 optional | Bei Reserve Quelle, Gewichte und Lizenz prüfen. Optionalen Beat-/Downbeatadapter mit eigenem Backend-/Cachevertrag hinzufügen. | Synthetische Taktfälle und kuratierte Entwicklungsbeispiele geprüft, Laufzeit/Fehler ausgewiesen. Genauigkeit nur für vorhandene Referenzannotationen. Umfang einer Migration und verbleibende Plattformabhängigkeiten dokumentiert. |
| Stufe 3 / zusätzliche TCN-Seeds | P09 entscheidet Stufe 3 anhand Stufe 2. P06 priorisiert die geplanten MLP-Wiederholungen und den TCN-Lauf mit korrigiertem Start. | Reserven nach tatsächlicher Zeit und Befund protokolliert. Zusätzliche TCN-Seeds nur mit vorab benanntem Budget. Bei einem TCN-Seed bleibt die Aussage deskriptiv. |

Bei Zeitdruck zuerst O1, dann O2, dann Stufe 3 und zusätzliche TCN-Seeds streichen. 1.1 (Protokoll), 1.4 (Diagnose), 2.4 (Offlineprüfung) und Phase 3 (Hörversuch) bleiben priorisiert. Liefert SSL keinen Vorteil, wird der Vergleich als Ergebnis berichtet. Bei dauerhaftem Identitätskurzschluss greift die Nullvariante aus 2.5. 6/8 Takte bleiben historischer Bestand und Ausblick.

## F zu P06 am 19. November 2026

Die beiden Berichte bleiben einzeln erhalten. [R_P06_01](masterarbeit/review_jp_20261118/reviews/R_P06_01.md) vom 19.11. ist als unabhängiger Review gezeichnet, ohne namentlichen Verfasser oder belegte Sitzungsidentität. [R_P06_02](masterarbeit/REVIEW_JP_P06_UNABHAENGIG_20261119.md) vom selben Tag beschreibt eine eigene Reviewsitzung, ebenfalls ohne Verfassernamen. Der zweite Bericht ergänzt den ersten. Die Autorenidentität ist für beide nicht belegt.

| Befund | Status | Nachweis |
|---|---|---|
| R_P06_01 P2 und R_P06_02 F-1 | Behoben | Run02 zieht ganze Recording-Komponenten. D2 weist Paarspannweiten aus. |
| F-2 | Behoben | Kapitelauftakt und R2/R4-Diskussion benennen Auswahl und Messung auf derselben Validation. |
| F-3 | Behoben | F3 nennt fünf D2-Paare und zwei Aufnahmekomponenten im Auftakt. |
| F-4 | Behoben | Protokoll und run02 binden Reihenfolge, Vielfachheit, Gewichtung und Seed. Die unabhängige Variante B reproduziert alle vier R4-Intervalle. Im Journal steht die gültige Nachrechnung neben der Historie. |
| F-5 | Behoben | R3 EP-v1 mit einem Seed, Best E27 bei Budgetende E30, gegenüber Legacy Best E18 bei Patience-Ende E24. |
| F-6 | Behoben | R1-Befund auf den nach einer Epoche gewählten Zustand bezogen. |
| F-7 | Behoben | Beide Reviewberichte, belegbare Verfasserschaft und F-Status sind hier verzeichnet. |
| F-8 | Erfüllt laut Git-Baum am 23.11. | Der Autorencommit `4651e51` enthält P06-Code, beide Berichte, Belege sowie `p06_run02/matrix.csv` und `resampling.json`. |

[Rohdatenbezüge und korrigiertes Kapitel](masterarbeit/REVIEW_JP_P06_CONTROLLER_20261118.md) · [Evidenzmatrix](RESULTS_EVIDENCE_LEDGER.md)

## Übergabe an die nächsten Sitzungen

**R_P11_02 ist abgeschlossen.** Die unabhängige Rekonstruktion bestätigt 672 lokale Ankerbereiche, die 42 E/D-Rohsignalhashes, den B-Zuschnitt und 147 Teilnehmerkopien. Der neue P3-Befund betrifft den realen Hörplatz. Gleiche Audio-Kontexte lassen sich mit Dateianalyse den Selektoren zuordnen. Die [Durchführungsanleitung](masterarbeit/review_jp_20261118/p11/durchfuehrung.md) verlangt beaufsichtigte Playernutzung und Prüfung der Zugriffsbeschränkung durch die Versuchsleitung. Der Nutzercommit `16c525e` liegt vor. Die Prüfung am Hörplatz steht aus. P12 wartet auf abgeschlossene Originalexporte.

**F zu R_P11_01, 19.11.2026.** F-1 (lokales B-Raster), F-2 (gleiche Dateigröße), F-3 (Archivierung des alten Players), F-4 (datiertes Rasterkriterium) und F-6 (unabhängige Pegelreferenz) sind behoben. Zu F-1 ist zusätzlich der vermeintliche BPM-Widerspruch für P06 widerlegt. Zu F-4 belegt Commit `d476124` die bereits im August festgehaltenen Schwellen. **F-5 ist mit Nutzercommit `16c525e` behoben.** Beide Protokollfassungen und die drei Schlüsselbindungen wurden gegen den abgeschlossenen Lauf geprüft. Der [Korrekturbericht](masterarbeit/review_jp_20261118/p11/korrektur_run02.md) enthält Rohbelege und Einzelentscheidungen.

**F zu R_P10_01, 19.11.2026.** [Unveränderter Originalreview](masterarbeit/review_jp_20261118/reviews/R_P10_01.md) · [Nachrechnung und korrigierter Batch](../output/review_jp_20261118/p10_ranking/run02/review_check.json).

| Befund | Entscheidung und Beleg |
|---|---|
| R10-01 · behoben | CUDA mit nativer bf16-Unterstützung erzwungen. Run02 und das finale P04-Panelprotokoll binden die SSL-Laufzeit. |
| R10-02 · behoben | Automatisierter Paarbatch-Test mit gestubbtem MERT und echtem Render prüft Guard, Filter, Rang, Provenienz und Standardkonfiguration. |
| R10-03 · behoben | Auswahl-Validation und optimierte Epoche gekennzeichnet. Aufnahmeintervall bedingt auf den festen Checkpoint 83,2–87,9 %. |
| R10-04 · behoben | Querübertragung als offene H1-Annahme für P12 und P15 benannt. |
| R10-05 · behoben | Bericht und Status benennen die mit Struktur gekoppelte zeitliche Nähe. |
| R10-06 · behoben | Tabellenlabel präzisiert die gleichgewichtete Mittelung über 13 Schichten vor dem Kosinus. |
| R10-07 · behoben | Batchvertrag erläutert den Regelrang im gemeinsam gültigen Pool. |
| R10-08 · behoben | Primäre Gewichtung nach Datei-SHA, Sensitivität nach Recording-Gruppe 85,33 %. Die ursprüngliche F2-Regel gilt weiter. |
| R10-09 · behoben | Paarstreuung, t-Intervall und uniformer Zufallsbezug im Bericht. |
| R10-10 · behoben | Run02-Anleitung trennt Entwicklungsnotizen von Präferenzdaten, Zuordnung erst nach Notizen öffnen. |
| R10-11 · behoben | Geänderte Standardrenderer im P13-Register dokumentiert, expliziter Alias weiterhin unterstützt. |

Der Autorencommit `4651e51` enthält die damalige P10-Auswahl. Die tatsächliche Autorensichtung ist offen. Der historische P11-Lauf vom 19. November setzte das [datierte Studienprotokoll](masterarbeit/review_jp_20261118/p11/studienprotokoll.md) um.

1. **P01 · F und Freeze am 19.11. abgeschlossen.** Alle vier Befunde bearbeitet. Die Elferliste aus run04 und das Protokoll sind in `2a70dc1` eingefroren. Der Commit wurde auf ausdrücklichen Auftrag des Autors mit dessen konfigurierter Git-Identität erstellt. P07 kann beginnen. Der anschließende unabhängige P06-Review liegt vor.
2. **P02 abgeschlossen.** Die [Vergleichsmatrix](RESULTS_EVIDENCE_LEDGER.md#p02--vergleichsmatrix-für-kapitel-5-2026-11-18) deckt Kapitel 5 ab. Sie trennt R3s gedämpfte E0, R4s bereits trainierte E1 und Equal Power. R4 endete nach Patience in E40 bei Manifeststatus `completed`. Für P06 sind die [fehlenden Baselines und kontrollierten Wiederholungen je Pfad](RESULTS_EVIDENCE_LEDGER.md#an-p06-übergebene-vergleichsbedingungen) dokumentiert. P06 folgt nach P04/P05.
3. **P03 abgeschlossen.** Die [Übergabe an P04](masterarbeit/REVIEW_JP_P03_INFERENZ_20261118.md) dokumentiert Cue-Umrechnung, feste Eingabeverträge, Cache-Retry und historische Auswirkungen. P04 verwendet die vorhandenen Bridge- und Vertragshelfer für die gemeinsamen Renderbedingungen. Das P01-Protokoll und Entwicklungsmaterial bleiben Voraussetzungen.

4. **P04 abgeschlossen.** P05 kann den Audiozustand neuer Controller mit E im jeweils passenden nativen Profil prüfen. P06 erhält nach P05 die gepaarten E/F/M/D-Aufrufe. Für P11 liegen Panelvertrag und geprüfter Export bereit. Die drei realen Selektorwahlen und der finale Hörsatz folgen nach P10 und P01-Freeze. [Übergabe](masterarbeit/REVIEW_JP_P04_RENDER_20261118.md)

5. **P05 abgeschlossen.** Die größte Sampleabweichung beim frischen Equal-Power-Start betrug für alle fünf Controller null. P06 kann R1 und R2 mit jeweils drei Seeds, R3 mit dem historischen Vergleichsseed und R4 mit dem vorhandenen Best-Checkpoint untersuchen. [Nachweise und Startkonfigurationen](masterarbeit/REVIEW_JP_P05_INITIALISIERUNG_20261118.md)
6. **P06 abgeschlossen.** Bei R1 und R2 liegen je drei Seed-Historien vor. R3 erreichte mit dem neuen Ausgangsvertrag E30 und wählte E27, R4 ist auf allen vier zugelassenen Längen ausgewertet. Der unabhängige [Review R_P06_01](masterarbeit/review_jp_20261118/reviews/R_P06_01.md) bestätigt die Punktwerte und die sieben Trainingsendstände. Die Nachrechnung in run02 verwendet ganze Aufnahmekomponenten. Der P01-Freeze für P07 ist inzwischen mit `2a70dc1` erfüllt; der gesonderte P06-Commit bleibt offen. [Kapitel, Abbildung und Rohdatenbezüge](masterarbeit/REVIEW_JP_P06_CONTROLLER_20261118.md)

7. **P13 technisch abgeschlossen.** Im Batch und in der GUI sind 1–4 Takte nutzbar. Die vier zwölfsekündigen Equal-Power-Vorschauen aus D2-Train liegen in `output/review_jp_20261118/p13_laengen/run03/rendered/`. P14 bleibt ein unabhängiger Auftrag.
8. **P07 abgeschlossen.** P08 kann auf das geprüfte [Cachemanifest](../output/review_jp_20261118/p07/full/manifest.json) zugreifen. Der [Taktvertrag](masterarbeit/REVIEW_JP_P07_REPRAESENTATIONEN_20261119.md) beschreibt Rasterlücken, Varianten und Skalierung.
9. **P08 abgeschlossen.** Beide Familien lesen dieselben Query- und Kandidaten-IDs aus [run02](../output/review_jp_20261118/p08_paare/run02/manifest.json). P09 verwendet den ersten vollständigen Lauf der Kapazitätsleiter und die in P01 festgelegten Seeds. Die P08-Optimiererschritte dienten dem technischen Smoke.
10. **P09 abgeschlossen.** P10 erhält die [14 Zeilen mit Bestepochen und Gewichten](../output/review_jp_20261118/p09_metrik/run01/matrix.csv). Stufe 2 verbesserte den Retrieval-Recall in beiden Familien bei jedem Seed. Stufe 3 bleibt Reserve. Die Auswahl für den Hörversuch hängt vom P10-Abkürzungstest ab.
11. **P10 umgesetzt.** Der [Studiencheckpoint](masterarbeit/review_jp_20261118/p10/selection.json) bestand beide Kontrollen. R_P10_01 und F sind abgeschlossen. P11 übernimmt SSL/Regel/Zufall. Die optionale Notiz zum jeweiligen Entwicklungsclip entsteht beim tatsächlichen Anhören durch den Autor.
12. **P11-Material erstellt.** Alle elf Paare verarbeitet. Sieben vollständige Panels und vier dokumentierte Rasterausschlüsse. Der unabhängige P11-Review geht der geschlossenen Erhebung voraus. [Material und Reproduktion](masterarbeit/review_jp_20261118/p11/materialbericht.md)

Gemeinsame Dokumente nacheinander aktualisieren. P00 hat die Bestände identifiziert, die Artefaktpfade reserviert und die Prüfkriterien festgelegt. Die Ausführung der Experimente, Studien und Exporte gehört zu den ausgewiesenen Folgeaufträgen.

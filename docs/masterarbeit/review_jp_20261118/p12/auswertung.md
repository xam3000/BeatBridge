# P12 · Auswertung des Institutshörversuchs Run03

## Endstand vom 5. Dezember 2026

Der Autor bestätigte die Erhebung mit den vorliegenden Daten als abgeschlossen. Der neu versiegelte Endbestand reproduziert die zehn vollständigen Sitzungen im Abzug vom 02.12. und sämtliche fachlichen Ergebnisfelder. Die letzte vollständige Abgabe datiert vom 01.12., 21:53 Uhr MEZ. Eine genaue Schließzeit wurde nicht belegt. Der Abschlussnachweis stützt sich auf die Bestätigung des Autors und die Dateiprüfsummen. Für den Methodenteil sind die vorzeitige Entblindung am 02.12., die nachträgliche Zulassung der beiden Erstabgaben und die Designkenntnis einer beteiligten Person festgehalten. Für die Ergebnisdarstellung gilt der deskriptive Ausweichpfad mit sieben Paaren. [Abschlussbericht](../../../../output/review_jp_20261118/p12_auswertung/abschluss_20261205/BERICHT.md) · [Englischer Text für die Arbeit](../../../../output/review_jp_20261118/p12_auswertung/abschluss_20261205/thesis_text.md) · [Datennachweis](../../../../output/review_jp_20261118/p12_auswertung/abschluss_20261205/abschlussnachweis.json)

## Abschlusslauf für den bestätigten Run03-Bestand

Für die Endfassung gilt `run03_rotation`. Jede abgegebene Sitzung enthält für jedes der sieben Paare sechs reguläre Clips und einen rotierenden Schnitt. Aus den 63 Mastern ergeben sich je Sitzung 49 Wertungen auf der Skala 1–7. Bei den Wertungsclips zählt das vollständig gehörte Pflichtfenster, bei den beiden Übungen der ganze Clip. Die Übungen bleiben außerhalb der Auswertung. Der frühere Aufbau `run03_49` mit festen Regel-Ankern vom 23.11. ist archiviert.

Aus dem Projektstamm mit der Projekt-venv und den **privaten Originaldateien in ihren ursprünglichen Bytes** ausführen. Der letzte Parameter bezeichnet einen neuen Zielordner.

```powershell
$ende = 'output/review_jp_20261118/p12_auswertung/abschluss_20261205'
$schluessel = 'output/institut_hoertest/run03_rotation/study_key.json'
.venv\Scripts\python.exe -B -X utf8 -m src.evaluation.p12_report confirmed-20261205 hoertest/responses.sqlite "$ende/originale" $schluessel "$ende/abschlussnachweis.json" output/review_jp_20261118/p12_auswertung/replay_bestaetigt_01
```

Der Abschlussnachweis vom 05.12. bindet die SQLite-Datei, den Rotationsschlüssel (`cbf81658…`) und die Quittung der versiegelten Originale. Der Einstieg prüft den Nachweis, versiegelt eine Arbeitskopie der Datenbank erneut und vergleicht Sitzungen, Ereignisse und Abbrüche mit dem gesicherten Bestand. Er wertet die gebundenen Originale aus. Vorabfrist und Schließuhrzeit bleiben unbekannt. Die frühe Entblindung und die beiden nachträglich zugelassenen Erstabgaben stehen im Bericht. Die acht CSV-Dateien einschließlich der 21 besetzten Paar×Anker-Zellen sind im Prüflauf bytegleich mit der Schlussfassung.

Für die Übertragung gehören der Auswertungscode einschließlich `p12_report.py`, `p12_descriptive.py`, `recording_groups.py` und die im Projekt mitgelieferten Studienprotokolle zum Quellstand. Die vier privaten Eingaben sind der eigenständige SQLite-Abzug, der vollständige Ordner `originale` einschließlich Fensterindex, der Schlüssel und der Abschlussnachweis. Ein Zugriff auf Zwischenbericht, frühere Ausgabeskripte oder WAV-Dateien ist für diesen Lauf entbehrlich. [Einstieg](../../../../src/evaluation/p12_report.py) · [Prüfjournal](../../../Bemerkungen.md#05122026--f-nach-dem-abschlussaudit)

## Historischer Zwischenstand vom 2. Dezember 2026

**Nachtrag nach der verblindeten Bestandsaufnahme.** Der Autor hat am 02.12. eine private vorzeitige Entblindung und Auswertung des gesicherten Abzugs beauftragt. Sie ist durchgeführt und im Prüfjournal dokumentiert. Die numerischen Ergebnisse liegen lokal im privaten Output. Für die spätere Endauswertung ist die vorzeitige Kenntnis des Zwischenstands als Abweichung vom vorgesehenen Entblindungszeitpunkt auszuweisen. Das Erhebungsende bleibt Freitag, 04.12.2026. [Verfahrensnachweis](../../../Bemerkungen.md#02122026--private-entblindung-vor-erhebungsschluss)

Der aktualisierte Institutsabzug in `hoertest/responses.sqlite` enthält **16 gestartete Sitzungen, davon 10 mit Abgabe**. Jede dieser zehn Sitzungen enthält sieben vollständige Paarseiten. Für alle 490 Wertungsclips und alle 20 getrennten Übungsclips sind eine gültige Eingabe und die erforderliche Hörabdeckung belegt. Sechs Sitzungen sind noch offen. Zwei davon enthalten bereits Wertungen nach der Übung. Die andere Hörumgebung gaben neun der zehn abgeschlossenen Sitzungen an, das Institut eine. Der Autor nennt Freitag, den **4. Dezember 2026**, als Endtag. Die Uhrzeit und die tatsächliche Schließung stehen im Zwischenstand noch aus.

Der Autor hat alle Abgaben einschließlich der beiden Erstabgaben vom November zugelassen. Eine der beiden Personen gehörte zur Betreuung und kannte das Design, beim Hören aber nicht die Methodenzuordnung. Die drei Sitzungszeilen und alle 2.049 Ereignisse des Vorab-Abzugs liegen bereits identisch im aktuellen Bestand. Die zwei Erstabgaben zählen also einmal innerhalb der zehn. Beim endgültigen Export diese Überdeckung erneut prüfen. Ein byteidentischer Zwischenabzug liegt im privaten Output unter `review_jp_20261118/p12_auswertung/zwischenstand_20261202/responses.sqlite`. Der Zwischenstand beruht ausschließlich auf neutralen Vollständigkeitsmerkmalen. [Prüfjournal](../../../Bemerkungen.md#02122026--verblindeter-zwischenstand-der-laufenden-erhebung) · [Ursprüngliche Durchführung der Erstabgaben](../../../../review_jp/PROBELAUF_20261126.md)

## Ursprünglich angeforderte Übergabe vom 2. Dezember

1. Aus dem **Haupterhebungsordner** des Instituts eine konsistente Sicherung von `responses.sqlite` nach dem Schließen des Zugangs. Bei einem noch laufenden Dienst die SQLite-Backup-Funktion verwenden. Eine einzelne kopierte DB-Datei kann bei aktiver WAL noch nicht übernommene Transaktionen auslassen. Zur Herkunft gehören der Erhebungsordner und die tatsächliche Schließzeit. Den privaten Originalabzug separat erhalten.
2. Alternativ genügt der bereits versiegelte Originalexport dieses Abzugs. Er umfasst **jede** abgeschlossene Sitzung als `<sid>.json` einschließlich neutraler Clip-IDs und SHA-256, Reihenfolge, Zustand, Profil und Ereignishistorie. `receipt.json` bindet alle Dateien, den Schlüssel, den Stichtag und die Liste der unterbrochenen Sitzungen. Dazu gehören `neutral_check.json` und für die eingesetzte Fensterfassung `listening_windows.json` in den ursprünglichen Bytes. Der private `study_key.json` liegt lokal unter `output/institut_hoertest/run03_rotation/` vor. Seine SHA-256 lautet `cbf81658f8463e03983c3773c2038427880ff5de1da84d0310d4cd574a8dfd68`. Ein vorhandenes identisches Exemplar genügt. Die Prüfung vom 26.11. beschreibt auch die bytegetreue Rekonstruktion des Fensterindex aus den vorhandenen Render-Metadaten. Für die statistische Auswertung ist kein erneuter Audiotransfer erforderlich. [Run03-Nachweis](../p11/run03_rotation_verified.json) · [Prüfjournal](../../../Bemerkungen.md)
3. Die Versuchsleitung nennt den **vor der Einladung festgelegten Endtermin** einschließlich Uhrzeit und UTC-Offset, dessen datierten Beleg, die tatsächliche Schließzeit sowie bekannte Probe-/Techniksitzungen, Vorwissen und belegte Mehrfachteilnahmen. Es genügen Sitzungskennungen. Ein Webcode belegt keine eindeutige Person. Fehlt der frühere Terminbeleg, bleibt das als Abweichung offen. Aus Abgabezeiten, Dateidatum oder Zwischenständen lässt er sich nicht nachträglich bestimmen.

## Regulärer Bericht bei vorab belegtem Endtermin

Auf der Arbeitskopie versiegelt `p11_web seal` alle abgegebenen Sitzungen einschließlich später Abgaben. Vor Entblindung die neutralen Anomalien, Kennungen, Abbrüche und Zuordnung zur Hauptkohorte gegen die Durchführung prüfen und die Originale separat sichern. Die Abschlussnotiz `abschluss.json` hält diese Entscheidung für genau den geprüften Export fest. [Betriebsanleitung](../../../../hoertest/README.md)

| Feld | Inhalt |
|---|---|
| `cohort` | `"run03_main"` für den bestätigten regulären Rücklauf. |
| `receipt_sha256` | SHA-256 der gesicherten `receipt.json`. |
| `deadline`, `deadline_source` | Vorab festgelegter Termin mit UTC-Offset wie in der Quittung und Fundstelle des Terminbelegs. |
| `closed_at` | Tatsächlicher Abschluss der Erhebung mit UTC-Offset. Die Sicherung muss den Abschluss abdecken. |
| `excluded_sessions` | Objekt aus Sitzungs-ID und blind festgestelltem Grund. Zulässig sind `pilot`, `technical test`, `previous exposure`, `design knowledge` und `duplicate participant`. Bei bestätigter reiner Hauptkohorte ohne bekannte Ausschlüsse ausdrücklich `{}` eintragen. |
| `deviations` | Liste datierter Abweichungen der Durchführung, zum Beispiel Abweichungen am Hörplatz. |

```powershell
$basis = 'output/institut_hoertest'
$stichtag = Read-Host 'Dokumentierter Endtermin mit UTC-Offset'
.venv\Scripts\python.exe -m src.evaluation.p11_web seal "$basis/ruecklauf" "$basis/originale" --deadline $stichtag
Get-FileHash "$basis/originale/receipt.json" -Algorithm SHA256
# Nach neutraler Prüfung, getrennter Sicherung und dokumentierter Abschlussnotiz
.venv\Scripts\python.exe -m src.evaluation.p12_report main "$basis/originale" "$basis/ruecklauf/study_key.json" "$basis/abschluss.json" "$basis/p12_bericht"
```

Beim Abschluss vom 05.12. waren die beiden zugelassenen Erstabgaben bereits im bestätigten SQLite-Bestand enthalten. Der datierte Abschlusslauf oben zählt sie je einmal. Der hier beschriebene reguläre Aufruf verlangt eine vorab belegte Frist und eine daran gebundene Blindfreigabe.

Der Bericht akzeptiert den verifizierten rotierenden Run03-Schlüssel und einen nach Erhebungsschluss versiegelten Bestand. Er gleicht die letzte Bewertung je Clip und das Abgabeereignis mit dem gespeicherten Zustand ab. Danach reproduziert P12 die gebundene Seiten- und Clipzuordnung für die Analysestichprobe. Originale, Berichtsverzeichnis und separate Sicherung bleiben verschiedene Pfade. Alle Sitzungsdaten und pseudonymen Einzeltabellen gehören in den geschützten Projektbereich.

## Geplante Auswertung

Die Haupttabelle beschreibt H1 (SSL minus Regel), den H2-Stellenkontrast (Mittel aus SSL und Regel minus Zufall), den Kurvenkontrast (D minus E) und die H2-Differenz der beiden Beträge. Für H3 beträgt der Bezugswert −0,3 Punkte auf der Skala 1–7. Historische 0–100-Eingaben werden nach dem datierten Nachtrag umgerechnet. Pro Paar zählt zuerst das Mittel seiner vollständigen Personenpanels. Anschließend wiegt jedes Paar gleich. In jeder Bootstrapziehung werden Stellen- und Kurvenkontrast vor der Betragsbildung neu berechnet. [Bewertungsnachtrag](../../../../hoertest/BEWERTUNG_20261125.md) · [Protokoll V2](../../../EVALUATION_PROTOCOL_V2.md)

Das ursprüngliche Modell war `Bewertung ~ Cue * Kurve + (1|Trackpaar) + (1|Person)`. V2 legte bereits vor der Erhebung sieben disjunkte Paare fest. Damit ist die Mindestzahl von zehn unabhängigen Komponenten unerreichbar. Der deskriptive Ausweichpfad gilt auch bei vielen Hörenden. Ein Modellfit und eine Singularitätsdiagnose sind für Run03 nicht vorgesehen. Bei nur einer gültigen Sitzung gilt die explorative Einzelsitzungsbeschreibung. H1–H3 bleiben offen. Ein kleiner oder statistisch unauffälliger Unterschied belegt weder Gleichwertigkeit noch Nichtunterlegenheit. [Vorabregeln](../../../EVALUATION_PROTOCOL.md) · [Betreuungsentscheidung](../../../../review_jp/RUECKMELDUNG_20261122.md)

Die vier Rasterausschlüsse P04, P05, P08 und P11 erfolgten vor der Cue-Wahl. Für die sieben verbleibenden Paare prüft der Decoder die vierzehn disjunkten Recording-Gruppen. Eine Abweichung im finalen Schlüssel hält die Auswertung an. Die Bootstraproutine zieht ganze Zusammenhangskomponenten, auch wenn dieselbe Aufnahme bei einem weiteren Paar die Rolle wechselt. Ab zwei beitragenden Komponenten berechnet sie deskriptive 95-%-Perzentilintervalle mit 10.000 Ziehungen und Seed 20261121. Bei der Metrikauswertung tragen nur definierte Paar-ρ bei. Für −Proxy-Loss wurde das Vorzeichen schon beim Aufbau des Studienschlüssels gedreht. Je Paar gehen sechs E/D-Zellmittel ein, Rangbindungen erhalten mittlere Ränge. [Rasterausschlüsse](../p11/materialbericht.md) · [P11-Schlüsselerstellung](../../../../src/evaluation/p11_session.py)

Die Fallzahlen unterscheiden Starts, Abbrüche, alle Abgaben, fristgerechte Abgaben einschließlich des Grenzzeitpunkts, zugelassene Sitzungen und auswertbare Panels. Ein Ausschlussgrund kann mit einem Fristversäumnis oder Abbruch zusammenfallen. Diese Gründe werden je Sitzung ausgewiesen und dürfen nicht als getrennte Personen addiert werden. Bei fehlender regulärer Wertung entfällt das Sechserpanel. Für jeden Schnittanker bleiben besetzte Stelle, erfüllte Hörregel, gültige und fehlende Urteile sichtbar. Angaben zum Hörort und zu den Erfahrungen dienen der Beschreibung. Nachträgliche Beobachtungen haben einen eigenen Abschnitt.

## Reproduktionsbeleg mit synthetischen Testdaten

Der Befehl erzeugt ausschließlich künstliche Kennungen, Clipidentitäten, Metriken und Wertungen in einem neuen Ordner. Der Eingabesplit lautet `development`. Der Generator liest keine Antwortdatenbank und keinen Studienschlüssel ein.

```powershell
.venv\Scripts\python.exe -m src.evaluation.p12_report synthetic output/review_jp_20261118/p12_auswertung/synthetisch_reproduktion
```

Der [synthetische Bericht](../../../../output/review_jp_20261118/p12_auswertung/synthetisch_20261202_run03/BERICHT.md) enthält den Datenfluss sowie die acht geplanten Kontrast- und Korrelationszeilen. Weitere Dateien enthalten die sechs Zellmittel je Paar, Personen-Paar-Panels, Weglassanalysen mit Nennern, einzelne Paar-ρ, Schnittanker, Hörorte und Ausschlüsse. Das JSON enthält zusätzlich Paarspannweiten, die Gruppenstruktur, besetzte Paarpositionen, Eingabeskalen und Profilverteilungen. Zwei beschriftete Abbildungen zeigen Kontraste und Korrelationen. [Synthetische Matrix](../../../../output/review_jp_20261118/p12_auswertung/synthetisch_20261202_run03/matrix.csv) · [Kontraste](../../../../output/review_jp_20261118/p12_auswertung/synthetisch_20261202_run03/kontraste.png) · [Korrelationen](../../../../output/review_jp_20261118/p12_auswertung/synthetisch_20261202_run03/korrelationen.png)

Der synthetische Lauf prüft die Auswertungsregeln. Die in P15 berichteten Zahlen stammen aus dem bestätigten Bestand vom 05.12. und sind mit dem oben dokumentierten Abschlusslauf reproduziert.

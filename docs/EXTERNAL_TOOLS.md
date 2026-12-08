# Externe Binärwerkzeuge

_Aktualisiert am 8. Dezember 2026._

Diese Datei dokumentiert lokale Binärwerkzeuge, deren Herkunft und Lizenz
nicht über den Python-Paketmanager reproduziert werden. Eine funktionale
Zuordnung ersetzt keinen Herkunfts- oder Lizenznachweis.

## `aufTAKTCl.exe`

Lokale, am 2026-08-12 gemessene Identität:

| Feld | Wert |
|---|---|
| Pfad im Repository | `aufTAKTCl.exe` |
| SHA-256 | `35f9149cfef66df9b7ac7716953f859f2d37d34af1beb2d2db231062a4a1b523` |
| Größe | `7.195.648` Bytes |
| aufTAKT-Version | 4.2.0, eingebettete Buildkennung `4.2.0+e2277a8` |
| PE-Dateiversion | nicht vorhanden |
| PE-Produktversion | nicht vorhanden |
| Hersteller-/Copyrightfeld | nicht vorhanden |
| Erster Git-Nachweis | Commit `85369de81ae63b3737b7211e81001887845ecd8b`, 2026-06-17 |

Die Aufrufsyntax `aufTAKTCl -i … -r …` und das Ausgabeformat entsprechen dem
Command-Line-Beispiel der offiziellen
[zplane-AUFTAKT-v4-Dokumentation](https://licensing.zplane.de/uploads/SDK/AUFTAKT/V4/manual/AUFTAKT_v4_sdk_documentation.pdf).
Der Autor hat die lokale Version als 4.2.0 angegeben. Neben der Buildkennung
enthält die EXE mehrere Pfade mit `aufTAKT-Windows_4.2.0`. Der erste
auffindbare Git-Commit nennt als Nachricht nur `added analysis` und enthält
keinen Herkunfts- oder Lizenzbeleg.

Die offizielle [zplane-Lizenzseite](https://licensing.zplane.de/licensing)
führt AUFTAKT als lizenzpflichtiges SDK. Insbesondere wird die akademische
Lizenz dort als nicht zur Distribution berechtigend beschrieben. Im
Overleaf-Kommentar vom 8. Dezember (`d8de139`) bestätigt die Betreuung, dass
zplane die ausführbare Datei für diese Forschung bereitgestellt hat. Ein
Lizenzvertrag, eine genaue Paket- oder Downloadkennung und ein Beleg über
Weitergaberechte sind im Repository weiterhin nicht hinterlegt.

- Bereitstellung: **zplane für Forschungszwecke**, laut Betreuung,
- exaktes Auslieferungspaket: **unbekannt**,
- konkrete AUFTAKT-Version: **4.2.0**,
- dokumentierter Verwendungszweck: **Forschung**, laut Betreuung,
- Weitergabeberechtigung: **nicht belegt; nicht annehmen**.

Der maschinenlesbare Spiegel steht in
`config/auftakt_binary_provenance.json`. Der Analyse-Cache verwendet
den vollständigen Binary-SHA-256 als
technische Backendidentität. Vor einer Veröffentlichung oder Weitergabe des
Repositories muss die Lizenzlage geklärt und die Binärdatei gegebenenfalls
aus dem verteilten Artefakt entfernt werden.

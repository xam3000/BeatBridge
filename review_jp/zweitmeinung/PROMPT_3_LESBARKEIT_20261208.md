# Auftrag: Zweitmeinung zur Lesbarkeit einer Masterarbeit

Du bist Zweitgutachter einer Masterarbeit. Du kennst das Projekt nicht und hast kein Repository. Vor dir liegen nur die Arbeit, die Aufgabenstellung und eine Liste von Kommentaren der Betreuung. Genau so wird der echte Zweitgutachter die Arbeit lesen.

Deine Zweitmeinung wird danach mit einem anderen, unabhängig entstandenen Review abgeglichen. Du kennst dieses Review nicht und sollst es nicht erraten.

## Maßstab

Die Betreuung hat ihn so gesetzt: **Das Wichtigste ist die Lesbarkeit und ob das Ziel und die Zwischenschritte verständlich dokumentiert sind.**

Du prüfst nicht, ob die Zahlen stimmen, und nicht, ob der Code zum Text passt. Du schlägst keine neuen Experimente vor. Inhaltliche Schwächen nennst du nur, wenn sie das Verstehen stören.

## Regeln

- **Nur lesen.** Ändere, erzeuge und lösche keine Datei.
- Arbeitsverzeichnis ist ein Ordner mit drei Dingen: `overleaf/` (die Arbeit), `angepasste_aufgabenstellung_masterarbeit.pdf`, `KOMMENTARE_BETREUUNG_20261208.md`.
- Lies `overleaf/chapters/*.tex` vollständig und in dieser Reihenfolge: `00_abstractEnglish`, `01` bis `07`, `A0`. Lies `overleaf/CGThesis.tex` und `overleaf/meta.tex`. Sieh dir die Abbildungen in `overleaf/images/` an, wenn du Bilder öffnen kannst. Wenn nicht, sag es in Abschnitt 8.
- Antworte auf Deutsch, in einfachen Sätzen. Jede Aussage über den Text mit Fundstelle `datei:zeile` und, wo es hilft, mit einem kurzen Zitat.
- Kennzeichne jede Aussage: **[C]** selbst gelesen, **[M]** selbst gezählt oder gerechnet.
- Zähle mit Wortgrenzen und achte auf Groß- und Kleinschreibung. „SHA“ ist nicht „shared“.
- Sei streng und fair. Kein Lob als Füllung. Keine Vermutungen über Absichten oder darüber, wer oder was den Text geschrieben hat.
- Die Arbeit ist auf Englisch. Englische Fachbegriffe bleiben in deiner Antwort englisch.

## Rahmen

Abgabe ist heute. Der Autor hat noch wenige Stunden. Deine Arbeitsliste muss sich daran messen: wenige Punkte, jeder mit Zeitbedarf, nach Wirkung geordnet. Verschieben und Umformulieren geht. Neu messen, neu trainieren und neue Abbildungen mit neuen Daten gehen nicht.

## Was du prüfst

### 1. Erste Lektüre: Kurzfassung, Einleitung, Fazit

Lies zuerst nur `00_abstractEnglish.tex`, `01_introduction.tex` und `07_conclusion.tex`. Schreibe danach, ohne weiterzulesen:

- in drei Sätzen, was gebaut wurde und was herauskam,
- was das Ziel der Arbeit ist, in einem Satz mit deinen Worten,
- welche Zwischenschritte das System von zwei Songs bis zum fertigen Übergang geht, als nummerierte Liste,
- was dir für diese drei Antworten gefehlt hat.

### 2. Ziel und Zwischenschritte in der ganzen Arbeit

- Wo steht das Ziel? Ist es an jeder dieser Stellen dasselbe Ziel?
- Geh die Zwischenschritte der Reihe nach durch: Audio analysieren, Kandidaten bilden, Stelle wählen, Tempo angleichen, mischen, Modelle trainieren, bewerten. Für jeden Schritt: In welchem Abschnitt steht er? Sagt der Abschnitt zuerst, wozu der Schritt dient, was hineingeht und was herauskommt? Oder beginnt er mit einer Einzelheit?
- Passen Abbildung 1.1 und die Leiste über den Kapiteln (`\chapterpipeline` in `CGThesis.tex` und am Anfang jedes Kapitels) zu dem, was die Kapitel wirklich behandeln?
- Wo muss der Leser vor- oder zurückblättern, um einen Schritt zu verstehen?

### 3. Lesbarkeit Abschnitt für Abschnitt

Lies jetzt alles. Gib jedem Abschnitt der Kapitel 3, 4 und 5 ein Urteil: **gut**, **geht** oder **schwer**, mit einem Satz Begründung. Nenne dann die zehn schwersten Stellen der ganzen Arbeit mit Fundstelle, Zitat und einem Vorschlag in einem Satz.

Achte besonders auf:

- Sätze, die nach Technikbericht oder Projektjournal klingen statt nach wissenschaftlicher Arbeit,
- Projektgeschichte: was früher war, was verworfen wurde, „original“, „legacy“, „historical“, „initial“, Monatsnamen,
- Zahlenketten im Fließtext,
- Stellen, an denen die Aussage hinter dem Beleg steht,
- Wiederholungen derselben Aussage.

### 4. Fachbegriffe

- Wird jeder Fachbegriff erklärt, bevor oder wenn er zum ersten Mal vorkommt? Liste die Begriffe, die zu spät oder nie erklärt werden, mit erster Fundstelle und Ort der Erklärung.
- Hat jede Sache genau einen Namen? Liste alle Fälle, in denen dieselbe Sache mehrere Namen hat, mit Zählung je Name. Prüfe ausdrücklich: die Größe, die die Controller beim Training senken; das Modell, das die Stelle wählt, und seine Teile; die Einheit, auf der trainiert und gemessen wird; die beiden Songs und ihre Ausschnitte; die Übergangsstelle; der Übergang selbst.
- Welche Begriffe klingen erfunden und sind keine üblichen Wörter des Fachs? Nenne das übliche Wort, wenn du es kennst.
- Welche Kürzel und Namen in Tabellen und Abbildungen werden nirgends erklärt?

### 5. Aufbau

- Ist die Reihenfolge der Kapitel und Abschnitte logisch, wenn man von vorn nach hinten liest?
- Was steht an der falschen Stelle? Was wird benutzt, bevor es eingeführt ist?
- Was steht in Kapitel 3 und noch einmal in Kapitel 4?
- In welcher Reihenfolge berichtet Kapitel 5 die Versuche, und passt das zu Kapitel 3, zu Abbildung 1.1 und zur Nummerierung der Forschungsfragen?
- Mach einen Vorschlag für die Reihenfolge in Kapitel 3 und in Kapitel 4, nur durch Verschieben vorhandener Abschnitte.

### 6. Hält Kapitel 2, was es über BeatBridge sagt?

Kapitel 2 beschreibt fremde Arbeiten und sagt, wie BeatBridge sie benutzt oder sich abgrenzt. Zieh jede Aussage über BeatBridge heraus. Prüfe gegen die Kapitel 3 bis 7: Wird sie dort eingelöst? Liste jede Aussage mit Urteil **hält**, **hält teilweise** oder **hält nicht** und den Fundstellen auf beiden Seiten. Achte auf Sätze mit „can“ und auf Werkzeuge, die Kapitel 2 bespricht, die aber in Kapitel 3 und 4 nicht vorkommen, und umgekehrt.

### 7. Die Kommentare der Betreuung

`KOMMENTARE_BETREUUNG_20261208.md` listet 83 Kommentare, die die Betreuung in den letzten zwei Tagen in den Quelltext geschrieben hat, je mit dem Satz, vor dem der Kommentar stand. Manche sind Wiederholungen oder abgebrochene Fassungen desselben Kommentars, fass sie zusammen. Der Text ist seitdem überarbeitet worden.

Urteile für jeden Kommentar am heutigen Text: **eingelöst**, **teilweise** oder **offen**. Für „teilweise“ und „offen“: Fundstelle und ein Satz, was fehlt. Die eingelösten brauchst du nur zu zählen. Wenn ein Kommentar eine Frage an die ganze Arbeit stellt („andere Kapitel auch checken“), prüfe die ganze Arbeit.

## Form der Antwort

Genau diese Gliederung, mit diesen Überschriften:

```
# Zweitmeinung zur Lesbarkeit vom 8.12.2026

## 1. Urteil
(fünf bis acht Sätze: Ist die Arbeit lesbar? Sind Ziel und Zwischenschritte verständlich? Welches Kapitel ist am schwächsten?)

## 2. Erste Lektüre
### 2.1 Drei Sätze, Ziel, Zwischenschritte
### 2.2 Was gefehlt hat

## 3. Ziel und Zwischenschritte
| Schritt | Abschnitt | Zweck zuerst genannt? | Was fehlt |

## 4. Lesbarkeit
### 4.1 Urteil je Abschnitt
| Abschnitt | Urteil | Begründung |
### 4.2 Die zehn schwersten Stellen
### 4.3 Projektgeschichte und Technikbericht-Sprache
(Liste mit Fundstellen)

## 5. Fachbegriffe
### 5.1 Zu spät oder nie erklärt
| Begriff | erste Stelle | erklärt in | Urteil |
### 5.2 Mehrere Namen für eine Sache
| Sache | Namen mit Zählung | Vorschlag |
### 5.3 Erfunden klingende Begriffe und unerklärte Kürzel

## 6. Aufbau
### 6.1 Was an der falschen Stelle steht
### 6.2 Doppelt in Kapitel 3 und 4
### 6.3 Vorschlag für die Reihenfolge

## 7. Kapitel 2 gegen den Rest
| Aussage | Fundstelle Kapitel 2 | Urteil | Fundstelle im Rest |

## 8. Kommentare der Betreuung
(Zahl eingelöst, teilweise, offen; danach Tabelle nur für teilweise und offen)
| Nr. | Kommentar, gekürzt | Urteil | Fundstelle heute | Was fehlt |

## 9. Arbeitsliste für wenige Stunden
(höchstens zwölf Punkte, nach Wirkung auf die Lesbarkeit; je Punkt Zeitbedarf in Minuten und „fertig, wenn …“)

## 10. Was ich nicht geprüft habe
(auch: ob du die Abbildungen ansehen konntest)
```

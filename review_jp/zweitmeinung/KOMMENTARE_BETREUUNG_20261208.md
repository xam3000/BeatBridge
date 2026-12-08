# Kommentare der Betreuung im Quelltext der Thesis, 7. und 8. Dezember 2026

Aus der Git-Historie des Ordners `overleaf/` seit `60ee9ff`. Jede Zeile war ein Kommentar `% TODO` im Quelltext. Angegeben sind die Datei, die Überschrift des Abschnitts zum Zeitpunkt des Kommentars und der Anfang des Satzes, vor dem der Kommentar stand. Fast alle Kommentare wurden inzwischen aus dem Quelltext entfernt. Ob die Stelle den Kommentar einlöst, steht hier nicht.

1. `00_abstract.tex`, Abschnitt „Zusammenfassung“
   - Kommentar: direkt mit Modell, Controller ... einsteigen ist verwirrend. Der Abstract muss für sich verständlich sein.
   - Stand vor: Auf den für die Modellauswahl verwendeten Aufnahmen erkannte ein Modell die Fortsetzung eines Ausschnitts mit vortrainierten Musikmerkmalen häufiger als mit kla
2. `01_introduction.tex`, Abschnitt „Problem and Motivation“
   - Kommentar: next sentence reads weird: how does the score become useful?
   - Stand vor: These constraints narrow the admissible candidates before any preference score becomes useful.
3. `01_introduction.tex`, Abschnitt „Problem and Motivation“
   - Kommentar: why do we talk about command-line here? macht das Sinn? Laufen die blauen und roten Boxen in der Grafik gleichzeitig ab?
   - Stand vor: Figure~\ref{fig:system-overview} shows how the editor uses these constraints to build a mashup and where the command-line experiments introduce the continuation
4. `01_introduction.tex`, Abschnitt „Problem and Motivation“
   - Kommentar: what are baseline transitions? in general for the whole document:look for usage of word that were not defined. either define them or think about not using them when they not necessary. Eg. in the intro, finegranular vocabulary might not be necessary for the big picture.
   - Stand vor: Only baseline transitions enter the exported mashup.}
5. `01_introduction.tex`, Abschnitt „Research Questions“
   - Kommentar: warum ist eine rq hier deutsch?
   - Stand vor: \end{quote}
6. `01_introduction.tex`, Abschnitt „Research Questions“
   - Kommentar: unklar, dass es sich hier um eine Nutzerstudie handelt. Eventuell den ganzen Paragrafen raus.
   - Stand vor: Ten sessions supplied ratings for the same seven disjoint song pairs. These ratings address RQ1 and the transfer part of RQ2. For RQ3 we compare the controllers
7. `01_introduction.tex`, Abschnitt „Approach and Contributions“
   - Kommentar: ist der folgende Absatz verständlich? Macht der hier Sinn an dieser Stelle? Umformulieren oder lieber raus? Wirkt etwas durcheinander
   - Stand vor: For the study we fitted a curve directly to each passage. This gives the mixing objective a chance to improve on equal power without also asking a trained contr
8. `01_introduction.tex`, Abschnitt „Scope and Non-Goals“
   - Kommentar: Der Absatz geht teilweile auf Limitations ein, zB es generalisiert nicht auf jede Musik. Hier explizit die Musikrichtung nennen, auf der wir hier laufen.
   - Stand vor: The central experimental unit is one offline transition from a selected section of track~A to a selected section of track~B. In 4/4 metre, the fixed-length cont
9. `02_relatedWork.tex`, Abschnitt „Terminology and Comparison Criteria“
   - Kommentar: Quickly add an intro, eg, we aim to create a mix a different musical tracks, therefor we define the tracks and their orders with the following terms... oder so ähnlich.
   - Stand vor: \emph{Track~A} is the outgoing recording and \emph{track~B} is the incoming recording. A \emph{cue point} marks a possible transition boundary in either track. 
10. `02_relatedWork.tex`, Abschnitt „Automatic DJ Sequencing, Cue-Point Selection, and Transition Systems“
   - Kommentar: does beat bridge actually use their windows?
   - Stand vor: BeatBridge can use these cue points to place the transition window. Mixing the tracks inside that window requires a separate set of controls.
11. `02_relatedWork.tex`, Abschnitt „Automatic DJ Sequencing, Cue-Point Selection, and Transition Systems“
   - Kommentar: Doppelpunktsätze vermeiden.
   - Stand vor: It is still a useful contrast for this thesis: the renderer can optimise an audio-domain criterion directly without learning a reusable controller from examples
12. `03_mainPart.tex`, Abschnitt „Research Design and Evidence Boundaries“
   - Kommentar: schematisches Bild hier um den Übergang von einem zum anderen Song visuell direkt zu verstehen.
   - Stand vor: A cue selector chooses where to join two tracks. The mixing curve determines how one gives way to the other. For RQ1, the listening study crosses three cue choi
13. `03_mainPart.tex`, Abschnitt „Research Design and Evidence Boundaries“
   - Kommentar: warum gehen wir hier als erstes direkt auf die Nutzerstudie ein? Macht das Sinn hier? Wenn ja, verständlicher darlegen, warum.
   - Stand vor: A cue selector chooses where to join two tracks. The mixing curve determines how one gives way to the other. For RQ1, the listening study crosses three cue choi
14. `03_mainPart.tex`, Abschnitt „Problem Formulation and System Overview“
   - Kommentar: sehr dense und technisch. Etwas mehr im Detail erklären. Wird hier was benutzt, was noch nicht ausreichend vorher eingeführt wurde?
   - Stand vor: A transition connects the selected section of track~A to the selected section of track~B. Cue point~A marks the start of the source postroll, and cue point~B ma
15. `03_mainPart.tex`, Abschnitt „Problem Formulation and System Overview“
   - Kommentar: haben wir vorher schon ausreichend beschrieben was der Renderer konkret macht?
   - Stand vor: The renderer and objective stay fixed during training. Audio terms send gradients through the renderer, and penalties on the control curves also update the cont
16. `03_mainPart.tex`, Abschnitt „Corpus, Data Governance, and Splits“
   - Kommentar: mention that this is a Hardstyle collection.
   - Stand vor: The real development data originate from a locally available music collection. The expanded inventory records 119 FLAC paths. One track was excluded by policy, 
17. `03_mainPart.tex`, Abschnitt „Corpus, Data Governance, and Splits“
   - Kommentar: mention where the dataset comes from or how it has been assembled.
   - Stand vor: The real development data originate from a locally available music collection. The expanded inventory records 119 FLAC paths. One track was excluded by policy, 
18. `03_mainPart.tex`, Abschnitt „Corpus, Data Governance, and Splits“
   - Kommentar: klingt sehr technisch, besonders "manifests...". Noch mal etwas flüssiger und lesbarer machen. Wo kommen diese Manifests her? Wer hat die gemacht?
   - Stand vor: These inventory and exclusion counts apply to the expanded fixed-length corpus. The variable-length controller uses a separate collection. Corpus acquisition an
19. `03_mainPart.tex`, Abschnitt „Corpus, Data Governance, and Splits“
   - Kommentar: Erklären wir vorher schon irgendwo, was konret ein musikalischer Takt (bar) ist?
   - Stand vor: \centering
20. `03_mainPart.tex`, Abschnitt „Corpus, Data Governance, and Splits“
   - Kommentar: ist klar, was mit fixed-length controller gemeint ist? Erklären wir das vorher ausreichend?
   - Stand vor: The three fixed-length controllers use the expanded fixed-length dataset. The variable-length controller uses the expanded variable-length dataset in the last t
21. `03_mainPart.tex`, Abschnitt „Corpus, Data Governance, and Splits“
   - Kommentar: Governance klingt zu undeutlich, gibts da n weniger überkandideltes Wort für? Auch dieser Absatz ist sehr technisch und geht schon etwas auf Training ein. Wie können wir den verständlicher machen oder vielleicht teile davon in spätere Absätze mergen, die sich damit beschäftigen?
   - Stand vor: The real development data originate from a locally available music collection. The expanded inventory records 119 FLAC paths. One track was excluded by policy, 
22. `03_mainPart.tex`, Abschnitt „Beat and Downbeat Analysis“
   - Kommentar: warum down-sampling?
   - Stand vor: For training, we cache the stereo waveforms at 11,025~Hz. Resampling preserves the musical tempo.
23. `03_mainPart.tex`, Abschnitt „Beat and Downbeat Analysis“
   - Kommentar: dazuschreiben, dass zplane uns die netterweise zur Verfügung gestellt hat für Forschung.
   - Stand vor: Each analysis artefact records the backend identity, grid source, fallback state, analysis identifier, and grid hash. A formally complete list of beats is there
24. `03_mainPart.tex`, Abschnitt „Beat and Downbeat Analysis“
   - Kommentar: haben wir eine menschliche Überprüfung der Downbeat Korrektheit, oder einfach das Auttakt Ergebnis at face value genommen?
   - Stand vor: The partial merge used by the variable path matches the two beat sequences monotonically and one-to-one. Dynamic programming first maximises the number of match
25. `03_mainPart.tex`, Abschnitt „Beat and Downbeat Analysis“
   - Kommentar: Who is the Editor? Sind wir das? Unser GUI? Auftakt selbst?
   - Stand vor: The editor can estimate bar starts from detected beats. Its local cue search rejects grids inferred solely from BPM (Section~\ref{sec:implementation-mashup}).
26. `03_mainPart.tex`, Abschnitt „Beat and Downbeat Analysis“
   - Kommentar: beschreibt das Kram von uns oder von Auftakt/librosa?
   - Stand vor: Dynamic programming first maximises the number of matches within 0.2~s and then minimises their total temporal distance. A grid is accepted as detected only whe
27. `03_mainPart.tex`, Abschnitt „Transition-Window Alignment“
   - Kommentar: wir sollten irgendwo noch post und preroll definieren falls nicht geschehen, am besten, wenn wirs zum Ersten mal nutzen.
   - Stand vor: The source window begins at cue point~A and contains the source postroll. The target window ends at cue point~B and contains the target preroll. For the wavefor
28. `03_mainPart.tex`, Abschnitt „Transition-Window Alignment“
   - Kommentar: ein Satz: was ist Rubberband operation. Generell, wir sind kein Audioinstitut per se, also sowas und ähnliches muss etwas genauer eingeführt werden für die Prüfer.
   - Stand vor: A pitch-preserving Rubber Band operation maps the target duration $D_B$ onto this duration, with
29. `03_mainPart.tex`, Abschnitt „Beat-Synchronous Representation“
   - Kommentar: Beschreiben wir die Features, die wir hier ungenau nennen, später im Detail?
   - Stand vor: The controllers receive features rather than raw audio. For a transition of $L$ bars in 4/4 metre, two samples per beat give
30. `03_mainPart.tex`, Abschnitt „Beat-Synchronous Representation“
   - Kommentar: brauchen wir alten historischen Kram für irgendwas in der Storyline, oder kann das einfach raus (auch an anderen Stelle, falls es auftritt?).
   - Stand vor: Historical artefacts use the \texttt{htdemucs} configuration~\cite{rouard2023hybrid}, whereas later paths use a BS-RoFormer separation backend~\cite{lu2024bsrof
31. `03_mainPart.tex`, Abschnitt „Beat-Synchronous Representation“
   - Kommentar: Gehen wir später auf die missing Analysis ein? Also was is missing und warum?
   - Stand vor: Missing analyses are represented by zeros with explicit validity masks. Because no validated musical phrase segmentation is present, phrase-related channels rem
32. `03_mainPart.tex`, Abschnitt „Beat-Synchronous Representation“
   - Kommentar: was wollen wir hier sagen mit dem modulo 8?
   - Stand vor: Counting bar indices modulo eight would impose a phrase boundary without detecting one.
33. `03_mainPart.tex`, Abschnitt „Candidate Construction and Constraints“
   - Kommentar: Beschreiben wir den Context hier mit den Bars ausreichend (zB vorher irgendwo?)
   - Stand vor: A cue point is a bar boundary on the analysis grid with sample, beat, and bar indices. For a directed track pair and length $L$, the candidate universe is
34. `03_mainPart.tex`, Abschnitt „Candidate Construction and Constraints“
   - Kommentar: nochmal: haben wir fixed vs variable schon irgendwo erklärt? Warum es die gibt und wozu die gut sind?
   - Stand vor: The fixed generator, also used to construct the listening candidates, requires complete bars and equal beat counts in all four windows. The variable generator a
35. `03_mainPart.tex`, Abschnitt „Candidate Construction and Constraints“
   - Kommentar: wieder sehr technisch. Mehr Detail.
   - Stand vor: Alignment and render guards reject non-finite or inconsistent sample geometry. Energy and harmonic properties remain soft ranking criteria. Semantic phrase boun
36. `03_mainPart.tex`, Abschnitt „Candidate Generation and Ranking“
   - Kommentar: das projekt ist sehr komplex. Wir brauchen in der Einführung eine Pipelinegrafik. Eventuell dann vor jedem Kapitel eine Grafik mit einem Ausschnitt, oder der gleichen Pipelinegrafik mit dem Part gehighlighted, über den im aktuellen Kapitel gesprochen wird.
   - Stand vor: \subsection{Candidate Construction and Constraints}
37. `03_mainPart.tex`, Abschnitt „Cue-Point Baselines“
   - Kommentar: worum genau gehts hier?
   - Stand vor: The ranking baselines operate on the same admissible candidates. They comprise deterministic random selection, BPM-only ranking, harmony-only ranking, and the f
38. `03_mainPart.tex`, Abschnitt „Learning a Continuation across Four Missing Bars“
   - Kommentar: haben wir vorher schon genug eingeführt erklärt und grafisch dargestellt, damit man klar versteht worums hier geht?
   - Stand vor: The order of bars in a recording supplies a positive example without a human cue label. At a downbeat $d$, we take the four bars $[d-4,d)$ as the query, omit $[
39. `03_mainPart.tex`, Abschnitt „Learning a Continuation across Four Missing Bars“
   - Kommentar: was is classical? haben wir das erklärt? warum "nur" 41 features hier?
   - Stand vor: The classical comparison describes each bar by the mean and standard deviation of 41 audio features over its eight half-beats. It uses the same bar boundaries a
40. `03_mainPart.tex`, Abschnitt „Learning a Continuation across Four Missing Bars“
   - Kommentar: hier wieder viel Training. N Training Kapitel kommt später noch oder ist das das hier? Ist irgendwas doppelt? Stehen Dinge an der richtigen Stelle?
   - Stand vor: The order of bars in a recording supplies a positive example without a human cue label. At a downbeat $d$, we take the four bars $[d-4,d)$ as the query, omit $[
41. `03_mainPart.tex`, Abschnitt „Learning a Continuation across Four Missing Bars“
   - Kommentar: auch wieder sehr technisch. Sind wir verständlich?
   - Stand vor: The order of bars in a recording supplies a positive example without a human cue label. At a downbeat $d$, we take the four bars $[d-4,d)$ as the query, omit $[
42. `03_mainPart.tex`, Abschnitt „Transition Controllers, Renderers, and Proxy Objective“
   - Kommentar: nochmal kurz n Satz, was ein Controller ist, falls man hin und her springt und vergessen hat was das ist.
   - Stand vor: \subsection{Fixed-Length Controllers}
43. `03_mainPart.tex`, Abschnitt „Differentiable Rendering and Proxy Objectives“
   - Kommentar: Führen wir ein was differentiable rendering in unserem Fall ist und erklären warum das gut ist hier?
   - Stand vor: For sample index $n$, the simplest renderer has the form
44. `03_mainPart.tex`, Abschnitt „Differentiable Rendering and Proxy Objectives“
   - Kommentar: auch sehr technisch. Beschreiben wir hier, wo bestimmte Zahlen herkommen? zB 0.099644?
   - Stand vor: For sample index $n$, the simplest renderer has the form
45. `03_mainPart.tex`, Abschnitt „Differentiable Rendering and Proxy Objectives“
   - Kommentar: braucht es eventuell noch etwas mehr visualisierung zum Verständnis?
   - Stand vor: For sample index $n$, the simplest renderer has the form
46. `03_mainPart.tex`, Abschnitt „Rendering Baselines and Comparison Conditions“
   - Kommentar: sind die components aus der Tabelle bereits vernünftig erklärt und eingeführt?
   - Stand vor: The rendering baselines are a hard cut, a linear crossfade, and an equal-power crossfade. For normalised time $t\in[0,1]$, the linear gains are $g_A=1-t$ and $g
47. `03_mainPart.tex`, Abschnitt „Training and Checkpoint Selection“
   - Kommentar: klingt nach zu viel technischem Detail, das nicht unbedingt in die Masterarbeit muss. Weniger Tech-report style, klein weniger mehr High-level Science style (andere kapitel auch checken)
   - Stand vor: Development proceeds from technical checks of analysis, feature extraction, and rendering to direct control optimisation and then reusable feature-to-control tr
48. `03_mainPart.tex`, Abschnitt „Technical and Objective Evaluation“
   - Kommentar: grid provenance klingt sehr nach AI. Genauer erklären und reworden.
   - Stand vor: The technical evaluation checks grid provenance, complete bar windows, expected beat and sequence counts, aligned waveform shapes, finite features and samples, 
49. `03_mainPart.tex`, Abschnitt „Technical and Objective Evaluation“
   - Kommentar: gibt es irgendwo eine konkrete Ablation Studie oder ist das hier zu großspurig geworded?
   - Stand vor: Feature and control attribution would require ablations of vocal features, harmonic features, global features, and length conditioning under the same split, ren
50. `03_mainPart.tex`, Abschnitt „Listening Study“
   - Kommentar: zu Beginn direkt schreiben, wo groß die Anzahl der Teilnehmer war.
   - Stand vor: The regular collection ran from 27 November to 4 December 2026. A pilot on 26 November used the final clips and produced three starts, two of which ended in sub
51. `03_mainPart.tex`, Abschnitt „Listening Study“
   - Kommentar: liest sich etwas unübersichtlich. Eventuell Screenshot der Studie einfügen. Tabelle dazu, was genau an Stimuli gezeigt wurde.
   - Stand vor: The regular collection ran from 27 November to 4 December 2026. A pilot on 26 November used the final clips and produced three starts, two of which ended in sub
52. `03_mainPart.tex`, Abschnitt „Listening Study“
   - Kommentar: Eventuell Screenshot der Studie einfügen. Tabelle dazu, was genau an Stimuli gezeigt wurde.
   - Stand vor: The regular collection ran from 27 November to 4 December 2026. A pilot on 26 November used the final clips and produced three starts, two of which ended in sub
53. `03_mainPart.tex`, Abschnitt „Listening Study“
   - Kommentar: liest sich etwas unübersichtlich. ist das wirklich verständlich?
   - Stand vor: The regular collection ran from 27 November to 4 December 2026. A pilot on 26 November used the final clips and produced three starts, two of which ended in sub
54. `03_mainPart.tex`, Abschnitt „Reproducibility and Artifact Provenance“
   - Kommentar: klingt sehr AI. Was genau wollen wir hier aussagen? Einfach löschen, diese Sektion.
   - Stand vor: Each reported result can be traced to a stored run. Appendix~\ref{sec:appendix-protocols} identifies the data, processing settings and records needed to follow 
55. `03_mainPart.tex`, Abschnitt „Known Methodological Limitations“
   - Kommentar: wo wurde der alte Matcher benutzt, was ist der Unterschied und welcher wird wo in der gesamten Pipeline eingesetzt? Ist etwas unklar hier.
   - Stand vor: The older grid matcher assigned the nearest aufTAKT beat independently to each librosa beat. Two librosa detections could share one match even in an accepted ca
56. `05_results.tex`, Abschnitt „Experimental Setup and Results“
   - Kommentar: in der Pipeline overview: ist "Assess joins" das richtige Wort? Nutzen wir das generell einheitlich für Transition zwischen zwei Tracks? Noch mal checken in der gesamten Arbeit, ob dieser und andere Begriffe konsistent genutzt werden und nicht nicht AI-ausgedacht klingen, sondern echte Worte aus dem Feld sind.
   - Stand vor: \section{Evidence and Comparison Conditions}
57. `05_results.tex`, Abschnitt „Data and Candidate Sets“
   - Kommentar: gibt es irgendwo eine verständliche Übersicht über alle Datasets und Candidate Sets damit man den Überblick behält bei den ganzen Zahlen, die in der ganzen Arbeit verteilt sind? Holen wir den Leser ab?
   - Stand vor: Pair filtering substantially reduced the material available for training. Table~\ref{tab:methodology-datasets} gives the resulting splits.
58. `05_results.tex`, Abschnitt „Controller Training Within Each Protocol“
   - Kommentar: Berichten wir hier nur das "sinnvolle" oder auch unwichtige Sidequests, die später verworfen wurde? Falls das so ist, nur das reporten, was schlussendlich verwendet wurde.
   - Stand vor: All four controllers lowered their validation loss during training. The two small networks improved by about one and seven percent. The fixed temporal convoluti
59. `05_results.tex`, Abschnitt „Evidence from the Proxy Objective“
   - Kommentar: Führen wir ein was ein Proxy Loss ist, warum wir den nutzen, wofür und wie wir ihn definieren?
   - Stand vor: Every trained controller had a lower proxy loss than equal power at four bars. That finding leaves three practical questions. Could one fixed curve serve every 
60. `05_results.tex`, Abschnitt „Evidence from the Proxy Objective“
   - Kommentar: benutzen wir allgemein verständliche Worte aus dem Feld (was ist Donor hier?) oder klingt das ausgedacht? Im Zweifel reworden.
   - Stand vor: Every trained controller had a lower proxy loss than equal power at four bars. That finding leaves three practical questions. Could one fixed curve serve every 
61. `05_results.tex`, Abschnitt „Evidence from the Proxy Objective“
   - Kommentar: die seed is oddly specific, brauchen wir das genau so hier? klingt wieder sehr technisch.
   - Stand vor: The two-band MLP benefited from receiving its own curve, yet a single fixed curve scored better at each of the three independent seeds. The original run and the
62. `05_results.tex`, Abschnitt „Evidence from the Proxy Objective“
   - Kommentar: % Dieses Chapter ist generell sehr technisch, da macht es Sinn für jedes unterkapitel zu gucken, ob es verständlich ist und ob der Leser noch mehr Informationen braucht um die Informationsdichte hier zu verstehen.
   - Stand vor: Every trained controller had a lower proxy loss than equal power at four bars. That finding leaves three practical questions. Could one fixed curve serve every 
63. `05_results.tex`, Abschnitt „Cue-Point Ranking Evidence“
   - Kommentar: hier viel MERT. Beschreiben wir vorher schon ausreichend, was genau das ist und was es enkodiert? Und vor allem warum wir den nutzen und wofür? Was liefert uns das an Vorteil?
   - Stand vor: When each excerpt was encoded separately, the ranker trained on MERT features found the original continuation more often than the ranker trained on measured aud
64. `05_results.tex`, Abschnitt „Cue-Point Ranking Evidence“
   - Kommentar: was genau sagt diese Section aus. Noch mal für die anderen gucken, ist verständlich was das Erklärungsziel der Sektionen sein soll, oder wird es zumindest aus dem Zusammenhang klar?
   - Stand vor: When each excerpt was encoded separately, the ranker trained on MERT features found the original continuation more often than the ranker trained on measured aud
65. `05_results.tex`, Abschnitt „Listening Study Results“
   - Kommentar: auch sehr technisch. Für einen wissenschaftlichen Report kann das weniger Server und techno Lingo haben und mehr nach Science study klingen.
   - Stand vor: Changing the cue helped on some song pairs and hurt on others. Fitting the curve to each passage also yielded little average change in rated quality compared wi
66. `05_results.tex`, Abschnitt „Listening Study Results“
   - Kommentar: Ist das hier zur Auswahl der Stimuli oder schon von der Participant Auswertung?}
   - Stand vor: \toprule
67. `05_results.tex`, Abschnitt „Listening Study Results“
   - Kommentar: kommt hier verständlich rüber was die Study results sind? Es ist sehr schwer verständlich beim Überfliegen. Können wir diese Sektion in verständlicher neu schreiben?
   - Stand vor: Changing the cue helped on some song pairs and hurt on others. Fitting the curve to each passage also yielded little average change in rated quality compared wi
68. `06_discussion.tex`, Abschnitt „Answers to the Research Questions“
   - Kommentar: mehr kontext geben und dinge auschreiben. zB was is RQ1 und P09?
   - Stand vor: For RQ1, neither cue selection nor curve optimisation yielded a consistent advantage across the seven song pairs. On P09, for example, the random cue averaged m
69. `06_discussion.tex`, Abschnitt „Answers to the Research Questions“
   - Kommentar: verständlicher machen, worum es geht in den einzelnen sektionen damit klar wird, was genau sie aussagen sollen.
   - Stand vor: For RQ1, neither cue selection nor curve optimisation yielded a consistent advantage across the seven song pairs. On P09, for example, the random cue averaged m
70. `06_discussion.tex`, Abschnitt „Threats to Validity“
   - Kommentar: was genau sagen wir hier? Kurze Intro und dann wieder verständlicher überarbeiten.
   - Stand vor: \paragraph{Internal validity.} The two curves at a given cue share the same passage. Changing selectors can change the musical material itself, and the random s
71. `06_discussion.tex`, Abschnitt „Scope Coverage and Practical Implications“
   - Kommentar: immer noch deutsch.
   - Stand vor: \raggedright\foreignlanguage{ngerman}{Wie kann ein KI-gestütztes System mithilfe von Self-Supervised Learning und einer geeigneten Ähnlichkeits- oder Übergangsm
72. `06_discussion.tex`, Abschnitt „Permissions and Reproducibility“
   - Kommentar: Weniger nach AI klingen lassen und kurz einführen, warum das hier steht.
   - Stand vor: The SHA-bound manifests and immutable run artefacts support traceability of the results reported here, but they do not establish redistribution rights for sourc
73. `07_conclusion.tex`, Abschnitt „Conclusion“
   - Kommentar: weniger technisch erklären sondern die Main Takeaways hier geben. Wie weit sind wir gekommen, was macht das System gut und nutzbar, danach erst den Rest.
   - Stand vor: On these songs, choosing a transition point and changing the mixing curve improved some transitions and made others sound worse. Across the seven pairs, cues fr
74. `A0_appendixA.tex`, Abschnitt „Protocol and Artifact Index“
   - Kommentar: checken was hier wirklich notwendig ist. Eventuell können Dinge die wichtig sind an die entsprechenden Stellen im Text gebracht werden und das Appendix entfernt werden. Es liest sich bisher wie eine sehr technische navmap für das Research repo.
   - Stand vor: This appendix indexes the existing repository evidence behind Chapters~\ref{ch:main}--\ref{ch:discussion}. Paths are relative to the BeatBridge repository root.
75. `05_results.tex`, Abschnitt „Who took part.“
   - Kommentar: ist klar was die P01 ... P10 sind? Also keine Versuchspersonen sondern Songpaare. Und warum genau die und dann mit ihrere spezifischen Zahl?
   - Stand vor: \centering
76. `05_results.tex`, Abschnitt „Who took part.“
   - Kommentar: ist klar was die P01 ... P10 sind? Also keine Versuchspersonen sondern Songpaare. Und warum genau die und dann mit ihrer spezifischen Zahl? Scheinbar in Table 5.2. Noch mal Referenze hier irgendwo.
   - Stand vor: \centering
77. `04_implementation.tex`, Abschnitt „Experiment Workflow“
   - Kommentar: generell klingt das wort artefakt sehr generisch. Im Ganzen Text gucken, was wir damit meinen und durch seine Bedeutung ersetzen.
   - Stand vor: The verified experiment workflow is command-line and artefact centred. For an
78. `04_implementation.tex`, Abschnitt „Experiment Workflow“
   - Kommentar: Ist das hier der flow für
   - Stand vor: The verified experiment workflow is command-line and artefact centred. For an
79. `04_implementation.tex`, Abschnitt „Evaluation and Artifact Provenance“
   - Kommentar: provenance durhc was verständliches ersetzen
   - Stand vor: The principal provenance chain is
80. `04_implementation.tex`, Abschnitt „Controllers and Differentiable Rendering“
   - Kommentar: geht der Algo noch in lesbarer und schöner?
   - Stand vor: \centering\small
81. `04_implementation.tex`, Abschnitt „Audio and Grid Analysis“
   - Kommentar: das klingt wieder sehr technisch, gerade mit dem command line argument. Das sollte raus und die sektop
   - Stand vor: The command-line mashup tool uses the original matcher by default. Its \texttt{--partial-grid} option selects the newer one. The original matcher requires a mat
82. `04_implementation.tex`, Abschnitt „Audio and Grid Analysis“
   - Kommentar: das klingt wieder sehr technisch, gerade mit dem command line argument. Das sollte raus. Ist die sektion hier verständlich genug?
   - Stand vor: The command-line mashup tool uses the original matcher by default. Its \texttt{--partial-grid} option selects the newer one. The original matcher requires a mat
83. `03_mainPart.tex`, Abschnitt „What listeners did.“
   - Kommentar: Daten noch mal anpassen mit neuer Study Datenbank
   - Stand vor: \paragraph{Recruitment and pilot.} Listeners were asked to use stereo headphones. They reported where they listened, any hearing difficulties, their music-makin

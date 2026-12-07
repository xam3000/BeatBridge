# BeatBridge thesis review

## 7 December 2026 · Both remaining B2 edits verified

Table 4.2 describes the mixing controls, renderer, objective and window length for each controller. Section 5.5 explains how the model for the listening study was chosen, then reports its performance on the validation recordings in a separate paragraph. Both passages were checked in the final PDF. [Verification record](docs/Bemerkungen.md#07122026--b2-in-kapitel-5-und-tabelle-42-abgeschlossen)

## 7 December 2026 · Optional editing before submission

The abstracts, introduction and conclusion meet the manuscript requirements in A1. The outside reader's three-sentence account is still pending. Two examples remain under B2. In Chapter 5, line 158 combines the study seed, selected epoch, retrieval accuracy and mean reciprocal rank in one paragraph. Table 4.2 repeats “Real local run” under “Status”. The training results in Table 5.1 already identify the four runs. [Verification record](docs/Bemerkungen.md#07122026--schlussprüfung-der-beiden-betreuungscommits-am-korrigierten-manuskript)

## 7 December 2026 · Conclusion and listening sample

Chapter 7 explains what the pretrained music model does with each four-bar excerpt and gives both results in words. Table 4.1 describes how each component was used. Table 5.5 reports listening location and experience for the ten submitted sessions. The abstract, introduction and conclusion are ready for a reader unfamiliar with the project. [Verification record](docs/Bemerkungen.md#07122026--prüfung-der-korrekturen-zu-a55-a1-und-b2)

## 7 December 2026 · Reading the conclusion on its own

The conclusion opens with the listening result and drops the former contrast symbols. A reader starting here still encounters “isolated MERT windows” in its second paragraph without a description of the pretrained music model. Table 4.1 also addresses a repository reader with the heading “Strongest evidence in this checkout”. The reading by someone unfamiliar with the project is still pending. [Verification record](docs/Bemerkungen.md#07122026--verifikation-von-b2a83fe-und-447200c)

## 7 December 2026 · Final manuscript

Section 1.1 now directs readers to Figure 1.1 when it introduces the two routes through the system. The methods distinguish the mixing interval from the longer playback interval required for a listening rating. Chapter 5 puts the cue comparisons and sensitivity estimates in Tables 5.6 and 5.8. The tables, figures and prose use the same names for cue selection and curve fitting. Chapter and section headings use title case throughout. A reader unfamiliar with the project still needs to read the abstracts, introduction and conclusion. [Verification record](docs/Bemerkungen.md#07122026--schlussfassung-nach-b2-b3-und-b7)

## 7 December 2026 · Review of the revised manuscript

The abstracts now introduce the dance-editing problem, the introduction explains why the listening study used a curve fitted to each passage, and the conclusion opens with what listeners preferred. Chapter 5 explains the controller comparisons in words. The requested reading by someone unfamiliar with the project is still pending. [Verification record](docs/Bemerkungen.md#07122026--nachprüfung-der-betreuungscommits-am-arbeitsbaum)

- Section 1.1 includes Figure 1.1 without referring to it in the prose. Refer readers to the two routes in the diagram when first distinguishing cue selection from rendering.
- In `03_mainPart.tex`, lines 277 and 351 both explain the limits of the proxy for perceived quality. In `05_results.tex`, line 130 still combines several estimates, interval limits and sampling counts in one paragraph.
- Within the listening results, `05_results.tex` calls the same fitted condition “direct” in Table 5.6 and “per-transition fit” in the sensitivity analysis. The chapter also uses “direct per-cue optimisation”. Use one name in the table and prose.
- Section headings in Chapter 2 now use title case. Subsection headings in Chapter 4 still mix sentence case and title case, including “Tempo at the selected cues” and “Editing and Exporting a Mashup”.

## Review of the November manuscript

Manuscript reviewed on 30 November 2026 at Overleaf revision `5402783`. Reading order from `overleaf/CGThesis.tex` is title metadata, German summary, English abstract, Chapters 1–7, bibliography, and Appendix A. Source locations below refer to that revision.

## 1. Executive Structural Assessment

- **Put the cue-versus-curve question first in the discussion and conclusion.** The introduction asks which choice makes the larger difference to listener ratings. The discussion opens with training loss and the conclusion opens with controller feasibility. Lead both with the status of the seven-pair listening comparison. Then report how well the ranker retrieves a continuation and which controllers improve on a fitted fixed curve.
- **Repair the account of self-supervised learning in Chapter 2.** A reader finishing “Self-supervised music representations” is told that BeatBridge’s claim is confined to control learning. Chapter 5 already reports a comparison of MERT and classical descriptors for *cue selection*. Comparing those representations as inputs to a *mixing controller* is the experiment that remains open. This distinction matters in a thesis whose title foregrounds self-supervised learning.
- **State exactly what listeners heard.** Run03 compares equal power with direct optimisation at the chosen cue. The four trained controllers appear in an earlier, single-listener comparison. A second distinction concerns the two Run03 pilot sessions on the final clips. Their ratings belong to the pilot. The main-study comparison remains pending in the available record. Also correct the full-playback claim in Chapter 3. [Listening procedure](hoertest/DURCHFUEHRUNG_20261125.md) · [Institute pilot record](review_jp/PROBELAUF_20261126.md)
- **Give repeated material one main home.** Chapters 3 and 5 print the same split counts, and Chapter 4 repeats them in prose. The nineteen five-way ties appear in both abstracts and Chapters 1, 3, 5, 6 and 7. The abstract needs the outcome, Results needs the counts and exclusion, and Discussion can explain how all five variants tied even on a cue where the listener reported a disturbing note.

## 2. Section-by-Section Outline & Flow Issues

### Title and abstracts

The title promises self-supervised learning for transitions. The opening of each abstract gives the reader a concrete question about two decisions. Name the two mixing procedures here so the four controllers in the last paragraph cannot be mistaken for the Run03 conditions. In the retrieval paragraph, identify MERT as a pretrained music encoder. Signal that 85.59 to 66.12 is a comparison with **one fixed head** under two encoding conditions. The 72.24 versus 68.49 comparison uses **retrained heads averaged over three seeds**. These figures describe two experiments. Use “validation data used for model selection” in the explanation so neither figure reads as an independent test result. (`00_abstract.tex`, lines 7–11 and `00_abstractEnglish.tex`, lines 4–8.)

### 1 · Introduction

The dance example explains why a smooth fade can still spoil an entrance. Keep that example and the distinction between cue selection and rendering. After the question at line 21, identify the institute study by purpose before introducing “Run03”. Give the numbered sub-questions the same F1–F3 identifiers used in Chapters 3 and 5. In the contributions section, order the paragraphs by those questions. Lines 34, 45 and 50 each interrupt that account to mention missing one- and three-bar learned transitions. Keep the distinction between baseline rendering and learned duration support in *Scope and Non-Goals*. The roadmap at line 57 can say that the conclusion identifies which parts of the primary question the completed experiments answer.

### 2 · Background and Related Work

The progression from cue detection through controllable mixing, analysis front ends and music representations gives the reader the ingredients of both experiments. The argument narrows too far at line 38 and again at lines 54–58, where the research gap becomes training a controller for an already selected cue. Close the chapter with both questions raised by the literature. Ask whether within-recording continuation can guide a choice between recordings, and whether an audio proxy can train the handover at a fixed cue. The compatibility section already supplies the bridge at line 46. Replace its hypothetical smoke-test ending with the relation actually learned from the order of bars. Retain the narrower comparison with DJTransGAN for the control question.

### 3 · Methodology and System Design

The strongest explanation of what the ranker sees is at line 147, where the query and answer lie on either side of the missing four bars. The strongest explanation of what listeners compare is at line 285, where three cue selectors are crossed with two curves and the design adds a hard-cut reference. Preview this design in the research-design opening, before the detailed corpus, grid and controller specifications. Use familiar names there and introduce the symbols alongside the calculations.

Within *Evaluation Design*, give the institute study precedence over the historical development studies. Divide line 291 by analytical purpose. First name H1 (learned versus rule cues), H2 (size of cue versus curve contrast) and H3 (curve contrast relative to the prespecified margin). Give averaging and uncertainty a separate paragraph. For H2, the study averages the signed contrasts across pairs before comparing their absolute magnitudes. Opposing pair-level differences can cancel. Describe the cue contrast as the mean of the learned- and rule-selected cue ratings minus the random-cue rating. Move the observed ties and exclusion at line 280 to Results and keep the rating format here. Correct the playback requirement at line 287.

### 4 · Implementation

The data-flow figure orients the reader. The local-tempo example at lines 123–139 explains why checking only the ends of a bridge can miss beat offsets inside it. Carry that example through to the next subsection. Lines 147–149 imply that target features and rendered waveforms share a time axis throughout. Chapter 5, line 160 gives a consequential exception for Run03. State it at first use so readers know which tempo the features describe.

Use the remaining sections to explain how the implementation caches windows, rejects incompatible inputs and turns control curves into audio. For instance, the dataset section at lines 195–212 can explain how a row is bound to its sources and refer back to the split table in Chapter 3. Keep the three-track example at lines 463–469. It returns to the dance-mashup motivation and shows exactly what the prototype assembled with baseline fades.

### 5 · Experimental Setup and Results

The opening maps F1–F3 to specific comparisons, but the chapter then spends three sections on datasets, technical checks and training before reaching the paired controller diagnostic. Give the reader an early status sentence for F1, the retrained retrieval result for F2 and the fixed-curve comparison for F3. Keep dataset design and split counts in the Chapter 3 table. Use Results for the populations actually analysed, including the 622 accepted validation windows and fourteen exclusions in the variable run.

The move from within-recording retrieval to cross-recording cue choice at line 131 is a transition worth keeping. In the paragraph at line 127, separate the 3.75-point result and its conditional interval from the preprocessing and batch explanation for the 63.59 versus 63.51 cosine scores. Then give the institute study a heading that tells the reader its status. Lines 139–160 report stimulus preparation and eligible pools. Start a separate block for completed historical listening observations. Record the unranked cue (example 11) alongside the nineteen ties. Those five renderings share a cue, so their ranks cannot supply the missing cue-choice comparison.

### 6 · Discussion and Limitations

Move the question-by-question paragraph at line 11 to the opening. Its first sentence answers what readers have been waiting to learn about Run03. Then interpret the positive retrieval result in the task on which it was measured and the controller gains against their fitted references. Move the comparison with earlier control-learning work after these answers. In *Proxy Objectives and Perceptual Quality*, the shared disturbing note at line 20 explains the limit of a tied preference rank more clearly than another list of counts.

In *Threats to Validity*, give the retrieval interval and the historical listening counts separate sentences with explicit subjects (line 42). Link this discussion back to the dance example. The filter admits detected 4/4 bar starts, which can fall on count one or five of a dancer’s eight-count. Matching detected beats alone cannot establish phrase alignment. The project’s count depends on a chosen reference and the recordings lack an independently annotated musical one. This makes the limitation concrete without inferring what listeners heard. [Grid-count record](docs/Bemerkungen.md#26112026--achterzählung-an-den-21-run03-übergangsstellen)

### 7 · Conclusion and Future Work

Bring the listening-study status from the end of line 6 and the within-recording retrieval result from line 14 forward. Follow them with the fitted-curve result at line 8, which says more about input dependence than the observation that four training losses fell. Retain one sentence on the earlier one-listener comparison. In *Future Work*, put the planned Run03 analysis first. Then identify the distinct follow-up that would test whether listeners can hear the gains of trained controllers over their fitted fixed references. The last sentence currently returns to the historical ties after introducing a broader dance study.

### Appendix A · Supplementary Material

The protocol index and exposure inventory give dates and denominators a durable home. At lines 15–16 the ranker entry points only to the retired teacher-based experiment, and the evaluation entry stops at the November five-method comparison. Add entries for the continuation experiment and the Run03 procedure beside the historical ones. A reader following the main research question from the conclusion should be able to locate both the retrieval comparison and the listening rules. [Retrieval and paired-control evidence ledger](docs/RESULTS_EVIDENCE_LEDGER.md) · [Run03 assignment](hoertest/PROTOKOLL.md) · [Playback and rating rules](hoertest/DURCHFUEHRUNG_20261125.md)

## 3. Line-Level Prose Edits

Locations refer to physical source lines. Each original is an excerpt. The suggested text replaces only that excerpt.

### `overleaf/chapters/00_abstract.tex`

**Location** `00_abstract.tex:L7`

**Issue** Unclear study conditions. The final paragraph introduces four controllers, so name the two procedures in this listening comparison.

**Original** `Ein geschlossener Hörversuch vergleicht diese beiden Entscheidungen auf sieben disjunkten Songpaaren. Die Bewertungen der Teilnehmenden stehen aus.`

**Suggested** `Der Hörversuch des Instituts vergleicht an den ausgewählten Stellen einen Equal-Power-Crossfade mit einer für die jeweilige Stelle optimierten Kurve. Jedes der sieben Songpaare besteht aus zwei Aufnahmen, die in keinem anderen Paar vorkommen. Die Bewertungen aus der Haupterhebung stehen aus.`

**Location** `00_abstract.tex:L9`

**Issue** Compressed terminology. Name the two representations and explain what the validation set was used for.

**Original** `Nach erneutem Training erreicht der MERT-Kopf auf der Auswahl-Validation im Mittel dreier Seeds 72,24\,\%, der Kopf mit klassischen Merkmalen 68,49\,\%.`

**Suggested** `Nach erneutem Training erreicht das Modell mit MERT-Merkmalen im Mittel über drei Zufallsstarts einen Recall@1 von 72,24\,\%, das Modell mit klassischen Merkmalen 68,49\,\%. Beide Werte stammen aus den Validierungsdaten, die auch zur Modellauswahl dienten.`

### `overleaf/chapters/00_abstractEnglish.tex`

**Location** `00_abstractEnglish.tex:L4`

**Issue** Unclear study conditions. Give the English reader the same comparison and study status as the German reader.

**Original** `A listening study compares those choices on seven disjoint song pairs. Participant ratings are pending.`

**Suggested** `The institute listening study compares an equal-power crossfade with a curve optimised for each selected cue. It uses seven song pairs drawn from fourteen distinct recordings. Ratings from the main study are pending.`

**Location** `00_abstractEnglish.tex:L6`

**Issue** Undefined terms at the first numerical result. Explain how a reader should interpret Recall@1 and identify the head held fixed.

**Original** `Encoding each four-bar window separately reduced the original MERT head's Recall@1 from 85.59 to 66.12\,\%.`

**Suggested** `With the original scoring head held fixed, encoding each four-bar window separately with the pretrained MERT music encoder reduced Recall@1 from 85.59 to 66.12\,\%. Recall@1 measures how often the model ranks the true continuation first.`

### `overleaf/chapters/01_introduction.tex`

**Location** `01_introduction.tex:L32`

**Issue** Undefined project name. The reader meets Run03 here for the first time.

**Original** `The first question requires listener ratings on the seven Run03 pairs.`

**Suggested** `The first question requires ratings from the institute listening study (Run03), in which listeners compare cue and curve choices on seven song pairs.`

**Location** `01_introduction.tex:L39`

**Issue** Ambiguous scope of self-supervision. The sentence can be read as describing the features used everywhere in BeatBridge.

**Original** `Here, \emph{self-supervised} describes the absence of annotated curves and human quality labels in controller training; it does not mean that the current feature representation was itself learned by self-supervision.`

**Suggested** `In controller training, \emph{self-supervised} refers to learning from the proxy objective without annotated curves or human quality labels. These controllers take engineered descriptors as input. The cue ranker learns a different task from the order of bars in a recording.`

### `overleaf/chapters/02_relatedWork.tex`

**Location** `02_relatedWork.tex:L8`

**Issue** Long sentence. Three passive relative clauses obscure the five criteria readers will use to compare systems.

**Original** `To structure this chapter, we compare the prior work along five dimensions: the problem that is solved, the supervision that is used, the output that is produced, the evaluation protocol, and the relation of that output to BeatBridge.`

**Suggested** `For each system we ask what problem it solves, what supervision it uses and what it produces. We then describe how the authors evaluated that output and where it fits in BeatBridge.`

**Location** `02_relatedWork.tex:L38`

**Issue** Outdated scope claim. The completed retrieval comparison and the open controller-input comparison need separate subjects.

**Original** `At the same time, the current evidence of BeatBridge is based on handcrafted beat-synchronous descriptors and estimated vocal activity, and not on a completed controlled comparison of CLMR, MERT, or MusicFM embeddings. Our claim is therefore only about learning interpretable controls without control annotations. Whether a pretrained representation helps remains an empirical question.`

**Suggested** `BeatBridge compares MERT with classical descriptors on within-recording continuation retrieval. Its mixing controllers use engineered beat-synchronous descriptors and estimates of vocal activity. Whether pretrained embeddings would improve those controllers remains open.`

### `overleaf/chapters/03_mainPart.tex`

**Location** `03_mainPart.tex:L255`

**Issue** Undefined identifier. Readers have already met R3 as a Rubber Band backend before encountering R4 as a controller name.

**Original** `R4 resumed after epoch 30 with its optimiser state restored and the random generator reseeded.`

**Suggested** `Training of the variable-length controller (R4) resumed after epoch 30. The trainer restored the optimiser state and reseeded the random generator.`

**Location** `03_mainPart.tex:L287`

**Issue** Inaccurate description of required listening. The November playback addendum distinguishes rated clips from the two practice clips.

**Original** `Each rating requires a complete playback.`

**Suggested** `To advance, listeners must rate each clip and play its full transition window, including two seconds of context on either side. They must play both practice clips in full.`

### `overleaf/chapters/04_implementation.tex`

**Location** `04_implementation.tex:L147`

**Issue** Overbroad statement about alignment. A reader needs to know which clock the target control features follow in the institute study.

**Original**

```latex
The target cache is built from the same tempo-aligned
signal used by the associated renderer, so the features and the waveform refer
to the same local time axis.
```

**Suggested**

```latex
The target cache records half-beat features from the tempo-aligned track.
In Run03, target-track control features follow the global BPM ratio, while the
rendered audio follows the beat periods measured at the selected cues.
```

**Location** `04_implementation.tex:L327`

**Issue** Misplaced grammatical subject. The original makes the batch appear to receive the parameter update.

**Original**

```latex
A batch is passed through the controller, rendered
example by example when waveform lengths differ, reduced by the fixed
objective, and updated with gradient clipping.
```

**Suggested**

```latex
The controller predicts curves for each example in a batch. When waveform
lengths differ, the trainer renders each example separately. It computes the
proxy loss, clips the gradients and updates the controller parameters.
```

### `overleaf/chapters/05_results.tex`

**Location** `05_results.tex:L35`

**Issue** Long sentence. Put the number of processed pairs beside the number that yielded a render.

**Original** `In a batch of two- and four-bar rule-based candidates, all 321 pairs reached \texttt{completed}; 2,746,846 candidates were enumerated, 122 pairs retained at least one candidate, and 122 variants were rendered without a pair-level render or transition-metric failure.`

**Suggested** `The batch enumerated 2,746,846 two- and four-bar rule-based candidates and marked all 321 pairs \texttt{completed}. Of those pairs, 122 retained at least one candidate. Rendering produced 122 variants without a pair-level render or transition-metric failure.`

**Location** `05_results.tex:L139`

**Issue** Ambiguous study status. This is the appropriate place to record the pilots’ exposure to the final clips.

**Original** `Participant ratings are pending.`

**Suggested** `Two pilot listeners completed sessions with the final clips. Their ratings belong to the pilot, and both listeners are excluded from the main study. Ratings for the main comparison are pending.`

### `overleaf/chapters/06_discussion.tex`

**Location** `06_discussion.tex:L42`

**Issue** Ambiguous antecedent. The intervening retrieval sentence leaves “them” pointing toward source groups or intervals.

**Original** `Preference counts cannot be pooled across them because their conditions and stimuli differ.`

**Suggested** `The historical listening studies used different stimuli and comparison conditions, so each study's preference counts must be interpreted separately.`

### `overleaf/chapters/07_conclusion.tex`

**Location** `07_conclusion.tex:L6`

**Issue** Buried answer. Move this sentence to the chapter opening and unpack what Run03 measures.

**Original** `The effect of cue choice relative to curve choice on perceived quality awaits the Run03 listener ratings.`

**Suggested** `The main listening study has yet to establish how the rating difference between selected and random cues compares with the difference between equal power and a curve optimised for each cue.`

### `overleaf/chapters/A0_appendixA.tex`

**Location** `A0_appendixA.tex:L15`

**Issue** Unclear referent in an index that readers may consult on its own. Identify which ranking method the entry covers.

**Original** `Their existence is not evidence of completed real-data ranker training.`

**Suggested** `Development of this teacher-labelled ranker ended before evaluation on real recordings. The institute study uses a separate ranker trained to retrieve continuations.`

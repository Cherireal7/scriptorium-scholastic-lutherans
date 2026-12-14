# Andreas Musculus — 1563 Loci communes theologici, Volume I

## Current release — 2026-12-14

**Translation and whole-volume source comparison complete through final FINIS. Finished English reading edition verified; exact output hashes and disclosed limits are in `audit/release-manifest.json`.** Historical entries below are a chronological work log and do not supersede this status.

- Author: **Andreas Musculus**, not Wolfgang Musculus. Title and project records agree.
- Edition: *Loci communes theologici*, first volume, Erfurt: Georg Baumann, 1563; BSB witness **BNBBAAAAcAAJ**.
- Active checkout: `/Users/cheri/Documents/Github/scriptorium-musculus-continuation`, branch `musculus-continuation`; origin `Cherireal7/scriptorium-scholastic-lutherans`.
- English master: `review/musculus-loci-vol-i-1563.md`.
- Output pair: `review/Musculus-Theological-Commonplaces-1563-Vol-I-English.pdf` and `.docx`.
- PDF: **1,243 pages**. All **24 loci, 171 questions, preliminary matter and both original indexes** retained. There is no next untranslated passage.
- All **545 canonical text-bearing scan images** have recorded semantic comparison evidence; all **554 identifiers** accounted for, including six duplicate captures and three blanks. See `audit/second-pass-coverage.json` and its component reports.
- **130 exact correction records** cover translation, marginal notes, source variants and editorial disclosures. A separate whitespace-only pass improves 1,200 editorial notes without changing their non-whitespace character sequence or URLs.
- Export validation: all **12,630 source paragraphs**, **2,614 footnote occurrences**, 31 recto major sections, modern TOC numbers/links, Royal trim, embedded fonts and page bounds pass. The PDF itself was checked for all 9,357 long source paragraphs and every footnote occurrence. Index rows now stay together.
- No further translation is required for this supplied volume. Do not restart Andreae or touch Selnecker.

### Disclosed limits

The Basil passage at PA70-IA1/PA71 has a genuine discontinuity in the supplied scans. The note distinguishes an independently translated Greek parallel from unrecovered Latin. Physical completeness beyond this witness is not certified. Obscured original-index references remain provisional, and those source folio references have not been exhaustively reconciled with the body; the modern English contents are verified. Historical attributions and exact intermediary editions are selectively checked, not universally authenticated. Apparent printing errors, contradictory negatives and conjectural grammatical repairs remain visible with explanatory notes.

### Rebuild and validation

Run `python3 audit-second-pass.py`, `python3 build-preview.py --reading-edition`, `/tmp/musculus-audit-venv/bin/python validate-exports.py`, `python3 audit-source-coverage.py`, and `python3 validate-progress.py`. The reading-edition build requires current complete source-comparison evidence. A rebuilt file requires fresh release hashes and validation; do not reuse an old release claim. Source scans remain local and must not be staged through the `sources-original` symlink. GitHub pushes remain bulk operations, as authorized by the editor.

## Source acquisition and limitations

`acquire-source.py` downloads and resumes the established witness. All **554 Google page identifiers** in `audit/source-inventory.json` have local images. `audit/image-manifest.json` records size, dimensions, and SHA256 for every base image. No missing files, no identical byte hashes, no files below 20 KB. This is **not a physical completeness audit**.

Inventory: PP1–PP8; PA1–PA269 with paired `-IA1` identifiers; additional PA118-IA2/IA3; PT1–PT6. Google identifiers are not consistently printed folio numbers or physical sequence.

Established source sequence and disclosed limitations:

- PA70-IA1/PA71: Basil Homily on Faith has a textual discontinuity (*Et quem-* with catchword *admodum*, then *nibus de seipso*). Base and enlarged images agree. Translation marks the gap; compare another witness to distinguish printing omission from image/sequence defect.

- PA117–PA119 sequence resolved by enlarged scan comparison: PA118-IA1 duplicates PA117-IA1, and PA118-IA2 duplicates PA118. Translate PA117 → PA117-IA1 → PA118 → PA118-IA3 → PA119. Catchwords actualis / tionis / Quod confirm joins. Audit: `audit/source-sequence-PA117-119.json`. No text omitted; repeated captures translated once.
- PA261-IA1 and PA262-IA1 visibly repeat the A-index page, although byte hashes differ. Index sequence and further duplicates resolved; see audit/source-sequence-index.json. A simple checksum duplicate test is insufficient.
- PA125 is printed **124**, repeating the previous recto numeral; PA124 → PA124-IA1 → PA125 → PA125-IA1 is textually continuous.
- PA257 is printed **357**, an apparent foliation error. PA257-IA1 concludes Lord’s Supper Question IX and has ΤΕΛΟΣ. PA258 and PA258-IA1 are blank apart from show-through. PA259 begins the original index of loci/questions. PA261 contains its conclusion and begins the subject/word index. PT1 continues the P-index; PT6 is blank apart from show-through.
- The title promises **two indexes**. Both must be translated and retained, not replaced by the English generated TOC.
- `*-large.png` files request width 1600 for difficult readings; they are supplementary captures, not extra leaves. Default images are mostly ~575 pixels wide and inadequate for some Greek/marginal work. Reacquire enlarged pages as needed through the signed `src` in metadata, appending `&w=1600`.
- Raw acquisition metadata and original images are ignored by git; keep local source folder. Source manifest and ledgers are tracked.

## Scan comparison completed in this tranche

PP1–PP8 visually read, with enlarged PP2–PP8 used for names, dates, Greek and corrective comparison. PA1/PA1-IA1/upper PA2 translated directly from enlarged scans, including all six Question I extract headings and six marginal notes. Section II from lower PA2 through upper PA4 was then translated against enlarged scans, including all repeated excerpts and marginalia; two difficult Hilary readings remain explicitly flagged. Section III, from lower PA4 through upper PA5-IA1, has also been read against enlarged scans: complete Scripture catena, eleven extracts, and ten marginal notes. Printed reference anomalies and meaningful biblical wording differences are disclosed in eight new notes. A raw OCR derivative is an aid only, never an authority.

Substantive corrections to prior dedication draft:

- PP3: restored the actual *hoc sibi uno … contenti vivunt* construction; removed invented “both tables” and “competent judges” language; restored concluding judgment/approbation wording.
- PP4: restored the **negative** “not enough time and leisure” to read the Fathers separately; removed invented claim that imperial dignitaries called themselves Joachim’s disciples; restored students of theology, ungrateful world, and hive image.
- PP5: removed invented prophetic/apostolic “touchstone,” dreaming-up language, and “straw”; *ruinam* means ruin. *Retractationum feci* is completed, not “I am preparing.”
- PP6: removed the added first half of Philippians 3:15, absent in print; corrected the final claim that not everyone receives the capacity for sound reading, rather than the draft’s unrelated claim about producing memorable works. Repeated *in illis* in Augustine extract disclosed.
- PP7: Euripides says good and evil are mingled, not that many actions justify many errors; Aristophanes says there is no remedy for a slanderer’s bite, not that owls judge nightingales. Restored Nestor and hope in the closing blessing.

## Citation and editorial state

See master footnotes and `audit/citations.csv`. Consequential readings checked so far:

- Title 1 Cor 3:10–11; dedication Phil 3:15 final clause; first catena Exodus/Isaiah/Malachi/Revelation compared with local `shared/kjv.json`. Source differences recorded, source excerpt boundaries preserved.
- Homer *Odyssey* 14.228 Greek located in Perseus; Euripidean maxim located in Plutarch *Isis and Osiris* 45; Aristophanes *Plutus* 885 located. Exact Musculus intermediary editions unestablished.
- Question I “Hilary” extract has close Latin parallel in *De fide orthodoxa contra Arianos* 6, PL17 col560, among Ambrosian material. This does not authenticate Hilary attribution.
- *De cognitione verae vitae* is not securely Augustine: institutional catalogues assign it to Honorius Augustodunensis. Headings retained; note discloses attribution. Quoted portions of chapters 3/7 compared with PL40 Latin transcription; definiri vel and idem variants retained. “True Innocence” Q55 identified and compared as Prosper’s Sentences55 in the CCSL68A transcription.
- Other patristic references remain open. Do not describe scan comparison as external-source verification. Preserve doubtful historical chronology in PP8 with explanatory note, not silent modernization.
- Ambrose QI reads *factu ininterpretabilis*; retained as “inexplicable in deed,” with note rather than silent *fatu* emendation.

## Release status and interpretation of historical checkpoints

The former translation and whole-volume audit gates are closed by the current release evidence above. Individual historical tranche entries and the A1–A7 audit entries below record the state at their own dates. Their old percentages, cursors and unfinished-proof statements are historical, not instructions to restart completed work. Exact remaining limitations are disclosed in the current status and in reader-facing notes. The release manifest and export-integrity report bind the deliverables to the final manuscript hash.

## Scope boundaries and next book

Andreae finished at `ee67c7c`; do not restart or modify. Selnecker’s *Paedagogia Christiana* has existing Claude work; do not touch. Volume II of Musculus remains a separate unverified candidate `NNBBAAAAcAAJ`; do not mix it or the 1573 edition into Volume I. After Musculus, Melanchthon non-Loci works from https://archive.org/details/corpusreformato03melagoog ; identify title and contents before beginning. No Melanchthon translation started.

## T3 and extraction checkpoint

- Question II is complete through the two Bernard excerpts on PA4; repeated material deliberately retained. Opening Hilary book numeral and difficult PA3 clause remain flagged, not silently reconstructed. Hilary opening located at De Trinitate II.6; wording variants recorded.
- `audit/structure.csv` maps the **24** original index headings and their source folios (PA259–PA261). This is an index-based map, not a completed body audit. In particular it is not an assertion that every body opener matches the index’s numeral.
- `prepare-source.py` acquires enlarged images and runs Tesseract with the local Latin model into `sources-original/ocr-raw/`; ordered raw text is `sources-original/volume-i-raw-ocr.txt`. OCR contains severe errors and omissions, especially decorated initials, Greek, narrow margins, and bleed-through; read enlarged images directly. The script does not certify any reading or source sequence.
- `validate-progress.py` checks note links, epigram line count, resume-marker uniqueness, and source/OCR file inventory; `audit/checkpoint-status.json` reports actual counts. Its current flags derive source-comparison and release status from hash-bound records; physical completeness beyond the supplied witness and exhaustive historical authentication remain explicitly unverified.
- Do not claim all source/OCR comparisons are finished: only the translated range has been visually compared, with unresolved readings disclosed.

## Saved extraction results

All 554 base images, 554 enlarged images, and 554 raw Latin OCR text files now exist. The assembled raw OCR file was written after the full run, with no failed tasks reported. Source image dimensions were parsed from PNG/JPEG headers; files named .png may contain JPEG data returned by Google. The OCR similarity detector did not recover the visually known duplicate pages: its empty candidate list must not be treated as an audit clearance.

Mechanical checkpoint: 88 unique footnote definitions, all referenced, none undefined; 22 epigram lines; one exact resume marker. Re-run `python3 validate-progress.py` after edits. No PDF/DOCX has been exported for this unfinished volume.

## T4 checkpoint

- Section III complete through Bernard, Epiphany sermon 1, on PA5-IA1. All eleven extracts and ten marginal notes retained; source-page anchors preserve the four image boundaries.
- Canonical Scripture excerpts checked against the repository KJV. Printed Exodus 28 (apparently for 22), Jeremiah 24 (related to 42:12), and repeated Psalm 85 labels preserved with explanatory notes. Apocryphal and composite quotations translated directly; exact Ecclesiasticus and second Tobit verse numbering remains open.
- Prosper, Sentences 4, compared with Bibliotheca Augustana’s CCSL 68A transcription (https://www.tha.de/~harsch/Chronologia/Lspost05/Prosper/pro_sent.html). Musculus prints ablatio correctionis and works of Christ against Prosper’s oblatio correctionis and his works. Differences retained and disclosed; early intermediary unresolved.
- Pseudo-Augustinian Meditations and On Spirit and Soul headings retained as historical attributions; exact chapter collation remains open. Other patristic references are not represented as externally verified.
- Editor authorizes continuing commits and GitHub pushes. This has been superseded by the editor’s subsequent batching instruction: keep local commits and push in bulk only after several hours of work. Keep source scans local under the existing ignore rules.

## T5 checkpoint — local commit, awaiting a later bulk push

- Section IV complete: PA5-IA1 lower through PA7-IA1, five enlarged source images. All 21 separately headed extracts and 20 marginal notes counted; the Hilary Book 10 extract continues across PA6/PA6-IA1 without omission.
- Canonical catena compared with local KJV. Substantial differences in Job 36, Psalm 32 and Jeremiah 32 translated directly; other source variants and boundaries disclosed. Apocryphal numbering and some historical reference identifications remain open.
- Consequential comparison: the final Hilary sentence on PA6-IA1 places non before inenarrabilem instead of ignorabilem. Translation retains the printed inversion and explains the external reading in a footnote. PL10 col884D transcription checked at https://la.wikisource.org/wiki/Liber_de_Filii_et_Patris_unitate ; also identifies the attributed work as a compilation. Do not silently correct the 1563 text or attribute its reversed maxim to Hilary without the note.
- Progress estimate is approximate: body translated through folio 7 verso out of about 257 body folios, about 2.7% of the body; with eight preliminary images about 4% of listed scan images. Indexes, duplicates and displaced images prevent treating this as a precise whole-volume completion percentage. All 554 images and OCR files acquired; full translation, comparison, citation audit and final production remain incomplete.
- Editor now requests GitHub pushes in bulk after hours of work, not after each tranche. Last confirmed remote checkpoint remains 0e53263. No timed/background execution is implied.

## T6 — Locus I translation complete; audits remain qualified

Section V and the concluding extracts run from PA8 through upper PA10: 23 headed extracts, 18 marginal notes, and 13 verse lines in three groups (9/2/2). All five images visually compared. Scripture checked against local KJV, with source abridgments retained. Athenagoras located in Embassy25; Gregory Oration28 sections17–19 compared for consequential knowledge wording. Source cognovERIMUS is active and differs from the Pauline/external passive; preserved with note. Genesis chapter numeral appears45 for48 and remains flagged. Historical De creat attribution and remaining exact patristic chapter checks open.

The validator now counts the 22 dedicatory epigram lines within that section rather than across the entire volume, so newly translated body poetry is separately counted. No final PDF/DOCX or whole-volume audit claim. Continue directly into Locus II; no approval needed.

## T7 — Locus II outline, catena, and Question I

PA10 lower through PA11-IA1 above Question II compared to four enlarged images. All eleven outline items, repeated/reference-only catena entries, and nine QI extracts with nine margins retained. KJV comparison complete for current catena with exceptions in notes. Consequential mislabeled Malachi quotation identified as Latin Ecclesiasticus1:8. Greek/Latin substance terminology not flattened. Outline indicia/iudicia and Gregory quota/demonstratives flagged; historical letter/sermon attributions remain open.

## T8 — Locus II Question II complete

PA11-IA1 lower through PA14-IA1 before Question III: 21 extracts, 21 margins, and both concluding council pointers. Seven enlarged images read. Retained all Epiphanius series and procession clauses; Bernard’s nature/essence/will distinction; Augustine alius/aliud and unus/unum argument. Consequential Gregory grammatical difficulties and Epiphanius ascensum/assensum flagged. The Eusebius-headed creed located as a close parallel to Gregory Thaumaturgus Declaration of Faith; historical Eusebius/Rufinus numbering not established. Councils and remaining exact historical references are disclosed as pending, not certified.

## T9 — Locus II Questions III–IV complete

PA14-IA1 through PA15-IA1 before Question V. Three enlarged images compared; QIII six extracts/six margins, QIV four extracts/four margins. Entire Abraham/Isaac dialogue retained. Consequential repeated illud in Augustine flagged; source Thesaurus heading and irregular opening preserved with note. Biblical allusions identified; exact historical chapter divisions remain pending.

## T10 — Locus II Questions V–VI complete

PA15-IA1 lower through upper PA17-IA1: five enlarged images read. QV five extracts/five margins, with all twenty Christological names and explanations and Augustine’s three numbered rules. QVI five extracts/five margins. Source’s qualified substance terminology and anomalous non parciens/nequaquam tria clauses retained with notes. Fulgentius De fide I.4 Latin compared for the Augustine-headed extract; Musculus’s abbreviations disclosed. Prosper55 repeated in full.

Current rough position: about 6.7% of numbered body folios translated, about 7.5% of listed scan images including preliminaries. These are position estimates, not an audit-completion or word-weighted percentage. No PDF/DOCX export. Latest remote remains0e53263; subsequent tranche commits are local pending a bulk push after hours, not every checkpoint.

## Tranche T11

Questions VII–VIII translated against enlarged PA17-IA1 through PA20: seven and eight extract headings, seven marginal notes each, and 27 additional poetic lines. The body heading resolves the outline’s uncertain word as *iudicia* (judgments). Victor and THEOPHO. GERMANO. APOST. remain unidentified; poetic attributions and external chapter references are disclosed as unverified. Local checkpoint only; GitHub pushes remain batched after hours.

## Tranche T12

Question IX heading and first five extracts with five margins translated against PA20 and PA20-IA1. Resume before Cyril Thesaurus1.7, whose opening line is at the bottom of PA20-IA1. No partial extract counted as translated. Historical reference checks remain disclosed as open.

## Tranche T13

Completed Question IX with ten further extracts and ten margins, PA20-IA1 bottom through PA22. QIX total:15 extracts15 margins. Raw OCR checked against enlarged scans; missing/corrupt OCR on PA21 replaced from the image. Rufinus commentary4–5 parallel located for the Jerome heading; Ignatius Magnesians8 longer-recension parallel located, with consequential ending difference disclosed. Difficult Cyril and Gregory wording remains explicitly flagged.

## Tranche T14

Question X complete:12 extracts12 margins on PA22-IA1 through PA23-IA1, including the repeated Basil excerpt. Biblical sequence checked against local KJV with source omissions preserved. Basil Epistle43 parallel located in Letter38.4; Augustine Tractate71.2 located. Historical Gregory and Hilary references remain open.

## Tranche T15 — Locus II complete

Question XI complete:9 extract headings9 margins and3 Orphic verse lines, PA23-IA1 lower through PA25. All repetitions and Hermetic supplementary quotations retained. OCR compared with enlarged scans; difficult philosophical and Hermetic wording explicitly flagged. Hermetic fragment parallels XII–XV and XVI–XVIII located; exact Latin intermediary remains unresolved. Corrected the previous Augustine external section locator to71.2. LocusII has11 questions; source comparison complete for the translated locus with disclosed exceptions, not a full external citation audit. Next image PA25-IA1 inspected to confirm LocusIII opening.

Locus II structural validation:11 questions (source label IIII retained),101 extract headings and100 marginal notes; see audit/locus-ii-structure.json. Footnote structure and preserved verse counts pass.

## Tranche T16

LocusIII six-item outline and48-entry Scripture catena complete, PA25-IA1 through upper PA26-IA1. Compared with enlarged scans and local KJV; source-specific wording, shortened passages, reference-only pointers and the Colossians chapter error retained. 4Esdras dormiet and1Reg6 reference remain disclosed.

## Tranche T17

LocusIII QuestionI complete:24 extracts24 margins, PA26-IA1 through PA28-IA1, including repeated Bernard material. Enlarged scans checked against OCR. Lactantius creature/cross and Bernard union/anointing variants disclosed after external comparison. Chrysostom caro verbum factum est is correctly parsed Word made flesh (neuter agreement), not a reversal. Historical sermon attributions remain qualified.

## Tranche T18

LocusIII QuestionII heading and first13 extracts13 margins complete, PA29 through PA30. Three enlarged scans compared with OCR. Irenaeus3.18 parallel shows consequential differences from Musculus iustus/per obedientiam/brachium; these are retained and flagged. Rufinus Commentary16 located for the Jerome heading. Origen Luke homily numeral provisionally28. Next separate Ambrose extract on PA30-IA1 is untranslated.

## Tranche T19

Completed QuestionII: remaining17 extracts15 margins on PA30-IA1–PA31-IA1, giving30 extracts28 margins overall. Three enlarged scans compared with OCR. Prosper sentence64 Latin verified; Gregory Oration38.13 and Augustine Tractate15.6–7 parallels located. Historical attributions and difficult Cyril/Gregory syntax disclosed in notes. QuestionIII remains untranslated.

## Tranche T20

QuestionIII heading and first8 extracts8 margins translated: six Tertullian extracts, Irenaeus, and Origen. Three enlarged scans PA31-IA1–PA32-IA1 compared with OCR. Tertullian parallels located in chapters6,3,16,17–18; source-specific language preserved. PA32 printed23 foliation anomaly recorded. Irenaeus absorpto homine and Origen dimisit are consequential unresolved readings, explicitly disclosed. Next Hilary extract remains untranslated.

## Tranche T21

QuestionIII next12 extracts12 margins complete, from Hilary On the Trinity3 through Epiphanius Heresy7; QIII total now20 extracts20 margins. Four enlarged scans PA32-IA1–PA34 compared with OCR. Hilary3.16,9.4–5,10.22/25 parallels located. Consequential Epiphanius God/not man, circumcision blood, Magi chronology, Anna, and historical heresy numerals retained with explicit notes. Next Ancoratus passage remains untranslated.

## Tranche T22

QuestionIII next10 extracts10 margins complete from Epiphanius Ancoratus through On Ecclesiastical Dogmas2; QIII total30 extracts30 margins. Three enlarged scans PA34–PA35 compared with OCR. Chrysostom John11 located against printed10. Jerome Letter59.2 parallel gives Andrew in Achaia/Greece against Musculus Africa; source retained. Prosper127 exact Latin matches printed Augustine True Innocence117; discrepancy disclosed. Ancoratus syntax and historical attributions remain explicitly open. Next Psalm85 extract untranslated.

## Tranche T23

QuestionIII next8 extracts8 margins complete, Augustine Psalm85 through John Damascene; QIII total38 extracts38 margins. Opening PA35 line and enlarged PA35-IA1/PA36 compared; OCR consulted. Leo Letter28.3 and Damascene Orthodox Faith3.7 located. Gregory On Faith attribution and mountain syntax remain provisional; adaptations of biblical quotations disclosed. Bernard On Consideration5 is next; PA36-IA1 has been inspected but not translated.

## Tranche T24

QuestionIII next6 extracts6 margins complete, Bernard Consideration5 through Cyril Trinity5; QIII total44 extracts44 margins. Three enlarged scans PA36–PA37 compared with OCR. Bernard5.9 Latin parallel confirms item absque against printed non absque. Cyril creature clause, nondum, conversion wording, and final polemical context explicitly flagged. All nine turns of the Book4 dialogue retained. Next Book6 dialogue untranslated. Translation coverage approximately15% by listed scan positions (81 of554 positions reached, last partial), not word-weighted and not overall production completion.

## Tranche T25

QuestionIII next12 extracts12 margins complete, Book6 dialogue through two extracts of Cyril Volume4 Letter8; total56 extracts56 margins. Four enlarged scans PA37–PA38-IA1 compared with OCR. All nine dialogue turns retained. Second letter to Nestorius parallel identified; Right Faith divine-glory parallel exposes additional printed negation, retained with note. Irregular participles and single-mean clause disclosed. Next PA39 IBIDEM untranslated.

## Tranche T26 — 2026-12-09

QuestionIII next9 extracts8 margins complete, PA39 Letter10 through Council of Ephesus and Toledo pointer on PA40; total65 extracts64 margins. Three enlarged scans and OCR compared. Corrected anticipated Letter8 resume heading to actual Letter10. Third letter to Nestorius and first five anathemas located; full printed selection preserved. Letter29 identification and Justin attribution remain open; repeated council text retains substantia rather than silently replacing it with hypostasis. Next Ignatius Letter2 untranslated. Last bulk GitHub push was through20b23b0 on2026-12-08; retain subsequent local tranches for next batch.

## Tranche T27 — 2026-12-09

Completed QuestionIII with7 further extracts7 margins and three closing council pointers (72 extracts71 margins total), and began QuestionIIII with6 extracts6 margins. PA40 lower through PA41 compared with enlarged scans. Augustine Tractate26 confirmed against the parallel; corrected preliminary reading36 before insertion. Tractate40.6 and Athenagoras Plea10 located. Preserved and explicitly flagged the consequential printed sine carnis acceptione in QuestionIIII; external Latin collation remains pending. Next PA41-IA1 top Augustine extract. Local checkpoint only; retain bulk-push policy.

## Tranche T28 — 2026-12-09

QuestionIIII completed with15 additional extracts15 margins (21/21 total), PA41-IA1 through PA42-IA1 upper. Three enlarged scans compared; damaged OCR on PA42 bypassed by direct reading. Gregory excerpts located in Letter101 to Cledonius; Damascene parallels in Orthodox Faith3.6–7. Prior conception-note comparison advanced: Lombard Sentences3 d2 section3 reads priusquam and suae carnis acceptione, unlike the Musculus printing; variants disclosed without silent correction. Maxentius propter veritatem and Damascene inassumptibile also preserved and flagged. Next QuestionV heading untranslated. Local tranche only; batch pushes unchanged.

## Tranche T29 — 2026-12-09

QuestionV first12 extracts12 margins complete, PA42-IA1 heading through Bernard Annunciation Sermon3 on PA43-IA1. Three enlarged scans compared; OCR on PA43 and verso severely incomplete, so direct visual reading governed. Hilary Trinity9.3, Chrysostom First Timothy Homily7, Augustine Psalm85 opening and Confessions10.42.67 located; anonymous Augustine conception sequence also located in Lombard. Psalm134 English parallel is abridged and not full external verification. Cyril heading confirmed chapter27; Bernard numeral3 confirmed by crop. Next Fulgentius To King Thrasamund1 untranslated. Local commits retained for later bulk push.

## Tranche T30 — 2026-12-09

Completed QuestionV with both Fulgentius extracts (14 extracts14 margins total) and began QuestionVI with Augustine and John of Damascus (2 extracts2 margins), PA43-IA1 bottom through PA44-IA1 upper. Enlarged scans compared throughout. Fulgentius Thrasamund1.15 and To Donatus16–17 located in Latin; significant wording variants retained and disclosed. Adoration passages located in Lombard3 d9 and Damascene Orthodox Faith3.8; begotten-hypostasis wording has a Latin parallel, not silently replaced by the different English interpretation. Next Cyril Against Julian6 remains untranslated. Mechanical checks are not a whole-volume fidelity certification. Local commits only, awaiting a later bulk push.

## Tranche T31 — 2026-12-09

LocusIII completed, with the final10 QuestionVI extracts and10 margins (QuestionVI12/12 total). PA44-IA1 through PA45-IA1 compared against enlarged scans and OCR. Retained both nested Athanasius quotations; historical attribution unresolved. Right Faith18 located in Greek transcription; uncertain Against Julian negative construction and On Adoration26 caput/head reading explicitly flagged. KJV boundaries checked for Matthew14:33 and John4:22. LocusIII structural count:6 questions,173 extracts,170 margins;48 catena entries and6 outline items. Next LocusIIII heading on PA46 visually confirmed, not yet translated. Rough source-image coverage about18%; this is not a word-weighted or finished-production percentage. Local commit; bulk-push policy unchanged.

## Tranche T32 — 2026-12-09

LocusIIII title,4 outline items and entire Scripture catena complete (42 printed reference labels plus1 unlabelled Jeremiah11:19 quotation), PA46–PA47 upper. Enlarged images compared; raw OCR severely incomplete. Canonical quotations compared with local KJV; meaningful Vulgate differences retained and annotated. Printed Psalm19/65, Isaiah45 and Matthew13 reference anomalies disclosed. Wisdom2, Jeremiah11:19 and Daniel9:26 Vulgate parallels checked. Next QuestionI heading untranslated.

## Tranche T33 — 2026-12-09

LocusIIII QuestionI heading and first7 extracts7 margins complete through Hilary Psalm53 second extract. PA47 and PA47-IA1 enlarged scans compared directly. Tertullian Flesh5 Latin and Irenaeus Heresies3.18.3/6–7 parallels located; printed repetitions and significant variants disclosed. Origen final man clause and Hilary incongruentium remain flagged. Next Hilary Unity passage at PA47-IA1 bottom untranslated.

## Tranche T34 — 2026-12-09

QuestionI next7 extracts6 margins complete, Hilary Unity through Trinity10 Anne dividit Christum; QI14 extracts13 margins total. PA48 and PA48-IA1 enlarged scans compared with deficient OCR; opening carried from PA47-IA1. Latin parallels located in Trinity9.7,3.10–11/15,5.18,6.52,10.63–65. Consequential redimeret/retineret, aram/arcam, confunduntur/confundimur, ex nobis/ex vobis differences retained and disclosed. Next Unus quoque extract untranslated. Local checkpoint; GitHub remains batched.

## Tranche T35 — 2026-12-09

QuestionI next4 extracts4 margins complete: Hilary Trinity10 Unus quoque and first3 Epiphanius extracts, PA48-IA1 lower through PA49-IA1 upper; QI18 extracts17 margins total. Enlarged PA49 and PA49-IA1 compared with deficient OCR; opening read on PA48-IA1. Hilary10.65–67 and Greek Panarion24.9/69.24/69.42 parallels located. Biblical excerpt boundaries checked against local KJV; Musculus variants retained. Epiphanius prius clause remains explicitly unresolved. Next Deus meus extract untranslated. Prepare one bulk push of accumulated local checkpoints after checks, rather than individual tranche pushes.

## Tranche T36 — 2026-12-09

QuestionI next6 extracts6 margins complete, Epiphanius Heresy69 Deus meus through Heresy77 Si enim non Deus; QI24 extracts23 margins total. Enlarged PA49-IA1 and PA50 compared directly with deficient OCR. Greek Panarion69.64 and77 parallels located; KJV quotation boundaries checked. Compressed spiritual-union syntax, created-angels comparison and final corruption clause remain disclosed for Latin collation. Next Nihil enim extract untranslated. Last confirmed bulk push:00b2383 on2026-12-09; hold subsequent local tranches for next batch.

## Tranche T37 — 2026-12-09

QuestionI next4 extracts4 margins complete: Epiphanius77 Nihil enim, Heresy80, and first2 Ancoratus extracts; QI28 extracts27 margins total. PA50 lower, PA50-IA1 and PA51 enlarged scans compared with raw OCR. Panarion77.32–33 Greek confirms feminine suffering clause and justification wording. Diagnostic crop corrected preliminary flevit reading and restored printed rhetorical question before insertion. KJV excerpt boundaries checked; Heresy80 organum syntax and exact Ancoratus sections remain disclosed. Next An non est homo untranslated. Local checkpoint; last bulk push remains00b2383.

## Tranche T38 — 2026-12-09

QuestionI next3 extracts3 margins complete: two further Ancoratus excerpts and first Jerome/Rufinus Creed passage; QI31 extracts30 margins total. PA51 lower and PA51-IA1 enlarged scans compared with OCR. Hebrews5:1 and1Peter/1Corinthians quotation boundaries checked. Jerome heading retained but Rufinus Creed17 parallel identified and attribution caveat added. Ancoratus sustinente and unam constructions explicitly open. Next Sed dicit aliquis extract untranslated. Local checkpoint only; last bulk push00b2383.

## Tranche T39 — 2026-12-09

QuestionI next7 extracts7 margins complete, Rufinus Sed dicit through Ambrose Incarnation6; QI38 extracts37 margins total. PA52 and PA52-IA1 upper enlarged scans compared with deficient OCR; opening on PA51-IA1 retained. Rufinus21, Lombard3 d15 c1 and Ambrose Faith2.11.90–91/Incarnation5.44/6.54 located. Hedibia120.8 parallel located but rough English version is not Latin verification. Historical headings and quotation differences retained; Explanation of Faith authorship/syntax open. Next Unde illud untranslated. Local checkpoint; last bulk push00b2383.

## Tranche T40 — 2026-12-09

QuestionI next6 extracts6 margins complete, Ambrose Unde illud through Augustine Psalm70; QI44 extracts43 margins total. PA52-IA1 and PA53 upper scans compared with deficient OCR. Ambrose Faith2.7.58/2.9.77 and Incarnation5.36–37; Augustine Letter238.2.17 and Psalm70.2.10 located. Printed permixtione against parallel permansione retained and flagged; Homily35 located in supplementary Sermones315.2, attribution unresolved. Psalm70 excerpt boundaries and in te variant recorded. Next Absit untranslated. Local checkpoint; last bulk push00b2383.

## Tranche T41 — 2026-12-09

QuestionI next4 extracts4 margins complete, Augustine Absit, Psalm129, Psalm130 and Psalm148; QI48 extracts47 margins total. PA53 and PA53-IA1 scans compared with fragmentary OCR. Lombard3 d21 c1–2 and Augustine Psalm130.10–11/148.8 located; KJV checked. Absit historical attribution flagged against Contra Felicianum/Vigilius attribution in critical apparatus. Psalm129 reference discrepancy open. Psalm130 shortened garment sentence minimally supplemented in brackets; missing parallel premise not imported. Printed induit preserved. Next Firmissime tene untranslated. Local checkpoint; last bulk push00b2383.

## Tranche T42 — 2026-12-09

Next8 extracts8 margins translated, Augustine/Fulgentius Faith13 through Leo Flavian first extract. QI56/55 total. PA53-IA1 and PA54 compared directly with scans and raw OCR; Leo immortalitas checked in enlarged crop. Fulgentius Faith13/Thrasamund3.2/3.6, Bernard Various57.2, Proclus Armenian fragmentI and Leo28.3 parallels located. Maxentius exact location and full first Proclus opening remain open. Bernard missing agnus and Leo immortalitas retained and disclosed; no silent source correction. Next Propter hanc untranslated. Local checkpoint; last bulk push00b2383.

## Tranche T43 — 2026-12-09

Next5 extracts5 margins translated: second Leo Flavian; Cyril Incarnation27 twice and28; Council of Ephesus including Plura ibidem. QI61/60 total. PA54 bottom, PA54-IA1 and PA55 upper compared with scans; raw OCR consulted. Leo28.5, Cyril Scholia33–35 (English36–37), Cyril letter to Nestorius read at Ephesus SessionI located. Hebrews2:9 KJV checked. Compressed Cyril syntax and truncated final clause disclosed with marked minimal supplements; source quotation boundaries retained. Next Ignatius Letter2 untranslated. Local checkpoint; last bulk push00b2383.

## Tranche T44 — 2026-12-09

Next7 extracts7 margins translated: three Ignatius extracts; Cyril Trinity1,4 twice,5. QI68/67 total. PA55 scan compared with deficient OCR; enlarged crops confirm Ignatius tactus/radiis and Cyril creaturaque et creaturae pars. Ignatius longer Trallians9–10/Polycarp3 parallels located; recension caveat recorded. Cyril exact edition locations unresolved; final Book4 affirmative creature clause contradicts context and remains explicitly flagged without silent emendation. John4:6/20:28 and Romans8:32 checked. Next Laboravit untranslated. Local checkpoint; last bulk push00b2383.

## Tranche T45 — 2026-12-09

Next3 extracts3 margins translated: Cyril Trinity5 Laboravit and Dicam; Trinity6 dialogue with all9 speaker turns (Cyril5/Hermes4). QI71/70 total. PA55-IA1 scan/OCR compared. KJV checked for Isaiah40:29/50:7–8, Acts17:28 and Hebrews12:2. Exact independent Trinity locations remain unresolved. Dicam speaker context and gratiam habere provisional; final dialogue turn syntactically unfinished, marked by editorial ellipsis without dropping printed clauses. Next Right Faith Si autem untranslated. Local checkpoint; last bulk push00b2383.

## Tranche T46 — 2026-12-09

Next6 extracts6 margins translated: Cyril Right Faith two selections and To the Queens first4. QI77/76 total. PA55-IA1 bottom, PA56 and PA56-IA1 upper compared with scans; PA56 fragmentary OCR consulted. Biblical quotation/allusions checked against KJV. Exact Cyril sections and Athanasius attribution within second extract remain unverified and disclosed. Next Redempti untranslated. Source-image coverage at checkpoint:119 earlier images passed plus part of PA56-IA1 (image120/554),434 later images remain. Approximately21.5 percent coverage, not word-weighted completion or final production status; duplicates/blanks remain in denominator. Local checkpoint; last bulk push00b2383.

## Tranche T47 — 2026-12-09

Next6 extracts6 margins translated: Cyril To the Queens Redempti through Book2 Inconvertibilis. QI83/82 total. PA56-IA1 full enlarged scan compared; raw OCR consulted. Galatians3:13–14 and Hebrews13:12 checked against local KJV; Adam and self-emptying allusions distinguished from quotations. Printed resuscitandi construction and missing participes verbal connection explicitly disclosed with minimal bracketed supplements. Exact independent Cyril sections remain unresolved. Next PA57 Non factus esset untranslated. Local checkpoint; last bulk push00b2383.

## Tranche T48 — 2026-12-09

Next5 extracts5 margins translated: two further To the Queens Book2 extracts and three Volume4 Letter1 extracts. QI88/87 total. PA57 enlarged scan compared against fragmentary raw OCR. Romans6:3;Hebrews12:2;1Corinthians2:8 checked against local KJV. Historical letter numbering retained; exact independent Cyril locations remain unverified after targeted searches. Next PA57-IA1 Confitemur autem untranslated. At checkpoint121 of554 source images passed;433 images remain including the next image (approximately21.8 percent source-sequence coverage; blanks/duplicates included). Whole-volume review and final exports remain incomplete. Local checkpoint; last bulk push00b2383.

## Tranche T49 — 2026-12-09

Next5 extracts5 margins translated: Letter10 twice; Homily1 twice; Homily8 across page break. QI93/92 total. PA57-IA1 and PA58 upper enlarged scans/OCR compared. Third Letter to Nestorius and anathema12 parallels located; historical numbering retained. KJV quotation boundaries checked; soul/life wording and margin negation recorded. Homily locations unresolved. Next Declaration11 untranslated. Local checkpoint; last bulk push00b2383.

## Tranche T50 — 2026-12-09

Next6 extracts6 margins translated: Declaration11; Apology; Athanasius quotation; To Enoplius twice; Incarnation7. QI99/98 total. PA58 and PA58-IA1 enlarged scans/OCR compared. Athanasius Against Arians3.32 parallel located; Cyril placement unresolved. 1Pet4:1 and firstfruits/firstborn allusions checked. Declaration grammatical break; Enoplius name and margin a parte; Incarnation exitu reading disclosed. Next repeated Homily8 untranslated. Local checkpoint; last bulk push00b2383.

## Tranche T51 — 2026-12-09

Final7 extracts7 margins translated: Homily8; Creed; Trinity5 and3; Right Faith; Declaration3; Apology. QuestionI complete106 extracts105 margins. PA58-IA1 bottom PA59 and PA59-IA1 scans/OCR compared. Right Faith to Theodosius21 Greek digital parallel located with OCR-source limitation disclosed. Isaiah50:6 variants retained; Trinity3 parenthesis and unpaired Apology sicut flagged. Next QuestionII heading and Origen untranslated. Local checkpoint; last bulk push00b2383.

## Tranche T52 — 2026-12-09

QuestionII heading and first8 extracts8 margins translated through Ambrose Cross Sermon55. PA59-IA1 bottom PA60 and PA60-IA1 upper scans/OCR compared; enlarged crop confirms Origen lavacrum. Lactantius4.26 parallel located against printed25; Maximus transmitted homily parallel located for Ambrose55 but definitive attribution open. Basil negative swallowing clause and historical Origen/Ambrose references disclosed as unresolved. KJV John3:14 checked. Next Cyril On John8.17 untranslated. Last bulk push00b2383; accumulated commits ready for bulk push.

## Tranche T53 — 2026-12-09

Next5 extracts5 margins translated: Cyril John8.17 twice including fifteen figures; Bernard Epiphany1; Knights11; Sentences Triplici. QII13/13 total. PA60-IA1 and PA61 enlarged scan/OCR compared; biblical narratives checked. Bernard Epiphany1 and Knights11.22 Latin parallels located; Musculus added filium and shortened Knights sentence retained and disclosed. Cyril exact location and Bernard Sentences section remain open. Next Sedebas untranslated. Bulk push2481683 confirmed before this tranche;17 accumulated commits reached GitHub.

## Tranche T54 — 2026-12-09

Completed QuestionII with3 extracts3 margins (16/16 total); translated QuestionIII heading and first4 extracts4 margins. PA61 bottom and PA61-IA1 enlarged scans/OCR compared. Enlarged crop confirms Ambrose iustitiam/in eo/iustus versus independent Faith2.7.53–54 tristitia/meo/tristis and next Musculus page. Consequential printed corruption retained and explicitly flagged. Bernard22 and Jerome32 headings checked; exact historical loci remain open. All doxology and biblical pointers retained. Next PA62 Mea est tristitia untranslated. Last verified bulk push2481683; T53–T54 remain local for next batch.

## Tranche T55 — 2026-12-09

Next6 extracts6 margins translated: Ambrose Faith2 three selections; Cross55 twice; Cross56. QIII10/10 total. PA62 and PA62-IA1 enlarged scans/OCR compared. Faith2.7.53–55 and2.11.92–96 parallels located; historical chapter numbers and all shortened boundaries retained. Ne desperes confirmed against faulty online English. Maximus transmitted Latin parallel located for Cross56; historical Ambrose heading retained. Ulysses fable translated without abridgment. Next Augustine Meditations7 untranslated. Last verified bulk push2481683; newer tranches local.

## Tranche T56 — 2026-12-09

Next5 extracts5 margins translated: Meditations7; Seasons114 and112; Questions55; return to Meditations7. QIII15/15 total. PA62-IA1 lower and PA63 enlarged scans/OCR compared. Meditations7 and supposititious Sermons153.1/156.1 parallels located; historical headings retained. Redemptae mercedis provisional; aculeum/clara variants preserved; March25 inclusive date explained without endorsing chronology. Next Bernard Mirabilis untranslated. Last verified bulk push2481683; newer tranches local.

## Tranche T57 — 2026-12-09

Final11 extracts10 margins translated; QuestionIII complete26/25. PA63 bottom PA63-IA1 and PA64 scans/OCR compared; enlarged crop confirms malformed clavum. Bernard Holy Week10 and Song61.4 parallels located; historical Lord’s Supper heading retained. Alteri/aliter and indeficiens/deficiente differences preserved; nail emendation bracketed. KJV quotations checked. Remaining historical loci and Augustine videntes subject disclosed. Next QuestionIIII heading untranslated. Last verified bulk push2481683; accumulated newer work ready for batch push.

### Source-sequence coverage at T57

The resume point lies at the bottom of PA64 (image135 of554):134 earlier images passed and part of135 translated;419 later images remain, plus the untranslated heading on the current image. Approximately24.2 percent source-sequence coverage, not word-weighted translation completion. The denominator includes blanks and duplicate/displaced scans; physical completeness, whole-volume review and finished PDF/DOCX remain outstanding.

### Bulk push verification after T57

GitHub origin/master verified at07c5a4cb69ae84cdd1d1e73adb08bbc0cfb8c7c7 after pushing five accumulated translation commits from2481683. Resume remains QuestionIIII heading on PA64. This verification update is included in the same bulk synchronization.

## Tranche T58 — 2026-12-09

QuestionIIII complete:8 extracts8 margins, seven Greek quotations and all accompanying Latin renderings separately translated; final17-line Latin collection retained. PA64 heading PA64-IA1 and PA65 scans/OCR compared; Greek Judaea/veil crop examined. Lactantius4.13/18/19 parallels located; printed19 versus18 retained. Greek/Latin God/him and tense differences retained; final Latin moralibus/factum and incomplete suscepto flagged. Greek resurrection construction provisional; Augustine historical reference uncollated. Next PA65-IA1 heading remains untranslated. Local tranche commit; prior remote3dd97d2.

## Tranche T59 — 2026-12-09

LocusV heading and3-item outline plus complete38-entry Scripture catena translated. PA65-IA1 and PA66 scans/OCR compared. All quotations checked against local KJV; printed Psalm/Matthew/1Peter labels retained with mappings; God/angels sepulchre/rest and exalted/raised variants disclosed. All5 reference-only pointers retained. Next QuestionI heading and Hilary Trinity10 untranslated. Local checkpoint; bulk push remains3dd97d2.

## Tranche T60 — 2026-12-09

LocusV QuestionI complete9 extracts9 margins. PA66 bottom and PA66-IA1 enlarged scans/OCR compared; crop confirms visible God reading. Hilary10.54 and Rufinus Creed29/31 parallels located. Hilary missing copula bracketed; visible/invisible variant disclosed without silent correction. Augustine John102 reference located; full Latin and other historical citations remain open. Next QuestionII on PA67 untranslated. Local checkpoint; latest bulk push3dd97d2.

## Tranche T61 — 2026-12-09

QuestionII complete4 extracts4 margins; QuestionIII heading and first2 extracts2 margins translated. PA67 scan/OCR compared; vivam crop confirms reading. Psalm120.6 and Against Faustus16 parallels located; Psalm101 passage located but exact subsection open. Spirit and Letter27 and supposititious Sermon164.3 parallels located. Romans10:9 order/deity wording and Deus/Dominus variant retained. Next PA67-IA1 De nostro remains untranslated. Local checkpoint; prior bulk push3dd97d2.

## Tranche T62 — 2026-12-09

Final4 extracts4 margins complete LocusV QuestionIII6/6 and LocusV. LocusVI heading and5 outline items translated. PA67-IA1 scan/OCR compared. City of God15.18 parallel located; Bernard ascension passage located; remaining sermon numbering and appendit nuance disclosed. John3:13/19:36 and Eph4:10 checked. Next PA68 Scripture catena untranslated. All142 preceding source identifiers now passed (25.6 percent of554;412 remain); this is sequence coverage including blanks/duplicates rather than word-weighted or production completion.

## Tranche T63 — 2026-12-09

LocusVI complete54-entry Scripture catena translated, including3 reference-only entries and all separated Romans8 clauses. PA68 and PA68-IA1 scans/OCR compared; enlarged middle-page crops examined. KJV and Latin apocryphal parallels checked. Printed historical chapter/name variants retained; Ecclesiasticus super me reading provisional and Ezekiel in vobis discrepancy disclosed. Next QuestionI heading/Epiphanius untranslated. Local checkpoint; last verified remote3dd97d2.

## Tranche T64 — 2026-12-09

LocusVI QuestionI complete8 extracts8 margins; QuestionII heading and first3 extracts3 margins translated. PA68-IA1 lower through PA69-IA1 compared to scans/OCR. Epiphanius comprehensibilis, incomplete Orosius conditional, incomplete Cyril margin and non est filius preserved and flagged. Gregory41.9; Augustine Trinity2.6.11; Fulgentius Faith11.52; Tertullian Veiling1.11 located. Cyril clerical extract located in pseudo-Cyprian PL4,867–868; heading preserved. Gregory Latin difficulties and remaining historical citations disclosed. Next PA70 Ambrose remains untranslated.

## Tranche T65 — 2026-12-09

Next8 extracts8 margins of QuestionII translated; cumulative11/11. PA70 scan/OCR compared and Ambrose variant/tractate number enlarged. Ambrose1.5.72; John32.5;John74 argument;Trinity15.26.46;Faustus15.4 parallels located. Ambrose solus/solis and ubique/unicuique variants preserved. Questions93 attribution/traditione sense and miracles exact paragraph remain open. Next Cyril Book2 Chapter2 at PA70 bottom untranslated.

### Source coverage and bulk synchronization after T65

At PA70 bottom:146 preceding identifiers passed and most of identifier147 translated, out of554 (26.4 percent conservative source-sequence coverage).407 later identifiers remain, plus the current Cyril extract. This includes blank/duplicate/displaced images; not word-weighted completion. Physical mapping, whole-volume checks and final PDF/DOCX remain outstanding. Origin/master verified at496982c050054c01daa8993dd121f7cf01411cc0 after one bulk push of eight translation commits. Resume Cyril On John2.2 at PA70 bottom.

## Tranche T66 — 2026-12-09

QuestionII complete13/13 with two Cyril extracts. QuestionIII heading and first3 Basil extracts3 margins translated through PA71. Scans/OCR compared; base and enlarged captures confirm a textual discontinuity at PA70-IA1/PA71: Et quem- (catchword admodum) does not join PA71 nibus de seipso. Missing wording not invented; flagged in master and physical audit. Basil Faith opening and Holy Spirit15.36 parallels located; other exact loci and doctrinae consummatio remain open. Next Cyprian Letters4.7 PA71-IA1. Local checkpoint; latest bulk remote8cca9b4.

## Tranche T67 — 2026-12-09

QuestionIII next8 extracts8 margins translated; cumulative11/11. PA71-IA1 and PA72 scans/OCR compared. Cyprian Magnus14;Ambrosiaster Romans8:26;Ambrose Spirit1;uncertain Augustinian Meditations;Simplicianus2.1.1;Manipulus Spiritus Bernard74;Fulgentius Monimus1 parallels located. Enlarged Augustine crop confirms utique rather than independent ubique. Stuporem/pavorem and linteis/lineis variants retained; other reference uncertainties disclosed. Next Cyril Trinity7 PA72 lower untranslated. Basil gap remains open.

## Tranche T68 — 2026-12-09

QuestionIII final4/4 complete15/15; QuestionIIII heading and complete5/5 translated through PA73. Scans/OCR compared. Augustine EpistleJohn3.13;Trinity2.6.11;Tertullian Flesh3.8–9;Gregory Gospel30.4 parallels located. Enlarged crop confirms prima; fruit emendation bracketed. Cyril final syntax and TrueLife reflexive flagged; historical Chrysostom and chapter concordances partly open. Next QuestionV heading on PA73 remains untranslated. Local commits held for next bulk push.

### Coverage at T68

152 preceding identifiers passed and part of PA73 translated, out of554 (27.4 percent source-sequence coverage).401 later identifiers remain plus QuestionV on the current image. This is not word-weighted completion, and the flagged Basil gap prevents treating the passed range as physically complete. Three new local tranche commits are being held for the next bulk synchronization; last verified remote8cca9b4.

## T69 — 2026-12-09

Completed LocusVI QuestionV: all3 extracts and3 margins, scan-compared on PA73/PA73-IA1. Translated all5 LocusVII outline items on PA74. Located Augustine To Simplicianus2.1.5 and Gregory Oration31.29; preserved and disclosed unusual communeratur/comminatur/reges readings and printed Acts12 citation (Acts17:27 intended). Resume at PA74 Creation Scripture catena. Earlier Basil page gap remains unresolved. Source-sequence coverage:154 earlier identifiers plus part of PA74 (image155) out of554; about27.8%, not a word-weighted completion figure.399 later identifiers plus the rest of PA74 remain. Prior saved progress through e9fe4da was pushed and remote verified at the editor’s request.

## T70–T71 — 2026-12-09

Completed Creation Scripture catena:30 entries including3 reference-only pointers. Compared PA74 and PA74-IA1 scans with OCR and identified biblical passages; printed Esdras/Psalm reference anomalies and Latin variants retained with notes. Translated QuestionI heading and first7 extracts7 margins through Augustine FreeChoice3.22 on PA75. Origen1.1 and Jerome Isaiah40 parallels located; Augustine Trinity15.4.6 compared; printed Book25 preserved with note. Ambrosiaster exact collation remains open. Resume at Augustine TrueReligion28 on PA75 lower. Current coverage:156 earlier source identifiers plus part of PA75 (image157) out of554, about28.2% of source sequence;397 later identifiers plus the remainder of PA75. Not a word-weighted completion figure. T69 push a6dce43 verified; T70–T71 held locally for bulk push.

## T72 — 2026-12-09

Completed QuestionI final5 extracts/margins (total12/12) and all4 QuestionII extracts/margins. Scans/OCR PA75–PA76 compared. TrueReligion29.52 and Questions28 independently compared; Wonders1.1 parallel reveals intrusive all-creatures-have-matter clause and visible-only reading in Musculus, both retained and disclosed. Letter137 parallel located; OnJohn maxim also in Manipulus; Luther exact disputation and Chrysostom independent collation remain open. Resume QuestionIII heading on PA76 lower. Coverage:158 earlier identifiers plus part of image159 out of554, about28.5% of source sequence;395 later identifiers plus remainder of PA76. Not word-weighted completion. T70–T72 remain local for bulk push.

## T73 — 2026-12-09

Completed QuestionIII with8 extracts and8 marginal notes, including all repeated Chrysostom arguments and qualifications concerning sun/farmer cooperation. Compared PA76–PA77 enlarged scans with OCR. Wonders1.1 sixth/seventh-day discrepancy disclosed while retaining printed seventh; Augustine John2.10 independently compared. Chrysostom exact external collation remains open. Resume QuestionIIII heading and Chrysostom Genesis9 on PA77 lower. Coverage:160 earlier identifiers plus part of image161 out of554, about28.9% of source sequence;393 later identifiers plus remainder of PA77. Not word-weighted completion. T70–T73 remain local for bulk push.

## T74 — 2026-12-10

Completed QuestionIIII:8 extracts and8 marginal notes. PA77–PA78 scans/OCR compared, including Ambrose’s entire extended animal/plant argument across the page boundary. Ambrose Book3 parallels located and Augustine FreeChoice3.13.38 identified; Enchiridion10–11 comparison records printed bonum ordinatum against bene ordinatum. All historical natural-history claims preserved; exact Chrysostom collation remains open. Resume QuestionV heading and Chrysostom Genesis8 on PA78 lower. Coverage:162 earlier identifiers plus part of image163 out of554, about29.2% of source sequence;391 later identifiers plus remainder of PA78. Not word-weighted completion. T70–T74 pushed in bulk through c86a7bb; remote master verified on 2026-12-10.

## T75 — 2026-12-10

Completed LocusVII QuestionV:13 extracts and13 margins, preserving Gregory’s extensive fish/bird/bee/spider descriptions and Bernard/Anselm closing extracts. Began LocusVIII with all6 outline items. Scans/OCR PA78–PA80 compared; PA79 enlarged Greek crop confirms nous twice and Hinc variant. Ambrose herbal passage independently compared in Hexaemeron3.8; letters and Gregory28.24–25 parallels located. Chrysostom awkward syntax and Anselm attribution remain disclosed. Resume Angels Scripture catena on PA80 lower. Coverage:166 earlier identifiers plus part of image167 out of554, about30.0% of source sequence;387 later identifiers plus remainder of PA80. Not word-weighted completion. T75 local for next bulk push; previous batch through T74 was pushed.

## T76 — 2026-12-10

Completed Angels Scripture catena:35 labelled entries,3 reference-only pointers,4 quotation blocks under Daniel10. PA80/PA80-IA1 scans/OCR compared. KJV comparison preserves source variants, printed Job23 and misplaced Daniel6 quotation under Daniel10, and Isaiah63:9 non. Baruch6:6 and 2Macc11:8 Latin located; precise Tobit verse mapping remains open. Resume QuestionI heading and Origen Periarchon1.1 on PA80-IA1 lower. Coverage:167 earlier identifiers plus part of image168 out of554, about30.1% of source sequence;386 later identifiers plus remainder of PA80-IA1. Not word-weighted completion. T75–T76 saved locally for next bulk push.

## T77–T78 — 2026-12-10

Translated first16 QuestionI extracts and16 marginal notes through PA82, including both versions of Basil’s cautery/angelic-nature passage. Scans/OCR PA80-IA1–PA82 compared. Origen preface, Hilary5, Lactantius2.17 and Basil Spirit16 parallels located; Epiphanius Weights catalogue compared in outline with independent translation. Historical Psalm homily numbering, Basil Eunomius, Panarion subdivisions and Chrysostom exact collation remain open. Resume PA82-IA1 Chrysostom Hebrews1 Homily3. Coverage:171 earlier identifiers out of554 (through PA82), about30.9% of source sequence;383 identifiers remain. Not word-weighted completion. T75–T78 remain local for next bulk push.

### T79 — 2026-12-10

Completed LocusVIII QuestionI with eleven further extracts and eleven marginal notes (27/27 total), PA82-IA1 through upper PA83. Both enlarged scans compared against OCR. Chrysostom Hebrews3 and Athenagoras Plea10 independently located; Orosius parallel compared. Printed Psalm13, praesentiae/sive stabilitatem, and Gregory ut nos retained with uncertainty notes. QuestionII begins lower PA83 and remains untranslated. No full-volume or final-format completion claim.

### T80 — 2026-12-10

Completed QuestionII, four Tertullian extracts and four margins, PA83 lower–PA83-IA1 end, against enlarged scans/OCR. Flesh of Christ3 and6 located independently. Consequential substantiae reading retained against the independent English parallel; Resurrection exact chapter collation open. Resume PA84 top QuestionIII.

### T81–T82 — 2026-12-10

Completed LocusVIII QuestionIII (18 extracts/18 margins), PA84–PA85-IA1 top, and QuestionIIII (8/8), PA85-IA1–PA86. Enlarged scans compared against raw OCR. Hilary Matthew18 and Athenagoras Plea24 located; Origen Matthew13.27–28 parallel consulted. Origen Luke final vacabimus and affirmative Revelation allusion, historical homily numbering, Cyprian title, pseudo-Augustinian attributions and Bernard wall construction disclosed. No invented repair. Resume PA86 lower QuestionV.

### T83 — 2026-12-10

Completed LocusVIII QuestionsV–VI, PA86 lower–PA86-IA1 end: six/six and two/two extracts/margins. Repeated Bernard passages fully retained. Enlarged scans/OCR compared; heading crop confirms Gregory Book2. Basil lachrymosum and Gregory distincti retained and flagged. This completes the Angels locus, with 65 extracts and 65 marginal notes across its six questions. Resume PA87 De anima.

### T84–T85 — 2026-12-10

Began LocusIX On the Soul: complete seven-item outline and seven-entry Scripture catena; QuestionI complete10 extracts10 margins through PA88 upper; QuestionII first9/9 through PA88-IA1 Chapter15. PA87–PA88-IA1 enlarged scans/OCR compared. KJV catena comparison complete; printed Genesis3 for2:7 retained. De spiritu et anima identified as pseudo-Augustinian using BnF/BL records. Gregory Dialogues4.3 located. Consequential discovery: headed Jerome Letter32 passage quotes Rufinus in Jerome Apology2.8; note discloses speaker. Lactantius passage located in Workmanship19; printed Reward7.26 and corrupt servantur/servandarum retained and flagged. Resume Chapter16 at foot PA88-IA1.

### T86 — 2026-12-10

Six further QuestionII extracts and margins, PA88-IA1 Chapter16 through PA89 Letter157 (15/15 so far). Scans/OCR compared; Augustine Soul and Its Origin Books1/4 independently compared. Chapter19 source announces four prohibitions but omits the first; omission explicitly disclosed, not silently filled. Chapter4.6 historical division and Letter157 correspondence open. Resume PA89 Questions Old/New Testament23.

### T87–T89 — 2026-12-10

Completed QuestionII with Questions23 (Ambrosiaster under Augustine heading) and entire Luther supplement: five argument/reply pairs and one marginal note, retaining subsidiary objection and repetitions. PA89–PA91 scans/OCR compared. WA39/II parallel identifies Hegemon disputation3July1545 against printed1546; repaired fac nostrum using facere nostrum; retained suos against nos; disclosed omitted bodily-propagation sentence explaining awkward inference. Questions23 Exodus formed/unformed distinction retained. Began QuestionIII with four extracts/four margins on PA91-IA1; enlarged scan/OCR compared; Tertullian Resurrection7 located. Exact Basil and pseudo-Augustinian chapter collation and Augustine circumcision reference remain open. Resume PA92 top Bernard. Coverage:190 of554 source identifiers preceding resume, about34.3% of source sequence; 364 identifiers remain. This is not word-weighted completion or final verification. T75–T89 local for next bulk push.

### T90–T92 — 2026-12-10

Completed QuestionIII with Bernard81 (5/5 total); QuestionIIII seven extracts/seven margins including all five Virgil verse lines; QuestionV three/three; began QuestionVI first five/five through second Tertullian extract. PA92–PA93-IA1 enlarged scans compared with OCR; damaged OCR supplemented from scans. Augustine Origin passages located in Letter166.2.4–5, distinct from four-book SoulOrigin. JeromeII8 variants retained; City14.3 source nouissimas/iustitiam versus notissimas/tristitiam disclosed. Ambrose impoenitentiam and defective visibile eius retained and flagged. DSA affirmative sit divisa conflicts with wholeness claims; no unprinted negation supplied. IrenaeusII33.4 mapped;Cyprian prologue attribution unestablished. Resume PA93-IA1 lower Videamus nunc. Coverage193 earlier identifiers plus part of194 of554, about34.9% of source sequence;360 later identifiers plus remainder ofPA93-IA1. Not word-weighted or final completion. Local tranche commits await bulk push.

### T93–T94 — 2026-12-10

Completed LocusIX: QuestionVI final11 extracts/margins (16/16 total), and QuestionVII4/4. Compared enlarged scans PA93-IA1–PA95 against OCR. Tertullian Resurrection8/18/40/46 Latin consulted; alligi/eligi discrepancy, garbled alii radices, and altered anima delinquentiae clause disclosed. Repeated Augustine City14.15 negative non retained and flagged. JeromeII10 and SallustCatiline1.2 located. ChrysostomMatthew28.3 corresponds to printed29; Luke12:20 today and rich-man inference retained with notes. DSA and Bernard historical chapter/sermon details remain open. LocusIX total61 patristic extracts61 margins plus Luther5 argument/reply pairs1 margin, outline7 Scripture7. Resume LocusX heading PA95 middle. Coverage196 earlier identifiers plus part of197 out of554, about35.4% of source sequence;357 later identifiers plus remainder ofPA95. Not word-weighted completion or finished volume. Local tranche commits await next bulk push.

### T95–T96 — 2026-12-10

Translated LocusX six-item outline;35-entry Scripture catena including seven reference-only entries;QuestionI4/4 and QuestionII3/3. PA95–PA96-IA1 enlarged scans/OCR compared; localKJV and independent Sirach Latin consulted. Printed Genesis2/9, Psalm130 and Eccles13 reference errors retained and mapped;bird/warfare/face and other wording variants retained;Sirach18 operabitur versus aporiabitur flagged. IrenaeusIV14.1 and LactantiusVI1/10/Anger14 located;AugustineCity14.4 compared. Bernard Declamation and untitled Chrysostom identities remain open. Resume QuestionIII onPA96-IA1 lower. Coverage199 earlier identifiers plus part of200 out of554, about36.0% of source sequence;354 later identifiers plus remainder ofPA96-IA1. Not word-weighted completion or final verification.

### Bulk-push verification — 2026-12-10

Eight accumulated translation commits T75–T96 pushed together through ce44db5. `git ls-remote origin refs/heads/master` matched local HEAD ce44db5ceb2870a3111962202250cad087a67f51. Earlier statements that this batch was local are historical. No finished PDF/DOCX or full-volume audit claim.

### T97–T99 — 2026-12-10

Completed LocusX QIII9 extracts9 margins, including Greek and repeated Latin Sibyl verses; began QIIII first10 extracts10 margins through Ambrose Complaint. Enlarged scans PA96-IA1–PA98-IA1 compared with OCR. AugustineJohn18.7 independent Latin speciei conflicts with printed spei; retained and disclosed. De salutaribus documentis catalogued under Paulinus of Aquileia; exact passage collation open. LactantiusVI3 fragilitatis conflicts with temperance in independent translation; printed reading retained. Cyprian vanum retained; Basil and historical homily subdivisions remain open. Resume PA98-IA1 lower, LocusX QuestionIIII, Augustine On the Merits of Sins Book1 Chapter36, Movet enim; continues PA99. Coverage203 earlier identifiers plus part of204 out of554, about36.6% of source sequence;350 later identifiers plus remainder ofPA98-IA1. Not word-weighted completion or final verification. T97–T99 saved locally for next bulk push.

### T100 — 2026-12-10

Four further QIIII extracts and four margins, through Gregory Metaphrase on PA99 (14/14 so far). PA98-IA1/PA99 scans compared with OCR; PA99 raw OCR substantially defective, translated from enlarged scan. AugustineMerits located I68–69 against printed36; Gregory Apolog passage located Oration7.19; other Oration14.18 located. Metaphrase3 independently published under Gregory Thaumaturgus versus printed Nazianzen; attribution discrepancy disclosed, omitted clauses not imported. Resume PA99 bottom AugustineJohnTractate7 Laetitia seculi vanitas. Coverage204 earlier identifiers plus part of205 of554, about36.9% of source sequence;349 later identifiers plus remainder ofPA99. T97–T100 local for next bulk push.

### T101–T102 — 2026-12-10

Completed QIIII with AugustineJohn7.1 (15/15 total); QV first12 extracts12 margins through first Jerome sick-friend extract. PA99-IA1–PA100-IA1 enlarged scans compared with defective raw OCR; PA99 opening previously viewed. One Fates verse retained separately. CyprianPatience11–12 located;AugustineHomily28 located Sermon17.7. Meditationes and Contrition attribution qualified from catalogue/text records. Contrition perturbat versus parturit and Wisdom communem aetatem versus aerem retained and disclosed. Historical Chrysostom homilies and Ambrose sermon identification remain open. Resume PA100-IA1 lower, LocusX QuestionV second Jerome To a Sick Friend extract, Quid ergo prosperitatis; continues PA101. Coverage207 earlier identifiers plus part of208 out of554, about37.5% of source sequence;346 later identifiers plus remainder ofPA100-IA1. Not word-weighted completion or final verification. T97–T102 local for next bulk push.

### T103 — 2026-12-10

Six more QV extracts/margins through PA101 end;18/18 so far. PA100-IA1/PA101 enlarged scans/OCR compared. Jerome mortui/morituri incongruity retained and flagged. Bernard Meditation15 numeral corrected from OCR14;InteriorHouse pseudoBernardine catalogue status disclosed;Job14:1 repeated clauses retained;verba/verbera typographical reading explained. Exact sermon/meditation passage collation remains open. Resume PA101-IA1 top nextBernard. Coverage209 of554 source identifiers preceding resume, about37.7%;345 identifiers remain. Not word-weighted or final completion. T97–T103 local for next bulk push.

### T104–T106 — 2026-12-10

Completed LocusX: QV final3/3 (21/21 total), QVI1/1. LocusX total53 extracts53 margins, outline6 and Scripture35 entries7 pointers. PA101-IA1 enlarged scan/OCR compared; seven/eight list mismatch and BernardAdvent7 diximus/degimus variant disclosed. Began XI FreeChoice: outline5 and first42 labelled Scripture entries incl1 reference-only pointer; John3 has2 blocks under1label. PA102/PA102-IA1 enlarged scans/OCR compared; localKJV and independentSirachLatin checked. Consequential Genesis50/Proverbs16/Isaiah10/41/45/Jeremiah31/John12 variants retained with notes. Resume PA103 top Romans7 Ibidem. Coverage212 of554 identifiers preceding resume, about38.3%;342 identifiers remain. Not word-weighted completion or final verification. T97–T106 local for next bulk push.

### T107–T108 — 2026-12-10

Completed XI Scripture catena47 labels1pointer;QI2/2;QII4 extracts5 margins. PA103–PA104 enlarged scans/OCR compared. Romans7 defective clause retained;Hypomnesticon pseudoAugustinian identification disclosed;AmbroseCalling identified underProsper;printedChapter3 mapsI7;source sui versus summi amoris retained and flagged;City14.6 voluntatis variant disclosed. AugustineSpirit33.58/MeritsII18.31/CityXIV6 independently located. Resume PA104 QIII OrigenRomans7. Coverage214 earlier identifiers plus part of215 out of554, about38.8%;339 later identifiers plus remainder ofPA104. Not word-weighted or final completion. Accumulated T97–T108 prepared for bulk push.

### Bulk-push verification — T97–T108

Four accumulated translation commits pushed through5b03690. Remote master SHA matched local HEAD5b03690a797a8b044f704cee9ac7707cc41d4a84. Earlier statements that T97–T108 were local are historical. This verification note is saved locally for the next bulk batch.

### T109–T113 — 2026-12-10

Translated QIII first37 extracts37 marginal notes, PA104–PA106. Enlarged scans compared with defective OCR; PA106-IA1 viewed to establish exact next point only. Origen opening is an objection rather than unqualified conclusion. JeromeJeremiah16/17 mismatch disclosed; two Ctesiphon passages not independently located. AugustineGrace12.24/16.32;Rebuke1.2;TwoLettersI3.6–7/II5.9 located. Printed damnatione versus dominatione preserved. Printed BernardNature23 located in Augustine23.25. John55 maps53.10;added etSacramenta retained. HypomnesticonIII attribution and iusto/juste/vitiato/vitiata variants disclosed. Enchiridion29 maps30;OrangeIIcanon4 located with source omissions retained. Historical sermon numbering and some exact intermediary readings remain open. Resume PA106-IA1 Per arbitrii libertatem factum. Coverage219 of554 source identifiers before resume, about39.5%;335 identifiers remain, plus earlier unresolved Basil gap. This is source-sequence coverage, not word-weighted or final-edition completion. T109–T113 local for next bulk push; latest verified translation push remains5b03690.

### T114–T116 — 2026-12-10

Completed QIII with9 extracts9 margins (46/46 total); began QIIII first9 extracts9 margins. PA106-IA1–PA107-IA1 enlarged scans/OCR compared. Perfection4 ninthresponse nolumus/volumus and Psalm98.7 Quievit/qui iacuit variants retained and disclosed. CityXIII15 confirmed: printedBook13 correct. BernardXIV48 and Maxentiusprofession identified;CityV9.4 vitae/utique variant retained. Origen combines John6 with Matthew22/Luke14;exacthomilysubdivisionopen. CityXI16 maps17;V10 maps9;John49.8 located. CyprianII2 located Donatus4;Jerome133 located. Some shortJeromeextracts and unnumberedAugustinesermon remain uncollated. Resume PA107-IA1 bottom AmbroseEpistle54 Quis enim sine auxilio gratiae. Coverage221 earlier identifiers plus part of222 out of554, approximately40.0% of source sequence;332 later identifiers plus remainderPA107-IA1. This is not word-weighted or final-edition completion. T109–T116 local for next bulk push; latest verified translation push5b03690.

Citation follow-up in T116: earlier QIII Ctesiphon fountain/rule passages now located in Letter133.6–7; master notes updated, including Proverbs16:9 parallel. QIIII righteous-confession extract located in JeromePelagiansI. Earlier unlocated claims in tranche histories are superseded for these passages only.

### T117–T122 — 2026-12-10

Added33 complete extracts and33 marginal notes, completing XI QuestionIIII at42/42. Enlarged PA107-IA1–PA110-IA1 scans compared with defective OCR. Retained all repeats and compiler boundaries. Citation audit P184–P190 records Ambrose/Demetrias uncertainty, pseudo-Augustinian attribution, InnocentI Letter181, Prosper and Bernard/Fulgentius locations. Printed salvare versus expected salvari explicitly disclosed; other source variants noted. Resume PA110-IA1 QuestionV heading and Augustine SpiritLetter30. Coverage227 earlier identifiers plus part of228 out of554 (about41.1% of source sequence);326 later identifiers plus current-page remainder, not word-weighted completion. Earlier Basil gap remains open. No final PDF/DOCX. User reconfirmed full marginalia/checking with larger continuous batches; checkpoints do not require approval.

### T123 — 2026-12-10

Completed all9 QuestionV extracts and9 margins, PA110-IA1–PA111. LocusXI complete: QI2/2,QII4/5,QIII46/46,QIIII42/42,QV9/9 (103 extracts104 margins), outline5 and47 Scripture entries retained. Source/OCR comparison complete for this tranche; citations P191–192 distinguish source attribution from authenticated authorship. Spirit30.52 and Hypomnesticon Samaritan/sheep passages located; opening Christ-wound passage located III.3; printed informatur versus reformatur retained. Letter39 identified as InnocentI Letter182; Bernard aChristo/inChristo variant disclosed. Resume PA111-IA1 LocusXII heading/outline; nextpage viewed only. Coverage229 preceding identifiers of554 (41.3% of source sequence);325 identifiers remain, plus earlier Basil gap. Not word-weighted or finished-edition completion. Verified bulk push9ea680970ddebf171bfb6b8a63caf570190ff77f coversT109–T122; T123 local.

### T124–T128 — 2026-12-10

Translated XII outline7 and16 labelled Scripture entries (John17 two blocks), QI1 extract1 margin, QII11 extracts10 margins, QIII first14 extracts14 margins. All26 extracts25 margins retained; enlarged PA111-IA1–PA114 scans compared with defective OCR. Citation checks P193–P199 record historical author/number differences, compiler omissions, and unresolved intermediary readings. Particularly: CallingGentilesII31 retains de quibus scriptum est despite omitted biblical quotations; Perseverance9.21 leaves question incomplete because print omits perseverance and contrast; ConfessionsBook6 mapsI6.9;FreeChoiceBook2 mapsIII2.5. Resume PA114 bottom Perseverance7 Prorsus in hac re; continues PA114-IA1. Coverage234 earlier identifiers plus part235 of554 (about42.4% source sequence);319 later identifiers plus remainderPA114. No wholevolume completeness claim; Basil gap remains open. T123–T128 local for next bulk push; last verified remote9ea6809.

### T129 — 2026-12-10

Continued4 complete extracts4 margins beyond preceding checkpoint; QIII now18/18. PA114–PA114-IA1 enlarged scans/OCR compared. Perseverance7.15, Ephesians1 pronoun shifts, Sermons165.5/7 and26.13 checked; P200 records locations and source variants. Resume PA114-IA1 bottom Sermon20 Cum pervenerimus ad speciem, continuingPA115. Coverage235 earlier source identifiers plus part236/554 (about42.6%);318 later identifiers plus current-page remainder. T124–T129 together add30 extracts29 margins plus7 outlineitems16 Scriptureentries. T123–T129 local for next bulk push; latest verified remote9ea6809. Earlier histories retain their original checkpoint values.

### T130–T133 — 2026-12-10

Added20 complete extracts20 marginal notes and5 verse lines. Completed XII QIII19/19 and QIIII15/15;QV first4/4. PA114-IA1–PA116-IA1 enlarged scans compared with raw OCR. Citation checks P201–P204 identify Sermon27.6;ProsperVincentian13;John53.5–6;FreeChoiceIII3.8/4.10–11;FulgentiusI23/26;anonymousPredestinationIII4;CityV8;IrenaeusIII25.1. Source omissions and malformed memory/predestination/Basil joins disclosed without silently repairing the print. Cyril/Justin and some exact intermediary references remain open. Resume PA116-IA1 bottom QV ChrysostomGenesis3 Quid enim miserius;continuesPA117. Coverage239 earlier identifiers plus part240/554 (about43.3% source sequence);314 later identifiers plus current remainder. This is not word-weighted or final-edition completion. Basil gap remains unresolved. T123–T133 accumulated locally for bulk push.

### Bulk-push verification — T123–T133

Pushed accumulated translation commits 8b03cf5, f71eb6a and936074c together. Remote master verified as936074c524a42e932d6d3b5785193ed6c3ef3aaa, matching local translation HEAD. Earlier local-only statements are historical. This verification note is local for the next bulk push.

### T134–T139 — 2026-12-10

Added28 extracts26 margins;completed XII QV13/12 and QVI16/15;QVII first5/5. Enlarged scans/OCR PA116-IA1–PA119-IA1 compared. Duplicate PA118-IA1=PA117-IA1 mapped;PA118-IA3 correct continuation ofPA118;duplicate recto PA118-IA2 not translated twice. Citations P205–209 distinguish verified locations from historical attribution;source filiiirae and justice/injustice reversal retained with explicit notes;City extra negative and Cyril difficult readings disclosed. Resume PA120 middle CallingII9 Firmum fundamentum Dei stat. Coverage248/554 source identifiers preceding resume (44.8% of identifier sequence);306 remaining identifiers. Includes two now-identified duplicate captures;not word-weighted or physical-page completion. T134–T139 local;latest verified translation push936074c. Basil gap remains open;no finishedPDF/DOCX.

T140: PA120 first two extracts and margins translated after interruption;QVII5/5. Resume middle of PA120 at Firmum fundamentum Dei stat. Exact independent subdivisions and first heading numeral flagged for follow-up. T134–T140 local;latest verified push936074c.

### T141 — 2026-12-10

Completed PA120 remaining two extracts and two margins; QVII7/7. Enlarged scan compared. Calling praeterita/praetenta variant disclosed; Ambrosiaster Romans9 independently located. Resume PA120-IA1 top Articles Response4 Omnium quidem hominum Deus creator est. Coverage249/554 identifiers (44.9%);305 identifiers remain, not word-weighted completion. Local for next bulk push; no finished edition.

### T142 — 2026-12-10

Three complete extracts and three margins added on PA120-IA1;QVII10/10. Enlarged scan/OCR compared. Prosper ResponseIII versus printed4 and Fulgentius35.76 attribution recorded;Response12 exact independent subdivision remains open. Resume PA120-IA1 bottom Enchiridion99 Ergo cuius vult continuingPA121. Coverage249 preceding identifiers plus part250/554 (about45.0%);304 later identifiers plus current remainder. T134–T142 local for next bulk push.

### T143–T149 — 2026-12-10

Added42 complete extracts40 marginal notes and6 verse lines, completing XII Predestination and XIII OriginalSin QuestionsI–III, plus XIII eight-question outline and25 labelled Scripture entries (3 reference-only pointers; repeated Esdras versions retained). Enlarged scans and raw OCR compared throughPA125. PrintedPA125 repeats folio124; identifier and physical text sequence distinguished. AuditP212–P218 records independent locations and unresolved references. Consequential print variants retained: Ambrose missing negative; Fulgentius disordered things; Julian defective reason phrase; Augustine venerata rather than venenata; Hypomnesticon ultima/alerentur and broken death phrase. Greek Sibyl firstline uncertain and flagged. ResumePA125-IA1 top QIIII Tertullian In doloribus et anxietatibus. Coverage259/554 source identifiers preceding resume (46.8%);295 identifiers remain, plus earlier unresolved Basil gap. This is not word-weighted or physical-page completion. T134–T149 prepared for bulk push. No finished PDF/DOCX.

### Bulk-push verification — T134–T149

Accumulated commits6346eb1,428e855,a1b062f pushed together. Remote master SHA verified as a1b062f0131ec13302d8a268bd88f2b1b3d2d4bf, matching translation HEAD. Earlier local-only statements are historical. This verification note is retained locally for the next bulk push.

### T150–T151 — 2026-12-10

T150–T151 added15 complete extracts15 marginal notes: XIII QIIII6/6 and QV5/5 complete;QVI first4/4. Enlarged PA125-IA1–PA126-IA1 scans and raw OCR compared. TertullianI1,HypomnesticonV3.6,MarriageI17.19–19.21 and Sermon294.16.16 located;printed book/chapter differences and defective generation sentence disclosed. Some exact Bernard/Questions citations and two QVI heading numerals remain open. Resume PA126-IA1 bottom final Ibidem Iamne discernis, continuing PA127. Coverage261 earlier identifiers plus part262/554 (about47.2% source sequence);292 later identifiers plus current remainder. Not word-weighted or physical-page completion. T150–T151 local for next bulk push;last verified remotea1b062f. Earlier Basil gap unresolved;no finishedPDF/DOCX.

### T152–T153 — 2026-12-11

T152–T153 added14 full extracts14 marginal notes, completing XIII QVI6/6 and QVII12/12. Enlarged PA127–PA128 scans compared with raw OCR, including the PA126-IA1 opening continuation. Gregory defective syntax and medicitate are explicitly unresolved; no conjectural reconstruction supplied. Citation P221–222 locates JulianII3.5/7,PredGrace13.15,IrenaeusIII23.1,HypomnesticonIV1,Fulgentius26.67,Sermon294.15–16 and BernardHolyWeek. Resume PA128-IA1 top QuestionVIII. Coverage265/554 source identifiers (47.8%);289 remain, plus earlier Basil gap. Not word-weighted or physical-page completion. No finishedPDF/DOCX. T150–T153 prepared for bulk push.

### Bulk-push verification — T150–T153

Pushed 5ce095b and6be9da9 together;remote master verified as6be9da94df78f70b1fbf93b8a4e59f46be66d5dd. Earlier local-only descriptions are historical. This verification note remains local for the next bulk batch.

### T154–T155 — 2026-12-11

T154–T155 completed XIII OriginalSin: QVIII12 extracts12 margins;whole locus76 extracts75 margins, outline8, Scripture25 labels3 reference-only pointers. Began XIV Law: outline7 and first15 Scripture labels, through Deuteronomy11:18. Enlarged PA128-IA1–PA129-IA1 scans/OCR compared. CitationsP223–224 locate AmbrosiasterRomans7:18,MeritsII4.4/7.9,MarriageI25.28,HypomnesticonV3.5 and Perfection4.9;remaining Cyprian and shortsermon locations disclosed. KJV compared;source variants and stopping points retained. Resume PA130 top Scripture Ibidem (Deuteronomy11). Coverage268/554 source identifiers (48.4%);286 remain, plus earlier Basil gap. Not word-weighted or physical-page completion. T154–T155 local for next bulk push;latest verified remote6be9da9. No finishedPDF/DOCX.

### T156 — 2026-12-11

T156 continued23 Scripture labels including3 reference-only pointers, through PA130 end. XIV now38 Scripture labels and7 outline questions. Enlarged scan/OCR compared;KJV compared;incorrect Deuteronomy labels preserved with corrected locations in notes. Resume PA130-IA1 top Psalm129. Coverage269/554 source identifiers (48.6%);285 remain plus earlier Basil gap. T154–T156 local for next bulk push;latest verified remote6be9da9. No final-edition completion claim.

### T157 — 2026-12-11

T157 completed XIV Scripture collection:76 labelled entries, including5 reference-only pointers. Added first2 QI extracts2 margins. PA130-IA1/PA131 enlarged scans and rawOCR compared;Matthew15 label crop examined. KJV comparison records Romans7:5 corrupt ad sanctificandum innati and Romans7:8 per peccatum;all mislabelled references and repetitions retained with notes. TertullianAgainstJews2 and JeromeGalatians3 located. Resume PA131-IA1 top nextJerome. Coverage271/554 source identifiers (48.9%);283 remain plus earlier Basil gap. Not word-weighted or physical-page completion. User requests push;T154–T157 prepared for bulk push. No finishedPDF/DOCX.

### Bulk-push verification — T154–T157

Pushed accumulated translation commits5f0d8ae and82aa1ab together. Remote master matched82aa1ab646b9adf635df37e0781d34d6b9c97e41. Earlier local-only statements are historical. Verification note is local for the next bulk batch.

### T158 — 2026-12-11

T158 added13 complete extracts13 marginal notes;XIV QI now15/15. PA131-IA1 andPA132 enlarged scans/OCR compared. CitationP228 records located Sermon155,Spirit19.34,AmbroseIrenaeus6 and GraceChristII;source damnatione versus dominatione retained;law-aid Letter157.2.6 reference identified but direct collation pending. Other exact historical subdivisions disclosed as open. Resume PA132-IA1 top Cyril. Coverage273/554 source identifiers (49.3%);281 remain plus earlier Basil gap. Not word-weighted or physical-page completion. T158 local for next bulk push;latest verified remote82aa1ab. No finishedPDF/DOCX.

### T159 — 2026-12-11

T159 added8 full extracts8 marginal notes, completing XIV QI16/16 and beginning QII7/7. Enlarged PA132-IA1 scan compared with raw OCR; upper text absent from OCR restored directly from scan. Augustine John3 and Ambrose letter parallel located; exact remaining historical citations disclosed. Resume PA133 top next Ibidem in QII. Coverage274/554 source identifiers (49.5%);280 remain plus earlier Basil gap. This is source-sequence coverage, not physical-page or final-edition completion. No finished PDF/DOCX. T158–T159 local for next bulk push.

### T160–T164 — 2026-12-11

T160–T164 added39 full extracts39 marginal notes. XIV QII complete13/13;QIII complete14/14;QIIII complete6/6;QV first13/13. Enlarged PA133–PA135-IA1 and PA136 opening compared with raw OCR;Jerome heredes confirmed by crop against comparison hebetes. Ambrose repeated sentence, Irenaeus incomplete clause, Epiphanius super coelum and other source defects preserved and flagged. Located Bernard30.5,Irenaeus3.18.7/4.2.7,Maximus millstone homily,Spirit13.22/4.6,Grace10.22,Perfection5.11,Epiphanius8.6 and JeromeGalatians2:21;other exact historical locations disclosed as open. Resume PA136 upper at Ambrose On Galatians2. Coverage280 full source identifiers plus opening of281/554 (about50.5% fully covered identifiers);274 identifiers still contain untranslated material, including current PA136. Not physical-page, word-weighted, or finished-edition completion. Earlier Basil gap and other audits remain. No finished PDF/DOCX.

Prepared as one accumulated translation batch for commit and push.

### Bulk-push verification — T160–T164

Pushed the accumulated39-extract batch as e4e80d3. Remote master verified ase4e80d3c46ea4a0fc7ed0999302d81c1e1b4b340. Earlier local-only descriptions are historical. This verification note remains local for the next bulk batch.

## T165–T170 bulk — 2026-12-11

38 extracts and38 marginal notes added, completing LocusXIV; XV outline first4 items retained. Enlarged PA136–PA139 scans compared with OCR, including page joins. Important readings: secundum mortem; glorificatur versus margin iustificatur; Jacob falsely headed Augustine; Bernard de bonis amarissimis; Ambrose relegatur/notuisse versus parallel non relaxatur/nocuisse. Uncertain readings are disclosed in the master. Citation locations and remaining limits recorded in P235–P240.

Coverage:287 of554 Google identifiers throughPA139 (51.8% source-sequence coverage);267 remain. This is not word-weighted completion or proof readiness. Earlier source-gap and preliminary second-comparison debt persist. No finalPDF/DOCX.

## T171–T175 bulk — 2026-12-11

Completed XV outline (13 items), full Scripture catena (79 labelled entries,20 reference-only), and QI (16 extracts,17 marginal notes including compiler warning). PA139-IA1–PA142 enlarged scans compared with OCR; chapter-label crop onPA140-IA1 confirms18/24. Biblical source variants, repeated2Peter3:9 under1Peter3, Luke13 misdescription, and historical chapter labels retained and explained. TertullianRepentance9.2–3, Hilary135, Lactantius6.13, Fulgentius letter parallel located. Exact unresolved historical references disclosed in notes, not certified complete.

Coverage now293/554 Google identifiers (52.9% source sequence),261 remaining. This is not physical-page or word-weighted completion. No finalPDF/DOCX. Current batch saved locally for a later bulk push; latest verified remote remainsfab71d7.

## T176–T179 bulk — 2026-12-11

25 extracts and25 marginal notes added. XV QII complete16/16;QIII first9/9. Enlarged PA142-IA1 throughPA145 opening compared with OCR, including both joins and the Sermon58 heading crop. Important attribution correction: printedAmbroseSong58 is Bernard58.10. Glasgow catalogue confirms ChristianLife is pseudo-Augustinian with disputedPelagius/Fastidius attribution. DefectiveSi vero quod and uncertainreversus/affectum disclosed. Ninevehthree days and arkone hundred years retained as source claims.

Coverage298/554 full Google identifiers throughPA144-IA1, plus openingPA145 (53.8% source-sequence coverage;256 identifiers not fully translated). No physical-page, word-weighted or final-production completeness claim. NextPA145 AmbroseIntercessionDavid. Latest verified remote remainsfab71d7;T171 onward saved for a later bulk push.

## T180–T182 bulk — 2026-12-11

23 extracts and23 marginal notes added. XV QIII complete22/22;QIIII first10/10. Enlarged PA145 throughPA146-IA1 compared against OCR. Page joins preserved;Gregory crop confirmsincrepatio (rebuke), correcting an initial visual misreading before commit. Prosper parallels located for both historicalTrueInvocation references;OrigenLeviticus9 Latin parallel located;BernardSong17 located. Other exact subdivisions remain explicitly open.

Coverage301/554 fully traversed Google identifiers throughPA146 plus most ofPA146-IA1 (54.3% source-sequence coverage;253 identifiers not fully translated). This is not physical-page or word-weighted completion. No finalPDF/DOCX. NextPA146-IA1 AugustinePsalm94.

## T183–T186 bulk — 2026-12-11

17 extracts and17 marginal notes added, including the long Cyril medical argument and full scriptural examples. XV QIIII now27/27. Enlarged scans and rawOCR compared through most ofPA149-IA1. AugustineJohn33.8 exposes a missing negative and compressed conclusion in Musculus; both are disclosed without silently substituting the comparison text. Bernard rationis is retained and flagged as a possible error for orationis. Historical Cyril attribution remains subject to Latin transmission verification; an external search identifies the Clichtove supplement tradition as a lead, not yet an established identification of these particular excerpts.

Coverage307/554 fully traversed Google identifiers throughPA149 plus most ofPA149-IA1 (55.4% source-sequence coverage;247 identifiers not fully translated). This is not physical-page or word-weighted completion. No finalPDF/DOCX. Resume atFulgentius Caeterum veritas onPA149-IA1 bottom.

## T187–T189 bulk — 2026-12-11

28 extracts and27 marginal notes added. XV QIIII complete34 extracts33 margins (Creed1.6 has no margin);QV complete7/7;QVI complete9/9;QVII first5/5. Enlarged PA150 throughPA152 and rawOCR compared, preserving the start onPA149-IA1 and all joins. FulgentiusLetter7 parallels located;truefalse5.14 has printed nunquam against unquam, reversing the statement, and is flagged. Fulgentius legal analogy prints three years against thirty and prodesse against praejudicare;both retained and disclosed. Historical Ambrose exhortation has an AugustinianSermon393 parallel, not a certified Ambrose attribution.

Coverage313/554 fully traversed Google identifiers throughPA152 (56.5% source-sequence coverage;241 identifiers remaining). This is not physical-page or word-weighted completion. No finalPDF/DOCX. NextPA152-IA1 QVII.

## T190–T191 bulk — 2026-12-11

16 extracts and16 marginal notes added. QVII complete8/8;QVIII first13/13. Enlarged PA152-IA1 throughPA153-IA1 and rawOCR compared. Sermon393 comparison clarifies printed laborare against liberare;body flags the source reading. Celestine passage andProsper parallel located. Basil sentence breaks off before predicate;no completion invented. Psalm102.16 comparison helps with uncertain sicero/sincero;reading remains explicitly flagged.

Coverage316/554 fully traversed Google identifiers throughPA153-IA1 (57.0% source-sequence coverage;238 remaining). These are source-image identifiers, not finalEnglishPDFpages or a physical completeness certification. ResumePA154.

## T192 and requested working preview — 2026-12-11

Six extracts and five marginal notes added onPA154;QVIII now19/18.316full source identifiers plus mostPA154 translated. ResumeBernardDeCuteEtCarneAnimae.

User-requested incomplete PDF and matching DOCX: review/Musculus-Loci-1563-Vol-I-WORK-IN-PROGRESS.pdf and .docx. Snapshot throughPA153-IA1 (beforeT192),695PDFpages. Built bybuild-preview.py using adapted local formatter;Andreae files untouched. Embedded Palatino/IMFell fonts checked;expandedTOC,titleyear and finaltext checked;1381 footnote occurrences matchDOCXreferences (1367distinct masterdefinitions);title andbody rendered samples inspected. Preview is not a finished edition. Build manifest inreview/build/proof-manifest.json.

## T193–T195 bulk — 2026-12-11

19 extracts and20 marginal notes added. QVIII complete20/19,QIX complete11/11,QX first7/8. EnlargedPA154 throughPA156 andrawOCR compared;all page joins retained. CyprianLapsed Latin parallel andTertullian4.1–3/8.3–9 located. Exactremaining citations and unusualEpiphanius readings disclosed innotes.

Coverage321/554 fully traversed source-image identifiers throughPA156 (57.9%;233remaining). Not a physical-page completeness orword-weighted measure. ResumePA156-IA1. Requested695page preview remains the earlier snapshot throughPA153-IA1;it has not been silently presented as current orcomplete.

## T196–T197 bulk — 2026-12-11

21 extracts and21 marginal notes added. QX complete17/18;QXI first11/11. EnlargedPA156-IA1 throughPA157-IA1 andrawOCR compared. ProsperSentence72 located;the peccavi syllable argument retained explicitly inLatin. Medical analogies retained in full. A defectiveChrysostomThessalonians clause is flagged with a provisional bracketed aid;exactcomparison remains open.

Coverage323/554 fully traversed identifiers throughPA157 plus mostPA157-IA1 (58.3%;231not fully translated). Not a physical-page orword-weighted completion measure. ResumePA157-IA1 bottom. Requested695page preview remains the earlier snapshot throughPA153-IA1.

## T198 — 2026-12-11

Nine extracts and nine marginal notes added; QXI20/20. Enlarged PA157-IA1/PA158 and raw OCR compared. Ambrose historical1.2 corrected in note to comparison2.1.5; DeVitaChristiana parallel located, attribution not certified. Coverage325/554 identifiers throughPA158 (58.7%;229not fully translated). ResumePA158-IA1top. Earlier695page preview remains throughPA153-IA1.

## T199 — 2026-12-11

Eleven extracts and eleven marginal notes added. QXI complete24/24;QXII first7/7. Enlarged PA158-IA1/PA159 and rawOCR compared. Bernard Latin parallel located;Basil dubitationem retained and flagged as potentially defective. Coverage326/554 fully traversed identifiers throughPA158-IA1 plus mostPA159 (58.8%;228not fully translated). ResumePA159bottom. Earlier695page preview unchanged.

## T200 — 2026-12-11

Eleven extracts and twelve marginal notes added. QXII complete17/18;QXIII first1/1. Enlarged PA159 bottom throughPA160 and rawOCR compared, preserving both page joins. AugustineJohn33 parallel located;Bernard alleged prophetic quotation explicitly unresolved. Coverage328/554 fully traversed identifiers throughPA159-IA1 plus mostPA160 (59.2%;226not fully translated). ResumePA160bottom. Earlier695page preview unchanged.

## T201 — 2026-12-11

Eight extracts and eight margins complete XV QXIII9/9 and LocusXV. XVI outline seven entries and Scripture first four labels (one reference-only) translated. Enlarged scans and raw OCR compared forPA160-IA1 andPA161;PA161 OCR is severely corrupt, so the scan governs. Fulgentius parallel and canon-law formula located;Chrysostom extra Dei explicitly flagged. Coverage331/554 identifiers throughPA161 (59.7%;223remaining). ResumePA161-IA1. Earlier695page preview unchanged.

## T202 — 2026-12-11

Twenty-nine Scripture labels added, including eleven reference-only pointers;XVI total33labels/12pointers. Enlarged PA161-IA1 compared with severely deficient OCR. Biblical verse mappings recorded;unspecified warning-pointer scope disclosed. Coverage331/554 full identifiers plus mostPA161-IA1 (59.7%;223not fully translated). ResumeRomans1 atbottomPA161-IA1. Earlier695page preview unchanged.

## T203 — 2026-12-11

Ten Scripture entries complete collection43labels/12pointers;QI first8extracts8margins translated throughPA162-IA1. Timothy erroneous1label retained and corrected in note;Irenaeus inceram and Hilary negative construction explicitly flagged. Coverage334/554 identifiers (60.3%;220remaining). ResumePA163top. Earlier695page preview unchanged.

## T204 — 2026-12-11

Cyprian cross-page continuation completed, plus eight extracts and eight margins;QI16/16. EnlargedPA163 and rawOCR compared. PriorT203 Cyprian extract was incomplete at page boundary;this tranche completes it. ToPompey parallel located;printed crescentibus flagged;Titus1 attributed toChrysostom in comparison while printedCyprian retained. Coverage335/554 identifiers (60.5%;219remaining). ResumePA163-IA1. Earlier695page preview unchanged.

## T205 — 2026-12-11

Six extracts and five marginal notes added;XVI QI complete19/19;QII first3/2. Enlarged scan and rawOCR compared. Tertullian14 comparison exposes consequential punctuation around adversusregulam;source arrangement retained with explanation. Justin historical attribution remains unresolved. Coverage335/554 full identifiers plus mostPA163-IA1 (60.5%;219not fully translated). ResumePA163-IA1bottom. Earlier695page preview unchanged.

## T206 — 2026-12-11

Seven extracts and seven marginal notes added;XVI QII10/9. Enlarged scan and rawOCR compared, completing Tertullian page join. Tertullian Latin and Hilary1.19 parallels located;Origen thirdscripture wording preserved with explanation;other exactcitations disclosed as open. Coverage337/554 identifiers (60.8%;217remaining). ResumePA164-IA1. Earlier695page preview unchanged.

## T207 reconciliation — 2026-12-11

Existing T207 translation throughPA165 retained after validation detected an overlapping insertion;duplicate insertion and its duplicate notes removed. QII13/12 complete;QIII10/10. Source scans and OCR reviewed in this turn. Coverage339/554 identifiers (61.2%;215remaining). ResumePA165-IA1. Earlier695page preview unchanged.

## Isolated continuation — 2026-12-11

Shared checkout was reset toe4c3fff parent05d3c04; recovered commit e4c3fff in branch musculus-continuation at /Users/cheri/Documents/Github/scriptorium-musculus-continuation. Subsequent uncommitted work seen in earlier turns was no longer present; do not claim it recovered. T210 here adds six extracts/six margins to that committed baseline, QIIII34/34. Current resume marker governs. Coverage342/554 full identifiers throughPA167 plus mostPA167-IA1 (61.7%;212not fully translated). Shared Selnecker files untouched.

## T211–T212 protected continuation

Thirteen extracts/fifteen margins added throughPA168-IA1. ResumePA169. Coverage346/554(62.5%;208remaining). Actual currentQIIII heading/margin count42/44, one less than inherited ledger expectation43/45: discrepancy requires source-unit audit;do not certify completeness from inherited counts. Text throughPA168-IA1 translated and checked against scans/OCR. Earlier695page preview unchanged.

## T213–T214 protected continuation — 2026-12-11

Twenty-two extracts and twenty marginal notes added. QV complete15/13;QVI first11/11. Enlarged scans and rawOCR compared from PA169 through mostPA170-IA1. Augustine double negative in Trinity3 corrected provisionally with explicit note and comparison; compressed Morals/Vincent readings disclosed. Hilary cross-page sentence completed. Coverage349/554 fully traversed source-image identifiers (63.0%;205 not fully translated), plus mostPA170-IA1. This is not physical-page or word-weighted completion. Earlier695page preview remains throughPA153-IA1. Resume marker governs; QIIII count discrepancy and Basil gap remain open.

## T215 — 2026-12-11

Six extracts and six marginal notes translated from PA170-IA1 lower through PA171 end. QVI now17/17. Enlarged scans and OCR compared; Chrysostom page join complete. Ambrose parallel and competing letter numbering documented; small heading numerals remain provisional. Coverage351/554 fully traversed source-image entries (63.4%;203 remain). Existing PDF remains the earlier incomplete snapshot. Next: PA171-IA1 Augustine.

## T216 — 2026-12-11

Sixteen extracts and thirteen marginal notes added through PA172, completing the Psalms prologue page join. QVI33/30. Enlarged scans and rawOCR compared. Augustine missing negative provisionally restored in brackets and documented; Letter3 mapped to137.1.3; Irenaeus2.28 parallels located. Gerson exact sources, Psalms prologue attribution, and individual numeral/wording uncertainties remain disclosed. Coverage353/554 fully traversed identifiers (63.7%;201remaining). Resume PA172-IA1. Earlier PDF snapshot unchanged.

## T217 — 2026-12-11

Nine extracts and seven marginal notes added throughPA173. XVI QVI complete40/35;QVII complete2/2;XVII title translated. Enlarged scans and rawOCR compared. AugustineGenesis1.20.40 Latin checked;Pseudo-Augustine collection attribution disclosed. Coverage355/554 fully traversed source identifiers (64.1%;199remaining). ResumePA173-IA1 Church outline. XVI text endpoint reached, but QIIII count audit remains open; no claim of finished locus audit. Earlier PDF unchanged.

## T218–T220 — 2026-12-11

XVII eight-point outline, all33 Scripture labels (14 reference-only), and27 extracts/27 margins translated throughPA176-IA1. QI complete19/19;QII8/8. Enlarged scans and rawOCR compared. Repeated Cyprian/Irenaeus passages retained with their different wording. Source errors and attribution limits disclosed. Coverage362/554 fully traversed source identifiers (65.3%;192remaining). ResumePA177. Earlier PDF snapshot unchanged.

## T221–T223 — 2026-12-11

Forty-seven extracts and forty-five marginal notes added throughPA181. XVII QII14/13;QIII20/19;QIIII8/8;QV13/13 complete. Enlarged scans and rawOCR compared;page joins completed. Augustine Manichaeus context and City18.52 checked;Cyril/Cyprian attribution discrepancy disclosed. Truncated quotation and problematic negative/baptism syntax explicitly flagged. Coverage371/554 fully traversed identifiers (67.0%;183remaining). ResumePA181-IA1 QVI. Earlier695page PDF snapshot unchanged. XVI QIIII count audit and Basil gap remain open.

## T224–T227 — 2026-12-11

XVII QVI3/3;QVII6/6;QVIII7/6 complete. All eight Church questions translated, with selective citation checks and disclosed uncertainties. XVIII outline20 and Scripture collection103 bold labels/22 reference-only pointers complete. Enlarged scans and rawOCR compared throughPA185-IA1;1Cor3 page join complete. AmbroseDuties2.28 parallels checked;Hilary rendering corrected;Tertullian three apparent printing defects corrected explicitly from Latin parallel. Coverage380/554 identifiers (68.6%;174remaining). ResumePA186 QuestionI. Earlier695page PDF remains unchanged;final book not complete.

## T228–T229 — 2026-12-11

Twenty-eight extracts and twenty-eight margins added. XVIII QI13/13;QII12/12 complete;QIII3/3. Enlarged scans and rawOCR compared, with cross-page completions. Cyprian letter parallels located;PseudoAmbrose and Ignatius recension cautions added;Tertullian source title corrected in note to On Patience5. PseudoAmbrose2 final clause remains provisional. Coverage385/554 identifiers (69.5%;169remaining). ResumePA188-IA1. Earlier PDF unchanged;prior audit gaps remain.

## T230–T233 — 2026-12-11

Through PA192-IA1 translated and compared with enlarged scans and raw OCR, retaining all repetitions and cross-page joins. QIII complete: 30 headings (29 extracts and one reference-only pointer), 26 marginal notes. QIIII complete27/24;QV4/4. Hilary8.1 Latin comparison supports disclosed correction; Bernard repeated passage supports another. Unresolved Cyril attribution and Gregory reading remain explicit. Coverage394/554 source identifiers (71.1%;160remaining), not physical-page or word-weighted completion. ResumePA193. Earlier PDF remains stale;XVI QIIII count audit and Basil gap remain unresolved.

## T234 — 2026-12-11

Sixteen extracts and thirteen marginal notes added through PA194-IA1. QV complete18/15;QVI2/2. All four enlarged images and raw OCR compared; every cross-page join completed. Augustine John46.8 and Gregory Oration2.30–32/34/44–45 located; defective virilem reading explicitly corrected, other historical citation uncertainties retained. Coverage398/554 source identifiers (71.8%;156remaining), not physical pages or finished-book completion. ResumePA195. Bulk work throughPA192-IA1 pushed as6c20817;T234 currently local. Earlier PDF stale;prior audit gaps remain.

## T235 — 2026-12-11

Fifteen extracts and twelve margins added through the upper part ofPA196-IA1. QVI4/4;QVII4/4;QVIII9/6;QIX8/6;QX3/2 complete;QXI4/4;QXII2/1;QXIII9/9 complete. Enlarged scans and raw OCR compared;Augustine vine/thorns parallel supports a disclosed provisional correction. New source-sequence caution: PA195 catchword Etiam does not exactly match following QuestionVIII heading An etiam; alternate witness comparison required before physical-completeness certification. Coverage401/554 full source identifiers (72.4%;153 not fully translated), plus upperPA196-IA1. ResumeQuestionIX onPA196-IA1. No new PDF;earlier global audit gaps remain.

## T236 — 2026-12-11

Thirteen extracts and ten margins added throughPA197-IA1. QIX8/6;QX3/2 complete;QXI4/4;QXII2/1;QXIII9/9 complete. Enlarged scans and raw OCR compared. Justin source Apology2 corresponds to modernFirstApology67;difference disclosed. Bernard Laicis and Chalcedon Coepiscopum retained with cautions. Coverage404/554 source identifiers (72.9%;150remaining). ResumePA198. Earlier preview and unresolved global audits unchanged.

## T237 — 2026-12-11

Thirteen extracts and twelve margins added throughPA199. QXI4/4;QXII2/1;QXIII9/9 complete. Enlarged scans and raw OCR compared. AmbroseLetter21.4/14–15 and CyprianANF65.1–2 verified;source wording differences disclosed. Four repeated revenue-division extracts retained separately. Coverage407/554 full source identifiers (73.5%;147remaining). ResumePA199-IA1. No new PDF;global audit gaps remain.

## T238 — 2026-12-11

Thirteen extracts and nine margins added, completingQXIIII. All repetitions and qualifications retained;enlarged scans/OCR compared. Anterus identified in MGH Pseudo-Isidor;source attribution explicitly qualified. One positive clause apparently lacking a negative retained and flagged. Coverage409/554 full identifiers (73.8%;145 not fully translated), plus mostPA200-IA1. ResumeQuestionXV. Earlier preview and global audit gaps unchanged.

## T239 — 2026-12-11

QXV complete17 headings (16 extracts and one compiler report)/16 margins. Enlarged scans and raw OCR compared through upperPA202;joins completed. TertullianChastity7 consequential third-person versus second-person variation disclosed;Jerome146.1 and Ambrose21.2 parallels verified. Coverage412/554 full identifiers (74.4%;142 not fully translated), plus upperPA202. ResumeQuestionXVI. Bulk T234–T238 pushed successfully as753f83c;T239 local. Earlier preview and global audit gaps remain.

## T240 — 2026-12-11

Fifteen extracts and fourteen margins added;QXVI10/10;QXVII5/4 complete. Enlarged scans and raw OCR compared;all page joins completed. Provisional prohibente/perhibente correction disclosed and printed AmbroseSong30 attribution flagged. Coverage415/554 full identifiers (74.9%;139 not fully translated), plus upperPA203-IA1. ResumeQuestionXVIII. Earlier preview and global audit gaps remain.

## T241 — end of Locus XVIII

PA203-IA1–PA204-IA1: Questions XVIII–XX complete, 11 extracts and 8 marginal notes. Source/OCR comparison completed for this tranche. Gregory Oration 2.15–16 and Ancyra canon 10 checked; Ecclesiastes/Sirach label discrepancy disclosed. Repeated excerpts retained. Coverage: 418/554 source identifiers traversed (75.5%); 136 remain. This is translation coverage, not a final completeness certification. Earlier source gaps and citation audits remain open. Resume PA205, Locus XIX.

## T242a — opening of XIX

PA205 outline (four numbered topics), five Scripture quotations, and full Question I heading translated against enlarged scan and raw OCR. Origen heading, marginal note and extract are not yet translated; resume there and complete across PA205-IA1. Coverage remains 418 complete identifiers plus most PA205.

## T242b — XIX Questions I–III

Translated PA205 Origen through PA206-IA1 On the Holy Spirit. QI ten extract headings/eight margins (Carthage includes a separate compiler report); QII four/four complete; QIII first four/four. Enlarged scans checked against raw OCR. Origen XII.11, Cyprian Unity4, Augustine NT Sermon26 and canonical Chrysostom transmission identified; attribution and historical-number uncertainties disclosed. Coverage 421/554 complete source identifiers (76.0%), plus most PA206-IA1; 133 not fully translated. Global audits remain open.

## T243 — XIX completed

All four questions of XIX translated: QI10/8, QII4/4, QIII9/8, QIIII3/3 (extract headings/margins). QI Carthage also retains compiler report. Eight additional extracts complete PA206-IA1–PA207-IA1. Ambrose Repentance I.2.7–8 checked; Urban compressed sentence explicitly flagged. Coverage 424/554 identifiers (76.5%), 130 remaining. PA207-IA1 scan and raw OCR comparison completed; restored the explicit threefold denial in the final Augustine excerpt. Earlier global audits remain open. Resume PA208.

## T244 — opening of XX, On Baptism

PA208–PA209 complete: twelve-topic outline, full Scripture collection with all pointers and displaced labels, Question I six extracts/four margins. All three enlarged scans compared with raw OCR. Tertullian DeCorona3 and Justin FirstApology61–62/65 parallels located; historical labels retained. Exodus23 pointer unresolved; Acts17 and several Pauline labels annotated. Coverage 427/554 source identifiers (77.1%), 127 remain. Resume PA209-IA1 QII. No global completion/proof claim.

## T245 — XX Questions II and III

PA209-IA1–PA210-IA1 complete: QII nine headings/nine margins (Renatus heading contains two historical reports), QIII seven extracts/six margins. Enlarged scans/raw OCR compared; Faith to Peter page join complete. Fulgentius attribution identified; pseudo-Cyprian and pseudo-Augustine cautions retained. Basil dispositionem and Chrysostom iudicia/numeral explicitly flagged. Coverage 430/554 identifiers (77.6%); 124 remain. Resume PA211 QIIII. Global source and citation audits remain open.

## T246 — XX Question IV and opening V

PA211 through PA211-IA1 before Jerome: QIIII four extracts/four margins complete, QV first five/five. Enlarged scans/raw OCR compared and Cyprian sermon page join completed. Hilary TrinityII parallel checked; historical attributions and printed generatione disclosed. Coverage 431/554 identifiers fully traversed (77.8%), plus most PA211-IA1; 123 not fully translated. Resume Jerome heading on PA211-IA1.

## T247 — XX Question V continued

Twelve additional extracts and twelve margins translated through Ambrose On the Mysteries, bringing QV to17/17. Both page joins completed; enlarged scans and OCR compared. Jerome parallel located; infant-clause grammatical uncertainty and pseudo-Augustinian attribution recorded. Coverage433/554 fully traversed identifiers (78.2%), plus most PA212-IA1;121not fully translated. Resume Cyril heading at bottom PA212-IA1.

## T248 — XX Questions V–VII

QV complete20 extracts/19 margins;QVI complete6/4;QVII first2/2. Eleven additional excerpts through most PA213-IA1. Enlarged scans and raw OCR compared;Cyril page join completed. JustinTrypho14 and AugustineJohn5 parallels located;Cyril final clause preserved with explicit uncertainty. Coverage435/554 fully traversed identifiers (78.5%), plus most PA213-IA1;119not fully translated. Resume Augustine Merits of Sins heading.

## T249 — XX Question VII complete; VIII begun

Nine additional excerpts and nine margins: QVII now9/9 complete;QVIII first2/2. Both Augustine page joins completed; enlarged scans/raw OCR compared. MeritsI39 and TrinityXIV17 parallels located. Suspended Quamdiu excerpt preserved and flagged. Coverage437/554 identifiers fully traversed (78.9%), plus most PA214-IA1;117not fully translated. Resume Ambrose chapter4 heading.

## T250 — XX Question VIII continued

Seven additional excerpts and six margins; QVIII now9/8. Ambrose page join complete;PA215 enlarged scan and raw OCR compared. Historical Psalm86, Homily10 and CyrilBook8 references retained with cautions. Coverage438/554 fully traversed identifiers (79.1%), plus most PA215;116not fully translated. Resume Cyril catechumen excerpt.

## T251 — XX Question VIII complete; IX begun

QVIII complete13 extracts/10 margins;QIX first2/2. Six additional excerpts/four margins. Both page joins completed and scans/OCR compared. Cyprian passage independently quoted in JeromeAgainstPelagiansIII. Inungitur and plus merentur retained with notes. Coverage440/554 identifiers fully traversed (79.4%), plus upper PA216;114not fully translated. Resume Chrysostom Adam and Eve heading.

## T252 — XX Questions IX–XI complete; XII begun

Thirteen additional extracts, thirteen margins, and all six compiler pointers translated. QIX7 extracts/8 margins (one margin belongs to compiler pointers);QX5/4;QXI2/2 complete;QXII first1/1. Three enlarged scans compared with raw OCR. Augustine Baptism IV24 and Basil sermon parallels located. Adam/Eve attribution and two clauses, and Sermon14 affirmative opening explicitly unresolved. Coverage442/554 identifiers fully traversed (79.8%), plus most PA217;112 not fully translated. Resume Chrysostom Matthew heading. No final completeness claim.

## T253 — XX On Baptism complete

Final four excerpts and three margins of QXII translated, full Chrysostom page join retained. QXII5/4 complete; all twelve questions of XX translated. Enlarged scan/raw OCR compared; raw OCR on this leaf is unusable and the scan governs. Historical concordances and meditatione remain flagged. Coverage444/554 identifiers fully traversed (80.1%);110 remain. Resume PA218. Final source and citation audits remain incomplete.

## T254 — XXI opened

Six-topic outline and first five Scripture quotations translated from PA218 enlarged scan, compared with raw OCR. Printed Genesis wording and Exodus34 label retained with notes. Coverage445/554 identifiers fully traversed (80.3%);109 remain. Resume PA218-IA1 Job4. XX all twelve questions complete; global audits and final exports remain unfinished.

## T255 — XXI Scripture collection complete; QI begun

Remaining Scripture quotations and pointers retained in source order, including erroneous/displaced labels. QI first six extracts/six margins translated; full Tertullian page join preserved. Three enlarged scans compared with raw OCR; Tertullian Repentance3 parallel located. Psalm numeral provisionally read33 requires renewed close collation; Jerome compressed clause disclosed. Coverage447/554 complete identifiers (80.7%), plus most PA219-IA1;107 not fully translated. Resume Enchiridion81.

## T256 — XXI Question I complete; II begun

Six more excerpts/six margins translated, completing QI11/11 and opening QII1/1. Both Enchiridion and Decretum joins preserved. Pelagius Letter to Demetrias27 Latin parallel establishes correction to printed Jerome attribution, disclosed in footnote. Enchiridion81 parallel checked. PA220 and upperPA220-IA1 scans compared with raw OCR. Coverage449/554 complete identifiers (81.0%), plus upper PA220-IA1;105 not fully translated. Resume second Origen extract.

## T257 — XXI Question II continued

Fourteen additional extracts/fourteen margins;QII now15/15. Full Origen join and repetitions retained. Three enlarged scans/raw OCR compared. Consequential printed a divinitate corrected explicitly in brackets using Augustine’s a deviante parallel; footnote preserves printed reading. Gennadius attribution disclosed; Innocence compilation and historical chapter numerals remain open. Coverage452/554 identifiers (81.6%);102 remain. Resume PA222.

## T258 — XXI Question II complete; III begun

Ten additional excerpts/ten margins:QII16/16 complete;QIII first9/9. Enlarged scans/raw OCR compared. Jerome AgainstPelagiansI parallel checked;LactantiusVI19 parallel located. Historical numerals, pseudo-Cyprian attribution and inusta wording disclosed. Coverage453/554 identifiers fully traversed (81.8%), plus most PA222-IA1;101 not fully translated. Resume Jerome To Rusticus.

## T259 — XXI Question III continued

Eight additional excerpts/eight margins;QIII17/17 partial. Rusticus page join complete; enlarged scans and raw OCR compared. Jerome22.7 parallel located;historical numbering and difficult Rusticus/Ambrose wording disclosed. Coverage454/554 identifiers fully traversed (81.9%), plus most PA223;100 not fully translated. Resume Calling of the Gentiles.

## T260 — XXI Question III continued

Twelve additional excerpts/twelve margins;QIII29/29 partial. Calling of Gentiles page join complete; scans/raw OCR compared. ConfessionsVIII9 checked;Calling attribution and historical sermon concordances disclosed. Coverage456/554 fully traversed identifiers (82.3%), plus most PA224;98 not fully translated. Resume Nature and Grace26.

## T261 — XXI Question III complete; IV begun

Nine additional headings/eight margins. QIII37 headings/36 margins complete (Antony heading includes second anonymous-elder report);QIIII1/1. Marian exception, council decree and explanation retained in full. Scans/OCR compared;two joins complete. NatureGrace36 parallel located;printed26 and unde scimus flagged. PA225 is visibly numbered229, a new foliation error; continuous Antony join confirms sequence. Coverage459/554 identifiers (82.9%);95 remain. Resume PA225-IA1 Basil.

## T262 — XXI Question IV continued

Ten additional excerpts/ten margins;QIIII11/11 partial. Full John56 page join retained;scans/raw OCR compared. John56 parallel located;prayer attribution and historical numerals disclosed. Coverage461/554 identifiers (83.2%);93 remain. Resume PA226-IA1.

## T263–T264 — XXI Question IV completed; Question V begun

T263 adds eight excerpts/seven margins;T264 completes the full Bernard foot-washing excerpt across PA227–PA227-IA1 and adds QV first three excerpts/margins. QIIII total20 headings/19 margins complete;QV3/3 partial. Primitiis, es and In homini readings explicitly disclosed. All supplied text retained, including suspended syntax and historical attributions. Coverage464/554 identifiers (83.8%);90 remain. This is identifier coverage, not final physical-source audit. Resume PA228 IBIDEM after Augustine Psalm118.

## T265 — XXI Question V continued

Five excerpts/five margins added from PA228 enlarged scan;raw OCR unusable and not relied upon. QV8/8 partial. Coverage465/554 identifiers (83.9%);89 remain. Resume PA228-IA1 Augustine.

## T266 — XXI Question V completed; VI begun

Seven excerpts/seven margins added from PA228-IA1 enlarged scan;fragmentary raw OCR compared. QV13/13 complete;QVI2/2 partial. Untitled Augustine Book50 Chapter7 reference disclosed as unresolved. Coverage466/554 identifiers (84.1%);88 remain. Resume PA229 Basil IBIDEM.

## T267 — XXI completed

Eleven excerpts/eleven margins from PA229–PA229-IA1;full John41 join and full John49 resurrection exposition retained. QVI13/13 complete;all six XXI questions complete. John41/49 parallels located;remaining historical attributions qualified. Coverage468/554 identifiers (84.5%);86 remain. Resume PA230, next locus.

## T268 — XXII complete

Both outline questions, ten Scripture labels, QI4/4 and QII3/2 translated. Sermon11 page join complete. Mark13 actually Mark3 and PA230 printed222 disclosed. Scripture collection compared with local KJV;source wording and boundaries retained. Coverage470/554 identifiers (84.8%);84 remain plus upper PA231 translated. Resume PA231 XXIII title.

## T269 — XXIII outline and Scripture collection begun

Five outline entries and45 printed Scripture labels through Isaiah43 translated;repeated labels and Psalm32 page join retained. Canonical references compared local KJV;material source variants disclosed. Coverage473/554 identifiers (85.4%);81 remain. Resume PA232-IA1 Isaiah44.

## T270 — XXIII Scripture collection continued

53 labels added;98 total so far. Printed Romans5:1 omission of by faith explicitly disclosed, not silently supplied. All excerpts compared local KJV;raw OCR checked against enlarged scans. Coverage475/554 identifiers (85.7%);79 remain. Resume PA233-IA1 Romans5.

## T271 — XXIII Scripture collection complete

41 labels added;139 total including pure chapter pointers (some contain multiple chapter references). All canonical quotations compared local KJV;source omissions and differences explicitly retained. Coverage477/554 identifiers (86.1%);77 remain. Resume PA234-IA1 QI.

## T272 — XXIII Question I complete; II begun

QI7/7 complete;QII2/2 partial. Full Ambrose page join preserved. Origen rest reading bracketed, Hilary non habent retained, Augustine lacertos syntax flagged. Coverage479/554 identifiers (86.5%);75 remain. Resume PA235-IA1 Irenaeus IBIDEM.

## T273 — XXIII Question II continued

Fourteen excerpts/twelve margins added;QII16/14 partial. Origen page join complete;literal readings and unresolved constructions disclosed. Coverage481/554 identifiers (86.8%);73 remain. Resume PA236-IA1 Basil.

## T274 — XXIII Question II continued

Seventeen excerpts/margins added;QII33/31 partial. Jerome ex lege quotation differs Romans3:30 and is explicitly flagged. Ambrose Timothy/Oration headings remain unresolved. Coverage483/554 identifiers (87.2%);71 remain. Resume PA237-IA1 Ambrose IBIDEM.

## T275 — XXIII Question II continued

Twelve excerpts/margins added;QII45/43 partial. NatureGrace1–2 and John3 parallels located;repeated excerpt preserved. Coverage485/554 identifiers (87.5%);69 remain. Resume PA238-IA1 Augustine.

## T276 — XXIII Question II continued

Twenty excerpts/margins added;QII65/63 partial. Psalm55 and Gregory joins complete;full Cyril Numbers passage retained. De fauce literal and historical numerals flagged. Coverage488/554 identifiers (88.1%);66 remain. Resume PA240 Bernard.

## T277 — XXIII Question II complete

Sixteen excerpts/margins added;QII81/79 complete. Bernard and Fulgentius joins preserved;catchword discrepancy and Ambrose syntax disclosed. Resume PA241 QIII Origen.

## T278 — XXIII Question III begun

Twenty-one excerpts/margins translated;Origen,Basil,Jerome page joins complete. Qualifications concerning subsequent wrongdoing preserved. Historical attributions and uncertain Latin disclosed. Resume PA243 Ambrose.

## T279 — XXIII Question III complete;IV begun

QIII27/27 complete;QIV8/8 partial. Fourteen excerpts/margins added. EusebiusIII27,Chrysostom Galatians3 and EphesiansHomily5 parallel checks recorded;source omissions/variants preserved. Resume PA244 Chrysostom.

## T280 — XXIII Question IV continued

Eleven excerpts/margins added;QIV19/19 partial. Full Ambrose Jacob three-paragraph join retained. Historical locators and mustard opening flagged. Resume PA245 Ambrose.

## T281 — XXIII Question IV continued

Fifteen excerpts/margins added;QIV34/34 partial. Psalm130 and Meditations joins complete;full Simplicianus examples retained. Historical compilation attributions disclosed. Bulk T272–T280 push verified at f6f49c1. Resume PA246 Bernard.

## T282 — XXIII Question IV complete

Eleven excerpts/margins added;QIV45/45 complete. Bernard page joins and all comparisons retained. Resume PA247 QV Origen.

## T283 — XXIII complete

QuestionV9/9 complete. Whole locus: Scripture139labels;QI7/7,QII81/79,QIII27/27,QIV45/45,QV9/9. All source examples retained;historical citations remain selectively checked rather than exhaustively authenticated. Resume PA248-IA1 next locus.

## T284 — XXIV Lord’s Supper begun

Nine outline points,three Scripture labels,and QI6/6 translated. Source substantia/praesentia distinction retained. Resume PA249-IA1 Chrysostom.

## T285 — XXIV Question I continued

Thirteen excerpts/margins added;QI19/19 partial. IrenaeusV2.3 and AmbroseMysteries9 parallel checks recorded. Chrysostom sensory clause translated literally and flagged;historical anonymous locators remain open. Resume PA250-IA1 Bernard.

## T286 — XXIV Question I complete;II begun

Twenty-two excerpts/margins added;QI28/28 complete;QII13/13 partial. Full Cyprian join and all sacramental qualifications retained. Annotation on Tertullian explicitly distinguished from author’s text. Resume PA252 Epiphanius.

## T287 — XXIV Question II complete

Fourteen headings/ten margins added;QII27headings/23margins including appendix complete. Four excerpts have no separate margin. All five appendix paragraphs and relative dates retained with historical reservations. Resume PA253 QIII.

## T288 — XXIV Questions III–IV complete;V begun

QIII2/2,QIV4/3 complete;QV2/2 partial. Justin full liturgical and charity descriptions retained. Constance1415 versus relative136-year figure flagged as suggesting earlier inherited chronology. Resume PA253-IA1 Chrysostom.

## T289 — XXIV Question V complete;VI begun

Thirteen excerpts/margins added;QV8/8 complete;QVI7/7 partial. Full Jerome and Chrysostom page join retained. Persius and unusual Latin flagged. Resume PA255 Cyril.

## T290 — XXIV Question VI complete; VII begun

Fourteen excerpts and margins added. QVI10/10 complete; QVII11/11 partial. Origen page join and all repetitions retained. Resume PA256 Ambrose.

## T291 — XXIV Question VII continued

Six excerpts and margins added from PA256. QVII17/17 partial. Resume PA256-IA1 Augustine.

## T292 — XXIV Question VII continued

Seven excerpts and six margins added from PA256-IA1. QVII24/23 partial; manna excerpt has no separate printed margin. Resume PA257 Platina.

## T293 — XXIV Questions VII and VIII complete

Seven excerpts and four margins added from PA257 (printed357). QVII28/24; QVIII3/3 complete. Three council excerpts have no printed margins. Resume PA257-IA1 QuestionIX.

## T294 — Main loci body reaches END

XXIV QuestionIX complete, six excerpts/five margins, including printed TELOS. Main loci body now translated through PA257-IA1. This does not complete the volume: following indexes/supplementary matter, outstanding source audits and final PDF/DOCX remain. Resume PA258.

## T295 — Original loci/question index complete

PA258 and PA258-IA1 blank sides rechecked. PA259–PA261 first index translated in full: 24 titles and 171 numbered questions, all subordinate clauses and original folio references retained. Body-through-END bulk push verified13b2826. Subject/word index remains, starting lower PA261.

## T296 — Subject index A begun; duplicate mapped

111 rows translated, PA261 lower and PA261-IA1. PA262-IA1 visually confirmed duplicate of PA261-IA1 (Affections–Ark, catchword Arcana). Read once, then PA262 Arcana–Christi. Several obscured source references remain provisional and disclosed in index note.

## T297 — Subject index PA262

84 entries translated. PA262. All entries retained, including contrary headings about Baptism outside the Church. Carnis infirmitas triplici reference is not legible and explicitly flagged. Some blue-obscured folio numerals remain provisional. Correct index sequence is PA262 (ends Christi) → PA263-IA1 (Christi through Cicero; ends Claves) → PA263 (Claves through Creatures). PA262-IA1 duplicates earlier A-page, not a missing Christ-page.
Resume PA263-IA1, Christi incarnationis; then PA263 Claves (catchwords govern sequence).

## T298 — Subject index PA263-IA1

81 entries translated. PA263-IA1 read before PA263 by Christi/Claves catchwords. All entries retained; sack of mercy translates source saccus, not silently altered. Several small reference numerals, including Christ in heaven/on earth, descent/ascent and Christ alone as teacher, remain provisional for body concordance. No external historical claims in the index independently authenticated.
Resume PA263, Claves quomodo ministris datae.

## T299 — Subject index PA263

79 entries translated. PA263. All entries translated in printed order, with both sides of baptism/communion claims retained. Comparison references are source folios. A few blue-obscured numerals remain provisional; no source-reference completeness claim. Saving conversion duplici ratione rendered twofold manner. Page follows PA263-IA1 by Claves catchword.
Resume PA264, in Creaturis (confirm next image catchword).

## T300 — Subject index PA264-IA1

86 entries translated. PA264 is a duplicate of PA263; cleaner PA264 allowed restoration of several original printed folios in T299. PA264-IA1 continues Creaturis–Deus, translated in full. The God-containing-all clause and some blue-obscured numerals are explicitly provisional; compare base image and body passages before final index validation. Catchword Dei retained in ledger, not as an extra entry.
Resume PA265, Dei/Deus continuation; verify catchword.

## T301 — Subject index PA265

87 entries translated. PA265. All entries retained. Deus non donat peccata sed differt is provisionally literal and needs closer collation; no silent doctrinal correction. Several blue-obscured reference numerals remain provisional. Repeated Church entries remain separate, and source grammatical plural preserved in Who the Church are.
Resume PA265-IA1, ex Ecclesia continuation.

## T302 — Subject index PA265-IA1

89 entries translated. PA265-IA1. All entries retained through opening F. Blue ink obscures several final F references and episcopal references: explicitly marked provisional rather than guessed with certainty. Source question concerning paid ordination retained as a question. Original references need a final concordance pass.
Resume PA267, Fidei continuation; PA266 and PA266-IA1 are duplicates.

## Additional index sequence audit

PA264 duplicates PA263; PA266 duplicates PA265; PA266-IA1 duplicates PA265-IA1. Cleaner duplicates allowed restoration of original printed folio references, distinct from blue corrections. Resume PA267 Fidei. Working1195-page proof built before these reference corrections; refresh before delivery.

## T303 — Subject index PA267

86 entries translated. PA267. All entries retained in source order. Printed references preserved, including apparent anomalous227.a for perfect boasting; not silently harmonized. PA266 and PA266-IA1 confirmed duplicate captures of PA265 and PA265-IA1. Historical Hermes, Felix and Hippocrates claims remain source index claims, not independently authenticated.
Resume PA267-IA1, Homo continuation.

## T304 — Subject index PA267-IA1

80 entries translated. PA267-IA1. Both columns translated; all short and repeated entries retained. Blue-obscured references in the final I entries and several H entries are explicitly provisional. Source references are not harmonized to modern pagination. The living according to oneself/devil comparison retained without softening.
Resume PA268, Impoenitentes continuation.

## T305 — Subject index PA268

91 entries translated. PA268. Both columns and all apparently conflicting free-choice entries retained. Printed reference127.b for Christ fulfilling Law retained without silent correction. Canon-law and Josephus historical assertions remain source claims. Blue-obscured numerals need final source-reference audit.
Resume PA268-IA1, Liberum arbitrium non tollitur praescientia Dei.

## T306 — Subject index PA268-IA1

81 entries translated. PA268-IA1. All entries preserved, including printed290.b and99.a, which appear anomalous but are not silently corrected. Blue-obscured references explicitly provisional where unresolved. Death/Son-of-God and Moses-glorified wording retained closely; modern doctrinal paraphrase not substituted. Next catchword Nativitas.
Resume PA269, Nativitas continuation.

## T307 — Subject index PA269

79 entries translated. PA269. Complete two-column index translation with all repeated entries. Folio16.a beside154.a for slight-sin correction remains uncertain and is flagged. Small sins/great negligence follows the printed compressed entry. Sin lacking/reigning distinction retained. References still require final concordance.
Resume PA269-IA1, Peccator continuation.

## T308 — Subject index PA269-IA1

76 entries translated. PA269-IA1. All entries retained, including distinctions between original/personal sin and sin/remitted/reigning. Reference numerals obscured by blue ink explicitly provisional where uncertain. Pelican and Platonic historical items retained as source claims. Next catchword Plato leads to PT1, to be verified.
Resume PT1, Plato continuation.

## T309 — Subject index PT1

77 entries translated. PT1. All entries retained, including repeated penitence and predestination headings. Literal unsealing metaphor in repentance/repetition preserved. Source historical Plotinus and poetic claims not independently authenticated. Reference readings still require final concordance.
Resume PT2, Praescientia continuation.

## T310 — Subject index PT2

71 entries translated. PT2. Full entries retained; foreknowledge/will-power line has no visible reference and is explicitly marked. Judah/Jews wording reflects printed Iudae et Iudaeis, not silently replaced by Judas. A few blue-obscured references remain provisional. Sacramental and priestly assertions are the index text, not editorial conclusions.
Resume PT3, Salutis continuation.

## T311 — Subject index PT3

81 entries translated. PT3. Complete entries retained. Printed saints hope vain in infirmities is translated literally and flagged for body collation rather than silently altered. Scripture ubertas rendered richness. Historical scholastic-theology dating and all source references remain to be checked selectively; index translation is not citation authentication.
Resume PT4, Sensus continuation.

## T312 — Subject index PT4

78 entries translated. PT4. Full entries translated; several T references obscured by annotations explicitly provisional. Spirit substantialiter retained as substantially, not silently interpreted. Source claim that twelve apostles composed Creed retained as historical index claim, unverified. All examples in Trinity/creatures entry preserved.
Resume PT5, Trinitatis continuation.

## T313 — Subject index PT5

66 entries translated. PT5. Entire closing index page through FINIS translated, including all letter headings and short/repeated entries. Truth-wavering entry has no printed reference; marked explicitly. Latin V includes English U/W entries in source order. Ulysses numeral provisional. Translation coverage now reaches end of supplied textual witness, but physical completeness, unresolved readings/citations and final documents remain under review.
Resume Translation reaches final FINIS. PT6 inspected: blank. Complete outstanding source/citation audits and proof validation; no next body passage.

## Post-draft corrections — 13 December 2026

Corrected index death-of-Christ syntax, Iudae (Judas, dative), and visually rechecked PT3 spes una (one hope, not vain hope). Earlier tranche logs record initial draft readings and are superseded by these corrections. Whole-volume verification remains open.

## Complete-volume working proof — 13 December 2026

Rebuilt WORK-IN-PROGRESS PDF and DOCX through T313 and post-draft corrections: 1,243 PDF pages; manuscript SHA256 c9ae6f7d29626072b6f4ebc82c9b6240a0ebe2daf7fa45ccbb00ed1d6c2e1b8a. Mechanical validation: 2,600 notes, no duplicate, undefined or unused note IDs; 22 epigram and 120 body verse lines. Both original indexes included. This is not a finished edition; source gaps, count reconciliation, reference concordance and final visual proofing remain open.

PDF font inspection: every listed font embedded (Palatino, IM FELL English, and one HiraMaruPro fallback). Fallback character and visual pagination review remain pending. XVI QIIII recount confirms 43 third-level headings including Answer, hence 42 excerpts, and 44 marginal notes; source-by-source reconciliation still needed before closing the inherited discrepancy. PA168-IA1 final two QIIII excerpts rechecked against enlarged scan.

## A1 — Scripture Question IV reconciliation, 14 December 2026

Second visual comparison PA165-IA1–PA168-IA1 confirms 42 excerpts and 44 margins, all retained. Inherited 43/45 expectation withdrawn; see audit/locus-xvi-q4-reconciliation.json. Corrected the misleading Hilary III note: English follows non imprudentiae, while the print separates non in prudentiae. Historical attribution checks remain distinct from this scan/coverage audit.

## A2 — Original loci index and Basil discontinuity, 14 December 2026

Reread PA259–PA261 enlarged images and reconciled every numbered index entry with the English body: 24 loci, 171 questions on each side. The apparent extra question was the non-question heading Questions Treated in This Locus. Corrected index V folio63 to65. See audit/whole-volume-question-concordance.json.

Basil Homily on Faith §3 Greek supplies the sun comparison absent at PA70-IA1/PA71. Independently translated it in the existing gap note, explicitly as a parallel rather than recovered Musculus Latin; supplemented the broken recipient as [all]. Defect origin remains unestablished; disclosed and retained, not invented or silently repaired.

## A3 — Preliminary matter and Eucharistic citations, 14 December 2026

Second visual comparison of all PP1–PP8 completed; 22 epigram lines, full five-page dedication and complete catalogue retained. Evidence: audit/preliminary-second-comparison.json. Checked Justin First Apology65–67, Irenaeus IV.18.5 and Cyprian To Caecilius14–15,17 selectively; retained and disclosed source-specific variants rather than harmonizing them.

Export audit found two dropped index heading notes caused by the long-title formatter. Corrected preservation of original runs in subtitles; rebuild and export integrity validation required. HiraMaru fallback in prior PDF is solely two arrow characters in an editorial note; all fonts embedded.

## A4 — Export and source-evidence reconciliation, 14 December 2026

Whole export comparison: all 12,627 Pandoc source paragraphs retained in order; all 2,614 footnote occurrences retain their corresponding texts. All 31 major sections start recto; printed TOC numbers and clickable destinations agree with bookmarks. Royal trim, embedded fonts and text bounds pass across 1,244 pages. See audit/export-integrity.json (hash-bound to that build). Visual inspection of 37 rendered pages includes every major opener, both TOC pages and closing index. Fixed excessive justification in manually broken verse passages; refresh proof after subsequent text changes.

All 554 image identifiers accounted for by manuscript anchors, note references, tranche records, known duplicates or blanks: see audit/source-coverage-reconciliation.json. This does not retrospectively certify a fresh second reading of every line.

Rechecked PA195/PA195-IA1: Etiam catchword matches the second word of An etiam in Question VIII; preceding excerpt ends completely. Revised note to avoid treating this mismatch alone as evidence of missing text. PA240-IA1/PA241 reread; external Fulgentius join collation pending.

Subject index: restored the negative non in the God-containing-all entry on PA264-IA1, confirmed against folio2 verso and its margin. Confirmed Deus non donat peccata sed differt on PA265 against body and margin at folio143 recto; retained context-sensitive literal rendering and removed the provisional wording flag. Other obscured references remain disclosed. Removed two stale next-tranche statements from completed manuscript notes.

## A5 — Fulgentius join resolved, 14 December 2026

Downloaded PL65 and visually compared PDF page88, columns173D–174A, with PA240-IA1/PA241. To Monimus I.26 confirms the immediate quos damnat / ac sic appareat join. The catchword esse is anomalous but does not indicate a missing clause here. The compiler subsequently omits an intervening explanation before Vasa itaque misericordiae; the English correctly follows the printed excerpt, without importing the omitted source material. Updated corresponding note and citation ledger. Rebuild required after this note update. Latest verified bulk push ff65a89; A5 remains local until the next batch.

## A6 — Fresh sequential fidelity audit begun, 14 December 2026

Locus I Questions I–III compared again with enlarged PA1–PA5-IA1 (Question III ends above IIII on PA5-IA1). Questions I/II retain respectively 6/18 patristic excerpts and 6/17 margins; Question III retains 11 excerpts and 10 margins. Restored direct source wording in Scripture catenae where an earlier draft substituted KJV wording and relegated differences to notes: notably Exodus 3 and 34, Psalm39's past assertion, Habakkuk's future, Joel's our God, Micah's third person, and 1 Timothy's clemency. Corrected corresponding explanatory notes. Hilary On the Trinity Book2 heading confirmed visually. No excerpt or marginal note omitted. Historical attribution uncertainties remain separate and disclosed.

Resume this sequential audit at Locus I Question IIII: PA5-IA1 lower catena, then PA6 onward. QIIII English has been read but its fresh complete scan comparison is NOT yet recorded complete. Later loci retain their original tranche comparisons; these are not a completed fresh second pass. Current PDF predates A6 changes and needs rebuilding. The expanded export validator now checks actual PDF text as well as DOCX: 9,357 long body paragraphs and all 2,614 footnote occurrences passed on the preceding proof, including a separate subject-index stream for split rows. Final Z-table keep-with-next formatting was added; closing-page visual confirmation remains due.

A6 continuation: Question IIII fresh visual comparison completed through PA7-IA1: 21 separately headed extracts and 20 marginal notes retained. Restored source-specific wording in its catena (including Exodus15's repeated holiness, Numbers23's changed, Ecclesiastes8's less he finds, Job5's easily scattereth, and Romans11's thoughts). Hilary's anomalous negation remains explicitly disclosed. Next sequential passage: Locus I Question V, PA8 onward. Earlier resume instruction for IIII is superseded by this entry.

A6 completed Locus I through PA10 upper portion: Question V retains 23 extracts and 18 margins, including all thirteen Athenagoras verse lines and the two final Gregory passages. Total Locus I: 79 extracts and 71 margins. Evidence: audit/locus-i-second-comparison.json. Restored Deuteronomy8's shorter source form, Psalm56's flights/reckoning, Psalm54's nourish, and Acts17's through him/seek God. Next fresh sequential audit begins Locus II outline on PA10 lower portion, continuing PA10-IA1. Working proof rebuild 14d initiated after these changes. Historical attributions, malformed references and source variants remain explicitly disclosed; this is not completion of the whole-volume second pass.

Proof14d rebuilt and export validation passed: 1,244 pages; all source paragraphs retained in DOCX, all long body paragraphs present in PDF, and all 2,614 footnote occurrences verified. TOC numbers/destinations, recto major sections, Royal trim, embedded fonts and bounds passed. Last page visually inspected: Z heading, both entries, END and its footnote now stay together. Current proof manuscript hash: 0bbafa0f2be2abedfa2e0f9a2683163d8471ecc770989ac8aaf8dba9ba47cc33. These are complete-volume working exports, not a certified final edition.

## A7 — Locus II fresh audit begun, 14 December 2026

Compared outline on PA10–PA10-IA1, catena PA10-IA1–PA11, and Question I PA11–PA11-IA1. All eleven outline items, repeated/reference-only catena items, and Question I's nine excerpts/nine margins retained. Restored Numbers6's show/turn, Romans11's in him, 1 Corinthians8's unto him, 1 Timothy's reconciler, and Galatians' sons of God. Updated explanatory note. Fresh audit resumes at Question II, Epiphanius, PA11-IA1 lower portion onward. Current working exports predate A7; latest bulk push c592861 contains A5–A6 and proof14d checks. A7 remains local for next bulk push.

A7 continuation: Question II fresh scan comparison completed through its two council pointers on PA14-IA1. Evidence: audit/locus-ii-second-comparison.json. Two consequential unreported normalizations corrected: PA12-IA1 prints scriptum Christi (writing of Christ), so the contextual Spirit reading is now bracketed and explained; PA13 prints partibilis (divisible), contrary to Gregory Oration31.14's undivided. The probable missing negative prefix is preserved and flagged, with parallel linked in the existing note and citation ledger. Next fresh audit: Question III, PA14-IA1 middle onward. Later questions not certified by this entry.

Proof14e rebuilt after A7 corrections: 1,244 pages; manuscript hash 82581643d7a4ecedffbe7f47151bf70ec2e0287256a3544f77978a99eb634ace. Export integrity validation passed, including complete DOCX paragraph/footnote correspondence and actual PDF long-paragraph/footnote checks. Latest working PDF and DOCX therefore include A7. A7 saved locally for the next bulk push; last verified remote commit remains c592861. Fresh sequential audit resumes at Locus II Question III, PA14-IA1 middle, not at the already completed beginning of the book.

## A8 — Whole-volume second comparison and reading-edition release, 14 December 2026

Completed all remaining source ranges, including every canonical subject-index page. The root and three parallel reviewers recorded actual page comparisons separately; `audit-second-pass.py` reconciles the reports and preserves which five pages reuse the already completed fresh XVI QIIII comparison. Inventory alone is not treated as semantic review. All proposed corrections were integrated by exact unique replacement and tracked in `audit/correction-integration.json`; root corrections, final citation comparison and whitespace-only note polish have their own records.

Consequential repairs include omitted qualifiers, false OCR readings, pronouns and verb tenses, source-specific biblical wording, printed contradictions and index mistranslations. Lactantius magnum/magum, Bernard numerator/munerator and Hilary’s missing nisi were compared with external Latin parallels and disclosed rather than silently normalized. A difficult Cyril sentence is rendered by a documented provisional grammatical reading. The source’s missing Answer at XIII QVII is retained; the other 170 labels are present. Stale work-in-progress claims in editorial notes were removed.

All 202 distinct final citation URLs were checked: 195 reachable, five access blocks and two certificate failures; no confirmed dead link. This is a link-health check, not authentication of every cited passage. Exact results and the final manuscript hash are in `audit/link-health.json`.

Per-locus question reconciliation (all corresponding body pages separately covered in semantic comparison reports):

| Locus | Body questions | Original index questions |
| --- | ---: | ---: |
| Locus I. Of God | 5 | 5 |
| Locus II. God Triune and One | 11 | 11 |
| Locus III. Christ’s Incarnation and the Adorable Union of Both Natures in One Person | 6 | 6 |
| Locus IIII. Christ’s Passion, and in It the Wonderful Communication of the Attributes of the Two Natures | 4 | 4 |
| Locus V. Christ’s Resurrection and Ascension | 3 | 3 |
| Locus VI. On the Holy Spirit | 5 | 5 |
| VII. Of Creation | 5 | 5 |
| VIII. Of Angels | 6 | 6 |
| IX. On the Soul | 7 | 7 |
| X. On Man, His Life and Frailty | 6 | 6 |
| XI. On Free Choice | 5 | 5 |
| XII. On Predestination | 7 | 7 |
| XIII. On Original Sin | 8 | 8 |
| XIIII. On the Law | 7 | 7 |
| XV. On Repentance | 13 | 13 |
| XVI. On Holy Scripture | 7 | 7 |
| XVII. On the Church | 8 | 8 |
| XVIII. On the Ministry of the Word | 20 | 20 |
| XIX. On the Power of the Keys | 4 | 4 |
| XX. On Baptism | 12 | 12 |
| XXI. Actual Sin and the Remnants of Sin in the Saints after Baptism | 6 | 6 |
| XXII. Sin against the Holy Spirit | 2 | 2 |
| XXIII. Justification by Faith, without Works of the Law | 5 | 5 |
| XXIV. The Lord's Supper | 9 | 9 |

All numbered sequences, quotations and marginal notes were included in the page-level comparisons. Unresolved readings remain explicit; no assertion of exhaustive external bibliography or complete physical exemplar is made.

Final numbering correction: Pandoc/Word automatic Roman numbering had normalized a literal IIII to IV. The reading copy now escapes all247 original Arabic/Roman markers and retains each item as a separate paragraph. `audit/numbering-integrity.json` confirms the exact source/build marker sequence and zero automatic ordered lists. Rebuilt PDF:1,243 pages; all12,630 paragraphs and2,614 note occurrences pass export checks again.

Release verified: final PDF SHA256 `f401db634cb5690ef7774a77a55d7b076e84546b44e75d6717af42798bf48397`; DOCX SHA256 `c3a9817393fc5e59d98a188957a7a26793116639438f80c1639d09ad60f2f351`. Final manuscript SHA256 `ce6225514bc1cb8ccc2499ae048bf4320340953beb08b01f90a26133b64f0d65`. All24 locus openers and selected critical body pages (36 pages), plus10 front/index pages, were freshly visually inspected on this final PDF. Both source and output verification are complete within the explicitly stated scope. Final files remain git-ignored under repository policy; the master, reproducible build scripts and audit evidence are tracked.

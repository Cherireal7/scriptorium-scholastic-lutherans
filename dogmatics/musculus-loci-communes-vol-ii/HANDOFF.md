# Andreas Musculus — Theological Commonplaces, Volume II (1563)

## Current state — 15 December 2026

**Complete preliminary matter and Loci I–XXII integrated and source-compared. The volume remains incomplete.** No finished Volume II PDF or DOCX exists.

The user authorized this volume on 15 December with “lets get on it,” superseding the earlier stop after the completed Melanchthon work for this volume only. Do not reopen Volume I, Andreae, Melanchthon's completed works, Selnecker, or Flacius.

Canonical translation: **`review/musculus-loci-vol-ii-1563.md`**. The machine-readable ledger is `progress.json`. Local `work/` files are ignored staging fragments. Preliminary matter and I–XXII are now integrated; assembly hashes are in `audit/assembly*.json`. Never overwrite the canonical text from an older stage. The user has authorized finishing the entire Volume II; continue across checkpoints without seeking further permission.

## Exact continuation and active assignments

The contiguous master ends with XXII on upper PA145-IA1, *peccatum non esse superbiam*. **Next: XXIII, the Cross and Afflictions, mid PA145-IA1**. A is finishing XXIII. B is separately comparing XXV. C is independently comparing root's complete XXVI draft. XXIV and XXVII–XXIX are complete with separate comparisons. Do not duplicate active assignments.

XXVIII–XXIX are complete in staging, with separate full comparisons in their audit reports. Both original indexes are fully drafted through FINIS. The first is fully compared; the second has been compared against every primary surface and the clean same-edition Regensburg copy, with final explanatory notes being reconciled against main-text passages. The parent is assembling the finished chapters and preparing the house-format build. These later stages are not included in contiguous coverage counts.

The source-navigation audit identified true50 verso as PA50-IA3; PA50-IA1 repeats49v and PA50-IA2 repeats50r. The complete saved translation was directly compared with PA50-IA3 and corroborating same-edition Regensburg00110. No primary leaf is missing. Both cross-page joins are confirmed. True182v is PA182-IA3; PA182-IA1 repeats181v and IA2 repeats182r. The physical audit records these relationships. Clean Regensburg index surfaces431–455 clarify references obscured by blue annotations. Alternate456 repeats454; primaryPT22–PT24 are blank.

## Verified source and acquisition

Andreas Musculus (1514–1581), *Locorum communium theologicorum ... Tomus secundus: continens locos ad doctrinam operum pertinentes*. Erfurt, Georg Baumann, 1563. **Not Wolfgang Musculus.** Printed title and imprint inspected on PP1/PP3.

- Primary: [Google Books NNBBAAAAcAAJ](https://books.google.com/books?id=NNBBAAAAcAAJ), corresponding to [Munich MDZ bsb10330036](https://www.digitale-sammlungen.de/en/view/bsb10330036), shelfmark 2 Hom. 364-1/2, VD16 M7181, OCLC 633660014.
- Official catalogue extent: **[4], 210, [13] leaves**; 227 leaves, or 454 page faces by that collation. Digital inventory: **462 identifiers**, including duplicate captures. These are different measures.
- All 462 source images are downloaded and decode successfully. `audit/source-files.json` records hashes, sizes and dimensions. All 462 raw Latin OCR texts are also present. OCR is fragmentary and unreliable; source images control the translation.
- Images: `sources-original/1563-vol2-{identifier}.png` (many files contain JPEG data despite the inherited filename suffix). OCR: `sources-original/ocr-raw/{identifier}.txt`. These large local source files are git-ignored.
- The whole-inventory physical audit is complete:451distinct text-bearing surfaces, all454catalogued faces represented, six duplicate captures and two additional terminal blank captures. See audit/physical-sequence.json and .md. This inventory screening is distinct from the full saved-English/source comparisons.
- Main text ends at printed 210r. Viewer PA211/PA212 are unnumbered index pages. The chapter/question index and alphabetical index must both be translated. `audit/source-identification.md` maps all 29 loci from the original index and identifies an alternate Regensburg witness.

## Completed batch

| Portion | Preserved content | Comparison record |
|---|---|---|
| Preliminary matter, PP1–PP10 | Unique title, entire dedication dated 13 January 1563, all 28 author-catalogue entries. PP3 duplicates PP1; PP2/PP4 are blank versos. | audit/preliminaries.md |
| I. On Good Works, PA1–PA18 | All 7 outline items, all 48 labelled Scripture entries including 12 chapter pointers, all 7 questions, **191 extracts and 187 marginal annotations**. | audit/goodworks-a.md, goodworks-b.md, goodworks-c.md |
| II. On Invocation, PA18-IA1–PA33-IA1 | All 17 outline items, full Scripture collection (105 labelled reference/ibid. entries plus unlabelled continuations), all 17 questions, **138 extracts and 135 marginal annotations**. | audit/invocation-a.md, invocation-b.md, invocation-c.md, invocation-d.md |

Additional completed loci III–XXII preserve all outlines, Scripture collections, questions, extracts and marginal notes. Separate full-comparison reports are `audit/locus-03.md` through `audit/locus-22.md`; assembly hashes are recorded for each integration batch.

Integrated total: **149 questions, 1,241 extracts, 1,198 original marginal annotations**; **174,462 words including notes**, **1,380 note definitions**. Repeated note references are intentional.

**301 of 462 source identifiers traversed (65.15%); 161 remain** in the contiguous master. Later completed stages are not counted in that percentage. This is an image-sequence measure, not publication readiness.

## Audit status and limitations

Every integrated portion received a separate full comparison of the saved English against its assigned source-image range. Most second passes were by the translating agent; Invocation Questions II–IIII received an independent second-agent comparison. The detailed records identify the actual method, scope, corrections and limits. `audit/structural-validation.json` records matching footnotes, ordered source anchors and the question/ledger checks; these mechanical checks do not replace visual comparison.

Consequential historical parallels were selectively checked. Printed errors and uncertain readings remain visible in the notes, including missing negatives, anomalous titles, reference numbers and difficult words. **Do not silently harmonize Musculus's text with a modern Bible or patristic edition.** His own abbreviations and cross-references are preserved rather than filled out with invented or imported text.

See `audit/OPEN-ISSUES.md` and the tranche reports. Identification of every historical intermediary edition or attribution is not claimed. Exhaustive external bibliography should not indefinitely delay a faithful translation when unresolved references are disclosed.

## Remaining work and verification

Finish XXIII and the separate comparisons of XXV–XXVI and integrate the already drafted final chapters and indexes; assemble the completed source-order/completeness audit and whole-volume comparison records; consolidate consequential citation checks; then prepare and verify the complete house-format PDF and editable DOCX, including contents, footnotes, pagination and fonts. No final export or whole-volume completion is claimed now.

Run `python3 validate-progress.py` after updating the canonical master and ledger. `acquire-source.py` resumes image acquisition; `prepare-source.py` generates missing raw Latin OCR using the trained data beside the existing Volume I source directory. Reacquisition/OCR is unnecessary for the present local copy.

Work in substantial tranches, record exact source boundaries and unresolved readings, and push accumulated progress to GitHub in bulk. Necessary model credit: **Astra**.

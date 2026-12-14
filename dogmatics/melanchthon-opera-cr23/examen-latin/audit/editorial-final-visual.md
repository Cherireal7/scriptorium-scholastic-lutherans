# Final editorial and visual check of the sendable edition

Reviewed 14 December 2026. No changes were made to the master, build script, PDF, or DOCX by this reviewer.

## Artifact

- Final PDF: `review/Melanchthon-Examination-of-Candidates-for-Ordination.pdf`.
- Final SHA-256: `424613871a4234d1b590fb4bc1e94b34576ee2d338bc55a1153771eceea2c634`.
- Final extent: **143 physical pages**; Arabic pagination begins with the introduction on physical page 5 and ends at printed page 139.
- Comparison artifact: `review/archive/Melanchthon-Examination-of-Candidates-for-Ordination-Review.pdf`, 142 physical pages, SHA-256 `9e6e99a8fcc13e792975da71220fb9b2c4b8449a341dbbf1eaf2c9c52946cadc`.

The clean final PDF was inspected after `audit/build-review.json` identified it as the completed build. The old comparison PDF remained available and unchanged throughout inspection; it was subsequently moved into review/archive alongside its DOCX.

## Final editorial copy check

The final introduction and all ten added T18/T19 notes were read together with their body anchors and the two supporting source reports. The introduction accurately limits the volume to CR XXIII, columns 1–102, including the two appendices and omission notices; the separate German work and the items omitted by the CR editor are clearly accounted for. It does not imply a complete collation of the 1570 edition or an independently certified critical edition.

The new notes distinguish identified passages, condensed formulations, doctrinal comparisons, and unresolved exact attributions. The Augustine/Hilary note does not silently substitute Hilary as the source of Melanchthon’s saying. The two explicitly unresolved Cyprian and Chrysostom notes state a present evidential limit without promising a later drafting stage. The Origen note identifies Rufinus’s Latin version and distinguishes the biblical chapter from the commentary book. The Cyril and Lombard notes attribute the formulation or criticism to Melanchthon rather than endorsing it as an editorial finding.

All ten new anchors occur beside the relevant sayings or cited passages. The Greek-etymology and Beth-horon notes no longer promise future checking. The *missa* note separates the attested Cyprianic noun from Melanchthon’s proposed explanation of the liturgical formula. No drafting placeholder, contradictory editorial status claim, or misplaced new note was identified.

## Comparison and visual coverage

Every page in both PDFs was rendered with PyMuPDF at 1 pixel per PDF point for a pixel comparison. **Ninety-one pages were pixel-identical. Fifty-one existing pages changed, and physical page 143 was added.** The changed/new physical pages are:

3, 4, 6, 13, 14, 15, 21, 27, 38, 41, 43, 44, 48, 50, 53, 55, 58, 60, 62, 68, 70, 72, 74, 76, 79, 86, 91, 93, 94, 95, 101, 104, 108, 109, 116, 117, 118, 120, 125, 126, 127, 129, 131, 132, 133, 134, 137, 139, 140, 141, 142, 143.

All **143 final pages** were visually inspected in twelve contact sheets, each 1760 × 2052 pixels, with four columns and three rows of labeled page thumbnails. The inspected ranges were **1–12, 13–24, 25–36, 37–48, 49–60, 61–72, 73–84, 85–96, 97–108, 109–120, 121–132, and 133–143**. This includes every changed page, all section endings and blank versos, both appendices, and all endnotes.

Twenty-one selected pages were additionally viewed as enlarged full-page renders at **1.8 pixels per PDF point**:

**3, 4, 6, 13, 14, 43, 44, 60, 62, 74, 79, 126, 132, 133, 134, 137, 139, 140, 141, 142, 143.**

These enlarged inspections cover every changed front-matter page; every final endnote page; all ten new note anchors; the changed Appendix II opening; and the body pages with changed wrapping. A comparison of body text lines with small superscript spans excluded identified line-wrap changes on physical pages **43, 74, 132, and 133**. All four received enlarged visual inspection. Other body-page differences concern the new or renumbered note references and their immediate spacing rather than a changed sequence of body lines.

Temporary contact sheets, enlarged renders, and comparison data are in `/tmp/examen-editorial-final/`; the final PDF hash above identifies the inspected deliverable independently of these temporary files.

## Findings

- No clipped text, overlapping elements, visible missing-glyph boxes, broken note numbers, or detached headings were identified.
- The revised title and copyright pages are legible and consistent with the clean edition. The requested Astra credit is present.
- The revised introduction fits on its existing two pages. The contents remain legible, and the body and appendix opening positions are unchanged.
- The added superscripts remain distinct from the surrounding text. Enlarged Greek examples and Greek in the endnotes render with readable accents and breathings; no visible collision was found.
- The limited reflow on pages 43, 74, and 132–133 introduces no new stranded heading or label. Continued prose across a page boundary is intact. The earlier “Again:” repair remains visible in the all-page inspection.
- The endnotes now occupy physical pages 139–143. All 58 occurrence-level notes render in sequence. Repeated note text reflects repeated references in the source master, not a missing-note or accidental duplication failure. The final page ends cleanly with notes 57 and 58.
- Short chapter endings and blank versos remain consistent with recto section openings; they do not indicate omitted text.

**Result: the final editorial-copy and visual-layout checks passed; no unresolved defect was identified in the inspected scope.**

This is a final rendering and editorial-copy inspection with enlarged targeted checks, not a fresh word-by-word translation audit or external scholarly certification. The build report separately records normalized text coverage, margins, links, fonts, native endnote relationships, and pagination checks. The source-identification reports preserve the remaining limits on exact historical attributions.

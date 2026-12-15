# Andreas Musculus — Theological Commonplaces, Volume II (1563)

## Completed — 15 December 2026

**The complete English reading edition is finished: 796-page PDF and editable DOCX.** The original title, dedication, author catalogue, all 29 loci and 209 questions, and both original indexes through FINIS are retained. No translation or publication task remains for this volume.

- [Finished PDF](review/Musculus-Theological-Commonplaces-1563-Vol-II-English.pdf)
- [Editable DOCX](review/Musculus-Theological-Commonplaces-1563-Vol-II-English.docx)
- Canonical manuscript: `review/musculus-loci-vol-ii-1563.md`
- Delivery copies: `/Users/cheri/Documents/Scholastic-Lutherans/translated-pdfs/dogmatics/`
- Current hashes, build and verification records: `audit/release-manifest.json`

The manuscript contains **275,186 words including apparatus; 1,766 extracts; 1,700 translated marginal annotations; 1,937 distinct note definitions used at 1,954 references**. Both original indexes are retained:29 titles and 209 numbered questions in the first, and1,487 subject entries in the second. Original index references remain source folios, not English pages. The subject index follows the source's Latin alphabetical order under translated English entries.

## Verified source and physical completeness

Andreas Musculus (1514–1581), not Wolfgang Musculus: *Locorum communium theologicorum … Tomus secundus: continens locos ad doctrinam operum pertinentes*. Erfurt, Georg Baumann,1563. Title and imprint directly inspected.

Primary: [Google Books NNBBAAAAcAAJ](https://books.google.com/books?id=NNBBAAAAcAAJ), corresponding to [Munich BSB bsb10330036](https://www.digitale-sammlungen.de/en/view/bsb10330036), shelfmark2Hom.364-1/2, VD16M7181, OCLC633660014. Official extent: **[4],210,[13] leaves**, or454 catalogue faces.

All 462 digital identifiers were acquired and visually classified: **451 distinct text-bearing surfaces, three catalogued blank faces, six duplicate captures and two additional terminal blanks**. All454 catalogued faces are represented. No missing text-bearing primary surface was found. `audit/physical-sequence.json` records the exact map and misfoliations; inventory screening is distinct from the full text comparisons.

Primary PA50-IA1 repeats49v, PA50-IA2 repeats50r and PA50-IA3 is true50v. Likewise PA182-IA1 repeats181v, PA182-IA2 repeats182r and PA182-IA3 is true182v. The correct primary surfaces and joins were compared, with corroboration from Regensburg BSB bsb11059676, another copy of the same edition. Its cleaner index surfaces resolve printed references obscured by later blue annotations. Main text ends at 210r; viewer PA211/PA212 are unnumbered index pages; PT21 ends FINIS; PA210-IA1 and PT22–PT24 are blank.

Local source images and raw OCR: `sources-original/1563-vol2-{identifier}.png` and `sources-original/ocr-raw/{identifier}.txt`;462 of each. Images govern; OCR was only an aid. Large images and local staging fragments are ignored by Git. The canonical translation, audit reports and build scripts are tracked.

## Translation and citation audit

Every section of saved English received a separate full comparison against its assigned printed surfaces, including headings, complete quotations, repetitions, margins, reference-only directions and page joins. Most second passes were by the translating agent. Invocation Questions II–IIII and Loci XXVI–XXVII also received independent separate-agent comparisons. XXIII's 43 surfaces were divided into three disjoint comparison ranges:11 by root,10 by another reader,22 by its translator.

`audit/second-pass-coverage.json` maps every one of the 451 distinct text surfaces to a full comparison report and verifies the assembled later-stage bodies and notes. Early normalization is recorded in `audit/assembly.json`; later integrations in `audit/assembly*.json`. Reports are preliminaries.md, goodworks-a/b/c.md, invocation-a/b/c/d.md, locus-03.md through locus-29.md, index-loci.md and index-subjects.md. Their earlier references to pending assembly are historical; this completion record supersedes them.

Consequential historical and biblical parallels were selectively checked. Printing errors, difficult readings and attribution discrepancies remain explicit in reader-facing notes. **Not every historical intermediary, author attribution or original index target has been authenticated.** These disclosed bibliographical limits do not represent omitted translation. See `audit/OPEN-ISSUES.md` and the detailed reports. Do not silently substitute a modern Bible or later patristic wording for Musculus's print.

## Publication verification

House format: Royal 6.14×9.21in, Palatino 11pt body,9.5pt notes, IM FELL English display titles, red section headings, mirrored margins, recto major openings, running heads and English page numbers. The modern contents is expanded and linked. Long headings retain their entire source wording in subtitles. Necessary model credit names Astra.

`validate-progress.py` passes:29 loci,209 questions,451 distinct source anchors, no undefined/unused/duplicate footnotes. `audit-second-pass.py` passes against the final manuscript. `validate-exports.py` passes against the final 796-page exports: all 7,181 reading-edition paragraphs preserved in order, all 1,954 note occurrences preserved at their references, PDF body and note text verified,35 major sections on rectos, all contents numbers and destinations matching bookmarks, correct trim, embedded fonts, no clipped or replacement-character text.

The reading edition joins 160 continuing sentences interrupted only by hidden scan-page boundaries. `audit/paragraph-page-joins.json` records the reviewed contexts; the build asserts no visible non-whitespace text changed. Canonical scan anchors remain intact. Visual review corrected adjoining note calls, a stranded author heading and an internal note identifier. `audit/visual-review.md` records the exact sample and its limits; it does not claim every English page was visually inspected.

Rebuild: `python3 build-preview.py --reading-edition`, then `/tmp/cr23-pdf-tools/bin/python validate-exports.py` (PyMuPDF required). This local audit workflow uses the retained source/staging materials. Keep final PDF/DOCX names easy to identify; obsolete partial review exports have been removed.

## Scope and next work

Volume II is complete. Volume I was completed separately as a 1,243-page edition; together these close this two-volume1563 work. The user's 15 December authorization superseded the earlier stop after Melanchthon only for this volume. Do not automatically begin another book. Leave Flacius, Selnecker, Andreae, Volume I and completed Melanchthon works untouched. The broader queue is recorded in `shared/translation-status-2026-12-14.md`. GitHub updates are batched; no permission is needed for the already-authorized final bulk push.

# Latin Examen — continuation state

## Current result
Complete first translation draft of the Latin Examen as printed in CR XXIII, cols.1–102, including both appendices and the editor’s omission notices. Master: `review/examen-latin.md`, approximately 43,500 words including introduction and notes. All 102 column markers occur once in order. The early Greek/OCR gaps have been filled from scans. No awaiting-translation placeholders or undefined notes remain.

The user requested large autonomous batches while asleep. The translation was carried through to the end rather than stopping at a page boundary. Do not ask for permission to continue the already authorized review work.

## Scope
Separate English volume of the Latin Examen. Bindseil’s prolegomena CXI–CXXVIII are summarized in the Translator’s Introduction. German Examen remains deferred. Marriage and Definitions are omitted by the CR editor as duplicates of CR XXI; his omission notices are translated, not silently filled from another volume. Other works in CR XXIII have not been started in this volume.

## Source
`../sources-original/cr23.pdf` is now complete: 30,265,291 bytes, 465 pages, validated with pdfinfo. OCR: `../sources-original/cr23.txt`. Full IIIF scans 87–119 plus earlier scans remain in `../sources-original/iiif/`. Local readable PDF renders are in `../sources-original/pdf-pages/`. Do not use the early absolute-coordinate crops of 120ff; use `N-read.png` or `N-full.png`. PDF one-based page N = IIIF N = BookReader n(N-1); body starts N76; first column = 2*(N-76)+1. Prolegomena N67–75.

## Completed checks
- Source pages displayed/read for all text; opening cols.1–14 repaired against complete local scans.
- Consecutive columns, footnote references/definitions, no translation placeholders: `audit/structural-check.json`.
- Reproducible local KJV wording index: audit/check-kjv.py produces audit/kjv-quotation-index.json. All 186 explicit italic quotation occurrences have candidate wording matches; punctuation/case ignored, ellipses matched in order. This is NOT a complete Scripture/reference audit.
- Second source reading completed for all cols.1–102. Corrected Isaiah 53:11 paraphrase at col.51, John 17:3 construction at col.82, and Shepherd paraphrase at col.94; preserved source deviations with notes.
- Introduction summarizes the printed bibliography rather than claiming a fresh historical investigation.

## Still required before a publication claim
1. Second image-to-translation reading of all cols.1–102 is documented in audit/image-check.md. Translator self-checking is not an independent audit; independent review remains outstanding.
2. Complete Greek letter/diacritic collation throughout. The col.10 poetic quotation is now identified as Pindar, Pythian 4.139–140; corrected ἐπίβδαν and its translation, retaining the CR variants (T13-verse).
3. Resolve or retain explicitly as textual doubts: col.77 auxilium/exilium (T9-exile), col.84 Nec habet prohibitionem (T9-prohibition), col.98 supplied non (T12-reign); compare another printing where possible.
4. Ink-damaged readings in cols.33 and 36 were rechecked in the same scan; confirmation from another copy and review of all supplied readings remain necessary.
5. Complete KJV/reference pass, including nonitalic paraphrases, combined quotations, Psalm numbering and printed errors. Local reference: shared/kjv.json.
6. Patristic attribution checks have identified the two Vigilius passages (Contra Eutychetem IV.5 and V.15) and the Ambrosiaster commentary behind Appendix II and its shorter quotation. See audit/patristic-sources.md and notes T11/T15. Other attributions, historical names and Greek etymologies remain open; source claims must not be silently rewritten as modern facts.
7. Publisher/apparatus notice verified on PDF page 21 (printed XIX–XX): critical notes omitted at the publisher’s command to accommodate more works. Introduction updated.
8. A 155-page review PDF is built with front matter, contents, running heads, and endnotes. Rebuild with `python3 dogmatics/melanchthon-opera-cr23/examen-latin/build-review.py` from the repository root; this preserves the authoritative master. See audit/build-review.json. Visual spot checks covered title, contents, body, Greek verse and endnotes; body font verified as Palatino 11 pt. Final recto openers, front-matter pagination, comprehensive page review and DOCX remain pending. Do not label this review draft print-ready.

## Workflow
Use `shared/translation-pipeline.md`, `shared/formatting-standard.md`, `shared/editions.md`, `shared/terms.yaml`, and `TRANSLATOR-BRIEF.md`. Preserve the source’s theological distinctions. KJV when source agrees, source wording otherwise; printed references with explanatory notes. Required model credit, if used, names Astra. The separate memory `reference-scholastic-lutherans-workflow` was not located and has not been read. Detailed progress history is in `audit/image-check.md` and `audit/continuation-history.md`.

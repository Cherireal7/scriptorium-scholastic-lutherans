# Final export and layout review

14 December 2026. Final PDF: 305 physical pages. SHA-256 `d3f7ca8cff0925255e7920a2862442a0652e628809bff23c6d628455de493679`. Master SHA-256 `940942fecd9a664abf79475ee6aaf7d80b88f1518c32629e0ae965a38e8c06d4`.

The final build passed complete text-retention checks: 532,512 normalized alphanumeric characters, including source numbers and note labels, matched the Pandoc source. Exact Unicode survived DOCX body and note conversion. All 175 endnotes are linked. All 26 contents destinations match headings; printed folios are consistent, major sections open on rectos, and all PDF fonts are embedded. No text exceeds page bounds or mirrored margins, and no missing-glyph markers were found. Full results are in build-review.json.

The parent visually inspected title page 3, final contents page 7, and every page containing Hebrew: 20, 21, 30 and 52. Greek, Hebrew pointing and right-to-left word groups render legibly. Composite Hebrew glyph positioning causes duplication in extracted text, but the printed letters are not visibly duplicated. Logical Hebrew is separately preserved in DOCX. The long heading on page 183 was also inspected. These are physical page numbers, not printed folios. All four Hebrew-page renders from the previous verified build and the final build were byte-identical; the final images were reopened visually.

Contents paragraph spacing was reduced from 5 to 3 points to prevent the final Endnotes entry from sitting alone on a second page. All 26 visible titles and numbers were matched against the heading-page report. Page 8 is the intentional blank verso before Sturio’s dedication on page 9. The adjusted contents page was visually checked.

A separate reviewer inspected pages 1, 5, 9, 17, 165, 183, 283, 289, 291, 293, 299 and 305; see independent-layout-sample.md. This is representative visual review plus whole-PDF mechanical coverage, not a claim that every page was visually read. No layout defect remained in inspected pages. Source fidelity and unresolved historical citations are documented in the translation audits.

Git whitespace checks found only deliberate Markdown two-space line breaks. `git -c core.whitespace=-blank-at-eol diff --check` passed.

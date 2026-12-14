# Independent PDF layout sample

Reviewed 14 December 2026. Result: **no visible clipping, text overlap, missing-glyph boxes, or unreadable text found on the twelve sampled pages**.

PDF: `review/Melanchthon-Explanation-of-the-Nicene-Creed-1561-English.pdf`, 305 physical pages.

Final PDF SHA-256: `d3f7ca8cff0925255e7920a2862442a0652e628809bff23c6d628455de493679`.

Each page below was rendered separately with Poppler `pdftoppm` to a PNG with a maximum dimension of 1,800 pixels and visually inspected at full-page size. Page numbers in the first column are **physical PDF page numbers**, not the printed folios.

| Physical page | Printed folio | Material inspected and result |
| --- | --- | --- |
| 1 | None | Cover: author, English title, Latin title, and date are centered, legible, and comfortably inside the page. |
| 5 | 1 | Translator’s introduction: heading and body fit; italic titles, punctuation, and final lines are readable. |
| 9 | 5 | Dedication opening: running heading, two-line title, italic introduction, English body, and embedded Greek display correctly. |
| 17 | 13 | Main-text opening: title, edition statement, “Of God” subheading, and body have clear separation and intact margins. |
| 165 | 161 | Long “Answers to Arguments” heading wraps cleanly over three lines; numbered subsection and body remain readable. |
| 183 | 179 | Long “Propositions” heading wraps cleanly over five lines; subsections I–III are separated and visible. |
| 283 | 279 | Long rewards-and-punishments heading, polytonic Greek quotations, superscript note marker, and body fit without overlap. |
| 289 | 285 | “On Sin” opening: heading and dense prose remain readable through the last visible line. |
| 291 | 287 | Bibliographical appendix opening: long heading, subtitle, italic quotations, colophon, signatures, and note marker fit. |
| 293 | 289 | Endnotes opening: heading, separator, numbered notes, hyperlinks, italic text, and Greek are readable. |
| 299 | 295 | Continuing endnotes: running heading, separator, note numbers, and dense text fit; the final note continues normally at the page break. |
| 305 | 301 | Final endnotes: opening continuation and notes 165–175 are readable; note 175 ends completely above the footer. |

Body and note text stay inside their page margins on these samples; visible footers are separated from the text. Large headings occupy substantial space but do not collide with adjacent content or run off the page.

## Final rebuild verification

The first visual inspection used PDF SHA-256 `1b8a2c377616eba0ef84a16dfa21b697beac17802c1624c5f0bec632299574ee`. The publisher subsequently adjusted the contents-entry spacing and rebuilt the PDF, producing SHA-256 `f62c6f538413a35454fb40796ebb34bfc295c69fde524ee58038f70d2e906b83` before the final page-label save. This reviewer rendered all twelve sampled pages again after that rebuild, and once more after the page-label save, from the final hash above. **Every PNG in both comparisons is byte-for-byte identical to its visually inspected counterpart.** The final PDF hash was unchanged before and after the last render operation, so the sample was not taken across a changing file.

This is a limited visual sample, not an exhaustive review of all 305 pages. The contents pages and Hebrew samples were assigned to the parent reviewer and are not certified by this record. Text-stream equality and translation fidelity are covered separately; this audit does not replace those checks.

# Assembly and source-comparison review

14 December 2026. The complete body was translated in three adjoining ranges, each receiving a translator’s first and separate second image reading. Each finished range was then independently compared, in full, against every assigned image by a different agent. The original preface and editorial appendix were separately translated by the assembling editor and independently read against all their images by other agents. These are recorded agent reviews, not independent human scholarly certification.

## Scope and joins verified

The assembling editor inspected the first body image 174, both joining images 198 and224, and final image 248, as well as the editorial images 172–173 and the supplementary preface images 311–313 from CR VII. The specific cross-tranche joins were read again against the corrected English after the independent reviews:

- A ends in col.246 at *Imo Ecclesia et petit beneficia, et agit gratias*, “On the contrary, the Church both asks benefits and gives thanks.” B immediately begins **Of the Cause of Sin, and of Contingency**. The preceding Abigail passage, sleep of the Lord, invocation and Stoic comparison are retained. Col.246’s anchor occurs only in A.
- B ends in col.297 after the paragraph which leaves ceremonial and civil laws to discuss the moral Law indicating sin in all mankind at all times. C immediately begins **Of the Decalogue**. The preceding 1,542-year reckoning and its note are retained. Col.297’s anchor occurs only in B.
- C ends with the full discussion of Christ’s sorrow and the concluding exhortation, followed by **Τέλος θεῷ δόξα** and its English rendering. The following CR work has not been appended to this book.

All 150 numbered body columns 197–346 are represented once and in order. The complete original preface has its own five anchors 575–579. The complete CR bibliographical introduction has paired anchors 193–194 and195–196 and is identified as nineteenth-century editorial matter. No neighbouring letter was included in the original preface. The source’s excerpt of that preface remains in the editorial appendix as printed.

## Accepted corrections

The final master incorporates the frozen inputs identified in `assembly-inputs.json`. The translators’ second-pass changes are recorded in `translation-a.md`, `translation-b.md` and `translation-c.md`. Superseding independent findings are in `independent-a.md`, `independent-b.md` and `independent-c.md`.

The independent A reviewer corrected the Greek case at 217 and the distinction between the Spirit and created knowledge at 233. B required no further correction in its independent comparison. C’s independent review corrected fourteen local passages, including a missing Acts chapter reference, an unintended negation, the physician’s false claim, the qualification “when able,” David’s commander, Gospel promises, and precise predicates and tenses in the concluding Christology. All were accepted against the source images and incorporated before final export.

The original-preface review found no omitted or materially mistranslated clause. The editorial-introduction review confirmed all its bibliographical paragraphs and seven original source notes; an eighth note is explicitly the translator’s. Their independent reports record those checks and unresolved external references.

## Assembly and presentation

The complete opening title is retained as a concise main title plus its full translated subtitle. Footnote definitions were moved to one end block without changing their references or content, and the exporter makes them native linked DOCX/PDF endnotes. There are 106 unique notes and 106 occurrences. Known volume/part/folio-label spacing was regularized. The authoritative master contains 72,974 whitespace-delimited words including introduction, source anchors and notes.

An early proof made before the last source-reading corrections broke the sentence at the col.239 anchor. The final assembly uses A’s corrected inline anchor: “Faith and invocation … are greatly hindered by these.” The structural check also flags any standalone source-column marker followed by a lower-case continuation; none remains. The early proof’s compressed Scripture references were also corrected in the final source inputs. The proof report is retained as a record of findings, not final approval.

No body paragraph, quotation, numbered/ordinal argument or heading was found missing after the complete independent comparisons. This conclusion concerns the identified CR text. It does not claim a fresh collation of every sixteenth-century impression or exhaustive verification of every historical citation. Reader notes disclose the retained printed anomalies and unresolved citations.

## Production verification

`build-volume.py` generates the editable DOCX and PDF from the authoritative master. It checks body-and-note alphanumeric sequence, including source numerals and generated note labels, contents targets, page folios, trim, mirrored margins, recto sections, document metadata, package relationships, font embedding, and text bounds. The one pointed Hebrew word is checked separately as exact logical DOCX text and by actual PDF image inspection: shaped glyph extraction is visually ordered and duplicates a character code even though the displayed word is correct. This limited exception is explicit in the build report and visual review; the rest of the alphanumeric sequence matches exactly.

The final master and exports are identified by `release-manifest.json`. See `visual-review.md` for the final visual coverage and verdict. DOCX contents numbers are generated for this build and must be rebuilt after editing; the fixed PDF supplies the verified pagination.

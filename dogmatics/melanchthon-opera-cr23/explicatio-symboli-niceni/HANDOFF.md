# Explanation of the Nicene Creed (1561) — completed English edition

Completed 14 December 2026. Philip Melanchthon’s *Explicatio Symboli Niceni* was completed in 1557 and first published posthumously by Johann Sturio in 1561. It is distinct from the finished 1550 Cruciger–Melanchthon *Enarratio*. Do not merge or restart either text.

**Stop after this book, at the user’s request. Do not start the next work. Flacius remains untouched.**

## Final deliverables

- [PDF](review/Melanchthon-Explanation-of-the-Nicene-Creed-1561-English.pdf) — 305 pages.
- [Editable DOCX](review/Melanchthon-Explanation-of-the-Nicene-Creed-1561-English.docx).
- Both are also saved in `/Users/cheri/Documents/Scholastic-Lutherans/translated-pdfs/dogmatics/`.
- Authoritative text: [review/explicatio-symboli-niceni.md](review/explicatio-symboli-niceni.md), 114,571 whitespace-separated words including 175 linked notes. The exports use native endnotes.
- Exact hashes and sizes: [progress-ledger.json](progress-ledger.json).

## Source and audit

Source: *Corpus Reformatorum* XXIII, H. E. Bindseil, Brunswick, 1855. All 230 body columns, 355–584, Johann Sturio’s dedication, 349–354, and Bindseil’s bibliography, 347–348, are translated, including the original bibliographical notes. Primary PDF pages 249–367 supply 119 images. The clipped column 494 was fully recovered from a second scan of the same edition; its title and column numbers were checked. See [source-manifest.json](audit/source-manifest.json).

Every translated column has two recorded image readings and a comparison against the saved English. The final 24 columns were freshly read twice to resolve an inherited audit-log gap. A separate reviewer checked all four preliminary pages. The parent independently compared eight complete body images and two chunk-join contexts. This is a complete translator/agent source comparison with independent sampling, not an independently certified human scholarly edition.

Numbered arguments, repetitions, Greek and Hebrew, quotations, historical judgments and printed citation discrepancies are retained. Final corrections include προσέταξεν in the dedication, Greek inflections, omitted short passages at columns 573–578, and Abdemelech at 581. The joins at 430/431 and 506/507 are complete and nonduplicated. The main text reaches its original FINIS; the editor’s bibliography follows separately.

## Export verification and limits

All 230 body anchors occur once in order, and all 175 notes resolve. Complete DOCX body and note Unicode matches the Pandoc source. The PDF’s entire normalized alphanumeric stream, including source numbers and note labels, also matches; Hebrew is separately verified logically in DOCX and visually in PDF. All 26 contents entries and links, printed folios, recto section openings, mirrored margins, text bounds, embedded fonts and DOCX relationships passed verification.

Exact visual-review sampling is in [final-layout-review.md](audit/final-layout-review.md). House trim is 6.14 × 9.21 inches, with Palatino body text and IM FELL titles. The model assistance credit names Astra.

External historical, classical and patristic checks are selective. Unresolved quotations, historical claims, attribution problems and the unusual publisher spelling remain disclosed in the notes. No exhaustive bibliography or fresh collation of a surviving 1561 printing is claimed. Descriptions of early topic indexes, errata and marginal annotations are translated; absent early-printing leaves have not been invented or reconstructed.

## Rebuild and continuation

Run `python3 audit/check-structure.py` and `python3 build-volume.py` here. The build does not rewrite the master. DOCX contents page numbers reflect this build; rebuild after editing. `work/*.md` are frozen translation inputs. `assemble.py --replace-staging-master` replaces the master and reconciles the two source-checked joins; preserve any later master edits in the inputs before using it. Obsolete preliminary-only WIP exports have been removed.

The final PDF was sent once to Telegram Saved Messages and visually confirmed as uploaded, with no pending indicator. See [telegram-delivery.md](audit/telegram-delivery.md). Translation, build scripts and audit records are included in the final bulk GitHub backup. No next book was started.

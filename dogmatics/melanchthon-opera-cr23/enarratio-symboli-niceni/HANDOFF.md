# Enarratio Symboli Niceni — completed translation and source review

Updated 14 December 2026. This is the **1550 Exposition of the Nicene Creed**, begun by **Caspar Cruciger** and continued by **Philip Melanchthon**. It is a separate work from the later 1561 *Explicatio*. Do not restart it or append that later work to this volume.

## Authoritative files

- Master: `review/enarratio-symboli-niceni.md`.
- PDF: `review/Cruciger-Melanchthon-Exposition-of-the-Nicene-Creed-1550-English.pdf`.
- Editable DOCX: the same stem with `.docx`.
- Rebuild: `python3 build-volume.py`; verify structure with `python3 audit/check-structure.py`.

The complete master contains **72,974 whitespace-delimited words** including introduction, notes and source markers. All **150 body columns, 197–346**, occur once in order. The complete original preface, CR VII 575–579, and the full nineteenth-century bibliographical introduction, CR XXIII 193–196, are included and distinguished. There are **106 linked native endnotes**. No body translation remains to be added to this work.

The verified build has **207 physical pages**, Royal 6.14 × 9.21 inches, Palatino 11-point body, IM FELL titles, mirrored margins, recto major sections, linked contents and matching printed folios. Final artifact hashes and visual coverage are recorded in `audit/release-manifest.json` and `audit/visual-review.md`. The library copies belong in `/Users/cheri/Documents/Scholastic-Lutherans/translated-pdfs/dogmatics` and must match those hashes.

## Exact source

The body follows *Corpus Reformatorum* XXIII, H. E. Bindseil, Brunswick, 1855, cols. 197–346, supplied as `../sources-original/cr23.pdf` from `https://archive.org/details/corpusreformato03melagoog`. Bindseil says he reprints Peucer’s 1562 Wittenberg collection, part I, fols. 388a–442b. Thus 1550 identifies the original work, while the present source is its CR transmission from 1562. The body occupies one-based PDF pages 174–248.

CR XXIII omits the complete original preface and refers to **CR VII**, not VI. The full preface was recovered from CR VII, Karl Gottlieb Bretschneider, Halle, 1840, no. 4704, cols. 575–579, dated **25 April 1550**. Images 311–313 of `corpusreformato20melagoog` supply the text; leaf 8 verifies the volume and imprint. The next letter is excluded. The complete editorial account on CR XXIII 193–196 appears as an appendix, including its repeated excerpt and all original notes.

## Audit status and limits

Every body source image received a translator’s initial reading, a separate second reading against the English, and a complete independent comparison by a different agent. The preface and editorial appendix also received complete independent image comparisons. Exact joins and accepted corrections are documented in `audit/assembly-review.md`. The final master includes all accepted independent corrections; the earlier hashes in translator reports are superseded by the independent reports and final assembly manifest.

Consequential Scripture and historical references were checked as recorded in `audit/source-and-citations.md` and the tranche reports. Printed anomalies remain visible with explanatory notes: the Irenaeus conflation, Gregory/Eusebius attribution difficulty, sun standing still for three days, biblical reference mismatches, *fuisse immutabile*, Pompeius Atticus, the Ephesus year 433, and the smoke/fire analogy. Some classical, patristic and bibliographical loci remain unverified or edition-dependent. There is no claim of exhaustive external bibliography checking or a fresh critical collation of every early printing. The source’s mention of 378 annotations in 1562 is not treated as proof that CR reproduces all of them.

The export check verifies the entire normalized alphanumeric body-and-note sequence, including source numbers and note labels, except one pointed Hebrew word handled separately. Its logical DOCX spelling is checked exactly; the PDF image shows the correct word, although text extraction reports shaped glyphs in visual order. Font programs are embedded. Contents links, pagination, margins, metadata and DOCX package relationships pass their checks. The visual report states which rendered pages were actually inspected; it does not claim manual inspection of every PDF page.

These are agent translation and review passes, not independent human scholarly certification. The purpose is a faithful complete English reading edition of the specified source, with uncertainties disclosed.

## Continuation rule

`review/enarratio-symboli-niceni.md` is the sole authoritative master. `work/` contains ignored staging inputs; do not reassemble them over later corrections to the master. PDF/DOCX are regenerable local outputs excluded from Git by the repository’s established policy. Rebuild after any edit, since DOCX contents numbers are generated for the current pagination.

The separate Latin Examen and Catechesis are already completed. Five shorter CR works have been claimed by another continuation session; their HANDOFF files govern ownership. The still-unstarted 1561 Explicatio and *De Ecclesia et de autoritate verbi Dei* remain distinct future work. See `../../../shared/translation-status-2026-12-14.md` for the reconciled programme. Leave Andreae, Musculus and Selnecker finished work untouched. Bulk GitHub backup is authorized; stage only this session’s files.

# Complete physical scan-sequence audit

Completed 2026-12-15. Primary witness: Andreas Musculus, *Loci communes theologici*, Volume II, Erfurt, Georg Baumann, 1563; Google Books **NNBBAAAAcAAJ**, corresponding Munich MDZ object **bsb10330036**.

**All 462 primary identifiers are accounted for. No missing text-bearing source surface was found.** The apparent gaps at 50 verso and 182 verso are navigation errors caused by extra capture identifiers: the correct primary images are **PA50-IA3** and **PA182-IA3**. Earlier provisional statements that these pages were absent from the primary scan are superseded by this audit.

Machine-readable result: [physical-sequence.json](physical-sequence.json). It includes one row per inventory ID, a physical-surface key, an ordinal within the 454 catalogued faces, classification, duplicate mapping, source hash, printed recto number, and whether a translation anchor is required. Its `expected_translation_anchor_ids` lists all **451 distinct text-bearing surfaces**. This is source coverage data, not a claim that an unfinished assembly already contains every required anchor.

## Reconciliation of the extent

The [Munich catalogue metadata](https://www.digitale-sammlungen.de/api/metadata/bsb10330036) gives **[4], 210, [13] leaves**, or **227 leaves / 454 faces**. The source inventory's 462 identifiers reconcile as follows:

| Component | Distinct faces in catalogued book | Extra captures |
|---|---:|---:|
| Four preliminary leaves: title, blank verso, dedication, authors | 8 | 2 repeats |
| Numbered leaves 1–210, including blank 210v | 420 | 4 repeats |
| Thirteen final unnumbered leaves: both indexes and final blank verso | 26 | 0 |
| Two additional terminal blank captures after the index's blank verso | Outside the catalogued printed extent | 2 |
| **Total** | **454** | **8** |

Thus **454 + 6 repeats + 2 additional blanks = 462**. Within the catalogued extent there are **451 text-bearing faces** (7 preliminary, 419 main-text, 25 index) and **3 blank faces**. The additional two blank captures are not treated as missing printed leaves or as extra translated matter. Their exact place in the binding's endleaf structure is not established by this digital audit.

The complete inventory remains intact. No duplicate source file has been deleted or overwritten.

## Exact sequence mappings

| Primary ID | Actual physical face | Classification / action |
|---|---|---|
| PP1 | Preliminary leaf 1 recto, title | Translate once; preferred title anchor |
| PP2 | Preliminary leaf 1 verso | Blank, with title show-through |
| PP3 | Same title face as PP1 | Repeat capture; no second translation required |
| PP4 | Same blank verso as PP2 | Repeat capture |
| PP5–PP10 | Preliminary leaves 2r–4v | Six successive text-bearing faces |
| PA1–PA49-IA1 | Numbered leaves 1r–49v | Ordinary recto / `-IA1` verso sequence |
| PA50 | 50r | First capture of the recto |
| PA50-IA1 | **49v**, matching PA49-IA1 | Repeat of preceding verso, beginning *Haeretici igitur omnes contra Ecclesiam veniunt* |
| PA50-IA2 | **50r**, matching PA50 | Repeated recto, same text and layout |
| PA50-IA3 | **50v** | Correct verso; required translation anchor |
| PA51–PA181-IA1 | Numbered leaves 51r–181v | Ordinary recto / `-IA1` verso sequence |
| PA182 | 182r | First capture of the recto |
| PA182-IA1 | **181v**, matching PA181-IA1 | Repeat of preceding verso, opening *Deus fecit nos* |
| PA182-IA2 | **182r**, matching PA182 | Repeated recto, opening *devoratae* |
| PA182-IA3 | **182v** | Correct verso; required translation anchor |
| PA183–PA210 | Numbered leaves 183r–210r | Ordinary sequence; main-text FINIS on 210r |
| PA210-IA1 | 210v | Blank, with show-through |
| PA211, PA211-IA1, PA212, PA212-IA1 | Final unnumbered leaves 1r–2v | Chapter/question index; “211/212” are viewer labels, not printed foliation |
| PT1 | Final unnumbered leaf 3r | Chapter/question index continues |
| PT2 | Final unnumbered leaf 3v | Chapter/question index ends; subject index begins |
| PT3–PT21 | Final unnumbered leaves 4r–13r | Subject index continues through FINIS |
| PT22 | Final unnumbered leaf 13v | Blank, with reverse show-through |
| PT23–PT24 | Additional terminal blank captures | No substantive text; outside the catalogued printed extent |

The six exact repeat mappings are **PP3→PP1; PP4→PP2; PA50-IA1→PA49-IA1; PA50-IA2→PA50; PA182-IA1→PA181-IA1; PA182-IA2→PA182**. These are different digital files and framing, not identical-byte files. All SHA-256 values are distinct; hash deduplication alone would therefore miss them.

### Verified joins at the two four-capture groups

**50v:** PA50 ends *quae-* with catchword *stiones*. PA50-IA3 begins *stiones inire*, continuing the Tertullian extract, and closes *quam unus-* with catchword *quisque*. PA51 begins *quisque de suo arbitrio* (with the printed abbreviation for *-que*); together the divided word reads *unusquisque*. The same-edition Regensburg image [00110](https://api.digitale-sammlungen.de/iiif/image/v3/bsb11059676_00110/full/1800,/0/default.jpg) corroborates the primary verso. Its use is a comparison between copies, not recovery of text absent from the 462-ID inventory. See the corrected [Locus VII audit](locus-07.md).

**182v:** PA182 ends the Augustine extract with *ad vitam, non ad iudicium* and the catchword *Ambros.* PA182-IA3 begins **AMBROS. ORAT. DE FIDE RESVRRECT.**, followed by *Tribus tamen evidentius colligitur resurrectionis fides*. It contains the six Ambrose extracts and ends *quem ad* with catchword *imaginem*. PA183 begins *imaginem sui fecit*. Regensburg image [00374](https://api.digitale-sammlungen.de/iiif/image/v3/bsb11059676_00374/full/1800,/0/default.jpg) corroborates the primary verso. The XXV translator was notified and is using the actual primary anchor.

## Printed foliation errors

Every numbered recto 1–210 was examined in enlarged image strips. The following nine discrepancies belong to the print; they do not indicate a changed physical sequence or an absent leaf.

| Physical leaf / primary ID | Printed numeral |
|---|---:|
| 33 / PA33 | 29 |
| 46 / PA46 | 45 |
| 68 / PA68 | 69 |
| 130 / PA130 | 150 |
| 132 / PA132 | 123 |
| 146 / PA146 | 147 |
| 159 / PA159 | 158 |
| 202 / PA202 | 203 |
| 203 / PA203 | 200 |

The last locus's heading “XXVII” for XXIX is a separate chapter-numbering error, not a foliation error. Running heads sometimes anticipate or lag a chapter boundary; they do not override the large chapter headings. The source labels PA211/PA212 are not additional numbered main-text leaves.

## Method and limits

1. Reconciled the complete ordered inventory, without filtering out `-IA2` or `-IA3`. All 462 local files exist and decode successfully. Their newly calculated SHA-256 hashes match every entry in the prior `source-files.json`; no original capture changed during this work.
2. Visually screened all 462 captures in sequence on twenty contact sheets. Separately inspected all 210 recto numerals in enlarged strips, and enlarged the discrepant numerals again. Direct full-image checks established the exceptional versos and their joins. Repeat captures were compared by their printed content, layout, show-through where relevant, and physical marks. Supplemental perceptual-hash screening flagged the text-bearing repeats; it was not treated as proof by itself. OCR was not reliable enough to establish physical identity.
3. Cross-referenced the detailed chapter audits, which document full direct readings and separate saved-English comparisons. This physical audit does not claim another full line-by-line reading of all 451 text-bearing surfaces. The indexes' full textual comparison belongs to the coordinating agent's [chapter-index audit](index-loci.md) and [subject-index audit](index-subjects.md).
4. Used the same-edition Regensburg copy as corroboration at the two navigation problems and for the index checks already documented by the coordinating agent. The alternate's scan 456 itself repeats scan 454 (the Tiberius page); scan 455 contains the index FINIS, so that repeat does not add new text. The alternate's 464 scan entries are not a competing bibliographic leaf count.

No unaccounted primary identifier, absent numbered physical leaf, absent index face, or additional text after PT21 was found. This establishes the usable source sequence; it does not certify the binding's complete gathering structure, every minor image blemish, the correctness of every printed cross-reference, or historical authorship of the collected extracts.

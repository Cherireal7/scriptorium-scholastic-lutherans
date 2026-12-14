# Latin Examen — continuation state

## Current result
Complete English translation of CR XXIII, cols.1–102, including both appendices and the editor’s omission notices. Master: `review/examen-latin.md`, 44,619 words including introduction and notes (41,838 in the translated body). All 102 column markers occur once in order. No missing note definitions or translation placeholders.

The user authorized autonomous translation, full audit/review and formatting. No permission is needed to continue review within this volume.

## Scope and source
Separate English volume of the Latin Examen; German and other works remain deferred. Bindseil’s prolegomena CXI–CXXVIII are summarized, not fully translated. Marriage and Definitions are explicitly omitted by the CR editor as duplicates in CR XXI; the omission notices are translated.

Base source: `../sources-original/cr23.pdf`, 30,265,291 bytes, 465 pages. OCR: cr23.txt. PDF one-based page N = IIIF N = BookReader n(N−1); body begins N76, first column 2*(N−76)+1. Readable images are in iiif/ and pdf-pages/. Do not use early absolute-coordinate crops of120ff. Prolegomena N67–75; publisher notice N21.

Alternate source: complete image-only Wittenberg 1570 Kórnik copy, `../sources-original/examen-1570-kornik.pdf`. Five targeted readings at cols.33,36,77,84,98 confirmed/corrected; see audit/alternate-edition-collation.md. This is a limited comparison, not full cross-edition collation.

## Review completed
- Second source-image reading throughout cols.1–102: audit/image-check.md.
- Additional semantic comparison throughout: audit/semantic-review-1-44.md, semantic-review-45-74.md, semantic-review-75-102.md. First/last ranges reviewed by separate agents; middle range by main translator. Corrections integrated, including grammatical subjects, exhortations, lexical distinctions and the Son as the person assuming humanity.
- Retained Greek compared against scans, all 51 source pages inspected: audit/greek-review.md. Accent and case corrections integrated. This checks the CR text, not the ancient authors’ critical editions.
- Scripture/reference review: audit/scripture-review.md. All 177 explicit bold chapter-reference occurrences, 186 marked quotation matches, and 101 grouped unmarked-allusion incipits reviewed; Judith 8 compared with Vulgate. Contextual candidates distinguished from mere wording matches. These counts overlap and are not unique-verse counts.
- Reproducible checks: `python3 .../audit/check-structure.py` and `python3 .../audit/check-kjv.py`. Structural report includes master hash. KJV candidates are not themselves contextual certification.
- Patristic/source notes identify Vigilius, Ambrosiaster, Athanasius, Irenaeus, Chrysostom and Augustine passages. Final editorial source checks are documented in audit/editorial-sources-a.md and editorial-sources-b.md; the updated attribution register distinguishes exact loci, comparisons and unestablished sources. All 52 reader notes received final copy review.

## Formatting
`python3 dogmatics/melanchthon-opera-cr23/examen-latin/build-review.py` from repo root now builds both editable DOCX and PDF via pandoc/LibreOffice, leaving master unchanged. Current output: 143 pages. Output stem: `review/Melanchthon-Examination-of-Candidates-for-Ordination`. See audit/editorial-final-visual.md for the final rendered-page inspection. Consult audit/build-review.json for current page count, matching master hash and validations. Earlier review exports are superseded; the immediately preceding PDF/DOCX are preserved in review/archive.

House trim 6.14 × 9.21 in; Palatino 11 pt body; IM Fell English titles; mirrored margins; actual odd-page section openers; Arabic page 1 at introduction; contents follows introduction; native decimal endnotes. Automatic build checks cover source-text preservation, fonts, glyph markers, text bounds, folios, links and DOCX note definitions. Contents pagination is generated for the build; rebuild after editing DOCX/master. Section-specific running heads are used. See audit/layout-review.md and audit/editorial-final-visual.md for the current visual checks and limitations.

## Editorial completion and scope
The user requested completion of the necessary editorial review before sending the volume. That pass is complete: final source/copy notes are integrated, process-heavy draft text is removed, and the clean exports use English-edition labeling. See audit/REVIEW-REPORT.md for extent, verification and artifact hashes. This agent-reviewed translation is ready for circulation; it is not independently certified by a human Latin/Greek scholar or a new critical edition. Unestablished historical attributions remain explicitly documented. Do not silently replace source claims with modern interpretations.

## Workflow
Use shared/translation-pipeline.md, formatting-standard.md, editions.md, terms.yaml and TRANSLATOR-BRIEF.md. Faithful complete translation, early-modern theological register; KJV where Latin agrees and source wording otherwise. Printed references with explanatory notes. Necessary model credit names Astra. The separate memory reference-scholastic-lutherans-workflow was not located/read; the repository pipeline and volume brief are the working instructions. Detailed history in audit/continuation-history.md.

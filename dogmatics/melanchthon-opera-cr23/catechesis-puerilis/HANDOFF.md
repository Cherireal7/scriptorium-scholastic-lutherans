# Catechesis puerilis — completed translation

Updated 14 December 2026. Separate English volume: **A Catechism for the Young**, following the Wittenberg1558 text reprinted in CR XXIII. Complete body117–192 and complete original Brenz/Melanchthon prefaces113–116. Bibliographical introduction103–114 summarized and distinguished from authorial matter.

## Authoritative result

Master: `review/catechesis-puerilis.md`,35,796 whitespace-delimited words including introduction and notes. All76 body markers117–192 occur once in order; both full-width prefatory pair markers are present. There are28 distinct notes and29 occurrence-level native endnotes. Every assigned page received a translator’s first and separate second image reading. Independent reviewers then compared all three completed tranches and both prefaces against every assigned source image. Accepted changes and the enlarged-image adjudication at176 are recorded in audit/assembly-review.md.

The PDF/DOCX are produced by `python3 build-volume.py`. Current final build:106 physical pages, trim6.14×9.21in, Palatino11-point body, mirrored margins, recto major sections, linked contents, native endnotes, populated title/author metadata and matching PDF page labels. The complete normalized alphabetic body/endnote sequence passes extraction comparison. Structural, KJV, fonts, bounds, glyph, folio, link and DOCX-package checks pass. See audit/build-review.json, REVIEW-REPORT.md and visual-review.md for the exact frozen hashes and final inspection.

## Important editorial limits

Col.152 prints in hac virtute twice. The rendered ‘in this life’ is an explicitly disclosed contextual conjecture in hac vita; no other witness has been claimed. The source’s unusual De obligatione, vocationem, sanctum, Maxentius and biblical reference errors remain visible with explanatory notes. At176 the original clearly reads iustis rudibus; an erroneous reviewer suggestion to remove ‘righteous’ was withdrawn after the image was enlarged. Do not revive it. The edition is an agent-reviewed translation of the specified CR text, not a new critical edition or independent human scholarly certification.

Work chunks are staging inputs, not additional authoritative masters. Do not reassemble them over the corrected master: final accepted changes were made to the master after assembly. The audit scripts are reproducible; the DOCX contents are a generated snapshot and require rebuilding after edits. The fixed PDF is the pagination reference.

## Source and joins

Local source: `../sources-original/cr23.pdf` and rendered pages `../sources-original/pdf-pages/N-read.png`; OCR assists only. PDF N=76+floor((column−1)/2). Prefaces132–133; body134–171. A ends before the parents/magistrates question at139, B runs from that question through the introductory contracts paragraph at167, C begins DE REDITIBUS and continues through FINIS192. All boundaries are documented in audit/assembly-review.md.

## Library and continuation

The user wants completed outputs in `/Users/cheri/Documents/Scholastic-Lutherans/translated-pdfs/dogmatics` as well as the repository, and the output folder opened at completion. The library’s `work/melanchthon-opera-cr23` is a symlink to this live project. Keep finished PDF/DOCX copies synchronized by hash; do not present staging proofs as finished editions.

`../CONTINUATION-PLAN.md` is the verified map of the remaining CR works. Work IV, `../enarratio-symboli-niceni`, is already assigned to another active translation session (its HANDOFF.md records ownership). Do not start a duplicate or overwrite that workspace. The German Examen remains deferred. This Catechesis volume and the earlier Latin Examen are separate completed books.

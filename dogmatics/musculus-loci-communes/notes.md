# Current state — 2026-12-10

See [HANDOFF.md](HANDOFF.md) for the authoritative resume point, source inventory, corrections, and outstanding work. Volume I translation now includes preliminary matter and complete Loci I–X. LocusX contains53 extracts53 margins across6 questions, outline6 and Scripture35 entries7 pointers. LocusXI outline5 and full47-entry Scripture catena incl1pointer;QI2/2 and QII4extracts5margins complete. QIII complete46/46; QIIII first9/9 (T109–T116, local). Resume PA107-IA1 bottom AmbroseEpistle54 Quis enim sine auxilio gratiae. Source-sequence coverage221 earlier identifiers plus part of222 out of554 (about40.0%);332 later identifiers plus current-page remainder; not word-weighted completion. T97–T108 pushed together through5b03690; remote master SHA verified. T75–T96 were pushed together in an eight-commit bulk batch through ce44db5; remote master verified. Basil page-boundary gap PA70-IA1/PA71 remains flagged. Latest verified bulk push:5b03690 (2026-12-10), through T108; four accumulated translation commits pushed together and remote master verified. Keep local tranche commits and bulk pushes, with an immediate push when explicitly requested. All 554 listed images acquired; physical completeness remains unverified. Andreae is finished at ee67c7c and is out of scope. The older notes below are historical and superseded where they conflict.

# Andreas Musculus — Loci communes theologici

## Scope and state — 2026-12-06

English translation authorized. Translate Andreas Musculus, not Wolfgang Musculus. Source acquisition is in progress. The complete dedicatory epistle (PP3–PP7) has a first English draft in review/musculus-loci-vol-i-1563.md; no completed volume or audited edition yet.

Order requested by the editor: leave Paedagogia to Claude; skip Andreae if substantial; Musculus, then Melanchthon’s non-Loci systematics. Andreae is substantial: SBB PPN766549208 has [10] leaves + 642 pages, 672 canvases; local translation covers only two opening disputations. Deferred.

## Source

Working base: 1563, Erfurt, Georg Baumann. Volume I title page visually checked against Google Books BNBBAAAAcAAJ, PP1. Title: Loci communes theologici. Ex Scriptura sacra, et ex Orthodoxis Ecclesiae Doctoribus collecti, per Andream Musculum D. Primus Tomus: Continens Locos ad doctrinam Fidei pertinentes.

- Volume I: https://books.google.com/books?id=BNBBAAAAcAAJ
- Another Volume I witness: https://books.google.com/books?id=_4xWAAAAcAAJ
- Volume II candidate, not yet visually verified: https://books.google.com/books?id=NNBBAAAAcAAJ
- Bibliography links both 1563 volumes: https://philological.cal.bham.ac.uk/bibliography/mi.html (Andreas Musculus).
- Later 1573 set, comparison candidates only: https://books.google.com/books?id=-PJlAAAAcAAJ and https://books.google.com/books?id=-vJlAAAAcAAJ . Do not silently combine editions.

PDF downloads returned HTTP 429. Ordinary Google Books page-image access works. Images of PP1–PP8 and PA1 saved locally. Source stamp reads Bayerische Staatsbibliothek München. Full scan completeness has NOT been established.

## Preliminary structure, visually established

PP1: title and 1 Corinthians 3 motto.
PP2: Christophorus Preys, Pannonian, dedicatory epigram.
PP3–PP7: Musculus’s dedication to Elector Joachim, dated Frankfurt an der Oder, eve of Epiphany, 1563.
PP8: catalogue of quoted authors, including the source’s own chronology.
PA1: first leaf recto, Locus I, Of God, five section headings, Scripture catena, opening of Question I.
Google uses PA1-IA1 etc. for paired leaf sides; do not equate identifiers with printed page numbers. PP8’s DE DEO is a catchword.

## Editorial policy

Read shared/translation-pipeline.md and shared/formatting-standard.md; latest implementation is shared/build-mac.py and recent Selnecker builds. Full translation, no summaries or omitted objections, preserve patristic extracts and marginal references. Maintain hidden image/leaf anchors. KJV pass for direct biblical quotations; preserve meaningful source deviations in notes rather than obscure an argument. Separate translation from source correction. Original chronology and citation numbering must not be silently modernized.

Any necessary new preface model credit: Astra, per editor; do not copy the pipeline’s obsolete Claude Opus attribution. Do not change historical credits in other volumes. Paedagogia files are out of scope.

## Next work and audit debt

Acquire and verify remaining source images and Volume II title/colophon; map the full contents and physical leaves. First draft of the dedication requires a second source comparison, especially Greek quotations on PP7 and names/dates in PP8. No publication-ready PDF should be described as complete before the full text and audits are finished. Begin doctrinal body at PA1; retain paired verso identifiers. No parallel-agent translation is authorized in this session.

## Subsequent volume

Melanchthon non-Loci systematics, after Musculus: https://archive.org/details/corpusreformato03melagoog . Editor identifies Examination of Ordinands, Catechesis, Exposition and Explanation of the Nicene Creed, and doctrinal treatises. Verify the volume title, contents, and CR column ranges against the scan before translating. No Melanchthon translation started.

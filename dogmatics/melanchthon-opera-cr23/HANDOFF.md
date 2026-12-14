# Handoff — Melanchthon, doctrinal writings (Corpus Reformatorum vol. XXIII)

Written 2026-12-12; current state updated 14 December 2026. The Latin Examen is complete, editorially reviewed and exported as a 143-page PDF plus editable DOCX; see examen-latin/HANDOFF.md. The user has now authorized continuing the other Melanchthon works. Catechesis puerilis is now also completely translated with its original prefaces, source-reviewed and formatted as a 106-page separate volume. See catechesis-puerilis/HANDOFF.md for its reviewed master and exports. Work IV (Enarratio Symboli Niceni) is owned by a separate active session; consult enarratio-symboli-niceni/HANDOFF.md and do not duplicate it.

The verified current source map and work sequence are in CONTINUATION-PLAN.md. They supersede the provisional table below, including corrections to VI, IX, X and the final endpoint760 (not790). The German Examen remains deferred. Use the same separate-volume and summarized-editorial-prolegomena approach unless the user steers otherwise. Finished files also belong in /Users/cheri/Documents/Scholastic-Lutherans/translated-pdfs/dogmatics; its work/melanchthon-opera-cr23 opens the live project. Open the output folder upon completion.

## The source

- `https://archive.org/details/corpusreformato03melagoog` — *Corpus Reformatorum*, **Volumen XXIII**, ed. H. E. Bindseil (Brunswick: Schwetschke, 1855): *Libri Philippi Melanthonis in quibus dogmata doctrinae Christianae exposuit*. Despite the "03" in the identifier it is vol. 23, not vol. 3.
- 465 page images, two-column quarto. Roman-numbered introductory pages (to about p. CXX, including the whole German *Examen*), then columns/pages 1–790.
- archive.org files: `corpusreformato03melagoog.pdf` (30 MB) and `corpusreformato03melagoog_djvu.txt` (2 MB, about 290,000 words). The machine text is an aid only: its Latin is fair, its Greek poor, and its Fraktur German unusable.

## What the volume contains

Read from the machine text of the contents pages; **verify each title and page range on the images before starting**.

| No. | Work | Pages (as the contents give them) |
|---|---|---|
| II A | *Examen ordinandorum*, German (*Der Ordinanden Examen*) — Fraktur | prolegomena XXI–XXXIV; text XXXV ff. |
| II B | *Examen ordinandorum*, Latin | prolegomena CXI ff.; text 1 ff. |
| III | *Catechesis puerilis* (Decalogue, Gospel, justification, sacraments, penance, the Supper) | to about 192 |
| IV | *Enarratio Symboli Niceni* | prolegomena 193–196; text 197–346 |
| V | *Explicatio Symboli Niceni* | prolegomena 347–354; text 355–584 |
| VI | *De Ecclesia et de autoritate verbi Dei* | prolegomena 585–594; text 595–646 |
| VII | title not legible in the machine text; sections *De Poenitentia, De Confessione, De Satisfactione* | about 647–666 |
| VIII | *Defensio coniugii sacerdotum pia et erudita* | prolegomena 667–672; text to about 692 |
| IX | *Refutatio abusuum Coenae Domini* | about 693–724 |
| X | *Sententiae veterum aliquot scriptorum de Coena Domini* | prolegomena 725–730; text 731–752 |
| XI | *Sententiae ex sacris Scripturis collectae, quae docent praecipuum cultum Dei esse, promovere Evangelium* | 753–790 |

No. I is not in this volume (the *Loci* fill CR XXI–XXII). The two Nicene Creed expositions (IV and V) are roughly a third of the whole.

## Size

About one and a half to two times Selnecker's *Paedagogia* Part II (587 pages, 247,000 words of English). Plan it as several volumes or several tranches, not one push.

## Decisions to settle first (editor's, not the translator's)

1. **One volume or several?** The natural division is by work; VI–XI together would make one book, IV and V one each or together, II–III another.
2. **Bindseil's prolegomena** (Latin bibliography of the editions, before each work): translate, summarise in the Translator's Note, or leave out. They are not Melanchthon.
3. **The German *Examen*:** translate from the Fraktur images, or translate only the Latin and note the German. The two are parallel texts.
4. **The editor's note at the end of the contents** says the critical annotations were omitted from this volume at the publisher's wish; so CR XXIII gives a text without apparatus. Say so in the Translator's Note.
5. **Overlap:** check the series for anything of these already done before starting (none found by title in this repo on 2026-12-12).

## House rules that apply

- `shared/translation-pipeline.md`, `shared/formatting-standard.md`, `shared/terms.yaml`; cite CR by volume and column (`shared/editions.md`).
- Scripture conformed to the King James Version where the Latin agrees in sense; otherwise translate the Latin. References as printed.
- The model for a multi-part Latin text done from page images is `dogmatics/selnecker-paedagogia-christiana-1565/pars-ii/`: `TRANSLATOR-BRIEF.md`, `audit/AUDIT-BRIEF.md`, part files with `<!-- p.N -->` page marks, a second reading of every page, then `python3 shared/build-mac.py <volume-dir>` with a `build.json`. Its `notes.md` records what went wrong and how it was fixed.
- Lessons from that job worth carrying over: translators differ on recurring terms unless the brief fixes them at the start (settle *Spiritus sanctus*, *communicatio idiomatum*, heading levels and the pattern for numbered heads before the first part is written); joins between parts need an explicit "next translator begins at these Latin words"; silent corrections of misprints need an endnote; Greek must be read from the image letter by letter and left as printed.
- `shared/build-mac.py` options added 2026-12-11: contents page numbers come from the PDF's heading destinations; `"roman_as_printed": true` keeps paragraphs numbered "VII. …" from becoming automatic lists.

## Coordination

The Musculus *Loci* handoff (`dogmatics/musculus-loci-communes/HANDOFF.md`) already names this volume as the next job after Musculus for the same session. Claude's own books in this repo are the Selnecker *Paedagogia* (both parts, finished) and Musculus *Precationes*; Claude is not working on Melanchthon.

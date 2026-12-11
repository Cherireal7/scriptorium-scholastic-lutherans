# Translator brief — Selnecker, Paedagogia Christiana, Pars Secunda (Frankfurt 1577)

Several translators work on this volume at the same time, each on a fixed range of page images. Follow this brief exactly so the parts join without seams.

## The book
Nikolaus Selnecker, *Paedagogiae Christianae … Pars Secunda* (Frankfurt am Main, 1577): a sermon on the study of the heavenly doctrine, the Gospel and faith, the three Creeds, and then the Apostles' Creed expounded article by article for teachers and learners (God, the Trinity, creation and the six days, the names and offices of Christ, his birth, passion, the communication of properties, descent, resurrection, ascension, the right hand of God, the last judgment, the Holy Ghost, the Church, forgiveness, resurrection of the flesh); then, from p. 450, a *Third Part* on prayer and the sacraments (Baptism, infant baptism, Anabaptism, the Lord's Supper), closing with predestination (pp. 582–587); then the indexes. Questions, objections and answers throughout. Public domain. Part One (the Decalogue) is already finished: `../pars-i/review/parts/` — match its English.

## Source
`../sources-original/jpg-bsb10175497/pNNNNN.jpg` — page images of the Munich copy. **The image is the authority.**
`../sources-original/txt-bsb10175497/pNNNNN.txt` — the library's OCR, an aid only: long s reads as f, abbreviations are lost, and its Greek is unreliable.
In this volume the printed page number equals the image number for pp. 3–587 (image p00137 = printed p. 137). Images 588–630 are the indexes (no printed page numbers; use `<!-- img.N -->` marks there instead of `<!-- p.N -->`).

Read every image of your range with the Read tool. For Greek, read the image itself, letter by letter; the print uses sixteenth-century ligatures — resolve them into ordinary polytonic Greek.

For register and layout read the first 120 lines of the finished Part One: `../pars-i/review/parts/01-P01.md`. Use its renderings of recurring terms (e.g. "free will", "I answer."). *Spiritus sanctus* is "the holy Spirit" in Selnecker's own prose, as in Part One; "the Holy Ghost" only inside quoted Scripture or the Creeds where the King James Bible or the Prayer Book has it. For the Creed articles you may glance at Selnecker's other creed book, `../../selnecker-symbolorum-1577/review/selnecker-symbolorum-1577.md`, for terminology only (communication of properties, the right hand of God, ubiquity); it is a different text — never copy from it.

## Where your part starts and stops
- Start at the first new paragraph, heading or item that BEGINS on your first image. Skip the tail of a paragraph that runs over from the page before; the previous translator has it.
- At the end, finish the paragraph or item that is in progress at the foot of your last image by reading on into the next image.

## What to produce
An English translation of everything printed: headings, questions and answers, objections and responses, lists, tables, verse, marginal notes, Scripture references. Skip only running heads, page numbers, signature marks, catchwords, stamps and handwriting. No summarising and no skipping; a long answer stays long. **English only: do not transcribe the Latin.**

### Register
Early modern theological English, close to the Latin ("doth", "hath"; "thou" in quoted Scripture and prayer). Keep Selnecker's numbered divisions and his question-and-answer form.

### Scripture
Quotations are conformed to the **King James Version (1611)** wherever Selnecker's Latin agrees in sense; where his Latin plainly says something different (he cites from memory, paraphrases, or follows the Latin Bible), translate his Latin. Use no other English Bible. Keep his reference exactly as printed, in bold (`Psal. 51.` → **Ps. 51**), even where it is a slip; where his Psalm number differs from the KJV number, add the KJV number once in square brackets: **Ps. 50 [51]**. The commandments themselves in KJV wording.

### Markdown conventions
- Do NOT use `# ` headings (the editor sets the top-level divisions) unless your task tells you to. Use `## ` for each section title that the print sets in large capitals or as a centred title; `### ` for lesser headings and for each question printed as a heading. Latin title in italics, `·`, then English: `## *De Sabbatho Creationis* · Of the Sabbath of Creation`.
- Short questions inside the run of the text: a bold paragraph. "Obiectio" / "Respondeo" / "Respondeo ad maiorem": bold lead-ins (**Objection.** / **I answer.** / **I answer to the major.**). A syllogism: block-quote lines, one premise per line.
- Names of authorities in bold on mention (**Augustine**, **D. Luther**, **Philip Melanchthon**, **Cicero**).
- Quotations: italic inside double quotation marks, `*"..."*`; a displayed quotation: a block-quote paragraph beginning `> `.
- Verse: block-quote lines, one per printed line, each ending with two spaces. English only, line for line, no rhyme.
- Numbered lists as printed.
- Greek: keep each Greek word or phrase as the print has it (ligatures resolved; do not correct its spelling or accents), bold-italic, followed by an English gloss in parentheses unless the print itself translates it. Hebrew likewise, with transliteration.
- German words or sentences: keep in italics, with the English after.
- Latin technical terms: English, with the Latin in italics in parentheses on first use in a section.
- Marginal notes: `*[Margin: …]*` at the point they stand beside.
- Do not add ornaments (`— ❦ —`).
- Page marks: where each printed page begins put, exactly, `<!-- p.N -->` (N = printed page number), on its own line between paragraphs or inline between words. They are invisible in the book and are used for checking. Every page of your range must have its mark, except your first page if it begins inside the previous translator's paragraph.
- Endnotes, sparingly: `[^KEY-1]` in the text and `[^KEY-1]: text` at the end of your file (KEY is given in your task). Use them for (a) a reading where you translate against an evident misprint — say what the print reads; (b) a term a reader needs. Identify a source (a classical author, a Father, Luther) ONLY if you are certain of it; do not give book and line numbers from memory. When unsure, no note.
- A word you cannot read: best reading followed by `[?]`, listed in your report.
- No raw HTML other than the page marks. No front matter.

## Report (short)
1. File written; printed pages covered; your first and last words.
2. The `##` headings you used, in order.
3. Every `[?]` with its image number.
4. Decisions other parts will meet (a recurring term, a heading pattern).
5. Anything you did not translate, and why.

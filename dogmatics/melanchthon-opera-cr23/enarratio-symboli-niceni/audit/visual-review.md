# Final-export visual and column-join review

Date: 2026-12-14.

**Verdict: PASS within the coverage stated below.** The paragraph-break and citation-spacing findings from the first proof are resolved. The sparse final continuation page in the 208-page prefinal export has also been eliminated. No blocking visual defect, clipped text, missing glyph, or unintended source-column paragraph split was found.

## Exact release files reviewed

- PDF: `review/Cruciger-Melanchthon-Exposition-of-the-Nicene-Creed-1550-English.pdf`
- PDF extent: **207 physical pages**, Arabic page1 at physical page5.
- PDF SHA-256: `e5f364ef790a81f27f62200921a0471b802a9df9cc1b713ea5d2c4504ffad191`.
- DOCX SHA-256: `f471be8d94155dbb40b0b188b8b9d835dceda9f4aa2cef60f3fb541ea3f41d18`.
- Assembled Markdown SHA-256: `f19c569738454982ce8276e4411b7e6e14461d1b3af41ecc6616fd9a4eed6a6a`.

This report applies to these files, not to a subsequent unreviewed rebuild.

## Actual visual coverage and rebuild verification

The final release was rendered at 1.5× for 42 physical pages: 35 selected front-matter/body/appendix pages and all seven endnote pages.

The 35 selected pages before the endnotes are:

`1, 3, 4, 5, 6, 7, 9, 10, 15, 29, 31, 39, 40, 55, 63, 67, 77, 87, 91, 96, 103, 107, 111, 129, 133, 135, 139, 149, 157, 167, 179, 185, 194, 196, 197`.

These include every major opening before the Endnotes section; half-title, title, copyright and contents; representative Greek; the Hebrew occurrence; corrected C passages; the ending of the translated work; and the bibliographical introduction. Each was visually inspected in the proof or the 208-page prefinal export. Exact pixel comparison confirms that **all 35 final-release renders are identical to their inspected prefinal counterparts**. There were no nonidentical selected body/front-matter pages.

The revised final endnote pages **201,202,203,204,205,206,207** were all separately displayed and visually inspected after the last rebuild. Together with the preceding 35 pages, this covers all 24 major-section openings and the entire final endnote section.

Coverage is stated precisely: this is a selected-page visual review with exact raster-identity checks carrying forward the preceding inspections, not a claim of manual inspection of all 207 pages. The initial proof inspection and 8× Hebrew crop are documented in `audit/visual-preflight.md`.

The intermediate 208-page PDF had SHA-256 `e8191fed3dfc805e4f132e7909dc0982d703704007cd763c754431e582a57eae`. Its final three lines continued onto physical 208. The final rebuild changed endnote paragraph after-spacing from 3pt to 2pt while retaining 9pt type and its line spacing. The final note now fits completely on 207. The Markdown master remained unchanged during this last layout adjustment.

## Resolution of earlier findings

- **Physical67 / source-column239:** “Faith and invocation are greatly hindered by these” continues within the same paragraph. The spurious paragraph break visible in the first proof is gone. This page was directly inspected in the corrected prefinal PDF and is pixel-identical in the release.
- **Citation spacing:** final notes37 and48, and the surrounding A notes, display normal book-name/reference spaces, including “Jeremiah 33” and “Acts 2:1–4; 10:44–46; John 14:16.” The revised release note pages were directly inspected.
- **Final note pagination:** note106 is wholly visible on physical 207, ending with the statement concerning marginal annotations in CR XXIII. The unwanted three-line continuation page is gone.

## Global source-column join checks

All 150 body-column anchors 197–346 were compared between the frozen translation chunks and the assembled master. Their paragraph placement agrees without exception:

- **106 inline anchors** occur inside continuing paragraphs.
- **44 anchors** occur at a paragraph start.
- No source-to-master placement mismatch was found.

For each of the 106 inline anchors, normalized text on both sides was required to occur within **one DOCX body paragraph**. All 106 passed; no continuation was split into separate DOCX paragraphs.

The same106 joins were checked for continuous normalized text in the PDF body, excluding running furniture and superscript note labels. All 106 passed, including joins crossing ordinary line or page boundaries. The DOCX and PDF tests were repeated after the final 207-page rebuild and again returned no failures.

This is a global mechanical paragraph/text-continuity check, supplemented by the direct page67 inspection; it is not a claim that all 150 source boundaries were individually viewed on screen in the final pass.

## Rendered-layout findings

- Contents page 7 has all 24 entries, readable leaders and unobstructed page numbers. Section-openers retain their expected pagination.
- Long major headings fit without clipping or collision. The three-line Promises and Threatenings title on 179 and bibliographical introduction on 197 remain readable.
- Running heads and folios on inspected ordinary and endnote pages are separated from body text. No overprint or margin overflow was observed.
- **Hebrew, physical96:** right-to-left **שׁוֹמֵר** is visually correct, with the shin dot, holam and tsere properly placed. It was examined in an 8× proof crop and reinspected on the corrected prefinal full page; the release page is pixel-identical. There is no visible duplicate mem. The known PDF extraction anomaly is not a rendered-word duplication.
- Representative accented Greek, including the final **Τέλος θεῷ δόξα** on 196, is legible and fully rendered.
- **Source306 / physical149:** “Pompeius Atticus” and the added note reference render correctly. The disclosure is present as note87 on 206.
- **Source322 / physical167:** “through David’s commander” is present and naturally wrapped.
- **Source346 / physical196:** “knows,” “then saw and felt,” “our fears,” the final admonition, Greek ending and English rendering appear cleanly. The translated work ends before the bibliographical appendix begins.
- **Release endnotes 201–207:** every page was directly inspected after the final rebuild. Numbers, text, Greek and linked citations are visible within the margins. Long notes may continue across ordinary page boundaries, with readable continuation rules. The final note is106 and ends cleanly on 207. The 1pt reduction in paragraph after-spacing has not created overlapping text or an unreadably dense note block.

## Limits and separation of checks

This report covers rendered layout and the paragraph continuity of all body-column anchors. It does not replace the completed translation/source audits or authenticate every unresolved historical citation. Font embedding, complete text/number preservation, contents links, page bounds and other mechanical production checks are recorded separately in the parent's build report. No master, export, build script or translation text was modified during this review.

# Visual preflight of the English PDF proof

Date: 2026-12-14. **Proof inspection, not final-export approval.** The source tranches were undergoing their independent corrections when this PDF was made. A later rebuild must be checked under its own hash.

Inspected file: `review/Cruciger-Melanchthon-Exposition-of-the-Nicene-Creed-1550-English.pdf`.

Inspected proof SHA-256: `4955a231d19211f07137e9403f47c5c04bce88a4ed743ee6eb0ad60da6859f42`.

Extent: 207 physical PDF pages, with Arabic page1 at physical page5.

## Actual visual coverage

The following 39 physical pages were rendered at 1.5× and visually inspected as full pages. These include all 24 major-section openings in this proof's build report:

`1, 3, 4, 5, 6, 7, 9, 10, 15, 29, 31, 39, 40, 55, 63, 67, 77, 87, 91, 96, 103, 107, 111, 129, 133, 135, 139, 157, 179, 185, 194, 197, 201, 202, 203, 204, 205, 206, 207`.

This covers the half-title and title, copyright, complete translator's introduction and contents, every major opening, representative ordinary pages and Greek passages, the Hebrew occurrence, the bibliographical appendix opening, all seven endnote pages and the final page. It is not a claim of manual inspection of every page of the PDF. Renders were made in `/tmp/enarratio-visual-preflight/`; that temporary directory is not a deliverable.

The Hebrew occurrence on physical page96 was additionally rendered as an 8× crop and examined for letter order and vowel/point placement.

## Findings requiring attention

1. **Broken paragraph in the old proof, physical page67 (printed63), source-column239.** The sentence ends a paragraph after “Faith and invocation” and resumes as a new paragraph with “are greatly hindered by these.” The then-current assembled master contained blank lines at that anchor. The corrected `work/01-a.md` keeps the anchor inline. This was reported to the parent, who confirmed that the proof preceded A's later correction passes and is rebuilding from the frozen corrected sources. Reinspect this join in the rebuilt PDF; do not carry the proof's defect into the final export. No missing words were observed at the join.
2. **Minor citation typography in the old proof's endnotes.** Several A-note references omit normal spaces, for example “Acts2:1–4;10:44–46;John14:16” (note48) and “Jeremiah33” (note37). These are readable and not clipped, but should be normalized for the final reading edition. The issue was reported to the parent.

## Layout observations

- Every inspected major title fits within the page text area. Long titles wrap to two or three lines without colliding with the following prose. The long Promises and Threatenings title on page179 and bibliographical introduction on197 remain legible and balanced.
- The contents page fits all24 entries with readable leaders and right-aligned page numbers; no title overlaps its number.
- The half-title, title and copyright text are fully visible. The assistance credit names Astra.
- Running heads on inspected ordinary and note pages are clear and separated from body text. Folios remain separate from the text; none was clipped or overlapped.
- Representative Greek in the preface, first article, persons section and final Christological discussion renders with visible accents and breathings; no replacement box or blank glyph was observed.
- **Hebrew visually passes:** on physical page96, the word reads right-to-left **שׁוֹמֵר**, with the shin dot at the right, holam above the vav and tsere under the mem. The Arial Hebrew rendering shows four consonants with no visible duplicated mem. The PDF text-extraction anomaly is therefore not a visual duplication. This judgment concerns the rendered proof; logical DOCX text is covered by the build checks rather than by this image inspection.
- Endnotes201–207 are readable at their smaller type size. Labels, links and continuation text remain within the margins. Some long notes continue to the next page; continuation rules are visible and do not collide with the text. No missing final note or clipped final line was observed.
- No overflow, cropped character, overlapping title, displaced Hebrew points, or running-head/body collision was found in the inspected pages.

## Status

The proof has one identified paragraph-join defect and minor citation-spacing issues as listed above. Final approval remains pending a rebuild and targeted visual reinspection under the final PDF hash. This audit did not modify the master or build scripts.

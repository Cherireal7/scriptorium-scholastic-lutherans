# A Defence of the Marriage of Priests — completed and reviewed

Completed 14 December 2026 in the five-work continuation batch. **Translation, independent source/editorial review, formatting and all-page PDF visual review are complete for the released files.** No required correction remains from those reviews.

Complete original twenty-line introductory poem at columns 669–672 and all prose at 673–692. Editorial bibliography at 667–670 is summarized separately from the poem and authorial text.

Source: `../sources-original/cr23.pdf`, one-based PDF pages 409–421.

Authoritative master: `review/defensio-coniugii-sacerdotum.md`. SHA-256: `32c79f3bb12f64db1bfe428f393e7381c1915146ef07dde041492ee7c0f17ef2`.

The `work/translation.md` file is frozen translator staging, not the authoritative release. Do not copy it over the reviewed master; in particular, the Refutation’s staging predates five final editorial corrections. Read the final master and audit report before making any future change.

## Deliverables

- `review/Melanchthon-A-Defence-of-the-Marriage-of-Priests.pdf` — 33 pages.
- `review/Melanchthon-A-Defence-of-the-Marriage-of-Priests.docx` — editable Word edition.
- `audit/REVIEW-REPORT.md` — consolidated review and scope record.
- `audit/release-manifest.json` — exact file hashes, counts and source ranges.

PDF and DOCX copies, verified byte-for-byte, are in `/Users/cheri/Documents/Scholastic-Lutherans/translated-pdfs/dogmatics/` with the same filenames. Word count including introduction and notes: 9,319. Notes: 7. Exact marked KJV fragments checked: 18.

## Rebuilding after an authorized change

From this work’s directory, run:

```sh
python3 audit/check-structure.py
python3 audit/check-kjv.py
python3 build-volume.py
```

The build needs Pandoc, LibreOffice and the Python dependencies used by the existing project pipeline. Read `build-volume.py` for the environment fallback. Recheck the changed text against the scan, regenerate the reports, inspect the rebuilt PDF and refresh the release hashes and library copies. Current DOCX contents pagination belongs to this build.

## Concurrent-work boundary

This continuation session claimed only `de-poenitentia`, `defensio-coniugii-sacerdotum`, `refutatio-abusuum-coenae-domini`, `sententiae-veterum-de-coena-domini`, and `sententiae-de-promovendo-evangelio`. It did not edit the other sessions’ works or the shared progress file. Check current ownership before claiming any further work; do not duplicate active translations.

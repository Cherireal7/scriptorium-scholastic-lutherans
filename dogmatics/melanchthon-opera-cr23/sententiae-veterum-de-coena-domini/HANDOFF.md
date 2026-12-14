# Testimonies of Ancient Writers concerning the Lord’s Supper — completed and reviewed

Completed 14 December 2026 in the five-work continuation batch. **Translation, independent source/editorial review, formatting and all-page PDF visual review are complete for the released files.** No required correction remains from those reviews.

Complete collection and conclusion printed at columns 733–752, with editorial bibliography at 727–732 summarized. The introduction identifies CR’s omission of the original Myconius dedication. Additions from later editions are not inserted.

Source: `../sources-original/cr23.pdf`, one-based PDF pages 439–451.

Authoritative master: `review/sententiae-veterum-de-coena-domini.md`. SHA-256: `078ea39c5510bef5275a09e8d292da77438f5a39ae746ee5aec074012b27aaa8`.

The `work/translation.md` file is frozen translator staging, not the authoritative release. Do not copy it over the reviewed master; in particular, the Refutation’s staging predates five final editorial corrections. Read the final master and audit report before making any future change.

## Deliverables

- `review/Melanchthon-Ancient-Testimonies-on-the-Lords-Supper.pdf` — 29 pages.
- `review/Melanchthon-Ancient-Testimonies-on-the-Lords-Supper.docx` — editable Word edition.
- `audit/REVIEW-REPORT.md` — consolidated review and scope record.
- `audit/release-manifest.json` — exact file hashes, counts and source ranges.

PDF and DOCX copies, verified byte-for-byte, are in `/Users/cheri/Documents/Scholastic-Lutherans/translated-pdfs/dogmatics/` with the same filenames. Word count including introduction and notes: 9,114. Notes: 9. Exact marked KJV fragments checked: 2.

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

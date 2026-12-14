# Scripture Testimonies on Furthering the Gospel — completed and reviewed

Completed 14 December 2026 in the five-work continuation batch. **Translation, independent source/editorial review, formatting and all-page PDF visual review are complete for the released files.** No required correction remains from those reviews.

Complete original preface, all thirty-four biblical headings and extracts, and the closing historical examples at columns 755–760. Editorial bibliography at 753–754 is summarized; the publisher’s colophon is outside the authorial text and is identified in the introduction.

Source: `../sources-original/cr23.pdf`, one-based PDF pages 452–455.

Authoritative master: `review/sententiae-de-promovendo-evangelio.md`. SHA-256: `28f1a8f4ece7bcc65f42379861fb9c969214093db15e4c57b74daa8fd3eac014`.

The `work/translation.md` file is frozen translator staging, not the authoritative release. Do not copy it over the reviewed master; in particular, the Refutation’s staging predates five final editorial corrections. Read the final master and audit report before making any future change.

## Deliverables

- `review/Melanchthon-Scripture-Testimonies-on-Furthering-the-Gospel.pdf` — 18 pages.
- `review/Melanchthon-Scripture-Testimonies-on-Furthering-the-Gospel.docx` — editable Word edition.
- `audit/REVIEW-REPORT.md` — consolidated review and scope record.
- `audit/release-manifest.json` — exact file hashes, counts and source ranges.

PDF and DOCX copies, verified byte-for-byte, are in `/Users/cheri/Documents/Scholastic-Lutherans/translated-pdfs/dogmatics/` with the same filenames. Word count including introduction and notes: 2,677. Notes: 30. Exact marked KJV fragments checked: 23.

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

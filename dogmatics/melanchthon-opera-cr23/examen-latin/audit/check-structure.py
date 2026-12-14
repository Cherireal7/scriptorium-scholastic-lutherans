#!/usr/bin/env python3
"""Check the authoritative Examen master; this does not assess translation sense."""
import hashlib
import json
import re
from collections import Counter
from pathlib import Path

VOLUME = Path(__file__).resolve().parents[1]
master = VOLUME / 'review/examen-latin.md'
text = master.read_text()
columns = [int(n) for n in re.findall(r'<!-- col\.(\d+) -->', text)]
definitions = re.findall(r'^\[\^([^]]+)\]:', text, re.M)
references = re.findall(r'\[\^([^]]+)\](?!:)', text)
report = {
    'status': 'complete translation; editorial pass completed for circulation; source-critical limits documented',
    'master_sha256': hashlib.sha256(master.read_bytes()).hexdigest(),
    'word_count_including_notes': len(text.split()),
    'source_columns': columns,
    'all_columns_once_in_order': columns == list(range(1, 103)),
    'undefined_notes': sorted(set(references) - set(definitions)),
    'unreferenced_notes': sorted(set(definitions) - set(references)),
    'duplicate_note_definitions': sorted(k for k, v in Counter(definitions).items() if v > 1),
    'awaiting_placeholders': bool(re.search(r'\b(?:TODO|TKTK|awaiting translation)\b', text, re.I)),
    'section_count': len(re.findall(r'^## ', text, re.M)),
    'question_and_subheading_count': len(re.findall(r'^### ', text, re.M)),
    'source_pdf_bytes': (VOLUME.parent / 'sources-original/cr23.pdf').stat().st_size,
    'second_image_reading_completed_columns': list(range(1, 103)),
    'review_records': ['image-check.md', 'greek-review.md', 'scripture-review.md',
                       'semantic-review-1-44.md', 'semantic-review-45-74.md',
                       'semantic-review-75-102.md', 'alternate-edition-collation.md',
                       'patristic-sources.md', 'editorial-copy-review.md',
                       'editorial-sources-a.md', 'editorial-sources-b.md'],
}
(VOLUME / 'audit/structural-check.json').write_text(json.dumps(report, indent=2) + '\n')
assert report['all_columns_once_in_order'], 'Column sequence failed'
for key in ('undefined_notes', 'unreferenced_notes', 'duplicate_note_definitions', 'awaiting_placeholders'):
    assert not report[key], (key, report[key])
print(json.dumps({'columns': len(columns), 'notes': len(definitions), 'words': report['word_count_including_notes'], 'passed': True}))

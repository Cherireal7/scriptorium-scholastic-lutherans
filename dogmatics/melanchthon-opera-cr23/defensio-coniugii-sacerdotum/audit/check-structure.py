#!/usr/bin/env python3
"""Reproducible structural checks; not certification of translation sense."""
from collections import Counter
from pathlib import Path
import hashlib,json,re
VOLUME=Path(__file__).resolve().parents[1]
p=VOLUME/'review/defensio-coniugii-sacerdotum.md'
s=p.read_text()
cols=[int(x) for x in re.findall(r'<!-- col\.(\d+) -->',s)]
spans=re.findall(r'<!-- cols\.([^>]+) -->',s)
defs=re.findall(r'^\[\^([^]]+)\]:',s,re.M)
refs=re.findall(r'\[\^([^]]+)\](?!:)',s)
r={
 'scope':'Structural integrity only; translation and source reviews are recorded separately.',
 'master_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),
 'words_including_introduction_and_notes':len(s.split()),
 'body_columns':cols,
 'body_columns_once_in_order':cols==list(range(673,693)),
 'full_width_preface_page_pairs':spans,
 'preface_pairs_correct':spans==['669–670', '671–672'],
 'distinct_note_definitions':len(defs),
 'undefined_notes':sorted(set(refs)-set(defs)),
 'unreferenced_notes':sorted(set(defs)-set(refs)),
 'duplicate_notes':sorted(k for k,v in Counter(defs).items() if v>1),
 'placeholder_found':bool(re.search(r'\b(?:TODO|TKTK|awaiting translation|TRANSLATION_PENDING)\b',s,re.I)),
 'headings':re.findall(r'^## (.+)',s,re.M),
 'questions_and_subheads':len(re.findall(r'^### ',s,re.M)),
}
assert r['body_columns_once_in_order'],'Incomplete or unordered body columns'
assert r['preface_pairs_correct'],'Original prefatory page-pair markers differ from the planned scope'
for key in ('undefined_notes','unreferenced_notes','duplicate_notes','placeholder_found'):
 assert not r[key],(key,r[key])
(VOLUME/'audit/structural-check.json').write_text(json.dumps(r,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({k:r[k] for k in ('words_including_introduction_and_notes','distinct_note_definitions','questions_and_subheads')}))

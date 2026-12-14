#!/usr/bin/env python3
"""Reproducible structural integrity checks; source sense requires the recorded image reviews."""
from collections import Counter
from pathlib import Path
import hashlib,json,re
VOLUME=Path(__file__).resolve().parents[1]
p=VOLUME/'review/enarratio-symboli-niceni.md'
s=p.read_text()
cols=[int(x) for x in re.findall(r'<!-- col\.(\d+) -->',s)]
preface=[int(x) for x in re.findall(r'<!-- CR 7 col\. (\d+) -->',s)]
editorial=re.findall(r'<!-- CR 23 cols\. ([^>]+) -->',s)
defs=re.findall(r'^\[\^([^]]+)\]:',s,re.M)
refs=re.findall(r'\[\^([^]]+)\](?!:)',s)
headings=re.findall(r'^## (.+)',s,re.M)
r={
 'scope':'Structure only. Full image comparisons are documented in the separate translation and independent review reports.',
 'master_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),
 'words_including_introduction_and_notes':len(s.split()),
 'body_columns':cols,
 'body_columns_once_in_order':cols==list(range(197,347)),
 'original_preface_columns':preface,
 'preface_columns_once_in_order':preface==list(range(575,580)),
 'editorial_column_pairs':editorial,
 'editorial_pairs_correct':editorial==['193–194','195–196'],
 'distinct_note_definitions':len(defs),
 'note_occurrences':len(refs),
 'undefined_notes':sorted(set(refs)-set(defs)),
 'unreferenced_notes':sorted(set(defs)-set(refs)),
 'duplicate_notes':sorted(k for k,v in Counter(defs).items() if v>1),
 'standalone_column_anchor_before_lowercase':re.findall(r'\n\n<!-- col\.(\d+) -->\s*\n\s*\n[a-z]',s),
 'placeholder_found':bool(re.search(r'\b(?:TODO|TKTK|awaiting translation|TRANSLATION_PENDING)\b',s,re.I)),
 'major_headings':headings,
 'major_headings_unique':len(headings)==len(set(headings)),
 'subheadings':re.findall(r'^### (.+)',s,re.M),
 'literal_numbered_paragraphs':re.findall(r'^([0-9IVXLCDM]+)\. (.+)',s,re.M),
 'final_source_words_retained':'Τέλος θεῷ δόξα' in s,
}
for key in ('body_columns_once_in_order','preface_columns_once_in_order','editorial_pairs_correct','major_headings_unique','final_source_words_retained'):
 assert r[key],key
for key in ('undefined_notes','unreferenced_notes','duplicate_notes','placeholder_found','standalone_column_anchor_before_lowercase'):
 assert not r[key],(key,r[key])
(VOLUME/'audit/structural-check.json').write_text(json.dumps(r,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({k:r[k] for k in ('words_including_introduction_and_notes','distinct_note_definitions','note_occurrences')}))

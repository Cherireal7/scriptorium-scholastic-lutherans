#!/usr/bin/env python3
"""Check the completed master, not the mere existence of staging files."""
from pathlib import Path
import collections,hashlib,json,re
b=Path(__file__).resolve().parents[1];p=b/'review/explicatio-symboli-niceni.md';s=p.read_text()
columns=list(map(int,re.findall(r'<!-- col\.(\d+) -->',s)))
assert columns==list(range(355,585)),'Body columns missing, duplicated or out of order'
for pair in ['347–348','349–350','351–352','353–354']:
 assert s.count(f'<!-- cols.{pair} -->')==1,f'Preliminary anchor {pair}'
refs=re.findall(r'\[\^([^\]]+)\](?!:)',s);defs=re.findall(r'(?m)^\[\^([^\]]+)\]:',s)
assert set(refs)==set(defs),f'Undefined or unused notes: {set(refs)^set(defs)}'
assert len(defs)==len(set(defs)),'Duplicate note definition'
assert not re.search(r'TODO|TKTK|INCOMPLETE TYPESETTING TEST',s),'Incomplete marker'
assert s.count('## Johann Sturio’s Original Dedication')==1
assert s.count('## Bindseil’s Bibliographical Introduction')==1
report={'master_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'body_columns_once_in_order':columns,'preliminary_column_pairs_once':True,'note_references':len(refs),'note_definitions':len(defs),'words_including_notes':len(s.split()),'headings':re.findall(r'^#{2,3} (.+)$',s,re.M),'scope':'Mechanical structure only; does not certify translation fidelity.'}
(b/'audit/structure-check.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n');print(json.dumps({k:v for k,v in report.items() if k not in ['headings','body_columns_once_in_order']},ensure_ascii=False))

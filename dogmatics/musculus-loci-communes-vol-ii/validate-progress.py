#!/usr/bin/env python3
"""Validate structural integrity; this does not replace visual source comparison."""
import json,re,hashlib
from collections import Counter
from pathlib import Path
B=Path(__file__).resolve().parent
master=B/'review/musculus-loci-vol-ii-1563.md'
s=master.read_text();errors=[]
definitions=re.findall(r'^\[\^([^\]]+)\]:',s,re.M)
body=re.sub(r'^\[\^[^\]]+\]:.*$','',s,flags=re.M)
references=re.findall(r'\[\^([^\]]+)\]',body)
for key,n in Counter(definitions).items():
 if n!=1:errors.append(f'duplicate note definition: {key}')
for key in sorted(set(references)-set(definitions)):errors.append(f'undefined note: {key}')
for key in sorted(set(definitions)-set(references)):errors.append(f'unused note: {key}')
ids=json.loads((B/'audit/source-inventory.json').read_text())['pages'];positions={p:i for i,p in enumerate(ids)}
anchors=re.findall(r'<!-- source: ([^>]+?) -->',body);last=-1
for a in anchors:
 pid=a.split()[0]
 if pid not in positions:errors.append(f'unknown image anchor: {a}');continue
 if positions[pid]<last:errors.append(f'out-of-order image: {a}')
 last=positions[pid]
questions=re.findall(r'^## Question ([IVX]+)\b',body,re.M)
ledger_path=B/'progress.json'
if ledger_path.exists():
 ledger=json.loads(ledger_path.read_text());expected=ledger['integrated_question_sequence']
 if questions!=expected:errors.append(f'questions disagree with ledger: {questions}')
 expected_images=ledger['integrated_source_images']
 actual=set(a.split()[0] for a in anchors)
 if actual!=set(expected_images):errors.append(f'source anchors differ from ledger: missing={set(expected_images)-actual}, extra={actual-set(expected_images)}')
 for report in ledger['comparison_records']:
  if not (B/report).is_file():errors.append(f'missing comparison record: {report}')
 if not ledger['volume_complete'] and 'Volume II remains incomplete' not in s:errors.append('missing incomplete notice')
 if len(ids)!=ledger['source_inventory_count']:errors.append('source count differs from ledger')
expected_loci=len(ledger['integrated_loci']) if ledger_path.exists() else 2
if len(re.findall(r'^# [IVX]+\. ',body,re.M))!=expected_loci:errors.append('locus headings disagree with ledger')
result={'master':str(master.relative_to(B)),'words_including_notes':len(s.split()),'note_definitions':len(definitions),'note_references':len(references),'source_anchors':len(anchors),'distinct_source_images':len(set(a.split()[0] for a in anchors)),'questions':len(questions),'sha256':hashlib.sha256(s.encode()).hexdigest(),'errors':errors,'limit':'Structural checks only. See separate image-comparison reports; no export or whole-volume completion is implied.'}
print(json.dumps(result,indent=2))
if errors:raise SystemExit(1)
(B/'audit/structural-validation.json').write_text(json.dumps(result,indent=2)+'\n')

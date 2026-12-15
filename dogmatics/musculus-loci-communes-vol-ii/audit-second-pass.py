#!/usr/bin/env python3
"""Collate recorded visual comparisons and verify complete manuscript coverage.

This script does not perform visual translation review. It associates the
separately completed human/agent comparison reports with source anchors and
checks that the assembled text still contains the compared later stages.
"""
from pathlib import Path
import hashlib,json,re
B=Path(__file__).resolve().parent
master=B/'review/musculus-loci-vol-ii-1563.md';s=master.read_text()
physical=json.loads((B/'audit/physical-sequence.json').read_text())
expected=physical['expected_translation_anchor_ids']
anchors=re.findall(r'<!-- source: (\S+).*? -->',s)
assert set(anchors)==set(expected),{'missing':sorted(set(expected)-set(anchors)),'extra':sorted(set(anchors)-set(expected))}
pairs=[('00-preliminaries','preliminaries'),('01-goodworks-a','goodworks-a'),('02-goodworks-b','goodworks-b'),('03-goodworks-c','goodworks-c'),('04-invocation-a','invocation-a'),('05-invocation-b','invocation-b'),('06-invocation-c','invocation-c'),('07-invocation-d','invocation-d')]
pairs += [(f'locus-{n:02}',f'locus-{n:02}') for n in range(3,30)]
pairs += [('index-loci','index-loci'),('index-subjects','index-subjects')]
by_image={p:[] for p in expected};stages=[]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def body(t):return re.sub(r'^\[\^[^]]+\]:.*$','',t,flags=re.M).strip()
def normalize(t):return re.sub(r'\s+',' ',re.sub(r'^# Locus ','# ',t,flags=re.M)).strip()
canonical_body=normalize(body(s));canonical_defs=dict(re.findall(r'^\[\^([^]]+)\]:(.*)$',s,re.M))
for stage,report in pairs:
 p=B/'work'/(stage+'.md');r=B/'audit'/(report+'.md')
 assert r.exists(),f'Missing separate comparison record: {r}'
 t=p.read_text();a=list(dict.fromkeys(re.findall(r'<!-- source: (\S+).*? -->',t)))
 for image in a:
  assert image in by_image,(stage,image)
  by_image[image].append(str(r.relative_to(B)))
 preserved=None
 if stage.startswith('locus-') or stage.startswith('index-'):
  preserved=normalize(body(t)) in canonical_body
  assert preserved,f'Compared stage body differs from master: {stage}'
  for key,value in re.findall(r'^\[\^([^]]+)\]:(.*)$',t,re.M):
   assert canonical_defs.get(key)==value,f'Compared stage note differs: {stage}/{key}'
 stages.append({'stage':str(p.relative_to(B)),'stage_sha256':sha(p),'comparison_report':str(r.relative_to(B)),'report_sha256':sha(r),'source_images':a,'later_stage_body_and_notes_preserved':preserved})
assert all(by_image.values()),[p for p,reports in by_image.items() if not reports]
q=re.findall(r'^## Question\b',s,re.M);loci=re.findall(r'^# [IVX]+\. ',s,re.M)
assert len(q)==209 and len(loci)==29,(len(q),len(loci))
result={'date':'2026-12-15','manuscript_sha256':sha(master),'physical_sequence_sha256':sha(B/'audit/physical-sequence.json'),'all_canonical_text_images_have_comparison_evidence':True,'source_inventory_identifiers':462,'distinct_compared_text_surfaces':len(by_image),'loci':len(loci),'questions':len(q),'reports':stages,'image_comparison_evidence':by_image,'method':'Collation of the separately recorded full saved-English/source-image comparisons; the physical audit independently screened every capture. Most textual comparisons were by the translator; Invocation Questions II–IIII and Loci XXVI–XXVII have independent separate-agent comparisons; XXIII was separately compared in three non-overlapping ranges by three agents. This script checks evidence coverage and later-stage assembly integrity; it does not itself read scans or certify historical attributions. Early-stage heading/margin normalization is recorded in audit/assembly.json.','limits':'Historical citations selectively checked; printed anomalies, unresolved readings and index-reference limitations remain disclosed in the edition and reports.'}
(B/'audit/second-pass-coverage.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({k:v for k,v in result.items() if k not in ['reports','image_comparison_evidence']},indent=2))

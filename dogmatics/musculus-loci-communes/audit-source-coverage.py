#!/usr/bin/env python3
"""Reconcile scan inventory with manuscript anchors/notes and saved tranche records.
Evidence inventory, not an automatic certification of translation fidelity.
"""
from pathlib import Path
import csv,hashlib,json,re
R=Path(__file__).resolve().parent
s=(R/'review/musculus-loci-vol-i-1563.md').read_text()
ids=json.loads((R/'audit/source-inventory.json').read_text())['pages']
pat=r'\b(?:PA\d+(?:-IA\d+)?|PP\d+|PT\d+)\b'
comments=re.findall(r'<!--.*?-->',s,re.S)
notes=dict(re.findall(r'^\[\^([^]]+)\]: (.*)$',s,re.M))
rows=list(csv.DictReader((R/'audit/progress.csv').open()))
dup=json.loads((R/'audit/source-sequence-index.json').read_text())['duplicates']
dup.update(json.loads((R/'audit/source-sequence-PA117-119.json').read_text())['duplicate_captures'])
blank=['PA258','PA258-IA1','PT6']
records=[]
for page in ids:
    matching_notes=[k for k,v in notes.items() if page in re.findall(pat,v)]
    anchors=[c for c in comments if re.search('source:',c,re.I) and page in re.findall(pat,c)]
    tranches=[r['tranche'] for r in rows if r['tranche'].startswith('T') and page in re.findall(pat,' '.join(r.values()))]
    status='duplicate' if page in dup else 'blank' if page in blank else 'explicitly_referenced' if matching_notes or anchors else 'tranche_record_only' if tranches else 'range_reference_only' if page=='PA260' else 'unaccounted'
    records.append({'image':page,'classification':status,'duplicate_of':dup.get(page),'source_anchors':len(anchors),'note_ids':matching_notes,'tranches':tranches})
report={'manuscript_sha256':hashlib.sha256(s.encode()).hexdigest(),'listed_images':len(ids),'duplicate_captures':len(dup),'blank_images':blank,'canonical_textual_images':len(ids)-len(dup)-len(blank),'unaccounted':[r['image'] for r in records if r['classification']=='unaccounted'],'qualification':'Reconciles saved evidence; does not substitute a second line-by-line comparison. PA260 falls inside the original loci index PA259–PA261, independently reread in A2. PA208 is covered by T244. Basil PA70-IA1/PA71 physical discontinuity remains disclosed.','images':records}
(R/'audit/source-coverage-reconciliation.json').write_text(json.dumps(report,indent=2,ensure_ascii=False)+'\n')
print({k:v for k,v in report.items() if k!='images'})
assert not report['unaccounted']

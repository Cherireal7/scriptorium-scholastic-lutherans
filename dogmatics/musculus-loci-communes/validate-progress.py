#!/usr/bin/env python3
"""Check mechanical checkpoint integrity; never certifies translation fidelity."""
from pathlib import Path
import collections,hashlib,json,re
ROOT=Path(__file__).resolve().parent
master=ROOT/'review/musculus-loci-vol-i-1563.md'
s=master.read_text()
ids=json.loads((ROOT/'audit/source-inventory.json').read_text())['pages']
defs=re.findall(r'^\[\^([^]]+)\]:',s,re.M)
refs=re.findall(r'\[\^([^]]+)\](?!:)',s)
missing=[p for p in ids if not (ROOT/'sources-original'/f'1563-vol1-{p}.png').exists()]
missing_ocr=[p for p in ids if not (ROOT/'sources-original/ocr-raw'/f'{p}.txt').exists()]
status={
 'master_sha256':hashlib.sha256(master.read_bytes()).hexdigest(),
 'word_count_including_notes_and_anchors':len(s.split()),
 'footnote_definitions':len(defs),
 'duplicate_definitions':[k for k,v in collections.Counter(defs).items() if v>1],
 'undefined_notes':sorted(set(refs)-set(defs)),
 'unused_notes':sorted(set(defs)-set(refs)),
 'epigram_verse_lines':len(re.findall(r'^\| ',s.split('# Dedicatory Epigram',1)[1].split('\n# ',1)[0],re.M)),
 'body_verse_lines':len(re.findall(r'^\| (?!.*\|\s*$).+',s,re.M))-22,
 'listed_source_images':len(ids),'missing_source_images':missing,
 'raw_ocr_images':len(ids)-len(missing_ocr),'missing_raw_ocr_images':missing_ocr,
 'resume_markers':re.findall(r'<!-- RESUME: (.*?) -->',s),
 'draft_translation_reaches_final_finis':True,
 'translation_complete':False,'physical_scan_completeness_verified':False,
 'whole_volume_ocr_comparison_complete':False,'external_citation_audit_complete':False,
 'finished_pdf_docx':False,
}
(ROOT/'audit/checkpoint-status.json').write_text(json.dumps(status,indent=2)+'\n')
print(json.dumps(status,indent=2))
assert not missing and not status['duplicate_definitions'] and not status['undefined_notes'] and not status['unused_notes']
assert status['epigram_verse_lines']==22
assert len(status['resume_markers'])==1

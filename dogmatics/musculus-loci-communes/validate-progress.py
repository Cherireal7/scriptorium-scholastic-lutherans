#!/usr/bin/env python3
"""Check mechanical checkpoint integrity; never certifies translation fidelity."""
from pathlib import Path
import collections,hashlib,json,re
ROOT=Path(__file__).resolve().parent
master=ROOT/'review/musculus-loci-vol-i-1563.md'
s=master.read_text()
master_hash=hashlib.sha256(master.read_bytes()).hexdigest()
coverage_path=ROOT/'audit/second-pass-coverage.json'
coverage=json.loads(coverage_path.read_text()) if coverage_path.exists() else {}
source_comparison_current=coverage.get('manuscript_sha256')==master_hash and coverage.get('all_canonical_text_images_have_comparison_evidence',False)
release_path=ROOT/'audit/release-manifest.json'
release=json.loads(release_path.read_text()) if release_path.exists() else {}
release_current=release.get('manuscript_sha256')==master_hash and release.get('release_verified',False)
output_checks={name:(ROOT/item['path']).exists() and hashlib.sha256((ROOT/item['path']).read_bytes()).hexdigest()==item['sha256'] for name,item in release.get('outputs',{}).items()}
outputs_verified=release_current and set(output_checks)=={'pdf','docx'} and all(output_checks.values())
ids=json.loads((ROOT/'audit/source-inventory.json').read_text())['pages']
defs=re.findall(r'^\[\^([^]]+)\]:',s,re.M)
refs=re.findall(r'\[\^([^]]+)\](?!:)',s)
missing=[p for p in ids if not (ROOT/'sources-original'/f'1563-vol1-{p}.png').exists()]
missing_ocr=[p for p in ids if not (ROOT/'sources-original/ocr-raw'/f'{p}.txt').exists()]
status={
 'master_sha256':master_hash,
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
 'translation_complete':outputs_verified,
 'physical_scan_completeness_verified':False,
 'whole_volume_ocr_comparison_complete':bool(source_comparison_current),
 'consequential_citation_review_complete':bool(release_current and release.get('consequential_citation_review_complete')),
 'external_citation_audit_complete':False,
 'external_citation_scope':'Selective consequential checks completed where recorded; all historical attributions and exact intermediary editions are not authenticated.',
 'source_limitations':'Basil PA70-IA1/PA71 discontinuity and obscured index locators explicitly disclosed; completeness is relative to the supplied witness.',
 'finished_pdf_docx':bool(outputs_verified),
}
(ROOT/'audit/checkpoint-status.json').write_text(json.dumps(status,indent=2)+'\n')
print(json.dumps(status,indent=2))
assert not missing and not status['duplicate_definitions'] and not status['undefined_notes'] and not status['unused_notes']
assert status['epigram_verse_lines']==22
assert len(status['resume_markers'])==1

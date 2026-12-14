#!/usr/bin/env python3
"""Reconcile recorded semantic comparisons; this does not perform a translation audit."""
from pathlib import Path
import hashlib
import json

ROOT = Path(__file__).resolve().parent
AUDIT = ROOT / 'audit'
coverage = json.loads((AUDIT / 'source-coverage-reconciliation.json').read_text())
records = {}

def add(page, report, detail):
    records.setdefault(page, []).append({'report': report, 'detail': detail})

prelim = json.loads((AUDIT / 'preliminary-second-comparison.json').read_text())
for page in prelim['images']:
    add(page, 'preliminary-second-comparison.json', prelim['method'])

# These previously completed reviews explicitly cover the opening pages.
for n in range(1, 10):
    for page in [f'PA{n}', f'PA{n}-IA1']:
        add(page, 'locus-i-second-comparison.json', 'Complete page within Locus I second scan comparison')
add('PA10', 'locus-i-second-comparison.json', 'Upper portion: conclusion of Locus I')
add('PA10', 'locus-ii-second-comparison.json', 'Lower portion: Locus II opening')
for page in ['PA10-IA1', 'PA11', 'PA11-IA1', 'PA12', 'PA12-IA1', 'PA13', 'PA13-IA1', 'PA14']:
    add(page, 'locus-ii-second-comparison.json', 'Complete page within outline, catena, Questions I–II review')
add('PA14-IA1', 'locus-ii-second-comparison.json', 'Upper portion through end of Question II; lower portion recorded separately')

for file in sorted(AUDIT.glob('second-pass-*.json')):
    report = json.loads(file.read_text())
    for key in ['pages', 'reviewed', 'reviewed_pages']:
        for row in report.get(key, []):
            page = row.get('id', row.get('page'))
            add(page, file.name, row)
    for prior in report.get('reused_prior_audits', []):
        for page in prior['pages']:
            add(page, prior['record'], prior['scope'] + ' Explicitly reused, not a fresh review in the later report.')

# A2 compares all 171 questions and their original folios, not just headings.
for page in ['PA259', 'PA259-IA1', 'PA260', 'PA260-IA1']:
    add(page, 'whole-volume-question-concordance.json', 'A2: original loci/question index compared with body; all entries retained')
add('PA261', 'whole-volume-question-concordance.json', 'A2: upper portion, end of original loci/question index; lower subject-index opening recorded separately')

images = []
for item in coverage['images']:
    page = item['image']
    duplicate = item['duplicate_of']
    blank = page in coverage['blank_images']
    images.append({
        'image': page,
        'classification': 'blank' if blank else 'duplicate_capture' if duplicate else 'text',
        'duplicate_of': duplicate,
        'comparison_evidence': records.get(page, []),
        'accounted': blank or bool(duplicate) or page in records,
    })

missing = [x['image'] for x in images if not x['accounted']]
uncompared_text = [x['image'] for x in images if x['classification'] == 'text' and not x['comparison_evidence']]
result = {
    'date': '2026-12-14',
    'manuscript_sha256': hashlib.sha256((ROOT / 'review/musculus-loci-vol-i-1563.md').read_bytes()).hexdigest(),
    'listed_images': len(images),
    'canonical_text_images': sum(x['classification'] == 'text' for x in images),
    'canonical_text_images_with_comparison_evidence': sum(x['classification'] == 'text' and bool(x['comparison_evidence']) for x in images),
    'uncompared_canonical_text_images': uncompared_text,
    'all_canonical_text_images_have_comparison_evidence': not uncompared_text,
    'unaccounted_images': missing,
    'qualification': 'Reconciles actual saved semantic comparison reports. It does not independently reread the text or authenticate every historical attribution. PA10, PA14-IA1 and PA261 are covered by complementary partial-page reports. The Basil discontinuity at PA70-IA1/PA71 and obscured index references remain disclosed.',
    'images': images,
}
(AUDIT / 'second-pass-coverage.json').write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n')
print(json.dumps({k: v for k, v in result.items() if k != 'images'}, ensure_ascii=False, indent=2))

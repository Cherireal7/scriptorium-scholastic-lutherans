#!/usr/bin/env python3
"""Build a review PDF without changing the authoritative translation master."""
import hashlib
import importlib.util
import json
import re
from pathlib import Path

VOLUME = Path(__file__).resolve().parent
ROOT = VOLUME.parents[2]
MASTER = VOLUME / 'review/examen-latin.md'
SHARED = ROOT / 'shared/build-mac.py'
spec = importlib.util.spec_from_file_location('house_build', SHARED)
builder = importlib.util.module_from_spec(spec)
spec.loader.exec_module(builder)


def main():
    before = MASTER.read_bytes()
    source = before.decode()
    # The title and status move to dedicated front matter in this derived copy.
    body = source[source.index('## Translator’s Introduction'):]
    body = re.sub(r'(?m)^## ', '# ', body)
    body = re.sub(r'(?m)^### ', '## ', body)
    # Preserve the source's verse line breaks in the derived print copy.
    body = re.sub(r'(?m)^([\u0370-\u03ff\u1f00-\u1fff][^\n]*)\n(?=[\u0370-\u03ff\u1f00-\u1fff])', r'\1  \n', body)
    # Pandoc supplies the actual apparatus heading after collecting definitions.
    body = body.replace('\n# Translator’s Notes\n', '\n')
    build = VOLUME / 'review/build'
    build.mkdir(parents=True, exist_ok=True)
    (build / 'print-source.md').write_text(body)
    cfg = json.loads((VOLUME / 'build.json').read_text())
    builder.CSS += '''
@page :right { margin-left: 0.80in; margin-right: 0.58in; }
@page :left { margin-left: 0.58in; margin-right: 0.80in; }
section.level1, section.footnotes { break-before: right; }
h1, h2, h3, h4 { break-inside: avoid; }
@page :blank { @top-center { content: none; } @bottom-center { content: none; } }
.blank { min-height: 1in; }
'''
    pages = None
    for iteration in range(5):
        entries, pdf = builder.render(VOLUME, cfg, pages)
        found, total = builder.find_pages(entries, pdf)
        if found == pages:
            break
        pages = found
    else:
        raise RuntimeError('Contents pagination did not converge')
    missing = [title for i, (_, title, _) in enumerate(entries) if i not in found]
    if missing:
        raise RuntimeError(f'Unresolved contents entries: {missing}')
    assert MASTER.read_bytes() == before, 'Authoritative master changed during build'
    report = {
        'status': 'review PDF; source and publication audit incomplete',
        'master_sha256': hashlib.sha256(before).hexdigest(),
        'pdf': str(pdf.relative_to(VOLUME)),
        'pages': total,
        'contents_entries': len(entries),
        'contents_pagination_converged': True,
        'master_unchanged': True,
        'layout_limitations': ['Chrome does not consistently enforce recto openers; final print layout needs another pass.', 'Review PDF uses continuous physical pagination; final front-matter pagination remains pending.'],
        'major_heading_pages': [{'title': title, 'page': found[i]} for i, (level, title, _) in enumerate(entries) if level == 1],
    }
    (VOLUME / 'audit/build-review.json').write_text(json.dumps(report, ensure_ascii=False, indent=2)+'\n')
    print(json.dumps({'pdf': str(pdf), 'pages': total, 'contents_entries': len(entries)}))


if __name__ == '__main__':
    main()

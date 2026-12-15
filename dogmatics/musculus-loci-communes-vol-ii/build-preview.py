#!/usr/bin/env python3
"""Rebuild matching house-format DOCX/PDF review proofs, without a release claim."""
from pathlib import Path
import hashlib
import re
import json
import os
import subprocess
import tempfile
import sys
import xml.etree.ElementTree as E
from xml.sax.saxutils import escape

vol=Path(__file__).resolve().parent
root=vol.parents[1]
review=vol/'review'
master=review/'musculus-loci-vol-ii-1563.md'
build=review/'build';build.mkdir(exist_ok=True)
reading_edition='--reading-edition' in sys.argv
stem='Musculus-Theological-Commonplaces-1563-Vol-II-English' if reading_edition else 'Musculus-Loci-1563-Vol-II-WORK-IN-PROGRESS'
docx=build/'house-proof.docx'
master_bytes=master.read_bytes()
master_hash=hashlib.sha256(master_bytes).hexdigest()
if reading_edition:
    audit=json.loads((vol/'audit/second-pass-coverage.json').read_text())
    if not audit['all_canonical_text_images_have_comparison_evidence'] or audit['manuscript_sha256']!=master_hash:
        raise RuntimeError('Reading edition requires complete, current source-comparison evidence')
preview = re.sub(r'(?m)^# Notes\s*$', '', master_bytes.decode())
# Replace the work-log banner with the edition's separately generated front matter.
preview = '---\nlang: en-US\n---\n\n' + preview[preview.index('<!-- source: PP1 -->'):]
# A scan-page boundary is not a paragraph boundary within a sentence.
# Only the reviewed contexts are joined; the canonical anchors remain intact.
join_record=json.loads((vol/'audit/paragraph-page-joins.json').read_text())
if join_record['manuscript_sha256']!=master_hash:
    raise RuntimeError('Paragraph-join review must match the current manuscript')
join_contexts={x['image']:x for x in join_record['joins']}
joined=[]
def join_page(m):
    previous,image_id,following=m[1],m[2],m[3]
    context=join_contexts.get(image_id)
    if not context or not previous.endswith(context['before']) or not following.startswith(context['after']):
        return m[0]
    joined.append(image_id)
    return previous+' '+following
before_join=preview
preview=re.sub(r'([^\n]+)\n[ \t\n]*<!-- source: (\S+).*? -->[ \t\n]*\n([^\n]+)',join_page,preview)
assert joined==[x['image'] for x in join_record['joins']], 'Reviewed page joins changed'
def visible_without_whitespace(t):
    return re.sub(r'\s+','',re.sub(r'<!--.*?-->','',t,flags=re.S))
assert visible_without_whitespace(before_join)==visible_without_whitespace(preview), 'Page joins changed text'
# Source numerals are textual evidence, not automatically generated labels.
# In particular, Word must not normalize IIII to IV or restart a sequence.
# A blank line before each literal marker also preserves adjacent index items
# as separate paragraphs when Pandoc no longer treats them as a list.
literal_markers=re.findall(r'(?m)^(\d+|[IVXLCDM]+)\.(?=\s|$)',preview)
preview = re.sub(r'(?m)^(\d+|[IVXLCDM]+)\.(?=\s|$)', lambda m: '\n'+m[1]+r'\.', preview)
(build/'reading-edition.md').write_text(preview)
subprocess.run(['pandoc',str(build/'reading-edition.md'),'-f','markdown+smart','-t','docx',
    '--reference-doc='+str(root/'shared/reference-custom.docx'),'-o',str(docx)],check=True)
(build/'pandoc-source.docx').write_bytes(docx.read_bytes())
subprocess.run(['python3',str(vol/'format-preview-docx.py'),str(docx)]+(['--reading-edition'] if reading_edition else []),check=True)
soffice='/Applications/LibreOffice.app/Contents/MacOS/soffice'
with tempfile.TemporaryDirectory(prefix='musculus-ii-preview-') as work:
    temp=Path(work)
    profile=temp/'profile'
    subprocess.run([soffice,'-env:UserInstallation='+profile.as_uri(),'--headless','--terminate_after_init'],check=True,timeout=60)
    basic=profile/'user/basic/Standard';basic.mkdir(parents=True,exist_ok=True)
    (basic/'script.xlb').write_text('''<?xml version="1.0" encoding="UTF-8"?><library:library xmlns:library="http://openoffice.org/2000/library" library:name="Standard" library:readonly="false" library:passwordprotected="false"><library:element library:name="Module1"/></library:library>''')
    (basic.parent/'script.xlc').write_text('''<?xml version="1.0" encoding="UTF-8"?><library:libraries xmlns:library="http://openoffice.org/2000/library" xmlns:xlink="http://www.w3.org/1999/xlink"><library:library library:name="Standard" library:link="false"/></library:libraries>''')
    E.register_namespace('script','http://openoffice.org/2000/script')
    macro=E.fromstring((vol/'refresh-proof-fields.xba').read_text())
    lines=macro.text.splitlines()
    lines=[('path = "'+docx.as_uri()+'"') if x.startswith('path = ') else x for x in lines]
    macro.text='\n'.join(lines)
    (basic/'Module1.xba').write_bytes(E.tostring(macro,encoding='utf-8',xml_declaration=True))
    config=temp/'fonts.conf'
    config.write_text('''<?xml version="1.0"?><!DOCTYPE fontconfig SYSTEM "urn:fontconfig:fonts.dtd"><fontconfig>'''+''.join('<dir>'+escape(str(p))+'</dir>' for p in [Path('/System/Library/Fonts'),Path('/Library/Fonts'),Path.home()/'Library/Fonts',Path('/Applications/LibreOffice.app/Contents/Resources/fonts')])+'<cachedir>'+escape(str(temp/'font-cache'))+'</cachedir></fontconfig>')
    env=dict(os.environ,FONTCONFIG_FILE=str(config))
    (build/'house-proof.pdf').unlink(missing_ok=True)
    subprocess.run([soffice,'-env:UserInstallation='+profile.as_uri(),'--headless','--norestore','--nofirststartwizard','macro:///Standard.Module1.Main()'],env=env,check=True,timeout=1200)
    pdf=build/'house-proof.pdf'
    if not pdf.exists():raise RuntimeError('LibreOffice did not produce the PDF')
    text=subprocess.run(['pdftotext',str(pdf),'-'],text=True,capture_output=True,check=True).stdout
    if 'Update this field in Word or LibreOffice' in text:raise RuntimeError('TOC was not expanded')
    if hashlib.sha256(master.read_bytes()).hexdigest()!=master_hash:
        raise RuntimeError('Manuscript changed during build; rerun before publishing proofs')
    for ext in ['docx','pdf']:
        source=build/('house-proof.'+ext)
        (review/(stem+'.'+ext)).write_bytes(source.read_bytes())
    record={'manuscript_sha256':master_hash,
            'proof_status':'English reading edition; source comparison complete; disclosed textual and historical limitations' if reading_edition else 'Working proof of the current canonical translation; see progress.json for extent; not a finished edition',
            'output_stem':stem,
            'literal_numbered_markers_preserved':len(literal_markers),
            'reviewed_sentence_page_joins':len(joined),
            'layout':'Royal; Palatino 11; IM FELL English titles; mirrored margins; recto sections; live running heads; expanded TOC',
            'pdf_pages':len(text.split('\f'))-1,
            'outputs':{ext:hashlib.sha256((review/(stem+'.'+ext)).read_bytes()).hexdigest() for ext in ['pdf','docx']}}
    (build/'proof-manifest.json').write_text(json.dumps(record,indent=2)+'\n')
    print(json.dumps(record,indent=2),flush=True)

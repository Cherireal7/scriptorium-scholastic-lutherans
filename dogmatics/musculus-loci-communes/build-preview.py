#!/usr/bin/env python3
"""Rebuild matching house-format DOCX/PDF review proofs, without a release claim."""
from pathlib import Path
import hashlib
import re
import json
import os
import subprocess
import tempfile
import xml.etree.ElementTree as E
from xml.sax.saxutils import escape

vol=Path(__file__).resolve().parent
root=vol.parents[1]
review=vol/'review'
master=review/'musculus-loci-vol-i-1563.md'
build=review/'build';build.mkdir(exist_ok=True)
stem='Musculus-Loci-1563-Vol-I-WORK-IN-PROGRESS'
docx=build/'house-proof.docx'
master_bytes=master.read_bytes()
master_hash=hashlib.sha256(master_bytes).hexdigest()
preview = re.sub(r'(?m)^# Notes\s*$', '', master_bytes.decode())
preview = re.sub(r'(?m)^(\d+)\.$', lambda m: m[1] + r'\.', preview)
(build/'reading-edition.md').write_text(preview)
subprocess.run(['pandoc',str(build/'reading-edition.md'),'-f','markdown+smart','-t','docx',
    '--reference-doc='+str(root/'shared/reference-custom.docx'),'-o',str(docx)],check=True)
(build/'pandoc-source.docx').write_bytes(docx.read_bytes())
subprocess.run(['python3',str(vol/'format-preview-docx.py'),str(docx)],check=True)
soffice='/Applications/LibreOffice.app/Contents/MacOS/soffice'
with tempfile.TemporaryDirectory(prefix='musculus-preview-') as work:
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
            'proof_status':'Complete-volume draft through final FINIS; verification unfinished; unresolved readings disclosed',
            'layout':'Royal; Palatino 11; IM FELL English titles; mirrored margins; recto sections; live running heads; expanded TOC',
            'pdf_pages':len(text.split('\f'))-1,
            'outputs':{ext:hashlib.sha256((review/(stem+'.'+ext)).read_bytes()).hexdigest() for ext in ['pdf','docx']}}
    (build/'proof-manifest.json').write_text(json.dumps(record,indent=2)+'\n')
    print(json.dumps(record,indent=2),flush=True)

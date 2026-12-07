#!/usr/bin/env python3
"""Build the entire working manuscript as clearly labelled review proofs."""
from pathlib import Path
import importlib.util, subprocess, re, hashlib
root=Path(__file__).resolve().parents[2]
vol=Path(__file__).resolve().parent
review=vol/'review'
master=review/'andreae-disputationes.md'
stem='Andreae-Collected-Disputations-1593-English-REVIEW-PROOF'
spec=importlib.util.spec_from_file_location('housebuild',root/'shared/build-mac.py')
house=importlib.util.module_from_spec(spec);spec.loader.exec_module(house)
notice='''# Andreae: Collected Theological Disputations

English translation of the Montbéliard edition, 1593.

Scholastic Lutherans — complete first draft for review.

**REVIEW PROOF: full source-fidelity and quotation audits remain in progress. This is not a publication-ready edition.**

Translation prepared with Astra. The first two opening translations were made afresh with the rest of this manuscript. The original prefaces, dedication, index, poem, all fifty indexed disputations, and embedded supplementary texts are included. Editorial notes distinguish source anomalies and unresolved readings. Source page anchors remain in the editable master.

Copyright © 2026 The Scholastic Lutherans translation team. English translation licensed under CC BY-NC-SA 4.0. The sixteenth-century source is in the public domain.

'''
md=notice+master.read_text()
build=review/'build';build.mkdir(exist_ok=True)
body=subprocess.run(['pandoc','-f','markdown+smart','-t','html5','--section-divs','--wrap=none','--toc','--toc-depth=1','--standalone'],input=md,text=True,capture_output=True,check=True)
if body.stderr: print(body.stderr)
css=house.CSS+'''\n@page :left {margin-left:.58in; margin-right:.8in;} @page :right {margin-left:.8in; margin-right:.58in;} @page {margin-top:.65in; margin-bottom:.65in; @top-center {content:"Andreae · Review proof · Audit pending";font-family:Palatino,serif;font-size:8pt;}} section.level1 {break-before:right;} h1 {font-size:26pt;} nav#TOC {break-before:right;break-after:page;} nav#TOC ul {list-style:none;padding-left:0;} nav#TOC li {font-size:10pt;margin-bottom:5pt;}'''
page=body.stdout.replace('</head>','<style>'+css+'</style></head>')
page=re.sub(r'<title>.*?</title>','<title>Andreae — Complete English Review Proof</title>',page)
# Keep PDF named destinations within the reader specification's name limit.
for anchor in set(re.findall(r'id="([^"]+)"', page)):
    if len(anchor.encode('utf-8')) > 100:
        short='section-'+hashlib.sha256(anchor.encode()).hexdigest()[:20]
        page=page.replace('id="'+anchor+'"', 'id="'+short+'"')
        page=page.replace('href="#'+anchor+'"', 'href="#'+short+'"')
ht=build/'review-proof.html';ht.write_text(page)
subprocess.run(['pandoc','-f','markdown+smart','-t','docx','--reference-doc='+str(root/'shared/reference-custom.docx'),'--toc','--toc-depth=1','-o',str(review/(stem+'.docx'))],input=md,text=True,check=True)
subprocess.run([house.CHROME,'--headless=new','--disable-gpu','--no-pdf-header-footer','--generate-pdf-document-outline','--print-to-pdf='+str(review/(stem+'.pdf')),ht.as_uri()],capture_output=True,check=True,timeout=1200)
print('Built',stem+'.pdf','and .docx',flush=True)

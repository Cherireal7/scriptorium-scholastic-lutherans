#!/usr/bin/env python3
"""Validate the generated reading edition against its master and live contents."""
from pathlib import Path
import subprocess,xml.etree.ElementTree as E,zipfile,json,re,unicodedata,hashlib
ROOT=Path(__file__).resolve().parent;build=ROOT/'review/build';pdf=build/'house-proof.pdf'
ns={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main'};W='{'+ns['w']+'}'
prep=json.loads((build/'reading-edition-preparation.json').read_text())
assert prep['manuscript_sha256']==hashlib.sha256((ROOT/'review/andreae-disputationes.md').read_bytes()).hexdigest()
with zipfile.ZipFile(build/'house-proof.docx') as z:
 doc=E.fromstring(z.read('word/document.xml'));notes=E.fromstring(z.read('word/footnotes.xml'))
 byid={n.get(W+'id'):''.join(t.text or '' for t in n.iter(W+'t')) for n in notes}
 refs=doc.findall('.//w:footnoteReference',ns)
 assert len(refs)==prep['total_printed_notes']
 assert all(r.get(W+'id') in byid for r in refs)
 for r in prep['repeat_note_map']:
  assert byid[refs[r['printed_note']-1].get(W+'id')].strip()=='See editorial note '+str(r['first_note'])+'.'
 toc=[]
 for p in doc.findall('.//w:p',ns):
  st=p.find('w:pPr/w:pStyle',ns)
  if st is not None and st.get(W+'val')=='TOC1':
   ts=[t.text or '' for t in p.iter(W+'t')];toc.append((''.join(ts[:-1]),int(ts[-1])))
texts=subprocess.run(['pdftotext','-layout',str(pdf),'-'],check=True,capture_output=True,text=True).stdout.split('\f')[:-1]
def norm(s):return re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFKD',s).lower())
toc_errors=[]
for title,page in toc:
 physical=page+4
 if norm(title) not in norm(texts[physical-1]):toc_errors.append({'title':title,'printed_page':page,'physical_page':physical})
assert not toc_errors,toc_errors
bbox=build/'reading-edition-bbox.xhtml'
subprocess.run(['pdftotext','-bbox',str(pdf),str(bbox)],check=True,stderr=subprocess.DEVNULL)
x={'x':'http://www.w3.org/1999/xhtml'};pages=E.parse(bbox).findall('.//x:page',x);issues=[];blanks=[]
for i,p in enumerate(pages,1):
 words=p.findall('.//x:word',x)
 if not words:blanks.append(i)
 for w in words:
  if float(w.get('xMin'))<12 or float(w.get('yMin'))<12 or float(w.get('xMax'))>float(p.get('width'))-12 or float(w.get('yMax'))>float(p.get('height'))-12:issues.append(i)
assert not issues,issues
assert all(i%2==0 for i in blanks),blanks
fonts=subprocess.run(['pdffonts',str(pdf)],check=True,capture_output=True,text=True).stdout
assert all(re.search(r'\s+(yes|no)\s+(yes|no)\s+(yes|no)\s+\d+\s+\d+\s*$',l).group(1)=='yes' for l in fonts.splitlines()[2:]),fonts
assert 'Update this field' not in ''.join(texts)
record={'status':'passed','pdf_sha256':hashlib.sha256(pdf.read_bytes()).hexdigest(),'pages':len(pages),'contents_entries_verified':len(toc),'footnote_references_verified':len(refs),'unique_full_notes_preserved':prep['unique_full_notes'],'repeated_note_targets_verified':len(prep['repeat_note_map']),'translated_body_preserved':prep['translated_body_preserved'],'boundary_issues':issues,'blank_pages':blanks,'fonts_embedded':True,'scope':'Document integrity, contents destinations, note numbering, fonts and page boundaries; not exhaustive historical citation authentication or a substitute for visual inspection.'}
(build/'reading-edition-validation.json').write_text(json.dumps(record,indent=2)+'\n')
print(json.dumps(record,indent=2))
(build/'section-opening-pages.json').write_text(json.dumps([p+4 for t,p in toc]))

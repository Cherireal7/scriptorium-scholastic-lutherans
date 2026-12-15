#!/usr/bin/env python3
"""Check complete review exports; does not certify historical/translation accuracy.
Requires PyMuPDF. Run after build-preview.py with the same manuscript.
"""
from pathlib import Path
import collections, hashlib, json, re, zipfile, unicodedata
import xml.etree.ElementTree as E
import pymupdf
ROOT=Path(__file__).resolve().parent
B=ROOT/'review/build'
W='{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
def xml(stem,part):
    with zipfile.ZipFile(B/(stem+'.docx')) as z:
        return E.fromstring(z.read('word/'+part+'.xml'))
def paragraphs(node):
    result=[]
    for p in node.iter(W+'p'):
        parts=[]
        for r in p.iter(W+'r'):
            style=r.find('./'+W+'rPr/'+W+'rStyle')
            text=''.join(t.text or '' for t in r.iter(W+'t'))
            if style is not None and style.get(W+'val')=='HouseFootnoteSeparator':
                assert text==',\u2009',repr(text)
                continue
            parts.append(text)
        result.append(''.join(parts))
    return result
def digest(path): return hashlib.sha256(path.read_bytes()).hexdigest()
source=xml('pandoc-source','document'); final=xml('house-proof','document')
src=[s for s in paragraphs(source) if s.strip()]
dst=[s for s in paragraphs(final) if s.strip()]
position=0;missing=[]
for number,s in enumerate(src,1):
    try: position=dst.index(s,position)+1
    except ValueError:missing.append({'paragraph':number,'text':s})
source_notes=xml('pandoc-source','footnotes'); final_notes=xml('house-proof','footnotes')
def note_map(tree):
    return {n.get(W+'id'):paragraphs(n) for n in tree.findall(W+'footnote')}
a=note_map(source_notes); b=note_map(final_notes)
sr=[r.get(W+'id') for r in source.iter(W+'footnoteReference')]
fr=[r.get(W+'id') for r in final.iter(W+'footnoteReference')]
# LO may renumber note IDs; compare the actual note at every reference.
notes_equal=len(sr)==len(fr) and all(a[x]==b[y] for x,y in zip(sr,fr))
pdf=pymupdf.open(B/'house-proof.pdf')
major=[x for x in pdf.get_toc() if x[0]==1]
toc_start=next(i for i,p in enumerate(pdf) if 'Table of Contents' in p.get_text())
first_source=major[1][2]-1
toc_pages=range(toc_start,first_source)
toc_links=[l for i in toc_pages for l in sorted(pdf[i].get_links(),key=lambda link:link['from'].y0) if l.get('kind')==pymupdf.LINK_GOTO]
toc_text='\n'.join(pdf[i].get_text() for i in toc_pages)
toc_numbers=[int(m) for m in re.findall(r'\.{2,}\s*(\d+)',toc_text)]
expected=[x[2]-4 for x in major]
fonts={};outside=[];replacement=[];trim=[]
for i,page in enumerate(pdf):
    if abs(page.rect.width-442.08)>0.2 or abs(page.rect.height-663.12)>0.2:trim.append(i+1)
    for f in page.get_fonts(): fonts[f[0]]=f[3]
    for block in page.get_text('dict')['blocks']:
        for line in block.get('lines',[]):
            for span in line['spans']:
                x0,y0,x1,y1=span['bbox']
                if span['text'].strip() and (x0<0 or y0<0 or x1>page.rect.width+0.5 or y1>page.rect.height+0.5):
                    outside.append({'page':i+1,'text':span['text'],'bbox':span['bbox']})
                if '\ufffd' in span['text']: replacement.append(i+1)
unembedded=[name for xref,name in fonts.items() if not pdf.extract_font(xref)[3]]
# Compare normalized textual content in the PDF itself, independently of DOCX.
# Superscript note markers and running furniture are excluded by house sizes.
# Split table rows require removing repeated column headings at page boundaries.
def normalized(text):
    return ''.join(c for c in unicodedata.normalize('NFKC',text).lower() if c.isalnum())
body_parts=[];note_parts=[];index_parts=[]
index_start=next((x[2] for x in major if x[1]=='Original Subject Index'),len(pdf)+1)
for page_number,page in enumerate(pdf,1):
    for block in page.get_text('dict')['blocks']:
        for line in block.get('lines',[]):
            for span in line['spans']:
                if span['size']>=10.5:
                    body_parts.append(span['text'])
                    if page_number>=index_start:
                        index_parts.append(span['text'])
                if 9.4<span['size']<9.6:note_parts.append(span['text'])
body_text=normalized(' '.join(body_parts));index_text=normalized(' '.join(index_parts))
note_text=normalized(' '.join(note_parts))
long_paragraphs=[text for text in src if len(text.strip())>=30]
pdf_missing_paragraphs=[text for text in long_paragraphs if normalized(text) not in body_text and normalized(text) not in index_text]
pdf_missing_notes=[note_id for note_id in sr if normalized(''.join(a[note_id])) not in note_text]
manifest=json.loads((B/'proof-manifest.json').read_text())
record={
 'manuscript_sha256':digest(ROOT/'review/musculus-loci-vol-ii-1563.md'),
 'build_matches_manuscript':manifest['manuscript_sha256']==digest(ROOT/'review/musculus-loci-vol-ii-1563.md'),
 'source_paragraphs':len(src),'all_source_paragraphs_preserved_in_order':not missing,
 'missing_paragraphs':missing,'source_note_occurrences':len(sr),'export_note_occurrences':len(fr),
 'all_notes_preserved_at_corresponding_references':notes_equal,
 'pdf_pages':len(pdf),'major_sections':len(major),
 'pdf_long_paragraphs_checked':len(long_paragraphs),'pdf_missing_normalized_paragraphs':pdf_missing_paragraphs,
 'pdf_note_text_occurrences_checked':len(sr),'pdf_missing_normalized_notes':pdf_missing_notes,
 'all_major_sections_recto':all(x[2]%2==1 for x in major),
 'toc_page_numbers_match_bookmarks':toc_numbers==expected,
 'toc_link_destinations_match_bookmarks':[l['page']+1 for l in toc_links]==[x[2] for x in major],
 'trim_exceptions':trim,'unembedded_fonts':unembedded,'fonts':list(fonts.values()),
 'text_outside_page':outside,'replacement_character_pages':sorted(set(replacement)),
 'limits':'Mechanical export integrity only. Visual page review and source/citation audits are separate.'}
(ROOT/'audit/export-integrity.json').write_text(json.dumps(record,indent=2,ensure_ascii=False)+'\n')
print(json.dumps({k:v for k,v in record.items() if k not in ['missing_paragraphs','pdf_missing_normalized_paragraphs','pdf_missing_normalized_notes','text_outside_page']},indent=2,ensure_ascii=False))
print('Missing DOCX paragraphs:',len(missing),'PDF paragraphs:',len(pdf_missing_paragraphs),'PDF notes:',len(pdf_missing_notes),'out-of-page spans:',len(outside))
assert not missing and notes_equal and record['build_matches_manuscript']
assert record['all_major_sections_recto'] and record['toc_page_numbers_match_bookmarks'] and record['toc_link_destinations_match_bookmarks']
assert not trim and not unembedded and not outside and not replacement

assert not pdf_missing_paragraphs and not pdf_missing_notes

#!/usr/bin/env python3
"""Apply house sections, typography and fields to the complete review DOCX.

Keeps the manuscript intact. Editorial front matter and a live TOC are added
here, rather than being confused with the translated sixteenth-century text.
"""
from pathlib import Path
import copy
import re
import sys
import zipfile
import xml.etree.ElementTree as E

W = 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'
R = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships'
P = 'http://schemas.openxmlformats.org/package/2006/relationships'
C = 'http://schemas.openxmlformats.org/package/2006/content-types'
E.register_namespace('w', W)
E.register_namespace('r', R)
def w(tag): return '{'+W+'}'+tag
def add(parent, tag, **attrs):
    return E.SubElement(parent, w(tag), {w(k):str(v) for k,v in attrs.items()})
def prop(parent, tag, **attrs):
    for old in list(parent.findall(w(tag))): parent.remove(old)
    return add(parent, tag, **attrs)
def para(text='', style=None, size=None, before=None, italic=False, title=False):
    p=E.Element(w('p')); pp=add(p,'pPr')
    if style: add(pp,'pStyle',val=style)
    if size or title: add(pp,'jc',val='center')
    if before is not None: add(pp,'spacing',before=before,after=240)
    if text:
        r=add(p,'r'); rp=add(r,'rPr')
        if size: add(rp,'sz',val=size)
        if title: add(rp,'rFonts',ascii='IM Fell English',hAnsi='IM Fell English')
        if italic: add(rp,'i')
        add(r,'t').text=text
    return p
def pagebreak():
    p=para(); add(add(p,'r'),'br',type='page'); return p
def section(front=False, start=None):
    s=E.Element(w('sectPr'))
    add(s,'headerReference',type='default',**{}) .set('{'+R+'}id','rIdHouseEmptyHeader' if front else 'rIdHouseHeader')
    add(s,'footerReference',type='default').set('{'+R+'}id','rIdHouseEmptyFooter' if front else 'rIdHouseFooter')
    if not front:
        add(s,'headerReference',type='first').set('{'+R+'}id','rIdHouseEmptyHeader')
        add(s,'footerReference',type='first').set('{'+R+'}id','rIdHouseFooter')
    add(s,'type',val='oddPage')
    add(s,'pgSz',w=8842,h=13262)
    add(s,'pgMar',top=792,right=835,bottom=936,left=1152,header=432,footer=504,gutter=0)
    if start is not None: add(s,'pgNumType',fmt='decimal',start=start)
    if not front: add(s,'titlePg')
    return s
def boundary(front=False,start=None):
    p=para(); p.find(w('pPr')).append(section(front,start)); return p
def field(p, instr, placeholder=''):
    r=add(p,'r'); add(r,'fldChar',fldCharType='begin',dirty='true')
    r=add(p,'r'); i=add(r,'instrText');i.set('{http://www.w3.org/XML/1998/namespace}space','preserve');i.text=' '+instr+' '
    add(add(p,'r'),'fldChar',fldCharType='separate')
    if placeholder: add(add(p,'r'),'t').text=placeholder
    add(add(p,'r'),'fldChar',fldCharType='end')

def main(path, reading_edition=False):
    with zipfile.ZipFile(path) as z: data={n:z.read(n) for n in z.namelist()}
    doc=E.fromstring(data['word/document.xml']); body=doc.find(w('body'))
    originals=[copy.deepcopy(x) for x in body if x.tag!=w('sectPr')]
    body.clear()
    front=[para('ANDREAS MUSCULUS',size=24,before=2600),
           para('Theological Commonplaces',size=46,title=True),
           para('Volume II · Erfurt, 1563',size=24,italic=True),pagebreak(),para(),pagebreak(),
           para('THEOLOGICAL COMMONPLACES',size=42,before=1200,title=True),
           para('Andreas Musculus',size=32),
           para('Volume II · Georg Baumann, Erfurt, 1563',size=22),
           para('The Scholastic Lutherans',size=24,before=500),
           para('ENGLISH READING EDITION' if reading_edition else 'WORKING TRANSLATION · UNDER REVIEW',size=24,before=500),
           para('2026' if reading_edition else 'Translation and verification in progress · 15 December 2026',size=20),pagebreak(),
           para('Copyright © 2026 The Scholastic Lutherans translation team',size=19,before=1000,italic=True),
           para('Translated from the 1563 Latin edition, BSB bsb10330036, distributed as Google Books NNBBAAAAcAAJ. Translation prepared with Astra.',size=19,italic=True),
           para('CC BY-NC-SA 4.0. The sixteenth-century source is in the public domain.',size=19,italic=True),boundary(front=True)]
    body.extend(front)
    body.append(para('About This Edition' if reading_edition else 'About This Working Preview',style='Heading1'))
    if reading_edition:
        body.append(para('This edition translates Andreas Musculus’s second volume of Theological Commonplaces, printed by Georg Baumann at Erfurt in 1563: the title, dedication, author catalogue, twenty-nine loci, 209 questions and both indexes through FINIS. Every section received a separate saved-English/source comparison, including quotations, repetitions, margins and numbered arguments. Most comparisons were by the translating agent; selected portions were independently checked by another agent. The principal witness is Munich BSB bsb10330036, distributed as Google Books NNBBAAAAcAAJ.'))
        body.append(para('The printed witness governs the translation, including biblical wording that differs from familiar English versions. Uncertain readings, apparent printing errors and consequential variants are disclosed in notes; bracketed conjectures are identified as such. Historical citations have been checked selectively. The compiler’s attributions, chapter numbers and unusual readings are preserved, and not every attribution or intermediary edition has been independently authenticated. This is a translation of Musculus’s compilation, not a critical edition of each quoted author.'))
        body.append(para('The primary scans repeat captures around folios 50 and 182. The correct versos appear under later identifiers; their text and joins were compared, with corroboration from Regensburg BSB bsb11059676, another copy of the same edition. That cleaner copy also resolves index references obscured by later annotations. Duplicates are represented once; the audit records document their relationships.'))
        body.append(para('The modern contents refer to English pagination. Both original indexes retain their source folio references, including apparent errors. The subject index preserves the original Latin alphabetical order under translated English entries. The original references have not been exhaustively reconciled with their target passages; the notes distinguish verified anomalies from unresolved matters. These disclosed limitations remain part of the edition.'))
    else:
        body.append(para('This is a working proof of the current translation of Andreas Musculus’s second volume, printed at Erfurt by Georg Baumann in 1563. It is incomplete and is not a finished reading edition. The progress ledger records the exact translated and compared extent. Later chapters may exist in staging without appearing in this proof.'))
        body.append(para('Quotations, repetitions, marginal notes, numbered arguments and unusual source readings are retained. Editorial notes distinguish uncertain readings and consequential differences from parallel texts. Duplicate captures have been reconciled with the correct primary surfaces and a second copy of the same edition. Whole-volume completeness, final citations and publication formatting remain under review.'))
    body.append(boundary(start=1))
    body.append(para('Table of Contents',style='TOCHeading'))
    toc=para();field(toc,'TOC \\o "1-1" \\h \\z', 'Update this field in Word or LibreOffice to display page numbers.');body.append(toc)
    toc_boundary=boundary()
    toc_boundary.find('.//'+w('headerReference')).set('{'+R+'}id','rIdHouseEmptyHeader')
    body.append(toc_boundary)
    first=True
    for el in originals:
        st=el.find('./'+w('pPr')+'/'+w('pStyle'))
        if st is not None and st.get(w('val'))=='Heading1':
            if not first:body.append(boundary())
            first=False
            title=''.join(x.text or '' for x in el.iter(w('t')))
            if len(title)>65:
                titles = {
                    'Catalogue of Authors': 'Catalogue of Authors',
                    'IIII.': 'IIII. Thanksgiving and Gratitude',
                    'III.': 'III. Hope, Confidence and Constancy',
                    'XVI.': 'XVI. Charity, Meekness and Patience',
                    'XVIII.': 'XVIII. Quarrels, Hatred, Anger and Envy',
                    'XXIII.': 'XXIII. The Cross and Afflictions',
                    'XXVII.': 'XXVII. Eternal Life',
                    'Index of the Loci': 'Original Index of Loci and Questions',
                    'Index of Noteworthy': 'Original Subject Index',
                }
                short = next((v for k,v in titles.items() if title.startswith(k)),
                             title[:60].rsplit(' ',1)[0]+'…')
                subtitle=title
                source_runs=[copy.deepcopy(c) for c in el
                             if c.tag not in [w('pPr'),w('bookmarkStart'),w('bookmarkEnd')]]
                # Keep the source heading in full as an italic subtitle. Only
                # its short title feeds STYLEREF and the contents field.
                pp=el.find(w('pPr'))
                for child in list(el):
                    if child is not pp and child.tag not in [w('bookmarkStart'),w('bookmarkEnd')]:el.remove(child)
                add(add(el,'r'),'t').text=short
                body.append(el)
                sub=para()
                # Preserve every original run, especially footnote references.
                # Flattening the long heading to plain text loses index notes.
                sub.extend(source_runs)
                for run in sub.iter(w('r')):
                    rp=run.find(w('rPr'))
                    if rp is None:
                        rp=E.Element(w('rPr'));run.insert(0,rp)
                    prop(rp,'i')
                prop(sub.find(w('pPr')),'jc',val='center')
                prop(sub.find(w('pPr')),'keepNext')
                body.append(sub)
                continue
        body.append(el)
    body.append(section())

    # Standalone author headings must stay with the extract they introduce.
    # Separate consecutive note calls visibly without changing source prose.
    for p in body.iter(w('p')):
        text_runs=[r for r in p.iter(w('r'))
                   if ''.join(t.text or '' for t in r.iter(w('t'))).strip()]
        text=''.join(t.text or '' for r in text_runs for t in r.iter(w('t')))
        if text_runs and len(text)<250 and all(r.find('./'+w('rPr')+'/'+w('b')) is not None for r in text_runs):
            pp=p.find(w('pPr'))
            if pp is None: pp=add(p,'pPr')
            prop(pp,'keepNext')
        previous_call=False
        for child in list(p):
            is_call=child.tag==w('r') and child.find(w('footnoteReference')) is not None
            if is_call and previous_call:
                separator=E.Element(w('r'))
                add(add(separator,'rPr'),'rStyle',val='HouseFootnoteSeparator')
                t=add(separator,'t');t.text=',\u2009'
                t.set('{http://www.w3.org/XML/1998/namespace}space','preserve')
                p.insert(list(p).index(child),separator)
            if is_call: previous_call=True
            elif child.tag==w('r') and any((t.text or '').strip() for t in child.iter(w('t'))): previous_call=False

    # Preserve verse lineation without stretching spaces at manual line breaks.
    for p in body.iter(w('p')):
        if any(br.get(w('type')) in [None, 'textWrapping'] for br in p.iter(w('br'))):
            pp=p.find(w('pPr'))
            if pp is None: pp=add(p,'pPr')
            prop(pp,'jc',val='left')
            prop(pp,'ind',firstLine=0)

    # The translated original index needs a wide subject column. Body-style
    # justification and first-line indents otherwise crowd adjacent cells.
    for table in body.iter(w('tbl')):
        rows=table.findall(w('tr'))
        if not rows: continue
        labels=[''.join(t.text or '' for t in cell.iter(w('t')))
                for cell in rows[0].findall(w('tc'))]
        if labels==['Entry','Source folio']:
            widths=[5200,1655]
        elif labels==['Disputation','Subject','Original page']:
            widths=[1600,4000,1255]
        else: continue
        tp=table.find(w('tblPr'))
        if tp is None: tp=add(table,'tblPr')
        prop(tp,'tblW',w=sum(widths),type='dxa')
        prop(tp,'tblLayout',type='fixed')
        margins=prop(tp,'tblCellMar')
        add(margins,'left',w=100,type='dxa')
        add(margins,'right',w=220,type='dxa')
        grid=table.find(w('tblGrid'))
        if grid is None: grid=add(table,'tblGrid')
        grid.clear()
        for width in widths: add(grid,'gridCol',w=width)
        for row in rows:
            # An entry and its source references must stay on the same page.
            # Every index row fits comfortably on a page by itself.
            trp=row.find(w('trPr'))
            if trp is None:
                trp=E.Element(w('trPr'));row.insert(0,trp)
            prop(trp,'cantSplit')
            for cell,width in zip(row.findall(w('tc')),widths):
                cp=cell.find(w('tcPr'))
                if cp is None: cp=add(cell,'tcPr')
                prop(cp,'tcW',w=width,type='dxa')
                for p in cell.iter(w('p')):
                    pp=p.find(w('pPr'))
                    if pp is None: pp=add(p,'pPr')
                    prop(pp,'jc',val='left')
                    prop(pp,'ind',left=0,right=0,firstLine=0,hanging=0)

    # Keep the closing Z table with FINIS, so END is not stranded alone.
    tables=list(body.iter(w('tbl')))
    if tables:
        for p in tables[-1].iter(w('p')):
            pp=p.find(w('pPr'))
            if pp is None: pp=add(p,'pPr')
            prop(pp,'keepNext')

    styles=E.fromstring(data['word/styles.xml'])
    separator_style=add(styles,'style',type='character',styleId='HouseFootnoteSeparator')
    add(separator_style,'name',val='House Footnote Separator')
    add(separator_style,'basedOn',val='FootnoteReference')
    add(add(separator_style,'rPr'),'vertAlign',val='superscript')
    default=styles.find('./'+w('docDefaults')+'/'+w('rPrDefault')+'/'+w('rPr'))
    prop(default,'rFonts',ascii='Palatino',hAnsi='Palatino',eastAsia='Palatino',cs='Palatino')
    prop(default,'sz',val=22);prop(default,'szCs',val=22)
    for st in styles.findall(w('style')):
        sid=st.get(w('styleId'))
        rp=st.find(w('rPr'))
        if rp is None:rp=add(st,'rPr')
        prop(rp,'rFonts',ascii='Palatino',hAnsi='Palatino',cs='Palatino')
        if sid in ['Normal','BodyText','FirstParagraph','Compact']:
            prop(rp,'sz',val=22)
            pp=st.find(w('pPr'))
            if pp is None:pp=add(st,'pPr')
            prop(pp,'jc',val='both');prop(pp,'spacing',after=100,line=280,lineRule='auto')
            prop(pp,'widowControl')
            if sid=='Normal': prop(pp,'ind',firstLine=220)
        if sid=='TOCHeading':
            prop(rp,'color',val='B71C1C');prop(rp,'sz',val=52);prop(rp,'b')
        if sid in ['Heading1','Heading2','Heading3']:
            level=int(sid[-1]);prop(rp,'sz',val={1:52,2:28,3:24}[level]);prop(rp,'color',val='B71C1C');prop(rp,'b')
            if level==3:prop(rp,'i')
            pp=st.find(w('pPr'))
            if pp is None:pp=add(st,'pPr')
            prop(pp,'keepNext');prop(pp,'keepLines');prop(pp,'jc',val='center')
            prop(pp,'spacing',before=600 if level==1 else 240,after=360 if level==1 else 160)
            if level==1:prop(pp,'pageBreakBefore')
    # Ragged-right notes avoid stretched spaces around long source URLs.
    if 'word/footnotes.xml' in data:
        notes=E.fromstring(data['word/footnotes.xml'])
        for p in notes.iter(w('p')):
            pp=p.find(w('pPr'))
            if pp is None: pp=add(p,'pPr')
            prop(pp,'jc',val='left')
            prop(pp,'spacing',before=0,after=80,line=240,lineRule='auto')
            for r in p.findall(w('r')):
                if r.find(w('t')) is not None:
                    rp=r.find(w('rPr'))
                    if rp is None:rp=E.SubElement(r,w('rPr'));r.remove(rp);r.insert(0,rp)
                    prop(rp,'sz',val=19);prop(rp,'szCs',val=19)
            for link in p.findall(w('hyperlink')):
                for r in link.findall(w('r')):
                    rp=r.find(w('rPr'))
                    if rp is None:rp=E.SubElement(r,w('rPr'));r.remove(rp);r.insert(0,rp)
                    prop(rp,'sz',val=19);prop(rp,'szCs',val=19)
        data['word/footnotes.xml']=E.tostring(notes,encoding='utf-8',xml_declaration=True)

    settings=E.fromstring(data['word/settings.xml']);prop(settings,'mirrorMargins');prop(settings,'updateFields',val='true')
    rels=E.fromstring(data['word/_rels/document.xml.rels']); types=E.fromstring(data['[Content_Types].xml'])
    for kind, suffix, instruction in [('header','Header','STYLEREF "Heading 1"'),('footer','Footer','PAGE'),('header','EmptyHeader',None),('footer','EmptyFooter',None)]:
        filename='house'+suffix+'.xml'
        E.SubElement(rels,'{'+P+'}Relationship',Id='rIdHouse'+suffix,Type=R+'/'+kind,Target=filename)
        E.SubElement(types,'{'+C+'}Override',PartName='/word/'+filename,ContentType='application/vnd.openxmlformats-officedocument.wordprocessingml.'+kind+'+xml')
        part=E.Element(w('hdr' if kind=='header' else 'ftr'))
        p=para();prop(p.find(w('pPr')),'jc',val='center');part.append(p)
        if instruction:
            field(p,instruction)
            for r in p.findall(w('r')):
                rp=E.Element(w('rPr'));r.insert(0,rp);add(rp,'sz',val=18 if kind=='header' else 20)
                if kind=='header':add(rp,'smallCaps')
        data['word/'+filename]=E.tostring(part,encoding='utf-8',xml_declaration=True)
    for name, tree in [('word/document.xml',doc),('word/styles.xml',styles),('word/settings.xml',settings),('word/_rels/document.xml.rels',rels),('[Content_Types].xml',types)]:
        if name.endswith('.rels'): E.register_namespace('',P)
        if name=='[Content_Types].xml': E.register_namespace('',C)
        data[name]=E.tostring(tree,encoding='utf-8',xml_declaration=True)
    with zipfile.ZipFile(path,'w',zipfile.ZIP_DEFLATED) as z:
        for n,v in data.items():z.writestr(n,v)
    print('House DOCX formatted:',path)
if __name__=='__main__':main(Path(sys.argv[1]), '--reading-edition' in sys.argv)

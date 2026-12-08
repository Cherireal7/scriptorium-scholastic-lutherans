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

def main(path):
    with zipfile.ZipFile(path) as z: data={n:z.read(n) for n in z.namelist()}
    doc=E.fromstring(data['word/document.xml']); body=doc.find(w('body'))
    originals=[copy.deepcopy(x) for x in body if x.tag!=w('sectPr')]
    body.clear()
    front=[para('JAKOB ANDREAE',size=24,before=2600),
           para('Theological Disputations',size=48,title=True),
           para('Collected edition of 1593',size=24,italic=True),pagebreak(),para(),pagebreak(),
           para('THEOLOGICAL DISPUTATIONS',size=46,before=1200,title=True),
           para('On the principal topics of Christian doctrine',size=28,italic=True),
           para('Jakob Andreae',size=32),
           para('With a preface by Jakob Heerbrand',size=22),
           para('English translation of the Montbéliard edition, 1593',size=22,before=500),
           para('The Scholastic Lutherans',size=24,before=500),
           para('ENGLISH READING EDITION · 2026',size=20),pagebreak(),
           para('Copyright © 2026 The Scholastic Lutherans translation team',size=19,before=1300,italic=True),
           para('Theological Disputations. Montbéliard: Jakob Foillet, at the expense of Wendelin Humm, 1593.',size=19,italic=True),
           para('English reading edition, 2026. Prepared from the Staatsbibliothek zu Berlin digitisation, PPN766549208, with per-page Apple Vision OCR as an aid to comparison with the scans.',size=19,italic=True),
           para('Translation prepared with Astra. The complete OCR and second source-image comparisons are recorded in the audit ledger. External sources have been checked selectively; unresolved references and readings are identified in the editorial notes.',size=19,italic=True),
           para('English translation licensed under Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International (CC BY-NC-SA 4.0). The sixteenth-century source is in the public domain.',size=19,italic=True),boundary(front=True)]
    body.extend(front)
    body.append(para("Translator’s Note",style='Heading1'))
    body.append(para('This English translation includes the original preliminary matter, all fifty indexed disputations, and the supplementary texts embedded in the collection. The first two opening translations were made afresh with the remainder of this manuscript.'))
    body.append(para('The translation preserves the author’s numbered propositions, repetitions, quotations and polemical language. Editorial notes distinguish source anomalies, emendations and unresolved readings. Original page anchors remain in the editable master.'))
    body.append(para('The complete translation has been compared sequentially with the OCR and the source images, including the supplementary material and marginal references. Notes identify located external sources and distinguish source wording from later reference numbering or interpretation. Some early-edition citations, personal names and damaged readings remain unresolved; the audit ledger records these limits. This reading edition does not claim exhaustive verification of every historical citation. Repeated editorial notes refer back to their first numbered occurrence.'))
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
                m=re.match(r'(Disputation [IVXL]+)[.:]\s*(.*)',title)
                if m:
                    short, subtitle=m.groups()
                    labels={'IX':'Christ’s Two Natures','X':'Christ and the Lord’s Supper','XII':'The Fullness of the Godhead','XIII':'Christ’s Majesty and the Eucharist','XIV':'The Personal Union in Christ','XV':'Christ’s Person and the Lord’s Supper','XVI':'The Adoration of the Whole Christ','XXVI':'The Old and New Testaments','XXVIII':'The Ministry and Its Efficacy','XXXIV':'The Eucharist','XLVII':'Civil Magistrates and Political Affairs','L':'Principal Topics in Romans'}
                    roman=short.split()[-1]
                    if roman in labels: short+=' · '+labels[roman]
                else:
                    short={
                        'Preface to the Collection of Disputations of Dr. Jakob Andreae':'Heerbrand’s Preface',
                        'Eusebius Cleber\'s Disputation on the Personal Union of the Two Natures in Christ':'Cleber’s Disputation',
                        'Theses Opposed to the Blasphemous Third Disputation of Eusebius Cleber, Pastor of the Church of St. Gallen in Switzerland':'Disputation XI. Against Cleber',
                        'Dr. Jakob Andreae to the Studious Youth at the University of Tübingen':'Address to the Students of Tübingen',
                    }.get(title.replace('’', chr(39)).replace('\xa0', ' '),title[:60].rsplit(' ',1)[0]+'…')
                    if title.startswith('In Praise of the Most Reverend'): short='Poem in Praise of Andreae'
                    if title.startswith('Disputation on Man Created'): short='Man Created in God’s Image'
                    subtitle=title
                # Keep the source heading in full as an italic subtitle. Only
                # its short title feeds STYLEREF and the contents field.
                pp=el.find(w('pPr'))
                for child in list(el):
                    if child is not pp and child.tag not in [w('bookmarkStart'),w('bookmarkEnd')]:el.remove(child)
                add(add(el,'r'),'t').text=short
                body.append(el)
                sub=para(subtitle,italic=True)
                prop(sub.find(w('pPr')),'jc',val='center')
                prop(sub.find(w('pPr')),'keepNext')
                body.append(sub)
                continue
        body.append(el)
    body.append(section())

    # The translated original index needs a wide subject column. Body-style
    # justification and first-line indents otherwise crowd adjacent cells.
    for table in body.iter(w('tbl')):
        rows=table.findall(w('tr'))
        if not rows: continue
        labels=[''.join(t.text or '' for t in cell.iter(w('t')))
                for cell in rows[0].findall(w('tc'))]
        if labels!=['Disputation','Subject','Original page']: continue
        widths=[1600,4000,1255]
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
            for cell,width in zip(row.findall(w('tc')),widths):
                cp=cell.find(w('tcPr'))
                if cp is None: cp=add(cell,'tcPr')
                prop(cp,'tcW',w=width,type='dxa')
                for p in cell.iter(w('p')):
                    pp=p.find(w('pPr'))
                    if pp is None: pp=add(p,'pPr')
                    prop(pp,'jc',val='left')
                    prop(pp,'ind',left=0,right=0,firstLine=0,hanging=0)

    styles=E.fromstring(data['word/styles.xml'])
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
if __name__=='__main__':main(Path(sys.argv[1]))

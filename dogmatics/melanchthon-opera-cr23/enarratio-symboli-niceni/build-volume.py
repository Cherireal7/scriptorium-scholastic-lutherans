#!/usr/bin/env python3
"""Build editable DOCX and a paginated English-edition PDF without changing the master.

Requires pandoc, LibreOffice, and PyMuPDF. The existing local PDF-tools venv
is used when PyMuPDF is not available to the invoking Python.
"""
import copy, hashlib, json, os, posixpath, re, subprocess, sys, tempfile, zipfile, unicodedata
from pathlib import Path
import xml.etree.ElementTree as E
try:
    import pymupdf as fitz
except ImportError:
    fallback = Path('/tmp/cr23-pdf-tools/bin/python')
    if fallback.exists() and Path(sys.executable) != fallback:
        os.execv(str(fallback), [str(fallback), __file__, *sys.argv[1:]])
    raise SystemExit('Install PyMuPDF in the Python environment before building.')

VOLUME = Path(__file__).resolve().parent
ROOT = VOLUME.parents[2]
MASTER = VOLUME / 'review/enarratio-symboli-niceni.md'
BUILD = VOLUME / 'review/build'
NS = {'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main', 'r':'http://schemas.openxmlformats.org/officeDocument/2006/relationships'}
for k,v in NS.items(): E.register_namespace(k,v)
W = NS['w']; R = NS['r']; PKG = 'http://schemas.openxmlformats.org/package/2006/relationships'; CT='http://schemas.openxmlformats.org/package/2006/content-types'

def tag(n): return '{'+W+'}'+n

def el(n, **attrs): return E.Element(tag(n), {tag(k):str(v) for k,v in attrs.items()})

def add(parent,n,**attrs):
    e=el(n,**attrs);parent.append(e);return e

def text(p, value, bold=False, italic=False, font=None, size=None):
    r=add(p,'r'); pr=add(r,'rPr')
    if bold:add(pr,'b')
    if italic:add(pr,'i')
    if font:add(pr,'rFonts',ascii=font,hAnsi=font,cs=font)
    if size:add(pr,'sz',val=size)
    t=add(r,'t');t.text=value;t.set('{http://www.w3.org/XML/1998/namespace}space','preserve')
    return r

def para(value='',style=None):
    p=el('p');pr=add(p,'pPr')
    if style:add(pr,'pStyle',val=style)
    if value:text(p,value)
    return p

def ptext(p):return ''.join(p.itertext())

def getstyle(p):
    e=p.find('w:pPr/w:pStyle',NS);return e.get(tag('val')) if e is not None else ''

def replace_child(parent,n,**attrs):
    for c in parent.findall('w:'+n,NS):parent.remove(c)
    return add(parent,n,**attrs)

def style(styles, sid, name, size=22, bold=False, centered=False):
    s=next((x for x in styles.findall('w:style',NS) if x.get(tag('styleId'))==sid),None)
    if s is None:s=add(styles,'style',type='paragraph',styleId=sid);add(s,'name',val=name);add(s,'basedOn',val='Normal')
    for n in ['pPr','rPr']:
        for c in s.findall('w:'+n,NS):s.remove(c)
    pp=add(s,'pPr');add(pp,'jc',val='center' if centered else 'both');add(pp,'spacing',after=60,line=276,lineRule='auto');add(pp,'widowControl')
    rp=add(s,'rPr');add(rp,'rFonts',ascii='Palatino',hAnsi='Palatino',cs='Palatino');add(rp,'sz',val=size);add(rp,'szCs',val=size)
    if bold:add(rp,'b')
    return s,pp,rp

def field(p,instruction):
    r=add(p,'r');add(r,'fldChar',fldCharType='begin')
    r=add(p,'r');add(r,'instrText').text=' '+instruction+' '
    r=add(p,'r');add(r,'fldChar',fldCharType='end')

def make_front():
    groups=[]
    for blocks in [
        [('Caspar Cruciger and Philip Melanchthon','FrontAuthor'),('Exposition of the\nNicene Creed','HalfTitle'),('Enarratio Symboli Niceni · 1550','FrontItalic')],
        [('\u00a0','FrontText')],
        [('Exposition of the\nNicene Creed','FullTitle'),('Comprising in Order the Doctrine of the Church of God\nFaithfully Recounted','FrontItalic'),('Caspar Cruciger and Philip Melanchthon','FrontAuthor'),('Begun by Caspar Cruciger\nand continued by Philip Melanchthon','FrontText'),('Translated from Corpus Reformatorum XXIII,\nedited by H. E. Bindseil, Brunswick, 1855,\ncolumns 197–346, with the original preface\nfrom volume VII, columns 575–579','FrontText'),('The Scholastic Lutherans Translation Team','FrontText'),('ENGLISH EDITION · 2026','FrontText')],
        [('Copyright © 2026\nThe Scholastic Lutherans translation team','Copyright'),('This work was published at Wittenberg in 1550. The English translation follows CR XXIII (1855), reprinted from the 1562 Wittenberg collection; the original preface is supplied separately from CR VII (1840).','Copyright'),('Translated and checked against the digitized source images. Prepared with assistance from Astra.','Copyright'),('English edition, 2026. The scope of the source and the principles of translation are explained in the Translator’s Introduction.','Copyright'),('Licensed under Creative Commons Attribution–NonCommercial–ShareAlike 4.0 International (CC BY-NC-SA 4.0).','Copyright')]
    ]:
        ps=[]
        for value,sid in blocks:
            p=para(style=sid)
            for i,line in enumerate(value.split('\n')):
                if i:add(add(p,'r'),'br')
                text(p,line)
            ps.append(p)
        groups.append(('',ps))
    return groups

def make_docx(source,cfg,pages):
    md=source[source.index('## Translator’s Introduction'):]
    md=re.sub(r'(?m)^## ', '# ', md);md=re.sub(r'(?m)^### ', '## ', md)
    md=re.sub(r'(?m)^([0-9IVXLCDM]+)\. (?=\S)',r'\1\\. ',md)
    md=re.sub(r'(?m)^([\u0370-\u03ff\u1f00-\u1fff][^\n]*)\n(?=[\u0370-\u03ff\u1f00-\u1fff])',r'\1  \n',md)
    md=md.replace('\n# Translator’s Notes\n','\n')
    md=md.replace('\n# Melanchthon’s Original Preface\n','\nENARRATIOCONTENTSPLACEHOLDER\n\n# Melanchthon’s Original Preface\n')
    md+='\n# Endnotes\n'
    (BUILD/'print-source.md').write_text(md)
    raw=BUILD/'raw.docx'
    subprocess.run(['pandoc','-f','markdown+smart-implicit_figures','-t','docx','--wrap=none','-o',str(raw)],input=md,text=True,check=True)
    with zipfile.ZipFile(raw) as z:files={n:z.read(n) for n in z.namelist()}
    doc=E.fromstring(files['word/document.xml']);body=doc.find('w:body',NS)
    oldsect=body.find('w:sectPr',NS)
    if oldsect is not None:body.remove(oldsect)
    anchors={}
    for p in body:
        if getstyle(p)=='Heading1':
            b=p.find('w:bookmarkStart',NS)
            if b is not None:anchors[ptext(p)]=b.get(tag('name'))
    expected_paragraphs=[ptext(p) for p in body if p.tag==tag('p') and ptext(p)!='ENARRATIOCONTENTSPLACEHOLDER']
    groups=make_front(); current=None
    for p in list(body):
        body.remove(p)
        if ptext(p)=='ENARRATIOCONTENTSPLACEHOLDER':
            groups.append(('Contents',toc_paragraphs(pages,anchors)))
            current=None;continue
        if getstyle(p)=='Heading1':
            current=(ptext(p),[]);groups.append(current)
        if current is None:raise RuntimeError('Unexpected text outside a section: '+ptext(p)[:50])
        current[1].append(p)
    titles=[title for title,_ in groups if title and title!='Contents']
    assert [ptext(p) for title,paras in groups[4:] if title!='Contents' for p in paras if p.tag==tag('p')]==expected_paragraphs, 'Body paragraphs lost in DOCX assembly'
    styles=E.fromstring(files['word/styles.xml'])
    defaults=styles.find('w:docDefaults/w:rPrDefault/w:rPr',NS)
    if defaults is not None:
        replace_child(defaults,'rFonts',ascii='Palatino',hAnsi='Palatino',cs='Palatino');replace_child(defaults,'sz',val=22);replace_child(defaults,'szCs',val=22)
    for sid in ['Normal','BodyText','FirstParagraph']:
        s,pp,rp=style(styles,sid,sid)
        add(pp,'ind',firstLine=220)
    s,pp,rp=style(styles,'BlockText','Block Text');replace_child(pp,'jc',val='left');replace_child(pp,'ind',left=320,firstLine=0)
    for title,paras in groups[4:]:
        if title=='Contents':continue
        for p in paras:
            # Do not strand a brief introduction before its quotation.
            if p.tag==tag('p') and ptext(p).strip()=='Again:':
                pp=p.find('w:pPr',NS)
                if pp is None:pp=E.Element(tag('pPr'));p.insert(0,pp)
                replace_child(pp,'keepNext')
            if p.find('.//w:br',NS) is not None:
                pp=p.find('w:pPr',NS)
                if pp is None:pp=E.Element(tag('pPr'));p.insert(0,pp)
                replace_child(pp,'jc',val='left')
    for sid,size in [('Heading1',52),('Heading2',28),('Heading3',24)]:
        s,pp,rp=style(styles,sid,sid,size,True,True);add(rp,'color',val='B71C1C');add(pp,'keepNext');add(pp,'keepLines');replace_child(pp,'spacing',before=600 if sid=='Heading1' else 240,after=360 if sid=='Heading1' else 140)
        add(pp,'outlineLvl',val=int(sid[-1])-1)
    s,pp,rp=style(styles,'EndnoteText','Endnote Text',18)
    replace_child(pp,'spacing',after=40,line=276,lineRule='auto')
    for sid,size in [('FrontText',20),('FrontAuthor',27),('FrontItalic',22),('HalfTitle',48),('FullTitle',44),('Copyright',19),('ContentsTitle',52),('ContentsEntry',21)]:
        s,pp,rp=style(styles,sid,sid,size,False,sid!='ContentsEntry')
        if sid in ['HalfTitle','FullTitle']:replace_child(rp,'rFonts',ascii='IM FELL English',hAnsi='IM FELL English');add(rp,'color',val='B71C1C')
        if sid in ['FrontItalic','Copyright']:add(rp,'i')
        if sid in ['HalfTitle','FullTitle','ContentsTitle']:add(pp,'keepNext')
        if sid=='ContentsTitle':add(rp,'b');add(rp,'color',val='B71C1C');replace_child(pp,'spacing',before=600,after=360)
        if sid=='ContentsEntry':
            replace_child(pp,'jc',val='left');replace_child(pp,'ind',left=0,firstLine=0)
            add(pp,'tabs').append(el('tab',val='right',leader='dot',pos=6854));replace_child(pp,'spacing',after=100)
        if sid=='Copyright':replace_child(pp,'spacing',after=260,line=276,lineRule='auto')
    # Distinct front-page spacing without blank paragraph stacks.
    replace_child(groups[0][1][0].find('w:pPr',NS),'spacing',before=2600,after=300)
    replace_child(groups[2][1][0].find('w:pPr',NS),'spacing',before=650,after=340)
    replace_child(groups[3][1][0].find('w:pPr',NS),'spacing',before=1500,after=300)
    files['word/styles.xml']=E.tostring(styles,encoding='utf-8',xml_declaration=True)
    rels=E.fromstring(files['word/_rels/document.xml.rels']);types=E.fromstring(files['[Content_Types].xml'])
    def part(name,data,kind):
        files['word/'+name]=E.tostring(data,encoding='utf-8',xml_declaration=True)
        rid='rIdEnarratio'+str(len(rels)+1)
        E.SubElement(rels,'{'+PKG+'}Relationship',Id=rid,Type=R+'/'+kind,Target=name)
        E.SubElement(types,'{'+CT+'}Override',PartName='/word/'+name,ContentType='application/vnd.openxmlformats-officedocument.wordprocessingml.'+kind+'+xml')
        return rid
    footer=el('ftr');fp=add(footer,'p');add(add(fp,'pPr'),'jc',val='center');field(fp,'PAGE')
    footerid=part('enarratio-footer.xml',footer,'footer')
    emptyhead=el('hdr');emptyhead.append(para());emptyid=part('enarratio-empty-header.xml',emptyhead,'header')
    for i,(title,paras) in enumerate(groups):
        for p in paras:body.append(p)
        sect=el('sectPr')
        if i>=4:
            head=el('hdr');hp=add(head,'p');add(add(hp,'pPr'),'jc',val='center')
            r=text(hp,cfg.get('short_heads',{}).get(title,title),font='Palatino',size=18);add(r.find('w:rPr',NS),'smallCaps')
            hid=part(f'enarratio-header-{i}.xml',head,'header')
            add(sect,'headerReference',type='default').set('{'+R+'}id',hid)
            add(sect,'headerReference',type='first').set('{'+R+'}id',emptyid)
            add(sect,'footerReference',type='default').set('{'+R+'}id',footerid)
            add(sect,'footerReference',type='first').set('{'+R+'}id',footerid)
            add(sect,'titlePg')
        else:
            add(sect,'headerReference',type='default').set('{'+R+'}id',emptyid)
        add(sect,'type',val='oddPage' if i>=4 else 'nextPage')
        add(sect,'pgSz',w=8842,h=13262)
        add(sect,'pgMar',top=792,right=835,bottom=936,left=1152,header=432,footer=504,gutter=0)
        if i==4:add(sect,'pgNumType',fmt='decimal',start=1)
        np=add(sect,'endnotePr');add(np,'numFmt',val='decimal')
        order=['headerReference','footerReference','footnotePr','endnotePr','type','pgSz','pgMar','paperSrc','pgBorders','lnNumType','pgNumType','cols','formProt','vAlign','noEndnote','titlePg','textDirection','bidi','rtlGutter','docGrid']
        sect[:]=sorted(sect,key=lambda x:order.index(x.tag.split('}')[-1]) if x.tag.split('}')[-1] in order else 99)
        if i==len(groups)-1:body.append(sect)
        else:
            br=para();br.find('w:pPr',NS).append(sect);body.append(br)
    # Convert Pandoc's native footnotes to native endnotes, keeping references.
    for n in doc.iter(tag('footnoteReference')):n.tag=tag('endnoteReference')
    if 'word/footnotes.xml' in files:
        notes=E.fromstring(files.pop('word/footnotes.xml'))
        for n in notes.iter():
            if n.tag==tag('footnotes'):n.tag=tag('endnotes')
            elif n.tag==tag('footnote'):n.tag=tag('endnote')
            elif n.tag==tag('footnoteRef'):n.tag=tag('endnoteRef')
            elif n.tag==tag('pStyle') and n.get(tag('val'))=='FootnoteText':n.set(tag('val'),'EndnoteText')
            elif n.tag==tag('rStyle') and n.get(tag('val'))=='FootnoteReference':n.set(tag('val'),'EndnoteReference')
        files['word/endnotes.xml']=E.tostring(notes,encoding='utf-8',xml_declaration=True)
        if 'word/_rels/footnotes.xml.rels' in files:files['word/_rels/endnotes.xml.rels']=files.pop('word/_rels/footnotes.xml.rels')
        for n in rels:
            if n.get('Type','').endswith('/footnotes'):n.set('Type',R+'/endnotes');n.set('Target','endnotes.xml')
        for n in types:
            if n.get('PartName')=='/word/footnotes.xml':n.set('PartName','/word/endnotes.xml');n.set('ContentType','application/vnd.openxmlformats-officedocument.wordprocessingml.endnotes+xml')
    settings=E.fromstring(files['word/settings.xml'])
    replace_child(settings,'mirrorMargins');replace_child(settings,'updateFields',val='true')
    np=replace_child(settings,'endnotePr');add(np,'pos',val='docEnd');add(np,'numFmt',val='decimal')
    # Preserve all package relationship namespaces while adding our parts.
    files['word/settings.xml']=E.tostring(settings,encoding='utf-8',xml_declaration=True)
    # Preserve proper complex-script shaping in the isolated Hebrew source word.
    for parent in list(doc.iter()):
        for run in list(parent):
            if run.tag != tag('r'):continue
            ts=run.findall('w:t',NS)
            if len(ts)!=1 or not re.search(r'[\u0590-\u05ff]',ts[0].text or ''):continue
            value=ts[0].text or ''; offset=list(parent).index(run);parent.remove(run)
            for fragment in re.split(r'([\u0590-\u05ff]+)',value):
                if not fragment:continue
                clone=copy.deepcopy(run);clone.find('w:t',NS).text=fragment
                if re.search(r'[\u0590-\u05ff]',fragment):
                    rp=clone.find('w:rPr',NS)
                    if rp is None:rp=el('rPr');clone.insert(0,rp)
                    replace_child(rp,'rFonts',ascii='Arial Hebrew',hAnsi='Arial Hebrew',cs='Arial Hebrew')
                    replace_child(rp,'rtl');replace_child(rp,'lang',val='he-IL',bidi='he-IL')
                parent.insert(offset,clone);offset+=1
    files['word/document.xml']=E.tostring(doc,encoding='utf-8',xml_declaration=True)
    E.register_namespace('',PKG)
    files['word/_rels/document.xml.rels']=E.tostring(rels,encoding='utf-8',xml_declaration=True)
    E.register_namespace('',CT)
    files['[Content_Types].xml']=E.tostring(types,encoding='utf-8',xml_declaration=True)
    # Document properties are set after conversion so Pandoc cannot add a duplicate title page.
    core=E.fromstring(files['docProps/core.xml'])
    dc='http://purl.org/dc/elements/1.1/'
    for name,value in [('title','Exposition of the Nicene Creed'),('creator','Caspar Cruciger and Philip Melanchthon'),('subject','English translation of the Enarratio Symboli Niceni, CR XXIII, columns 197–346'),('description','The Scholastic Lutherans Translation Team · English edition, 2026')]:
        node=core.find('{'+dc+'}'+name)
        if node is None:node=E.SubElement(core,'{'+dc+'}'+name)
        node.text=value
    files['docProps/core.xml']=E.tostring(core,encoding='utf-8',xml_declaration=True)
    out=VOLUME/'review'/(cfg['stem']+'.docx')
    with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED) as z:
        for n,data in files.items():z.writestr(n,data)
    return out,titles

def toc_paragraphs(pages,anchors):
    ps=[para('Contents','ContentsTitle')]
    for title,pg in (pages or []):
        p=para(style='ContentsEntry');h=add(p,'hyperlink',anchor=anchors.get(title,''));text(h,title);add(add(h,'r'),'tab');text(h,str(pg));ps.append(p)
    return ps

def inspect_pdf(pdf,titles):
    d=fitz.open(pdf);found=[]
    norm=lambda s:re.sub(r'[^a-z0-9]','',s.lower())
    for title in titles:
        matches=[]
        for i,p in enumerate(d):
            if i<4:continue
            spans=[s for b in p.get_text('dict')['blocks'] if 'lines' in b for l in b['lines'] for s in l['spans'] if s['size']>23]
            txt=' '.join(s['text'] for s in spans)
            if norm(title) == norm(txt):matches.append(i+1)
        if len(matches)!=1:raise RuntimeError(f'Heading not uniquely found: {title}: {matches}')
        found.append((title,matches[0]))
    return d,found

def validate_output(pdf, docx, physical):
    d=fitz.open(pdf)
    spans=[(i,s) for i,p in enumerate(d) for b in p.get_text('dict')['blocks'] if 'lines' in b for l in b['lines'] for s in l['spans']]
    out_of_bounds=[{'page':i+1,'text':s['text'],'bbox':s['bbox']} for i,s in spans if not (d[i].rect+(-0.5,-0.5,0.5,0.5)).contains(fitz.Rect(s['bbox']))]
    missing_glyphs=[{'page':i+1,'text':s['text']} for i,s in spans if '\ufffd' in s['text'] or '\x00' in s['text']]
    # Compare the complete alphanumeric stream, including source numbers and
    # generated note labels. The one pointed Hebrew word needs separate logical
    # DOCX and visual PDF checks because shaped PDF glyphs extract in visual order.
    with zipfile.ZipFile(BUILD/'raw.docx') as z:
        raw=E.fromstring(z.read('word/document.xml'));notes=E.fromstring(z.read('word/footnotes.xml'))
        note_ids=[e.get(tag('id')) for e in raw.iter(tag('footnoteReference'))]
        note_numbers={v:str(i+1) for i,v in enumerate(note_ids)}
        def source_text(e,note_id=None):
            if e.tag==tag('t'):return e.text or ''
            if e.tag==tag('footnoteReference'):return note_numbers[e.get(tag('id'))]
            if e.tag==tag('footnoteRef'):return note_numbers[note_id]
            return ''.join(source_text(c,note_id) for c in e)
        source=source_text(raw).replace('ENARRATIOCONTENTSPLACEHOLDER','')+''.join(source_text(n,n.get(tag('id'))) for n in notes if n.get(tag('type')) is None)
    source_hebrew=re.findall(r'[\u0590-\u05ff]+',source)
    assert source_hebrew==['שׁוֹמֵר'], 'Review the Hebrew exception scope before building'
    with zipfile.ZipFile(docx) as z:
        final_doc=E.fromstring(z.read('word/document.xml'))
        final_text=''.join(n.text or '' for n in final_doc.iter(tag('t')))
        assert re.findall(r'[\u0590-\u05ff]+',final_text)==source_hebrew, 'Hebrew logical text changed'
    hebrew_spans=[{'page':i+1,'font':span['font'],'extracted':span['text']} for i,span in spans if re.search(r'[\u0590-\u05ff]',span['text'])]
    assert len(hebrew_spans)==1 and hebrew_spans[0]['font']=='ArialHebrew', 'Hebrew shaping/font needs review'
    toc_page=next(i+1 for i,p in enumerate(d) if any(s['text']=='Contents' and s['size']>23 for b in p.get_text('dict')['blocks'] if 'lines' in b for l in b['lines'] for s in l['spans']))
    intro=physical[0][1];body=physical[1][1]
    extracted=''.join(p.get_text(clip=fitz.Rect(0,39,p.rect.width,617),sort=True) for i,p in enumerate(d) if i+1>=intro and not toc_page<=i+1<body)
    norm=lambda t:''.join(c for c in unicodedata.normalize('NFKD',t).lower() if c.isalnum() and not '\u0590'<=c<='\u05ff')
    a,b=norm(source),norm(extracted)
    assert a==b, 'PDF text coverage differs from source; inspect before delivery'
    margin_overflow=[]
    for i,s in spans:
        left,right=(57.6,400.35) if i%2==0 else (41.75,384.5)
        x0,y0,x1,y1=s['bbox']
        if i+1>=intro and 39<y0<617 and (x0<left-2 or x1>right+2):margin_overflow.append({'page':i+1,'text':s['text']})
    assert not margin_overflow, 'Text extends into mirrored margins'
    assert not out_of_bounds and not missing_glyphs, 'PDF has overflow or missing glyphs'
    links=[l for p in d for l in p.get_links()]
    bad_links=[l for l in links if l['kind']==fitz.LINK_GOTO and not 0<=l.get('page',-1)<len(d)]
    assert not bad_links, 'Invalid internal PDF link'
    toc_targets={l['page']+1 for i,p in enumerate(d) if toc_page<=i+1<body for l in p.get_links() if l['kind']==fitz.LINK_GOTO}
    assert toc_targets=={p for _,p in physical}, 'Contents links disagree with heading pages'
    fonts=sorted({(s['font'],round(s['size'],2)) for _,s in spans})
    assert ('Palatino-Roman',11.0) in fonts and any('IM_FELL' in name for name,_ in fonts), 'House fonts substituted'
    font_objects={font[0]:font for page in d for font in page.get_fonts(full=True)}
    embedded_fonts=[{'name':font[3],'xref':xref,'embedded_bytes':len(d.extract_font(xref)[3])} for xref,font in font_objects.items()]
    assert all(font['embedded_bytes']>0 for font in embedded_fonts), 'PDF font program not embedded'
    blank_pages=[i+1 for i,p in enumerate(d) if not p.get_text().strip()]
    wrong_folios=[]
    for i,p in enumerate(d):
        if i+1<intro or i+1 in blank_pages:continue
        folio=p.get_text(clip=fitz.Rect(0,620,p.rect.width,p.rect.height)).strip()
        if folio!=str(i+2-intro):wrong_folios.append({'page':i+1,'folio':folio})
    assert not wrong_folios, 'Printed page numbers disagree with contents pagination'
    with zipfile.ZipFile(docx) as z:
        names=set(z.namelist())
        for name in names:
            if name.endswith('.xml') or name.endswith('.rels'):E.fromstring(z.read(name))
            if name.endswith('.rels'):
                rel=E.fromstring(z.read(name));base='' if name=='_rels/.rels' else name.split('/_rels/')[0]+'/'
                for item in rel:
                    if item.get('TargetMode')=='External':continue
                    target=item.get('Target','')
                    destination=posixpath.normpath(posixpath.join(base,target)).lstrip('/')
                    assert destination in names, 'Missing DOCX relationship: '+destination
        doc=E.fromstring(z.read('word/document.xml'));end=E.fromstring(z.read('word/endnotes.xml'));settings=E.fromstring(z.read('word/settings.xml'))
        unicode_text=lambda e:''.join(n.text or '' for n in e.iter(tag('t')))
        front_styles={'FrontText','FrontAuthor','FrontItalic','HalfTitle','FullTitle','Copyright','ContentsTitle','ContentsEntry'}
        actual_body=''.join(unicode_text(p) for p in doc.find('w:body',NS) if p.tag==tag('p') and getstyle(p) not in front_styles)
        raw_body=unicode_text(raw).replace('ENARRATIOCONTENTSPLACEHOLDER','')
        assert actual_body==raw_body, 'DOCX body Unicode differs from Pandoc source'
        assert unicode_text(end)==unicode_text(notes), 'DOCX note Unicode changed during conversion'
        refs=[n.get(tag('id')) for n in doc.iter(tag('endnoteReference'))]
        ids={n.get(tag('id')) for n in end.findall('w:endnote',NS) if n.get(tag('type')) is None}
        assert set(refs)==ids,'Undefined/unreferenced DOCX endnotes'
        bookmarks={n.get(tag('name')) for n in doc.iter(tag('bookmarkStart'))}
        anchors={n.get(tag('anchor')) for n in doc.iter(tag('hyperlink')) if n.get(tag('anchor'))}
        assert anchors<=bookmarks,'Invalid DOCX bookmark link'
        assert settings.find('w:mirrorMargins',NS) is not None
    return {'normalized_alphanumeric_characters_verified':len(a),'pdf_body_and_endnotes_match_source_except_separately_reviewed_hebrew':True,'comparison_includes_source_numbers_and_note_labels':True,'hebrew_logical_docx_text_verified':source_hebrew,'hebrew_pdf_requires_visual_verification':hebrew_spans,'text_bounds_checked_pages':len(d),'out_of_bounds_text':out_of_bounds,'margin_overflow':margin_overflow,'contents_link_targets_verified':True,'missing_glyph_markers':missing_glyphs,'internal_links':sum(l['kind']==fitz.LINK_GOTO for l in links),'external_links':sum(l['kind']==fitz.LINK_URI for l in links),'pdf_bookmarks':len(d.get_toc()),'docx_body_and_endnotes_exact_unicode_verified':True,'docx_endnote_references':len(refs),'docx_endnote_definitions':len(ids),'blank_physical_pages':blank_pages,'printed_folios_verified':True,'embedded_fonts_and_sizes':fonts,'embedded_font_programs':embedded_fonts}

def main():
    BUILD.mkdir(exist_ok=True,parents=True);before=MASTER.read_bytes();cfg=json.loads((VOLUME/'build.json').read_text())
    titles=re.findall(r'^## (.+)$',before.decode(),re.M);titles=[t for t in titles if t!='Translator’s Notes']+['Endnotes']
    pages=[(t,'') for t in titles]
    pdf=VOLUME/'review'/(cfg['stem']+'.pdf')
    soffice='/Applications/LibreOffice.app/Contents/MacOS/soffice'
    fc=BUILD/'fonts.conf'
    fc.write_text('<?xml version="1.0"?><!DOCTYPE fontconfig SYSTEM "fonts.dtd"><fontconfig><dir>/System/Library/Fonts</dir><dir>/System/Library/Fonts/Supplemental</dir><dir>'+str(Path.home()/'Library/Fonts')+'</dir><dir>'+str(ROOT/'shared/fonts')+'</dir><cachedir>'+str(BUILD/'font-cache')+'</cachedir></fontconfig>')
    env=os.environ.copy();env['FONTCONFIG_FILE']=str(fc)
    with tempfile.TemporaryDirectory(prefix='enarratio-lo-') as profile:
        for iteration in range(5):
            docx,titles=make_docx(before.decode(),cfg,pages)
            if pdf.exists():pdf.unlink()
            run=subprocess.run([soffice,'-env:UserInstallation='+Path(profile).as_uri(),'--headless','--convert-to','pdf:writer_pdf_Export:'+json.dumps({'IsSkipEmptyPages':{'type':'boolean','value':'false'},'ExportBookmarks':{'type':'boolean','value':'true'}}),'--outdir',str(pdf.parent),str(docx)],capture_output=True,text=True,timeout=180,env=env)
            if not pdf.exists():raise RuntimeError(run.stdout+run.stderr)
            d,physical=inspect_pdf(pdf,titles)
            start=physical[0][1]
            newpages=[(t,p-start+1) for t,p in physical]
            if pages==newpages:break
            pages=newpages;d.close()
        else:raise RuntimeError('Contents pagination did not converge')
    assert MASTER.read_bytes()==before,'Master changed during formatting; rebuild from current master.'
    offrecto=[{'title':t,'physical_page':p} for t,p in physical if p%2==0]
    if offrecto:raise RuntimeError('Non-recto section openers: '+str(offrecto))
    # PDF navigation labels track the printed Arabic sequence after the four front pages.
    d.set_page_labels([{'startpage':0,'prefix':'','style':'r','firstpagenum':1},{'startpage':start-1,'prefix':'','style':'D','firstpagenum':1}])
    labeled=BUILD/'labeled-output.pdf'
    d.save(labeled);d.close();os.replace(labeled,pdf);d=fitz.open(pdf)
    assert d.metadata.get('title')=='Exposition of the Nicene Creed'
    assert d.metadata.get('author')=='Caspar Cruciger and Philip Melanchthon'
    report={'status':'PDF and editable DOCX export mechanically verified; consult semantic audit and release record for editorial status','master_sha256':hashlib.sha256(before).hexdigest(),'pdf':str(pdf.relative_to(VOLUME)),'docx':str(docx.relative_to(VOLUME)),'pages':len(d),'contents_entries':len(titles),'contents_pagination_converged':True,'master_unchanged':True,'recto_openers_verified':True,'front_matter_order':'half-title, blank, title, copyright, introduction, contents, body','arabic_page_one_physical_page':start,'trim_inches':[round(d[0].rect.width/72,3),round(d[0].rect.height/72,3)],'layout_limitations':['DOCX contents page numbers are generated for this build; rebuild after editing.','Running heads use section-specific shortened titles.'],'major_heading_pages':[{'title':t,'page':p,'printed_page':p-start+1} for t,p in physical]}
    report['validation']=validate_output(pdf,docx,physical)
    report['document_metadata']=d.metadata
    report['pdf_page_labels']=d.get_page_labels()
    (VOLUME/'audit/build-review.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({'pdf':str(pdf),'docx':str(docx),'pages':len(d)}))

if __name__=='__main__':main()

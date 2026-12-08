#!/usr/bin/env python3
"""Build a conservative discovery register; never infer verification from a note/link."""
from pathlib import Path
import csv, hashlib, json, re
ROOT=Path(__file__).resolve().parent
src=ROOT/'review/andreae-disputationes.md'
s=src.read_text()
out=ROOT/'review/citation-audit';out.mkdir(exist_ok=True)
names=r'Augustin|Ambros|Athanas|Basil|Bernard|Bernhard|Bonaventur|Calvin|Chrysostom|Cicero|Cusan|Cyprian|Cyril|Damasc|Daneau|Epiphani|Erasm|Eusebi|Flacius|Gellius|Gratian|Gregory|Hilary|Hosius|Hugh|Irenae|Jerome|Luther|Nazianz|Nyssa|Origen|Pighius|Rufinus|Socrates|Sozomen|Tertullian|Theodoret|Thomas|Aquinas|Biel|Lombard|Scotus|Zwingli|Beza|Trent|Pontifical|Soto|Valencia|Stapulensis|Hessiander|Pacificus|Panormitanus|Lactantius|Oecumenius|Vigilius|Canisius|Justin|Varro|Horace|Seneca|Dionysius|Damian|Gerson|Durand|Anselm|Cassian|Cassiodor|Isidor|Gelasius|Innocent|Siricius|Fabian|Evaristus|Leo|Paphnutius|Nicaea|Nicene|Ephesus|Chalcedon|Decretal|Decretum|Tripartite|Golden Legend|Koran|Qur.an|Azoara'
pattern=re.compile(r'\b(?:'+names+r')\w*\b',re.I)
defs={m[1]:m[2] for m in re.finditer(r'^\[\^([^]]+)\]: (.*)$',s,re.M)}
rows=[];section='Preliminaries';subsection='';prop='';canvas='';line=1
for p in s.split('\n\n'):
 start=line;line+=p.count('\n')+2
 start += len(p)-len(p.lstrip('\n'))
 p=p.lstrip('\n')
 if p.startswith('# '):section=p.splitlines()[0][2:];subsection='';prop=''
 elif p.startswith('## '):subsection=p.splitlines()[0][3:];prop=''
 m=re.match(r'\*\*([^*]+)\.\*\*',p)
 if m:prop=m[1]
 cs=re.findall(r'canvas\s+(\d+)',p,re.I)
 if cs:canvas=cs[-1]
 if p.startswith(('[^','#')):continue
 # Footnote identifiers are editorial metadata, not named citations in the source.
 discovery_text=re.sub(r"\[\^[^]]+\]", "", p)
 matches=pattern.findall(discovery_text)
 # This discovers named mentions, not only citations. Every hit needs human triage.
 if not matches:continue
 keys=re.findall(r'\[\^([^]]+)\]',p)
 rows.append(dict(id='candidate-'+hashlib.sha256(re.sub(r'\[\^[^]]+\]','',p).encode()).hexdigest()[:12],line=start,section=section,subsection=subsection,proposition=prop,source_canvas_context=canvas,matched_names='; '.join(dict.fromkeys(matches)),note_ids='; '.join(keys),discovery_status='requires-citation-triage',paragraph=p,attached_notes='\n'.join(k+': '+defs.get(k,'UNDEFINED') for k in keys)))
with (out/'candidates.csv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=rows[0].keys(),lineterminator="\n");w.writeheader();w.writerows(rows)
notes=[]
for key,value in defs.items():
 urls=re.findall(r'https?://[^\s)<>]+',value)
 if urls:notes.append(dict(note_id=key,evidence_status='see-note-for-scope-and-limitations',sources='; '.join(urls),note=value))
with (out/'source-notes.csv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=['note_id','evidence_status','sources','note'],lineterminator="\n");w.writeheader();w.writerows(notes)
metadata={'manuscript_sha256':hashlib.sha256(src.read_bytes()).hexdigest(),'candidate_paragraphs':len(rows),'notes_with_source_urls':len(notes),'scope':'Named-reference discovery across the entire manuscript; includes incidental mentions and may omit unnamed citations. Not an exhaustive verified-citation count.','completion':'External citation audit remains open. A source URL or attached note does not establish that every claim in the paragraph is verified.','status_policy':'Candidates retain requires-citation-triage until individually classified. Evidence limitations and corrected locations are recorded in source-notes.csv and manuscript footnotes.'}
(out/'register-status.json').write_text(json.dumps(metadata,indent=2)+'\n');print(json.dumps(metadata,indent=2))

#!/usr/bin/env python3
"""Prepare typesetting copy without altering the canonical translation.

All unique editorial notes remain in full at their first occurrence. Repeated
uses receive a short pointer to that first printed note number.
"""
from pathlib import Path
import hashlib,json,re
ROOT=Path(__file__).resolve().parent
src=ROOT/'review/andreae-disputationes.md'
s=src.read_text()
defpattern=re.compile(r'^\[\^([^]]+)\]: (.*)$',re.M)
items=list(defpattern.finditer(s));defs={m[1]:m[2] for m in items}
assert len(defs)==len(items), 'Duplicate note definitions'
body=defpattern.sub('',s)
refpattern=re.compile(r'\[\^([^]]+)\](?!:)')
refs=refpattern.findall(body)
assert set(refs)==set(defs), 'Undefined or unused notes'
seen={};repeatdefs=[];number=0;locations=[]
def reference(m):
 global number
 number+=1;key=m[1]
 if key not in seen:
  seen[key]=number
  return m[0]
 newkey=f'edition-repeat-{number}'
 assert newkey not in defs
 repeatdefs.append(f'[^'+newkey+']: See editorial note '+str(seen[key])+'.')
 locations.append({'printed_note':number,'first_note':seen[key],'source_note_id':key})
 return '[^'+newkey+']'
newbody=refpattern.sub(reference,body)
# Body text and every source heading/proposition are byte-for-byte unchanged
# apart from editorial reference identifiers.
assert refpattern.sub('',newbody)==refpattern.sub('',body)
urlpattern=re.compile(r'(?<![<(])https?://[^\s<>]+')
links=0
def compact_url(m):
 global links
 raw=m[0];url=raw.rstrip('.,;');suffix=raw[len(url):]
 links+=1
 return '[Source]('+url+')'+suffix
notes=[]
for key,value in defs.items():
 notes.append('[^'+key+']: '+urlpattern.sub(compact_url,value))
out=ROOT/'review/build';out.mkdir(exist_ok=True)
prepared=newbody.rstrip()+'\n\n'+'\n\n'.join(notes+repeatdefs)+'\n'
(out/'reading-edition.md').write_text(prepared)
record={'manuscript_sha256':hashlib.sha256(src.read_bytes()).hexdigest(),'prepared_sha256':hashlib.sha256(prepared.encode()).hexdigest(),'unique_full_notes':len(defs),'total_printed_notes':number,'repeated_notes_shortened':len(repeatdefs),'bare_urls_compacted':links,'translated_body_preserved':True,'repeat_note_map':locations}
(out/'reading-edition-preparation.json').write_text(json.dumps(record,indent=2)+'\n')
print(json.dumps({k:v for k,v in record.items() if k!='repeat_note_map'},indent=2))

#!/usr/bin/env python3
"""Assemble complete owned inputs once; never overwrite a reviewed master silently."""
import argparse,collections,hashlib,json,re
from pathlib import Path
P=Path(__file__).resolve().parent
p=argparse.ArgumentParser();p.add_argument('--replace-staging-master',action='store_true');args=p.parse_args()
master=P/'review/explicatio-symboli-niceni.md'
if master.exists() and not args.replace_staging_master:
 raise SystemExit('Master exists. Review differences before explicitly replacing staging assembly.')
names=['00-introduction.md','00-preface.md','01-a.md','02-b.md','03-c.md','99-bibliography.md']
parts={n:(P/'work'/n).read_text() for n in names}
for n,lo,hi in [('01-a.md',355,430),('02-b.md',431,506),('03-c.md',507,584)]:
 cols=list(map(int,re.findall(r'<!-- col\.(\d+) -->',parts[n])))
 assert cols==list(range(lo,hi+1)),f'{n}: incomplete, repeated, or unordered columns: {cols[-5:]}'
# Keep original note definitions separate from running body to permit exact joins.
bodies=[];notes=[]
for n,s in parts.items():
 ns=re.findall(r'(?m)^\[\^[^\]]+\]:[^\n]*(?:\n(?:    |\t)[^\n]*)*',s)
 notes.extend(ns)
 for note in ns:s=s.replace(note,'')
 bodies.append(s.strip())
s='\n\n'.join(bodies)+'\n\n## Translator’s Notes\n\n'+'\n\n'.join(notes)+'\n'
refs=re.findall(r'\[\^([^\]]+)\](?!:)',s);defs=re.findall(r'(?m)^\[\^([^\]]+)\]:',s)
assert set(refs)==set(defs),f'Note mismatch: {set(refs)^set(defs)}'
assert len(defs)==len(set(defs)),'Duplicate note definition'
assert not re.search(r'TODO|TKTK',s),'Unresolved placeholder'
master.write_text(s)
(P/'audit/assembly-inputs.json').write_text(json.dumps({'stage':'assembly only: manual joins and semantic review still required','inputs':{n:hashlib.sha256((P/'work'/n).read_bytes()).hexdigest() for n in names},'body_columns':230,'notes':len(defs),'words_including_notes':len(s.split())},indent=2)+'\n')
print(f'Assembled {len(s.split())} words and {len(defs)} notes. Review both chunk joins before building.')

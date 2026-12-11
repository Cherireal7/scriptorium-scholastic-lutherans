#!/usr/bin/env python3
"""Editor's pass: 'the Holy Ghost' -> 'the holy Spirit' in Selnecker's own prose (Part One usage).
Left alone: block quotes, italic quotations *"..."*, bold lemmas **...**, headings."""
import re,sys,glob
seg=re.compile(r'(\*"[^\n]*?"\*|\*\*[^\n]*?\*\*)')
tot=0
for f in sys.argv[1:] or sorted(glob.glob('review/parts/*.md')):
    out=[];n=0
    for line in open(f).read().split('\n'):
        if line.startswith('>') or line.startswith('#'): out.append(line); continue
        parts=seg.split(line)
        for i in range(0,len(parts),2):
            new,k=re.subn(r'\bHoly Ghost\b','holy Spirit',parts[i]); parts[i]=new; n+=k
        out.append(''.join(parts))
    if n: open(f,'w').write('\n'.join(out)); print(f,n)
    tot+=n
print('total',tot)

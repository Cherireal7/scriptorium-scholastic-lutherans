#!/usr/bin/env python3
"""Resume acquisition of the established 1563 volume II Google Books witness.
Metadata inventories are not proof that the physical book is complete.
"""
import concurrent.futures, json, pathlib, urllib.request, time
ROOT=pathlib.Path(__file__).resolve().parent
SRC=ROOT/'sources-original'
BOOK='NNBBAAAAcAAJ'
def get(url):
    for attempt in range(3):
        try:
            return urllib.request.urlopen(url,timeout=45).read()
        except Exception:
            if attempt==2: raise
            time.sleep(2*(attempt+1))
def batch(pid):
    path=SRC/(pid+'-metadata.json')
    if path.exists(): data=json.loads(path.read_text())
    else:
        raw=get(f'https://books.google.com/books?jscmd=click3&id={BOOK}&pg={pid}&zoom=3&hl=en')
        data=json.loads(raw);path.write_bytes(raw)
    count=0
    for page in data['page']:
        if not page.get('src'):continue
        dest=SRC/('1563-vol2-'+page['pid']+'.png')
        if dest.exists():continue
        raw=get(page['src']+'&w=1600')
        if not raw.startswith(b'\x89PNG') and not raw.startswith(b'\xff\xd8'):raise ValueError('Not an image: '+page['pid'])
        tmp=dest.with_suffix('.tmp');tmp.write_bytes(raw);tmp.replace(dest);count+=1
    return pid,count
if __name__=='__main__':
    SRC.mkdir(parents=True,exist_ok=True)
    (ROOT/'audit').mkdir(exist_ok=True)
    seed=SRC/'PP1-metadata.json'
    if not seed.exists():
        seed.write_bytes(get(f'https://books.google.com/books?jscmd=click3&id={BOOK}&pg=PP1&zoom=3&hl=en'))
    data=json.loads(seed.read_text())
    ids=list(dict.fromkeys(p['pid'] for p in data['page'] if not p.get('src')))
    (ROOT/'audit'/'source-inventory.json').write_text(json.dumps({'book_id':BOOK,'inventory_basis':'Google click3 page list; physical completeness unverified','pages':ids},indent=2)+'\n')
    # Each metadata response normally supplies target and two neighbours on either side.
    targets=ids[2::5]+[ids[0],ids[-1]]
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
        futures={pool.submit(batch,p):p for p in targets}
        for f in concurrent.futures.as_completed(futures):
            try: print('OK',*f.result(),flush=True)
            except Exception as e: print('FAILED',futures[f],str(e),flush=True)
    missing=[p for p in ids if not (SRC/('1563-vol2-'+p+'.png')).exists()]
    for p in missing:
        try:print('REPAIR',*batch(p),flush=True)
        except Exception as e:print('FAILED',p,str(e),flush=True)
    print('Missing:',[p for p in ids if not (SRC/('1563-vol2-'+p+'.png')).exists()],flush=True)

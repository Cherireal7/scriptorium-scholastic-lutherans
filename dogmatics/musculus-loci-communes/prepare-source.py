#!/usr/bin/env python3
"""Produce enlarged images and UNCORRECTED per-image Latin OCR.
Run from any directory. Optional page IDs limit work to a tranche.
No OCR result is deemed verified by this script.
"""
import concurrent.futures,json,pathlib,subprocess,urllib.request,sys
ROOT=pathlib.Path(__file__).resolve().parent
SRC=ROOT/'sources-original'
OCR=SRC/'ocr-raw';OCR.mkdir(exist_ok=True)
ids=json.loads((ROOT/'audit/source-inventory.json').read_text())['pages']
urls={}
for f in SRC.glob('*-metadata.json'):
    for p in json.loads(f.read_text()).get('page',[]):
        if p.get('src'):urls[p['pid']]=p['src']
def prepare(pid):
    img=SRC/f'1563-vol1-{pid}-large.png'
    if not img.exists():
        raw=urllib.request.urlopen(urls[pid]+'&w=1600',timeout=45).read()
        if not raw.startswith(b'\x89PNG') and not raw.startswith(b'\xff\xd8'):raise ValueError('Not an image')
        tmp=img.with_suffix('.tmp');tmp.write_bytes(raw);tmp.replace(img)
    out=OCR/pid
    if not out.with_suffix('.txt').exists():
        subprocess.run(['tesseract',str(img),str(out),'-l','lat','--tessdata-dir',str(SRC/'tessdata'),'--psm','3'],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    return pid
if __name__=='__main__':
    selected=sys.argv[1:] or ids
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
        fs={pool.submit(prepare,p):p for p in selected}
        for f in concurrent.futures.as_completed(fs):
            try:print('OK',f.result(),flush=True)
            except Exception as e:print('FAILED',fs[f],str(e),flush=True)
    with (SRC/'volume-i-raw-ocr.txt').open('w') as out:
        for pid in ids:
            p=OCR/(pid+'.txt')
            out.write('\n\n===== '+pid+' | RAW UNVERIFIED OCR =====\n')
            out.write(p.read_text() if p.exists() else '[OCR NOT YET ACQUIRED]\n')

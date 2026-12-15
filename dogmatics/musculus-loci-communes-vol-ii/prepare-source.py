#!/usr/bin/env python3
"""Uncorrected Latin OCR; images must be read separately for source comparison."""
import concurrent.futures,json,subprocess,sys
from pathlib import Path
B=Path(__file__).resolve().parent
ids=sys.argv[1:] or json.loads((B/'audit/source-inventory.json').read_text())['pages']
T=B.parent/'musculus-loci-communes/sources-original/tessdata'
def one(pid):
 p=B/'sources-original'/('1563-vol2-'+pid+'.png');out=B/'sources-original/ocr-raw'/pid
 if not p.exists():return pid+' missing image'
 if not out.with_suffix('.txt').exists():subprocess.run(['tesseract',str(p),str(out),'-l','lat','--tessdata-dir',str(T),'--psm','3'],check=True,capture_output=True)
 return pid
if __name__=='__main__':
 (B/'sources-original/ocr-raw').mkdir(exist_ok=True)
 with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
  for x in pool.map(one,ids):print(x,flush=True)

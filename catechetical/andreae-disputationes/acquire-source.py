#!/usr/bin/env python3
"""Resume acquisition of the public-domain SBB 1593 scan from its IIIF manifest."""
import concurrent.futures
import json
from pathlib import Path
import sys
import urllib.request

ROOT = Path(__file__).resolve().parent / 'sources-original' / 'sbb-1593'
MANIFEST = ROOT / 'manifest.json'

def acquire(item):
    n, canvas = item
    target = ROOT / f'{n:04d}.jpg'
    if target.exists() and target.stat().st_size > 10000:
        return n, 'cached'
    url = canvas['images'][0]['resource']['@id']
    try:
        with urllib.request.urlopen(url, timeout=55) as response:
            data = response.read()
        if not data.startswith(b'\xff\xd8'):
            raise ValueError('Response is not JPEG')
        tmp = target.with_suffix('.tmp')
        tmp.write_bytes(data)
        tmp.replace(target)
        return n, 'saved'
    except Exception as error:
        return n, str(error)

if __name__ == '__main__':
    canvases = json.loads(MANIFEST.read_text())['sequences'][0]['canvases']
    first = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    last = int(sys.argv[2]) if len(sys.argv) > 2 else len(canvases)
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
        for n, status in pool.map(acquire, [(n, canvases[n-1]) for n in range(first, last+1)]):
            if status != 'cached':
                print(f'{n:04d}: {status}', flush=True)

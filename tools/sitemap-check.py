#!/usr/bin/env python3
"""يتأكد إن كل صفحة خدمة موجودة في sitemap.xml، ويطبع الناقص."""
import glob, io, os, re, sys

root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(root)
sm = io.open('sitemap.xml', encoding='utf-8', errors='surrogateescape').read()
locs = set(re.findall(r'<loc>([^<]+)</loc>', sm))
missing = []
for f in sorted(glob.glob('services/*.html')):
    if f.endswith('index.html'):
        continue
    url = 'https://arabiccontracts.com/' + f
    if url not in locs:
        missing.append(url)
print('locs:', len(locs))
print('services missing:', len(missing))
for m in missing:
    print(' -', m)
sys.exit(1 if missing else 0)

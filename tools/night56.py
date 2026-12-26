# -*- coding: utf-8 -*-
"""وصف كل كارت من أول سطر موجود في صفحة الخدمة نفسها (بدل النص المكرر)"""
import os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
q = os.path.join(ROOT, 'services', 'index.html')
s = open(q, encoding='utf-8').read()
GENERIC = 'صياغة ومراجعة تعاقدية عن بُعد.'
cards = re.findall(r'<a class="card".*?</a>', s, re.S)
done = 0
for c in cards:
    if GENERIC not in c:
        continue
    href = re.search(r'href="([^"]+)"', c).group(1)
    slug = href.rsplit('/', 1)[-1]
    fp = os.path.join(ROOT, 'services', slug)
    if not os.path.exists(fp):
        continue
    t = open(fp, encoding='utf-8').read()
    m = (re.search(r'<p class="(?:lede|lead|intro)"[^>]*>(.*?)</p>', t, re.S)
         or re.search(r'<main.*?<p\b[^>]*>(.*?)</p>', t, re.S))
    if not m:
        print('skip (no intro):', slug); continue
    txt = ' '.join(re.sub(r'<[^>]+>', ' ', m.group(1)).split())
    first = re.split(r'(?<=[.؟!])\s', txt)[0].strip()
    if len(first) < 15:
        print('skip (short):', slug); continue
    new = c.replace('<span class="card-d">%s</span>' % GENERIC,
                    '<span class="card-d">%s</span>' % first)
    if new != c:
        s = s.replace(c, new); done += 1
        print('desc <-', slug)
open(q, 'w', encoding='utf-8').write(s)
print('cards updated:', done)

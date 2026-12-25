# -*- coding: utf-8 -*-
"""توحيد لون الهيدر والخلفيات الغامقة على كحلي الهوية (#12263A) في الستايل الجذري."""
import os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, 'style.css')
s = open(P, encoding='utf-8').read(); o = s
s = s.replace('--navy:#0F5D4E', '--navy:#12263A').replace('--navy-soft:#146B58', '--navy-soft:#1B3350')
if s != o:
    open(P, 'w', encoding='utf-8').write(s)
    print('palette navy updated')
else:
    print('no change')
# كسر الكاش لكل الصفحات اللي بتستخدم style.css الجذري
n = 0
import glob
for p in glob.glob(ROOT + '/**/*.html', recursive=True):
    rel = os.path.relpath(p, ROOT)
    if rel.startswith('assets/') or rel.startswith('.git'):
        continue
    t = open(p, encoding='utf-8').read(); o2 = t
    t = re.sub(r'((?:\.\./)?/?style\.css)\?v=[0-9a-z]+', r'\1?v=20261225h', t)
    if t != o2:
        open(p, 'w', encoding='utf-8').write(t); n += 1
print('cache-busted pages=%d' % n)

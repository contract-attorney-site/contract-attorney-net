# -*- coding: utf-8 -*-
"""تباين روابط الهيدر: كريمي/ذهبي من اللوحة الموجودة على الكحلي (AA)."""
import os, re, glob
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
fp = os.path.join(ROOT, 'assets', 'css', 'hf.css')
c = open(fp, encoding='utf-8').read()
if 'NAV-CONTRAST-AA' not in c:
    c += ('\n/* NAV-CONTRAST-AA: روابط التنقل كريمي على الكحلي (13.5:1) والهوفر ذهبي (8.2:1) */\n'
          'html body .site-header a,\n'
          'html body .site-header .brand,\n'
          'html body .site-header .brand b,\n'
          'html body .site-header .site-nav a,\n'
          'html body .site-header .nav a,\n'
          'html body header.top .nav a,\n'
          'html body header.top a{color:#F5EFE3!important}\n'
          'html body .site-header a:hover,\n'
          'html body .site-header .site-nav a:hover,\n'
          'html body header.top .nav a:hover{color:#D9B87C!important}\n')
    open(fp, 'w', encoding='utf-8').write(c)
    print('nav contrast rule added')

n = 0
for p in glob.glob(os.path.join(ROOT, '**', '*.html'), recursive=True):
    if '/.git/' in p: continue
    s = open(p, encoding='utf-8').read(); o = s
    s = re.sub(r'hf\.css\?v=[0-9a-z]+', 'hf.css?v=20261226b', s)
    if s != o:
        open(p, 'w', encoding='utf-8').write(s); n += 1
print('hf.css cache-busted in', n, 'pages')

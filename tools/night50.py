# -*- coding: utf-8 -*-
"""تباين روابط الهيدر — القاعدة في style.css (محمّل في كل الصفحات) + كسر كاش."""
import os, re, glob
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RULE = ('\n/* NAV-CONTRAST-AA: روابط التنقل كريمي على الكحلي (13.5:1) والهوفر ذهبي (8.2:1) */\n'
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
for rel in ['style.css', 'assets/mobile-fixes-v2.css', 'assets/theme-palette.css', 'assets/css/hf.css']:
    fp = os.path.join(ROOT, rel)
    if not os.path.exists(fp):
        continue
    c = open(fp, encoding='utf-8').read()
    if 'NAV-CONTRAST-AA' in c:
        continue
    open(fp, 'w', encoding='utf-8').write(c + RULE)
    print('rule ->', rel)

n = 0
for p in glob.glob(os.path.join(ROOT, '**', '*.html'), recursive=True):
    if '/.git/' in p: continue
    s = open(p, encoding='utf-8').read(); o = s
    s = re.sub(r'style\.css\?v=[0-9a-z]+', 'style.css?v=20261226c', s)
    s = re.sub(r'mobile-fixes-v2\.css\?v=[0-9a-z]+', 'mobile-fixes-v2.css?v=20261226c', s)
    s = re.sub(r'theme-palette\.css\?v=[0-9a-z]+', 'theme-palette.css?v=20261226c', s)
    if s != o:
        open(p, 'w', encoding='utf-8').write(s); n += 1
print('cache-busted pages:', n)

# -*- coding: utf-8 -*-
"""نشرة 3: إصلاح حاوية قسم التواصل · فصل روابط الأقسام · كسر كاش CSS."""
import os, re, glob
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B = 'https://arabiccontracts.com'
st = {'contact': 0, 'strip': 0, 'css': 0}
def pages():
    for p in glob.glob(ROOT + '/**/*.html', recursive=True):
        rel = os.path.relpath(p, ROOT)
        if rel.startswith('assets/') or rel.startswith('.git'):
            continue
        yield p
for path in pages():
    s = open(path, encoding='utf-8').read(); o = s
    # 1) حاوية لقسم التواصل
    s = s.replace('<section class="hb-sec ac-contact" id="contact">',
                  '<section class="hb-sec ac-contact" id="contact"><div class="wrap">')
    s = s.replace('راسلنا على واتساب</a></div></section>',
                  'راسلنا على واتساب</a></div></div></section>')
    if s != o:
        st['contact'] += 1
    # 2) فواصل بين روابط شريط الأقسام
    m = re.search(r'<nav class="ac-sections"[^>]*><div class="wrap">(.*?)</div></nav>', s, flags=re.S)
    if m and 'ac-sep' not in m.group(1):
        inner = m.group(1)
        links = re.findall(r'<a href="[^"]+">[^<]+</a>', inner)
        if links:
            new = '<span class="ac-sep">·</span>'.join(links)
            s = s[:m.start(1)] + new + s[m.end(1):]
            st['strip'] += 1
    # 3) كسر كاش CSS
    s2 = re.sub(r'style\.css\?v=[0-9a-z]+', 'style.css?v=20261225g', s)
    if s2 != s:
        st['css'] += 1; s = s2
    if s != o:
        open(path, 'w', encoding='utf-8').write(s)
print('contact=%d strip=%d css=%d' % (st['contact'], st['strip'], st['css']))
# CSS للفاصل
CSSP = ROOT + '/assets/css/style.css'
c = open(CSSP, encoding='utf-8').read()
if 'ac-sep' not in c:
    c = c.rstrip() + '''
.ac-sections .ac-sep{color:#B08D57;font-weight:700;line-height:1}
.ac-contact .wrap{max-width:1000px;margin:0 auto;padding:0 18px}
'''
    open(CSSP, 'w', encoding='utf-8').write(c)
    print('css sep added')

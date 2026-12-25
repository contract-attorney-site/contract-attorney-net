# -*- coding: utf-8 -*-
"""نشرة الظهور 2026-12-25: روابط أقسام sitewide + خريطة موقع + إصلاحات sitemap/schema + إزالة سكربتات الإعلانات."""
import os, re, glob, html

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B = 'https://arabiccontracts.com'
NAV = [('/', 'الرئيسية'), ('/services/', 'الخدمات'), ('/explained/', 'الشرح'),
       ('/articles/', 'المقالات'), ('/clauses/', 'البنود'), ('/legal/', 'المكتبة'),
       ('/asila.html', 'الأسئلة'), ('/contact.html', 'تواصل')]
FOOT = [('/services/', 'الخدمات'), ('/explained/', 'الشرح القانوني'), ('/articles/', 'المقالات'),
        ('/clauses/', 'بنود العقود'), ('/legal/', 'المكتبة القانونية'),
        ('/civil-code-131-1948/', 'القانون المدني'), ('/labor-law-14-2025/', 'قانون العمل'),
        ('/map.html', 'خريطة الموقع'), ('/samples.html', 'النماذج'), ('/about.html', 'من نحن'),
        ('/contact.html', 'تواصل'), ('/privacy.html', 'سياسة الخصوصية')]

def pages():
    out = []
    for p in glob.glob(ROOT + '/**/*.html', recursive=True):
        rel = os.path.relpath(p, ROOT)
        if rel.startswith('assets/') or rel.startswith('.git'):
            continue
        out.append((p, rel))
    return out

def nav_html():
    return '\n'.join('      <a href="%s%s">%s</a>' % (B, u, t) for u, t in NAV)

def foot_ul():
    return '<ul>' + ''.join('<li><a href="%s%s">%s</a></li>' % (B, u, t) for u, t in FOOT) + '</ul>'

SECTIONS = [('/explained/', 'الشرح القانوني'), ('/articles/', 'المقالات'), ('/clauses/', 'بنود العقود'),
            ('/legal/', 'المكتبة القانونية'), ('/civil-code-131-1948/', 'القانون المدني'),
            ('/labor-law-14-2025/', 'قانون العمل'), ('/map.html', 'خريطة الموقع')]
# 0) إزالة ملفات مكررة/باتشات اترفعت بالغلط
import fnmatch
_removed = []
for pat in ('*(*).html', '*(*).css', '*.patch', '*(*).patch', '*(*).svg'):
    for f in glob.glob(ROOT + '/' + pat):
        b = os.path.basename(f)
        if re.search(r'\(\d+\)\.', b) or b.endswith('.patch'):
            os.remove(f)
            _removed.append(b)
print('removed=', _removed)

stats = {'nav': 0, 'foot': 0, 'ads': 0, 'schema': 0, 'strip': 0}
for path, rel in pages():
    s = open(path, encoding='utf-8').read()
    o = s
    # 1) header nav
    s = re.sub(r'(<nav id="site-nav"[^>]*>).*?(</nav>)',
               lambda m: m.group(1) + '\n' + nav_html() + '\n    ' + m.group(2), s, count=1, flags=re.S)
    # 2) footer list
    s = re.sub(r'(<p class="foot-title">روابط</p>\s*)<ul>.*?</ul>',
               lambda m: m.group(1) + foot_ul(), s, count=1, flags=re.S)
    # 2b) شريط أقسام الموقع قبل الفوتر (لكل صفحة، حتى اللي هيدرها مختلف)
    if 'ac-sections' not in s:
        strip = ('<nav class="ac-sections" aria-label="أقسام الموقع"><div class="wrap">'
                 + ''.join('<a href="%s%s">%s</a>' % (B, u, t) for u, t in SECTIONS) + '</div></nav>')
        m = list(re.finditer(r'<footer', s))
        if m:
            i = m[-1].start()
            s = s[:i] + strip + '\n' + s[i:]
            stats['strip'] = stats.get('strip', 0) + 1
        else:
            i = s.rfind('</body>')
            if i > 0:
                s = s[:i] + strip + '\n' + s[i:]
                stats['strip'] = stats.get('strip', 0) + 1
    # 3) remove ad/analytics scripts
    n0 = s
    s = re.sub(r'[ \t]*<script[^>]*(?:adsbygoogle|adsterra-auto|gc\.zgo\.at/count)[^>]*>\s*</script>\s*\n?', '', s)
    s = re.sub(r'[ \t]*<script[^>]*>\s*\(adsbygoogle\s*=\s*window\.adsbygoogle[^<]*</script>\s*\n?', '', s)
    if s != n0:
        stats['ads'] += 1
    # 4) schema areaServed
    s2 = re.sub(r'"areaServed"\s*:\s*"AR"', '"areaServed": "EG"', s)
    s2 = re.sub(r'"areaServed"\s*:\s*\[\s*"AR"\s*\]', '"areaServed": ["EG"]', s2)
    if s2 != s:
        stats['schema'] += 1
        s = s2
    if s != o:
        open(path, 'w', encoding='utf-8').write(s)
        if re.search(r'<nav id="site-nav"', s):
            stats['nav'] += 1
print('pages=%d nav=%d strip=%d ads=%d schema=%d' % (len(pages()), stats['nav'], stats.get('strip',0), stats['ads'], stats['schema']))

# 5) /map.html (من sitemap فقط = الصفحات الأساسية)
_sm = open(ROOT + '/sitemap.xml', encoding='utf-8').read()
_allowed = set(re.findall(r'<loc>https://arabiccontracts\.com/([^<]*)</loc>', _sm))
skip = {'404.html', 'map.html'}
groups = {}
for path, rel in pages():
    if rel in skip:
        continue
    key = '' if rel == 'index.html' else rel
    if key not in _allowed and rel not in _allowed:
        continue
    top = rel.split('/')[0] if '/' in rel else 'الصفحات الرئيسية'
    groups.setdefault(top, []).append(rel)
order = ['explained', 'articles', 'clauses', 'legal', 'civil-code-131-1948', 'labor-law-14-2025']
keys = [k for k in order if k in groups] + sorted(k for k in groups if k not in order)
TITLES = {'explained': 'الشرح القانوني', 'articles': 'المقالات', 'clauses': 'بنود العقود',
          'legal': 'المكتبة القانونية', 'civil-code-131-1948': 'القانون المدني',
          'labor-law-14-2025': 'قانون العمل', 'الصفحات الرئيسية': 'الصفحات الرئيسية'}
body = []
total = 0
for k in keys:
    items = sorted(groups[k])
    total += len(items)
    body.append('<section class="map-sec"><h2>%s <span class="map-n">(%d)</span></h2><ul>' % (TITLES.get(k, k), len(items)))
    for rel in items:
        url = B + '/' + rel
        label = rel.replace('.html', '').replace('/', ' / ')
        body.append('<li><a href="%s">%s</a></li>' % (url, label))
    body.append('</ul></section>')
map_html = """<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>خريطة الموقع — كل صفحات محامي عقود</title>
<meta name="description" content="فهرس كامل لكل صفحات موقع محامي عقود: الشرح القانوني، المقالات، بنود العقود، المكتبة القانونية، القانون المدني وقانون العمل.">
<link rel="canonical" href="https://arabiccontracts.com/map.html">
<link rel="stylesheet" href="https://arabiccontracts.com/assets/css/style.css?v=20261225f">
<style>.map-wrap{max-width:1000px;margin:0 auto;padding:24px 18px 60px}
.map-sec{margin:0 0 26px}.map-sec h2{font-size:22px;margin:0 0 10px;color:#12263A}
.map-n{font-size:15px;color:#B08D57;font-weight:600}
.map-sec ul{list-style:none;padding:0;margin:0;display:grid;gap:8px}
@media(min-width:760px){.map-sec ul{grid-template-columns:repeat(2,1fr);gap:8px 22px}}
.map-sec a{color:#1F4E79;text-decoration:none;line-height:1.6;font-size:15px}
.map-sec a:hover{text-decoration:underline}
.map-top{display:flex;justify-content:space-between;align-items:center;gap:12px;margin-bottom:18px}
.map-top a{color:#12263A;font-weight:700;text-decoration:none}
</style></head><body>
<div class="map-wrap"><div class="map-top"><a href="https://arabiccontracts.com/">→ الرئيسية</a>
<strong>خريطة الموقع — %d صفحة</strong></div>
%s
</div></body></html>""" % (total, '\n'.join(body))
open(ROOT + '/map.html', 'w', encoding='utf-8').write(map_html)
print('map.html pages=%d groups=%d' % (total, len(keys)))

# 6) sitemap: add /map.html + bump lastmod
sm = open(ROOT + '/sitemap.xml', encoding='utf-8').read()
if '/map.html' not in sm:
    sm = sm.replace('</urlset>', '  <url><loc>https://arabiccontracts.com/map.html</loc><lastmod>2026-12-25</lastmod><priority>0.5</priority></url>\n</urlset>')
    open(ROOT + '/sitemap.xml', 'w', encoding='utf-8').write(sm)
print('sitemap locs=%d' % sm.count('<loc>'))

# 6b) CSS strip
CSSP = ROOT + '/assets/css/style.css'
c = open(CSSP, encoding='utf-8').read()
ADD = '''
/* ac-sections 2026-12-25: روابط الأقسام sitewide */
.ac-sections{background:#F6F2EA;border-top:1px solid rgba(18,38,58,.08);padding:14px 0}
.ac-sections .wrap{display:flex;flex-wrap:wrap;gap:8px 18px;justify-content:center}
.ac-sections a{color:#12263A;font-size:14.5px;font-weight:600;text-decoration:none;padding:4px 2px}
.ac-sections a:hover,.ac-sections a:focus-visible{color:#B08D57;text-decoration:underline}
'''
if 'ac-sections 2026-12-25' not in c:
    open(CSSP, 'w', encoding='utf-8').write(c.rstrip() + '\n' + ADD)
    print('css appended')
# 7) robots: keep single sitemap declaration
rb = open(ROOT + '/robots.txt', encoding='utf-8').read()
print('robots has en sitemap:', '/en/sitemap' in rb)

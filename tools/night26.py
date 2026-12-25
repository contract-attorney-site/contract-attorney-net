# -*- coding: utf-8 -*-
"""(١) /en كله تحويل للرئيسية. (٢) زر الآراء يودّي لصفحة الآراء. (٣) دمج ٨ ملفات CSS في ملف واحد."""
import os, re, glob
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B = 'https://arabiccontracts.com'

# ---------- ١) /en ----------
RED = """<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8">
<title>arabiccontracts.com</title>
<link rel="canonical" href="%s/">
<meta http-equiv="refresh" content="0; url=%s/">
<meta name="robots" content="noindex,nofollow">
</head><body><p><a href="%s/">arabiccontracts.com</a></p>
<script>location.replace("%s/");</script></body></html>""" % (B, B, B, B)
n = 0
for p in glob.glob(os.path.join(ROOT, 'en', '**', '*.html'), recursive=True):
    cur = open(p, encoding='utf-8').read()
    if 'url=%s/"' % B in cur or 'url=%s/' % B in cur:
        continue
    open(p, 'w', encoding='utf-8').write(RED); n += 1
print('en redirects:', n)

# ---------- ٢) زر الآراء ----------
p = os.path.join(ROOT, 'index.html')
s = open(p, encoding='utf-8').read(); o = s
s = s.replace('<a href="#contact" class="btn btn-gold">اقرأ آراء العملاء</a>',
              '<a href="/legal/testimonials/" class="btn btn-gold">اقرأ آراء العملاء</a>')
# تصحيح البنية: الزر كان خارج .container
s = s.replace('''<div class="reviews-content">
            <p>ثقة عملاء في مصر والوطن العربي</p>
          </div>
        </div>
        <div>
          <a href="/legal/testimonials/" class="btn btn-gold">اقرأ آراء العملاء</a>
        </div>
      </div>
      </div>''', '''<div class="reviews-content">
            <p>ثقة عملاء في مصر والوطن العربي</p>
          </div>
          <div>
            <a href="/legal/testimonials/" class="btn btn-gold">اقرأ آراء العملاء</a>
          </div>
        </div>
      </div>''')
if s != o:
    open(p, 'w', encoding='utf-8').write(s)
    print('reviews button ->', '/legal/testimonials/' in s)

# ---------- ٣) دمج CSS ----------
ORDER = ['style.css', 'fonts.css', 'assets/mobile-fixes-v2.css', 'assets/ac-blocks.css',
         'assets/footer-mobile-fix.css', 'assets/adsterra-fix.css',
         'assets/theme-palette.css', 'assets/css/hf.css']
parts = []
for rel in ORDER:
    fp = os.path.join(ROOT, rel)
    if os.path.exists(fp):
        parts.append('/* ==== %s ==== */\n' % rel + open(fp, encoding='utf-8').read())
bundle = '\n'.join(parts)
open(os.path.join(ROOT, 'site.css'), 'w', encoding='utf-8').write(bundle)
print('bundle bytes:', len(bundle))

NEED = ('style.css','fonts.css','mobile-fixes-v2.css','ac-blocks.css','footer-mobile-fix.css','adsterra-fix.css','theme-palette.css','hf.css')
LINK = re.compile(r'[ \t]*<link[^>]*href="[^"]*(?:style\.css|fonts\.css|mobile-fixes-v2\.css|ac-blocks\.css|footer-mobile-fix\.css|adsterra-fix\.css|theme-palette\.css|hf\.css)[^"]*"[^>]*>\s*')
done = 0
for p in glob.glob(os.path.join(ROOT, '**', '*.html'), recursive=True):
    rel = os.path.relpath(p, ROOT)
    if rel.startswith(('en/', 'assets/', '.git')):
        continue
    s = open(p, encoding='utf-8').read()
    if 'site.css?v=' in s or not all(k in s for k in NEED):
        continue
    first = True
    def rep(m):
        global first
        if first:
            first = False
            return '<link rel="stylesheet" href="/site.css?v=20261225u">'
        return ''
    new_s, cnt = LINK.subn(rep, s)
    if cnt >= 8:
        open(p, 'w', encoding='utf-8').write(new_s); done += 1
print('pages bundled:', done)

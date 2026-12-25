# -*- coding: utf-8 -*-
"""خط واحد (Tajawal) بوزنين على مستوى الموقع + حجز ارتفاع وحدات الإعلان."""
import os, re, glob
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KILL = ['Noto Kufi Arabic', 'IBM Plex Sans Arabic', 'Amiri', 'Reem Kufi', 'Source Serif 4', 'Inter', 'TjLogo']

FACE = ('''\n/* Tajawal — عائلة واحدة بوزنين (عادي/عريض) */
@font-face{font-family:'Tajawal';font-style:normal;font-weight:400;font-display:swap;
src:url('/fonts/tajawal-arabic.woff2') format('woff2')}
@font-face{font-family:'Tajawal';font-style:normal;font-weight:500 800;font-display:swap;
src:url('/fonts/tajawal-bold.woff2') format('woff2')}
''')

# ١) CSS: استبدال العائلات + حذف @font-face الزائدة
css_files = [p for p in glob.glob(os.path.join(ROOT, '**', '*.css'), recursive=True) if '/.git/' not in p]
changed = 0
for p in css_files:
    s = open(p, encoding='utf-8').read(); o = s
    # احذف كتل @font-face للعائلات القديمة
    def drop_face(m):
        blk = m.group(0)
        return '' if any(k in blk for k in KILL) else blk
    s = re.sub(r'@font-face\s*{[^}]*}', drop_face, s)
    # استبدل أسماء العائلات داخل font-family
    def fix_fam(m):
        val = m.group(1)
        for k in KILL:
            val = val.replace('"%s"' % k, "'Tajawal'").replace("'%s'" % k, "'Tajawal'").replace(k, 'Tajawal')
        return 'font-family:' + val
    s = re.sub(r'font-family:([^;}]+)', fix_fam, s)
    for k in ('"Noto Kufi Arabic"', '"IBM Plex Sans Arabic"', '"Reem Kufi"', "'Amiri'", "'Source Serif 4'", "'Inter'"):
        s = s.replace(k, '"Tajawal"')
    if s != o:
        if 'Tajawal' in s and "@font-face{font-family:'Tajawal'" not in s and 'tajawal' not in s.lower():
            s += FACE
        open(p, 'w', encoding='utf-8').write(s); changed += 1
print('css files changed:', changed)

# ٢) صفحات: inline styles
n = 0
for p in glob.glob(os.path.join(ROOT, '**', '*.html'), recursive=True):
    if '/.git/' in p: continue
    s = open(p, encoding='utf-8').read(); o = s
    for k in KILL:
        s = s.replace('"%s"' % k, "'Tajawal'").replace("'%s'" % k, "'Tajawal'")
    if s != o:
        open(p, 'w', encoding='utf-8').write(s); n += 1
print('html files changed:', n)

# ٣) حجز ارتفاع وحدات الإعلان
res = os.path.join(ROOT, 'assets', 'mobile-fixes-v2.css')
c = open(res, encoding='utf-8').read()
if 'ADS-RESERVE' not in c:
    c += ('\n/* ADS-RESERVE: ارتفاع محجوز لوحدات الإعلان قبل تحميلها */\n'
          'ins.adsbygoogle,.adsbygoogle,[data-ad-slot],[data-ad-client]{display:block;'
          'min-height:250px;width:100%;background:transparent;overflow:hidden}\n'
          '@media(max-width:640px){ins.adsbygoogle,.adsbygoogle,[data-ad-slot],[data-ad-client]{min-height:200px}}\n')
    open(res, 'w', encoding='utf-8').write(c)
    print('ads reserve css added')

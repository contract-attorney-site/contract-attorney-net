# -*- coding: utf-8 -*-
"""تنظيف: حذف ملفات (2) المكررة + تجاوز min-width للجدول + تضييق قاعدة التحميل في البوابة"""
import os, re, glob
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# ١) حذف المكرر
removed = []
for f in glob.glob(os.path.join(ROOT, '**', '*(2)*'), recursive=True):
    if '/.git/' in f or not os.path.isfile(f):
        continue
    os.remove(f); removed.append(os.path.relpath(f, ROOT))
print('removed dups:', len(removed), removed[:10])

# ٢) البوابة: أزرار التحميل الوظيفية مسموحة
gp = os.path.join(ROOT, 'tools', 'gate.py')
g = open(gp, encoding='utf-8').read()
OLD_RE = r'(r"تحميل\s*(النموذج|العقد|وورد|Word|PDF|بي\s*دي\s*إف|الملف|نسخة)|اضغط\s+للتحميل|للتحميل\b|رابط\s+التحميل", "دعوة للتحميل"),'
NEW_RE = r'(r"تحميل\s*(النموذج|العقد|وورد|الملف|نسخة)|اضغط\s+للتحميل|للتحميل\b|رابط\s+التحميل|تحميل\s+مجان", "دعوة للتحميل"),'
if OLD_RE in g:
    g = g.replace(OLD_RE, NEW_RE); open(gp, 'w', encoding='utf-8').write(g); print('gate rule narrowed')
elif NEW_RE in g:
    print('gate rule already narrowed')
else:
    print('WARN gate rule pattern not found')

# ٣) جدول المعاينة: سحب أفقي فعلي
OLD = '.cb-previewbox table.cb-t{min-width:420px;width:100%;table-layout:auto}'
NEW = ('.cb-previewbox{overflow-x:auto;-webkit-overflow-scrolling:touch}\n'
       '  .cb-previewbox table.cb-t{min-width:420px!important;width:max-content;max-width:none;table-layout:auto}')
pages = ['contract-builder.html', 'residential-lease-builder.html', 'commercial-lease-builder.html',
         'construction-supervision-builder.html', 'engineering-consultancy-builder.html',
         'equipment-rental-builder.html', 'legal-fees-builder.html']
n = 0
for pg in pages:
    p = os.path.join(ROOT, pg)
    if not os.path.exists(p):
        print('missing', pg); continue
    s = open(p, encoding='utf-8').read()
    if 'min-width:420px!important' in s:
        continue
    if OLD in s:
        s = s.replace(OLD, NEW); open(p, 'w', encoding='utf-8').write(s); n += 1
    else:
        print('rule not found in', pg)
print('pages patched:', n)

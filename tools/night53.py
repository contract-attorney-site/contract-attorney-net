# -*- coding: utf-8 -*-
"""الرئيسية: الخانة الرابعة = ١٠٠٪ / الدفع بعد الاستلام والقبول · توحيد شريط التنقل في كل الموقع · تصحيح ٢٠ -> ١٧"""
import os, re, glob
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B = 'https://arabiccontracts.com'
NAV = [('الرئيسية', B + '/'), ('الخدمات', B + '/services/'), ('الشرح', B + '/explained/'),
       ('المقالات', B + '/articles/'), ('البنود', B + '/clauses/'), ('المكتبة', B + '/legal/'),
       ('الأسئلة', B + '/asila.html'), ('تواصل', B + '/contact.html')]
STD = tuple(t for t, _ in NAV)

# ١) الرئيسية
p = os.path.join(ROOT, 'index.html')
s = open(p, encoding='utf-8').read()
old_stat = ('<div class="stat-item"><div class="stat-number">١٧</div>'
            '<div class="stat-label">خدمة تعاقدية</div></div>')
new_stat = ('<div class="stat-item"><div class="stat-number">١٠٠٪</div>'
            '<div class="stat-label">الدفع بعد الاستلام والقبول</div></div>')
if old_stat in s:
    s = s.replace(old_stat, new_stat)
    print('stat 4 replaced')
else:
    print('WARN stat markup not found')

before20 = s.count('٢٠ خدمة تعاقدية')
s = s.replace('٢٠ خدمة تعاقدية', '١٧ خدمة تعاقدية')
print('20->17 occurrences:', before20)
open(p, 'w', encoding='utf-8').write(s)

# ٢) توحيد شريط التنقل في الهيدر لكل صفحة
changed = 0
for f in glob.glob(os.path.join(ROOT, '**', '*.html'), recursive=True):
    if '/.git/' in f:
        continue
    t = open(f, encoding='utf-8').read()
    h = re.search(r'<header\b.*?</header>', t, re.S)
    if not h:
        continue
    n = re.search(r'<nav\b[^>]*>(.*?)</nav>', h.group(0), re.S)
    if not n:
        continue
    items = tuple(re.findall(r'>([^<>]{2,30})</a>', n.group(1)))
    if items == STD:
        continue
    cls = re.search(r'<a\b[^>]*class="([^"]*)"', n.group(1))
    cattr = ' class="%s"' % cls.group(1) if cls else ''
    inner = ''.join('<a href="%s"%s>%s</a>' % (u, cattr, txt) for txt, u in NAV)
    newnav = n.group(0)[:n.start(1) - n.start(0)] + inner + n.group(0)[n.end(1) - n.start(0):]
    t2 = t[:h.start()] + h.group(0).replace(n.group(0), newnav) + t[h.end():]
    open(f, 'w', encoding='utf-8').write(t2)
    changed += 1
print('nav unified in', changed, 'pages')

# -*- coding: utf-8 -*-
"""أوامر المالك ٢٥ ديسمبر: لا «مجاني» ولا «تحميل» في أي نص · النماذج للقراءة فقط · كيكر الرئيسية."""
import os, re, glob

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
st = {'kicker': 0, 'dl': 0, 'news': 0, 'words': 0}

def pages():
    for p in glob.glob(ROOT + '/**/*.html', recursive=True):
        rel = os.path.relpath(p, ROOT)
        if rel.startswith('assets/') or rel.startswith('.git'):
            continue
        yield p

for path in pages():
    s = open(path, encoding='utf-8').read(); o = s
    # ١) كيكر الرئيسية
    s = s.replace('<span class="section-kicker">مكتبة العقود المجانية</span>',
                  '<span class="section-kicker">نماذج للقراءة فقط</span>')
    if s != o: st['kicker'] += 1
    # ٢) أزرار التحميل ← قراءة فقط
    def fix_dl(m):
        blk = m.group(0)
        href = re.search(r'href="([^"]+)"', blk)
        if not href:
            return ''
        return ('<div class="ac-dl" role="group" aria-label="قراءة النموذج">'
                '<a class="ac-btn ac-btn--primary" href="%s" target="_blank" rel="noopener">'
                '<span>اقرأ النموذج كاملًا</span></a></div>' % href.group(1))
    s2 = re.sub(r'<div class="ac-dl"[^>]*>.*?</div>', fix_dl, s, flags=re.S)
    if s2 != s: st['dl'] += 1; s = s2
    # ٣) سطر النشرة
    s2 = re.sub(r'<!--newsletter-line:start-->.*?<!--newsletter-line:end-->', '', s, flags=re.S)
    if s2 != s: st['news'] += 1; s = s2
    # ٤) كلمات
    for a, b in [('مجانًا · بدون تسجيل', 'قراءة فقط'),
                 ('مجانًا — بدون حساب', 'قراءة فقط'),
                 ('مجانًا', 'للقراءة'),
                 ('مجانا', 'للقراءة'),
                 ('بدون تسجيل', 'قراءة فقط'),
                 ('تحميل Word', 'قراءة'),
                 ('تحميل PDF', 'قراءة'),
                 ('تحميل النموذج', 'قراءة النموذج'),
                 ('تحميل وورد وبي دي إف', 'قراءة النموذج'),
                 ('للتحميل', 'للقراءة'),
                 ('اضغط للتحميل', 'اقرأ النموذج')]:
        if a in s:
            s = s.replace(a, b); st['words'] += 1

    # ٤ب) صياغات ترويجية للمجاني/التحميل ← صياغة قراءة فقط
    for a, b in [('الكتالوج المجاني', 'دليل النماذج'),
                 ('الكتالوج المجانى', 'دليل النماذج'),
                 ('النماذج المجانية', 'النماذج المتاحة للقراءة'),
                 ('نماذج مجانية', 'نماذج للقراءة'),
                 ('نموذج مجاني', 'نموذج للقراءة'),
                 ('مجاني وقراءة فقط', 'للقراءة فقط'),
                 ('مجانى وقراءة فقط', 'للقراءة فقط'),
                 ('مجاني وقراءة', 'للقراءة فقط'),
                 ('بدون حساب ولا دفع', 'بلا حساب ولا دفع'),
                 ('بدون حساب وبدون بريد', 'بلا حساب وبلا بريد'),
                 ('بدون حساب ولا بريد', 'بلا حساب ولا بريد'),
                 ('وبدون حساب', 'وبلا حساب'),
                 ('بدون تسجيل', 'قراءة مباشرة'),
                 ('تحميل النماذج على الموقع مجاني', 'نماذج الموقع متاحة'),
                 ('التحميل مجاني وبدون حساب', 'النماذج متاحة بلا حساب'),
                 ('التحميل مجانى وبدون حساب', 'النماذج متاحة بلا حساب'),
                 ('التحميل مجاني', 'الاطلاع متاح'),
                 ('التحميل مجانى', 'الاطلاع متاح')]:
        if a in s:
            s = s.replace(a, b); st['words'] += 1
    if s != o:
        open(path, 'w', encoding='utf-8').write(s)
print(st)
# إزالة الملفات المكررة بالغلط من الرفع
import glob as _g
for f in _g.glob(os.path.join(ROOT, 'tools', '*(*).py')) + _g.glob(os.path.join(ROOT, '*(*).html')):
    os.remove(f); print('removed', os.path.basename(f))

# ٥) إضافة الكلمات المحظورة لبوابة الفحص
g = os.path.join(ROOT, 'tools', 'gate.py')
src = open(g, encoding='utf-8').read()
if 'دعوة لنماذج مجانية' not in src:
    add = ('    (r"الكتالوج\\s+المجاني|نماذج?\\s+مجان(ي|ية)|مجاني\\s+وقراءة|النماذج\\s+المجانية|بدون\\s+تسجيل|بدون\\s+حساب|مجان(ًا|اً)\\s*·", "دعوة لنماذج مجانية"),\n'
           '    (r"تحميل\\s*(النموذج|العقد|وورد|Word|PDF|بي\\s*دي\\s*إف|الملف|نسخة)|اضغط\\s+للتحميل|للتحميل\\b|رابط\\s+التحميل", "دعوة للتحميل"),\n')
    src = src.replace('    (r"عبد\\s*العزيز|عبدالعزيز|abdelaziz", "اسم المالك"),',
                      add + '    (r"عبد\\s*العزيز|عبدالعزيز|abdelaziz", "اسم المالك"),')
    open(g, 'w', encoding='utf-8').write(src)
    print('gate banned added')

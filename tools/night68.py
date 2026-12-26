# -*- coding: utf-8 -*-
"""حذف قسم «نماذج من أعمالنا» من الرئيسية (أمر المالك ٢٦ ديسمبر ٨:٠٥م)"""
import os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
p = os.path.join(ROOT, 'index.html')
s = open(p, encoding='utf-8').read()
o = s
# ١) القسم كامل
m = re.search(r'\s*<!--\s*٩\.\s*نماذج من أعمالنا[^>]*-->\s*<section class="section" id="samples">.*?</section>', s, re.S)
if not m:
    m = re.search(r'\s*<section class="section" id="samples">.*?</section>', s, re.S)
if m:
    s = s[:m.start()] + s[m.end():]
    print('section removed')
else:
    print('WARN section not found')
# ٢) روابط داخلية بتشاور عليه
s = re.sub(r'\s*<a\b[^>]*href="#samples"[^>]*>.*?</a>', '', s, flags=re.S)
# ٣) CSS بقى غير مستخدم
def drop_rules(css):
    out = []
    for block in re.finditer(r'([^{}]+)\{([^{}]*)\}', css):
        sel = block.group(1).strip().split('\n')[-1].strip()
        if sel and all(('.samples-grid' in part or '.sample-card' in part) for part in sel.split(',')):
            continue
        out.append(block.group(0))
    return ''.join(out)
m2 = re.search(r'<style>(.*?)</style>', s, re.S)
if m2 and ('.samples-grid' in m2.group(1) or '.sample-card' in m2.group(1)):
    newcss = drop_rules(m2.group(1))
    s = s[:m2.start(1)] + newcss + s[m2.end(1):]
    print('css rules dropped')
if s != o:
    open(p, 'w', encoding='utf-8').write(s)
print('samples refs left:', s.count('samples'))

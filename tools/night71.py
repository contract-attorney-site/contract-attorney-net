# -*- coding: utf-8 -*-
"""قائمة الموبايل في الرئيسية: نفس عناصر قائمة الموقع، بدون زر CTA (أمر المالك)"""
import os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
p = os.path.join(ROOT, 'index.html')
s = open(p, encoding='utf-8').read()
NEW = ('<nav class="mobile-nav" id="mobile-nav" hidden>\n'
       '<a href="https://arabiccontracts.com/">الرئيسية</a>\n'
       '<a href="https://arabiccontracts.com/services/">الخدمات</a>\n'
       '<a href="https://arabiccontracts.com/articles/">المقالات</a>\n'
       '<a href="https://arabiccontracts.com/asila.html">الأسئلة</a>\n'
       '<a href="https://arabiccontracts.com/contact.html">تواصل</a>\n\n</nav>')
s2, n = re.subn(r'<nav class="mobile-nav" id="mobile-nav" hidden>.*?</nav>', NEW, s, count=1, flags=re.S)
if n:
    open(p, 'w', encoding='utf-8').write(s2)
print('drawer updated:', n)

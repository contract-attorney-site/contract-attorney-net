# -*- coding: utf-8 -*-
"""night78 — أمر المالك ٢٦ ديسمبر: حذف شريط «أقسام الموقع» (ac-sections) من كل الصفحات.

ما يفعله السكربت (idempotent):
- يشيل عنصر <nav class="ac-sections"> بالكامل من كل ملفات HTML (٣٧٤ صفحة كانت فيه).
- الشريط كان: المقالات · القانون المدني · قانون العمل · خريطة الموقع · كل الخدمات.
- الفوتر لم يُلمس. /map.html لسه موصول من فوتر ٣٢٢ صفحة، فمش يتيم.
- CSS الخاص بـ.ac-sections اتساب مكانه في index.html (كود ميت غير ضار) عشان مفيش تعديل زيادة.
"""
import re, glob

STRIP = re.compile(r'[ \t]*<nav class="ac-sections".*?</nav>[ \t]*\n?', re.S)

def main():
    n = 0
    for f in glob.glob('**/*.html', recursive=True):
        s = open(f, encoding='utf-8').read()
        if '<nav class="ac-sections"' not in s:
            continue
        s2 = STRIP.sub('', s)
        if s2 != s:
            open(f, 'w', encoding='utf-8').write(s2)
            n += 1
    print('stripped from', n, 'files')

if __name__ == '__main__':
    main()

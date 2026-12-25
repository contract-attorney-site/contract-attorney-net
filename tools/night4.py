# -*- coding: utf-8 -*-
"""نشر تصميم الرئيسية v1 من index_new.html + إصلاحات أوامر المالك."""
import os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = os.path.join(ROOT, 'index_new.html')
s = open(src, encoding='utf-8').read()
s = s.replace('<h3>خبرة تتجاوز ٢٠ سنة</h3>', '<h3>خبرة +٢٠ سنة</h3>')
s = s.replace('بخبرة تتجاوز عشرين عامًا في العمل التعاقدي', 'بخبرة +٢٠ سنة في العمل التعاقدي')
s = re.sub(r'\s*<div class="reviews-stats">.*?</div>\s*</div>', '\n                    </div>', s, count=1, flags=re.S)
bad = ['خمسات', 'مستقل', 'السعودي', 'الخليج', '١٢٥١', 'تحميل', 'بدون تسجيل', '٤٩٠']
left = {b: s.count(b) for b in bad if s.count(b)}
print('forbidden_left=', left)
if left:
    raise SystemExit('منع النشر: مخالفات باقية %s' % left)
open(os.path.join(ROOT, 'index.html'), 'w', encoding='utf-8').write(s)
os.remove(src)
print('index.html replaced, bytes=%d' % len(s.encode()))

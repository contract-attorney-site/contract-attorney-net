# -*- coding: utf-8 -*-
"""زر واتساب الكبير كان href="#contact" + إضافة زر X للحساب المتحقق فقط."""
import os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
p = os.path.join(ROOT, 'index.html')
s = open(p, encoding='utf-8').read(); o = s

# ١) واتساب: رابط حقيقي
s = s.replace('<a href="#contact" class="btn-whatsapp-lg"',
              '<a href="https://wa.me/201094475294" target="_blank" rel="noopener" class="btn-whatsapp-lg"')

# ٢) زر X للحساب المتحقق
if 'x.com/contractattorny' not in s:
    xbtn = ('<a href="https://x.com/contractattorny" target="_blank" rel="noopener" aria-label="حساب X" '
            'style="display:inline-flex;align-items:center;justify-content:center;width:56px;height:56px;'
            'border-radius:50%;background:var(--navy);color:#fff;margin-inline-start:12px;text-decoration:none">'
            '<svg width="24" height="24" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">'
            '<path d="M18.9 2H22l-7.6 8.7L23.3 22h-6.9l-5.4-6.9L4.8 22H1.7l8.1-9.3L1 2h7.1l4.9 6.3L18.9 2zm-1.1 18h1.7L6.3 3.8H4.5L17.8 20z"/></svg></a>')
    # ضع الزر بعد زر واتساب الكبير
    m = re.search(r'<a[^>]*class="btn-whatsapp-lg"[^>]*>.*?</a>', s, re.S)
    if m:
        s = s[:m.end()] + '\n' + xbtn + s[m.end():]
        print('X button added')
    else:
        print('whatsapp button not found')
else:
    print('X button exists')

if s != o:
    open(p, 'w', encoding='utf-8').write(s)
    print('index.html updated')

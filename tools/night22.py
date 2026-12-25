# -*- coding: utf-8 -*-
"""صفحة الخصوصية: مطابقة النص لما هو موجود فعلًا (لا إعلانات ولا تحليلات خارجية) + إزالة التكرار."""
import os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B = 'https://arabiccontracts.com'
P = os.path.join(ROOT, 'privacy.html')
s = open(P, encoding='utf-8').read(); o = s

OLD1 = ('والموقع نفسه يستخدم أدوات إعلانات (Google AdSense وAdsterra) وأدوات تحليلات '
        '(Microsoft Clarity وCounter.dev وGoatCounter)، وكلها تضع كوكيز وتجمع بيانات زيارات مجمّعة '
        'مثل الصفحات المزارة ومدة الزيارة ونوع الجهاز، دون أن نطّلع على بيانات شخصية محددة من خلالها.')
NEW1 = ('والموقع لا يستخدم أدوات إعلانات ولا أدوات تحليلات خارجية، ولا يضع كوكيز تتبّع تسويقي. '
        'الكوكيز المستخدمة محلية فقط لتذكّر موافقتك على تنبيه الكوكيز ولحفظ تفضيلات العرض، '
        'ولا تُرسل إلى أي طرف ثالث.')
s = s.replace(OLD1, NEW1)
# أي ذكر متبقٍّ لأدوات أُزيلت
for name in ('Google AdSense', 'AdSense', 'Adsterra', 'Microsoft Clarity', 'Clarity', 'Counter.dev', 'GoatCounter'):
    s = s.replace(name + ' و', '').replace(' و' + name, '').replace(name, '')
s = re.sub(r'أدوات الإعلانات\s*\(\s*\)', 'أدوات الإعلانات', s)
s = re.sub(r'\s{2,}', ' ', s)
if s != o:
    open(P, 'w', encoding='utf-8').write(s)
    print('privacy.html updated; leftovers:', [n for n in ('AdSense','Adsterra','Clarity','GoatCounter','Counter.dev') if n in s])
else:
    print('privacy.html: no change')

# /privacy/ تتحول لتحويل دائم للصفحة الأساسية (منع التكرار)
P2 = os.path.join(ROOT, 'privacy', 'index.html')
RED = """<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8">
<title>سياسة الخصوصية</title>
<link rel="canonical" href="%s/privacy.html">
<meta http-equiv="refresh" content="0; url=%s/privacy.html">
<meta name="robots" content="noindex,follow">
</head><body><p>انتقل إلى <a href="%s/privacy.html">سياسة الخصوصية</a>.</p>
<script>location.replace("%s/privacy.html");</script></body></html>""" % (B, B, B, B)
cur = open(P2, encoding='utf-8').read() if os.path.exists(P2) else ''
if 'url=%s/privacy.html' % B not in cur:
    open(P2, 'w', encoding='utf-8').write(RED)
    print('privacy/index.html -> redirect')
else:
    print('privacy/index.html already redirect')

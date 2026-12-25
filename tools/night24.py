# -*- coding: utf-8 -*-
"""تصحيح نصوص الخصوصية: لا إعلانات ولا تحليلات خارجية + توحيد /privacy/."""
import os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B = 'https://arabiccontracts.com'
P = os.path.join(ROOT, 'privacy.html')
s = open(P, encoding='utf-8').read(); o = s
REP = [
 ('نعم، عبر أدوات الإعلانات وأدوات التحليلات ()، ويمكنك ضبط الكوكيز من إعدادات متصفحك أو من إعدادات إعلانات جوجل، أو من إعدادات الكوكيز في الموقع.',
  'نعم، لكنها محلية فقط: كوكي لتذكّر موافقتك على تنبيه الكوكيز، وكوكي لحفظ تفضيلات العرض. ويمكنك حذفها من إعدادات متصفحك في أي وقت، والموقع يظل يعمل بدونها.'),
 ('أما داخل الموقع فتضع أدوات الإعلانات والتحليلات كوكيز وتجمع بيانات زيارات مجمّعة، موضحة في البند ٧.',
  'أما داخل الموقع فلا تضع أدوات إعلانات ولا تحليلات خارجية، والكوكيز المستخدمة محلية فقط كما هو موضح في البند ٧.'),
 ('ويستخدم أدوات إعلانات: ، وأدوات تحليلات: . هذه الأدوات تضع كوكيز خاصة بها وتجمع بيانات مجمّعة عن الزيارات (الصفحات، المدة، نوع الجهاز، البلد التقريبي) لأغراض القياس وعرض الإعلانات، ولا تصل إلى محتوى رسائلك أو مستنداتك.',
  'ولا يستخدم أدوات إعلانات ولا أدوات تحليلات خارجية، ولا يضع كوكيز تتبّع. والكوكيز المحلية لا تصل إلى محتوى رسائلك أو مستنداتك.'),
 ('يستخدم الموقع لعرض إعلانات، وقد تستخدم جوجل كوكيز لعرض إعلانات مبنية على زياراتك لموقعنا ومواقع أخرى. يمكنك تعطيل الكوكيز من إعدادات المتصفح أو من إعدادات إعلانات جوجل، مع العلم أن التعطيل قد يؤثر في عرض بعض العناصر.',
  'لا يعرض الموقع إعلانات ولا يشارك بيانات الزيارات مع شبكات إعلانية. ويمكنك تعطيل الكوكيز من إعدادات المتصفح، والموقع يظل يعمل.'),
 ('وأدوات التحليل والإعلانات ترى بيانات مجمّعة عن الزيارات لا محتوى رسائلك.',
  'ولا تُشارك بيانات الزيارات مع أي أداة تحليل خارجية.'),
]
for a, b in REP:
    if a in s:
        s = s.replace(a, b); print('fixed:', a[:40])
    else:
        print('MISS :', a[:40])
if s != o:
    open(P, 'w', encoding='utf-8').write(s)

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
    open(P2, 'w', encoding='utf-8').write(RED); print('privacy/index.html -> redirect')
else:
    print('privacy/index.html already redirect')

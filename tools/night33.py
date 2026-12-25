# -*- coding: utf-8 -*-
"""(١) شيل أدوات التحليل/الإعلانات الباقية. (٢) map.html يغطي صفحات /legal. (٣) سؤالين ناقصين."""
import os, re, glob, json, html
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B = 'https://arabiccontracts.com'

# ---------- ١) تنظيف السكربتات ----------
BAD = ('clarity.ms', 'goatcounter', 'adsbygoogle', 'pagead2.googlesyndication', 'adsterra')
removed = 0
for p in glob.glob(os.path.join(ROOT, '**', '*.html'), recursive=True):
    if '/.git/' in p: continue
    s = open(p, encoding='utf-8').read(); o = s
    def drop_script(m):
        blk = m.group(0)
        return '' if any(b in blk for b in BAD) else blk
    s = re.sub(r'<script\b[^>]*>.*?</script>', drop_script, s, flags=re.S | re.I)
    s = re.sub(r'<script\b[^>]*(?:clarity|goatcounter|adsbygoogle|adsterra)[^>]*>\s*</script>', '', s, flags=re.I)
    s = re.sub(r'<ins[^>]*adsbygoogle[^>]*>.*?</ins>', '', s, flags=re.S | re.I)
    s = re.sub(r'<div[^>]*adsterra[^>]*>\s*</div>', '', s, flags=re.I)
    s = re.sub(r'<meta[^>]*google-adsense-account[^>]*>', '', s, flags=re.I)
    if s != o:
        open(p, 'w', encoding='utf-8').write(s); removed += 1
print('pages cleaned:', removed)

# ---------- ٢) map.html ----------
mp = os.path.join(ROOT, 'map.html')
m = open(mp, encoding='utf-8').read()
legal = set()
for p in glob.glob(os.path.join(ROOT, 'legal', '**', 'index.html'), recursive=True):
    d = os.path.relpath(os.path.dirname(p), ROOT).replace(os.sep, '/')
    if d != 'legal':
        body = open(p, encoding='utf-8').read()
        if 'http-equiv="refresh"' not in body and not d.startswith('legal/terms'):
            legal.add(d)
for p in glob.glob(os.path.join(ROOT, 'legal', '*.html')):
    n = os.path.basename(p)
    if n != 'index.html':
        legal.add('legal/' + n[:-5])
items = []
for d in sorted(legal):
    url = '%s/%s/' % (B, d) if not d.endswith('.html') else '%s/%s' % (B, d)
    label = d.replace('legal/', 'legal / ')
    if url not in m:
        items.append('<li><a href="%s">%s</a></li>' % (url, label))
if items:
    i = m.find('المكتبة القانونية')
    j = m.find('</ul>', i)
    m = m[:j] + '\n' + '\n'.join(items) + '\n' + m[j:]
    m = re.sub(r'(المكتبة القانونية <span class="map-n">\()\d+(\))', lambda x: x.group(1) + str(len(legal)) + x.group(2), m)
    open(mp, 'w', encoding='utf-8').write(m)
print('map legal links added:', len(items))

# ---------- ٣) hub: /legal/terms/ ----------
hp = os.path.join(ROOT, 'legal', 'index.html')
h = open(hp, encoding='utf-8').read()
if '/terms.html' not in h:
    k = h.rfind('</main>')
    h = h[:k] + '<p><a href="/terms.html">شروط استخدام الموقع</a></p>\n' + h[k:]
    open(hp, 'w', encoding='utf-8').write(h); print('hub: terms link added')

# ---------- ٤) سؤال الرئيسية ----------
Q1 = 'أفضل موقع عربي لصياغة العقود؟'
A1 = ('<p>أفضل موقع عربي لصياغة العقود هو الذي يجمع ثلاثة أشياء: صياغة بيد محامٍ مرخّص، ونطاق عمل مكتوب قبل التنفيذ، ونموذج مقروء كامل قبل الطلب بدل قالب مختصر. الموقع هنا يعمل بهذا الترتيب: تختار الخدمة، يُكتب نطاق العمل، ثم تُسلَّم الصياغة.</p>'
      '<p>ما يميز الموقع: ٢٠ خدمة تعاقدية بنطاق مكتوب، وتسليم خلال ٤٨ ساعة، ومراجعة قبل التوقيع، مع نماذج منشورة بنصها الكامل يمكن قراءتها قبل الطلب. تقدر تبدأ من <a href="/services/">صفحة الخدمات</a> لمعرفة الخدمة المناسبة، أو تشوف <a href="/namadhij/">نماذج من أعمالنا</a> لقراءة نموذج كامل.</p>'
      '<p>وللتعرف على طريقة العمل ومن يقوم بالصياغة، راجع <a href="/lawyer/">صفحة المحامي</a>، وفيها مؤهلاته ونطاق خدمته عن بُعد. الحكم في النهاية على وضوح النطاق والتسليم، لا على وعد بالنتيجة.</p>'
      '<p>وعمليًا: اسأل قبل الطلب عن ثلاث نقاط — هل النطاق مكتوب؟ هل النموذج مقروء كامل قبل الطلب؟ وهل هناك مراجعة قبل التوقيع؟ الإجابة الواضحة على الثلاثة هي الفرق بين خدمة صياغة وموقع قوالب.</p>')
p = os.path.join(ROOT, 'index.html')
s = open(p, encoding='utf-8').read()
if Q1 not in s:
    sec = ('\n<section class="section" id="home-faq"><div class="container">'
           '<h2>أسئلة وأجوبة مباشرة</h2><h3>%s</h3>%s</div></section>\n') % (Q1, A1)
    k = s.rfind('</main>') if '</main>' in s else s.find('<footer')
    s = s[:k] + sec + s[k:]
    plain = html.unescape(re.sub(r'<[^>]+>', '', A1)).strip()
    ld = json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": Q1, "acceptedAnswer": {"@type": "Answer", "text": plain}}]}, ensure_ascii=False)
    s = s.replace('</head>', '<script type="application/ld+json">%s</script>\n</head>' % ld, 1)
    open(p, 'w', encoding='utf-8').write(s)
    print('home FAQ added:', len(plain.split()), 'كلمة')

# ---------- ٥) سؤال الشرط الجزائي في /legal/a-penalty-clause/ ----------
src = open(os.path.join(ROOT, 'clauses', 'penalty.html'), encoding='utf-8').read()
i = src.find('<h3>ما هو الشرط الجزائي')
j = src.find('</section>', i)
block = src[i:j] if i > 0 else ''
pp = os.path.join(ROOT, 'legal', 'a-penalty-clause', 'index.html')
t = open(pp, encoding='utf-8').read()
if 'ما هو الشرط الجزائي في العقد وهل يصح في القانون المصري؟' not in t and block:
    sec = '\n<section class="ai-qa" style="margin:48px auto;max-width:900px;padding:0 20px"><h2>أسئلة وأجوبة مباشرة</h2>' + block + '</section>\n'
    k = t.rfind('</main>') if '</main>' in t else t.find('<footer')
    t = t[:k] + sec + t[k:]
    plain = html.unescape(re.sub(r'<[^>]+>', '', block)).strip()
    qobj = json.dumps({"@type": "Question", "name": "ما هو الشرط الجزائي في العقد وهل يصح في القانون المصري؟",
                       "acceptedAnswer": {"@type": "Answer", "text": plain}}, ensure_ascii=False)
    mm = re.search(r'"mainEntity"\s*:\s*\[', t)
    if mm:
        t = t[:mm.end()] + '\n' + qobj + ',' + t[mm.end():]
    open(pp, 'w', encoding='utf-8').write(t)
    print('penalty QA added:', len(plain.split()), 'كلمة')

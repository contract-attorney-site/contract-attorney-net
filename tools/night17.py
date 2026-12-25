# -*- coding: utf-8 -*-
"""صفحة عقد إدارة حسابات التواصل: جداول HTML حقيقية + تخطيط عمودين بفهرس محتويات."""
import os, re, html, zipfile
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B = 'https://arabiccontracts.com'
SRC = os.path.join(ROOT, 'store-assets', 'files', 'social-media-management.docx')
z = zipfile.ZipFile(SRC)
x = z.read('word/document.xml').decode('utf-8')
body = x[x.find('<w:body>'):x.find('</w:body>')]

def cell_text(xml):
    return html.unescape(''.join(re.findall(r'<w:t(?:\s[^>]*)?>(.*?)</w:t>', xml, flags=re.S))).strip()

items = []  # (kind, payload)
i = 0
while i < len(body):
    if body.startswith('<w:tbl>', i) or body.startswith('<w:tbl ', i):
        depth, j = 0, i
        tok = re.compile(r'<w:tbl[ >]|</w:tbl>')
        while True:
            m2 = tok.search(body, j)
            if not m2:
                j = len(body); break
            if m2.group(0).startswith('</'):
                depth -= 1; j = m2.end()
                if depth == 0: break
            else:
                depth += 1; j = m2.end()
        tbl = body[i:j]
        rows = []
        for tr in re.findall(r'<w:tr[ >].*?</w:tr>', tbl, flags=re.S):
            cells = [cell_text(tc) for tc in re.findall(r'<w:tc>.*?</w:tc>', tr, flags=re.S)]
            if any(c for c in cells): rows.append(cells)
        if rows: items.append(('tbl', rows))
        i = j
    elif body.startswith('<w:p ', i) or body.startswith('<w:p>', i):
        j = body.find('</w:p>', i)
        p = body[i:j + 6] if j > 0 else body[i:]
        t = cell_text(p)
        if t: items.append(('p', t))
        i = j + 6 if j > 0 else len(body)
    else:
        i += 1

parts, toc = [], []
for kind, payload in items:
    if kind == 'tbl':
        head = payload[0]
        rows = payload[1:] if len(payload) > 1 else []
        th = ''.join('<th>%s</th>' % html.escape(c) for c in head)
        trs = []
        for r in rows:
            tds = ''.join('<td data-label="%s">%s</td>' % (html.escape(head[k] if k < len(head) else ''), html.escape(c))
                          for k, c in enumerate(r))
            trs.append('<tr>%s</tr>' % tds)
        parts.append('<div class="doc-table-wrap"><table class="doc-table"><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>' % (th, ''.join(trs)))
    else:
        t = payload
        short = len(t) < 70 and not t.endswith('.') and not t.endswith(':') and '..' not in t
        if short and ('عقد' in t or re.match(r'^(البند|المادة|أولًا|ثانيًا|ثالثًا|رابعًا|خامسًا|سادسًا|سابعًا|ثامنًا|تاسعًا|عاشرًا|حادي عشر|ثاني عشر|ثالث عشر|رابع عشر)', t)):
            hid = 'h%d' % (len(toc) + 1)
            toc.append((hid, t))
            parts.append('<h2 id="%s">%s</h2>' % (hid, html.escape(t)))
        else:
            parts.append('<p>%s</p>' % html.escape(t))

TOC = ''.join('<a href="#%s">%s</a>' % (h, html.escape(t[:48])) for h, t in toc)
PAGE = """<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>عقد إدارة حسابات التواصل الاجتماعي — نص كامل للقراءة | محامي عقود</title>
<meta name="description" content="نص عقد إدارة حسابات التواصل الاجتماعي كاملًا للقراءة: الأطراف، الصلاحيات، المحتوى، التقارير، السرية، والمدة. قراءة فقط بلا تحميل.">
<link rel="canonical" href="%s/namadhij/social-media-management.html">
<meta name="robots" content="index,follow">
<link rel="stylesheet" href="%s/assets/css/style.css?v=20261225g">
<style>
.doc-wrap{max-width:1240px;margin:0 auto;padding:22px 18px 70px}
.doc-top{display:flex;justify-content:space-between;align-items:center;gap:12px;margin-bottom:16px;flex-wrap:wrap}
.doc-top a{color:#12263A;font-weight:700;text-decoration:none}
.doc-note{background:#F6F2EA;border:1px solid rgba(18,38,58,.1);border-radius:12px;padding:14px 16px;margin:0 0 20px;font-size:15px;line-height:1.8;color:#2C3A4E}
.doc-grid{display:grid;grid-template-columns:1fr;gap:26px;align-items:start}
@media(min-width:1000px){.doc-grid{grid-template-columns:280px 1fr;gap:34px}
 .doc-toc{position:sticky;top:90px;max-height:calc(100vh - 120px);overflow:auto}}
.doc-toc{background:#FBF9F5;border:1px solid rgba(18,38,58,.1);border-radius:14px;padding:16px 18px}
.doc-toc strong{display:block;font-size:15px;margin-bottom:10px;color:#12263A}
.doc-toc a{display:block;font-size:14px;line-height:1.7;color:#1F4E79;text-decoration:none;padding:3px 0}
.doc-toc a:hover{text-decoration:underline}
.doc-body{min-width:0}
.doc-body p{font-size:16.5px;line-height:2;color:#1F2C3A;margin:0 0 12px;text-align:start}
.doc-body h2{font-size:20px;line-height:1.5;color:#12263A;margin:28px 0 12px;padding-top:12px;border-top:1px solid rgba(18,38,58,.1)}
.doc-table-wrap{overflow-x:auto;margin:12px 0 20px}
.doc-table{width:100%%;border-collapse:collapse;font-size:15px}
.doc-table th,.doc-table td{border:1px solid rgba(18,38,58,.14);padding:10px 12px;text-align:start;vertical-align:top;line-height:1.7}
.doc-table thead th{background:#F6F2EA;color:#12263A;font-weight:700;white-space:nowrap}
.doc-table tbody tr:nth-child(even) td{background:#FCFBF8}
@media(max-width:700px){
 .doc-table thead{display:none}
 .doc-table,.doc-table tbody,.doc-table tr,.doc-table td{display:block;width:100%%}
 .doc-table tr{border:1px solid rgba(18,38,58,.14);border-radius:12px;margin:0 0 12px;overflow:hidden;background:#fff}
 .doc-table td{border:0;border-bottom:1px solid rgba(18,38,58,.08);display:flex;gap:10px;padding:10px 12px}
 .doc-table td:last-child{border-bottom:0}
 .doc-table td:before{content:attr(data-label);font-weight:700;color:#12263A;flex:0 0 44%%;font-size:14px}
 .doc-table tbody tr:nth-child(even) td{background:transparent}
}
</style></head><body>
<div class="doc-wrap">
<div class="doc-top"><a href="%s/samples.html">→ كل النماذج</a><strong>عقد إدارة حسابات التواصل الاجتماعي</strong></div>
<p class="doc-note">هذا نص العقد كاملًا للقراءة فقط، بلا تحميل وبلا تعديل. لطلب نموذج مشابه لوقائعك: <a href="%s/contact.html">تواصل معنا</a>.</p>
<div class="doc-grid">
<aside class="doc-toc"><strong>فهرس العقد</strong>%s</aside>
<div class="doc-body">
%s
</div></div></div>
<nav class="ac-sections" aria-label="أقسام الموقع"><div class="wrap">
<a href="%s/explained/">الشرح القانوني</a><span class="ac-sep">·</span><a href="%s/articles/">المقالات</a><span class="ac-sep">·</span><a href="%s/clauses/">بنود العقود</a><span class="ac-sep">·</span><a href="%s/legal/">المكتبة القانونية</a><span class="ac-sep">·</span><a href="%s/map.html">خريطة الموقع</a></div></nav>
</body></html>""" % (B, B, B, B, TOC, '\n'.join(parts), B, B, B, B, B)
open(os.path.join(ROOT, 'namadhij', 'social-media-management.html'), 'w', encoding='utf-8').write(PAGE)
print('tables=%d headings=%d paragraphs=%d' % (sum(1 for k, _ in items if k == 'tbl'), len(toc), sum(1 for k, _ in items if k == 'p')))

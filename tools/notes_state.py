#!/usr/bin/env python3
"""حالة تطبيق ملاحظات كلود على المقالات — تطبيق على مستوى عقدة النص."""
import io, re, glob, json, os, sys

STATE = 'tools/notes_state.json'
NOTES = '/downloads/legal-meaning-notes.md'
STOP = set('من في على عن إلى مع أن إن ما لا هل ثم أو و التي الذي هذا هذه ذلك كما بين عند قد كان يكون هو هي هم كل بعض غير بعد قبل حتى إذا لكن'.split())
EXCLUDE_TYPES = ('نظام محلي', 'عنوان الصفحة', 'إشارة إلى دولة', 'رقم مادة محلية')

def toks(t):
    t = re.sub(r'[^\w\u0600-\u06FF ]+', ' ', t)
    return [w for w in t.split() if len(w) > 2 and w not in STOP]

def load_notes():
    rows = []
    for line in io.open(NOTES, encoding='utf-8'):
        if line.startswith('|') and line.count('|') >= 6:
            cells = [c.strip() for c in line.strip().strip('|').split('|')]
            if len(cells) >= 5 and cells[0].isdigit():
                rows.append({'id': cells[0], 'article': cells[1], 'type': cells[2], 'cur': cells[3], 'new': cells[4]})
    return rows

def titles():
    t = {}
    for f in glob.glob('articles/*.html'):
        s = io.open(f, encoding='utf-8', errors='surrogateescape').read()
        for m in (re.search(r'<title>([^<]*)', s), re.search(r'<h1[^>]*>([^<]*)', s)):
            if m:
                k = re.sub(r'\s+', ' ', m.group(1).split('—')[0]).strip()
                t.setdefault(k, f)
    return t

def load_state():
    if os.path.exists(STATE):
        return json.load(io.open(STATE, encoding='utf-8'))
    return {}

def save_state(st):
    io.open(STATE, 'w', encoding='utf-8').write(json.dumps(st, ensure_ascii=False, indent=1))

def text_nodes(html):
    """مقاطع النص المرئي فقط (يستثني script/style/ld+json)"""
    masked = list(html)
    for m in re.finditer(r'<(script|style)\b[^>]*>.*?</\1>', html, re.S | re.I):
        for k in range(m.start(), m.end()):
            masked[k] = ' '
    masked = ''.join(masked)
    out = []
    i = 0
    for m in re.finditer(r'<[^>]*>', masked):
        if m.start() > i:
            out.append((i, m.start()))
        i = m.end()
    if i < len(masked):
        out.append((i, len(masked)))
    return [seg for seg in out if html[seg[0]:seg[1]].strip()]

def apply_batch(limit=60):
    notes = load_notes()
    st = load_state()
    tmap = titles()
    done = skipped = pending = 0
    applied_now = []
    for n in notes:
        key = n['id']
        if key in st:
            if st[key]['status'] == 'done': done += 1
            else: skipped += 1
            continue
        if any(k in n['type'] for k in EXCLUDE_TYPES):
            st[key] = {'status': 'excluded', 'why': 'نوع مستثنى'}; skipped += 1; continue
        f = tmap.get(re.sub(r'\s+', ' ', n['article']).strip())
        if not f:
            st[key] = {'status': 'skipped', 'why': 'المقال غير موجود'}; skipped += 1; continue
        if n['new'] and n['new'].strip():
            html = io.open(f, encoding='utf-8', errors='surrogateescape').read()
            nt = set(toks(n['cur']))
            if len(nt) < 4:
                st[key] = {'status': 'skipped', 'why': 'جملة قصيرة'}; skipped += 1; continue
            best = None
            for (a, b) in text_nodes(html):
                seg = html[a:b]
                for sent in re.split(r'(?<=[.!؟:؛])\s+', seg):
                    if len(sent) < 30: continue
                    stk = set(toks(sent))
                    if not stk: continue
                    ov = len(nt & stk) / len(nt)
                    if best is None or ov > best[0]:
                        best = (ov, sent, a, b)
            if best and best[0] >= 0.75:
                ov, sent, a, b = best
                seg = html[a:b]
                new_seg = seg.replace(sent, '' if 'تُحذف' in n['new'] else n['new'], 1)
                if new_seg != seg:
                    html = html[:a] + new_seg + html[b:]
                    io.open(f, 'w', encoding='utf-8', errors='surrogateescape').write(html)
                    st[key] = {'status': 'done', 'article': f, 'ov': round(ov, 2)}; done += 1
                    applied_now.append(key)
                else:
                    st[key] = {'status': 'skipped', 'why': 'لا استبدال'}; skipped += 1
            else:
                st[key] = {'status': 'skipped', 'why': 'لا جملة مطابقة %.2f' % (best[0] if best else 0)}; skipped += 1
        else:
            st[key] = {'status': 'skipped', 'why': 'لا نص مقترح'}; skipped += 1
        if len(applied_now) >= limit:
            save_state(st)
            return done, skipped, len(notes) - done - skipped, applied_now
    save_state(st)
    return done, skipped, len(notes) - done - skipped, applied_now

if __name__ == '__main__':
    limit = int(sys.argv[1]) if len(sys.argv) > 1 else 60
    d, s, p, applied = apply_batch(limit)
    print('done', d, 'skipped', s, 'remaining', p, 'applied_now', len(applied))

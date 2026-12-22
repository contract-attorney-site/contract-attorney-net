#!/usr/bin/env python3
"""docx2blocks.py — يحوّل ملف Word المعتمد إلى بلوكات JSON بلا أي تعديل في النص.

لا يضيف ولا يحذف ولا يعيد صياغة: يقرأ ملف النموذج المنشور (files/*.docx) بالترتيب
ويُخرج قائمة بلوكات (عنوان/فقرة/جدول) كما هي حرفيًا، مع جرد بكل فراغ «........»
وموقعه، حتى تُملأ الفراغات فقط من بيانات المستخدم.

الاستخدام: python3 docx2blocks.py <docx> <out.json>
"""
import json, re, sys
from docx import Document
from docx.table import Table
from docx.text.paragraph import Paragraph
from docx.enum.text import WD_ALIGN_PARAGRAPH

DOTS = re.compile(r'\.{3,}')

def para_meta(p):
    bold = any(r.bold for r in p.runs if r.bold is not None and r.bold)
    sz = None
    for r in p.runs:
        if r.font.size:
            sz = r.font.size.pt
            break
    if sz is None:
        for r in p.runs:
            if r.style and r.style.font and r.style.font.size:
                sz = r.style.font.size.pt
                break
    align = {WD_ALIGN_PARAGRAPH.CENTER: 'center', WD_ALIGN_PARAGRAPH.RIGHT: 'right',
             WD_ALIGN_PARAGRAPH.JUSTIFY: 'both'}.get(p.alignment, None)
    return bold, sz, align

def cell_text(c):
    return c.text.strip()

def convert(path):
    doc = Document(path)
    blocks, blanks = [], []
    ti = 0
    for child in doc.element.body.iterchildren():
        tag = child.tag.split('}')[-1]
        if tag == 'p':
            p = Paragraph(child, doc)
            t = p.text.strip()
            if not t:
                continue
            bold, sz, align = para_meta(p)
            if sz and sz >= 18 and (align == 'center' or not bold):
                blocks.append({'t': 'title', 'x': t})
            elif bold and sz and sz >= 13.5:
                blocks.append({'t': 'h', 'x': t, 'lvl': 3})
            elif bold:
                blocks.append({'t': 'h', 'x': t, 'lvl': 4})
            else:
                blocks.append({'t': 'p', 'x': t, 'b': 1 if bold else 0, 'sz': sz})
            for m in DOTS.finditer(t):
                blanks.append({'kind': 'p', 'block': len(blocks) - 1, 'nth': None,
                               'text': t, 'at': m.start()})
        elif tag == 'tbl':
            tb = Table(child, doc)
            rows = [[cell_text(c) for c in r.cells] for r in tb.rows]
            widths = []
            try:
                for gc in tb._tbl.tblGrid.gridCol_lst:
                    widths.append(int(gc.get('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}w')))
            except Exception:
                widths = []
            head = 0
            if rows:
                first = tb.rows[0]
                if all(any(r.bold for r in c.paragraphs[0].runs if r.bold) for c in first.cells):
                    head = 1
            blocks.append({'t': 'table', 'head': head, 'rows': rows,
                           'widths': widths if len(widths) == len(rows[0]) else []})
            for ri, row in enumerate(rows):
                for ci, val in enumerate(row):
                    for m in DOTS.finditer(val):
                        blanks.append({'kind': 'cell', 'block': len(blocks) - 1,
                                       'table': ti, 'row': ri, 'col': ci,
                                       'label': row[0], 'text': val})
            ti += 1
    return {'blocks': blocks, 'blanks': blanks}

if __name__ == '__main__':
    data = convert(sys.argv[1])
    out = {'title': None, 'blocks': data['blocks'], 'blanks': data['blanks']}
    for b in data['blocks']:
        if b['t'] == 'title':
            out['title'] = b['x']
            break
    json.dump(out, open(sys.argv[2], 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('blocks', len(data['blocks']), 'blanks', len(data['blanks']))

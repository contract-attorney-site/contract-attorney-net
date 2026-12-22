#!/usr/bin/env python3
"""build-data.py — يبني assets/<id>-data.js من ملف Word المعتمد + خريطة الفراغات.

القاعدة الحاكمة: لا يُضاف نص قانوني ولا يُحذف. كل ما يفعله السكربت:
  ١) يقرأ النموذج المنشور (files/*.docx) بلوكات كما هي.
  ٢) يضع رموز {{...}} مكان الفراغات المعرَّفة فقط في خريطة العقد.
  ٣) يكتب ملف البيانات الذي يستهلكه المولّد.

الاستخدام: python3 build-data.py contracts/<id>.json
"""
import json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))

def load_docx_blocks(path):
    tmp = '/tmp/_blocks.json'
    subprocess.run([sys.executable, os.path.join(HERE, 'docx2blocks.py'), path, tmp], check=True,
                   stdout=subprocess.DEVNULL)
    return json.load(open(tmp, encoding='utf-8'))

def main(cfg_path):
    cfg = json.load(open(cfg_path, encoding='utf-8'))
    docx = os.path.join(ROOT, cfg['source'])
    data = load_docx_blocks(docx)
    blocks = data['blocks']

    # ١) استبدالات نصية داخل الفقرات (فراغات فقط)
    for find, repl in cfg.get('text', []):
        hits = 0
        for b in blocks:
            if b['t'] in ('p', 'h', 'title') and find in b['x']:
                b['x'] = b['x'].replace(find, repl)
                hits += 1
        if not hits:
            raise SystemExit('نص غير موجود في الملف: ' + find[:60])

    # ٢) استبدالات داخل خلايا الجداول
    tables = [i for i, b in enumerate(blocks) if b['t'] == 'table']
    for cell in cfg.get('cells', []):
        ti, ri, ci, repl = cell
        b = blocks[tables[ti]]
        old = b['rows'][ri][ci]
        b['rows'][ri][ci] = repl
        if old and '....' not in old and old.strip():
            raise SystemExit('الخلية ليست فراغًا: %s' % old)

    out = {
        'id': cfg['id'],
        'title': cfg.get('title') or data.get('title'),
        'fileBase': cfg.get('fileBase') or cfg.get('title'),
        'source': cfg['source'],
        'labels': cfg.get('labels', {}),
        'cover': cfg.get('cover', {}),
        'blocks': blocks,
    }
    js = ('/* assets/%s-data.js — نص «%s» كما هو في %s، بلوكات بالترتيب، '
          'والفراغات وحدها صارت رموزًا تُملأ. لا يُحرَّر يدويًا: يُولَّد بـ .github/internal/builder/build-data.py */\n'
          'window.CB_DATA = %s;\n') % (cfg['id'], out['title'], cfg['source'],
                                        json.dumps(out, ensure_ascii=False, separators=(',', ':')))
    dest = os.path.join(ROOT, 'assets', cfg['id'] + '-data.js')
    open(dest, 'w', encoding='utf-8').write(js)
    print('wrote', dest, len(js), 'bytes;', len(blocks), 'blocks')

if __name__ == '__main__':
    main(sys.argv[1])

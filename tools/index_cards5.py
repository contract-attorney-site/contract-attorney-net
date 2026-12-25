# -*- coding: utf-8 -*-
"""إضافة كروت الدفعة الخامسة (أتعاب محاماة · حراسة/وصاية · شروط استخدام · تظلم · استرحام) إلى فهرس الخدمات."""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IDX = os.path.join(ROOT, 'services', 'index.html')

STYLE = 'display:flex;align-items:center;justify-content:center;width:100%;height:150px;margin-bottom:10px;color:#B08D57'

def card(slug, label, gold, navy):
    return ('<a class="card" href="https://arabiccontracts.com/services/%s">'
            '<span class="card-ic" aria-hidden="true" style="%s">'
            '<svg width="64" height="64" viewBox="0 0 24 24" fill="none" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">'
            '<g stroke="#B08D57" stroke-width="1.6">%s</g>'
            '<g stroke="#12263A" stroke-width="1.6" opacity=".6">%s</g></svg></span>'
            '%s</span><span class="card-d">صياغة ومراجعة تعاقدية عن بُعد.</span></a>'
            ) % (slug, STYLE, gold, navy, label)

CARDS = [
    card('legal-fees-contract.html', 'عقد أتعاب محاماة',
         '<path d="M4.4 6.4h15.2v11.2H4.4z"/><path d="M7.2 10.2h5M7.2 13.4h5"/>',
         '<path d="M15.4 9.8l1.4 1.4 2.2-2.6"/>'),
    card('guardianship-contract.html', 'عقد حراسة ووصاية',
         '<path d="M12 4.6 5.2 7.2v5c0 3.4 2.8 6 6.8 7.2 4-1.2 6.8-3.8 6.8-7.2v-5z"/>',
         '<path d="M9.4 12.2l1.8 1.8 3.6-4"/>'),
    card('terms-of-use.html', 'شروط الاستخدام',
         '<path d="M6 4.6h9.4l3 3v11.8H6z"/><path d="M9 9.4h6M9 12.4h6M9 15.4h3.6"/>',
         '<path d="M15.2 4.6v3.2h3.2"/>'),
    card('grievance-letter.html', 'تظلم',
         '<path d="M4.4 7.4h15.2v10.4H4.4z"/><path d="M4.4 7.4 12 12.6l7.6-5.2"/>',
         '<path d="M9.4 15h5.2"/>'),
    card('petition-letter.html', 'استرحام',
         '<path d="M6.4 4.6h11.2v14.8H6.4z"/><path d="M9.2 9h5.6M9.2 12h5.6M9.2 15h3.4"/>',
         '<path d="M16.6 15.4l1.6 1.6 2.4-2.8"/>'),
]


def main():
    s = open(IDX, encoding='utf-8').read()
    added = 0
    anchor = 'services/gift-contract.html'
    for c in CARDS:
        slug = c.split('services/')[1].split('"')[0]
        if slug in s:
            continue
        i = s.find('services/residential-lease.html')
        if i < 0:
            i = s.find('services/commercial-lease.html')
        j = s.find('</a>', i) + 4
        s = s[:j] + c + s[j:]
        added += 1
    if added:
        open(IDX, 'w', encoding='utf-8').write(s)
    print('cards_added=%d' % added)


if __name__ == '__main__':
    main()

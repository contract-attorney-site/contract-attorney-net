# -*- coding: utf-8 -*-
"""إضافة كروت الدفعة الرابعة (تصميم · تصوير · تطوير · وعد بالبيع · استثمار) إلى فهرس الخدمات."""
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
    card('design-contract.html', 'عقد تصميم',
         '<path d="M4.4 16.8 15.2 6l2.8 2.8L7.2 19.6H4.4z"/>',
         '<path d="M13.4 7.8l2.8 2.8"/><path d="M4.4 19.6h15.2"/>'),
    card('photography-contract.html', 'عقد تصوير',
         '<path d="M4.2 8.6h11.2v9.6H4.2z"/><path d="M15.4 12.4l4.4-2.2v7.2l-4.4-2.2z"/>',
         '<path d="M8.4 8.6 9.6 6.4h3.2l1.2 2.2"/>'),
    card('development-contract.html', 'عقد تطوير',
         '<path d="M4 6.4h16v11.2H4z"/><path d="M9.4 10.2 7.2 12.2l2.2 2M14.6 10.2l2.2 2-2.2 2"/>',
         '<path d="M4 16.4h16"/>'),
    card('sale-promise-contract.html', 'وعد بالبيع',
         '<path d="M6.2 4.8h11.6v14.4H6.2z"/><path d="M9.2 9h5.6M9.2 12h5.6M9.2 15h3.2"/>',
         '<path d="M15.4 15.6l1.6 1.6 2.4-2.8"/>'),
    card('investment-contract.html', 'عقد استثمار',
         '<path d="M4 19.4h16"/><path d="M6.6 19.4V12h2.8v7.4M11.6 19.4V8.4h2.8v11M16.6 19.4v-5h2.8v5"/>',
         '<path d="M5.4 9.6 10 6.6l3 2.2 4.6-3.4"/>'),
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

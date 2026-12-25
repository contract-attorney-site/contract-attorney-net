# -*- coding: utf-8 -*-
"""إضافة كروت الدفعة الثانية (قرض · رهن · صلح · تدريب · هبة) إلى فهرس الخدمات."""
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
    card('loan-contract.html', 'عقد قرض',
         '<path d="M5.2 7.4h13.6v9.4H5.2z"/><path d="M8.2 11.2h3.4M8.2 14h3.4"/>',
         '<path d="M15.4 10.6h2.2M15.4 13.2h2.2"/>'),
    card('mortgage-contract.html', 'عقد رهن',
         '<path d="M7.4 11.4V8.6a2.6 2.6 0 0 1 5.2 0v2.8"/><path d="M5.6 11.4h8.8v7.2H5.6z"/>',
         '<path d="M16.6 12.4h3.2v6.2h-3.2z"/><path d="M18.2 14.4v2.2"/>'),
    card('settlement-agreement.html', 'عقد صلح',
         '<path d="M4.4 9.6h6.4v9.4H4.4z"/><path d="M13.2 9.6h6.4v9.4h-6.4z"/>',
         '<path d="M6.4 12.6h2.4M6.4 15h2.4M15.2 12.6h2.4M15.2 15h2.4"/>'),
    card('training-contract.html', 'عقد تدريب',
         '<path d="M3.6 8.4 12 4.6l8.4 3.8-8.4 3.8z"/><path d="M6.6 11.2v4.6c0 1.4 2.4 2.6 5.4 2.6s5.4-1.2 5.4-2.6v-4.6"/>',
         '<path d="M12 15.6v3.8"/>'),
    card('gift-contract.html', 'عقد هبة',
         '<path d="M4.4 10.6h15.2v8.4H4.4z"/><path d="M3.4 10.6h17.2"/><path d="M12 10.6v8.4"/>',
         '<path d="M12 10.4c-1.6 0-3.4-.6-3.4-2.2S10.4 6 12 7.6c1.6-1.6 3.4-1 3.4.6s-1.8 2.2-3.4 2.2z"/>'),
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

# -*- coding: utf-8 -*-
"""إضافة كروت الدفعة الثالثة (نقل · توزيع · امتياز · قسمة · إشراف هندسي) إلى فهرس الخدمات."""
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
    card('transport-contract.html', 'عقد نقل',
         '<path d="M3.6 8.2h9.2v7.6H3.6z"/><path d="M12.8 10.6h4.2l3 3v2.2h-7.2z"/>',
         '<path d="M7 18.2a1.6 1.6 0 1 0 0-3.2 1.6 1.6 0 0 0 0 3.2zM16.4 18.2a1.6 1.6 0 1 0 0-3.2 1.6 1.6 0 0 0 0 3.2z"/>'),
    card('distribution-contract.html', 'عقد توزيع',
         '<path d="M4.4 9.2h7.2v10H4.4z"/><path d="M12.4 9.2h7.2v10h-7.2z"/>',
         '<path d="M6.4 12.4h3.2M6.4 15h3.2M14.4 12.4h3.2M14.4 15h3.2"/>'),
    card('franchise-contract.html', 'عقد امتياز تجاري',
         '<path d="M4.2 12.4 12 5.4l7.8 7"/><path d="M6.2 11.6v7.4h11.6v-7.4"/>',
         '<path d="M10.4 19v-4.2h3.2V19"/>'),
    card('partition-contract.html', 'عقد قسمة',
         '<path d="M12 4.6v14.8"/><path d="M4.6 8.2h14.8"/>',
         '<path d="M7.2 8.2v9.6M16.8 8.2v9.6"/>'),
    card('engineering-supervision-contract.html', 'عقد إشراف هندسي',
         '<path d="M3.4 20.4V9.8h6.2v10.6"/><path d="M9.6 20.4V5.8h6.4v14.6"/>',
         '<path d="M16 8.4h4.6v12"/><path d="M12.4 9.4h.9M12.4 12.4h.9M12.4 15.4h.9"/>'),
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

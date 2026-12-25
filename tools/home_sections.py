# -*- coding: utf-8 -*-
"""إضافة قسمي «كيف يعمل» و«ضمان الحقوق» إلى الصفحة الرئيسية."""
import os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IDX = os.path.join(ROOT, 'index.html')

ICON = ('<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" '
        'stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">%s</svg>')

STEPS = [
    ('٠١', 'تبعت تفاصيل العقد', 'أرسل الأطراف وموضوع العقد والمبالغ والمواعيد في رسالة واتساب واحدة.', '<path d="M4 6h16v9H9l-5 4z"/>'),
    ('٠٢', 'نراجع ونكتب', 'نرد بقائمة الناقص، ثم نصوغ المسودة على تفاصيلك.', '<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5"/>'),
    ('٠٣', 'تستلم المسودة', 'تصلك بصيغة Word للتعديل وPDF للتوقيع، ومعها مذكرة بالبنود الحساسة.', '<path d="M4 5h16v14H4z"/><path d="M8 11h8M8 15h5"/>'),
    ('٠٤', 'تعديلات لحد القبول', 'ترسل ملاحظاتك مكتوبة، ونعدّل حتى تقبل النسخة.', '<path d="M4 16.5 15 5.5l3.5 3.5L7.5 20H4z"/>'),
    ('٠٥', 'الدفع بعد القبول والتسليم', 'لا يُطلب منك سداد قبل أن تستلم المسودة وتقبلها.', '<circle cx="12" cy="12" r="8"/><path d="M9 12.5l2 2 4-4.5"/>'),
]

RIGHTS = [
    ('ملكية العقد لك', 'بعد التسليم والسداد يصبح العقد ملكك، وتستطيع تعديله واستخدامه كما تريد.', '<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M9 15l2 2 4-4"/>'),
    ('تعديلات مجانية لحد القبول', 'تعدّل ما تشاء من ملاحظاتك المكتوبة قبل القبول دون مقابل إضافي.', '<path d="M4 16.5 15 5.5l3.5 3.5L7.5 20H4z"/>'),
    ('سرية بياناتك', 'تفاصيل عقدك وأسماء أطرافه لا تُنشر ولا تُستخدم لغير تنفيذ الخدمة.', '<path d="M12 3l7 3v5c0 5-3 8-7 10-4-2-7-5-7-10V6z"/><path d="M9.5 12l1.8 1.8 3.2-3.6"/>'),
    ('الدفع بعد القبول', 'لا سداد قبل أن تستلم المسودة وتقبلها، والدفع مقابل ما استلمته فعلًا.', '<circle cx="12" cy="12" r="8"/><path d="M12 8v8M9.6 10h4.8M9.6 14h4.8"/>'),
]


def card(num, title, desc, icon):
    return ('<article class="hb-card"><div class="hb-top"><span class="hb-ic">'
            + ICON % icon + '</span><h3 class="hb-t">' + title + '</h3>'
            + ('<span class="hb-num">%s</span>' % num if num else '')
            + '</div><p class="hb-d">' + desc + '</p></article>')


def main():
    s = open(IDX, encoding='utf-8').read()
    if 'id="how"' in s:
        print('already present')
        return
    how = ('<section class="hb-sec" id="how"><div class="hb-head"><h2>كيف يعمل</h2></div>'
           '<div class="hb-grid hb-5">'
           + ''.join(card(n, t, d, i) for n, t, d, i in STEPS) + '</div></section>')
    rights = ('<section class="hb-sec"><div class="hb-head"><h2>ضمان الحقوق</h2></div>'
              '<div class="hb-grid">'
              + ''.join(card('', t, d, i) for t, d, i in RIGHTS) + '</div></section>')
    anchor = '<h2>مميزات الخدمة</h2>'
    i = s.find(anchor)
    if i < 0:
        print('anchor not found')
        return
    j = s.find('</section>', i) + len('</section>')
    s = s[:j] + '\n    ' + how + '\n    ' + rights + s[j:]
    open(IDX, 'w', encoding='utf-8').write(s)
    print('inserted')


if __name__ == '__main__':
    main()

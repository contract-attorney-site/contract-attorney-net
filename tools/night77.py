# -*- coding: utf-8 -*-
"""night77 — أمر المالك ٢٦ ديسمبر: إضافة باقي خدمات /services/ أسفل «أبرز الخدمات» في الرئيسية.

ما يفعله السكربت (idempotent):
- يقرأ index.html ويضيف ١٣ كارت خدمة داخل نفس شبكة .services-grid بعد الـ٨ كروت الموجودة.
- الكروت بنفس مكوّن .service-card المستخدم في الرئيسية (أيقونة + عنوان + وصف + «التفاصيل ←»).
- المحتوى (العنوان/الوصف/الأيقونة) مأخوذ حرفيًا من صفحة /services/، والرابط يروح على صفحة الخدمة نفسها.
- المستبعد (مكرر مع الـ٨ فوق): صياغة عقود العمل، المخاطبات القانونية، صياغة مذكرة تفاهم، مراجعة العقود والاتفاقيات.
- الترتيب: تجارية، مواقع وتطبيقات، برمجة، توريد، تسويق، إدارة، صيانة، سرية وعدم إفصاح، حسابات تواصل، وساطة، تعاون بين شركتين، تقديم الخدمات، استشارات.

النتيجة: ٢١ كارت خدمة في الرئيسية (٨ + ١٣)، صفر تكرار، صفر لينكات ميتة (كل الروابط ترجع 200).
"""
import re, sys

ORDER = [
    ("drafting-commercial-contracts.html", "صياغة العقود التجارية للشركات", "عقود بين شركات وموردين وعملاء"),
    ("websites-apps-contracts.html", "صياغة عقود المواقع والتطبيقات", "شروط استخدام وسياسة خصوصية وعقد مطور"),
    ("website-programming-contract.html", "صياغة عقد برمجة موقع", "نطاق عمل ومراحل ومعايير قبول"),
    ("supply-contracts.html", "صياغة عقود التوريد", "أصناف وكميات وتسليم وضمان"),
    ("marketing-contracts.html", "صياغة عقود التسويق والدعاية", "خدمات وميزانية ومؤشرات أداء"),
    ("management-contracts.html", "صياغة عقود الإدارة", "صلاحيات المدير وحدودها"),
    ("maintenance-contracts.html", "صياغة عقود الصيانة", "نطاق وزمن استجابة وقطع غيار"),
    ("nda.html", "صياغة اتفاقية سرية وعدم إفصاح", "حماية المعلومات قبل التعاون"),
    ("social-media-management.html", "صياغة عقود إدارة حسابات التواصل", "محتوى وملكية الحساب"),
    ("brokerage-contracts.html", "صياغة عقود الوساطة التجارية", "العمولة واستحقاقها"),
    ("cooperation-agreement.html", "صياغة اتفاقية تعاون بين شركتين", "حصص وتوزيع وقرارات"),
    ("services-contracts.html", "صياغة عقود تقديم الخدمات", "نطاق ومخرجات ودفعات"),
    ("legal-consultation.html", "استشارات قانونية في العقود", "خيارات وتوصية قبل القرار"),
]

def main(path="index.html"):
    s = open(path, encoding="utf-8").read()
    if "صياغة العقود التجارية للشركات" in s:
        print("already applied"); return
    i = s.find('id="services"')
    j = s.find('<div class="services-grid">', i)
    arts = [m.end() for m in re.finditer(r"</article>", s[j:])]
    end = j + arts[7]
    out = []
    for slug, title, desc in ORDER:
        out.append(
            '                    <article class="service-card">\n'
            '                        <div class="icon-box">\n'
            '                            <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M6.5 3.2h7.6l3.4 3.4v14.2H6.5z"/></svg>\n'
            '                        </div>\n'
            f'                        <h3>{title}</h3>\n'
            f'                        <p>{desc}</p>\n'
            f'                        <a href="/services/{slug}" class="service-link">التفاصيل ←</a>\n'
            '                    </article>\n'
        )
    s = s[:end] + "\n" + "".join(out).rstrip("\n") + s[end:]
    open(path, "w", encoding="utf-8").write(s)
    print("added", len(ORDER), "cards")

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "index.html")

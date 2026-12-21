# -*- coding: utf-8 -*-
"""آراء حقيقية منشورة على مستقل وخمسات، تُعرض كما كُتبت بلا تعديل."""

REVIEWS = [
    {"quote": "«شخص ممتاز ذو خبره ومحترف ومحترم جدا»", "src": "خمسات", "label": "مشروع صياغة عقد عمل"},
    {"quote": "«شكرا جزيلا ماقصرت»", "src": "مستقل", "label": "مراجعة وتدقيق عقد"},
    {"quote": "«يعطيه العافية ما قصر»", "src": "مستقل", "label": "مراجعة قانونية لعقود واتفاقيات"},
    {"quote": "«شكراً لكم»", "src": "مستقل", "label": "استشارة ومراجعة عقود عمل"},
]

# توزيع الآراء على الخدمات: (فهرس الرأي الأول، فهرس الرأي الثاني أو None)
SERVICE_REVIEW = {
    "drafting-commercial-contracts": (2, 1),
    "services-contracts": (1, 2),
    "contract-review": (1, 3),
    "legal-consultation": (3, 1),
    "employment-contracts": (0, 3),
    "nda": (2, 1),
    "mou": (1, 2),
    "supply-contracts": (2, 1),
    "international-supply": (2, 3),
    "maintenance-contracts": (1, 0),
    "management-contracts": (2, 1),
    "marketing-contracts": (1, 2),
    "social-media-management": (2, 1),
    "brokerage-contracts": (3, 2),
    "cooperation-agreement": (1, 2),
    "websites-apps-contracts": (2, 3),
    "website-programming-contract": (3, 2),
    "legal-correspondence": (1, 0),
}

RATING_BADGE = (
    '<div class="rating-badge">'
    '<span class="rb"><strong>4.9/5</strong> من 226 تقييمًا على '
    '<a href="https://mostaql.com/u/abdelaziz2400/reviews" rel="nofollow noopener" target="_blank">مستقل</a></span>'
    '<span class="rb"><strong>4.9/5</strong> من 496 تقييمًا على '
    '<a href="https://khamsat.com/user/mr-abdelaziz/reviews" rel="nofollow noopener" target="_blank">خمسات</a></span>'
    '<span class="rb-note">تقييمات منشورة على المنصتين، والأرقام كما ظهرت عند التحقق.</span>'
    '</div>'
)

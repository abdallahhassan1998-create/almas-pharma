import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data" / "topics.json"

# slug, ar title, en title, ar focus, en focus, section
SPECS = [
    ("home", "الرئيسية", "Home", "منصة التعريف بجهود الشركة في مجال التمثيل الدوائي والتسويق العلمي.", "A gateway presenting the company's work in pharmaceutical representation and scientific marketing.", "company"),
    ("about", "من نحن", "About Us", "تعريف بـ ALMAS PHARMA Scientific Bureau ومقرها بغداد.", "An introduction to ALMAS PHARMA Scientific Bureau, headquartered in Baghdad.", "company"),
    ("vision-mission", "الرؤية والرسالة", "Vision & Mission", "رؤية ورسالة تستندان إلى العلم والشراكة وتحسين الصحة.", "A vision and mission grounded in science, partnership and better health.", "company"),
    ("values", "القيم والمبادئ", "Values & Principles", "القيم المؤسسية المستمدة من شعار العلم والشراكة وصحة أفضل.", "Institutional values derived from the motto of science, partnership and better health.", "company"),
    ("leadership", "الإدارة والقيادة", "Leadership", "قيادة الدكتور رضا الساعدي، الرئيس التنفيذي والمؤسس.", "Leadership of Dr. Ridha Alsaedi, Chief Executive Officer and Founder.", "company"),
    ("methodology", "منهجية العمل", "Methodology", "منهجية تربط المصانع العالمية بالأسواق المستهدفة.", "A methodology linking global manufacturers with target markets.", "company"),
    ("quality-commitment", "الالتزام بالجودة", "Quality Commitment", "الالتزام بالممارسات المهنية في التمثيل والتسجيل الدوائي.", "Commitment to professional practice in representation and product registration.", "company"),
    ("history", "مسيرتنا", "Our Journey", "مسيرة الشركة في تمثيل الأدوية وتطوير الأسواق.", "The company's journey in pharmaceutical representation and market development.", "company"),

    ("representation", "التمثيل الدوائي", "Pharmaceutical Representation", "تمثيل شركات ومصانع الأدوية العالمية لدى الجهات والأسواق المحلية.", "Representing global pharmaceutical companies and manufacturers before local authorities and markets.", "services"),
    ("registration", "تسجيل المنتجات", "Product Registration", "تسجيل المنتجات الدوائية ومتابعة الإجراءات التنظيمية مع الجهات المختصة.", "Registering pharmaceutical products and following regulatory procedures with competent authorities.", "services"),
    ("scientific-marketing", "التسويق العلمي", "Scientific Marketing", "تسويق علمي مستند إلى المعلومات الدوائية الموثقة.", "Scientific marketing grounded in documented pharmaceutical information.", "services"),
    ("medical-promotion", "الترويج الطبي", "Medical Promotion", "ترويج معرفي موجّه للقطاع الطبي وفق المعايير المهنية.", "Educational promotion directed to the medical sector under professional standards.", "services"),
    ("market-development", "تطوير الأسواق", "Market Development", "تطوير الأسواق وقنوات البيع والتوزيع في العراق والأردن.", "Developing markets and sales and distribution channels in Iraq and Jordan.", "services"),
    ("product-management", "إدارة المنتجات", "Product Management", "إدارة المنتجات والعلامات التجارية الدوائية طوال دورة حياتها.", "Managing pharmaceutical products and brands throughout their lifecycle.", "services"),
    ("import-supply", "الاستيراد والتوريد", "Import & Supply", "تنسيق الاستيراد والتوريد وفق التراخيص المعتمدة.", "Coordinating import and supply under approved licenses.", "services"),
    ("distribution", "التوزيع الدوائي", "Pharmaceutical Distribution", "تنسيق التوزيع الدوائي داخل العراق ومع الأردن.", "Coordinating pharmaceutical distribution within Iraq and with Jordan.", "services"),
    ("international-partnerships", "الشراكات الدولية", "International Partnerships", "تطوير العلاقات التجارية مع الشركات والموردين الدوليين.", "Developing commercial relationships with international companies and suppliers.", "services"),
    ("customer-support", "دعم العملاء", "Customer Support", "دعم العملاء وشركاء التوزيع في المسائل التشغيلية.", "Supporting customers and distribution partners on operational matters.", "services"),
    ("regulatory-affairs", "الشؤون التنظيمية", "Regulatory Affairs", "متابعة الإجراءات التنظيمية والملفات ذات الصلة.", "Following regulatory procedures and the related documentation.", "services"),
    ("pharmacovigilance", "اليقظة الدوائية", "Pharmacovigilance", "متابعة سلامة المنتجات الدوائية والمعلومات ذات الصلة.", "Monitoring the safety of pharmaceutical products and related information.", "services"),

    ("representation-process", "آلية التمثيل", "Representation Process", "خطوات التمثيل الدوائي من التقييم حتى التنفيذ.", "The steps of pharmaceutical representation from assessment to execution.", "processes"),
    ("registration-dossier", "ملف التسجيل", "Registration Dossier", "تنظيم ملف التسجيل والوثائق المطلوبة.", "Organizing the registration dossier and required documents.", "processes"),
    ("labeling-artwork", "النشرة والملفات العلمية", "Leaflets & Scientific Files", "إعداد النشرة الدوائية والملفات العلمية الخاصة بالمنتجات.", "Preparing the medicinal leaflet and scientific files for products.", "processes"),
    ("pricing-reimbursement", "التسعير والتغطية", "Pricing & Reimbursement", "مسارات التسعير والتغطية في الأسواق المستهدفة.", "Pricing and reimbursement pathways in target markets.", "processes"),
    ("distributor-selection", "اختيار الموزعين", "Distributor Selection", "معايير اختيار شركاء التوزيع والتحقق من تغطيتهم.", "Criteria for selecting distribution partners and verifying their coverage.", "processes"),
    ("medical-affairs", "الشؤون الطبية", "Medical Affairs", "دعم الشؤون الطبية بالمعلومات العلمية الدقيقة.", "Supporting medical affairs with accurate scientific information.", "processes"),
    ("sales-force", "إدارة فريق المبيعات", "Sales Force Management", "تنظيم فرق المبيعات وتوجيهها نحو الأهداف التجارية.", "Organizing sales teams and directing them toward commercial objectives.", "processes"),
    ("digital-engagement", "التواصل الرقمي", "Digital Engagement", "قنوات التواصل الرقمي مع القطاع الطبي والشركاء.", "Digital channels for engaging the medical sector and partners.", "processes"),
    ("logistics-network", "شبكة اللوجستيات", "Logistics Network", "تنظيم شبكة اللوجستيات المرتبطة بالتوريد والتوزيع.", "Organizing the logistics network linked to supply and distribution.", "processes"),
    ("compliance", "الامتثال التنظيمي", "Regulatory Compliance", "الالتزام بالمتطلبات التنظيمية في مراحل العمل كافة.", "Adhering to regulatory requirements at every stage of work.", "processes"),

    ("products-overview", "دليل المنتجات", "Product Directory", "دليل منظم لملفات المنتجات الدوائية التي يمكن إدارة محفظتها.", "An organized directory of pharmaceutical product files that can be managed in the portfolio.", "products"),
    ("product-categories", "التصنيفات العلاجية", "Therapeutic Categories", "تصنيف المنتجات وفق الفئة العلاجية والتخصص الطبي.", "Classifying products by therapeutic category and medical specialty.", "products"),
    ("dosage-forms", "الأشكال الصيدلانية", "Dosage Forms", "عرض الأشكال الصيدلانية ضمن دليل المنتجات.", "Presenting dosage forms within the product directory.", "products"),
    ("active-ingredients", "المواد الفعالة", "Active Ingredients", "ربط المنتجات بالمادة الفعالة وبياناتها العلمية.", "Linking products to their active ingredient and scientific data.", "products"),
    ("scientific-leaflets", "النشرات العلمية", "Scientific Leaflets", "الملفات العلمية والنشرات الدوائية المرتبطة بالمنتجات.", "Scientific files and medicinal leaflets linked to products.", "products"),
    ("product-search", "البحث في المنتجات", "Product Search", "أدوات البحث والتصفية داخل دليل المنتجات.", "Search and filtering tools within the product directory.", "products"),
    ("product-info-request", "دليل معلومات المنتجات", "Product Information Guide", "مرجع منظم لمعلومات المنتجات الدوائية والنشرات العلمية.", "An organized reference to pharmaceutical product information and scientific leaflets.", "products"),
    ("quality-docs", "وثائق الجودة", "Quality Documents", "الوثائق المتعلقة بجودة المنتجات والموردين.", "Documents relating to product and supplier quality.", "products"),
    ("brand-management", "إدارة العلامات", "Brand Management", "إدارة العلامات التجارية الدوائية وتطويرها.", "Managing and developing pharmaceutical brands.", "products"),
    ("portfolio-development", "تطوير المحفظة", "Portfolio Development", "تطوير محفظة المنتجات بما يخدم الأسواق المستهدفة.", "Developing the product portfolio to serve target markets.", "products"),

    ("partners-overview", "الشركاء والمصانع", "Partners & Manufacturers", "نظرة عامة على شركاء التمثيل والتوزيع في الأردن والعراق.", "An overview of representation and distribution partners in Jordan and Iraq.", "partners"),
    ("representation-request", "طلب التمثيل", "Representation Request", "تقديم طلب لتمثيل شركة أو مصنع دوائي.", "Submitting a request to represent a pharmaceutical company or manufacturer.", "partners"),
    ("agency-model", "نموذج الوكالة", "Agency Model", "شرح نموذج الوكالة الدوائية وآلية عمله.", "Explaining the pharmaceutical agency model and how it operates.", "partners"),
    ("due-diligence", "تقييم الشركاء", "Partner Due Diligence", "تقييم الشركاء المحتملين قبل بدء التعاون.", "Assessing potential partners before cooperation begins.", "partners"),
    ("partner-onboarding", "انضمام الشركاء", "Partner Onboarding", "خطوات انضمام الشريك إلى شبكة العمل.", "Steps for a partner joining the business network.", "partners"),
    ("partner-support", "دعم الشركاء", "Partner Support", "الدعم المستمر للشركاء بعد تفعيل التعاون.", "Ongoing support for partners once cooperation is active.", "partners"),
    ("partner-portal", "بوابة الشركاء", "Partner Portal", "مساحة منظمة لمتابعة طلبات الشركاء ووثائقهم.", "An organized space for tracking partner requests and documents.", "partners"),
    ("partnership-faq", "أسئلة الشراكة", "Partnership FAQ", "إجابات عن أكثر الأسئلة وروداً حول الشراكة.", "Answers to the most frequently asked questions about partnership.", "partners"),

    ("markets-overview", "الأسواق والتغطية", "Markets & Coverage", "عرض الأسواق التي تعمل فيها الشركة.", "An overview of the markets in which the company operates.", "markets"),
    ("iraq", "السوق العراقي", "Iraq Market", "التوزيع والتمثيل الدوائي داخل العراق.", "Pharmaceutical distribution and representation inside Iraq.", "markets"),
    ("jordan", "السوق الأردني", "Jordan Market", "التعامل مع الشركات الدولية والتوزيع في الأردن.", "Working with international companies and distribution in Jordan.", "markets"),
    ("regional-expansion", "التوسع الإقليمي", "Regional Expansion", "فرص التوسع في الأسواق الإقليمية المجاورة.", "Opportunities for expansion into neighboring regional markets.", "markets"),
    ("distribution-network", "شبكة التوزيع", "Distribution Network", "تنظيم شبكة التوزيع بين العراق والأردن.", "Organizing the distribution network between Iraq and Jordan.", "markets"),
    ("market-entry", "دخول الأسواق", "Market Entry", "خطوات دخول سوق جديد بصورة منظمة.", "Organized steps for entering a new market.", "markets"),
    ("market-research", "أبحاث السوق", "Market Research", "جمع المعلومات اللازمة لفهم احتياجات السوق.", "Gathering information needed to understand market needs.", "markets"),
    ("tender-support", "دعم المناقصات", "Tender Support", "دعم الملفات والوثائق المتعلقة بالمناقصات.", "Supporting files and documents related to tenders.", "markets"),

    ("medical-sector", "القطاع الطبي", "Medical Sector", "قسم موجّه للأطباء والصيادلة والمستشفيات.", "A section dedicated to physicians, pharmacists and hospitals.", "medical"),
    ("for-physicians", "للأطباء", "For Physicians", "معلومات علمية وخدمات موجّهة للأطباء.", "Scientific information and services directed to physicians.", "medical"),
    ("for-pharmacists", "للصيادلة", "For Pharmacists", "معلومات وخدمات موجّهة للصيادلة.", "Information and services directed to pharmacists.", "medical"),
    ("for-hospitals", "للمستشفيات", "For Hospitals", "دعم المستشفيات في التوريد والمعلومات الدوائية.", "Supporting hospitals with supply and pharmaceutical information.", "medical"),
    ("scientific-resources", "الموارد العلمية", "Scientific Resources", "مصادر المعلومات العلمية التي يمكن الرجوع إليها.", "Scientific information sources that may be consulted.", "medical"),
    ("medical-events", "الفعاليات والمؤتمرات", "Events & Conferences", "المشاركات والفعاليات العلمية والطبية.", "Scientific and medical participations and events.", "medical"),
    ("medical-team-contact", "التواصل مع الفريق العلمي", "Contact the Scientific Team", "قناة مباشرة للتواصل مع الفريق العلمي.", "A direct channel for contacting the scientific team.", "medical"),
    ("continuing-education", "التعليم المستمر", "Continuing Education", "مواد وموضوعات داعمة للتعليم المستمر في مجال الصيدلة.", "Materials and topics supporting continuing pharmaceutical education.", "medical"),

    ("news", "الأخبار", "News", "أخبار الشركة وتحديثاتها المهنية.", "Company news and professional updates.", "news"),
    ("events", "الفعاليات", "Events", "الفعاليات والمؤتمرات ذات الصلة بالصناعة الدوائية.", "Events and conferences related to the pharmaceutical industry.", "news"),
    ("announcements", "الإعلانات والتحديثات", "Announcements", "إعلانات وتحديثات عامة حول الشركة.", "General announcements and company updates.", "news"),
    ("glossary", "المصطلحات الدوائية", "Pharma Glossary", "مصطلحات دوائية شائعة لتيسير الفهم المهني.", "Common pharmaceutical terms to support professional understanding.", "news"),
    ("faq", "الأسئلة الشائعة", "FAQ", "إجابات مختصرة عن الأسئلة الأكثر تكراراً.", "Concise answers to the most frequently asked questions.", "news"),
    ("privacy", "سياسة الخصوصية", "Privacy Policy", "كيفية التعامل مع بيانات الزوار والطلبات.", "How visitor and inquiry data is handled.", "news"),
    ("terms", "الشروط والأحكام", "Terms & Conditions", "الشروط العامة لاستخدام الموقع.", "General terms governing use of the website.", "news"),

    ("contact", "تواصل معنا", "Contact Us", "الهاتف والبريد الإلكتروني وواتساب للتواصل المباشر.", "Telephone, email and WhatsApp for direct contact.", "contact"),
    ("partnership-request", "طلب شراكة", "Partnership Request", "نموذج رسمي لطلب شراكة أو وكالة دوائية.", "A formal form for requesting a partnership or pharmaceutical agency.", "contact"),
    ("product-information-request", "طلب معلومات عن منتج", "Product Information Request", "نموذج لطلب معلومات علمية حول منتج.", "A form for requesting scientific information about a product.", "contact"),
    ("careers", "الوظائف والتقديم", "Careers", "معلومات عن التقديم للانضمام إلى الفريق.", "Information about applying to join the team.", "contact"),
]

SECTION_LINE_AR = {
    "company": "تعمل الشركة من بغداد على ربط المصانع بالأسواق الإقليمية وفق رؤية مؤسسية واضحة.",
    "services": "تُعد هذه الخدمة جزءاً من منظومة متكاملة تشمل التمثيل والتسجيل والتسويق العلمي.",
    "processes": "تُنفّذ الخطوات وفق إجراءات منظمة وبمتابعة مستمرة مع الجهات المعنية.",
    "products": "تُدار بيانات المنتجات داخل دليل منظم قابل للتحديث من لوحة الإدارة.",
    "partners": "يُعامل الشركاء في الأردن والعراق وفق اتفاقيات واضحة ومتطلبات ترخيص معتمدة.",
    "markets": "تتركز أعمال الشركة في العراق والأردن بوصفهما السوقين الرئيسيين للتوزيع والتمثيل.",
    "medical": "يُوجَّه هذا القسم إلى الأطباء والصيادلة والمستشفيات بالمعلومات الدوائية الموثقة.",
    "news": "تُنشر التحديثات والملفات العلمية في هذا القسم بصورة منظمة.",
    "contact": "يتوفر التواصل المباشر عبر الهاتف أو البريد الإلكتروني أو واتساب.",
}
SECTION_LINE_EN = {
    "company": "The company operates from Baghdad, linking manufacturers with regional markets under a clear institutional vision.",
    "services": "This service forms part of an integrated system covering representation, registration and scientific marketing.",
    "processes": "Steps are carried out through organized procedures and continuous follow-up with the competent parties.",
    "products": "Product data is managed in an organized directory editable from the admin panel.",
    "partners": "Partners in Jordan and Iraq are handled under clear agreements and approved licensing requirements.",
    "markets": "The company focuses on Iraq and Jordan as its principal markets for distribution and representation.",
    "medical": "This section is directed to physicians, pharmacists and hospitals with documented pharmaceutical information.",
    "news": "Updates and scientific files are published in this section in an organized manner.",
    "contact": "Direct contact is available by telephone, email or WhatsApp.",
}


def html_safe(text):
    return text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


topics = []
for i, (slug, ar_title, en_title, ar_focus, en_focus, section) in enumerate(SPECS):
    ar_paras = [
        f"{ar_focus} {SECTION_LINE_AR[section]}",
        f"تتناول صفحة {ar_title} الدور الذي تضطلع به ALMAS PHARMA Scientific Bureau في {ar_focus} بما يخدم شركاءها في القطاع الدوائي.",
        f"من خلال {ar_title} نربط بين المصانع والأسواق المستهدفة، مع الالتزام بالمعلومات الدوائية الموثقة وعدم نشر أرقام أو شهادات غير متاحة.",
        f"يمكن لشركائنا في العراق والأردن الاطلاع على تفاصيل {ar_title} وطلب معلومات إضافية عبر نموذج التواصل أو عبر واتساب على الرقم +964 771 055 7972.",
        f"تُحدَّث صفحة {ar_title} من لوحة الإدارة لضمان توافقها المستمر مع البيانات الفعلية للشركة.",
    ]
    en_paras = [
        f"{en_focus} {SECTION_LINE_EN[section]}",
        f"The {en_title} page sets out the role of ALMAS PHARMA Scientific Bureau in {en_focus} to serve its pharmaceutical partners.",
        f"Through {en_title} we connect manufacturers with target markets, relying on documented pharmaceutical information and avoiding unverified figures or certificates.",
        f"Partners in Iraq and Jordan may review the details of {en_title} and request further information through the contact form or WhatsApp at +964 771 055 7972.",
        f"The {en_title} page is updated from the admin panel to remain aligned with the company's actual data.",
    ]
    topics.append({
        "id": i + 1,
        "slug": slug,
        "section": section,
        "ar": {
            "url": f"ar/{slug}.html", "title": ar_title, "title_seo": f"{ar_title} | ALMAS PHARMA Scientific Bureau",
            "description": ar_focus, "paragraphs": ar_paras, "dir": "rtl", "lang": "ar",
        },
        "en": {
            "url": f"en/{slug}.html", "title": en_title, "title_seo": f"{en_title} | ALMAS PHARMA Scientific Bureau",
            "description": en_focus, "paragraphs": en_paras, "dir": "ltr", "lang": "en",
        },
    })

OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(json.dumps(topics, ensure_ascii=False, indent=2), encoding="utf-8")
print("topics written:", len(topics))

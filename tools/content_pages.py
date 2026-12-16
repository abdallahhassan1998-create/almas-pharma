# -*- coding: utf-8 -*-
"""Custom block layouts for the high-value pages (home + functional pages)."""

def T(ar, en):
    return (ar, en)

HOME = [
    {"t": "strip", "items": [
        {"icon": "pin", "title": T("بغداد، العراق", "Baghdad, Iraq"), "text": T("مقر العمل", "Head office")},
        {"icon": "globe", "title": T("العراق والأردن", "Iraq & Jordan"), "text": T("نطاق التغطية", "Coverage")},
        {"icon": "file", "title": T("من التسجيل إلى التوزيع", "Registration to distribution"), "text": T("مسار متكامل", "End-to-end")},
        {"icon": "shield", "title": T("محتوى مُراجع", "Reviewed content"), "text": T("قبل النشر", "Before publication")},
    ]},
    {"t": "cards", "eyebrow": T("ما نفعله", "What we do"),
     "title": T("مسار واحد يغطي دورة حياة المنتج الدوائي", "One path across the pharmaceutical product lifecycle"),
     "lead": T("لا نبيع خدمة منفصلة، بل نربط التمثيل والتسجيل والتسويق العلمي والتوزيع في خطة واحدة قابلة للقياس.",
               "We do not sell isolated services; we connect representation, registration, scientific marketing and distribution into one measurable plan."),
     "items": [
        {"icon": "target", "title": T("التمثيل الدوائي", "Pharmaceutical representation"), "text": T("تمثيل الشركات والمصانع بصلاحيات مكتوبة ونطاق محدد.", "Representing companies and manufacturers under a written mandate and defined scope."), "href": "representation.html"},
        {"icon": "file", "title": T("تسجيل المنتجات", "Product registration"), "text": T("تنظيم الملف التنظيمي ومتابعة الملاحظات حتى القرار.", "Structuring the regulatory file and following queries through to a decision."), "href": "registration.html"},
        {"icon": "microscope", "title": T("التسويق العلمي", "Scientific marketing"), "text": T("محتوى موجّه للطبيب والصيدلي بمصدر موثّق.", "Physician- and pharmacist-facing content with documented sources."), "href": "scientific-marketing.html"},
        {"icon": "truck", "title": T("التوزيع الدوائي", "Pharmaceutical distribution"), "text": T("تنسيق قنوات التوزيع وقياس التغطية الفعلية.", "Coordinating distribution channels and measuring actual coverage."), "href": "distribution.html"},
        {"icon": "search", "title": T("تطوير الأسواق", "Market development"), "text": T("قراءة الطلب والسعر والقناة قبل أي قرار دخول.", "Reading demand, price and channel before any entry decision."), "href": "market-development.html"},
        {"icon": "shield", "title": T("الامتثال واليقظة", "Compliance & vigilance"), "text": T("متابعة الالتزام التنظيمي وسلامة المعلومة الدوائية.", "Following regulatory compliance and the integrity of pharmaceutical information."), "href": "compliance.html"},
     ]},
    {"t": "steps", "eyebrow": T("كيف نعمل", "How we work"),
     "title": T("أربع مراحل، مخرَج مكتوب في نهاية كل واحدة", "Four stages, a written output at the end of each"),
     "lead": T("الانتظام في الإجراءات هو ما يحمي الملف ويقصّر زمن الوصول إلى السوق.",
               "Procedural discipline is what protects the file and shortens time to market."),
     "items": [
        (T("فهم الملف", "Understand the file"), T("مراجعة الوثائق والمواصفات والاستطباب، وتحديد ما هو ناقص قبل أي إرسال.",
                                                   "Reviewing documents, specifications and indication, and identifying gaps before any submission.")),
        (T("بناء المسار التنظيمي", "Build the regulatory path"), T("تحديد المتطلبات والجهات والمواعيد، وتجهيز الملف بالترتيب الصحيح.",
                                                                  "Defining requirements, authorities and deadlines, and assembling the file in the right order.")),
        (T("تعريف السوق", "Introduce the market"), T("تحديد الجمهور الطبي وقنوات التوزيع والسعر المرجعي قبل الانطلاق.",
                                                     "Defining the medical audience, distribution channels and reference price before launch.")),
        (T("قياس الأثر", "Measure impact"), T("تقرير دوري يبيّن التغطية وما تحقق والمعوقات والقرار المطلوب.",
                                            "A periodic report showing coverage, achievements, blockers and the required decision.")),
     ]},
    {"t": "dark", "children": [
        {"t": "stats", "eyebrow": T("الحضور", "Presence"),
         "title": T("حيث نعمل", "Where we operate"),
         "items": [
            (T("بغداد", "Baghdad"), T("مقر العمل والانطلاق", "Base of operations")),
            (T("العراق", "Iraq"), T("السوق الأساسي", "Primary market")),
            (T("الأردن", "Jordan"), T("بوابة إقليمية", "Regional gateway")),
            (T("مسار واحد", "One path"), T("من التسجيل إلى التوزيع", "Registration to distribution")),
         ]},
        {"t": "cards", "compact": True, "items": [
            {"icon": "pin", "title": T("السوق العراقي", "The Iraqi market"), "text": T("تغطية عبر قنوات متعددة، مع التزام تنظيمي صارم في كل مرحلة.",
                                                                                  "Coverage across multiple channels, with strict regulatory compliance at every stage."), "href": "iraq.html", "light": True},
            {"icon": "globe", "title": T("السوق الأردني", "The Jordanian market"), "text": T("سوق منظم يُستخدم كبوابة للتوسع الإقليمي المدروس.",
                                                                                          "A regulated market used as a gateway for assessed regional expansion."), "href": "jordan.html", "light": True},
        ]},
    ]},
    {"t": "cards", "eyebrow": T("المحفظة", "Portfolio"),
     "title": T("دليل منتجات يعرض ما لدينا عنه بيانات موثقة فقط", "A product directory showing only what we hold documented data for"),
     "lead": T("تُضاف المنتجات والتصنيفات من لوحة الإدارة وتظهر هنا مباشرة، مع بحث بالاسم أو المادة الفعالة أو التصنيف.",
               "Products and categories are added from the admin panel and appear here immediately, with search by name, active ingredient or category."),
     "items": [
        {"icon": "pill", "title": T("دليل المنتجات", "Product directory"), "text": T("استعرض كل ما نُشر من منتجات في مكان واحد.", "Browse everything published in one place."), "href": "products-overview.html"},
        {"icon": "layers", "title": T("التصنيفات العلاجية", "Therapeutic categories"), "text": T("تنظيم المنتجات حسب الفئة والتخصص.", "Organising products by class and specialty."), "href": "product-categories.html"},
        {"icon": "search", "title": T("البحث والتصفية", "Search & filter"), "text": T("ابحث بالاسم أو المادة الفعالة أو الشكل الصيدلاني.", "Search by name, active ingredient or dosage form."), "href": "product-search.html"},
     ]},
    {"t": "cards", "alt": True, "eyebrow": T("القطاع الطبي", "Medical sector"),
     "title": T("لكل جمهور مادة تناسبه", "Material suited to each audience"),
     "lead": T("الطبيب والصيدلي والمستشفى يقرأون الشيء نفسه بطريقة مختلفة، لذلك نفصل المحتوى ونراجع كل نسخة قبل نشرها.",
               "Physicians, pharmacists and hospitals read the same thing differently, so we separate the content and review each version before publishing."),
     "items": [
        {"icon": "stethoscope", "title": T("للأطباء", "For physicians"), "text": T("الاستطباب والجرعة والتحذيرات بمصدر واضح.", "Indication, dose and warnings with a clear source."), "href": "for-physicians.html"},
        {"icon": "pill", "title": T("للصيادلة", "For pharmacists"), "text": T("الشكل الصيدلاني والتخزين والبدائل.", "Dosage form, storage and alternatives."), "href": "for-pharmacists.html"},
        {"icon": "building", "title": T("للمستشفيات", "For hospitals"), "text": T("وثائق التوريد والمواصفات وظروف النقل.", "Procurement documents, specifications and transport conditions."), "href": "for-hospitals.html"},
        {"icon": "book", "title": T("الموارد العلمية", "Scientific resources"), "text": T("مراجع معلنة ومواد تعليمية محدودة المصدر.", "Declared references and sourced educational material."), "href": "scientific-resources.html"},
     ]},
    {"t": "split", "eyebrow": T("عن الشركة", "About us"),
     "title": T("مكتب علمي لا وسيط تجاري", "A scientific bureau, not a trading intermediary"),
     "paras": [
        T("ALMAS PHARMA يعمل من بغداد على تمثيل الشركات والمصانع الدوائية وتطوير حضورها في السوق العراقي والأردني. الفكرة الأساسية أن يمثّل المكتب المصنّع بصدق، لا أن يكتفي بنقل الطلبيات.",
          "ALMAS PHARMA works from Baghdad representing pharmaceutical companies and manufacturers and developing their presence in the Iraqi and Jordanian markets. The founding idea is that a bureau should represent the manufacturer honestly, not merely relay orders."),
        T("نعمل بثلاث قواعد: مصدر موثّق، نطاق مكتوب، وتقرير دوري. وما لا نستطيع تقديمه نقوله بوضوح قبل التوقيع لا بعده.",
          "We work by three rules: a documented source, a written scope, and a periodic report. And what we cannot deliver we say clearly before signing, not after."),
     ],
     "href": "about.html", "href_label": T("تعرف على الشركة", "About the company"),
     "image": "assets/images/pharma-0799.jpg"},
    {"t": "quote", "text": T("التمثيل الدوائي مسؤولية علمية قبل أن يكون فرصة تجارية؛ وكل معلومة ننشرها يجب أن تصمد أمام سؤال الطبيب.",
                              "Pharmaceutical representation is a scientific responsibility before it is a commercial opportunity; every statement we publish must withstand a physician's question."),
     "cite": T("فلسفة العمل في ALMAS PHARMA", "The working philosophy at ALMAS PHARMA")},
    {"t": "news", "eyebrow": T("آخر المستجدات", "Latest"), "title": T("الأخبار والتحديثات", "News and updates")},
    {"t": "cta", "title": T("لنبدأ بحوار واضح", "Let us start with a clear conversation"),
     "text": T("أخبرنا عن المنتج والسوق المستهدف، وسنعود إليك بنطاق عمل أولي — أو تواصل مباشرة عبر واتساب.",
              "Tell us about the product and target market and we will come back with an initial scope — or reach us directly on WhatsApp."),
     "primary": (T("طلب شراكة", "Request a partnership"), "partnership-request.html"),
     "secondary": (T("تواصل معنا", "Contact us"), "contact.html")},
]

ABOUT = [
    {"t": "split", "eyebrow": T("من نحن", "Who we are"),
     "title": T("مكتب علمي دوائي في بغداد", "A pharmaceutical scientific bureau in Baghdad"),
     "paras": [
        T("ALMAS PHARMA مكتب علمي دوائي متخصص في تمثيل شركات ومصانع الأدوية وتطوير حضورها في السوق العراقي والأردن، ويغطي سلسلة العمل من تقييم الملف حتى وصول المنتج إلى قنوات التوزيع.",
          "ALMAS PHARMA is a pharmaceutical scientific bureau specialising in representing pharmaceutical companies and manufacturers and developing their presence in the Iraqi and Jordanian markets, covering the chain from file assessment to the product reaching distribution channels."),
        T("نبني عملنا على ثلاثة عناصر: معرفة تنظيمية دقيقة، محتوى علمي قابل للتحقق، وقنوات توزيع تُقاس بالتغطية لا بالوعود. هذه العناصر الثلاثة هي ما يمنع الفجوة بين المصنّع والسوق.",
          "We build on three elements: precise regulatory knowledge, verifiable scientific content, and distribution channels measured by coverage rather than promises. These three prevent the gap between manufacturer and market."),
     ],
     "image": "assets/images/pharma-171.jpeg"},
    {"t": "cards", "alt": True, "eyebrow": T("ما يميزنا", "What defines us"),
     "title": T("أربعة التزامات نُسأل عنها", "Four commitments we are answerable for"),
     "items": [
        {"icon": "file", "title": T("نطاق مكتوب", "A written scope"), "text": T("لا توجد صلاحيات ضمنية؛ كل حق ومسؤولية مكتوب قبل البدء.", "No implied mandates; every right and responsibility is written before starting.")},
        {"icon": "shield", "title": T("مصدر موثّق", "A documented source"), "text": T("أي معلومة دوائية تُنشر ترتبط بوثيقة مرجعية يمكن الرجوع إليها.", "Any published pharmaceutical information is tied to a reference document.")},
        {"icon": "chart", "title": T("قياس لا انطباع", "Measurement, not impression"), "text": T("نقيس التغطية والحركة والزمن بدل الاكتفاء بتقارير وصفية.", "We measure coverage, movement and time instead of descriptive reports.")},
        {"icon": "clock", "title": T("تقدير زمني واقعي", "Realistic timing"), "text": T("نعطي تقديرًا يمكن الالتزام به، ونعلن أي تغيّر مبكرًا.", "We give an estimate we can meet and announce any change early.")},
     ]},
    {"t": "stats", "eyebrow": T("بنظرة سريعة", "At a glance"),
     "title": T("حقائق عن العمل", "Facts about the work"),
     "items": [(T("بغداد", "Baghdad"), T("مقر العمل", "Head office")),
               (T("2", "2"), T("سوقان أساسيان: العراق والأردن", "Two core markets: Iraq and Jordan")),
               (T("10", "10"), T("مجالات عمل دوائية", "Pharmaceutical activity areas")),
               (T("AR/EN", "AR/EN"), T("محتوى بلغتين", "Bilingual content"))]},
    {"t": "cards", "eyebrow": T("القيادة", "Leadership"),
     "title": T("من يقود العمل", "Who leads the work"),
     "lead": T("القيادة مسؤولية عن الدقة قبل أن تكون مسؤولية عن النمو.",
               "Leadership is a responsibility for accuracy before it is a responsibility for growth."),
     "items": [
        {"icon": "users", "title": T("الإدارة والقيادة", "Leadership"), "text": T("من يقود الملفات والقرارات التنظيمية والتجارية.", "Who leads files and regulatory and commercial decisions."), "href": "leadership.html"},
        {"icon": "list", "title": T("منهجية العمل", "Methodology"), "text": T("أربع مراحل ومخرَج مكتوب لكل واحدة.", "Four stages, with a written output for each."), "href": "methodology.html"},
        {"icon": "award", "title": T("الالتزام بالجودة", "Quality commitment"), "text": T("مراجعة مستقلة قبل النشر وليس بعده.", "Independent review before publication, not after."), "href": "quality-commitment.html"},
     ]},
    {"t": "quote", "text": T("لا نُعِد بما لا نستطيع قياسه، ولا ننشر ما لا نستطيع إثباته.",
                              "We do not promise what we cannot measure, nor publish what we cannot evidence."),
     "cite": T("مبدأ العمل", "Working principle")},
]

LEADERSHIP = [
    {"t": "split", "eyebrow": T("الإدارة والقيادة", "Leadership"),
     "title": T("قيادة الملفات العلمية والتنظيمية", "Leading the scientific and regulatory files"),
     "paras": [
        T("الدكتور رضا الساعدي، الرئيس التنفيذي والمؤسس، يقود عمل ALMAS PHARMA في التمثيل الدوائي والتسويق العلمي وتطوير الأسواق. يتركّز دوره على تقييم جدوى الملف، وبناء المسار التنظيمي، وإدارة العلاقة مع الشركات المصنّعة.",
          "Dr. Ridha Alsaedi, founder and CEO, leads ALMAS PHARMA's work in pharmaceutical representation, scientific marketing and market development. His role focuses on assessing file feasibility, building the regulatory path, and managing relationships with manufacturing companies."),
        T("المبدأ الذي يُدار به العمل بسيط: لا يُنشر رقم أو ادعاء غير قابل للتحقق، ولا يُوقَّع نطاق لا يمكن تنفيذه. أي تعديل على هذه القواعد يحتاج قرارًا مكتوبًا.",
          "The principle the work is managed by is simple: no unverifiable figure or claim is published, and no scope that cannot be executed is signed. Any change to these rules requires a written decision."),
     ],
     "image": "assets/images/dr-ridha-portrait.jpg", "image_class": "portrait"},
    {"t": "quote", "text": T("الطبيب لا يسأل عن حجم الشركة، بل عن دقة المعلومة التي أمامه. هذه هي البوصلة.",
                              "A physician does not ask how big the company is, but how accurate the information in front of them is. That is the compass."),
     "cite": T("د. رضا الساعدي — الرئيس التنفيذي والمؤسس", "Dr. Ridha Alsaedi — Founder & CEO")},
    {"t": "cards", "alt": True, "eyebrow": T("مبادئ الإدارة", "Management principles"),
     "title": T("ثلاث قواعد لا تُخالف", "Three rules never broken"),
     "items": [
        {"icon": "check", "title": T("الدقة أولًا", "Accuracy first"), "text": T("أي معلومة تُنشر تمر على مراجعة علمية وتنظيمية قبل الظهور.", "Every published statement passes a scientific and regulatory review before appearing.")},
        {"icon": "users", "title": T("مسؤولية واحدة", "Single ownership"), "text": T("لكل ملف مسؤول واحد معروف، لا مسؤولية موزعة بلا قرار.", "Every file has one known owner, not distributed responsibility without a decision.")},
        {"icon": "file", "title": T("كل شيء مكتوب", "Everything written"), "text": T("القرارات والحدود والتوقعات تُوثّق، لأن الشفهي يضيع.", "Decisions, limits and expectations are documented, because verbal agreements get lost.")},
     ]},
    {"t": "cta", "title": T("تواصل مع الإدارة", "Contact the management"),
     "text": T("للاستفسارات المتعلقة بالشراكة أو الملفات التنظيمية، استخدم القناة الرسمية.",
              "For partnership or regulatory file enquiries, use the official channel."),
     "primary": (T("نموذج التواصل", "Contact form"), "contact.html"),
     "secondary": (T("طلب شراكة", "Partnership request"), "partnership-request.html")},
]

PRODUCTS_OVERVIEW = [
    {"t": "directory", "eyebrow": T("دليل المنتجات", "Product directory"),
     "title": T("ابحث في المنتجات المنشورة", "Search published products"),
     "lead": T("تُدار هذه القائمة من لوحة الإدارة. كل منتج يُضاف يظهر هنا تلقائيًا مع بياناته: الاسم، التصنيف، المادة الفعالة، والشكل الصيدلاني.",
               "This list is managed from the admin panel. Every product added appears here automatically with its data: name, category, active ingredient and dosage form.")},
    {"t": "cards", "alt": True, "eyebrow": T("تصفح حسب", "Browse by"),
     "title": T("طرق أخرى للوصول إلى المنتج", "Other ways to reach a product"),
     "items": [
        {"icon": "layers", "title": T("التصنيفات العلاجية", "Therapeutic categories"), "text": T("ابحث حسب الفئة العلاجية والتخصص.", "Search by therapeutic class and specialty."), "href": "product-categories.html"},
        {"icon": "pill", "title": T("الأشكال الصيدلانية", "Dosage forms"), "text": T("قرص، كبسولة، شراب، حقن وغيرها.", "Tablet, capsule, syrup, injection and more."), "href": "dosage-forms.html"},
        {"icon": "microscope", "title": T("المواد الفعالة", "Active ingredients"), "text": T("ربط المنتج بالمادة الفعالة وبياناتها.", "Linking the product to its active ingredient data."), "href": "active-ingredients.html"},
        {"icon": "book", "title": T("النشرات العلمية", "Scientific leaflets"), "text": T("الملف العلمي المرتبط بكل منتج.", "The scientific file linked to each product."), "href": "scientific-leaflets.html"},
     ]},
    {"t": "note", "text": T("لا نعرض منتجًا بلا بيانات موثقة. إذا لم تجد منتجًا في القائمة فذلك يعني أنه لم يُنشر بعد، ويمكن طلب معلوماته عبر النموذج المخصص.",
                             "We do not display a product without documented data. If a product is not listed, it has not been published yet; you can request information through the dedicated form.")},
    {"t": "cta", "title": T("لم تجد ما تبحث عنه؟", "Did not find what you were looking for?"),
     "text": T("أرسل اسم المنتج أو المادة الفعالة وسنوضح إن كانت البيانات متوفرة.",
              "Send the product name or active ingredient and we will confirm whether the data is available."),
     "primary": (T("طلب معلومات عن منتج", "Request product information"), "product-information-request.html"),
     "secondary": (T("تواصل معنا", "Contact us"), "contact.html")},
]

PRODUCT_SEARCH = [
    {"t": "directory", "search_only": True, "eyebrow": T("البحث في المنتجات", "Product search"),
     "title": T("ابحث بالاسم أو المادة الفعالة أو التصنيف", "Search by name, active ingredient or category"),
     "lead": T("البحث فوري داخل البيانات المنشورة. النتائج تتحدث أثناء الكتابة دون إعادة تحميل الصفحة.",
               "Search is instant across published data. Results update as you type without reloading the page.")},
    {"t": "note", "text": T("مصدر البيانات هو لوحة إدارة الموقع. أي منتج غير موجود في النتائج لم يُنشر بعد أو لم تُستكمل بياناته.",
                             "Data comes from the site admin panel. Any product missing from results has not been published yet or its data is incomplete.")},
]

MEDICAL_SECTOR = [
    {"t": "cards", "eyebrow": T("الجمهور", "Audiences"),
     "title": T("محتوى مخصص لكل جمهور طبي", "Dedicated content for each medical audience"),
     "lead": T("نفس المنتج يُقرأ بشكل مختلف من الطبيب والصيدلي والمستشفى. لذلك نفصل المادة ونراجعها قبل النشر.",
               "The same product is read differently by a physician, a pharmacist and a hospital. We separate the material and review it before publishing."),
     "items": [
        {"icon": "stethoscope", "title": T("للأطباء", "For physicians"), "text": T("الاستطباب، الجرعة، التحذيرات، والتداخلات بمصدر واضح.", "Indication, dose, warnings and interactions with a clear source."), "href": "for-physicians.html"},
        {"icon": "pill", "title": T("للصيادلة", "For pharmacists"), "text": T("الشكل الصيدلاني، التخزين، البدائل، والتعامل مع الاستفسار.", "Dosage form, storage, alternatives and handling enquiries."), "href": "for-pharmacists.html"},
        {"icon": "building", "title": T("للمستشفيات", "For hospitals"), "text": T("مواصفات، وثائق توريد، وظروف نقل قابلة للإثبات.", "Specifications, procurement documents and provable transport conditions."), "href": "for-hospitals.html"},
        {"icon": "book", "title": T("الموارد العلمية", "Scientific resources"), "text": T("مراجع معلنة ومواد تعليمية محدودة المصدر.", "Declared references and sourced educational material."), "href": "scientific-resources.html"},
     ]},
    {"t": "cards", "alt": True, "eyebrow": T("قنوات أخرى", "Other channels"),
     "title": T("تواصل علمي منظم", "Structured scientific contact"),
     "items": [
        {"icon": "calendar", "title": T("الفعاليات والمؤتمرات", "Events and conferences"), "text": T("ما نشارك فيه وما نتعلمه من الأسئلة المتكررة.", "What we attend and what we learn from recurring questions."), "href": "medical-events.html"},
        {"icon": "mail", "title": T("الفريق العلمي", "Scientific team"), "text": T("قناة مباشرة لسؤال علمي محدد.", "A direct channel for a specific scientific question."), "href": "medical-team-contact.html"},
        {"icon": "book", "title": T("التعليم المستمر", "Continuing education"), "text": T("مواد موجزة قابلة للتطبيق في الممارسة.", "Concise material applicable in practice."), "href": "continuing-education.html"},
     ]},
    {"t": "note", "text": T("المحتوى المنشور تعريفي ومهني، ولا يُعد استشارة طبية فردية. القرار العلاجي يعود للطبيب المعالج بالاستناد إلى النشرة المعتمدة.",
                             "Published content is informational and professional, and is not individual medical advice. Therapeutic decisions remain with the treating physician, based on the approved leaflet.")},
    {"t": "cta", "title": T("هل لديك سؤال علمي محدد؟", "Do you have a specific scientific question?"),
     "text": T("أرسل اسم المنتج وسؤالك وصفتك المهنية، وسيصلك رد موثق من الفريق العلمي.",
              "Send the product name, your question and your professional role, and you will receive a documented answer from the scientific team."),
     "primary": (T("تواصل مع الفريق العلمي", "Contact the scientific team"), "medical-team-contact.html"),
     "secondary": (T("طلب معلومات عن منتج", "Request product information"), "product-information-request.html")},
]

NEWS = [
    {"t": "news", "eyebrow": T("الأخبار", "News"), "title": T("أحدث ما نُشر", "Latest published")},
    {"t": "cards", "alt": True, "eyebrow": T("أقسام مرتبطة", "Related sections"),
     "title": T("أين تجد بقية المحتوى", "Where to find the rest"),
     "items": [
        {"icon": "calendar", "title": T("الفعاليات", "Events"), "text": T("الفعاليات والمؤتمرات ذات الصلة.", "Related events and conferences."), "href": "events.html"},
        {"icon": "book", "title": T("الإعلانات والتحديثات", "Announcements"), "text": T("تحديثات قصيرة عن الخدمة والمواعيد.", "Short updates about service and schedules."), "href": "announcements.html"},
        {"icon": "globe", "title": T("المصطلحات الدوائية", "Pharma glossary"), "text": T("مسرد موحد للمصطلحات المهنية.", "A standard glossary of professional terms."), "href": "glossary.html"},
        {"icon": "file", "title": T("الأسئلة الشائعة", "FAQ"), "text": T("إجابات عن الأسئلة المتكررة.", "Answers to frequently asked questions."), "href": "faq.html"},
     ]},
]

CONTACT = [
    {"t": "form", "form_type": "contact",
     "eyebrow": T("تواصل", "Contact"),
     "title": T("أرسل طلبك", "Send your request"),
     "lead": T("املأ الحقول التالية بدقة. كلما كان الطلب أوضح كان الرد أسرع وأدق.",
               "Complete the fields below accurately. The clearer the request, the faster and more precise the answer.")},
    {"t": "cards", "alt": True, "eyebrow": T("قنوات مباشرة", "Direct channels"),
     "title": T("أو تواصل فورًا", "Or reach us directly"),
     "items": [
        {"icon": "phone", "title": T("هاتف", "Phone"), "text": T("+964 771 055 7972", "+964 771 055 7972"), "href": "tel:+9647710557972"},
        {"icon": "whatsapp", "title": T("واتساب", "WhatsApp"), "text": T("مراسلة سريعة خلال ساعات العمل", "Quick messaging during working hours"), "href": "https://wa.me/9647710557972"},
        {"icon": "mail", "title": T("البريد الرسمي", "Official email"), "text": T("info@almaspharma.com", "info@almaspharma.com"), "href": "mailto:info@almaspharma.com"},
     ]},
    {"t": "note", "text": T("الموقع في بغداد، العراق. الزيارات تُرتَّب مسبقًا عبر القنوات الرسمية أعلاه.",
                             "The office is in Baghdad, Iraq. Visits are arranged in advance through the official channels above.")},
]

FAQ_LAYOUT = [
    {"t": "faq", "eyebrow": T("الأسئلة الشائعة", "FAQ"),
     "title": T("أسئلة تصلنا فعليًا", "Questions we actually receive"),
     "lead": T("إن لم تجد سؤالك، أرسله عبر نموذج التواصل وسنضيفه إن كان متكررًا.",
               "If your question is not here, send it through the contact form; we add recurring ones.")},
    {"t": "cards", "alt": True, "eyebrow": T("أقسام مرتبطة", "Related"),
     "title": T("هل تبحث عن شيء آخر؟", "Looking for something else?"),
     "items": [
        {"icon": "users", "title": T("أسئلة الشراكة", "Partnership FAQ"), "text": T("أسئلة تتعلق بالنطاق والعقد والالتزامات.", "Questions about scope, contract and obligations."), "href": "partnership-faq.html"},
        {"icon": "globe", "title": T("المصطلحات الدوائية", "Pharma glossary"), "text": T("تعريفات موحدة للمصطلحات الشائعة.", "Standard definitions of common terms."), "href": "glossary.html"},
        {"icon": "mail", "title": T("تواصل معنا", "Contact us"), "text": T("قناة رسمية لسؤال جديد.", "An official channel for a new question."), "href": "contact.html"},
     ]},
]

CAREERS = [
    {"t": "steps", "eyebrow": T("الوظائف", "Careers"),
     "title": T("كيف تنضم إلى الفريق", "How to join the team"),
     "lead": T("نبحث عن أشخاص دقيقين لا متسرعين. العمل الدوائي لا يحتمل التخمين.",
               "We look for precise people, not hasty ones. Pharmaceutical work does not tolerate guesswork."),
     "items": [
        (T("اختر المجال", "Choose the area"), T("تنظيمي، علمي، تجاري، أو تشغيلي — حدد أين تستطيع الإضافة فعلًا.",
                                               "Regulatory, scientific, commercial or operational — specify where you can genuinely add value.")),
        (T("أرسل سيرة مختصرة", "Send a short CV"), T("سيرة من صفحتين ورسالة توضح ما أنجزته، لا ما تتمناه.",
                                                   "A two-page CV and a note explaining what you have delivered, not what you wish for.")),
        (T("مراجعة أولية", "Initial review"), T("نراجع الملاءمة للمجال، ونرد على كل طلب بشكل واضح.",
                                              "We review fit for the area, and answer every application clearly.")),
        (T("مقابلة عمل", "Interview"), T("مقابلة فنية قصيرة تقيس الدقة في التعامل مع المعلومة.",
                                        "A short technical interview measuring precision in handling information.")),
     ]},
    {"t": "note", "text": T("لا توجد حاليًا وظائف معلنة بأسماء أو أعداد. التقديم استباقي ويُحفظ في سجل المرشحين، ويُرسل إلى ridha@almaspharma.com.",
                             "There are currently no advertised vacancies with titles or numbers. Applications are speculative, kept in the candidate record, and sent to ridha@almaspharma.com.")},
    {"t": "cta", "title": T("أرسل سيرتك", "Send your CV"),
     "text": T("اكتب في العنوان: التقديم — المجال الذي تستهدفه.",
              "Write in the subject line: Application — the area you are targeting."),
     "primary": (T("البريد الرسمي", "Official email"), "mailto:ridha@almaspharma.com"),
     "secondary": (T("تواصل معنا", "Contact us"), "contact.html")},
]

PARTNER_PORTAL = [
    {"t": "cards", "eyebrow": T("بوابة الشركاء", "Partner portal"),
     "title": T("مساحة منظمة لمتابعة الطلبات والوثائق", "A structured space for requests and documents"),
     "lead": T("البوابة ليست حسابًا مفتوحًا؛ الوصول يُمنح بطلب رسمي إلى الفريق، للحفاظ على سرية الوثائق التجارية.",
               "The portal is not an open account; access is granted through an official request to the team, to protect the confidentiality of commercial documents."),
     "items": [
        {"icon": "file", "title": T("الوثائق", "Documents"), "text": T("ملف المنتج، النشرة، ووثائق التسجيل في مكان واحد.", "Product file, leaflet and registration documents in one place.")},
        {"icon": "chart", "title": T("الطلبات", "Requests"), "text": T("متابعة حالة كل طلب بمرجع واضح ومسؤول محدد.", "Tracking each request with a clear reference and a named owner.")},
        {"icon": "users", "title": T("الدعم", "Support"), "text": T("قناة دعم واحدة للاستفسارات التشغيلية.", "A single support channel for operational enquiries.")},
     ]},
    {"t": "steps", "alt": True, "eyebrow": T("كيف يعمل الوصول", "How access works"),
     "title": T("ثلاث خطوات", "Three steps"),
     "items": [
        (T("طلب رسمي", "Official request"), T("أرسل طلبًا من بريد الشركة الرسمي موضحًا نوع الوثائق المطلوبة.",
                                             "Send a request from the company's official email stating the documents needed.")),
        (T("تحقق", "Verification"), T("نتحقق من الصفة والصلاحية قبل منح الوصول.",
                                     "We verify role and authority before granting access.")),
        (T("تفعيل", "Activation"), T("يُخصص مرجع واحد للشركة وقناة تواصل معتمدة.",
                                    "One reference is assigned per company and an approved contact channel.")),
     ]},
    {"t": "note", "text": T("لا توجد حاليًا حسابات دخول آلية على الموقع. الوصول يُرتَّب يدويًا عبر الفريق، وأي رابط دخول يُرسل من بريد رسمي فقط.",
                             "There are currently no automated accounts on the site. Access is arranged manually by the team, and any access link is sent only from an official email.")},
    {"t": "cta", "title": T("طلب الوصول", "Request access"),
     "text": T("أرسل طلبك عبر القناة الرسمية مع اسم الشركة ونوع الوثائق.",
              "Send your request through the official channel with the company name and document type."),
     "primary": (T("نموذج التواصل", "Contact form"), "contact.html"),
     "secondary": (T("دعم الشركاء", "Partner support"), "partner-support.html")},
]

GLOSSARY_LAYOUT = [{"t": "glossary"}]

PARTNER_FAQ_LAYOUT = [
    {"t": "faq", "eyebrow": T("أسئلة الشراكة", "Partnership FAQ"),
     "title": T("قبل التوقيع، هذه هي الأسئلة", "Before signing, these are the questions"),
     "lead": T("نطاق، التزامات، قياس نتائج، وتعديل العقد — بإجابات مباشرة.",
               "Scope, obligations, measurement and contract amendments — answered directly.")},
    {"t": "cards", "alt": True, "eyebrow": T("الخطوة التالية", "Next step"),
     "title": T("إن كان النموذج مناسبًا", "If the model fits"),
     "items": [
        {"icon": "file", "title": T("طلب التمثيل", "Representation request"), "text": T("أرسل بيانات الشركة والمنتج والسوق.", "Send company, product and market details."), "href": "representation-request.html"},
        {"icon": "handshake", "title": T("نموذج الوكالة", "Agency model"), "text": T("كيف تُقسَّم الصلاحيات والمسؤوليات.", "How mandates and responsibilities are split."), "href": "agency-model.html"},
        {"icon": "shield", "title": T("تقييم الشركاء", "Due diligence"), "text": T("ما نراجعه قبل بدء التعاون.", "What we review before starting."), "href": "due-diligence.html"},
     ]},
]

PARTNERSHIP_FORM = [
    {"t": "form", "form_type": "partnership",
     "eyebrow": T("طلب شراكة", "Partnership request"),
     "title": T("قدّم طلب شراكة أو وكالة", "Submit a partnership or agency request"),
     "lead": T("اذكر في الرسالة: اسم الشركة، المنتج أو المنتجات، السوق المستهدف، ونوع التعاون المطلوب. سنعود إليك بنطاق عمل أولي.",
               "In your message, include: company name, product(s), target market and the type of cooperation requested. We will come back with an initial scope.")},
    {"t": "note", "text": T("لا تُرسل بيانات شخصية حساسة أو وثائق سرية في الرسالة الأولى. تُطلب الوثائق لاحقًا عبر قناة آمنة بعد التقييم المبدئي.",
                             "Do not send sensitive personal data or confidential documents in the first message. Documents are requested later through a secure channel after initial assessment.")},
    {"t": "cards", "alt": True, "eyebrow": T("قبل الإرسال", "Before sending"),
     "title": T("ما الذي يسرّع الرد", "What speeds up the answer"),
     "items": [
        {"icon": "building", "title": T("بيانات الشركة", "Company details"), "text": T("الاسم الرسمي، بلد المنشأ، ونشاط الشركة.", "Official name, country of origin and activity.")},
        {"icon": "pill", "title": T("المنتج", "The product"), "text": T("الاسم، المادة الفعالة، والشكل الصيدلاني.", "Name, active ingredient and dosage form.")},
        {"icon": "globe", "title": T("السوق", "The market"), "text": T("العراق أو الأردن أو كلاهما، مع الأولوية.", "Iraq, Jordan or both, with priority.")},
     ]},
]

PRODUCT_INFO_FORM = [
    {"t": "form", "form_type": "product_info",
     "eyebrow": T("طلب معلومات", "Information request"),
     "title": T("اطلب معلومات علمية عن منتج", "Request scientific information about a product"),
     "lead": T("اذكر اسم المنتج وسؤالك بدقة، وصفتك المهنية (طبيب، صيدلي، مستشفى). الرد يختلف بحسب الجمهور.",
               "State the product name and your question precisely, plus your professional role (physician, pharmacist, hospital). The answer differs by audience.")},
    {"t": "note", "text": T("لا نقدّم استشارة طبية فردية أو توصية علاجية. الرد يقتصر على المعلومة العلمية المعتمدة والمراجع المتاحة.",
                             "We do not provide individual medical advice or therapeutic recommendations. Answers are limited to approved scientific information and available references.")},
    {"t": "cards", "alt": True, "eyebrow": T("قبل الطلب", "Before requesting"),
     "title": T("ساعدنا على الرد بدقة", "Help us answer precisely"),
     "items": [
        {"icon": "search", "title": T("ابحث في الدليل", "Search the directory"), "text": T("قد تكون المعلومة منشورة أصلًا في دليل المنتجات.", "The information may already be published in the product directory."), "href": "product-search.html"},
        {"icon": "book", "title": T("النشرة العلمية", "Scientific leaflet"), "text": T("المرجع المعتمد لكل معلومة عن المنتج.", "The approved reference for product information."), "href": "scientific-leaflets.html"},
        {"icon": "shield", "title": T("اليقظة الدوائية", "Pharmacovigilance"), "text": T("للإبلاغ عن أثر غير مرغوب، استخدم هذه القناة.", "To report an adverse effect, use this channel."), "href": "pharmacovigilance.html"},
     ]},
]

CUSTOM = {
    "home": HOME,
    "about": ABOUT,
    "leadership": LEADERSHIP,
    "products-overview": PRODUCTS_OVERVIEW,
    "product-search": PRODUCT_SEARCH,
    "medical-sector": MEDICAL_SECTOR,
    "news": NEWS,
    "contact": CONTACT,
    "faq": FAQ_LAYOUT,
    "careers": CAREERS,
    "partner-portal": PARTNER_PORTAL,
    "glossary": GLOSSARY_LAYOUT,
    "partnership-faq": PARTNER_FAQ_LAYOUT,
    "partnership-request": PARTNERSHIP_FORM,
    "product-information-request": PRODUCT_INFO_FORM,
}

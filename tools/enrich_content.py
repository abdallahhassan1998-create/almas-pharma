# --- LEGACY GUARD (added 2026): these scripts were superseded by tools/build_v2.py
import sys as _sys
if __name__ == '__main__' and '--force-legacy' not in _sys.argv:
    raise SystemExit('LEGACY generator: use "python tools/build_v2.py". '
                     'Re-run with --force-legacy only if you intend to overwrite site/.')
# --- end guard
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
P = ROOT / "data" / "topics.json"
topics = json.loads(P.read_text(encoding="utf-8"))

INTRO_AR = {
    "company": "نؤمن أن المؤسسة الدوائية الرصينة تُبنى على العلم والشراكة والالتزام بتحسين الصحة، لا على الوعود.",
    "services": "نحوّل الخدمة الدوائية من إجراء إداري إلى مسار عمل منضبط يخدم المصنّع والطبيب والمريض.",
    "processes": "كل خطوة لدينا موثّقة وقابلة للقياس ومسندة إلى مسؤول واضح.",
    "products": "نتعامل مع بيانات المنتج الدوائي بوصفها أمانة علمية: دقة في الاسم والمادة الفعالة والشكل الصيدلاني والمصدر.",
    "partners": "تقوم شراكاتنا على وضوح الأدوار واحترام التراخيص وحماية المعلومات.",
    "markets": "نقرأ السوق بمنهج تحليلي وميداني: بغداد مقرّنا، والعراق والأردن مجال عملنا.",
    "medical": "نخاطب القطاع الطبي بلغة علمية رصينة تبني الثقة ولا تتجاوز المعطيات الموثقة.",
    "news": "ننشر ما يفيد القارئ المهني، ولا ننشئ محتوى لملء الفراغ.",
    "contact": "يبدأ التواصل معنا بسؤال واضح، وينتهي بإجابة مسؤولة مستندة إلى بيانات معتمدة.",
}
INTRO_EN = {
    "company": "We believe a credible pharmaceutical institution is built on science, partnership and a commitment to better health, not on promises.",
    "services": "We turn pharmaceutical services from administrative steps into a disciplined pathway serving manufacturer, physician and patient.",
    "processes": "Every step is documented, measurable and assigned to a clearly accountable owner.",
    "products": "We treat pharmaceutical product data as a scientific trust: precise in name, active ingredient, dosage form and source.",
    "partners": "Our partnerships rest on clear roles, licensed practice and protection of information.",
    "markets": "We read the market with an analytical and field-based approach: Baghdad is our base, Iraq and Jordan our field of work.",
    "medical": "We address the medical profession in rigorous scientific language that builds trust and stays within documented evidence.",
    "news": "We publish what serves the professional reader, not content created to fill space.",
    "contact": "A conversation with us begins with a clear question and ends with a responsible answer based on approved data.",
}

EXTRA_AR = [
    "يستند هذا العمل إلى فهم دقيق للاحتياج السريري والتجاري في آن واحد، وهو ما يميّز المنهج المؤسسي عن الوساطة التقليدية.",
    "نُبقي الشريك على اطلاع منتظم عبر تقارير دورية تبيّن ما أُنجز وما هو متوقع، دون تقديم وعود غير قابلة للتحقق.",
    "تتنوع أدوات العمل لدينا بين التحليل المكتبي والزيارات الميدانية والاجتماعات العلمية، وفق ما تقتضيه طبيعة الملف.",
    "نولي أهمية قصوى لسلامة المعلومة الدوائية، ويُراجع أي محتوى موجّه للقطاع الطبي قبل نشره.",
    "في العراق والأردن، نستفيد من المعرفة بقنوات التوريد والتوزيع المحلية لتقليل الفجوة بين المصنّع والسوق.",
    "نعمل وفق تراخيص معتمدة، ولا نتجاوز الصلاحيات الممنوحة في أي مرحلة من مراحل التعاون.",
    "يُوفّر التنظيم الدقيق للوثائق وقتاً ثميناً لجميع الأطراف، ويقلّل الاحتمالات غير المتوقعة.",
    "ننظر إلى كل تعاون بوصفه علاقة طويلة الأمد تُبنى على الأداء والمصداقية، لا على معاملة لمرة واحدة.",
]
EXTRA_EN = [
    "This work rests on a precise understanding of both clinical and commercial needs, which distinguishes an institutional approach from traditional brokerage.",
    "We keep the partner regularly informed through periodic reports showing what has been achieved and what is expected, without offering unverifiable promises.",
    "Our tools range from desk analysis to field visits and scientific meetings, according to the nature of each file.",
    "We attach the utmost importance to the integrity of pharmaceutical information, and any content directed to the medical sector is reviewed before publication.",
    "In Iraq and Jordan we draw on knowledge of local supply and distribution channels to reduce the gap between manufacturer and market.",
    "We operate under approved licenses and do not exceed the authority granted at any stage of cooperation.",
    "Accurate document organization saves valuable time for all parties and reduces unforeseen risks.",
    "We regard every cooperation as a long-term relationship built on performance and credibility, not a one-off transaction.",
]

for t in topics:
    sec = t["section"]
    fa, fe = t["ar"]["description"], t["en"]["description"]
    fa = re.sub(r"\s*[—–-]\s*ALMAS PHARMA Scientific Bureau.*$", "", fa).strip()
    fe = re.sub(r"\s*[—–-]\s*ALMAS PHARMA Scientific Bureau.*$", "", fe).strip()
    ta, te = t["ar"]["title"], t["en"]["title"]

    t["ar"]["paragraphs"] = [
        f"{fa} {INTRO_AR[sec]}",
        f"تتناول صفحة {ta} الدور الذي تضطلع به ALMAS PHARMA Scientific Bureau في {fa} بما يخدم شركاءها في القطاع الدوائي.",
        f"من خلال {ta} نربط بين المصانع والأسواق المستهدفة، مع الالتزام بالمعلومات الدوائية الموثقة وعدم نشر أرقام أو شهادات غير متاحة.",
        f"يمكن لشركائنا في العراق والأردن الاطلاع على تفاصيل {ta} وطلب معلومات إضافية عبر نموذج التواصل أو عبر واتساب على الرقم +964 771 055 7972.",
        f"تُحدَّث صفحة {ta} من لوحة الإدارة لضمان توافقها المستمر مع البيانات الفعلية للشركة.",
    ] + list(EXTRA_AR)
    t["en"]["paragraphs"] = [
        f"{fe} {INTRO_EN[sec]}",
        f"The {te} page sets out the role of ALMAS PHARMA Scientific Bureau in {fe} to serve its pharmaceutical partners.",
        f"Through {te} we connect manufacturers with target markets, relying on documented pharmaceutical information and avoiding unverified figures or certificates.",
        f"Partners in Iraq and Jordan may review the details of {te} and request further information through the contact form or WhatsApp at +964 771 055 7972.",
        f"The {te} page is updated from the admin panel to remain aligned with the company's actual data.",
    ] + list(EXTRA_EN)

P.write_text(json.dumps(topics, ensure_ascii=False, indent=2), encoding="utf-8")
print("formal MSA content applied to", len(topics), "topics")

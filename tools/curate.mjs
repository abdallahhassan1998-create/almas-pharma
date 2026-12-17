/**
 * tools/curate.mjs — STEP 2 of the pipeline.
 * raw extraction (data/ar/_raw) → curated page JSON (data/ar) for the given batch.
 * - restructures blocks into semantic sections/items with stable keys
 * - applies ONLY glossary-approved term substitutions, and logs every one
 * - never invents content; every string comes from the raw extraction
 *
 *   node tools/curate.mjs about vision-mission values ...
 */
import fs from 'node:fs';
import path from 'node:path';

const ROOT = process.cwd();
const LANG = (() => { const i = process.argv.indexOf('--lang'); return i > -1 ? process.argv[i + 1] : 'ar'; })();
const RAW = path.join(ROOT, 'data', LANG, '_raw');
const OUT = path.join(ROOT, 'data', LANG);
const glossary = JSON.parse(fs.readFileSync(path.join(ROOT, LANG === 'en' ? 'data/glossary-en.json' : 'data/glossary.json'), 'utf8'));
const keys = JSON.parse(fs.readFileSync(path.join(ROOT, 'data/canonical-keys.json'), 'utf8'));
const CANONICAL = new Set([...(keys.owner_approved || []), ...(keys.structural || [])]);

const argv = process.argv.slice(2);
const BATCH = argv.filter((a, i) => a !== '--lang' && argv[i - 1] !== '--lang');
if (!BATCH.length) {
  BATCH.push(...fs.readdirSync(RAW).filter(f => f.endsWith('.json')).map(f => f.replace(/\.json$/, '')).sort());
}

const BASE = 'https://almas-pharma.vercel.app/' + LANG + '/';
const sectionKeyByEyebrow = {
  'ما نفعله': 'services', 'الخدمات': 'services',
  'كيف نعمل': 'process', 'آليات العمل': 'process',
  'الحضور': 'presence', 'المحفظة': 'portfolio', 'القطاع الطبي': 'audience',
  'عن الشركة': 'about', 'آخر المستجدات': 'news', 'أسئلة متكررة': 'faq',
  'العمق العلمي': 'pillars', 'الشركاء': 'partners', 'الأسواق': 'markets',
  'التواصل': 'contact', 'المنتجات': 'products', 'الشركة': 'company',
  'ما يميزنا': 'differentiators', 'بنظرة سريعة': 'facts',
  'القيادة': 'leadership', 'الإدارة والقيادة': 'leadership', 'مبادئ الإدارة': 'management_principles',
  'نظرة عملية': 'overview', 'المخرجات': 'outputs', 'مسار العمل': 'workflow', 'استكشف': 'explore',
  'من نحن': 'intro',
  'دليل المنتجات': 'explore', 'تصفح حسب': 'explore', 'البحث في المنتجات': 'explore',
  'بوابة الشركاء': 'outputs', 'الخطوة التالية': 'next_step',
  'طلب شراكة': 'cta', 'قبل الإرسال': 'facts',
  'الجمهور': 'audience', 'قنوات أخرى': 'explore',
  'الأخبار': 'news', 'أقسام مرتبطة': 'explore', 'مسرد': 'facts',
  'تواصل': 'contact', 'قنوات مباشرة': 'contact',
  'طلب معلومات': 'cta', 'قبل الطلب': 'facts'
};
const KEY_BY_TITLE = [
  { re: /الخطوة التالية|لنناقش|تواصل مع|هل تحتاج|هل هذا ما تبحث عنه/, key: 'next_step' },
  { re: /next step|let'?s discuss|talk to|need more detail|looking for this|clear next step/i, key: 'next_step' }
];

/* English eyebrows (site/en) → same frozen vocabulary */
const EN_EYEBROW = {
  'What we do': 'services', 'Services': 'services',
  'How we work': 'process', 'Working path': 'process', 'Careers': 'process', 'How access works': 'process',
  'Presence': 'presence', 'Portfolio': 'portfolio', 'Medical sector': 'audience', 'Audiences': 'audience',
  'About us': 'about', 'Who we are': 'intro', 'Latest': 'news', 'News': 'news',
  'FAQ': 'faq', 'Partnership FAQ': 'faq', 'Scientific depth': 'pillars',
  'Contact': 'contact', 'Direct channels': 'contact',
  'What defines us': 'differentiators', 'At a glance': 'facts', 'Glossary': 'facts',
  'Management principles': 'management_principles', 'Leadership': 'leadership',
  'In practice': 'overview', 'Outputs': 'outputs', 'Explore': 'explore',
  'Related': 'explore', 'Related sections': 'explore', 'Other channels': 'explore',
  'Partner portal': 'outputs', 'Next step': 'next_step',
  'Partnership request': 'cta', 'Information request': 'cta',
  'Before sending': 'facts', 'Before requesting': 'facts',
  'Product search': 'explore', 'Product directory': 'explore', 'Browse by': 'explore'
};
const eyebrowMap = LANG === 'en' ? EN_EYEBROW : sectionKeyByEyebrow;

// approved term substitutions (from the glossary review)
const TERMS = LANG === 'en' ? (glossary.term_substitutions || []) : [
  { from: 'تسجيل المنتجات', to: 'التسجيل الدوائي', glossary: 'drug_registration' },
  { from: 'محتوى مُراجع', to: 'محتوى علمي مُراجَع', glossary: 'scientific_review' },
  { from: 'الاعتماد العالمي', to: 'الاعتماد التنظيمي', glossary: 'regulatory_compliance' }
];

const DIALECT = LANG === 'en' ? [] : ['شنو', 'شلون', 'نسوي', 'هواية', 'باچر', 'أكو', 'ماكو', 'چان', 'هسه'];
const BANNED = LANG === 'en' ? (glossary.banned_claims || []) : ['الأفضل', 'الرائد', 'مضمون', 'بدون أعراض', 'لا تُنافس', 'الأول في'];

const slugifyHref = (href) => {
  if (!href) return null;
  return path.basename(href).replace(/\.html?$/, '').replace(/[^a-z0-9_-]+/gi, '_').toLowerCase() || null;
};

const isText = (v) => typeof v === 'string' && v.trim().length > 0;

function makeNormalizer(log) {
  return (value, jsonPath) => {
    if (!isText(value)) return value;
    let out = value;
    for (const t of TERMS) {
      if (t.from === 'الامتثال واليقظة') continue;
      if (out.includes(t.from)) {
        out = out.split(t.from).join(t.to);
        log.push({ path: jsonPath, from: t.from, to: t.to, glossary: t.glossary });
      }
    }
    // «الامتثال واليقظة» → «الامتثال واليقظة الدوائية» (avoid double suffix)
    const re = /الامتثال واليقظة(?! الدوائية)/g;
    if (re.test(out)) {
      out = out.replace(re, 'الامتثال واليقظة الدوائية');
      log.push({ path: jsonPath, from: 'الامتثال واليقظة', to: 'الامتثال واليقظة الدوائية', glossary: 'pharmacovigilance' });
    }
    return out;
  };
}

const scan = (text) => ({
  dialect: DIALECT.filter(w => text.includes(w)),
  banned: LANG === 'en'
    ? BANNED.filter(w => new RegExp('(^|[^a-z])' + w.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + '([^a-z]|$)', 'i').test(text))
    : BANNED.filter(w => text.includes(w))
});

let built = 0;
for (const slug of BATCH) {
  const rawFile = path.join(RAW, slug + '.json');
  if (!fs.existsSync(rawFile)) { console.error('MISSING RAW:', slug); process.exit(1); }
  const raw = JSON.parse(fs.readFileSync(rawFile, 'utf8'));

  const normalizations = [];
  const N = makeNormalizer(normalizations);
  const textBuf = [];

  const out = {
    $schema: 'almas/page@1',
    lang: LANG,
    dir: LANG === 'ar' ? 'rtl' : 'ltr',
    slug,
    status: 'review',
    source: raw.source,
    meta: {
      title: N(raw.meta.title, 'meta.title'),
      description: N(raw.meta.meta?.description || '', 'meta.description'),
      canonical: BASE + slug + '.html',
      og_title: N(raw.meta.meta?.['og:title'] || raw.meta.title, 'meta.og_title'),
      og_description: N(raw.meta.meta?.['og:description'] || '', 'meta.og_description'),
      og_image: raw.meta.meta?.['og:image'] || '',
      robots: raw.meta.meta?.robots || 'index,follow'
    },
    crumbs: raw.crumbs || [],
    sections: []
  };
  textBuf.push(out.meta.title, out.meta.description);

  const usedKeys = new Set();
  const uniqKey = (base) => {
    let k = base || 'section';
    let i = 2;
    while (usedKeys.has(k)) k = base + '_' + i++;
    usedKeys.add(k);
    return k;
  };

  raw.blocks.forEach((b, bi) => {
    const sec = { type: b.type };
    if (b.eyebrow) sec.eyebrow = N(b.eyebrow, `sections[${bi}].eyebrow`);
    const key = eyebrowMap[b.eyebrow]
      || (b.type === 'page-hero' ? 'hero'
        : b.type === 'faq' ? 'faq'
        : b.type === 'quote' ? 'quote'
        : b.type === 'cta' ? 'cta'
        : b.type === 'steps' ? 'process'
        : (KEY_BY_TITLE.find(k => k.re.test(b.heading || b.title || '')) || {}).key
        || (b.paragraphs && b.paragraphs.length && !b.items ? 'facts' : (LANG === 'en' ? (b.items ? 'explore' : 'facts') : 'section_' + (bi + 1))));
    sec.key = uniqKey(key);
    const baseKey = sec.key.replace(/_\d+$/, '');
    if (!CANONICAL.has(baseKey)) {
      console.error(`✗ ${slug}: section key "${sec.key}" is not in data/canonical-keys.json (vocabulary is frozen)`);
      process.exit(1);
    }

    if (b.title) sec.title = N(b.title, `sections[${bi}].title`);
    if (b.heading) sec.title = N(b.heading, `sections[${bi}].title`);
    if (b.kicker) sec.kicker = N(b.kicker, `sections[${bi}].kicker`);
    if (b.lead) sec.lead = N(b.lead, `sections[${bi}].lead`);
    if (b.text) sec.text = N(b.text, `sections[${bi}].text`);
    if (b.cite) sec.cite = N(b.cite, `sections[${bi}].cite`);
    if (b.chips?.length) sec.chips = b.chips.map((c, i) => N(c, `sections[${bi}].chips[${i}]`));
    if (b.points?.length) sec.points = b.points.map((c, i) => N(c, `sections[${bi}].points[${i}]`));
    if (b.paragraphs?.length) sec.paragraphs = b.paragraphs.map((c, i) => N(c, `sections[${bi}].paragraphs[${i}]`));
    if (b.image?.src) sec.image = b.image;
    if (b.actions?.length) sec.actions = b.actions.map(a => ({ label: N(a.label, `sections[${bi}].actions.label`), href: a.href }));

    if (b.items?.length) {
      const itemKeys = new Set();
      sec.items = b.items.map((it, ii) => {
        const itemKey = slugifyHref(it.href) || ('item_' + (ii + 1));
        let k = itemKey, n = 2;
        while (itemKeys.has(k)) k = itemKey + '_' + n++;
        itemKeys.add(k);
        if (b.type === 'strip') {
          return { key: k, value: N(it.title, `sections[${bi}].items[${ii}].value`), label: N(it.text, `sections[${bi}].items[${ii}].label`) };
        }
        if (b.type === 'faq') {
          return { key: k, q: N(it.q, `sections[${bi}].items[${ii}].q`), a: N(it.a, `sections[${bi}].items[${ii}].a`) };
        }
        const o = { key: k };
        if (it.tag) o.tag = it.tag;
        o.title = N(it.title, `sections[${bi}].items[${ii}].title`);
        o.text = N(it.text, `sections[${bi}].items[${ii}].text`);
        if (it.cta) o.cta = N(it.cta, `sections[${bi}].items[${ii}].cta`);
        if (it.href) o.href = it.href;
        if (it.image?.src) o.image = it.image;
        return o;
      });
    }

    textBuf.push(...[sec.title, sec.lead, sec.text, ...(sec.points || []), ...(sec.paragraphs || []),
      ...(sec.items || []).flatMap(i => [i.title, i.text])].filter(Boolean));
    usedKeys.add(sec.key);
    out.sections.push(sec);
  });

  const allText = textBuf.join(' \n ');
  const s = scan(allText);
  out.flags = { dialect: [...new Set(s.dialect)], banned_claims: [...new Set(s.banned)] };
  out.normalizations = normalizations;

  fs.writeFileSync(path.join(OUT, slug + '.json'), JSON.stringify(out, null, 2) + '\n', 'utf8');
  built++;
  console.log('curated', slug.padEnd(22), '| sections:', String(out.sections.length).padStart(2),
    '| terms applied:', normalizations.length, '| dialect:', out.flags.dialect.length, '| banned:', out.flags.banned_claims.length);
}
console.log('batch curated:', built);

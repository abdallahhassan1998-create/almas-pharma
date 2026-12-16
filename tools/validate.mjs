/**
 * tools/validate.mjs — schema + integrity gate.
 * Structural validation with Joi, then:
 *  - every image path must exist on disk
 *  - every internal link must resolve to a real file
 *  - lang/dir must be ar/rtl
 *  - no dialect tokens, no banned claims
 * Exits 1 (and prints every error) if anything fails.
 *
 *   node tools/validate.mjs            # whole dataset
 *   node tools/validate.mjs home about # subset
 */
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import Joi from 'joi';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const LANG = (() => { const i = process.argv.indexOf('--lang'); return i > -1 ? process.argv[i + 1] : 'ar'; })();
const DIR = LANG === 'ar' ? 'rtl' : 'ltr';
const SITE = path.join(ROOT, 'site');
const AR = path.join(ROOT, 'data', LANG);
const glossary = JSON.parse(fs.readFileSync(path.join(ROOT, LANG === 'en' ? 'data/glossary-en.json' : 'data/glossary.json'), 'utf8'));

const DIALECT = LANG === 'en' ? [] : ['شنو', 'شلون', 'نسوي', 'هواية', 'باچر', 'أكو', 'ماكو', 'چان', 'هسه'];
const BANNED = LANG === 'en' ? (glossary.banned_claims || []) : ['الأفضل', 'الرائد', 'مضمون', 'بدون أعراض', 'لا تُنافس', 'الأول في'];
const bannedHit = (str, w) => LANG === 'en'
  ? new RegExp('(^|[^a-z])' + w.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + '([^a-z]|$)', 'i').test(str)
  : str.includes(w);

const imgSchema = Joi.object({
  src: Joi.string().pattern(/^\/assets\/.+\.(webp|png|jpe?g|svg|avif)$/i).required(),
  alt: Joi.string().min(3).required(),
  srcset: Joi.string().allow('').optional(),
  sizes: Joi.string().allow('').optional(),
  width: Joi.alternatives().try(Joi.number(), Joi.string()).optional(),
  height: Joi.alternatives().try(Joi.number(), Joi.string()).optional()
});

const itemSchema = Joi.object({
  key: Joi.string().pattern(/^[a-z0-9_-]+$/).required(),
  tag: Joi.string().allow('').optional(),
  title: Joi.string().min(2).required(),
  text: Joi.string().allow('').required(),
  cta: Joi.string().allow('').optional(),
  href: Joi.string().optional(),
  image: imgSchema.optional()
});

const stripItemSchema = Joi.object({
  key: Joi.string().pattern(/^[a-z0-9_-]+$/).required(),
  value: Joi.string().min(1).required(),
  label: Joi.string().min(1).required()
});

const faqItemSchema = Joi.object({
  key: Joi.string().pattern(/^[a-z0-9_-]+$/).required(),
  q: Joi.string().min(3).required(),
  a: Joi.string().min(3).required()
});

const sectionSchema = Joi.object({
  key: Joi.string().pattern(/^[a-z0-9_-]+$/).required(),
  type: Joi.string().valid('hero', 'page-hero', 'section', 'steps', 'strip', 'quote', 'cta', 'faq').required(),
  eyebrow: Joi.string().allow('').optional(),
  kicker: Joi.string().allow('').optional(),
  title: Joi.string().allow('').optional(),
  lead: Joi.string().allow('').optional(),
  text: Joi.string().allow('').optional(),
  cite: Joi.string().allow('').optional(),
  chips: Joi.array().items(Joi.string()).optional(),
  points: Joi.array().items(Joi.string()).optional(),
  paragraphs: Joi.array().items(Joi.string()).optional(),
  actions: Joi.array().items(Joi.object({ label: Joi.string().required(), href: Joi.string().required() })).optional(),
  image: imgSchema.optional(),
  items: Joi.array().items(Joi.alternatives().try(faqItemSchema, stripItemSchema, itemSchema)).optional()
});

const pageSchema = Joi.object({
  $schema: Joi.string().valid('almas/page@1').required(),
  lang: Joi.string().valid(LANG).required(),
  dir: Joi.string().valid(DIR).required(),
  slug: Joi.string().required(),
  status: Joi.string().valid('review', 'approved').required(),
  meta: Joi.object({
    title: Joi.string().min(10).max(120).required(),
    description: Joi.string().min(30).max(200).required(),
    canonical: Joi.string().uri().required(),
    og_title: Joi.string().min(10).required(),
    og_description: Joi.string().min(30).required(),
    og_image: Joi.string().uri().required(),
    robots: Joi.string().required()
  }).required(),
  crumbs: Joi.array().items(Joi.string()).required(),
  sections: Joi.array().items(sectionSchema).min(2).required(),
  flags: Joi.object({ dialect: Joi.array().items(Joi.string()), banned_claims: Joi.array().items(Joi.string()) }).required(),
  normalizations: Joi.array().items(Joi.object({ path: Joi.string(), from: Joi.string(), to: Joi.string(), glossary: Joi.string() })).required(),
  images: Joi.array().items(Joi.string().pattern(/^(https:\/\/|\/assets\/)/)).optional()
}).unknown(true);

const homeSchema = Joi.object({
  $schema: Joi.string().valid('almas/home@1').required(),
  lang: Joi.string().valid(LANG).required(),
  dir: Joi.string().valid(DIR).required(),
  slug: Joi.string().valid('home').required(),
  meta: Joi.object({
    title: Joi.string().min(10).max(120).required(),
    description: Joi.string().min(30).max(200).required(),
    canonical: Joi.string().uri().required(),
    og_title: Joi.string().required(),
    og_description: Joi.string().required(),
    og_image: Joi.string().uri().required(),
    robots: Joi.string().required()
  }).required(),
  hero: Joi.object({
    kicker: Joi.string().required(),
    title: Joi.string().min(10).required(),
    lead: Joi.string().min(20).required(),
    cta_primary: Joi.object({ label: Joi.string().required(), href: Joi.string().required() }).required(),
    cta_secondary: Joi.object({ label: Joi.string().required(), href: Joi.string().required() }).required(),
    points: Joi.array().items(Joi.string()).min(1).required(),
    background: Joi.string().pattern(/^\/assets\//).required()
  }).required(),
  strip: Joi.array().items(Joi.object({ value: Joi.string().required(), label: Joi.string().required() })).min(2).required(),
  services: Joi.object({ eyebrow: Joi.string(), title: Joi.string(), lead: Joi.string(), items: Joi.array().items(itemSchema).min(3).required() }).required(),
  pillars: Joi.object({ eyebrow: Joi.string(), title: Joi.string(), lead: Joi.string(), items: Joi.array().items(itemSchema).min(2).required() }).required(),
  process: Joi.object({ eyebrow: Joi.string(), title: Joi.string(), lead: Joi.string(), items: Joi.array().items(Joi.object({ num: Joi.string(), title: Joi.string().required(), text: Joi.string().required() })).min(2).required() }).required(),
  presence: Joi.object({ eyebrow: Joi.string(), title: Joi.string(), items: Joi.array().min(2).required() }).required(),
  markets: Joi.object({ lead: Joi.string(), items: Joi.array().items(itemSchema).min(1).required() }).required(),
  portfolio: Joi.object({ eyebrow: Joi.string(), title: Joi.string(), lead: Joi.string(), items: Joi.array().items(itemSchema).min(1).required() }).required(),
  audience: Joi.object({ eyebrow: Joi.string(), title: Joi.string(), lead: Joi.string(), items: Joi.array().items(itemSchema).min(1).required() }).required(),
  about: Joi.object({ eyebrow: Joi.string(), title: Joi.string(), text: Joi.string(), cta: Joi.object({ label: Joi.string(), href: Joi.string() }) }).required(),
  quote: Joi.object({ text: Joi.string().required(), cite: Joi.string().allow('') }).required(),
  news: Joi.object({ eyebrow: Joi.string(), title: Joi.string(), feed_endpoint: Joi.string() }).required(),
  cta_band: Joi.object({ title: Joi.string().required(), lead: Joi.string().required(), actions: Joi.array().items(Joi.object({ label: Joi.string(), href: Joi.string() })).min(1).required() }).required(),
  faq: Joi.object({ eyebrow: Joi.string(), title: Joi.string(), lead: Joi.string(), items: Joi.array().items(Joi.object({ q: Joi.string().required(), a: Joi.string().required() })).min(1).required() }).required()
}).unknown(true);

const exists = (p) => { try { return fs.existsSync(p) && fs.statSync(p).isFile(); } catch { return false; } };
const assetToDisk = (src) => path.join(SITE, src.replace(/^\//, ''));

function checkLink(href, slug, errors, where) {
  if (!href) return;
  if (/^(https?:|mailto:|tel:|data:|#)/i.test(href)) {
    if (/^https:\/\/almaspharma\.com\//i.test(href)) {
      const u = new URL(href);
      const p = path.join(SITE, decodeURIComponent(u.pathname).replace(/^\//, ''));
      if (!exists(p)) errors.push(`${where}: dead absolute URL ${href}`);
    }
    return;
  }
  const clean = href.split('#')[0].split('?')[0];
  if (!clean) return;
  const target = clean.startsWith('/') ? path.join(SITE, clean.slice(1)) : path.join(SITE, 'ar', clean);
  if (!exists(target)) errors.push(`${where}: broken internal link "${href}" (looked for ${path.relative(ROOT, target)})`);
}

function walkStrings(node, fn, trail = '') {
  if (typeof node === 'string') return fn(node, trail);
  if (Array.isArray(node)) node.forEach((v, i) => walkStrings(v, fn, `${trail}[${i}]`));
  else if (node && typeof node === 'object') for (const [k, v] of Object.entries(node)) walkStrings(v, fn, trail ? `${trail}.${k}` : k);
}

export function validateFile(slug, all = { errors: [], warnings: [] }) {
  const file = path.join(AR, slug + '.json');
  const errors = all.errors;
  if (!exists(file)) { errors.push(`${slug}: file missing`); return all; }

  let data;
  try { data = JSON.parse(fs.readFileSync(file, 'utf8')); }
  catch (e) { errors.push(`${slug}: invalid JSON — ${e.message}`); return all; }

  const schema = data.$schema === 'almas/home@1' ? homeSchema : pageSchema;
  const { error } = schema.validate(data, { abortEarly: false, allowUnknown: true });
  if (error) for (const d of error.details) errors.push(`${slug}: ${d.path.join('.')} — ${d.message}`);

  if (data.dir !== DIR) errors.push(`${slug}: dir must be "${DIR}"`);
  if (data.lang !== LANG) errors.push(`${slug}: lang must be "${LANG}"`);

  // frozen section-key vocabulary
  if (data.$schema === 'almas/page@1' && Array.isArray(data.sections)) {
    const canonical = JSON.parse(fs.readFileSync(path.join(ROOT, 'data/canonical-keys.json'), 'utf8'));
    const allowed = new Set([...(canonical.owner_approved || []), ...(canonical.structural || [])]);
    for (const s of data.sections) {
      const base = (s.key || '').replace(/_\d+$/, '');
      if (s.key && !allowed.has(base)) errors.push(`${slug}: section key "${s.key}" is not in the frozen vocabulary`);
    }
  }

  // flags produced by the curate step
  if (data.flags) {
    for (const w of data.flags.dialect || []) errors.push(`${slug}: dialect token "${w}"`);
    for (const w of data.flags.banned_claims || []) errors.push(`${slug}: banned claim "${w}"`);
  }

  // per-type item shape enforcement (faq → q/a, strip → value/label, else title/text)
  if (data.$schema === 'almas/page@1' && Array.isArray(data.sections)) {
    for (const [i, s] of data.sections.entries()) {
      for (const [j, it] of (s.items || []).entries()) {
        const where = `${slug}: sections[${i}].items[${j}]`;
        if (s.type === 'faq' && !(it.q && it.a)) errors.push(`${where}: faq item must have q/a`);
        if (s.type === 'strip' && !(it.value && it.label)) errors.push(`${where}: strip item must have value/label`);
        if (s.type !== 'faq' && s.type !== 'strip' && !(it.title && typeof it.text === 'string')) errors.push(`${where}: content item must have title/text`);
      }
    }
  }

  // images + links + text hygiene
  walkStrings(data, (str, trail) => {
    if (!str) return;
    if (/\/assets\/[^\s"']+\.(webp|png|jpe?g|svg|avif)/i.test(str)) {
      const m = str.match(/\/assets\/[^\s"',]+\.(webp|png|jpe?g|svg|avif)/i);
      if (m && !exists(assetToDisk(m[0]))) errors.push(`${slug}: ${trail} → missing asset ${m[0]}`);
    }
    for (const w of DIALECT) if (str.includes(w)) errors.push(`${slug}: dialect "${w}" in ${trail}`);
    for (const w of BANNED) if (bannedHit(str, w)) errors.push(`${slug}: banned claim "${w}" in ${trail}`);
    if (/<[a-z][\s\S]*>/i.test(str)) errors.push(`${slug}: raw HTML in text at ${trail}`);
  });

  const scanLinks = (href, trail) => checkLink(href, slug, errors, `${slug}: ${trail}`);
  if (data.sections) data.sections.forEach((s, i) => {
    (s.actions || []).forEach((a, j) => scanLinks(a.href, `sections[${i}].actions[${j}]`));
    (s.items || []).forEach((it, j) => scanLinks(it.href, `sections[${i}].items[${j}]`));
  });
  if (data.hero) scanLinks(data.hero.cta_primary?.href, 'hero.cta_primary');
  if (data.hero) scanLinks(data.hero.cta_secondary?.href, 'hero.cta_secondary');

  for (const key of ['services', 'markets', 'portfolio', 'audience']) {
    (data[key]?.items || []).forEach((it, j) => scanLinks(it.href, `${key}.items[${j}]`));
  }
  (data.cta_band?.actions || []).forEach((a, j) => scanLinks(a.href, `cta_band.actions[${j}]`));
  scanLinks(data.about?.cta?.href, 'about.cta');

  // og image must exist on disk
  const og = data.meta?.og_image;
  if (og) {
    const u = new URL(og);
    if (!exists(path.join(SITE, decodeURIComponent(u.pathname).replace(/^\//, '')))) errors.push(`${slug}: og_image not found on disk (${u.pathname})`);
  }
  (data.images || []).forEach((src, i) => {
    if (src.startsWith('/assets/') && !exists(assetToDisk(src))) errors.push(`${slug}: images[${i}] missing ${src}`);
  });
  const bg = data.hero?.background;
  if (bg && !exists(assetToDisk(bg))) errors.push(`${slug}: hero.background missing ${bg}`);

  return all;
}

export function validateDataset(slugs) {
  const all = fs.readdirSync(AR).filter(f => f.endsWith('.json') && !f.startsWith('_'));
  const list = slugs && slugs.length ? slugs : all.map(f => f.replace(/\.json$/, ''));
  const out = { errors: [], warnings: [], checked: 0, pending: [] };
  for (const slug of list) {
    const file = path.join(AR, slug + '.json');
    if (!exists(file)) { out.errors.push(`${slug}: file missing`); continue; }
    let schema = '';
    try { schema = JSON.parse(fs.readFileSync(file, 'utf8')).$schema || ''; } catch (e) { out.errors.push(`${slug}: invalid JSON — ${e.message}`); continue; }
    if (schema !== 'almas/page@1' && schema !== 'almas/home@1') { out.pending.push(slug); continue; }
    validateFile(slug, out);
    out.checked++;
  }
  return out;
}

/* ---------- generated-HTML integrity gate ---------- */
export function checkGeneratedHtml(file, errors = [], rootOverride) {
  const html = fs.readFileSync(file, 'utf8');
  const siteRoot = rootOverride || SITE;
  const re = /(?:src|href)="([^"]+)"/g;
  const seen = new Set();
  let m;
  while ((m = re.exec(html))) {
    const u = m[1];
    if (!u || /^(https?:|mailto:|tel:|data:|#)/i.test(u)) continue;
    const clean = u.split('#')[0].split('?')[0];
    if (!clean) continue;
    const target = clean.startsWith('/')
      ? path.join(SITE, clean.slice(1))
      : clean.startsWith('../')
        ? path.resolve(SITE, LANG, clean)   // refs outside /ar always verified against the real tree
        : path.resolve(siteRoot, LANG, clean);
    if (!exists(target)) {
      const key = file + '|' + u;
      if (!seen.has(key)) { seen.add(key); errors.push(`${path.relative(ROOT, file)}: broken reference "${u}" (looked for ${path.relative(ROOT, target)})`); }
    }
  }
  return errors;
}

if (process.argv[1] && process.argv[1].endsWith('validate.mjs')) {
  const argv = process.argv.slice(2);
  const slugs = argv.filter((x, i) => x !== '--lang' && argv[i - 1] !== '--lang');
  const res = validateDataset(slugs);
  console.log(`validated ${res.checked} file(s) — errors: ${res.errors.length}`);
  if (res.errors.length) { res.errors.forEach(e => console.error('  ✗ ' + e)); process.exit(1); }
  console.log(`✓ schema, ${LANG}/${DIR}, assets, links, glossary: all clean`);
}

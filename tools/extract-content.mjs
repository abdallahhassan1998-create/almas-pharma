/**
 * tools/extract-content.mjs
 * STEP 1 — content extraction (i18n).
 * Reads site/ar/*.html READ-ONLY and writes one JSON per page to data/ar/<slug>.json
 * plus data/ar/_shared.json (header / nav / drawer / footer) and data/ar/_index.json.
 *
 * Nothing in site/ is written. Keys are semantic and stable.
 */
import fs from 'node:fs';
import path from 'node:path';
import { parse } from 'node-html-parser';

const ROOT = process.cwd();
const LANG = (() => { const i = process.argv.indexOf('--lang'); return i > -1 ? process.argv[i + 1] : 'ar'; })();
const SRC_DIR = path.join(ROOT, 'site', LANG);
const OUT_DIR = path.join(ROOT, 'data', LANG);

const norm = (s) => (s || '').replace(/[\u00a0\u200c\u200f]/g, ' ').replace(/\s+/g, ' ').trim();
const uniq = (arr) => arr.filter((v, i) => v && arr.indexOf(v) === i);

function textOf(el) {
  if (!el) return '';
  return norm(el.innerHTML.replace(/<(svg|script|style)[\s\S]*?<\/\1>/gi, ' ').replace(/<[^>]+>/g, ' '));
}

function metaMap(root) {
  const meta = {};
  for (const tag of root.querySelectorAll('meta')) {
    const k = tag.getAttribute('name') || tag.getAttribute('property');
    const v = tag.getAttribute('content');
    if (k && v && !/^og:(image:width|image:height)$/.test(k)) meta[k] = norm(v);
  }
  const canonical = root.querySelector('link[rel=canonical]')?.getAttribute('href') || '';
  return { title: textOf(root.querySelector('title')), canonical, meta };
}

function parseNav(doc) {
  const groups = [];
  for (const item of doc.querySelectorAll('.nav__item')) {
    const link = item.querySelector('.nav__link');
    const cols = [];
    for (const col of item.querySelectorAll('.mega__col')) {
      const title = textOf(col.querySelector('h3'));
      const links = col.querySelectorAll('.mega__list a').map(a => ({ label: textOf(a), href: a.getAttribute('href') || '' }));
      cols.push({ title, links });
    }
    const promo = item.querySelector('.mega__promo');
    groups.push({
      label: textOf(link),
      href: link?.getAttribute('href') || '',
      columns: cols,
      promo: promo ? { title: textOf(promo.querySelector('strong')), text: textOf(promo.querySelector('p')), cta: { label: textOf(promo.querySelector('.link-arrow')), href: promo.querySelector('a')?.getAttribute('href') || '' } } : null
    });
  }
  return groups;
}

function parseDrawer(doc) {
  return doc.querySelectorAll('.drawer__group').map(g => ({
    title: textOf(g.querySelector('summary')),
    links: g.querySelectorAll('.drawer__links a').map(a => ({ label: textOf(a), href: a.getAttribute('href') || '' }))
  }));
}

function parseFooter(doc) {
  const f = doc.querySelector('.site-footer');
  if (!f) return null;
  const cols = f.querySelectorAll('.footer__grid > div:not(.footer__brand)').map(c => ({
    title: textOf(c.querySelector('h3')),
    links: c.querySelectorAll('a').map(a => ({ label: textOf(a), href: a.getAttribute('href') || '' }))
  }));
  return {
    brand_text: textOf(f.querySelector('.footer__brand p')),
    brand_note: textOf(f.querySelector('.footer-note')),
    columns: cols,
    legal: f.querySelectorAll('.footer__legal a').map(a => ({ label: textOf(a), href: a.getAttribute('href') || '' })),
    copyright: textOf(f.querySelector('.footer__legal p'))
  };
}

function parseTopbar(doc) {
  const t = doc.querySelector('.topbar');
  if (!t) return null;
  return {
    contacts: t.querySelectorAll('.topbar__list li').map(li => ({ text: textOf(li), href: li.querySelector('a')?.getAttribute('href') || '' })),
    badge: textOf(t.querySelector('.topbar__badge')),
    lang: { label: textOf(t.querySelector('.lang-top')), href: t.querySelector('.lang-top')?.getAttribute('href') || '', lang: t.querySelector('.lang-top')?.getAttribute('lang') || '' }
  };
}

function parseImage(img) {
  if (!img) return null;
  const abs = (u) => (u || '').replace(/(^|\s)(\.\.\/)+assets\//g, '$1/assets/').trim();
  return {
    src: abs(img.getAttribute('src')),
    alt: norm(img.getAttribute('alt') || ''),
    srcset: abs(img.getAttribute('srcset') || ''),
    sizes: img.getAttribute('sizes') || '',
    width: img.getAttribute('width') || '',
    height: img.getAttribute('height') || ''
  };
}

function parseActions(scope) {
  return scope.querySelectorAll('.hero__actions a, .cta-band a, .section__head a').map(a => ({
    label: textOf(a), href: a.getAttribute('href') || '', variant: a.getAttribute('class') || ''
  }));
}

function parseSection(sec) {
  const cls = sec.getAttribute('class') || '';
  const head = sec.querySelector('.section__head') || sec;
  const block = { type: 'section', class: cls };

  const eyebrow = head.querySelector('.eyebrow');
  const h = head.querySelector('h2') || head.querySelector('h1');
  const lead = head.querySelector('p');
  if (eyebrow) block.eyebrow = textOf(eyebrow);
  if (h) block.heading = textOf(h);
  if (lead) block.lead = textOf(lead);

  const hero = sec.querySelector('.hero__in');
  if (hero) {
    block.type = 'hero';
    block.kicker = textOf(sec.querySelector('.hero__kicker'));
    block.title = textOf(sec.querySelector('h1'));
    block.lead = textOf(sec.querySelector('.hero__lead'));
    block.actions = parseActions(sec);
    block.points = sec.querySelectorAll('.hero__points li').map(textOf);
    block.image = parseImage(sec.querySelector('.hero__media img'));
  }

  const pageHero = sec.querySelector('.page-hero__in');
  if (pageHero) {
    block.type = 'page-hero';
    block.title = textOf(sec.querySelector('h1'));
    block.lead = textOf(sec.querySelector('.page-hero__lead'));
    block.chips = sec.querySelectorAll('.chip').map(textOf);
    block.image = parseImage(sec.querySelector('.page-hero__media img'));
  }

  // card grids
  const cards = sec.querySelectorAll('article.card, article.pillar, article.stage, .stage, li.step');
  if (cards.length) {
    block.type = sec.querySelector('ol.steps') ? 'steps' : block.type;
    block.items = cards.map(c => ({
      title: textOf(c.querySelector('h3') || c.querySelector('h2')),
      text: textOf(c.querySelector('p')),
      cta: textOf(c.querySelector('.card__more, .link-arrow')),
      href: c.querySelector('a')?.getAttribute('href') || '',
      image: parseImage(c.querySelector('img')),
      tag: textOf(c.querySelector('.pillar__tag'))
    })).filter(i => i.title || i.text);
  }

  // definition lists (glossary, spec tables)
  if (!block.items) {
    const dts = sec.querySelectorAll('dt');
    if (dts.length) {
      block.items = dts.map(dt => {
        const dd = dt.nextElementSibling;
        const isDD = dd && /^dd$/i.test(dd.rawTagName || '');
        return {
          title: textOf(dt),
          text: isDD ? textOf(dd) : '',
          cta: '',
          href: '',
          image: null,
          tag: ''
        };
      }).filter(i => i.title);
    }
  }

  // tables (glossary, spec sheets)
  if (!block.items) {
    const rows = sec.querySelectorAll('table tbody tr');
    if (rows.length) {
      block.items = rows.map(tr => {
        const cells = tr.querySelectorAll('td');
        return {
          title: textOf(cells[0]),
          text: textOf(cells[1]),
          cta: '',
          href: '',
          image: null,
          tag: ''
        };
      }).filter(i => i.title);
      const cap = sec.querySelector('table caption');
      if (cap) block.note = textOf(cap);
    }
  }

  // fallback: list items that carry a heading (timelines, numbered lists, feature lists)
  if (!block.items) {
    const lis = sec.querySelectorAll('li').filter(li => li.querySelector('h3, h4, b, strong'));
    if (lis.length) {
      block.items = lis.map(li => ({
        title: textOf(li.querySelector('h3, h4, b, strong')),
        text: textOf(li.querySelector('p')) || norm(li.text.replace(textOf(li.querySelector('h3, h4, b, strong')), '')),
        cta: '',
        href: li.querySelector('a')?.getAttribute('href') || '',
        image: parseImage(li.querySelector('img')),
        tag: ''
      })).filter(i => i.title || i.text);
    }
  }

  // accordions / faq
  const details = sec.querySelectorAll('details');
  if (details.length) {
    block.type = 'faq';
    block.items = details.map(d => ({ q: textOf(d.querySelector('summary')), a: textOf(d.querySelector('p')) }));
  }

  // strip cells / stats
  const cells = sec.querySelectorAll('.strip__cell, .stat, .fact');
  if (cells.length && !block.items) {
    block.type = 'strip';
    block.items = cells.map(c => ({ title: textOf(c.querySelector('b, strong')), text: textOf(c.querySelector('span')) }));
  }

  // generic list paragraphs (lead body copy directly under the container)
  const loose = [];
  for (const p of sec.querySelectorAll('.container > p, .container > .note, .container > .lead')) {
    const t = textOf(p);
    if (t) loose.push(t);
  }
  if (loose.length) block.paragraphs = uniq(loose);

  // cta band
  if (sec.querySelector('.cta-band')) {
    block.type = 'cta';
    block.heading = textOf(sec.querySelector('.cta-band h2, .cta-band h3'));
    block.lead = textOf(sec.querySelector('.cta-band p'));
    block.actions = parseActions(sec);
  }

  // pull quote
  const bq = sec.querySelector('blockquote');
  if (bq) {
    block.type = 'quote';
    const cite = bq.querySelector('cite, footer');
    const citeText = cite ? textOf(cite) : '';
    let qt = textOf(bq);
    if (citeText && qt.endsWith(citeText)) qt = norm(qt.slice(0, -citeText.length));
    block.text = qt;
    if (citeText) block.cite = citeText;
  }

  // strip out empty blocks
  if (block.title && block.heading === block.title) delete block.heading;
  const meaningful = ['eyebrow', 'heading', 'lead', 'title', 'text', 'items', 'paragraphs', 'points'].some(k => block[k] && (!Array.isArray(block[k]) || block[k].length));
  return meaningful ? block : null;
}

const shared = {};
const index = [];
const files = fs.readdirSync(SRC_DIR).filter(f => f.endsWith('.html')).sort();
fs.mkdirSync(OUT_DIR, { recursive: true });

let totalStrings = 0;

for (const file of files) {
  const slug = file.replace(/\.html$/, '');
  const html = fs.readFileSync(path.join(SRC_DIR, file), 'utf8');
  const root = parse(html, { comment: false });

  const page = {
    $schema: 'almas/content-page@1',
    lang: root.querySelector('html')?.getAttribute('lang') || LANG,
    dir: root.querySelector('html')?.getAttribute('dir') || (LANG === 'ar' ? 'rtl' : 'ltr'),
    slug,
    source: 'site/' + LANG + '/' + file,
    meta: metaMap(root),
    crumbs: root.querySelectorAll('.crumbs li').map(textOf).filter(Boolean),
    blocks: []
  };

  const main = root.querySelector('main#main');
  if (main) {
    for (const sec of main.querySelectorAll('section')) {
      const b = parseSection(sec);
      if (b) page.blocks.push(b);
    }
  }

  if (!shared.header) {
    shared.header = { topbar: parseTopbar(root), nav: parseNav(root), drawer: parseDrawer(root) };
    shared.footer = parseFooter(root);
  }

  const json = JSON.stringify(page, null, 2);
  totalStrings += (json.match(/"[^"]+"/g) || []).length;

  // provenance: always keep the mechanical extraction
  const rawDir = path.join(OUT_DIR, '_raw');
  fs.mkdirSync(rawDir, { recursive: true });
  fs.writeFileSync(path.join(rawDir, slug + '.json'), json + '\n', 'utf8');

  // never overwrite a curated page (hand-authored content)
  const target = path.join(OUT_DIR, slug + '.json');
  let curated = false;
  if (fs.existsSync(target)) {
    try { curated = JSON.parse(fs.readFileSync(target, 'utf8')).$schema !== 'almas/content-page@1'; } catch { curated = false; }
  }
  if (!curated) fs.writeFileSync(target, json + '\n', 'utf8');

  index.push({ slug, title: page.meta.title, blocks: page.blocks.length, curated });
}

fs.writeFileSync(path.join(OUT_DIR, '_shared.json'), JSON.stringify({
  $schema: 'almas/shared@1',
  lang: 'ar',
  dir: 'rtl',
  ...shared
}, null, 2) + '\n', 'utf8');

fs.writeFileSync(path.join(OUT_DIR, '_index.json'), JSON.stringify({ pages: index }, null, 2) + '\n', 'utf8');

const empty = index.filter(p => p.blocks === 0);
console.log('pages extracted :', index.length);
console.log('json strings     :', totalStrings);
console.log('blocks total     :', index.reduce((s, p) => s + p.blocks, 0));
console.log('pages with 0 blocks:', empty.length, empty.slice(0, 5).map(p => p.slug).join(', '));
console.log('shared keys      :', Object.keys(shared.header || {}).join(', '), '|', Object.keys(shared.footer || {}).join(', '));

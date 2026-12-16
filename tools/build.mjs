/**
 * tools/build.mjs — full site build (AR).
 *   node tools/build.mjs             → staging output in build/ar/ + all gates
 *   node tools/build.mjs --write-site → also copies build/ar/*.html into site/ar (with backup)
 *
 * Gates: data validation → render → per-page ref check → per-page structure check.
 */
import fs from 'node:fs';
import path from 'node:path';
import nunjucks from 'nunjucks';
import { validateDataset, checkGeneratedHtml } from './validate.mjs';

const ROOT = process.cwd();
const LANG = (() => { const i = process.argv.indexOf('--lang'); return i > -1 ? process.argv[i + 1] : 'ar'; })();
const AR = path.join(ROOT, 'data', LANG);
const OUT = path.join(ROOT, 'build', LANG);
const WRITE_SITE = process.argv.includes('--write-site');

/* ---------- gate 1: data ---------- */
const slugs = fs.readdirSync(AR)
  .filter(f => f.endsWith('.json') && !f.startsWith('_'))
  .map(f => f.replace(/\.json$/, ''))
  .sort();

const gate = validateDataset(slugs);
if (gate.errors.length) {
  console.error('✗ BUILD ABORTED — data validation failed (' + gate.errors.length + '):');
  gate.errors.slice(0, 40).forEach(e => console.error('   ' + e));
  process.exit(1);
}
console.log('✓ data gate: ' + gate.checked + ' pages validated, 0 errors');

const env = nunjucks.configure([ROOT, path.join(ROOT, 'components'), path.join(ROOT, 'layouts')], {
  autoescape: true, noCache: true, throwOnUndefined: false, trimBlocks: true, lstripBlocks: true
});

const shared = JSON.parse(fs.readFileSync(path.join(AR, '_shared.json'), 'utf8'));
const snippetsAll = JSON.parse(fs.readFileSync(path.join(AR, '_snippets.json'), 'utf8'));
const asset_v = Math.floor(fs.statSync(path.join(ROOT, 'site/assets/style.css')).mtimeMs / 1000);
const year = new Date().getFullYear();

fs.rmSync(OUT, { recursive: true, force: true });
fs.mkdirSync(OUT, { recursive: true });

const broken = [];
const structural = [];
let built = 0;

for (const slug of slugs) {
  const page = JSON.parse(fs.readFileSync(path.join(AR, slug + '.json'), 'utf8'));
  const rawFile = path.join(AR, '_raw', slug + '.json');
  const raw = fs.existsSync(rawFile) ? JSON.parse(fs.readFileSync(rawFile, 'utf8')) : { blocks: [] };
  const sectionClasses = (raw.blocks || []).map(b => b.class || '');
  const snippets = snippetsAll[slug] || {};

  const tpl = page.$schema === 'almas/home@1' ? 'pages/home.njk' : 'pages/page.njk';
  const html = await new Promise((resolve, reject) => {
    env.render(tpl, { page, shared, lang: page.lang, dir: page.dir, asset_v, year, sectionClasses, snippets },
      (err, out) => (err ? reject(err) : resolve(out)));
  });

  const dest = path.join(OUT, slug + '.html');
  fs.writeFileSync(dest, html, 'utf8');
  built++;

  /* ---------- gate 3: structure ---------- */
  const h1s = (html.match(/<h1\b/g) || []).length;
  if (h1s !== 1) structural.push(`${slug}: expected exactly 1 <h1>, found ${h1s}`);
  const wantDir = LANG === 'ar' ? 'rtl' : 'ltr';
  if (!new RegExp('dir="' + wantDir + '"').test(html)) structural.push(`${slug}: missing dir="${wantDir}"`);
  if (!new RegExp('lang="' + LANG + '"').test(html)) structural.push(`${slug}: missing lang="${LANG}"`);
  if (!html.includes('skip-link')) structural.push(`${slug}: missing skip link`);
  if (!html.includes('<main id="main">')) structural.push(`${slug}: missing main landmark`);
  if (/<img(?![^>]*\balt=)/.test(html)) structural.push(`${slug}: <img> without alt`);
}

/* ---------- gate 2: references (staging root) ---------- */
for (const slug of slugs) checkGeneratedHtml(path.join(OUT, slug + '.html'), broken, path.join(ROOT, 'build'));

if (broken.length || structural.length) {
  console.error('✗ BUILD FAILED');
  broken.slice(0, 40).forEach(e => console.error('   ref: ' + e));
  structural.slice(0, 40).forEach(e => console.error('   html: ' + e));
  process.exit(1);
}

console.log('✓ rendered: ' + built + ' pages → ' + path.relative(ROOT, OUT));
console.log('✓ references: 0 broken · structure: 1 h1 + ' + LANG + '/' + (LANG === 'ar' ? 'rtl' : 'ltr') + ' + landmarks + alt on all images');

/* ---------- optional cutover ---------- */
if (WRITE_SITE) {
  const stamp = new Date().toISOString().replace(/[:.]/g, '-');
  const backup = path.join(ROOT, 'backups', 'site-' + LANG + '-' + stamp);
  fs.cpSync(path.join(ROOT, 'site', LANG), backup, { recursive: true });
  console.log('✓ backup: ' + path.relative(ROOT, backup));

  let written = 0;
  for (const slug of slugs) {
    fs.copyFileSync(path.join(OUT, slug + '.html'), path.join(ROOT, 'site', LANG, slug + '.html'));
    written++;
  }
  console.log('✓ cutover: ' + written + ' files written to site/' + LANG + '/');

  const post = [];
  for (const slug of slugs) checkGeneratedHtml(path.join(ROOT, 'site', LANG, slug + '.html'), post);
  if (post.length) {
    console.error('✗ POST-CUTOVER check failed (' + post.length + '):');
    post.slice(0, 40).forEach(e => console.error('   ' + e));
    console.error('   backups kept at ' + path.relative(ROOT, backup));
    process.exit(1);
  }
  console.log('✓ post-cutover reference check: 0 broken');
}

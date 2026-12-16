/**
 * tools/extract-snippets.mjs
 * Pulls the interactive parts the text extractor cannot represent — forms and
 * JS widgets (product directory, news feed) — as exact markup snippets, keyed by
 * page slug + section index. Nothing in site/ is modified.
 */
import fs from 'node:fs';
import path from 'node:path';
import { parse } from 'node-html-parser';

const LANG = (() => { const i = process.argv.indexOf('--lang'); return i > -1 ? process.argv[i + 1] : 'ar'; })();
const SRC = path.join(process.cwd(), 'site', LANG);
const OUT = path.join(process.cwd(), 'data', LANG, '_snippets.json');

const snippets = {};
let forms = 0, widgets = 0;

for (const file of fs.readdirSync(SRC).filter(f => f.endsWith('.html')).sort()) {
  const slug = file.replace(/\.html$/, '');
  const html = fs.readFileSync(path.join(SRC, file), 'utf8');
  const root = parse(html);
  const sections = root.querySelectorAll('main#main > section');
  const pageSnippets = {};

  sections.forEach((sec, i) => {
    const form = sec.querySelector('form');
    if (form) {
      pageSnippets[i] = { kind: 'form', html: form.outerHTML };
      forms++;
    }
    const widget = sec.querySelector('[data-directory], [data-news-feed]');
    if (widget) {
      pageSnippets[i] = { kind: widget.hasAttribute('data-directory') ? 'directory' : 'news-feed', html: widget.outerHTML };
      widgets++;
    }
  });

  if (Object.keys(pageSnippets).length) snippets[slug] = pageSnippets;
}

fs.writeFileSync(OUT, JSON.stringify(snippets, null, 2) + '\n', 'utf8');
console.log('pages with snippets:', Object.keys(snippets).length, '| forms:', forms, '| widgets:', widgets);
for (const [slug, s] of Object.entries(snippets)) {
  console.log('  ' + slug.padEnd(28), Object.entries(s).map(([i, v]) => `[${i}]${v.kind}`).join(' '));
}

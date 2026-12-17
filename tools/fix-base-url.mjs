import { readdir, readFile, writeFile } from 'node:fs/promises';
import path from 'node:path';

const HAS = /https?:\/\/(?:www\.)?almaspharma\.com/;
const RE  = /https?:\/\/(?:www\.)?almaspharma\.com/g;
const TO  = 'https://almas-pharma.vercel.app';
const DIRS = ['data', 'tools', 'components', 'layouts', 'pages'];
const EXT  = ['.json', '.njk', '.mjs', '.js', '.html', '.yml', '.md'];
const EXTRA = ['site/sitemap.xml', 'site/robots.txt', 'site/404.html'];

async function walk(dir) {
  const out = [];
  for (const e of await readdir(dir, { withFileTypes: true })) {
    const p = path.join(dir, e.name);
    if (e.isDirectory()) out.push(...await walk(p));
    else out.push(p);
  }
  return out;
}

let rewritten = 0;
const touched = [];

async function process(f) {
  const src = await readFile(f, 'utf8');
  if (!HAS.test(src)) return;
  await writeFile(f, src.replace(RE, TO), 'utf8');
  rewritten++;
  touched.push(f);
}

for (const d of DIRS) {
  try {
    for (const f of await walk(d)) {
      if (!EXT.includes(path.extname(f).toLowerCase())) continue;
      await process(f);
    }
  } catch (err) { console.log('skip ' + d + ': ' + err.message); }
}

for (const f of EXTRA) {
  try { await process(f); } catch (err) { console.log('skip ' + f + ': ' + err.message); }
}

console.log('REWRITTEN = ' + rewritten);
console.log(touched.slice(0, 8).join(' | '));

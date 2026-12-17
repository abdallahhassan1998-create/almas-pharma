import sharp from 'sharp';
import { readdir, stat, rename, unlink } from 'node:fs/promises';
import path from 'node:path';

const ROOT = 'site/assets';
const MAX_W = 1600;

async function walk(dir) {
  const out = [];
  for (const e of await readdir(dir, { withFileTypes: true })) {
    const p = path.join(dir, e.name);
    if (e.isDirectory()) out.push(...(await walk(p)));
    else {
      const ext = path.extname(e.name).toLowerCase();
      if (ext === '.jpg' || ext === '.jpeg' || ext === '.png') out.push(p);
    }
  }
  return out;
}

const files = await walk(ROOT);
let before = 0, after = 0, changed = 0, failed = 0;

for (const f of files) {
  const st = await stat(f);
  before += st.size;
  const tmp = f + '.opt';
  try {
    const meta = await sharp(f, { failOn: 'none' }).metadata();
    const base = sharp(f, { failOn: 'none' }).rotate().resize({ width: MAX_W, withoutEnlargement: true });
    if (meta.format === 'png') {
      await base.png({ compressionLevel: 9, palette: true, quality: 80 }).toFile(tmp);
    } else {
      await base.jpeg({ quality: 80, mozjpeg: true, progressive: true }).toFile(tmp);
    }
    const ns = await stat(tmp);
    if (ns.size < st.size) { await rename(tmp, f); after += ns.size; changed++; }
    else { await unlink(tmp); after += st.size; }
  } catch (err) {
    failed++;
    after += st.size;
    try { await unlink(tmp); } catch {}
  }
}

console.log('files=' + files.length + ' changed=' + changed + ' failed=' + failed);
console.log('before=' + (before/1048576).toFixed(1) + 'MB after=' + (after/1048576).toFixed(1) + 'MB saved=' + ((before-after)/1048576).toFixed(1) + 'MB');

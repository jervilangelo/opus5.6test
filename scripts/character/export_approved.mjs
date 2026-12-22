// Copies the approved concept's views into approved/ and splits every layer into its own SVG and transparent PNG.
// usage: node export_approved.mjs a      (needs PW_ROOT / CHROME like render.mjs)
import { createRequire } from 'module'; import fs from 'fs'; import path from 'path'; import { fileURLToPath } from 'url';
const require = createRequire(process.env.PW_ROOT ? process.env.PW_ROOT + '/' : import.meta.url); const { chromium } = require('playwright');
const k = process.argv[2] || 'a', root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../../assets/characters/christian');
const src = `${root}/concepts/concept-${k}`, out = `${root}/approved`; fs.mkdirSync(`${out}/views`, { recursive: true });
const b = await chromium.launch({ executablePath: process.env.CHROME || undefined }); let n = 0;
const page = await b.newPage({ viewport: { width: 1200, height: 1300 }, deviceScaleFactor: 2 });
const show = (svg) => page.setContent('<style>body{margin:0}svg{display:block}</style>' + svg);
for (const f of fs.readdirSync(src).filter((f) => f.endsWith('.svg') && !f.includes('sheet'))) {
  const view = f.replace(`christian-${k}-`, '').replace('.svg', ''), svg = fs.readFileSync(`${src}/${f}`, 'utf8');
  fs.writeFileSync(`${out}/views/christian-${view}.svg`, svg); await show(svg);
  await page.locator('svg').screenshot({ path: `${out}/views/christian-${view}.png`, omitBackground: true });
  const bust = view.startsWith('expression');
  const parts = await page.evaluate((bust) => {
    const top = document.querySelector('[id*="christian"],[id*="bust-"]'), tf = top.parentElement.getAttribute('transform'), defs = document.querySelector('svg > defs').outerHTML, pre = top.id.replace(/christian$|bust-.*$/, '');
    return [...top.children].filter((g) => !bust || g.id === pre + 'head').map((g) => { const r = g.getBoundingClientRect(), p = 14; const x = Math.floor(r.x - p), y = Math.floor(r.y - p), w = Math.ceil(r.width + 2 * p), h = Math.ceil(r.height + 2 * p);
      return { name: g.id.slice(pre.length), svg: `<svg xmlns="http://www.w3.org/2000/svg" viewBox="${x} ${y} ${w} ${h}" width="${w}" height="${h}">${defs}<g transform="${tf}">${g.outerHTML}</g></svg>` }; });
  }, bust);
  const dir = `${out}/elements/${bust ? 'expressions' : view}`; fs.mkdirSync(dir, { recursive: true });
  for (const e of parts) { const name = bust ? 'head-' + view.replace('expression-', '') : e.name; fs.writeFileSync(`${dir}/${name}.svg`, e.svg); await show(e.svg); await page.locator('svg').screenshot({ path: `${dir}/${name}.png`, omitBackground: true }); n++; }
}
for (const e of ['svg', 'png']) fs.copyFileSync(e === 'svg' ? `${src}/christian-${k}-concept-sheet.svg` : `${root}/previews/christian-${k}-concept-sheet.png`, `${out}/christian-character-sheet.${e}`);
await b.close(); console.log(n + ' elements');

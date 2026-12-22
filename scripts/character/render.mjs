// SVG -> PNG with Chromium (the filters need a full SVG engine). usage: node render.mjs scale a.svg a.png [b.svg b.png ...]
import { createRequire } from 'module'; import fs from 'fs'; import path from 'path';
const require = createRequire(process.env.PW_ROOT ? process.env.PW_ROOT + '/' : import.meta.url);
const { chromium } = require('playwright');
const [scale, ...f] = process.argv.slice(2);
const b = await chromium.launch({ executablePath: process.env.CHROME || undefined });
for (let i = 0; i < f.length; i += 2) {
  const svg = fs.readFileSync(f[i], 'utf8'); const [, w, h] = svg.match(/viewBox="[-\d.]+ [-\d.]+ ([\d.]+) ([\d.]+)"/);
  const p = await b.newPage({ viewport: { width: Math.ceil(+w), height: Math.ceil(+h) }, deviceScaleFactor: +scale });
  await p.setContent(`<style>body{margin:0}svg{display:block;width:${w}px;height:${h}px}</style>` + svg); await p.evaluate(() => document.fonts.ready);
  await p.screenshot({ path: f[i + 1], omitBackground: true, timeout: 240000 }); await p.close();
}
await b.close();

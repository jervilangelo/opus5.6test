// Draws rig scenes to transparent PNGs. usage: node rig_render.mjs jobs.json   (TOON_ROOT = folder whose node_modules has @anime-studio/*)
// job: { view, actor:{x,y,scale,flip}, script, duration, fps, out, times?, width, height }. The three tracings alternate, one per new drawing.
import { createRequire } from 'module'; import { pathToFileURL, fileURLToPath } from 'url'; import fs from 'fs'; import path from 'path';
const root = process.env.TOON_ROOT || process.cwd(), dir = path.join(root, 'node_modules'), imp = async (n) => { const p = JSON.parse(fs.readFileSync(path.join(dir, n, 'package.json'))); const e = p.exports?.['.']; return import(pathToFileURL(path.join(dir, n, (typeof e === 'string' ? e : e?.import?.default || e?.import || e?.default) || p.module || p.main)).href); };
const { compileScene, validateScene, evaluateScene, frameToSVG } = await imp('@anime-studio/core'); const { Resvg } = createRequire(path.join(root, 'x.js'))('@resvg/resvg-js');
const rig = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../../assets/characters/christian/approved/rig'); const [file, part = '0', of = '1'] = process.argv.slice(2);
for (const j of JSON.parse(fs.readFileSync(file, 'utf8'))) {
  const W = j.width || 1920, H = j.height || 1080, traces = [1, 2, 3].map((n) => JSON.parse(fs.readFileSync(`${rig}/christian-${j.view}-trace${n}.toon.json`)));
  const scenes = traces.map((t) => { const doc = { format: 'toon-scene', version: 1, width: W, height: H, fps: j.fps || 12, duration: j.duration, characters: { c: 'c' }, actors: [{ id: 'c', character: 'c', ...j.actor }], script: j.script.map((a) => (a.action === 'camera' ? a : { actor: 'c', ...a })) };
    const assets = { characters: { c: t }, lipsync: {} }; const v = validateScene(doc, assets); const bad = v.issues.filter((i) => i.severity === 'error'); if (bad.length) { console.error(j.out, bad.slice(0, 6)); process.exit(1); } return compileScene(doc, assets); });
  fs.mkdirSync(j.out.endsWith('/') ? j.out : path.dirname(j.out), { recursive: true }); const T = j.times || Array.from({ length: Math.round(j.duration * (j.fps || 12)) }, (_, i) => i / (j.fps || 12));
  T.forEach((t, i) => { if (i % +of !== +part) return; const svg = frameToSVG(evaluateScene(scenes[i % 3], t)); fs.writeFileSync(`${j.out}${String(i).padStart(4, '0')}.png`, new Resvg(svg, { fitTo: { mode: 'width', value: W } }).render().asPng()); });
}

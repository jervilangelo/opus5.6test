"""Writes the approved design (christian.py, currently version 2) for export_approved.mjs: views, character sheet, test scene.
concepts/concept-a keeps version 1 exactly as it was first approved."""
import pathlib, build as B
from build import *; from christian import Christian; from scenery import scene_a
D = pathlib.Path('/tmp/christian-approved'); D.mkdir(exist_ok=True); f = Christian(); sc = 1000 / f.TALL
w = lambda n, s: (D / n).write_text(s)
for p, n, _ in POSES: w('christian-a-%s.svg' % n, svg(1100, 1200, ground(570, 1120, 210) + fig(f, p, 570, 1120, sc, px='x'), f.st.defs(), title='Christian, ' + n))
for e, n, _ in FACES: w('christian-a-expression-%s.svg' % n, svg(1000, 900, bustbox(f, 'a', e, 0, 0, 1000, 900, 'b'), f.st.defs(), title='Christian, ' + n))
b = text(90, 112, 'Christian', 78, 'Caveat Brush', 'start') + text(90, 158, 'Approved design, version 2', 36, anchor='start', col='#7a5b41')
for i, (p, n, t) in enumerate(POSES): x = 330 + i * 490; b += ground(x, 930, 135) + fig(f, p, x, 930, 690 / f.TALL, px='s%d' % i) + text(x, 988, t, 28)
for i, (e, n, t) in enumerate(FACES): x = 150 + i * 800; b += bustbox(f, 'a', e, x, 1040, 700, 440, 'f%d' % i) + text(x + 325, 1520, t, 28)
b += swatches(f, 1300 - len(f.pal) * 95, 1610, 190, 32)
w('christian-a-concept-sheet.svg', svg(2600, 1750, b, '<style>%s</style>' % FONT + f.st.defs(), f.st.paper, title='Christian, approved design, version 2'))
out, (x, y, s2), pose = scene_a(f); s2 = s2 * 880 / f.TALL
(ROOT / 'approved/christian-in-scene.svg').write_text(svg(1920, 1080, ''.join(out) + '<ellipse cx="%s" cy="%s" rx="150" ry="14" fill="#4b3a22" opacity=".28"/>' % (x - 20, y - 2) + fig(f, pose, x, y, s2, px='ch'), f.st.defs(), f.st.paper, title='The Jail, opening image'))

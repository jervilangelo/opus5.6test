"""Writes the approved design (Concept A, refinement 3: corrected hands and book grip) and its comparison sheets."""
import pathlib, sys, base64
from build import *; from christian import Christian; from scenery import scene_a; from poses import *
D = pathlib.Path('/tmp/christian-approved'); D.mkdir(exist_ok=True); f = Christian(); AP = ROOT / 'approved'; VW = dict(front='f', threeq='q', side='s', read='q', carry='s'); N = [0]
def put(S, v, x, y, k, tag='christian'):
    """One pose, with ids made unique so many can share a sheet."""
    N[0] += 1; p = 'p%d' % N[0]; g = draw(S, v)
    for c in ('u', 'k', 'c', 'j', 'm', 't'): g = g.replace('id="%s' % c, 'id="%s%s' % (p, c)).replace('url(#%s' % c, 'url(#%s%s' % (p, c))
    return '<g transform="translate(%s %s) scale(%s)"><g id="x%s">%s</g></g>' % (x, y, k, tag, g)
w = lambda p, s: p.write_text(s)
def crop(S, v, cx, cy, k, x, y, W_, H_):
    N[0] += 1; i = 'w%d' % N[0]; return '<clipPath id="%s"><rect x="%s" y="%s" width="%s" height="%s" rx="14"/></clipPath><g clip-path="url(#%s)">%s</g>' % (i, x, y, W_, H_, i, put(S, v, x + W_ / 2 - cx * k, y + H_ / 2 - cy * k, k)) + frame_(x, y, W_, H_)
frame_ = lambda x, y, W_, H_: '<rect x="%s" y="%s" width="%s" height="%s" rx="14" fill="none" stroke="#9c8261" stroke-width="2.5"/>' % (x, y, W_, H_)
head = lambda t, s=None: text(90, 112, 'Christian', 78, 'Caveat Brush', 'start') + text(90, 158, t, 36, anchor='start', col='#7a5b41') + (text(90, 196, s, 27, anchor='start', col='#7d6a58') if s else '')
sheet = lambda W_, H_, b, t: svg(W_, H_, b, '<style>%s</style>' % FONT + f.st.defs(), f.st.paper, title=t)
sc = 1000 / f.TALL
for p, n, _ in POSES: w(D / ('christian-a-%s.svg' % n), svg(1100, 1200, ground(570, 1120, 210) + put(STILLS[p], VW[p], 570, 1120, sc), f.st.defs(), title='Christian, ' + n))
for e, n, _ in FACES: w(D / ('christian-a-expression-%s.svg' % n), svg(1000, 900, bustbox(f, 'a', e, 0, 0, 1000, 900, 'b'), f.st.defs(), title='Christian, ' + n))
b = head('Approved design, version 3')
for i, (p, n, t) in enumerate(POSES): x = 330 + i * 490; b += ground(x, 930, 135) + put(STILLS[p], VW[p], x, 930, 690 / f.TALL) + text(x, 988, t, 28)
for i, (e, n, t) in enumerate(FACES): x = 150 + i * 800; b += bustbox(f, 'a', e, x, 1040, 700, 440, 'f%d' % i) + text(x + 325, 1520, t, 28)
w(D / 'christian-a-concept-sheet.svg', sheet(2600, 1750, b + swatches(f, 1300 - len(f.pal) * 95, 1610, 190, 32), 'Christian, approved design, version 3'))
out, (x, y, s2), _ = scene_a(f); w(AP / 'christian-in-scene.svg', svg(1920, 1080, ''.join(out) + '<ellipse cx="%s" cy="%s" rx="150" ry="14" fill="#4b3a22" opacity=".28"/>' % (x - 20, y - 2) + put(STILLS['read'], 'q', x, y, s2 * 880 / f.TALL), f.st.defs(), f.st.paper, title='The Jail, opening image'))
# the five reusable hands
H = [('Holding', STILLS['threeq'], 'q', 98, -386), ('Reading', STILLS['read'], 'q', 128, -388), ('Turning a page', TURNING, 'q', 104, -408), ('Resting', RESTING, 's', 40, -330), ('Gripping the shoulder rope', STILLS['carry'], 's', 104, -460)]
b = head('Reusable hands', 'One hand, five uses: the same palm, fingers and thumb, moved rather than redrawn')
for i, (t, S, v, cx, cy) in enumerate(H): x = 90 + i * 490; b += crop(S, v, cx, cy, 2.0, x, 250, 460, 460) + text(x + 230, 760, t, 30)
w(AP / 'model-sheets/christian-hands.svg', sheet(2600, 830, b, 'Christian, reusable hands'))
# before and after, from the version 2 files saved in the repository history
B = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else '/tmp/before/views'); old = lambda n: 'data:image/png;base64,' + base64.b64encode((B / ('christian-%s.png' % n)).read_bytes()).decode()
def oldcrop(n, cx, cy, k, x, y, W_, H_):   # old views: feet at (570, 1120), scale sc
    N[0] += 1; i = 'w%d' % N[0]; q = k / sc; return '<clipPath id="%s"><rect x="%s" y="%s" width="%s" height="%s" rx="14"/></clipPath><g clip-path="url(#%s)"><image x="%.1f" y="%.1f" width="%.1f" height="%.1f" href="%s"/></g>' % (i, x, y, W_, H_, i, x + W_ / 2 - (570 + cx * sc) * q, y + H_ / 2 - (1120 + cy * sc) * q, 1100 * q, 1200 * q, old(n)) + frame_(x, y, W_, H_)
def compare(name, title, sub_, rows, k, cw, ch):
    b = head(title, sub_) + text(50, 0, '', 10); W_ = 190 + len(rows) * (cw + 30) + 60
    for j, l in enumerate(('Before', 'After')): b += text(90, 262 + j * (ch + 40) + ch / 2, l, 44, 'Caveat Brush', 'start')
    for i, (t, n, o, S, v, c) in enumerate(rows): x = 230 + i * (cw + 30); b += oldcrop(n, *o, k, x, 250, cw, ch) + crop(S, v, *c, k, x, 290 + ch, cw, ch) + text(x + cw / 2, 290 + 2 * ch + 50, t, 29)
    w(AP / ('model-sheets/%s.svg' % name), sheet(W_, 290 + 2 * ch + 100, b, title))
compare('before-after-hands', 'Hands, before and after', 'Same line and colour. Finger order, thumb side, wrist and grip corrected.', [('Right hand on the book', 'three-quarter', (20, -384), STILLS['threeq'], 'q', (36, -376)), ('Left hand on the book', 'three-quarter', (160, -392), STILLS['threeq'], 'q', (150, -384)), ('Hand under the open book', 'reading', (40, -372), STILLS['read'], 'q', (52, -386)), ('Resting', 'standing', (-126, -330), STILLS['front'], 'f', (-122, -322)), ('On the shoulder rope', 'burden', (104, -462), STILLS['carry'], 's', (104, -470))], 3.0, 420, 420)
compare('before-after-book-grip', 'Book grip, before and after', 'Fingers now wrap the cover that faces us; thumbs hold the page side.', [('Standing', 'standing', (20, -396), STILLS['front'], 'f', (20, -396)), ('Three-quarter', 'three-quarter', (84, -400), STILLS['threeq'], 'q', (84, -396)), ('Side', 'profile', (100, -390), STILLS['side'], 's', (100, -396)), ('Reading', 'reading', (110, -384), STILLS['read'], 'q', (110, -396)), ('Bearing the burden', 'burden', (120, -390), STILLS['carry'], 's', (100, -400))], 1.75, 440, 440)

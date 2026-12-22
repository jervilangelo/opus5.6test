"""Builds Evangelist's approved design: sheet, single views, expressions, and a comparison with Christian.
usage: python3 evangelist_sheets.py, then render.mjs with the pairs listed in /tmp/ev-render.txt"""
from build import *; import evangelist as E, poses
from puppet import *
OUT_ = ROOT.parent / 'evangelist' / 'approved'; (OUT_ / 'views').mkdir(parents=True, exist_ok=True); DEF = E.Newspaper().defs(); ST = '<style>%s</style>' % FONT; N = [0]; pairs = []
def uniq(g):
    N[0] += 1; p = 'e%d' % N[0]
    for c in 'ukcjmtbnrhq': g = g.replace('id="%s' % c, 'id="%s%s' % (p, c)).replace('url(#%s' % c, 'url(#%s%s' % (p, c))
    return g
put = lambda S, v, x, y, k, who=E: '<g transform="translate(%s %s) scale(%s)">%s</g>' % (x, y, k, uniq(who.draw(S, v)))
def save_(n, s, sc=1): (OUT_ / (n + '.svg')).write_text(s); pairs.append('%s %s %s' % (sc, OUT_ / (n + '.svg'), OUT_ / (n + '.png')))
def face_(w, tilt, x, y, W_, H_):
    S = E.pose('q', face=mixface(w), tilt=2 + tilt, n=dict(wrist=(-84, -20))); N[0] += 1; i = 'fc%d' % N[0]; k = H_ / 400; return '<clipPath id="%s"><rect x="%s" y="%s" width="%s" height="%s"/></clipPath><g clip-path="url(#%s)">%s</g>' % (i, x, y, W_, H_, i, put(S, 'q', x + W_ * .47, y + H_ + 535 * k, k))
head = lambda a, b, c=None: text(90, 112, a, 78, 'Caveat Brush', 'start') + text(90, 158, b, 36, anchor='start', col='#7a5b41') + (text(90, 198, c, 27, anchor='start', col='#7d6a58') if c else '')
b = head('Evangelist', 'Approved design')
for i, (n, v, S, t) in enumerate(E.EPOSES): x = 310 + i * 490; b += ground(x, 960, 130) + put(S, v, x, 960, .8) + text(x, 1022, t, 28)
for i, (n, w, tl, t) in enumerate(E.EFACES): x = 120 + i * 610; b += face_(w, tl, x, 1080, 530, 440) + text(x + 250, 1562, t, 28)
NM = dict(skin='Skin', hair='Hair', beard='Beard', tunic='Coat', lining='Coat back', scarf='Scarf', shirt='Shirt', trousers='Trousers', satchel='Leather', page='Parchment', shoe='Shoes')
for i, (k, c) in enumerate(E.Evangelist.PAL.items()): x = 280 + i * 204; a = Art(E.Newspaper(), 40 + i, 'sw%d' % i); a.shape(ell(x, 1660, 32, 30, 9), c, ink=.7); b += ''.join(a.out) + text(x, 1719, NM[k], 21) + text(x, 1743, c.upper(), 18, col='#7d6a58')
save_('evangelist-design-sheet', svg(2600, 1790, b, ST + DEF, '#f3e9d2', title='Evangelist, approved design'))
for n, v, S, t in E.EPOSES: save_('views/evangelist-' + n, svg(1100, 1200, ground(520, 1130, 190) + put(S, v, 520, 1130, 1.1), ST + DEF, title='Evangelist, ' + t))
for n, w, tl, t in E.EFACES: save_('views/evangelist-expression-' + n, svg(1000, 830, face_(w, tl, 0, 0, 1000, 830), DEF, title='Evangelist, ' + t))
# beside Christian: same ground, same scale, then silhouettes
sil = '<filter id="sil" color-interpolation-filters="sRGB"><feColorMatrix type="matrix" values="0 0 0 0 .2 0 0 0 0 .16 0 0 0 0 .13 0 0 0 1 0"/></filter>'
flip = lambda g, x: '<g transform="translate(%s 0) scale(-1 1)">%s</g>' % (2 * x, g); C_ = poses.pose('q', face=FACES_['sad'], tilt=-3)
b = head('Evangelist and Christian', 'Same ground, same scale') + ground(620, 1000, 190) + ground(1090, 1000, 150) + put(C_, 'q', 620, 1000, .9, poses) + flip(put(E.pose('q', **E._q, n=E._qn, f=dict(wrist=(196, -150), ang=8.0, curl=.1, spread=.4), tilt=6), 'q', 1090, 1000, .9), 1090)
b += '<g filter="url(#sil)">%s%s</g>' % (put(C_, 'q', 1590, 1000, .62, poses), put(E.EPOSES[3][2], 'q', 1900, 1000, .62)) + text(1760, 1062, 'Silhouettes', 28) + text(620, 1062, 'Christian', 28) + text(1090, 1062, 'Evangelist', 28)
save_('evangelist-and-christian', svg(2200, 1110, b, ST + sil + DEF, '#f3e9d2', title='Evangelist beside Christian'))
# every layer on its own, and the hand-over as key frames
import re, resvg_py
def layers(n, v, S):
    m = E.draw(S, v); d = OUT_ / 'elements' / n; d.mkdir(parents=True, exist_ok=True); i = 0; out = []
    while i < len(m):                      # top-level groups only
        j = m.find('<g id="x', i)
        if j < 0: break
        dep = 0
        for q in re.finditer(r'<g\b|</g>', m[j:]):
            dep += 1 if q.group() != '</g>' else -1
            if not dep: k = j + q.end(); break
        nm = m[j + 8:m.index('"', j + 8)]; out.append((dict(burden='satchel', cape='scarf', body='coat-top', skirt='coat-skirt').get(nm, nm), m[j:k])); i = k
    for nm, g in out:
        s = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="-420 -960 840 1000" width="840" height="1000"><defs>%s</defs>%s</svg>' % (DEF, g); (d / (nm + '.svg')).write_text(s); (d / (nm + '.png')).write_bytes(bytes(resvg_py.svg_to_bytes(svg_string=s)))
    return len(out)
print(sum(layers(n, v, S) for n, v, S, _ in E.EPOSES), 'elements')
pathlib.Path('/tmp/ev-render.txt').write_text('\n'.join(pairs))

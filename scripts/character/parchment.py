"""Evangelist's parchment as one object in the scene, whoever is holding it.
It is drawn in page space, never as part of a character, so it cannot change size, texture or place when it changes hands."""
import functools, pathlib
from puppet import *
@functools.lru_cache(None)
def letters(t, size):
    """Lettering as outlines, so it renders the same everywhere and needs no installed font."""
    from fontTools.ttLib import TTFont; from fontTools.pens.svgPathPen import SVGPathPen; from fontTools.pens.transformPen import TransformPen
    f = TTFont(pathlib.Path(__file__).parent / 'fonts/caveat-brush-latin-400-normal.woff2'); G = f.getGlyphSet(); cm = f.getBestCmap(); k = size / f['head'].unitsPerEm; pen = SVGPathPen(G, lambda v: '%.2f' % v); x = 0
    for c in t: g = G[cm[ord(c)]]; g.draw(TransformPen(pen, (k, 0, 0, -k, x, 0))); x += g.width * k
    return pen.getCommands(), x
SHEET = 132
def parchment(a, pal, c, ang, open_=0.0):
    """c: middle of the rod. ang: which way the rod runs (deg). open_: 0 rolled .. 1 hanging open. Leaves a's anchor cleared."""
    P = pal; m = lambda x, y: tuple(turn(V(x, y), ang) + c); a.anchor = (tuple(c), ang); h = SHEET * open_
    if open_ > .004:
        w = 71; a.tag('sheet'); a.shape([(*m(-w, 6), C), m(0, 7), (*m(w, 6), C), m(w - 3 * open_, h * .5 + 6), (*m(w, h + 8), C), m(0, h + 10), (*m(-w, h + 8), C), m(-w + 3 * open_, h * .5 + 6)], P['page'], ink=.9, off=(2, 2))
        a.raw('<clipPath id="pt"><rect x="-80" y="0" width="160" height="%.2f"/></clipPath><g transform="translate(%.3f %.3f) rotate(%.3f)"><g clip-path="url(#pt)">' % (max(.1, h + 4), *c, ang))
        for i, t in enumerate(('FLY FROM', 'THE WRATH', 'TO COME')): d, wd = letters(t, 28.5); a.raw('<path transform="translate(%.2f %.2f) rotate(-1)" d="%s" fill="#2b2521"/>' % (-wd / 2, 47 + i * 34, d))
        a.raw('</g></g>'); r = lerp(12.5, 6.5, open_); a.tag('foot'); y = h + 6; a.shape([(*m(-77, y - r), C), m(0, y - r + 1), (*m(77, y - r), C), m(77 + r * .4, y), (*m(77, y + r), C), m(0, y + r + 1), (*m(-77, y + r), C), m(-77 - r * .4, y)], P['page'], ink=.9 * smooth(open_, 0, .12), off=(2, 2))
    k = smooth(open_, 0, .5); tie = lambda dx=0: [lerp(V(*p), V(*q), k) for p, q in ((m(38, -15), m(64 + dx, 4)), (m(41, 0), m(70 + dx, 30)), (m(38, 15), m(65 + dx * 2, 56)))]      # the ribbon slips off and hangs from the end
    a.tag('roll'); a.shape([(*m(-78, -14), C), m(0, -15), (*m(76, -14), C), m(82, 0), (*m(76, 14), C), m(0, 15), (*m(-78, 14), C), m(-83, 0)], P['page'], ink=1.0, off=(2, 2)); a.anchor = None
    a.tag('re'); a.ink([m(76, -13), m(70, 0), m(76, 13)], .7); a.ink([m(75, -5), m(78, 0), m(75, 5), m(73, 1)], .55); a.ink([m(-70, 6), m(0, 5), m(66, 7)], .5)
    a.tag('tie'); L = [tuple(p) for p in np.array(tie()).reshape(3, 2)]; a.ink(L, 2.6, taper=0); a.ink(L, 1.4, taper=0, col='#a8483a')
C = 'c'
def rodpoint(c, ang, s): return V(*c) + turn(V(s, 0), ang)
def to_local(S, F, w): return tuple(turn(V(*w) - V(S['x'], -F.HIP + S['y']), -S['lean']))

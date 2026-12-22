"""Shared puppet logic: joints, layer order and named parts. The three concepts supply every shape."""
from inkpen import *

class Figure:
    HS = 1; BTOP = 560; HIP = 200; ARM = (110, 105); LEG = (90, 90); SPREAD = 55
    def __init__(s, style): s.st = style; s.pal = style.pal

    # -- poses: wrists and lean are in body space, so every concept can be posed by the same names
    def pose(s, name): return dict(s.POSES[name])

    def draw(s, art, name, expr=None):
        p = s.pose(name); s.a = art; v = s.v = p['view']; s.p = p; e = expr or p.get('expr', 'neutral')
        lean = p.get('lean', 0); hip = (p.get('hx', 0), -s.HIP + p.get('dy', 0)); s.hip = hip; s.lean = lean
        T = s.T = lambda q: (lambda r: (r[0] + hip[0], r[1] + hip[1]) + tuple(q[2:]))(rot(q, lean))
        s.TT = lambda pts: [T(q) for q in pts]
        art.open('christian'); s.bones = []
        s.group('burden', lambda: s.burden(v))
        sn, sf = T(s.SH[v][0]), T(s.SH[v][1]); an, af = p['an'], p['af']
        armN = lambda: s.arm(sn, T(an[:2]), an[2], 'N', p.get('handN', 'rest')); armF = lambda: s.arm(sf, T(af[:2]), af[2], 'F', p.get('handF', 'rest'))
        front = v == 'f'
        if not front and not p.get('farOver'): s.group('arm-far', armF)
        s.group('leg-far', lambda: s.leg('F', p['ff'])); s.group('leg-near', lambda: s.leg('N', p['fn']))
        s.group('neck', lambda: s.neck(v)); s.group('torso', lambda: s.torso(v)); s.group('ropes', lambda: s.clipped(v))
        bk = p.get('book'); order = p.get('order', 'bookfirst')
        if p.get('farOver') or front:
            if order == 'bookfirst' and bk: s.group('book', lambda: s.book(*bk))
            s.group('arm-far', armF); 
        elif bk: s.group('book', lambda: s.book(*bk))
        hx, hy = T(s.NECK[v]); hd = lambda: s.group('head', lambda: s.head(v, e), 'translate(%.1f %.1f) rotate(%s) scale(%s)' % (hx + p.get('hdx', 0), hy + p.get('hdy', 0), p.get('tilt', 0), s.HS))
        if p.get('grip'): s.group('rope-hauled', lambda: s.haul(sf, T(af[:2]), af[2])); s.group('hand-far', lambda: s.hand(ik(sf, T(af[:2]), *s.ARM, af[2])[1], ik(sf, T(af[:2]), *s.ARM, af[2])[0], 'hold', 'F'))
        if p.get('headfirst'): hd()
        s.group('arm-near', armN)
        if not p.get('headfirst'): hd()
        art.close()
    def group(s, n, f, tf=''): s.a.open(n, tf); f(); s.a.close()

    def bust(s, art, expr):
        """Head and shoulders in three-quarter view for expression studies."""
        s.a = art; s.v = v = 'q'; s.p = s.pose('threeq'); s.lean = 0; s.hip = (0, -s.HIP); s.T = lambda q: (q[0], q[1] - s.HIP) + tuple(q[2:]); s.TT = lambda pts: [s.T(q) for q in pts]
        art.open('bust-' + expr); s.group('burden', lambda: s.burden(v)); s.group('neck', lambda: s.neck(v)); s.group('torso', lambda: s.torso(v)); s.group('ropes', lambda: s.clipped(v))
        an = s.p['an']; s.group('arm-near', lambda: s.arm(s.T(s.SH[v][0]), s.T((s.SH[v][0][0] - 20, -10)), .5, 'N', None))
        hx, hy = s.T(s.NECK[v]); s.group('head', lambda: s.head(v, expr), 'translate(%.1f %.1f) rotate(%s) scale(%s)' % (hx, hy, {'sad': 7, 'hope': -9}.get(expr, 1), s.HS)); art.close()

    def clipped(s, v):
        i = s.a.uid(); s.a.raw('<clipPath id="t%s"><path d="%s"/></clipPath><g clip-path="url(#t%s)">' % (i, path_d(resample(spline(s.TT(s.body), True), 8)[:-1]), i)); s.straps(v); s.a.raw('</g>'); s.over(v)
    def haul(s, sf, wr, bend):
        """The shoulder rope drawn taut through the far fist, ending in his grip."""
        el, w = ik(sf, wr, *s.ARM, bend); d = math.dist(el, w); h = (w[0] + (w[0] - el[0]) / d * 24, w[1] + (w[1] - el[1]) / d * 24); n = s.T((s.NECK['s'][0] - 22, s.NECK['s'][1] + 30))
        s.rope([n, ((n[0] + h[0]) / 2 + 3, (n[1] + h[1]) / 2 - 3), h], 7)
    def over(s, v): pass
    # rope drawn as two soft edges with twist marks
    def rope(s, pts, w=9, tick=17):
        a = s.a; A, B = tube(pts, [w] * len(pts)); a.fill(spline(A + B[::-1] + [A[0]]), s.pal['rope'], **({'shade': None} if s.st.key == 'c' else {}))
        a.ink(A, .62, taper=8); a.ink(B, .62, taper=8); c = resample(_o(pts), tick)
        for p, q in zip(c, c[1:]):
            d = math.dist(p, q) or 1; u = ((q[0] - p[0]) / d, (q[1] - p[1]) / d); n = (-u[1], u[0]); m = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
            a.ink([(m[0] - n[0] * w * .8 - u[0] * 5, m[1] - n[1] * w * .8 - u[1] * 5), m, (m[0] + n[0] * w * .8 + u[0] * 5, m[1] + n[1] * w * .8 + u[1] * 5)], .42, taper=5, wob=.3)
    def patch(s, pts, col, stitch=True):
        a = s.a; c = [q[:2] + ('c',) for q in pts]; a.fill(spline(c, True), col, **({'shade': None} if s.st.key == 'c' else {})); a.ink(c, .5, closed=True)
        if stitch:
            P = resample(spline(c, True), 21); cx = sum(q[0] for q in pts) / len(pts); cy = sum(q[1] for q in pts) / len(pts)
            for q in P[:-1]:
                d = math.dist(q, (cx, cy)) or 1; u = ((q[0] - cx) / d, (q[1] - cy) / d); a.ink([(q[0] - u[0] * 6, q[1] - u[1] * 6), q, (q[0] + u[0] * 7, q[1] + u[1] * 7)], .4, taper=4, wob=.3)
def _o(p):
    from inkpen import _open
    return _open(p)

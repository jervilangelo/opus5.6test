"""Christian as a continuously drawn puppet.

Nothing here switches between finished drawings. A frame is one set of numbers (a State): joint positions, how far the
book is open, how far a page has turned, how the brows sit. The same pen redraws him from those numbers, so any two
neighbouring frames differ only by a small movement. Face, hair, body, clothes and burden come unchanged from Concept A.

Space: body-local = origin at the hip, y down, before the spine leans. World = page units, ground at y 0, he faces right.
"""
import math, functools
import numpy as np
from shapely.geometry import Polygon, Point, LineString, MultiPoint
from shapely.ops import unary_union, linemerge
from shapely.geometry.polygon import orient
from christian import *

lerp = lambda a, b, t: a + (b - a) * t
mT = lambda x, y: np.array([[1, 0, x], [0, 1, y], [0, 0, 1.0]])
def mR(d): c, s = math.cos(math.radians(d)), math.sin(math.radians(d)); return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1.0]])
def smooth(t, a=0.0, b=1.0): t = min(1, max(0, (t - a) / (b - a))); return t * t * t * (t * (6 * t - 15) + 10)
V = lambda *a: np.array(a, float)
unit = lambda v: v / (np.hypot(*v) or 1)
def turn(v, d): c, s = math.cos(math.radians(d)), math.sin(math.radians(d)); return V(v[0] * c - v[1] * s, v[0] * s + v[1] * c)
circ = lambda p, r: Point(p[0], p[1]).buffer(r, 12)
cap = lambda p, q, r1, r2: unary_union([circ(p, r1), circ(q, r2)]).convex_hull

# ------------------------------------------------------------------ the book, as a real object
W, HB, T = 94, 58, 18                      # cover width, half height, thickness. Never changes.
def _quat(m):
    from scipy.spatial.transform import Rotation as R
    return R.from_matrix((np.array(m, float) * V(-1, 1, 1)[:, None]).T)      # (our axes are left-handed; flip one for the maths)
def _axes(yaw):                            # closed, front cover to us, spine on our left, fore-edge turned slightly towards us
    c, s = math.cos(math.radians(yaw)), math.sin(math.radians(yaw)); return [(-s, 0, c), (0, 1, 0), (c, 0, s)]
CLOSED, READING = _quat(_axes(20)), _quat([(1, 0, 0), (0, -.53, .848), (0, .848, .53)])
@functools.lru_cache(4096)
def orient3(o):
    from scipy.spatial.transform import Rotation as R, Slerp
    return Slerp([0, 1], R.concatenate([CLOSED, READING]))(o).as_matrix().T * V(-1, 1, 1)[:, None]

class Book:
    """o: 0 closed-facing-us .. 1 lying open to be read. phi: how far each cover has swung (deg). leaf: page turn 0..1."""
    def __init__(s, c, roll, o, phi, leaf=0):
        s.c, s.roll, s.phi, s.leaf = V(*c), roll, phi, leaf; s.A, s.U, s.F = orient3(round(float(min(1, max(0, o))), 4)); p = math.radians(phi)
        s.dR, s.dL = V(math.sin(p), math.cos(p)), V(-math.sin(p), math.cos(p)); s.nR, s.nL = V(-math.cos(p), math.sin(p)), V(math.cos(p), math.sin(p))
        s.SR, s.SL = V(T / 2, 0), V(-T / 2, 0); s.f0 = W / 2 * math.cos(p); s.open = smooth(phi, 0, 60)
    def v3(s, af, u): return af[0] * s.A + u * s.U + (af[1] - s.f0) * s.F
    def at(s, af, u): v = s.v3(af, u); return turn(V(v[0], -v[1]), s.roll) + s.c
    def z(s, af, u=0): return float(s.v3(af, u)[2])
    def nz(s, n): return float(n[0] * s.A[2] + n[1] * s.F[2])
    def page(s, right, k):                 # the reading surface, spine (k=0) to fore-edge (k=1)
        S, d, n = (s.SR, s.dR, s.nR) if right else (s.SL, s.dL, s.nL); e = S + d * (W - 7) + n * T / 2; c = V(0, 2 * s.open)
        return c + (e - c) * k + n * 11 * s.open * math.sin(math.pi * min(1, k * 1.15)) * (1 - k * .5)
    def outer(s, x):                       # walk along the outside of the covers: -(W+T/2) left edge, 0 spine, +(W+T/2) right edge
        p = s.SL + s.dL * (-x - T / 2) if x < -T / 2 else s.SR + s.dR * (x - T / 2) if x > T / 2 else V(x, 0)
        b = V(0, -1); n = lerp(lerp(-s.nL, b, smooth(x, -T / 2 - 9, -T / 2 + 7)), -s.nR, smooth(x, T / 2 - 7, T / 2 + 9)); return p, unit(n)      # the corner is rounded, as a fingertip feels it
    def leafpts(s, t=None):
        """Nine points along the turning page. It lies exactly on the page it leaves and on the page it reaches."""
        t = s.leaf if t is None else t; ph = s.phi - 4; P = [V(0, 3)]; b = math.sin(math.pi * t)
        for i in range(8):
            q = i / 7; a = math.radians(lerp(-ph, ph, t) + 40 * b * (q - .55) * (1 - .9 * t)); P.append(P[-1] + V(math.sin(a), math.cos(a)) * (W - 9) / 8)
        k = smooth(min(t, 1 - t), 0, .2); return [lerp(s.page(t > .5, i / 8), p, k) for i, p in enumerate(P)]
    def faces(s):
        """What can be seen, back to front. Each half is stacked cover-pages or pages-cover by which side faces us, so
        nothing changes places except at the instant it is edge-on and has no width."""
        hp = HB - 3; out = []; E = W - 7; q = lambda a, b, h=HB: [s.at(a, h), s.at(b, h), s.at(b, -h), s.at(a, -h)]; sg = 1 if s.U[2] > 0 else -1
        for side, S, d, n in (('R', s.SR, s.dR, s.nR), ('L', s.SL, s.dL, s.nL)):
            ei = S + d * E; pg = [s.page(side == 'R', i / 8) for i in range(9)]; cover = ('cover' + side, q(S, S + d * W), 'book', 1.0); inside = s.nz(n) > 0; F = []
            if abs(s.U[2]) > .01: F.append(('end' + side, [s.at(p, sg * hp) for p in [S, ei] + pg[::-1]], 'page', .5))
            if s.nz(d) > 0: F.append(('edge' + side, q(ei, pg[-1], hp), 'page', .5))
            out.append((s.z(S + d * W / 2), [cover] + F + [('page' + side, [s.at(p, hp) for p in pg] + [s.at(p, -hp) for p in pg[::-1]], 'page', .8)] if inside else F + [cover]))
        out.sort(key=lambda f: f[0]); L = out[0][1] + out[1][1]
        if s.nz(V(0, -1)) > 0: L.append(('spine', q(s.SL, s.SR), 'book', .8))
        return L

# ------------------------------------------------------------------ hands: a palm, four fingers and a thumb. No drawings to swap.
CLEAR = .24                                # how far into a regrip the hand is fully clear of the book
FR, TR, FL = 6.6, 7.8, 30                  # finger radius, thumb radius, visible finger length: the same in every pose
class Hand:
    """palm centre, wrist, five digits (root, middle, tip), thumb last. front[i]: digit lies over the book."""
    def __init__(s, palm, wrist, digits, front, palmfront=False): s.palm, s.wrist, s.digits, s.front, s.palmfront = palm, wrist, digits, front, palmfront
    def mix(s, o, t, flip=.5):
        if t <= 0: return s
        if t >= 1: return o
        m = lambda a, b: a + (b - a) * t
        return Hand(m(s.palm, o.palm), m(s.wrist, o.wrist), [tuple(m(p, q) for p, q in zip(a, b)) for a, b in zip(s.digits, o.digits)], o.front if t > flip else s.front, o.palmfront if t > flip else s.palmfront)
    def move(s, d): return Hand(s.palm + d, s.wrist + d, [tuple(p + d for p in g) for g in s.digits], s.front, s.palmfront)

def grip(b, near, t=1.0, elbow=None):
    """A hand wrapped round a cover: fingers along the OUTSIDE of the book, palm at the edge, thumb on the page side.
    near=True is his right hand. t slides it from the spine (0, carrying) to the back cover's edge (1, reading)."""
    e = lerp(-T / 2 - 1, -(W + T / 2) - 1, t) if near else W + T / 2 + 1; sg = 1 if near else -1; dig = []; front = []
    ln = lerp(FL + 22, FL, t) if near else FL; u0 = lerp(-14, -4, b.open) if near else lerp(-14, -4, b.open)
    P = lambda x, u: (lambda pn: b.at(pn[0] + pn[1] * FR * .9, u))(b.outer(x))
    for i in range(4):
        u = u0 + (i - 1.5) * 11.6; L = ln * (.88, 1, .97, .82)[i]; dig.append((P(e - sg * 5, u), P(e + sg * L * .55, u), P(e + sg * L, u))); front.append(b.nz(b.outer(e + sg * L * .6)[1]) > 0)
    edge = b.at(b.outer(e)[0], u0); inn = b.at(b.outer(e + sg * 26)[0], u0); out = unit((edge - inn) / 26 * .75 + V(-sg, 0) * .6)
    palm = edge + out * 13 + V(0, 5 * b.open)
    right = not near; pt = lambda k, u: b.at(b.page(right, k) + (b.nR if right else b.nL) * TR * .8, u); g = smooth(b.phi, 10, 42) * (t if near else 1)
    base = palm + V(-out[0] * 4, -9); a, c = pt(.99, u0 - 8), pt(.78, u0 - 4); dig.append((base, base + (a - base) * g, base + (c - base) * g)); front.append(g > .02)
    return Hand(palm, palm + out * 15 + V(0, -5), dig, front)

def pinch(b):
    """Finger and thumb on the corner of the turning leaf."""
    k = b.leaf - .6; k = b.leaf - .5 * (k + math.sqrt(k * k + .004))          # he lets go past the middle; the page falls the rest of the way
    p = b.at(b.leafpts(max(0, k))[-1], 12); w = p + V(-50, 13); d = unit(p - w); n = V(-d[1], d[0]); palm = w + d * 15
    D = [(palm + d * 12 + n * -8, p + n * -10 - d * 9, p + d * 5 - n * 3)] + [(palm + d * 12 + n * y, palm + d * (25 - i * 2) + n * (y + 1), palm + d * (19 - i * 3) + n * (y + 6)) for i, y in enumerate((-1, 6, 12))]
    return Hand(palm, w, D + [(palm + n * 4 + d * 4, p + n * 11 - d * 13, p + n * 5 + d * 1)], [True] * 5, True)

def free(w, ang, curl, side=1, spread=0.0, point=0.0):
    """A hand at rest. ang: direction the forearm hands over to (deg, 90 = down). side: which way the thumb faces."""
    d = turn(V(1, 0), ang); n = turn(d, -90 * side); palm = w + d * 16; D = []
    for i in range(4):
        c = lerp(curl, (0, 1.75, 1.85, 1.9)[i], point); fan = side * spread * (i - 1.5) * 11
        y = (1.5 - i) * 9.2; r = palm + d * 11 + n * y; L = (25, 28, 27, 22)[i] * lerp(1, .74, min(1.15, c)) * (1 + .22 * point * (i == 0) + .1 * spread); m = r + turn(d, fan + side * c * 22) * L * .55; D.append((r, m, m + turn(d, fan + side * c * 75) * L * .5))
    r = palm + n * 11 - d * 4; m = r + turn(d, -side * lerp(lerp(34, 14, curl), 58, spread)) * 14; return Hand(palm, w, D + [(r, m, m + turn(d, side * lerp(-8, 26, curl)) * 13)], [True] * 5, True)

def strap(p, ang):
    """A fist closed round the shoulder rope at p. ang: direction the rope runs."""
    r = turn(V(1, 0), ang); q = turn(r, 90); palm = p + q * 14; D = [(p + r * y + q * 11, p + r * y - q * 3, p + r * (y + 1) - q * 10) for y in (-16, -5.5, 5, 15)]
    return Hand(palm, palm + q * 15 + r * 4, D + [(palm - r * 15, p - r * 25 + q * 3, p - r * 22 - q * 6)], [True] * 5, True)

# ------------------------------------------------------------------ face: every feature is a set of numbers that can move
def _eye(dx=0, dy=0, rx=6.6, ry=10, lid=(-9, -13, -8), lw=.55, uw=.48, us=0, hw=14): return V(dx, dy, rx, ry, *lid, lw, uw, us, hw)
BROW.update(kind=(-10, 5, -37), urgent=(-12, -5, -40), grave=(-13, 6, -33))
EYES = dict(kind=_eye(ry=9.5, lid=(-8, -14, -6), lw=.7, uw=.6), open=_eye(), sad=_eye(ry=8.5), strain=_eye(ry=8), hope=_eye(3, -3, ry=13, lid=(-13, -20, -12), lw=0, uw=0), wide=_eye(0, 0, 7.4, 11.5, (-13, -20, -12), .5, .48, 0, 15), read=_eye(2, 14, 6, 6, (8, 5, 10), 1.0, .48, 10, 15), shut=_eye(1, 5, 5.5, .8, (-1, 6.5, 0), 1.05, .45, -1, 15))
def _mouth(P): Q = even(spline(P), 1); n = len(Q) - 1; return np.array([Q[round(i / 8 * n)] for i in range(9)])
MOUTHS = {k: _mouth(p) for k, p in dict(rest=[(-24, 3), (-6, 0), (22, 3)], sad=[(-26, 11), (-12, 0), (4, -3), (24, 9)], smile=[(-28, -7), (-8, 5), (12, 5), (31, -9)], strain=[(-22, 5), (-8, -1), (6, 3), (22, 0)], waver=[(-27, 5), (-15, -2), (-4, 5), (8, -2), (18, 5), (27, 0)], firm=[(-25, 0), (0, 1), (25, -1)], soft=[(-23, -2), (-6, 3), (8, 3), (23, -3)]).items()}
_WAIL = (_mouth([(-25, 10), (-14, -5), (0, -9), (14, -6), (25, 9)]), _mouth([(-25, 10), (-12, 18), (12, 17), (25, 9)]))
_CRY = (_mouth([(-22, -5), (0, -12), (22, -5)]), _mouth([(-22, -5), (-19, 16), (0, 28), (19, 16), (22, -5)]))
def face(e, b, m):
    o = dict(wail=(*_WAIL, 0.0, 1.0), cry=(*_CRY, .9, 1.0), talk=(_mouth([(-18, -2), (0, -5), (18, -2)]), _mouth([(-18, -2), (-13, 9), (0, 14), (13, 9), (18, -2)]), .8, .5)).get(m) or (MOUTHS[m], MOUTHS[m], 0.0, 0.0); return dict(eye=EYES[e], brow=V(*BROW[b]), mouth=o[0], low=o[1], teeth=o[2], tongue=o[3], pout=1.0 if m == 'sad' else 0.0)
KEYS = ('eye', 'brow', 'mouth', 'low', 'teeth', 'tongue', 'pout')
FACES_ = dict(neutral=face('open', 'neutral', 'rest'), read=face('read', 'read', 'rest'), sad=face('sad', 'sad', 'sad'), hope=face('hope', 'hope', 'smile'), strain=face('strain', 'strain', 'strain'), fear=face('wide', 'fear', 'waver'), readsad=dict(face('read', 'sad', 'sad'), pout=.5),
    weep=face('shut', 'sad', 'wail'), sob=face('shut', 'sad', 'sad'), cry=face('wide', 'sad', 'cry'), pray=face('shut', 'calm', 'rest'), earnest=face('open', 'earnest', 'rest'), resolve=face('open', 'firm', 'firm'),
    kind=face('kind', 'kind', 'soft'), urgent=face('open', 'urgent', 'talk'), glad=face('hope', 'hope', 'smile'), grave=face('sad', 'grave', 'firm'))
def mixface(w):
    """Blend named expressions by weight."""
    t = sum(w.values()); return {k: sum(FACES_[n][k] * v for n, v in w.items()) / t for k in KEYS}

# ------------------------------------------------------------------ the puppet
THIGH, SHIN = 127, 125.5
HIPX = dict(q=38, s=14, f=46); FEET = dict(q=(-40, 56), s=(-28, 36), f=(-56, 56))
# Christian's measurements. Another character is another class with its own numbers and drawings; the movement code is shared.
Christian.SLEEVE = (27, 34, 34); Christian.HIPX = HIPX; Christian.LEN = (THIGH, SHIN); Christian.LEGR = (48, 42, 36); Christian.HEAD = (.79, .85); Christian.BROWINK = (1.35, None)
def solve(a, b, l1, l2, bend, turned=False):
    """Two-bone limb. Near full reach it eases and gives up to a few percent, so joints never snap straight.
    turned: an arm folding close to the body also points towards us, so it is seen shorter and the elbow stays low."""
    d = float(np.hypot(*(b - a))) or 1e-6; M = l1 + l2; u_ = d / M; k = max(1.0, u_ / .992) if not turned else 1.0 if u_ < .9 else u_ / (.985 - .085 * math.exp(-(u_ - .9) / .085)); fs = lerp(.66, 1, smooth(d / M, .3, .95)) if turned else 1; l1, l2 = l1 * k * fs, l2 * k * fs; d = min(d, (l1 + l2) * .9999); d = max(d, abs(l1 - l2) + .5)
    c = (l1 * l1 + d * d - l2 * l2) / (2 * l1 * d); an = math.acos(max(-1, min(1, c))) * bend; u = math.atan2(b[1] - a[1], b[0] - a[0]); return a + V(math.cos(u + an), math.sin(u + an)) * l1, k

class Puppet:
    def __init__(s, view, who=None):
        F = s.F = (who or Christian)(); s.v = F.v = view; F.p = {}; F.lean = 0; F.hip = (0, 0); F.T = lambda q: tuple(q); F.TT = lambda L: [tuple(q) for q in L]; s.st = F.st; s.pal = F.pal
        def art(n, fn, seed): a = Art(F.st, seed, 'u' + n); F.a = a; fn(); return ''.join(a.out)
        # the approved drawings, fixed once: identical in every frame
        s.fix = dict(burden=art('b', lambda: F.burden(view), 3), neck=art('n', lambda: F.neck(view), 10), torso=art('t', lambda: F.torso(view), 11), ropes=art('r', lambda: F.clipped(view), 12), head=art('h', lambda: F.head(view, None), 14))
        s.fix['body'] = s.fix.pop('torso') + s.fix['ropes']; s.cape = getattr(F, 'cape', None)
        if s.cape: s.fix['cape'] = art('q', lambda: F.cape(view), 13)
        s.SH = [V(*p) for p in F.SH[view]]; s.NK = V(*F.NECK[view])
    def outline(s, poly, anchor=None, cut=None):
        """The visible contour of a joined shape, starting at a fixed place so its ink never shimmers."""
        if poly.geom_type != 'Polygon': poly = max(poly.geoms, key=lambda g: g.area)
        L = orient(poly).exterior
        if cut is not None:
            L = LineString(L.coords).difference(cut)
            if L.geom_type != 'LineString': L = linemerge(L); L = max(L.geoms, key=lambda g: g.length) if L.geom_type != 'LineString' else L
        return list(L.coords), poly
    def paint(s, poly, col, off=(4, 3)):
        if poly.geom_type != 'Polygon': poly = max(poly.geoms, key=lambda g: g.area)
        s.a.fill([(x, y) for x, y in orient(poly).exterior.coords], col, off=off)
    def limb(s, name, a, b, c, r, col, ink=1.0, seed=0):
        """Sleeve or trouser leg: one joined shape at any bend, open at the top where it meets the body."""
        A_ = s.a; d = unit(c - b); n = V(-d[1], d[0]); j = [(-1, 0), (-.5, 3 + seed), (0, 7), (.5, 4 - seed), (1, 0)]
        low = Polygon([tuple(b + n * r[1]), *[tuple(c + n * r[2] * -k + d * e) for k, e in j], tuple(b - n * r[1])]); P = unary_union([cap(a, b, r[0], r[1]), circ(b, r[1]), low.buffer(0)]).buffer(2.5).buffer(-2.5)
        u = unit(b - a); p = a - u * r[0] * .5; m = V(-u[1], u[0]) * r[0] * 1.8; cut = Polygon([tuple(p + m), tuple(p - m), tuple(p - m - u * r[0] * 2), tuple(p + m - u * r[0] * 2)])
        A_.tag(name + 'f'); A_.anchor = (tuple(b), math.degrees(math.atan2(c[1] - a[1], c[0] - a[0]))); s.paint(P, col); A_.anchor = None; A_.tag(name); L, _ = s.outline(P, cut=cut); A_.ink(L, ink, dense=True)
        s.cuff = [tuple(c + n * r[2] * -k + d * e) for k, e in j]
    def skin(s, name, poly, cut=None, ink=.88, off=(2.5, 2)):
        s.a.tag(name + 'f'); s.a.anchor = s.hold; s.paint(poly, s.pal['skin'], off); s.a.anchor = None; s.a.tag(name); L, _ = s.outline(poly, cut=cut); s.a.ink(L, ink, dense=True, taper=9)
    def palm(s, name, h, el, mid):
        s.hold = (tuple(h.palm), math.degrees(math.atan2(*(h.palm - el)[::-1])))
        root = [circ(d[0], FR + .6) for d in h.digits[:4]]; body = unary_union([unary_union([circ(h.palm, 16.5)] + root).convex_hull, unary_union([circ(h.wrist, 13), circ(h.palm, 14)]).convex_hull, cap(mid, h.wrist, 17, 13.5)]).buffer(4).buffer(-4)
        u = unit(h.wrist - el); n = V(-u[1], u[0]) * 60; back = Polygon([tuple(mid + u * 4.5 + n), tuple(mid + u * 4.5 - n), tuple(mid - u * 60 - n), tuple(mid - u * 60 + n)]); body = body.difference(back); body = body if body.geom_type == 'Polygon' else max(body.geoms, key=lambda g: g.area)
        cut = Polygon([tuple(mid + u * 9 + n), tuple(mid + u * 9 - n), tuple(mid - u * 40 - n), tuple(mid - u * 40 + n)]); s.skin(name, body, cut); return body
    def digits(s, name, h, body, front):
        s.hold = (tuple(h.palm), math.degrees(math.atan2(*(h.palm - h.wrist)[::-1])))
        for i in (0, 1, 2, 3, 4):
            if h.front[i] != front: continue
            a, m, b = h.digits[i]; r = TR if i == 4 else FR
            if np.hypot(*(b - a)) < 7: continue
            P = unary_union([cap(a, m, r * 1.05, r), cap(m, b, r, r * .92)]); s.a.tag('%s%df' % (name, i)); s.a.anchor = s.hold; s.paint(P, s.pal['skin'], (1, 1)); s.a.anchor = None; s.a.tag('%s%d' % (name, i)); L, _ = s.outline(P, cut=body.buffer(-1.2)); s.a.ink(L, .72, dense=True, taper=9)
    def book(s, b):
        s.a.anchor = (tuple(b.c), b.roll)
        for n, P, col, w in b.faces():
            ar = abs(Polygon(P).buffer(0).area)
            if ar < 5: continue
            w *= .35 + .65 * smooth(ar, 5, 260)
            pts = [tuple(p) + (('c',) if len(P) == 4 or i in (0, len(P) // 2 - 1, len(P) // 2, len(P) - 1) else ()) for i, p in enumerate(P)]; s.a.tag('bk' + n); s.a.shape(pts, s.pal[col], ink=w, off=(4, 3) if col == 'book' else (2, 1.5))
            if n == 'coverR' and b.nz(-b.nR) > 0:
                X = lambda x, u: tuple(b.at(b.SR + b.dR * x, u)); s.a.tag('gold'); s.a.ink([X(13, 58), X(14, 0), X(13, -58)], .7)
                for u, x0, x1, w2 in ((34, 38, 78, .6), (24, 43, 73, .5)): s.a.ink([X(x0, u - 1), X((x0 + x1) / 2, u + 1.5), X(x1, u)], w2, col='#d9b981')
            if n[:4] == 'page' and b.open > .25:
                R = n[4] == 'R'
                for i in range(4): u = 36 - i * 23; s.a.tag('ln%s%d' % (n, i)); s.a.ink([tuple(b.at(b.page(R, k), u)) for k in (.16, .4, .64, .86)], .32 * smooth(b.open, .25, .7))
        if 0 < b.leaf < 1:
            L = b.leafpts(); P = [b.at(p, HB - 3) for p in L] + [b.at(p, -HB + 3) for p in L[::-1]]
            if abs(Polygon(P).buffer(0).area) > 14: sd = 'pageR' if b.leaf > .5 else 'pageL'; s.a.tag('bk' + sd); s.a.shape([tuple(p) + (('c',) if i in (0, 8, 9, 17) else ()) for i, p in enumerate(P)], s.pal['page'], ink=.8, off=(2, 1.5))
            for i in range(4): u = 36 - i * 23; s.a.tag('ln%s%d' % (sd, i)); s.a.ink([tuple(b.at(lerp(L[int(k * 8)], L[min(8, int(k * 8) + 1)], k * 8 % 1), u)) for k in (.16, .4, .64, .86)], .32)
    def drop(s, i, p):
        """One tear on its way: it swells at the eye, runs down the cheek and is gone."""
        x, y, z = s.F.EYE[s.v][i]; k = smooth(p, 0, .22) * (1 - smooth(p, .82, 1)); sd = -1 if i == 0 else 1
        if k > .03: s.a.raw('<path transform="translate(%.2f %.2f) scale(%.3f)" d="M0 0q-9 15 0 20q9 -5 0 -20z" fill="#cfe0dd" stroke="%s" stroke-width="2"/>' % (x + sd * (9 + 5 * p) * z, y + 22 + 62 * smooth(p, .15, 1.05), k, s.st.inkcol))
    def face(s, f, blink, gaze, tear):
        a, v = s.a, s.v; e = f['eye'] + (EYES['shut'] - f['eye']) * blink; bi, bo, by = f['brow']
        for i, (x, y, z) in enumerate(s.F.EYE[v]):
            sd = -1 if i == 0 else 1; dx, dy, rx, ry, l0, l1, l2, lw, uw, us, hw = e; a.tag('eye%d' % i); a.dot(x + dx + gaze[0] * z, y + dy + gaze[1], max(.4, rx) * z, max(.5, ry))
            if lw > .04: a.tag('lid%d' % i); a.ink([(x - hw * z, y + l0), (x, y + l1), (x + hw * z, y + l2)], lw)
            if uw > .04: a.tag('und%d' % i); a.ink([(x - 13 * z, y + 21 + us), (x, y + 25 + us), (x + 12 * z, y + 21 + us)], uw)
            a.tag('brow%d' % i); a.ink([(x + 21 * sd * z, y + by + bo), (x, y + by - 3 + (bi + bo) / 3), (x - 20 * sd * z, y + by + bi)], s.F.BROWINK[0], taper=14, col=s.F.BROWINK[1])
        mx, my, mk = s.F.MOUTH[v]; U, Lo = [[(mx + p[0] * mk, my + p[1]) for p in f[k]] for k in ('mouth', 'low')]; gap = max(b[1] - a_[1] for a_, b in zip(U, Lo)); op = smooth(gap, .6, 7)
        if gap > .6:                       # an open mouth: dark inside, teeth above, tongue below, all growing from the closed line
            d = path_d(even(U + Lo[::-1][1:], 3)); a.raw('<clipPath id="mo%s"><path d="%s"/></clipPath><path d="%s" fill="%s"/><g clip-path="url(#mo%s)">' % (v, d, d, MOUTH_IN, v)); top = min(p[1] for p in U); bot = max(p[1] for p in Lo); cx = (U[4][0])
            if f['teeth'] > .05: a.raw('<ellipse cx="%.2f" cy="%.2f" rx="%.2f" ry="%.2f" fill="%s"/>' % (cx, top, 18 * mk, max(.1, f['teeth'] * min(8.5, gap * .42)), TEETH))
            if f['tongue'] > .05: a.raw('<ellipse cx="%.2f" cy="%.2f" rx="%.2f" ry="%.2f" fill="%s"/>' % (cx + mk, bot + 1, 13 * mk, max(.1, f['tongue'] * min(9, gap * .36)), TONGUE))
            a.raw('</g>'); a.tag('mouthlow'); a.ink(Lo, .8 * op, taper=10)
        a.tag('mouth'); a.ink(U, lerp(1.05, .85, op))
        if f['pout'] > .1: a.tag('pout'); a.ink([(mx - 10 * mk, my + 17), (mx, my + 14), (mx + 9 * mk, my + 17)], .45 * f['pout'])
        if tear > .02: x, y, z = s.F.EYE[v][0]; k = min(1, tear * 1.6); a.raw('<path transform="translate(%.2f %.2f) scale(%.3f)" d="M0 0q-9 15 0 20q9 -5 0 -20z" fill="#cfe0dd" stroke="%s" stroke-width="2"/>' % (x - 8 * z, y + 24 + 26 * max(0, tear - .45), k, s.st.inkcol))

    def hands(s, S, bk, Tw):
        """Both hands for this instant, already blended between what they are leaving and what they are taking."""
        out = []
        for w, near in (('n', True), ('f', False)):
            P = S[w]; h = None
            if P['free'] < 1 or P['pinch'] > 0:
                h = grip(bk, near, P['slide'] if near else 1)
                if P['pinch'] > 0: m = P['pinch']; h = h.mix(pinch(bk), m, CLEAR).move(V(-66, -20) * smooth(m, 0, CLEAR) * (1 - smooth(m, CLEAR, 1)))      # out past the edge of the book, then over: fingers never pass through it
            if P['free'] > 0:
                p = Tw(P['wrist']); g = free(p, P['ang'], P['curl'], 1, P['spread'], P['point'])
                if P['roll'] > 0: g = g.mix(free(p, P['ang'], P['curl'], -1, P['spread'], P['point']), P['roll'])      # the forearm turning over
                if P['strap'] > 0: g = g.mix(strap(Tw(P['rope']), P['ropeang']), P['strap'])
                if h is None: h = g
                else: m = P['free']; h = h.mix(g, m, CLEAR).move((lerp(V(-46, 16), V(-14, 2), S['stow']) if near else V(46, 16)) * smooth(m, 0, CLEAR) * (1 - smooth(m, CLEAR, 1)))
            out.append(h)
        return out
    def fixed(s, name, *ops):
        """Place an unchanging approved drawing. film.py draws these once and moves the picture, so their texture cannot shimmer."""
        m = np.eye(3)
        for o in ops: m = m @ o
        s.a.raw('\x00%s|%s\x00' % (name, ' '.join('%.5f' % q for q in (m[0, 0], m[1, 0], m[0, 1], m[1, 1], m[0, 2], m[1, 2]))))
    def svg(s, S):
        """One frame as plain, editable SVG."""
        P = s.draw(S).split('\x00'); return ''.join(p if i % 2 == 0 else '<g id="x%s"><g transform="matrix(%s)">%s</g></g>' % (p.split('|')[0], p.split('|')[1], s.fix[p.split('|')[0]]) for i, p in enumerate(P))
    def draw(s, S, measure=False):
        """S: see base(). Returns the SVG markup for one frame. measure=True only works out where everything is."""
        a = s.a = Art(s.st, 1, 'k'); hip = V(S['x'], -s.F.HIP + S['y']); ln = S['lean']; Tw = lambda p: hip + turn(V(*p), ln); s.info = {}
        B = 'translate(%.3f %.3f) rotate(%.3f)' % (*hip, ln); piv = V(-20, -240)
        bk = Book(Tw(S['book']), S['roll'], S['turn'], S['phi'], S['leaf']) if S['hasbook'] else None; HN, HF = s.hands(S, bk, Tw); sn, sf = Tw(s.SH[0]), Tw(s.SH[1])
        front = s.v == 'f'
        BM = mT(*hip) @ mR(ln); s.fixed('burden', BM, mT(*piv), mR(S['load']), mT(*-piv)); s.info.update(hip=hip, book=bk, hn=HN, hf=HF, feet=[])
        en, k1 = solve(sn, HN.wrist, *s.F.ARM, S['n']['bend'], True); ef, k2 = solve(sf, HF.wrist, *s.F.ARM, S['f']['bend'], True); mn, mf = en + (HN.wrist - en) * .6, ef + (HF.wrist - ef) * .6; s.info.update(en=en, ef=ef, stretch=(k1, k2))
        if measure:
            for n, sg in (('F', 1), ('N', -1)): an = V(*S['foot' + n][:2]); s.info['feet'].append((an, solve(hip + V(sg * s.F.HIPX[s.v], 8), an, *s.F.LEN, -1)[1]))
            return
        far_in_front = S['f']['free'] < .5 or s.v != 's' or S['f']['strap'] > .5; over = S['over'] or turn(HN.palm - hip, -ln)[1] < -228
        G = lambda n: a.raw('<g id="x%s">' % n); E = lambda: a.raw('</g>')
        def farhand(p): G('hand-far'); body = s.palm('pf', HF, ef, mf); s.digits('df', HF, body, False); E(); return body
        def sleeve(n, sh, el, mid): G('sleeve-near' if n == 'sn' else 'sleeve-far'); s.limb(n, sh, el, mid, s.F.SLEEVE, s.pal['tunic'], seed=1 if n == 'sn' else -1); s.a.tag(n + 'c'); s.a.ink([tuple(el + V(-8, -10)), tuple(el), tuple(el + V(0, 12))], .5); E()
        if not front:
            if not far_in_front: G('hand-far'); bodyF = s.palm('pf', HF, ef, mf); s.digits('df', HF, bodyF, True); E()
            sleeve('sf', sf, ef, mf)
        if hasattr(s.F, 'skirtback'): G('coat-back'); s.F.skirtback(s, S, hip, Tw); E()
        hx = s.F.HIPX[s.v]; TH, SHN = s.F.LEN
        for i, (n, sg) in enumerate((('F', 1), ('N', -1))):
            fx, fy, fa = S['foot' + n]; an = V(fx, fy); hp = hip + V(sg * hx, 8); kn, k = solve(hp, an, TH * (.992 if front else 1), SHN * (.992 if front else 1), S.get('knee', -1) * (1 if s.v != 'f' else -sg * -1)); s.info['feet'].append((an, k)); P = s.pal
            m = lambda L: [tuple(turn(V(x, y + 34), fa) + an) for x, y in L]; m = lambda L: [tuple(turn(V(x, y + 34 - 34), fa) + an) for x, y in L]
            ft = [(-24, 4), (-34, 24), (-28, 34), (10, 35), (54, 34), (72, 24), (56, 8), (22, -2)] if s.v != 'f' else [(-26 * sg, 8), (-30 * sg, 28), (-6 * sg, 36), (36 * sg, 35), (56 * sg, 24), (40 * sg, 7), (18 * sg, -2)]
            G('leg-far' if n == 'F' else 'leg-near'); a.tag('shoe' + n); a.anchor = (tuple(an), fa); a.shape(m(ft), P['shoe'], ink=.9); a.anchor = None; a.tag('sole' + n); a.ink(m([(x, y + 4) for x, y in ft[1:6]]), 1.7); a.ink(m([(-24, 10), (24, 14), (24, 32)] if s.v != 'f' else [(-26 * sg, 14), (8 * sg, 14), (36 * sg, 33)]), .7)
            s.limb('leg' + n, hp, kn, an + lerp(V(0, 5), unit(an - kn) * 5, S['kneel']), s.F.LEGR, P['trousers'], seed=sg); a.tag('knee' + n); a.ink([tuple(kn + V(-14, 4)), tuple(kn + V(0, 9)), tuple(kn + V(12, 3))], .55); E()
        TORSO = (BM, mT(0, -250), np.array([[1, math.tan(math.radians(S['hem'])), 0], [0, 1, 0], [0, 0, 1.0]]), mT(0, 250)); s.fixed('neck', BM)
        if hasattr(s.F, 'skirt'): G('skirt'); s.F.skirt(s, S, hip, Tw); E()
        s.fixed('body', *TORSO)
        if S.get('haul'): q = Tw(S['f']['rope']); r = V(math.cos(math.radians(S['f']['ropeang'])), math.sin(math.radians(S['f']['ropeang']))); n0 = Tw(s.NK + V(-22, 30)); s.F.a = a; a.tag('haul'); G('rope-hauled'); s.F.rope([tuple(n0), tuple((n0 + q) / 2 + V(2, -2)), tuple(q + r * 14)], 7); E()
        if front: far_sleeve = lambda: sleeve('sf', sf, ef, mf)
        bodyF = None
        if far_in_front: bodyF = farhand(True)
        bodyN = None
        if not HN.palmfront: G('hand-near'); bodyN = s.palm('pn', HN, en, mn); s.digits('dn', HN, bodyN, False); E()
        if bk: G('book'); s.book(bk); a.anchor = None; E()
        if S['scroll']: G('parchment'); s.F.parchment(s, S['scroll'], Tw); a.anchor = None; E()
        if S['stow'] > 0: s.fixed('ropes', *TORSO)
        if HN.palmfront and not over: G('hand-near'); bodyN = s.palm('pn', HN, en, mn); E()
        def lift(fn):                      # in a shared scene, fingers holding something shared are drawn over it, after both figures
            n = len(a.out); fn()
            if S['split'] == ('far' if fn is ff else 'near'): s.lifted.append(''.join(a.out[n:])); del a.out[n:]
        def ff(): G('fingers-far'); s.digits('df', HF, bodyF, True); E()
        s.lifted = []
        if far_in_front: lift(ff)
        if far_in_front and not front: s.a.tag('cuff'); d = unit(HF.wrist - ef); n = V(-d[1], d[0]); s.a.ink([tuple(mf + n * s.F.SLEEVE[2] * -k + d * e) for k, e in ((-1, 0), (-.5, 2), (0, 7), (.5, 5), (1, 0))], .95)
        if front: far_sleeve()
        def fn_(): G('fingers-near'); s.digits('dn', HN, bodyN, True); E()
        def neararm(): lift(fn_) if S['split'] == 'near' else fn_(); sleeve('sn', sn, en, mn)
        if not over: neararm()
        if s.cape: s.fixed('cape', BM)
        hd = Tw(s.NK) + V(S['hdx'], S['hdy']); s.fixed('head', mT(*hd), mR(S['tilt']), np.diag([*s.F.HEAD, 1.0])); a.raw('<g id="xface"><g transform="translate(%.3f %.3f) rotate(%.3f) scale(%s %s)">' % (*hd, S['tilt'], *s.F.HEAD)); s.face(S['face'], S['blink'], S['gaze'], S['tear']); [s.drop(i, p) for i, p in S['drops']]; a.raw('</g></g>')
        if over: G('hand-near'); bodyN = s.palm('pn', HN, en, mn); E(); neararm()
        return ''.join(a.out)

def base(view, **k):
    """A calm standing State. Every other state is this one with numbers changed."""
    fn, ff = FEET[view]; hand = lambda **q: dict(dict(free=0.0, pinch=0.0, slide=0.0, strap=0.0, wrist=(0, 0), ang=90.0, curl=.5, spread=0.0, point=0.0, roll=0.0, bend=1, rope=(0, 0), ropeang=90.0), **q)
    S = dict(x=0.0, y=0.0, lean=dict(q=6, s=11, f=0)[view], tilt=dict(q=2, s=-3, f=3)[view], hdx=0.0, hdy=0.0, load=0.0, hem=0.0, hasbook=True, book=(72, -108), roll=4.0, turn=0.0, phi=0.0, leaf=0.0,
        n=hand(), f=hand(bend=-1), footN=(fn, -34, 0.0), footF=(ff, -34, 0.0), face=FACES_['neutral'], blink=0.0, gaze=(0, 0), tear=0.0, drops=(), over=False, stow=0.0, kneel=0.0, scroll=None, split=None)
    if view == 's': S.update(book=(116, -112), roll=2.0); S['f'] = hand(free=1.0, wrist=(46, -58), ang=82.0, curl=.6, bend=1)
    if view == 'f': S.update(book=(12, -112), roll=-4.0, hdy=9.0); S['n'] = hand(free=1.0, wrist=(-122, -60), ang=93.0, curl=.6, bend=1); S['f'] = hand(bend=-1)
    S.update(k); return S

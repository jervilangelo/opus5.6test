"""inkpen - a tiny hand-drawing engine that writes plain, editable SVG.

Every line is a filled, variable-width ink shape with seeded wobble (not an SVG
stroke), and every colour area is a wash/print/gouache fill with a texture filter.
Points may carry a third item 'c' to mark a sharp corner: (x, y, 'c').
"""
import math, random, zlib

def _cr(p0, p1, p2, p3, n):
    out = []
    for i in range(n):
        t = i / n; t2 = t * t; t3 = t2 * t
        out.append(tuple(0.5 * ((2 * p1[k]) + (-p0[k] + p2[k]) * t + (2 * p0[k] - 5 * p1[k] + 4 * p2[k] - p3[k]) * t2
                         + (-p0[k] + 3 * p1[k] - 3 * p2[k] + p3[k]) * t3) for k in (0, 1)))
    return out

def _open(pts):
    if len(pts) < 2: return [p[:2] for p in pts]
    P = [p[:2] for p in pts]
    P = [(2 * P[0][0] - P[1][0], 2 * P[0][1] - P[1][1])] + P + [(2 * P[-1][0] - P[-2][0], 2 * P[-1][1] - P[-2][1])]
    out = []
    for i in range(1, len(P) - 2):
        n = max(3, int(math.dist(P[i], P[i + 1]) / 4))
        out += _cr(P[i - 1], P[i], P[i + 1], P[i + 2], n)
    return out + [P[-2]]

def spline(pts, closed=False):
    """Dense polyline through pts, smooth except at 'c' corners."""
    pts = list(pts)
    corners = [i for i, p in enumerate(pts) if len(p) > 2]
    if closed:
        if not corners:
            P = [p[:2] for p in pts]; n = len(P); out = []
            for i in range(n):
                out += _cr(P[i - 1], P[i], P[(i + 1) % n], P[(i + 2) % n], max(3, int(math.dist(P[i], P[(i + 1) % n]) / 4)))
            return out + [out[0]]
        k = corners[0]; pts = pts[k:] + pts[:k] + [pts[k]]
        corners = [i for i, p in enumerate(pts) if len(p) > 2]
    cuts = sorted(set([0] + corners + [len(pts) - 1])); out = []
    for a, b in zip(cuts, cuts[1:]):
        out += _open(pts[a:b + 1])[:-1]
    return out + [pts[-1][:2]]

def resample(P, step):
    out = [P[0]]; acc = 0.0
    for a, b in zip(P, P[1:]):
        d = math.dist(a, b)
        while d > 1e-9 and acc + d >= step:
            t = (step - acc) / d; a = (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
            out.append(a); d = math.dist(a, b); acc = 0.0
        acc += d
    if math.dist(out[-1], P[-1]) > step * .35: out.append(P[-1])
    return out

def even(P, step):
    """Resample into equal steps, so a shape that grows slowly never gains a point with a visible jump."""
    L = sum(math.dist(a, b) for a, b in zip(P, P[1:])); n = max(2, round(L / step)); st = L / n; out = [P[0]]; acc = 0.0; i = 0
    if L < 1e-6: return [P[0], P[0], P[0]]
    for a, b in zip(P, P[1:]):
        d = math.dist(a, b)
        while d > 1e-9 and acc + d >= st - 1e-9 and len(out) < n:
            t = (st - acc) / d; a = (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t); out.append(a); d = math.dist(a, b); acc = 0.0
        acc += d
    return out + [P[-1]]

def path_d(P, closed=True):
    """Smooth cubic path through a point list."""
    n = len(P); f = lambda v: ('%.1f' % v).rstrip('0').rstrip('.')
    if n < 3: return 'M' + 'L'.join('%s %s' % (f(x), f(y)) for x, y in P)
    s = ['M%s %s' % (f(P[0][0]), f(P[0][1]))]
    for i in range(n if closed else n - 1):
        g = (lambda j: P[j % n]) if closed else (lambda j: P[min(max(j, 0), n - 1)])
        a, b, c, d = g(i - 1), g(i), g(i + 1), g(i + 2)
        s.append('C%s %s %s %s %s %s' % tuple(f(v) for v in (b[0] + (c[0] - a[0]) / 6, b[1] + (c[1] - a[1]) / 6,
                 c[0] - (d[0] - b[0]) / 6, c[1] - (d[1] - b[1]) / 6, c[0], c[1])))
    return ''.join(s) + ('Z' if closed else '')

class Noise:
    def __init__(s, rng, wl): s.v = [rng.uniform(-1, 1) for _ in range(512)]; s.wl = wl
    def __call__(s, x):
        x /= s.wl; i = math.floor(x); t = x - i; t = t * t * (3 - 2 * t)
        return s.v[i % 512] * (1 - t) + s.v[(i + 1) % 512] * t

def rot(p, deg, o=(0, 0)):
    a = math.radians(deg); x, y = p[0] - o[0], p[1] - o[1]
    return (o[0] + x * math.cos(a) - y * math.sin(a), o[1] + x * math.sin(a) + y * math.cos(a)) + tuple(p[2:])

def shift(pts, dx=0, dy=0, s=1, deg=0, sx=1):
    return [rot((p[0] * s * sx, p[1] * s) + tuple(p[2:]), deg)[0:2] and
            (rot((p[0] * s * sx, p[1] * s), deg)[0] + dx, rot((p[0] * s * sx, p[1] * s), deg)[1] + dy) + tuple(p[2:]) for p in pts]

def ell(cx, cy, rx, ry, n=10, deg=0):
    return [rot((cx + rx * math.cos(2 * math.pi * i / n), cy + ry * math.sin(2 * math.pi * i / n)), deg, (cx, cy)) for i in range(n)]

def ik(a, b, l1, l2, bend):
    """Elbow/knee between a and b. bend=+1/-1 picks the side. b is clamped to reach."""
    d = math.dist(a, b); m = (l1 + l2) * .995
    if d > m: b = (a[0] + (b[0] - a[0]) * m / d, a[1] + (b[1] - a[1]) * m / d); d = m
    d = max(d, abs(l1 - l2) + 1)
    c = (l1 * l1 + d * d - l2 * l2) / (2 * l1 * d); ang = math.acos(max(-1, min(1, c))) * bend
    base = math.atan2(b[1] - a[1], b[0] - a[0])
    return (a[0] + l1 * math.cos(base + ang), a[1] + l1 * math.sin(base + ang)), b

def tube(joints, radii):
    """Two soft sides of a limb through joints. Returns (sideA, sideB) point lists."""
    P = []
    c = _open(joints); L = [0]
    for a, b in zip(c, c[1:]): L.append(L[-1] + math.dist(a, b))
    jl = [min(range(len(c)), key=lambda i: math.dist(c[i], j)) for j in joints]
    A, B = [], []
    idx = list(range(0, len(c), max(1, len(c) // 9)))
    if idx[-1] != len(c) - 1: idx[-1] = len(c) - 1
    for i in idx:
        k = max(j for j in range(len(jl)) if jl[j] <= i); k = min(k, len(jl) - 2)
        t = (i - jl[k]) / max(1, jl[k + 1] - jl[k]); r = radii[k] + (radii[k + 1] - radii[k]) * t
        a, b = c[max(0, i - 2)], c[min(len(c) - 1, i + 2)]; d = math.dist(a, b) or 1
        n = (-(b[1] - a[1]) / d, (b[0] - a[0]) / d)
        for S, q in ((A, (c[i][0] + n[0] * r, c[i][1] + n[1] * r)), (B, (c[i][0] - n[0] * r, c[i][1] - n[1] * r))):
            if i in (idx[0], idx[-1]) or min(math.dist(q, z) for z in c) > r * .86: S.append(q)   # drop points that fold inside a tight bend
    return A, B

class Art:
    """Collects SVG. `style` supplies the look: .fill(art, d, colour, kind) and pen settings."""
    def __init__(s, style, seed=1, prefix=''):
        s.st = style; s.rng = random.Random(seed); s.out = []; s.n = 0; s.px = prefix; s.boil = None; s.k = 0; s.stable = False; s.anchor = None
    def redraw(s, *noises):
        """Line boil: the same stroke, traced again by the same hand (s.boil = which tracing). None = the approved drawing."""
        if s.boil is not None:
            s.k += 1; r = random.Random(s.boil * 7919 + s.k)
            for n in noises: n.v = [.82 * a + .5 * r.uniform(-1, 1) for a in n.v]
    def tag(s, name):
        """Give the next strokes their own fixed randomness, so each line keeps its character in every frame."""
        s.stable = True; s.rng = random.Random(zlib.crc32(name.encode())); s.uidbase = name; s.un = 0
    def raw(s, t): s.out.append(t)
    def open(s, name, tf=''):
        s.out.append('<g id="%s%s"%s>' % (s.px, name, ' transform="%s"' % tf if tf else ''))
    def close(s): s.out.append('</g>')
    def uid(s):
        s.n += 1; return '%s_%d' % (s.px or 'k', s.n)

    def shape(s, pts, col, closed_ink=True, ink=1, **kw):
        """Fill a closed shape; outline it unless closed_ink=False."""
        P = spline(pts, True)
        s.fill(P, col, **kw)
        if closed_ink: s.ink(pts, ink, closed=True)
    def fill(s, P, col, **kw):
        nz = Noise(s.rng, 70); s.redraw(nz); a = s.st.fill_wobble; out = []
        for i, p in enumerate((even if s.stable else resample)(P, 9)[:-1]): out.append((p[0] + nz(i * 9) * a, p[1] + nz(i * 9 + 999) * a))
        if s.anchor:                     # colour and its paper texture belong to the moving part, not to the page
            (ox, oy), an = s.anchor; out = [rot((x - ox, y - oy), -an) for x, y in out]; kw['off'] = rot(kw.get('off', (4, 3)), -an); s.raw('<g transform="translate(%.3f %.3f) rotate(%.3f)">' % (ox, oy, an)); s.st.fill(s, path_d(out), col, **kw); s.raw('</g>'); return
        s.st.fill(s, path_d(out), col, **kw)
    def ink(s, pts, w=1, closed=False, taper=None, col=None, dense=False, wob=1):
        st = s.st; P = list(pts) if dense else spline(pts, closed)
        if closed:                       # a hand closes a loop with a slight overlap
            corners = [p for p in pts if len(p) > 2]
            if not corners:
                k = int(s.rng.random() * len(P)) if s.stable else s.rng.randrange(len(P)); P = P[k:-1] + P[:k] ; P = P + P[:max(3, int(st.overlap / 4))]
            else: P = P + P[1:3]
        if len(P) < 2: return
        for rep in range(st.passes if w >= .6 else 1):
            Q = even(P, st.step) if s.stable else resample(P, st.step)
            if len(Q) < 2: return
            if len(Q) == 2: Q = [Q[0], ((Q[0][0] + Q[1][0]) / 2, (Q[0][1] + Q[1][1]) / 2), Q[1]]
            n1, n2 = Noise(s.rng, st.wl), Noise(s.rng, st.wl * .8); s.redraw(n1, n2); L = len(Q) * st.step
            W = st.pen * w * (1 if rep == 0 else .6); tp = st.taper if taper is None else taper
            amp = st.wobble * wob * (1 if rep == 0 else 1.7) * min(1, L / 60)
            A, B = [], []
            for i, p in enumerate(Q):
                a, b = Q[max(0, i - 1)], Q[min(len(Q) - 1, i + 1)]; d = math.dist(a, b) or 1
                nx, ny = -(b[1] - a[1]) / d, (b[0] - a[0]) / d; x = i * st.step
                e = min(1, (min(i, len(Q) - 1 - i) + .25) * st.step / max(1, min(tp, L * .45))) if tp else 1
                h = W / 2 * (.25 + .75 * math.sqrt(e)) * (1 + st.vary * n2(x)) * (1 + st.weight * (.55 * abs(nx) ** 1 + (.45 if (ny if ny > 0 else 0) else 0)) - st.weight * .4)
                o = n1(x) * amp
                A.append((p[0] + nx * (o + h), p[1] + ny * (o + h))); B.append((p[0] + nx * (o - h), p[1] + ny * (o - h)))
            s.out.append('<path d="%s" fill="%s"%s/>' % (path_d(A + B[::-1]), col or st.inkcol, st.inkattr))
    def dot(s, x, y, rx, ry=None, col=None, deg=0):
        ry = ry or rx; r = s.rng
        P = [(p[0] + r.uniform(-.06, .06) * rx, p[1] + r.uniform(-.06, .06) * ry) for p in ell(x, y, rx, ry, 9, deg)]
        s.out.append('<path d="%s" fill="%s"/>' % (path_d(P), col or s.st.inkcol))
    def limb(s, joints, radii, col, cuff=True, w=1, wavy=0, **kw):
        A, B = tube(joints, radii); j0, j1 = joints[0], joints[1]; dd = math.dist(j0, j1) or 1; v = ((j1[0] - j0[0]) / dd, (j1[1] - j0[1]) / dd); r0 = radii[0]
        arc = lambda deg, sg: (j0[0] - v[0] * r0 * math.sin(math.radians(deg)) - sg * v[1] * r0 * math.cos(math.radians(deg)), j0[1] - v[1] * r0 * math.sin(math.radians(deg)) + sg * v[0] * r0 * math.cos(math.radians(deg)))
        capA, capB = [arc(58, 1), arc(28, 1)], [arc(28, -1), arc(58, -1)]; a, b = A[-1], B[-1]
        d = math.dist(joints[-2], joints[-1]) or 1; u = ((joints[-1][0] - joints[-2][0]) / d, (joints[-1][1] - joints[-2][1]) / d)
        m = []
        for t in ((.25, .5, .75) if wavy else (.5,)):
            j = s.rng.uniform(-1, 1) * wavy + radii[-1] * .22
            m.append((a[0] + (b[0] - a[0]) * t + u[0] * j, a[1] + (b[1] - a[1]) * t + u[1] * j))
        end = [a + ('c',)] + m + [b + ('c',)] if cuff else [a] + [(m[0][0] + u[0] * radii[-1] * .5, m[0][1] + u[1] * radii[-1] * .5)] + [b]
        line = capA + A[:-1] + end + B[:-1][::-1] + capB   # rounded shoulder/hip, so no square paper-doll tops
        s.fill(spline(line + [arc(90, 1), line[0]], False), col, **kw)
        s.ink(line, w)
    def hatch(s, clip_pts, box, gap=11, deg=60, w=.55, col=None, op=.6, filt=''):
        """Loose crayon/pen hatching clipped to a shape."""
        i = s.uid(); s.raw('<clipPath id="c%s"><path d="%s"/></clipPath><g clip-path="url(#c%s)" opacity="%s"%s>' % (i, path_d(resample(spline(clip_pts, True), 8)[:-1]), i, op, filt))
        x0, y0, x1, y1 = box; cx, cy = (x0 + x1) / 2, (y0 + y1) / 2; hw, hh = (x1 - x0) / 2, (y1 - y0) / 2; r = s.rng
        k = -hw
        while k < hw:
            a = rot((cx + k + r.uniform(-3, 3), cy - hh * r.uniform(.7, 1)), deg - 90, (cx, cy)); b = rot((cx + k + r.uniform(-3, 3), cy + hh * r.uniform(.7, 1)), deg - 90, (cx, cy))
            s.ink([a, ((a[0] + b[0]) / 2 + r.uniform(-3, 3), (a[1] + b[1]) / 2 + r.uniform(-3, 3)), b], w, col=col); k += gap * r.uniform(.7, 1.3)
        s.raw('</g>')

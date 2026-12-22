"""Movement: smooth tracks, walking and running with planted feet, and the soft follow-through of burden and tunic.
Everything is a pure function of time, so a frame is always the same and can be drawn at any rate."""
from puppet import *
from scipy.interpolate import PchipInterpolator
from scipy.ndimage import gaussian_filter1d, maximum_filter1d

class Track:
    """Keys joined by a smooth curve: it eases out of and into every hold and never overshoots or stops in between."""
    def __init__(s, *keys, soft=0.0):
        t = [k[0] for k in keys]; v = np.array([k[1] for k in keys], float); s.f = PchipInterpolator(t, v, axis=0) if len(t) > 1 else None; s.v = v; s.a, s.b = t[0], t[-1]; s.soft = soft
    def __call__(s, t):
        g = lambda t: s.v[0] if s.f is None else s.f(min(s.b, max(s.a, t)))
        if not s.soft: return g(t)
        w = [.06, .24, .4, .24, .06]; return sum(k * g(t + (i - 2) * s.soft) for i, k in enumerate(w))      # rounds acceleration, like easing in and out

ease = lambda t, a, b: .5 - .5 * math.cos(math.pi * min(1, max(0, (t - a) / (b - a))))
def blinks(times):
    """Lids that travel: about four drawings down and six up."""
    def f(t):
        b = 0.0
        for c in times: b = max(b, ease(t, c - .19, c) if t <= c else 1 - ease(t, c + .04, c + .31))
        return b
    return f

class Spring:
    """A damped weight that trails a driving value: the burden rocking, the hem swinging."""
    def __init__(s, drive, T, hz, damp, dt=1 / 480):
        n = int(T / dt) + 2; w = 2 * math.pi * hz; x = v = 0.0; s.o = np.zeros(n); s.dt = dt
        for i in range(n): a = drive(i * dt) - 2 * damp * w * v - w * w * x; v += a * dt; x += v * dt; s.o[i] = x
    def __call__(s, t): p = min(len(s.o) - 1.001, max(0, t / s.dt)); i = int(p); return s.o[i] + (s.o[i + 1] - s.o[i]) * (p - i)
def accel(f, h=.03): return lambda t: (f(t + h) - 2 * f(t) + f(max(0, t - h))) / h / h

class Gait:
    """Standing, walking and running are one motion whose speed changes. Each footprint is fixed on the ground from
    touch-down to lift-off, and the next one is placed where his body will need it: the feet cannot slide."""
    def __init__(s, speed, T, view, stop=True, dt=1 / 480, who=Christian, feet=None, settle=False):
        leg = sum(who.LEN) / 252.5; HIPX = who.HIPX; FEET = {view: feet or globals()['FEET'][view]}; HP = who.HIP - 8; RE = 249 * leg
        n = int(T / dt) + 2; s.dt = dt; s.T = T; t = np.arange(n) * dt; v = s.v = np.array([max(0, float(speed(q))) for q in t]); s.x = np.concatenate([[0], np.cumsum((v[1:] + v[:-1]) / 2 * dt)])
        stride = np.interp(v, [0, 60, 170, 430], np.array([112, 140, 204, 326]) * leg); f = v / stride; ph = np.concatenate([[0], np.cumsum((f[1:] + f[:-1]) / 2 * dt)])
        if stop and ph[-1] > .3: ph *= (round((ph[-1] - .08) * 2) / 2 + .08) / ph[-1]          # arrive with both feet down
        s.ph = ph; s.duty = np.interp(v, [0, 170, 430], [.66, .62, .40]); s.w = np.interp(v, [0, 90, 170], [0, .8, 1]); s.run = np.array([smooth(q, 190, 400) for q in v]); s.view = view; s.foot = {}
        for w, off in (('N', 0.0), ('F', .5)):
            P = ph + off; K = np.floor(P + 1e-9).astype(int); fr = P - K; rest = FEET[view][0 if w == 'N' else 1]; hx = HIPX[view] * (-1 if w == 'N' else 1); plant = {}
            for k in range(K[0], K[-1] + 2):
                if k == K[0]: plant[k] = rest; continue
                i = int(np.searchsorted(P, k + .31)); j = min(i, n - 1); plant[k] = s.x[j] + lerp(rest, hx * .7, smooth(v[j], 0, 130))
                if settle and stop and k == K[-1]: plant[k] = s.x[-1] + rest      # the last step lands in his ordinary stance
                if i >= n and not stop: plant[k] = s.x[-1] + v[-1] / max(.01, f[-1]) * (k + .31 - P[-1]) + hx * .7
            out = np.zeros((n, 4))
            for i in range(n):
                k, p, d, g, r_ = K[i], fr[i], s.duty[i], s.w[i], s.run[i]
                hs, ho = -15 * g * (1 - .5 * r_), lerp(34, 46, r_) * g
                def stance(x0, q, first):
                    a = (0 if first else hs * (1 - smooth(q, 0, .2))) + ho * smooth(q, .58, 1)
                    pv = V(58, 34) if a > 0 else V(-28, 34); q_ = turn(pv, a); return V(x0, -34) + pv - q_, a
                if p < d: q, a = stance(plant[k], p / d, k == K[0]); out[i] = (*q, a, 1)
                else:
                    q = (p - d) / (1 - d); p0, a0 = stance(plant[k], 1, False); p1, a1 = stance(plant[k + 1], 0, False); e = smooth(q); lift = lerp(20, 80, r_) * max(g, .5)
                    pos = p0 + (p1 - p0) * e; out[i] = (pos[0], pos[1] - lift * math.sin(math.pi * q) ** 1.6 * (1.25 - .5 * q), a0 + (a1 - a0) * smooth(q, .1, .95) + lerp(8, 34, r_) * g * math.sin(math.pi * q) ** 2 * (1 - q), 0)
            s.foot[w] = out
        need = np.zeros(n)
        for w in 'NF':
            hx = HIPX[view] * (-1 if w == 'N' else 1); o = s.foot[w]; dx = o[:, 0] - s.x - hx; m = np.sqrt(np.maximum(0, RE ** 2 - np.minimum(dx ** 2, 240 ** 2))); need = np.maximum(need, np.where(o[:, 3] > 0, o[:, 1] - m + HP, 0))
        c = np.cos(4 * np.pi * (ph - s.duty / 2)); bob = s.w * ((1 - s.run) * -3.5 + s.run * 15) * c
        s.y = gaussian_filter1d(np.maximum(maximum_filter1d(need, int(.11 / dt)), s.w * (7 + 5 * s.run) + bob), .035 / dt, mode='nearest')
    def _i(s, a, t): p = min(len(a) - 1.001, max(0, t / s.dt)); i = int(p); return a[i] + (a[i + 1] - a[i]) * (p - i)
    def at(s, t): g = lambda a: s._i(a, t); return dict(x=g(s.x), y=g(s.y), v=g(s.v), ph=g(s.ph), w=g(s.w), run=g(s.run), footN=tuple(g(s.foot['N'])[:3]), footF=tuple(g(s.foot['F'])[:3]))

LOW, HIGH = (72, -106), (100, -112)         # where the closed book is carried, and where it is read
class Reading:
    """Raise, open, read, turn a page, close, lower. Give the moment each part starts and how long it takes."""
    def __init__(s, up=None, open_=None, turn_=None, close=None, down=None, start_open=False):
        o0 = 1.0 if start_open else 0.0; K = lambda ev, a, b: [(ev[0], a), (ev[0] + ev[1], b)]; s.turn_ = turn_
        so = .035
        if start_open: s.pos = Track((0, HIGH)); s.o = Track((0, 1)); s.phi = Track((0, 78)); s.slide = Track((0, 1))
        else:
            u, d = up[0], up[1]; P = [(u - .02, LOW), (u + .16, (LOW[0] - 1, LOW[1] + 5)), (u + d * .62, (LOW[0] + 11, HIGH[1] - 15)), (u + d, HIGH)]; O = [(u + .14, 0), (u + d * 1.02, 1)]; c = open_; F = [(c[0], 0), (c[0] + c[1] * .55, 46), (c[0] + c[1], 78)]; L = [(c[0] - .25, 0), (c[0] + c[1] * .8, 1)]
            if close: q = close; F += [(q[0], 78), (q[0] + .14, 80), (q[0] + q[1] * .55, 38), (q[0] + q[1], 0)]; L += [(q[0] + q[1] * .15, 1), (q[0] + q[1] * 1.15, 0)]
            if down: e, g = down; P += [(e, HIGH), (e + g * .35, (HIGH[0] - 5, HIGH[1] - 9)), (e + g, (LOW[0], LOW[1] + 3)), (e + g + .35, LOW)]; O += [(e - .1, 1), (e + g * .92, 0)]
            s.pos, s.o, s.phi, s.slide = Track(*P, soft=so), Track(*O, soft=so), Track(*F, soft=so), Track(*L, soft=so)
        if turn_:
            a, b = turn_; s.pin = Track((a, 0), (a + b * .15, CLEAR), (a + b * .29, 1), (a + b * .56, 1), (a + b * .8, CLEAR), (a + b, 0), soft=.05); s.leaf = Track((a + b * .31, 0), (a + b * .56, .56), (a + b * .82, 1), soft=so)
    def at(s, t): return dict(book=tuple(s.pos(t)), turn=float(s.o(t)), phi=float(s.phi(t)), slide=float(s.slide(t)), pinch=float(s.pin(t)) if s.turn_ else 0.0, leaf=float(s.leaf(t)) if s.turn_ else 0.0, roll=4 * (1 - float(s.o(t))))

# ------------------------------------------------------------------ kneeling: the feet, hips and knees of going down and getting up
class Kneel:
    """down=(start, seconds), up=(start, seconds) or None. Toes stay planted while he goes down over them; one knee, then the other.
    Getting up is the same path backwards, which is how people rise."""
    PIV = V(72, 26)
    def __init__(s, down, up=None, view='s'):
        s.down, s.up, s.view = down, up, view; hx = HIPX[view]; s.rest = {w: V(FEET[view][0 if w == 'N' else 1], -34) for w in 'NF'}; s.k = Track(*([(down[0], 0), (sum(down), 1)] + ([(up[0], 1), (sum(up), 0)] if up else [])), soft=.05)
        X = 25; s.HX = Track((0, 0), (.3, 13), (.64, X), (1, X), soft=.02); s.HY = Track((0, 0), (.14, 12), (.32, 52), (.64, 116.4), (1, 116.6), soft=.02)
        s.toe = {w: V(X + hx * (-1 if w == 'N' else 1) - 107.5, 0) for w in 'NF'}
    def foot(s, w, u):
        a, b = (.05, .32) if w == 'N' else (.66, .97); p0 = s.rest[w]; land = 38.0 if w == 'N' else 72.0; e = smooth(u, a, b); end = s.toe[w] - turn(s.PIV, land); q = min(1, max(0, (u - a) / (b - a)))
        if u < b: P = p0 + (end - p0) * e - V(0, (26 if w == 'N' else 34) * math.sin(math.pi * q) ** 1.5); return P, land * smooth(u, a - .02, b - .06)
        an = lerp(land, 75.0, smooth(u, b, .66)) if w == 'N' else lerp(land, 75.0, smooth(u, b, 1.0)); return s.toe[w] - turn(s.PIV, an), an
    def at(s, t):
        u = float(s.k(t)); n, na = s.foot('N', u); f, fa = s.foot('F', u); return dict(x=float(s.HX(u)), y=float(s.HY(u)), footN=(*n, na), footF=(*f, fa), k=smooth(u, .1, .5), u=u)

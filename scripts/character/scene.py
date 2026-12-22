"""Two characters, one parchment, one camera. usage: python3 scene.py [--out film.mp4] [--stills t,t.. file.png]
Evangelist's puppet is mirrored to face Christian. The parchment belongs to the scene: it is drawn once, between their palms and their
fingers, and each hand is solved to the same point on it, so nothing is swapped when it passes from one to the other."""
from tests import *; from parchment import *; import film, sys
from tests import _HoldQ
T_ = 34.0; CX, EM = -245.0, 228.0           # Christian's place; Evangelist's mirror line (page x = EM - his own x)
E_, C_ = Ev.Evangelist, Christian; s_ = .05
LINES = [('e', 1.2, 'If this be thy condition, why standest thou still?', 128, 22), ('c', 5.4, 'Because I know not whither to go.', 122, 34), ('c', 22.3, 'Whither must I fly?', 116, 36), ('e', 26.0, 'Do you see yonder shining light?', 122, 24), ('c', 29.6, 'I think I do.', 112, 36)]
say = lambda w: Speech(*[(t, *line(tx, a, b)) for q, t, tx, a, b in LINES if q == w])
# ---- the parchment's own path, in page space
_carry = (EM - 48, -118 - E_.HIP); _give = (22, -494); _read = (-50, -520)
ROD = Track((8.0, _carry), (8.2, (_carry[0] + 3, _carry[1] + 4)), (9.6, _give), (11.15, _give), (11.4, (20, -491)), (13.0, _read), (20.6, _read), (22.2, (-60, -486)), (34, (-60, -486)), soft=s_)
ANG = Track((8.0, 68), (9.6, 74), (11.2, 74), (13.7, 0), (20.6, 0), (22.2, 3), (34, 3), soft=s_); OPEN = Track((13.6, 0), (13.9, .04), (15.4, 1), soft=.06); SWAY = Spring(lambda t: 26 * accel(lambda q: float(OPEN(q)))(t) + .5 * accel(lambda q: float(ROD(q)[0]))(t), T_, .85, .3)
GIVE = Track((10.55, 0), (11.15, 1), soft=.03); TAKE = Track((9.7, 0), (10.25, 1), soft=.03)      # Evangelist's fingers open only after Christian's have closed
def rod(t):
    b = breath(t) * .8; q = ROD(t); return V(q[0], q[1] - b), float(ANG(t)) + float(SWAY(t)) * .35 * smooth(t, 13, 14)
def christian():
    L = Track((8.5, 0), (9.2, 1), soft=.04); RE = Track((8.6, 0), (8.8, -.04), (9.95, 1), soft=s_); bk = Track((11.4, 0), (12.8, 1), soft=s_); look = Track((26.3, 0), (27.3, 1), soft=s_)
    def extra(t, S):
        S['x'] = CX; S['footN'] = (S['footN'][0] + CX, *S['footN'][1:]); S['footF'] = (S['footF'][0] + CX, *S['footF'][1:]); S['split'] = 'far'; k = float(bk(t)); S['book'] = (S['book'][0] - 22 * k, S['book'][1] + 12 * k); S['n']['slide'] = 0.0
        c, an = rod(t); g = rodpoint(c, an, -48); r = float(RE(t)); p = to_local(S, C_, g); d = turn(V(1, 0), an + 90); q = to_local(S, C_, g + d * 47 + V(-6, 6)); hand(S, 'f', 1, free=float(L(t)), wrist=(150, -128), ang=42.0, curl=.5)
        hand(S, 'f', r, wrist=q, ang=-10.0, curl=.12, spread=.35); S['f'].update(rope=p, ropeang=an, strap=float(TAKE(t))); S['drops'] = tearfall(t, [(.4, 0), (3.6, 1), (17.6, 0), (19.2, 1)])
    return compose('q', T_, Track((0, 5), (1.2, 5), (2.2, -6), (5.0, -5), (5.6, -7), (7.6, -2), (8.6, 2), (10.6, 3), (12.8, 9), (15.4, 10), (20.4, 10), (21.6, -8), (26, -6), (27.2, -9), (34, -9), soft=.06), Track((0, 2), (2.2, 0), (11.4, 0), (13, 3), (20.4, 3), (21.6, 0)), Track((0, 4), (2.2, 0), (11.4, 0), (13, 5), (20.4, 5), (21.6, 0)), Track((0, 3), (2.2, 0), (8.6, 0), (8.85, -1.5), (10, 5), (10.9, 4), (12.7, 0), (20.6, 1), (21.7, -2), (22.3, 1.5), (24, .5), (27.3, 3.5), (34, 3), soft=.06),
        dict(sad=Track((2, 1), (5.0, .7), (7.8, .8), (9.2, .35), (12.4, .2), (13.4, 0), (17, 0), (18.4, .4), (20.6, .5), (21.8, .4), (24, .5), (27, 0), soft=s_), earnest=Track((2, 0), (5.0, .3), (7.8, .2), (9.2, .65), (12.0, .5), (13.0, 0), (20.6, 0), (21.8, .5), (26.4, .4), (27.4, .35), soft=s_), read=Track((11.8, 0), (13.2, 1), (16.8, 1), (18.4, .3), (20.4, .2), (21.4, 0), soft=s_), readsad=Track((16.4, 0), (18.2, .5), (20.4, .4), (21.4, 0), soft=s_), fear=Track((17, 0), (18.4, .1), (20.8, .2), (21.8, .25), (26.4, .2), (27.3, 0), soft=s_), hope=Track((26.4, 0), (27.6, .65), soft=s_)),
        Track((0, (0, 2)), (1.4, (0, 2)), (2.3, (4, -2)), (8.2, (4, -2)), (9.0, (4, 3)), (11, (4, 3)), (12.6, (4, 4)), (14.8, (-1, 3)), (15.6, (4, 3)), (15.9, (-1, 4)), (16.8, (4, 4)), (20.3, (3, 3)), (21.4, (4, -2)), (26.4, (4, -2)), (27.2, (6, -3)), soft=.03), blinks([.9, 2.1, 4.9, 7.9, 10.5, 12.3, 15.0, 17.5, 20.9, 24.4, 27.0, 31.8]), _HoldQ(), speech=say('c'), extra=extra, tremble=Track((17.2, 0), (18.6, .8), (20.4, .3), (21.4, 0)))
def evangelist():
    back = Track((11.0, 0), (12.7, 1), soft=s_); P = Track((24.3, 0), (24.55, -.03), (26.1, 1), (31.4, 1), (33.0, .12), soft=s_); nod = Track((1.2, 0), (1.6, 1), (2.4, .2), (3.0, .8), (3.9, .3), (4.4, .7), (5.0, 0), soft=s_)
    def extra(t, S):
        S['split'] = 'near'; S['scroll'] = None; n = float(nod(t)); S['tilt'] += 1.8 * n; S['hdy'] += 1.6 * n; c, an = rod(min(t, 11.15)); k = float(back(t)); g = rodpoint(c, an, 8); q = V(*to_local(S, E_, (EM - g[0], g[1]))); st = 1 - float(GIVE(t))
        rest = V(-84, -44); a = lerp(92.0, 191.0, max(-.05, float(P(t)))); up = V(*E_.SH['q'][0]) + turn(V(math.cos(math.radians(a)), math.sin(math.radians(a))) * (220 - 4 * math.sin(math.pi * min(1, max(0, float(P(t)))))), -S['lean']); u = smooth(float(P(t)), 0, .22); hd = turn(V(1, 0), 180 - an + 90)
        w = lerp(q + turn(hd * 47, -S['lean']) + V(-6, 6), rest, k); w = w + V(20, 26) * math.sin(math.pi * k); w = lerp(w, up, u)
        S['n'].update(rope=tuple(q), ropeang=180 - an, strap=st, wrist=tuple(w), ang=lerp(lerp(-6.0, 88.0, k), a - 2, u), curl=lerp(lerp(.12, .5, k), 0.0, smooth(float(P(t)), .2, .8)), spread=.3 * (1 - k), point=smooth(float(P(t)), .3, .9), roll=smooth(float(P(t)), .3, .8), bend=lerp(1.0, -1.0, smooth(float(P(t)), .3, .7)))
    return compose('q', T_, Track((0, 7), (8, 6), (9.6, 9), (11, 8), (13, 6), (22, 5), (24.4, 4), (26, -2), (31.4, -1), (33, 5), soft=.06), Track((0, 4), (24, 4), (26, 0), (31.4, 0), (33, 4)), Track((0, 5), (24, 5), (26, 0), (31.4, 0), (33, 5)), Track((0, 3), (8.1, 3), (8.35, 1.5), (9.7, 8), (10.9, 7), (12.7, 2.5), (24.2, 2.5), (24.6, 3.6), (26.1, -2.5), (31.4, -2), (33, 2), soft=.06),
        dict(kind=Track((0, .6), (5, .6), (8.2, 1), (12.6, 1), (15, .4), (20, .4), (22, 1), (24.4, 1), (26, .3), (31, .4), (32.6, 1), soft=s_), urgent=Track((0, .1), (1, .3), (4.4, .3), (5.4, 0), (24.4, 0), (26, .25), (29, .15), (31, 0), soft=s_), grave=Track((0, .4), (5, .4), (8.2, 0), (12.6, 0), (15, .6), (20, .6), (22, 0), soft=s_), glad=Track((24.4, 0), (26, .4), (31, .6), (32.6, .3), soft=s_)), Track((0, (2, 3)), (8.2, (2, 3)), (9.2, (2, 6)), (11, (2, 6)), (12.2, (3, 3)), (24.6, (3, 3)), (25.6, (-3, -2)), (26.6, (3, 2)), soft=.03), blinks([.7, 3.4, 6.2, 8.1, 11.6, 14.4, 18.8, 21.7, 24.5, 28.6, 31.6]), speech=say('e'), extra=extra, make=ebase, who=E_)
# ---- camera: it moves in to let us read, and comes back
CAM = Track((13.0, (22, -474, .93)), (15.8, (-30, -548, 1.68)), (19.6, (-30, -548, 1.68)), (21.8, (22, -474, .93)), soft=.09)
_g = {}
def init(_=None): _g.update(C=Puppet('q'), E=Puppet('q', E_), fc=christian(), fe=evangelist(), st=film.stage('i')); film._p['sp'] = None; _g['sc'], _g['se'] = film.sprites(_g['C']), film.sprites(_g['E'])
W_, H_ = 1920, 1080; cv2 = film.cv2
def paint(view, markup, sp, tf, sc, ox, oy):
    """Composite one puppet's drawing: vector parts and its fixed, approved pictures."""
    pre = '<g transform="%s">' % tf
    for i, p in enumerate(markup.split('\x00')):
        if i % 2 == 0:
            if not p.strip(): continue
            im = film.raster(pre + p + '</g>', W_, H_, '0 0 %d %d' % (W_, H_)); al = im[:, :, 3]; ys, xs = np.flatnonzero(al.any(1)), np.flatnonzero(al.any(0))
            if not len(ys): continue
            q = (slice(ys[0], ys[-1] + 1), slice(xs[0], xs[-1] + 1)); a = im[q][:, :, 3:].astype(np.float32) / 255; view[q] = im[q][:, :, :3] * a + view[q] * (1 - a)
        else:
            n, m = p.split('|'); m = [float(q) for q in m.split()]; M = np.array([[sc, 0, ox], [0, sc, oy], [0, 0, 1]]) @ np.array([[m[0], m[2], m[4]], [m[1], m[3], m[5]], [0, 0, 1]]) @ np.array([[1 / film.SS, 0, -430], [0, 1 / film.SS, -520], [0, 0, 1]]); im = cv2.warpAffine(sp[n], np.float32(M[:2]), (W_, H_), flags=cv2.INTER_LINEAR); view[:] = im[:, :, :3] + view * (1 - im[:, :, 3:] / 255)
def frame(t):
    if not _g: init()
    x, y, sc = CAM(t); x += .0; ox, oy = W_ / 2 - x * sc, H_ / 2 - y * sc; k = sc / .93; paper, gr = _g['st']; big = cv2.warpAffine(paper, np.float32([[k, 0, W_ / 2 * (1 - k)], [0, k, H_ / 2 * (1 - k)]]), (W_, H_), flags=cv2.INTER_LINEAR)
    fr = film.over(big, cv2.warpAffine(gr, np.float32([[k, 0, ox - 2600 * k], [0, k, oy - 66 * k]]), (W_, H_), flags=cv2.INTER_LINEAR)); view = fr.astype(np.float32); tf = 'translate(%.3f %.3f) scale(%.5f)' % (ox, oy, sc)
    exo = W_ - (ox + EM * sc); tfe = 'translate(%.3f %.3f) scale(%.5f)' % (exo, oy, sc)      # the mirrored page
    Se, Sc = _g['fe'](t), _g['fc'](t); shade = lambda x_: '<ellipse cx="%.2f" cy="3" rx="150" ry="13" fill="#6b5138" opacity=".2"/>' % x_
    v = view[:, ::-1].copy(); me = _g['E'].draw(Se); fe = ''.join(_g['E'].lifted); paint(v, shade(Se['x']) + me, _g['se'], tfe, sc, exo, oy); view = v[:, ::-1].copy()
    mc = _g['C'].draw(Sc); fc = ''.join(_g['C'].lifted); paint(view, shade(Sc['x']) + mc, _g['sc'], tf, sc, ox, oy)
    a = Art(Newspaper(), 1, 'k'); c, an = rod(t); parchment(a, dict(page='#f8efd8'), c, an, float(OPEN(t))); paint(view, ''.join(a.out), None, tf, sc, ox, oy)
    if fe: v = view[:, ::-1].copy(); paint(v, fe, None, tfe, sc, exo, oy); view = v[:, ::-1].copy()
    if fc: paint(view, fc, None, tf, sc, ox, oy)
    return np.clip(view + .5, 0, 255).astype(np.uint8)
if __name__ == '__main__':
    A = sys.argv[1:]
    if '--stills' in A:
        i = A.index('--stills'); fx = .25 if '--big' not in A else .6; F = [cv2.resize(frame(float(t)), None, fx=fx, fy=fx, interpolation=cv2.INTER_AREA) for t in A[i + 1].split(',')]; c = 4 if fx == .25 else 2
        while len(F) % c: F.append(F[-1] * 0)
        cv2.imwrite(A[i + 2], np.vstack([np.hstack(F[j:j + c]) for j in range(0, len(F), c)]))
    else: film.film('i', A[A.index('--out') + 1] if '--out' in A else '/tmp/test-i.mp4', source=(init, frame, T_, [(t, tx, a, b) for _, t, tx, a, b in LINES]))

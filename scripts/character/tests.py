"""The four approval tests. Each is a function: time in, State out."""
from motion import *
from speech import *
breath = lambda t: math.sin(2 * math.pi * t / 3.9)
def compose(view, T, head, dx, dy, lean, faces, gaze, blink, reading=None, gait=None, tear=None, tremble=None, body=None, speech=None, extra=None, make=None, who=None):
    base = make or globals()['base']
    b0 = base(view); ln = lambda t: b0['lean'] + float(lean(t)) + .35 * breath(t) + ((gait.at(t)['w'] * 5 + gait.at(t)['run'] * 9 + .9 * gait.at(t)['w'] * math.sin(4 * math.pi * gait.at(t)['ph'] - .6)) if gait else 0)
    X = (lambda t: gait.at(t)['x']) if gait else (lambda t: 0.0); Y = (lambda t: gait.at(t)['y']) if gait else (lambda t: 0.0)
    if body: X, Y = (lambda t: body.at(t)['x']), (lambda t: body.at(t)['y'])
    al, ax, ay = accel(ln), accel(X), accel(Y); load = Spring(lambda t: -.55 * al(t) - .22 * ax(t) + .1 * ay(t), T, 1.5, .34); hem = Spring(lambda t: .9 * al(t) + .5 * ax(t), T, 1.9, .42)
    def f(t):
        S = base(view); g = gait.at(t) if gait else None; r = reading.at(t) if reading else {}; tr = float(tremble(t)) if tremble else 0.0; sh = tr * .6 * (math.sin(t * 24) * .65 + math.sin(t * 33 + 1) * .35)      # a shiver slow enough to be drawn, not a stutter
        S.update(lean=ln(t) + sh * .22, tilt=b0['tilt'] + float(head(t)) - .28 * (ln(t) - b0['lean']) + sh * .35, hdx=float(dx(t)), hdy=float(dy(t)) + .5 * breath(t - .3), load=load(t), hem=max(-5, min(5, hem(t))), y=-.7 * breath(t), blink=blink(t), gaze=tuple(gaze(t)), tear=float(tear(t)) if tear else 0.0)
        S['face'] = mixface({k: float(w(t)) for k, w in faces.items() if float(w(t)) > 1e-4})
        if r: S.update(book=(r['book'][0] + sh * .7, r['book'][1] - 1.0 * breath(t - .15)), turn=r['turn'], phi=r['phi'], leaf=r['leaf'], roll=r['roll'] + sh * .5); S['n'].update(slide=r['slide'], pinch=r['pinch'])
        if g:
            ph = 2 * math.pi * g['ph']; S.update(x=g['x'], y=S['y'] + g['y'], footN=g['footN'], footF=g['footF']); w, q = g['w'], g['run']; bx, by = S['book']
            if view == 's':
                S['book'] = (bx + (5 * w + 9 * q) * -math.cos(ph - .35), by - 5 * w * abs(math.sin(ph)) ** 2 - 16 * q); S['roll'] += (2 * w + 4 * q) * -math.sin(ph - .3)
                A = 21 * w + 20 * q; a = 88 - A * math.cos(ph - .25) + 6 * q; R = 199 - 7 * w - 44 * q; W_ = V(*Christian.SH[view][1]) + turn(V(math.cos(math.radians(a)), math.sin(math.radians(a))) * R, -S['lean']); S['f'].update(wrist=tuple(W_), ang=a - 4 - 8 * w - 34 * q, curl=.55 + .35 * q)
            else: S['book'] = (bx + 1.6 * w * math.sin(ph), by + 2.4 * w * math.cos(2 * ph)); S['roll'] += .9 * w * math.sin(ph)
        if body: q = body.at(t); S.update(x=q['x'], y=S['y'] * (1 - q['k']) + q['y'], footN=q['footN'], footF=q['footF'], kneel=q['k'])
        if extra: extra(t, S)
        if speech: S['face'] = speak(S['face'], *speech.at(t))
        return S
    f.T = T; f.view = view; f.who = who; return f
flat = Track((0, 0))
def test_a():
    r = Reading(up=(1.3, 1.5), open_=(2.75, 1.25), turn_=(5.75, 3.7), close=(10.3, 1.15), down=(11.35, 1.35)); s = .05
    return compose('q', 14.0, Track((1.0, 0), (1.2, -.8), (2.7, 10.5), (6.1, 11), (7.6, 12.4), (8.8, 10.5), (10.4, 11), (12.5, 0), soft=s), Track((1.1, 0), (2.7, 6), (10.6, 6), (12.4, 0), soft=s), Track((1.1, 0), (2.7, 8), (10.6, 8), (12.4, 0), soft=s), Track((1.1, 0), (1.35, -.7), (2.6, 2.4), (10.4, 2.2), (12.3, 0), soft=s),
        dict(neutral=Track((1.2, 1), (2.3, 0), (10.9, 0), (12.0, 1), soft=s), read=Track((1.2, 0), (2.3, 1), (10.9, 1), (12.0, 0), soft=s)), Track((3.8, (0, 0)), (4.2, (-3, 0)), (5.0, (3.5, .5)), (5.3, (-3, 1.5)), (6.1, (3.2, 2)), (6.6, (-4, 1)), (7.8, (1, -1)), (8.6, (4, 0)), (9.0, (-3, 0)), (9.9, (3, .6)), (10.4, (0, 0)), soft=.03), blinks([.7, 2.05, 5.15, 8.75, 11.2, 13.2]), r)
def test_b():
    v = Track((1.3, 0), (2.7, 165), (4.6, 172), (6.4, 420), (8.0, 430), (10.6, 130), (12.0, 0), soft=.08); g = Gait(v, 13.6, 's'); s = .05
    f = compose('s', 13.6, Track((0, 0), (1.1, 0), (1.5, 2), (4.6, 1), (6.4, -2), (8.2, -2), (10.4, 1), (12.2, 0), soft=s), flat, flat, Track((.8, 0), (1.25, -1.5), (1.9, 1), (3, 0), (8.0, 0), (9.3, -7), (11.2, -3.5), (12.5, .8), (13.2, 0), soft=.07), dict(neutral=Track((4.8, 1), (6.2, 0), (9.5, 0), (11.5, 1)), strain=Track((4.8, 0), (6.2, 1), (9.5, 1), (11.5, 0))), Track((0, (0, 0))), blinks([.8, 3.1, 5.6, 9.2, 12.3]), _Carry(), g)
    f.gait = g; return f
class _Carry:
    def at(s, t): return dict(book=(112, -108), turn=0.0, phi=0.0, slide=0.0, pinch=0.0, leaf=0.0, roll=3.0)
def test_c():
    s = .06; r = Reading(start_open=True)
    return compose('q', 9.6, Track((.7, 0), (.95, -.8), (2.1, 11), (5.0, 12), (6.7, 13.2), (8.7, -4), soft=s), Track((.8, 0), (2.1, 6), (6.7, 6), (8.6, 0), soft=s), Track((.8, 0), (2.1, 8), (5, 9), (6.7, 10), (8.6, 0), soft=s), Track((.8, 0), (2.0, 2), (5, 3), (6.6, 4), (8.6, -1.5), soft=s),
        dict(neutral=Track((.8, 1), (1.8, 0), soft=s), read=Track((.8, 0), (1.8, 1), (3.9, 1), (6.1, 0), soft=s), readsad=Track((3.9, 0), (6.1, 1), (6.8, 1), (7.9, 0), soft=s), sad=Track((6.8, 0), (7.9, .55), (9, .5), soft=s), fear=Track((6.8, 0), (7.9, .45), (9, .5), soft=s)), Track((2.0, (0, 0)), (2.4, (-3, 0)), (3.2, (3.4, .5)), (3.5, (-3, 1.4)), (4.4, (2.6, 1.8)), (4.9, (-1, 2)), (6.6, (0, 2)), (7.6, (0, 0)), soft=.03), blinks([.5, 1.35, 4.6, 7.15, 9.0]), r,
        tear=Track((6.0, 0), (7.2, .45), (9.6, .95)), tremble=Track((4.6, 0), (6.2, 1), (7.4, .7), (9, .25)))
def test_d():
    T_ = 25.0; s = .06; r = Reading(up=(1.9, 1.55), open_=(3.4, 1.3), close=(14.6, 1.2), down=(15.75, 1.4)); g = Gait(Track((19.0, 0), (20.6, 150), (22, 165), (26, 165), soft=.08), T_, 'q', stop=False)
    f = compose('q', T_, Track((1.6, 0), (1.85, -.8), (3.4, 10.5), (9, 11.5), (11.2, 13), (13.2, -3), (14.3, -1.5), (15.0, 6), (16.2, 6), (17.6, -4), (19, -3), (20.5, 0), soft=s), Track((1.7, 0), (3.4, 6), (11.2, 6), (13.1, 0), (14.4, 0), (15.1, 3), (16.2, 3), (17.4, 0), soft=s), Track((1.7, 0), (3.4, 8), (9, 8), (11.2, 10), (13.1, 0), (14.4, 0), (15.1, 5), (16.2, 5), (17.4, 0), soft=s), Track((1.7, 0), (1.95, -.7), (3.3, 2.4), (9, 2.8), (11.2, 4), (13.1, -1.2), (15.2, 1.2), (17.3, -1), (18.6, -1), (18.95, -2.2), (19.8, 1), (21, 0), soft=s),
        dict(neutral=Track((1.8, 1), (2.9, 0), (16.2, 0), (18.2, .66), soft=s), read=Track((1.8, 0), (2.9, 1), (8, 1), (10.8, 0), soft=s), readsad=Track((8, 0), (10.8, 1), (11.4, 1), (12.6, 0), soft=s), sad=Track((11.4, 0), (12.6, .5), (14.6, .7), (15.8, .7), (17.6, 0), soft=s), fear=Track((11.4, 0), (12.6, .5), (14.4, .3), (15.6, .2), (16.8, 0), soft=s), hope=Track((16.6, 0), (18.4, .34), (20.5, .26), soft=s)),
        Track((4.4, (0, 0)), (4.8, (-3, 0)), (5.7, (3.4, .4)), (6.0, (-3, 1.2)), (6.9, (3.2, 1.6)), (7.2, (-3, 2.2)), (8.3, (2, 2.4)), (9.2, (-1, 2)), (11.0, (0, 2)), (12.4, (0, 0)), (14.4, (0, 0)), (15, (0, 3)), (16, (0, 3)), (17, (1, -1)), soft=.03), blinks([.9, 2.6, 6.0, 9.4, 12.0, 14.9, 17.1, 19.6, 22.4, 24.2]), r, g, tear=Track((10.6, 0), (11.8, .45), (14.5, .95), (17, .95), (18, 0)), tremble=Track((8.8, 0), (10.8, 1), (12.4, .7), (14.4, .15), (15, 0)))
    f.gait = g; return f

# ------------------------------------------------------------------ the remaining actions
def headpoint(v, S, x, y, F=Christian):
    """A place on the head (in the head drawing's own units), as an arm target. A hand sent here stays on the face as the head moves."""
    hd = turn(V(*F.NECK[v]), S['lean']) + V(S['hdx'], S['hdy']) + turn(V(x * .79, y * .85), S['tilt']); return turn(hd, -S['lean'])
def hand(S, w, k, **q):
    """Blend hand w of the State towards other numbers by k."""
    P = S[w]
    for n, b in q.items(): a = P[n]; P[n] = tuple(V(*a) + (V(*b) - V(*a)) * k) if isinstance(a, tuple) else a + (b - a) * k
def sobs(t, env, hz=1.35): e = float(env(t)); q = t * hz % 1; return e * (ease(q, 0, .3) if q < .3 else (1 - ease(q, .3, 1)))      # a quick catch of breath, then a slow release
def tearfall(t, times): return tuple((i, (t - a) / 1.5) for a, i in times if 0 < t - a < 1.5)
STOWED = (16, -90)                          # the book under the shoulder rope, flat against his side
def test_e():
    """Stows the book, kneels one knee at a time, prays and weeps, rises, takes the book out again."""
    T = 19.0; s = .05; K = Kneel((3.0, 2.5), (13.6, 2.4)); c = Track((.9, 0), (1.15, -.06), (2.2, 1), (16.6, 1), (17.9, 0), soft=.05); nf = Track((2.15, 0), (3.0, 1), (15.9, 1), (16.7, 0), soft=.04); pr = Track((5.3, 0), (6.6, 1), (12.4, 1), (13.7, 0), soft=.05); bal = Track((3.0, 0), (4.0, 1), (5.4, .4), (6, 0), (13.4, 0), (14.3, 1), (15.6, 0), soft=.05); sb = Track((8.0, 0), (8.8, 1), (10.4, 1), (11.6, 0))
    def extra(t, S):
        k = float(c(t)); S['stow'] = 1.0; bx, by = S['book']; S['book'] = (lerp(bx, STOWED[0], k), lerp(by, STOWED[1], k) + 13 * math.sin(math.pi * min(1, max(0, k)))); S['roll'] = lerp(S['roll'], -3, k); so = sobs(t, sb); p, b = float(pr(t)), float(bal(t)); S['lean'] += 2.6 * so; S['hdy'] += 2.5 * so; S['tilt'] += 1.2 * so
        hand(S, 'n', 1, free=float(nf(t)), wrist=(34, -64), ang=84.0, curl=.6); hand(S, 'n', b, wrist=(62, -96), ang=62.0, curl=.4); hand(S, 'f', b, wrist=(96, -92), ang=55.0, curl=.4)
        hand(S, 'n', p, wrist=(116, -204), ang=-60.0, curl=.04); hand(S, 'f', p, wrist=(126, -203), ang=-59.0, curl=.02); S['drops'] = tearfall(t, [(8.3, 0), (9.5, 0), (10.6, 0)])
    f = compose('s', T, Track((.8, 0), (2.0, 9), (2.8, 4), (4.0, 8), (5.6, 3), (7.0, 15), (11.4, 16), (12.5, -9), (13.4, -5), (14.6, 6), (16, 5), (17.2, 8), (18.3, 0), soft=s), Track((5.6, 0), (7, 3), (11.4, 3), (12.5, 0)), Track((5.6, 0), (7, 8), (11.4, 8), (12.5, 0), soft=s), Track((2.6, 0), (2.95, -1.5), (4.2, 9), (5.6, 3), (7, 9), (11.4, 10), (12.7, 1), (13.5, 2), (14.5, 12), (16.0, 0), soft=s),
        dict(neutral=Track((5.2, 1), (6.4, 0), (15.4, 0), (17, 1), soft=s), pray=Track((5.2, 0), (6.4, 1), (7.8, 1), (8.8, 0), (10.6, 0), (11.6, 1), (12.0, 1), (12.7, 0), soft=s), sob=Track((7.8, 0), (8.8, 1), (10.6, 1), (11.6, 0), soft=s), hope=Track((12.0, 0), (12.7, .5), (15.4, .45), (17, 0), soft=s), earnest=Track((12.0, 0), (12.7, .5), (15.4, .55), (17, 0), soft=s)), Track((.9, (0, 0)), (1.3, (-2, 3)), (2.4, (-2, 3)), (3, (0, 2)), (5, (0, 0)), (12.3, (0, 0)), (12.8, (1, -2)), (13.6, (0, 0)), soft=.03), blinks([.5, 2.7, 4.6, 13.3, 15.5, 17.4]), _Carry(), body=K, extra=extra)
    f.body = K; return f
def test_f():
    """Weeps with a hand to his eyes, then reaches out and pleads aloud."""
    T = 16.0; s = .05; up = Track((1.3, 0), (2.5, 1), (6.0, 1), (7.0, 0), soft=.05); nf = Track((1.1, 0), (2.0, 1), (6.4, 1), (7.4, 0), soft=.04); ff = Track((7.7, 0), (8.5, 1), (13.2, 1), (14.2, 0), soft=.04); pl = Track((7.9, 0), (8.1, -.05), (9.1, 1), (12.5, 1), (13.7, 0), soft=.05); sb = Track((2.4, 0), (3.1, 1), (5.2, 1), (6.4, 0)); ps = Track((9.6, 0), (10.0, 1), (10.5, .2), (11.0, .8), (11.8, 0), soft=.05)
    TX = 'What shall I do to be saved?'; ph, end = line(TX, 118, 32); sp = Speech((9.5, ph, end))
    def extra(t, S):
        so = sobs(t, sb); u, p, b = float(up(t)), float(pl(t)), float(ps(t)); S['lean'] += 2.2 * so - 1.0 * b; S['hdy'] += 3 * so; S['tilt'] += 1.5 * so - 1.5 * b
        q = headpoint('q', S, 58, -122); hand(S, 'n', 1, free=float(nf(t)), wrist=(10, -128), ang=60.0, curl=.5); hand(S, 'n', u, wrist=(q[0] - 7 - 14 * math.sin(math.pi * u), q[1] + 47), ang=-84.0, curl=.22)
        hand(S, 'f', 1, free=float(ff(t)), wrist=(150, -128), ang=40.0, curl=.5); hand(S, 'f', p, wrist=(206 + 7 * b, -196 - 9 * b), ang=-14.0 - 6 * b, curl=.06, spread=.75); S['drops'] = tearfall(t, [(2.7, 1), (3.6, 0), (4.7, 1), (5.6, 0), (7.3, 0), (9.0, 1), (11.9, 0)])
    f = compose('q', T, Track((.6, 0), (2.4, 12), (5.6, 12), (7.6, -1), (9.0, -8), (12, -8), (14.4, 3), soft=s), Track((.6, 0), (2.4, 6), (5.6, 6), (7.6, 0)), Track((.6, 0), (2.4, 9), (5.6, 9), (7.6, 0), soft=s), Track((.6, 0), (2.4, 6), (5.6, 6), (7.4, 0), (7.9, -2), (9.1, 4), (12.2, 3.5), (14.2, 1), soft=s),
        dict(sad=Track((.8, 1), (2.0, 0), (6.4, 0), (7.4, 1), (8.2, 1), (9.2, 0), (12.2, 0), (13.4, 1), soft=s), weep=Track((.8, 0), (2.0, .55), (3, 1), (5.2, 1), (6.4, .3), (7.2, 0), soft=s), sob=Track((.8, 0), (2.0, .45), (3, 0), (5.2, 0), (6.2, .7), (7.2, 0), soft=s), earnest=Track((8.2, 0), (9.2, .7), (12.2, .7), (13.4, 0), soft=s), fear=Track((8.2, 0), (9.2, .3), (12.2, .3), (13.4, 0), soft=s)), Track((0, (0, 1)), (7.4, (0, 1)), (8.6, (3, -1)), (12.4, (3, -1)), (13.6, (0, 1)), soft=.03), blinks([.5, 7.7, 9.25, 12.3, 14.6]), _HoldQ(), speech=sp, extra=extra)
    f.cues = [(9.5, TX, 118, 32)]; return f
class _HoldQ:
    def at(s, t): return dict(book=LOW, turn=0.0, phi=0.0, slide=0.0, pinch=0.0, leaf=0.0, roll=4.0)
def test_g():
    """Stows the book, stops his ears and runs, crying out."""
    T = 12.0; s = .05; g = Gait(Track((2.5, 0), (3.6, 165), (4.6, 200), (6.2, 400), (13, 410), soft=.08), T, 's', stop=False); c = Track((.9, 0), (1.15, -.06), (2.1, 1), soft=.05); nf = Track((2.05, 0), (2.8, 1), soft=.04); up = Track((2.6, 0), (2.8, -.03), (4.0, 1), soft=.05)
    L = [(5.2, 'Life!', 105, 34), (6.7, 'Life!', 100, 38), (8.2, 'Eternal life!', 108, 40)]; sp = Speech(*[(t0, *line(tx, w, p)) for t0, tx, w, p in L])
    def extra(t, S):
        k = float(c(t)); u = float(up(t)); S['stow'] = 1.0; q = g.at(t); w = q['w'] * k; bx, by = S['book']; S['book'] = (lerp(bx, STOWED[0], k), lerp(by, STOWED[1], k) + 13 * math.sin(math.pi * min(1, max(0, k)))); S['roll'] = lerp(S['roll'], -3 + 1.0 * w * math.sin(4 * math.pi * q['ph']), k)
        hand(S, 'n', 1, free=float(nf(t)), wrist=(34, -64), ang=84.0, curl=.6); e = headpoint('s', S, -30, -104); hand(S, 'n', u, wrist=(e[0] + 13 + 150 * u * (1 - u) * 1.6, e[1] + 34), ang=-104.0 + S['lean'] * .5, curl=.2); hand(S, 'f', u, wrist=(e[0] + 52 + 200 * u * (1 - u), e[1] + 40), ang=-104.0 + S['lean'] * .5, curl=.2)
    f = compose('s', T, Track((.8, 0), (1.8, 9), (2.6, 0), (4.0, 7), (6.2, 0), (12, -1), soft=s), Track((2.8, 0), (4, 4)), Track((2.8, 0), (4, 6)), Track((2.1, 0), (2.45, -2), (3.2, 2), (5, 1), soft=.07), dict(neutral=Track((1.2, 1), (2.2, 0)), fear=Track((1.2, 0), (2.2, 1), (3.6, .4), (5, .3), soft=s), strain=Track((2.4, 0), (3.8, .3), (5, .15), soft=s), earnest=Track((2.4, 0), (3.8, .5), (5, .7), soft=s)), Track((0, (0, 0)), (1.2, (-2, 2)), (2.0, (-2, 2)), (2.5, (1, 0)), soft=.03), blinks([.6, 2.35, 4.6, 7.6, 10.1]), _Carry(), g, speech=sp, extra=extra, tear=None)
    f.gait = g; f.cues = L; return f

# ------------------------------------------------------------------ Evangelist
import evangelist as Ev
def ebase(v='q'): return Ev.pose(v, **Ev._q, n=Ev._qn)
def eswing(S, g, k=1.0):
    """The free arm swings with his stride; the hand with the parchment keeps it close and only sways."""
    ph, w = 2 * math.pi * g['ph'], g['w'] * k; a = 82 - 13 * w * math.cos(ph - .25); q = V(*Ev.Evangelist.SH['q'][1]) + turn(V(math.cos(math.radians(a)), math.sin(math.radians(a))) * (217 - 5 * w), -S['lean']); hand(S, 'f', w, wrist=tuple(q), ang=a + 3 - 5 * w)
    x, y = Ev._q['scroll']['p']; x, y = x + 2.2 * w * math.sin(ph), y + 2.6 * w * math.cos(2 * ph); an = 112 + 1.8 * w * math.sin(ph); S['scroll'] = dict(kind='roll', p=(x, y), ang=an); S['n'].update(rope=(x, y), ropeang=an)
def test_h():
    """Evangelist walks in, stops, asks his question and points the way."""
    T = 17.0; s = .05; X0 = -1290.0; v = Track((-1, 215), (4.9, 215), (6.7, 0), soft=.08); g0 = Gait(lambda t: v(t), T, 'q', who=Ev.Evangelist, feet=(-30, 40), settle=True); d = X0 * 1.0; end = g0.at(T)['x']; off = -40 - end
    class G_:
        def at(s_, t): q = dict(g0.at(t)); q['x'] += off; q['footN'] = (q['footN'][0] + off, *q['footN'][1:]); q['footF'] = (q['footF'][0] + off, *q['footF'][1:]); return q
    g = G_(); coat = Spring(lambda t: -.5 * accel(lambda q: g0.at(q)['x'])(t) - .55 * g0.at(t)['v'], T, 1.25, .5); nod = Track((8.1, 0), (8.35, 1), (8.8, .3), (9.2, .7), (9.7, 0), soft=.05)
    pt = Track((10.2, 0), (10.5, -.05), (11.6, 1), (15.0, 1), (16.4, 0), soft=.05); L = [(8.1, 'Wherefore dost thou cry?', 122, 22), (11.7, 'Do you see yonder shining light?', 122, 24)]; sp = Speech(*[(a, *line(tx, w, p)) for a, tx, w, p in L])
    def extra(t, S):
        q = g.at(t); eswing(S, q); S['coat'] = float(coat(t)) * 3.0; S['hem'] *= .45; S['load'] *= .8; n, p = float(nod(t)), float(pt(t)); S['tilt'] += 2.2 * n; S['hdy'] += 2 * n
        arc = math.sin(math.pi * min(1, max(0, p))); hand(S, 'f', p, wrist=(268, -286), ang=-14.0, curl=0.0, point=1.0); W_ = S['f']['wrist']; S['f']['wrist'] = (W_[0] + 34 * arc, W_[1] + 10 * arc)
    f = compose('q', T, Track((6.2, 0), (7.6, 6), (10.0, 5), (11.4, -5), (15.0, -5), (16.4, 3), soft=s), Track((6.2, 0), (7.6, 4), (10, 4), (11.4, 0)), Track((6.2, 0), (7.6, 5), (10, 5), (11.4, 0)), Track((5.6, 0), (6.6, -2.2), (7.7, 4), (10.1, 4), (10.5, 2.6), (11.7, 5), (15, 4.5), (16.4, 2), soft=.06),
        dict(kind=Track((5.0, .5), (7.2, 1), (10.2, 1), (11.2, .25), (15.2, .25), (16.2, 1), soft=s), urgent=Track((5.0, 0), (7.2, 0), (10.2, 0), (11.2, .35), (15.2, .35), (16.2, 0), soft=s), glad=Track((10.2, 0), (11.2, .4), (15.2, .4), (16.2, 0), soft=s), grave=Track((5.0, .5), (7.2, 0), soft=s)), Track((6.4, (0, 0)), (7.4, (1, 3)), (10.3, (1, 3)), (11.0, (4, -2)), (15.2, (4, -2)), (16.2, (1, 2)), soft=.03), blinks([2.4, 5.4, 7.15, 9.95, 10.95, 13.9, 16.1]), gait=g, speech=sp, extra=extra, make=ebase, who=Ev.Evangelist)
    f.gait = g0; f.off = off; f.cam = lambda t: 30.0; f.cues = L; return f
TESTS = dict(a=test_a, b=test_b, c=test_c, d=test_d, e=test_e, f=test_f, g=test_g, h=test_h)

"""The four approval tests. Each is a function: time in, State out."""
from motion import *
breath = lambda t: math.sin(2 * math.pi * t / 3.9)
def compose(view, T, head, dx, dy, lean, faces, gaze, blink, reading=None, gait=None, tear=None, tremble=None):
    b0 = base(view); ln = lambda t: b0['lean'] + float(lean(t)) + .35 * breath(t) + ((gait.at(t)['w'] * 5 + gait.at(t)['run'] * 9 + .9 * gait.at(t)['w'] * math.sin(4 * math.pi * gait.at(t)['ph'] - .6)) if gait else 0)
    X = (lambda t: gait.at(t)['x']) if gait else (lambda t: 0.0); Y = (lambda t: gait.at(t)['y']) if gait else (lambda t: 0.0)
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
        return S
    f.T = T; f.view = view; return f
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
TESTS = dict(a=test_a, b=test_b, c=test_c, d=test_d)

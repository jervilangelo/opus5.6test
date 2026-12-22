"""Measures smoothness instead of trusting the eye alone. usage: python3 inspect_motion.py a b c d
Tracks hands, fingertips, elbows, book corners, feet and head in every frame at 24 fps and at 240 per second."""
import sys
from tests import *
def points(P, S):
    P.draw(S, True); i = P.info; b = i['book']; o = {}
    for n, h in (('hand near', i['hn']), ('hand far', i['hf'])): o[n] = h.palm; o[n + ' wrist'] = h.wrist; o[n + ' finger'] = h.digits[1][2]; o[n + ' thumb'] = h.digits[4][2]
    o['elbow near'], o['elbow far'] = i['en'], i['ef']
    if b: o['book A'] = b.at(b.outer(W + T / 2)[0], HB); o['book B'] = b.at(b.outer(-W - T / 2)[0], -HB); o['book spine'] = b.at((0, 0), HB)
    hip = i['hip']; o['head'] = hip + turn(P.NK, S['lean']) + turn(V(40, -130), S['tilt']) + V(S['hdx'], S['hdy']); o['load'] = hip + turn(turn(V(-150, -200) - V(-20, -240), S['load']) + V(-20, -240), S['lean']); o['foot N'], o['foot F'] = V(*S['footN'][:2]), V(*S['footF'][:2])
    return o, max(i['stretch']), max(f[1] for f in i['feet'])
def check(n):
    f = TESTS[n]() if isinstance(n, str) else n[1]; n = n if isinstance(n, str) else n[0]; P = Puppet(f.view, getattr(f, 'who', None)); N = int(f.T * 24); print('\nTest %s: %.1f s, %d frames' % (n.upper(), f.T, N)); hz = 240
    fine = [points(P, f(k / hz)) for k in range(int(f.T * hz))]; keys = fine[0][0].keys(); worst = []
    for k in keys:
        p = np.array([q[0][k] for q in fine]) - (np.array([[f(j / hz)['x'], 0] for j in range(len(fine))]) if hasattr(f, 'gait') else 0); v = np.hypot(*np.diff(p, axis=0).T) * hz; stp = np.hypot(*(p[10:] - p[:-10]).T)
        a = np.abs(np.diff(v)); local = np.array([np.median(v[max(0, i - 6):i + 7]) for i in range(len(v))]); jump = v - local; j = int(np.argmax(jump)); worst.append((float(jump[j] / hz), k, j / hz, float(stp.max())))
    worst.sort(reverse=True); print('  largest instantaneous jump beyond the surrounding motion:'); [print('    %-18s %.2f units at %.2f s   (fastest travel %.1f units per frame)' % (w[1], w[0], w[2], w[3])) for w in worst[:6]]
    print('  longest limb stretch: arms %.1f%%, legs %.1f%%' % (100 * (max(q[1] for q in fine) - 1), 100 * (max(q[2] for q in fine) - 1)))
    if hasattr(f, 'gait'):
        g = f.gait; mx = 0; under = 0
        for w in 'NF':
            o = g.foot[w]; st = o[:, 3] > 0; q = [turn(V(58, 34), a) + V(x, y) if a > 0 else turn(V(-28, 34), a) + V(x, y) for x, y, a, _ in o[::4]]; q = np.array(q); s4 = st[::4]
            c = np.array([V(x, y) + turn(V(58, 34), a) - turn(V(58, 34), 0) + V(58, 34) for x, y, a, _ in o[::4]]); A = o[::4, 2]
            for i in range(1, len(q)):
                if s4[i] and s4[i - 1] and (A[i] > 0) == (A[i - 1] > 0): mx = max(mx, abs(q[i][0] - q[i - 1][0]))
            under = max(under, max(max((turn(V(58, 34), a) + V(x, y))[1], (turn(V(-28, 34), a) + V(x, y))[1]) for x, y, a, _ in o[::4]))
        print('  planted foot slide: %.4f units   deepest point below ground: %.2f units   final speed %.2f' % (mx, under, g.v[-1])); 
for n in sys.argv[1:] or 'abcd':
    if n == 'i':
        import scene; check(('i, Christian', scene.christian())); check(('i, Evangelist', scene.evangelist()))
        q = np.array([[*scene.rod(k / 240)[0], scene.rod(k / 240)[1]] for k in range(int(scene.T_ * 240))]); v = np.abs(np.diff(q, axis=0)); print('  parchment: fastest %.1f units and %.1f degrees per frame; largest single irregularity %.2f' % (10 * v[:, :2].max(), 10 * v[:, 2].max(), np.abs(np.diff(v, axis=0)).max()))
    else: check(n)

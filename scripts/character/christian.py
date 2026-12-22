"""Christian, approved design (Concept A) extended for production.

concept_a.py is the approved drawing and is left untouched. This file adds what animation needs:
back views, a full expression set, mouth shapes and hands, all in the same pen and proportions.
"""
from concept_a import *

# name: (eyes, brows, mouth, tears, head tilt)
EXPR = dict(
    neutral=('open', 'neutral', 'rest', 0, 1), sad=('sad', 'sad', 'sad', 1, 7), hope=('hope', 'hope', 'smile', 0, -9),
    weep=('shut', 'sad', 'wail', 4, 9), fear=('wide', 'fear', 'waver', 0, -3), cry=('wide', 'sad', 'D', 1, -6),
    pray=('shut', 'calm', 'rest', 0, 13), earnest=('open', 'earnest', 'C', 0, -2), resolve=('open', 'firm', 'firm', 0, 0), read=('read', 'read', 'rest', 0, 12), strain=('strain', 'strain', 'strain', 0, 5))
LABELS = dict(neutral='Weary', sad='Distressed', hope='Hopeful', weep='Weeping', fear='Fearful', cry='Crying out', pray='Praying', earnest='Pleading', resolve='Resolved', read='Reading')
# inner lift, outer drop, height above the eye
BROW = dict(neutral=(-6, 3, -34), sad=(-17, 8, -36), hope=(-9, -1, -41), strain=(-10, 7, -32), read=(-7, 4, -32), fear=(-15, 2, -45), calm=(-5, 5, -30), earnest=(-13, 1, -39), firm=(3, -1, -30))
VISEMES = 'ABCDEFGHX'
HANDS = ('rest', 'hold', 'open', 'point', 'fist', 'flat')
MOUTH_IN, TONGUE, TEETH = '#5b2f29', '#b8705a', '#f8efd8'

class Christian(A):
    EYE = dict(f=[(-46, -126, 1), (46, -126, 1)], q=[(26, -127, 1), (100, -127, .86)], s=[(98, -130, .8)])
    MOUTH = dict(f=(0, -50, 1), q=(66, -50, .92), s=(118, -48, .62))
    NECK = dict(A.NECK, b=(0, -292), bq=(-8, -290)); SH = dict(A.SH, b=((-84, -258), (84, -258)), bq=((-74, -254), (88, -248)))

    # ---- face, one drawable piece at a time (the rig swaps these)
    def eye(s, v, i, k):
        a = s.a; x, y, z = s.EYE[v][i]
        if k == 'shut': a.ink([(x - 15 * z, y - 1), (x - 7 * z, y + 5), (x + 2, y + 7), (x + 15 * z, y)], 1.05); a.ink([(x - 11 * z, y + 21), (x, y + 24), (x + 11 * z, y + 21)], .45); return
        if k == 'read': y += 10; a.dot(x + 2, y + 4, 6 * z, 6); a.ink([(x - 15 * z, y - 2), (x, y - 5), (x + 15 * z, y)], 1.0)
        elif k == 'wide': a.dot(x, y, 7.4 * z, 11.5); a.ink([(x - 15 * z, y - 13), (x, y - 20), (x + 15 * z, y - 12)], .5)
        else:
            a.dot(x + (3 if k == 'hope' else 0), y - (3 if k == 'hope' else 0), 6.6 * z, dict(open=10, sad=8.5, hope=13, strain=8)[k])
            if k != 'hope': a.ink([(x - 14 * z, y - 9), (x, y - 13), (x + 14 * z, y - 8)], .55)
        if k != 'hope': a.ink([(x - 13 * z, y + 21), (x, y + 25), (x + 12 * z, y + 21)], .48)
    def brow(s, v, i, k):
        x, y, z = s.EYE[v][i]; sd = -1 if i == 0 else 1; bi, bo, by = BROW[k]
        s.a.ink([(x + 21 * sd * z, y + by + bo), (x, y + by - 3 + (bi + bo) / 3), (x - 20 * sd * z, y + by + bi)], 1.35, taper=14)
    def nose(s, v):
        a = s.a
        if v == 's': a.ink([(139, -95), (131, -92), (129, -101)], .6); return
        nx, ny = (0, -98) if v == 'f' else (74, -98); a.ink([(nx - 20, ny - 2), (nx - 18, ny + 7), (nx - 8, ny + 7), (nx, ny + 11), (nx + 9, ny + 7), (nx + 18, ny + 6), (nx + 20, ny - 3)], .8)
        if v == 'q': a.ink([(nx + 9, ny - 30), (nx + 12, ny - 20)], .5)
    def mouth(s, v, k):
        a = s.a; mx, my, mk = s.MOUTH[v]; L = lambda P: [(mx + p[0] * mk, my + p[1]) + tuple(p[2:]) for p in P]
        line = {'rest': [(-24, 3), (-6, 0), (22, 3)], 'X': [(-24, 3), (-6, 0), (22, 3)], 'A': [(-22, 2), (-6, 1), (8, 1), (21, 2)], 'sad': [(-26, 11), (-12, 0), (4, -3), (24, 9)], 'smile': [(-28, -7), (-8, 5), (12, 5), (31, -9)],
                'strain': [(-22, 5), (-8, -1), (6, 3), (22, 0)], 'waver': [(-27, 5), (-15, -2), (-4, 5), (8, -2), (18, 5), (27, 0)], 'firm': [(-25, 0), (0, 1), (25, -1)]}
        if k in line:
            a.ink(L(line[k]), 1.05)
            if k == 'sad': a.ink([(mx - 10, my + 17), (mx, my + 14), (mx + 9, my + 17)], .45)
            return
        O = dict(B=[(-22, 0), (0, -4), (22, 0), (13, 8), (0, 10), (-13, 8)], C=[(-20, -2), (0, -7), (20, -2), (15, 12), (0, 18), (-15, 12)], D=[(-22, -5), (0, -12), (22, -5), (19, 16), (0, 28), (-19, 16)],
                 E=[(-14, -2), (0, -8), (14, -2), (12, 11), (0, 17), (-12, 11)], F=[(-9, -1), (0, -6), (9, -1), (8, 8), (0, 12), (-8, 8)], G=[(-20, 0), (0, -4), (20, 0), (12, 7), (0, 8), (-12, 7)], H=[(-19, -3), (0, -8), (19, -3), (14, 12), (0, 17), (-14, 12)],
                 wail=[(-25, 10), (-14, -5), (0, -9), (14, -6), (25, 9), (12, 17), (-12, 18)])[k]
        P = L(O); i = a.uid(); d = path_d(resample(spline(P, True), 4)[:-1]); a.raw('<path d="%s" fill="%s"/><clipPath id="m%s"><path d="%s"/></clipPath><g clip-path="url(#m%s)">' % (d, MOUTH_IN, i, d, i))
        el = lambda x, y, rx, ry, c: a.raw('<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" fill="%s"/>' % (mx + x * mk, my + y, rx * mk, ry, c))
        if k in 'BGCD': el(0, {'B': -4, 'G': -3, 'C': -8, 'D': -13}[k], 18, {'B': 7, 'G': 6, 'C': 7, 'D': 8}[k], TEETH)
        if k in ('C', 'D', 'wail'): el(1, {'C': 19, 'D': 28, 'wail': 21}[k], 13, 9, TONGUE)
        if k == 'H': el(1, 4, 9, 10, TONGUE)
        a.raw('</g>'); a.ink(P, .8, closed=True)
        if k == 'G': a.ink(L([(-11, 12), (0, 14), (11, 12)]), .7)
    def tears(s, v, n):
        E = s.EYE[v]
        for i, (e, dx, dy) in enumerate([(0, -8, 26), (-1, 8, 27), (0, -13, 52), (-1, 12, 54)][:n]):
            x, y, z = E[e]; s.a.raw('<path d="M%.1f %.1fq-9 15 0 20q9 -5 0 -20z" fill="#cfe0dd" stroke="%s" stroke-width="2"/>' % (x + dx * z, y + dy, s.st.inkcol))
    def stubble(s, v):
        a = s.a; r = random.Random(77); mx, my, _ = s.MOUTH[v]; h = a.uid(); a.raw('<clipPath id="j%s"><path d="%s"/></clipPath><g clip-path="url(#j%s)">' % (h, path_d(resample(spline(shift(s.H, 0, 0, .95), True), 8)[:-1]), h))
        for i in range(26):
            t = (i + .5) / 26; x = {'f': -78 + 156 * t, 'q': -20 + 138 * t, 's': 54 + 74 * t}[v]; cx = {'f': 0, 'q': 48, 's': 100}[v]; y = -6 - ((x - cx) / 80) ** 2 * 26 + r.uniform(-13, 9)
            if v == 's': y = -8 + r.uniform(-14, 10)
            if abs(x - mx) < 34 and y < my + 14: y = my + 22 + r.uniform(0, 12)
            a.ink([(x, y), (x + 1.5, y + 3), (x + 2, y + 6)], .42, taper=3, wob=0)
        a.raw('</g>')
    def face(s, v, e):
        if e is None: return s.nose(v), s.stubble(v)          # rig: features are added as separate parts
        ey, br, mo, tr, _ = EXPR[e]; s.a.open('face')
        for i in range(len(s.EYE[v])): s.eye(v, i, ey); s.brow(v, i, br)
        s.nose(v); s.mouth(v, mo); s.stubble(v); s.tears(v, tr); s.a.close()

    # ---- hands, drawn along the forearm: +x to the fingertips, thumb on the -y side
    def hand(s, wr, el, kind, w):
        a, P = s.a, s.pal; d = math.degrees(math.atan2(wr[1] - el[1], wr[0] - el[0])); f = -1 if (s.v == 'f' and w == 'N') else 1
        m = lambda L: [(rot((x, y * f), d)[0] + wr[0], rot((x, y * f), d)[1] + wr[1]) for x, y in L]; sk = P['skin']; th = lambda L: a.shape(m(L), sk, ink=.7, off=(1, 1))
        if kind == 'open':
            a.shape(m([(-8, -16), (14, -21), (34, -32), (54, -37), (56, -27), (40, -17), (62, -17), (67, -8), (44, -3), (62, 5), (61, 14), (40, 11), (50, 23), (43, 29), (24, 22), (6, 20), (-8, 15)]), sk, ink=.9); th([(0, -12), (2, -34), (10, -48), (20, -44), (20, -26), (20, -12)]); a.ink(m([(18, -8), (24, 2), (20, 12)]), .4)
        elif kind == 'point':
            a.shape(m([(-8, -17), (16, -22), (36, -22), (66, -21), (72, -13), (64, -7), (45, -6), (46, 7), (38, 18), (14, 22), (-8, 16)]), sk, ink=.9); a.ink(m([(45, -6), (34, -5), (28, -7)]), .55); a.ink(m([(45, 6), (35, 7), (28, 5)]), .5); th([(6, -16), (18, -20), (31, -12), (29, -2), (16, -4)])
        elif kind == 'fist':
            a.shape(m([(-8, -17), (12, -24), (34, -21), (43, -6), (41, 11), (29, 22), (8, 22), (-8, 16)]), sk, ink=.9)
            for y in (-9, 1, 11): a.ink(m([(42, y), (33, y + 1), (27, y)]), .5)
            th([(4, -12), (14, -19), (28, -10), (26, 2), (12, 0)])
        elif kind == 'flat':
            a.shape(m([(-8, -14), (18, -16), (52, -14), (68, -3), (58, 8), (22, 14), (-8, 14)]), sk, ink=.9); a.ink(m([(60, -2), (44, -2), (32, -1)]), .45); th([(4, -12), (14, -26), (30, -28), (32, -19), (20, -10)])
        else: super().hand(wr, el, kind, w)

    # ---- seen from behind: the burden faces us and hides most of him
    def draw_back(s, art, v):
        s.a = art; s.v = v; s.p = {}; s.lean = 6 if v == 'bq' else 0; hip = s.hip = (0, -s.HIP); T = s.T = lambda q: (lambda r: (r[0] + hip[0], r[1] + hip[1]) + tuple(q[2:]))(rot(q, s.lean)); s.TT = lambda L: [T(q) for q in L]
        a, P = art, s.pal; art.open('christian'); q = v == 'bq'
        for n, hx, fx in (('leg-far', 40 if q else 48, 46 if q else 56), ('leg-near', -42 if q else -48, -52 if q else -56)):
            def leg():
                hp = (hx, hip[1] - 6); kn, an = ik(hp, (fx, -34), *s.LEG, .3 if hx > 0 else -.3); x, y = an[0], an[1] + 34; t = 20 if q else 0
                a.shape([(x - 30, y - 26), (x - 33, y - 6), (x - 4, y + 2), (x + 30 + t, y), (x + 34 + t, y - 12), (x + 24 + t * .5, y - 30), (x, y - 38)], P['shoe'], ink=.9); a.ink([(x - 32, y - 2), (x, y + 5), (x + 32 + t, y + 1)], 1.6); a.ink([(x - 12, y - 30), (x - 11, y - 12)], .55)
                a.limb([hp, kn, (an[0], an[1] + 6)], [48, 42, 36], P['trousers'], wavy=5); a.ink([(kn[0] - 14, kn[1] - 4), (kn[0], kn[1]), (kn[0] + 14, kn[1] - 5)], .5)
            s.group(n, leg)
        s.group('neck', lambda: s.neck(v))
        def torso():
            H = [(-34, -290, C), (-76, -276), (-104, -240), (-112, -150), (-122, -40), (-134, 40, C), (-90, 51), (-50, 40), (-8, 53), (34, 42), (80, 53), (134, 38, C), (122, -40), (112, -150), (104, -240), (76, -276), (34, -290, C), (0, -280)]
            a.shape(s.TT([(x * (.92 if q else 1),) + tuple(r) for x, *r in H]), P['tunic'], ink=1.1)
            for x in (-70, -20, 38, 88): a.ink(s.TT([(x, 42), (x + 3, 24), (x - 2, 4)]), .55)
        s.group('torso', torso)
        sn, sf = T(s.SH[v][0]), T(s.SH[v][1]); s.group('arm-near', lambda: s.arm(sn, T((-128, -52)), .6, 'N', 'rest'))
        s.group('arm-far', lambda: s.arm(sf, T((128 if not q else 146, -62)), -.6, 'F', 'rest'))
        hx, hy = T(s.NECK[v]); s.group('head', lambda: s.head_back(v), 'translate(%.1f %.1f) rotate(%s) scale(%s)' % (hx, hy + 9, 3 if q else 0, s.HS)); s.group('burden', lambda: s.burden_back(v)); art.close()
    def burden_back(s, v):
        a, P = s.a, s.pal; k, dx = (.9, -72) if v == 'bq' else (1, 0); m = lambda L: s.TT([(x * k + dx, y * 1.04 + 4) + tuple(r) for x, y, *r in L])
        a.shape(m([(-60, -352), (-6, -338), (60, -360), (134, -340), (186, -286), (198, -214), (232, -140), (216, -52), (150, -6), (64, -18), (-20, -2), (-128, -12), (-206, -54), (-232, -136), (-202, -210), (-196, -286), (-132, -340)]), P['burden'], ink=1.2)
        for L in ([(-168, -300), (-140, -266), (-138, -230)], [(-206, -92), (-168, -72), (-132, -80)], [(150, -300), (128, -262), (132, -226)], [(196, -84), (160, -62), (126, -72)], [(-40, -34), (-54, -72), (-42, -104)], [(88, -40), (74, -78), (88, -108)], [(-48, -334), (-40, -296), (-52, -264)]): a.ink(m(L), .65)
        s.rope(m([(-222, -166), (-110, -146), (20, -146), (128, -152), (222, -170)]), 7.5); s.rope(m([(22, -346), (12, -240), (16, -120), (4, -8)]), 7.5)
        x, y = m([(14, -147)])[0]; a.shape(ell(x, y, 17, 14, 8), P['rope'], ink=.8); a.ink([(x - 6, y + 12), (x - 18, y + 34), (x - 12, y + 52)], .9); a.ink([(x + 6, y + 12), (x + 10, y + 30), (x + 22, y + 44)], .9)
        s.patch(m([(-120, -122), (-58, -116), (-62, -60), (-116, -64)]), P['patch'])
    def head_back(s, v):
        a, P = s.a, s.pal; q = v == 'bq'
        def EAR(x, y, f): a.shape([(x - 4 * f, y - 26), (x - 24 * f, y - 20), (x - 28 * f, y + 4), (x - 12 * f, y + 24), (x + 6 * f, y + 18)], P['skin'], ink=.9)
        if not q: EAR(-146, -112, 1); EAR(146, -112, -1)
        H = [(0, -252), (82, -240), (136, -186), (150, -116), (130, -44), (76, 4), (0, 16), (-76, 4), (-130, -44), (-150, -116), (-136, -186), (-82, -240)]
        if q: H = [(x * .97, y) for x, y in H]
        a.shape(H, P['skin'], ink=1.1)
        hair = [(-148, -76, C), (-160, -150), (-144, -212), (-112, -250), (-92, -274, C), (-70, -268), (-44, -294, C), (-22, -276), (8, -290), (40, -278), (74, -290, C), (88, -264), (118, -250), (146, -210), (160, -150), (148, -76, C), (126, -40), (110, -22, C), (84, -26), (62, -2, C), (34, -16), (4, 4, C), (-28, -14), (-58, 0, C), (-82, -24), (-112, -20, C), (-128, -42)]
        if q: hair = [(-142, -76, C), (-154, -150), (-140, -212), (-110, -250), (-90, -274, C), (-66, -268), (-40, -294, C), (-14, -276), (18, -290), (46, -276), (78, -286, C), (92, -256), (124, -226), (142, -182, C), (122, -186), (104, -150), (98, -112, C), (84, -132), (56, -134), (44, -96), (56, -44, C), (34, -26), (18, 0, C), (-10, -16), (-38, 2, C), (-70, -20), (-100, -16, C), (-122, -42)]
        a.raw('<path d="%s" fill="%s"/>' % (path_d(resample(spline(hair, True), 6)[:-1]), P['hair'])); a.ink(hair, .8, closed=True, col=P['hair'])
        for x, y, d in ((-104, -226, -16), (-70, -246, -12), (-32, -256, -5), (8, -258, 3), (46, -254, 10), (84, -240, 16), (-86, -120, -8), (-34, -110, -4), (14, -112, 2), (-60, -64, -6), (-8, -58, 0)) + (() if q else ((66, -116, 6), (46, -62, 5))): a.ink([(x, y), (x + d * .4, y + 20), (x + d, y + 38)], .42, col='#8b7867', wob=.2)
        if q: EAR(74, -108, 1); a.ink([(130, -132), (126, -124), (127, -116)], .5)

    # ---- version 2: hands that really hold the book. The hand is drawn around the book, in the book's own space:
    #      palm and fingers behind it, thumb (or the far fingertips) over it, so grip and book can never drift apart.
    WRIST = dict(near=(-82, 8), far=(76, -8), front=(84, 8), openN=(-104, 2), openF=(104, -2))      # where each forearm must arrive
    BOOKS = dict(front=('closed:front', 2, -112, -4), threeq=('closed:both', 70, -106, 5), side=('closed:near', 122, -104, 3), read=('open', 108, -96, 2), carry=('closed:near', 122, -98, -2))
    def wrist_at(s, bk, which, lean):
        """Body-space wrist target for a forearm holding this book (the book keeps its own angle as he leans)."""
        k, x, y, deg = bk; r = rot(s.WRIST[which], deg - lean); return (r[0] + x, r[1] + y)
    def pose(s, name):
        p = dict(A.POSES[name]); bk = p['book'] = s.BOOKS[name]; w = lambda k, b: s.wrist_at(bk, k, p.get('lean', 0)) + (b,)
        if name == 'front': p.update(af=w('front', -1), handF='grip', hdy=9)
        elif name == 'threeq': p.update(an=w('near', 1), af=w('far', -1), handN='grip', handF='grip')
        elif name == 'read': p.update(an=w('openN', 1), af=w('openF', 1), handN='grip', handF='grip')
        elif name == 'side': p.update(an=w('near', 1), af=(46, -96, 1), handN='grip', handF='grip')
        else: p.update(an=w('near', 1), handN='grip')
        return p
    _hand = hand
    def hand(s, wr, el, kind, w):
        if kind != 'grip': s._hand(wr, el, kind, w)          # 'grip': the hand is part of the book drawing
    def book(s, kind, x, y, deg):
        kind, _, who = kind.partition(':'); a = s.a; sk = s.pal['skin']; ox, oy = s.T((x, y))
        m = lambda L, f=1: [(lambda r: (r[0] + ox, r[1] + oy) + tuple(q[2:]))(rot((q[0] * f,) + tuple(q[1:]), deg)) for q in L]
        def over(L, f=1, ink=.85):          # a digit lying on the book: outlined except where it joins the hand
            P = m(L, f); a.fill(spline(P, True), sk, off=(1, 1)); a.ink(P, ink, taper=12)
        if kind == 'closed':
            if who in ('near', 'both'): a.shape(m([(-90, -8), (-72, -21), (-46, -24), (-14, -16), (-10, 26), (-40, 38), (-70, 34), (-90, 22)]), sk, ink=.9)
            if who == 'front': a.shape(m([(-94, -8), (-76, -21), (-50, -24), (-14, -16), (-10, 26), (-44, 38), (-74, 34), (-94, 22)], -1), sk, ink=.9)
            if who in ('far', 'both'): a.shape(m([(92, -24), (74, -28), (48, -20), (20, 0), (26, 38), (56, 40), (80, 26), (96, 0)]), sk, ink=.9)
            A.book(s, 'closed', x, y, deg)
            if who in ('near', 'both'): over([(-62, 18), (-69, 2), (-62, -13), (-46, -22), (-29, -25), (-17, -19), (-17, -7), (-29, -2), (-40, 4), (-45, 16)])
            if who == 'front': over([(-66, 18), (-73, 2), (-66, -13), (-50, -22), (-33, -25), (-21, -19), (-21, -7), (-33, -2), (-44, 4), (-49, 16)], -1)
            if who in ('far', 'both'):
                for i, (y0, l) in enumerate(((-10, 25), (6, 21), (21, 24))): over([(62, y0 - 8), (44, y0 - 8), (l + 4, y0 - 7), (l, y0), (l + 4, y0 + 7), (44, y0 + 8), (60, y0 + 8)], ink=.75)
        else:
            palm = [(-112, -10), (-100, -17), (-78, -14), (-40, 10), (-28, 44), (-35, 63), (-54, 68), (-76, 61), (-98, 42), (-112, 16)]
            for f in (1, -1): a.shape(m([(q[0], q[1] - (4 if f < 0 else 0)) for q in palm], f), sk, ink=.9)
            A.book(s, 'open', x, y, deg)
            for f in (1, -1):
                a.ink(m([(-62, 58), (-60, 65), (-55, 70)], f), .5); a.ink(m([(-46, 60), (-44, 66), (-40, 69)], f), .5)
                over([(q[0], q[1] - (4 if f < 0 else 0)) for q in [(-92, 26), (-101, 12), (-95, -2), (-78, -10), (-60, -11), (-50, -4), (-54, 5), (-70, 9), (-82, 17)]], f)

    def forearm(s, el, wp):
        """Skin between cuff and a gripping hand: open at both ends, so the arm runs into the hand without a knob."""
        a = s.a; el = (el[0] + (wp[0] - el[0]) * .4, el[1] + (wp[1] - el[1]) * .4); A_, B_ = tube([el, wp], [19, 15]); a.fill(spline(A_ + B_[::-1] + [A_[0]]), s.pal['skin']); a.ink(A_, .85, taper=10); a.ink(B_, .85, taper=10)
    def arm(s, sh, wr, bend, w, hand):
        if hand != 'grip': return A.arm(s, sh, wr, bend, w, hand)
        el, wr = ik(sh, wr, *s.ARM, bend); s.forearm(el, wr); A.arm(s, sh, wr, bend, w, None)

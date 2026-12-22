"""Evangelist: an original design in Christian's pen, paper and proportions. PROPOSED, not approved.

Tall, upright and long-lined where Christian is round and bent; grey where Christian is black. A grown man of about sixty,
weathered and kind, dressed as a plain travelling preacher: long open coat, shirt, scarf, and a satchel for his
parchments. Deliberately no hood, rope belt or robe, which would make him a monk. He is another set of numbers and drawings for the same puppet, so he can move, hold and speak as Christian does."""
from puppet import *; from styles import Newspaper
C = 'c'; HEM = -112
class Evangelist(Christian):
    HIP = 348; ARM = (122, 114); LEN = (152, 152.5); LEGR = (42, 37, 33); SLEEVE = (29, 34, 35); HIPX = dict(q=30, s=10, f=34); HEAD = (.74, .84); BROWINK = (2.3, '#77716a'); TALL = 905
    NECK = dict(f=(0, -304), q=(12, -302), s=(20, -304)); SH = dict(f=((-76, -266), (76, -266)), q=((-60, -264), (62, -256)), s=((-6, -262), (16, -256)))
    EYE = dict(f=[(-44, -132, 1), (44, -132, 1)], q=[(28, -132, 1), (98, -132, .86)], s=[(94, -134, .8)]); MOUTH = dict(f=(0, -35, .95), q=(68, -35, .86), s=(122, -36, .5))
    PAL = dict(skin='#b9814f', hair='#a39c90', beard='#c9c0b0', tunic='#9a6a4a', lining='#7c553b', scarf='#7f8259', shirt='#ecdcb6', trousers='#7d705a', satchel='#6f4a34', page='#f8efd8', shoe='#5f4836')
    def __init__(s): super().__init__(); s.st = Newspaper(); s.st.pal = dict(s.PAL); s.pal = dict(s.PAL)
    # ---- fixed drawings
    def burden(s, v):                      # he carries no burden. Only his satchel hangs behind his hip.
        if v == 'f': return
        a = s.a; k = dict(q=-80, s=-62)[v]; m = lambda L: [(x + k,) + tuple(q) for x, *q in L]
        a.shape(m([(-44, -54, C), (34, -60, C), (40, 30, C), (0, 40), (-40, 32, C)]), s.pal['satchel'], ink=1.05); a.ink(m([(-45, -14), (-14, 2), (38, -16)]), .8); a.shape(m([(-10, -8, C), (4, -9, C), (5, 14, C), (-9, 14, C)]), s.pal['shirt'], ink=.6)
    def neck(s, v): x, y = s.NECK[v]; s.a.shape([(x - 24, y - 16), (x - 28, y + 26), (x, y + 44), (x + 28, y + 24), (x + 24, y - 16)], s.pal['skin'], ink=.8)
    def torso(s, v):
        a, P = s.a, s.pal
        T = dict(f=[(-34, -302, C), (-76, -288), (-98, -250), (-100, -160), (-94, -54, C), (0, -46), (94, -54, C), (100, -160), (98, -250), (76, -288), (34, -302, C), (0, -270)],
                 q=[(-24, -302, C), (-66, -286), (-88, -246), (-94, -160), (-90, -54, C), (0, -46), (88, -56, C), (94, -160), (90, -244), (70, -284), (42, -302, C), (16, -266)],
                 s=[(-8, -300, C), (-46, -276), (-66, -220), (-70, -140), (-68, -54, C), (6, -46), (74, -56, C), (78, -150), (64, -230), (50, -282), (38, -300, C), (18, -272)])[v]
        a.shape(T, P['tunic'], ink=1.1); n, w0, w1 = dict(f=(0, 24, 34), q=(24, 22, 31), s=(56, 10, 15))[v]
        a.shape([(n - w0, -296, C), (n - w0 - 3, -180), (n - w1, -50, C), (n + w1, -52, C), (n + w0 + 3, -180), (n + w0, -296, C)], P['shirt'], ink=.9)
        if v != 's':
            a.ink([(n, -262), (n + 2, -226), (n, -196)], .8); [a.ink([(n - 9, y), (n + 1, y + 6), (n + 10, y - 1)], .7) for y in (-232, -214)]
        a.shape([(n - w1, -76, C), (n + w1, -78, C), (n + w1 + 1, -58, C), (n - w1 - 1, -56, C)], P['satchel'], ink=.8)
        if v != 's': a.ink([(n - 8, -74), (n + 9, -75), (n + 9, -60), (n - 8, -59), (n - 8, -74)], .6, wob=.3)
        L = dict(f=[(66, -290), (10, -176), (-92, -72)], q=[(62, -284), (8, -178), (-88, -84)], s=[(30, -290), (6, -190), (-62, -92)])[v]; a.ink(L, 3.6, taper=0); a.ink(L, 2.2, taper=0, col=P['satchel'])
        n = dict(f=0, q=18, s=34)[v]; k = dict(f=1, q=1, s=.8)[v]; m = lambda L: [(n + x * k,) + tuple(q) for x, *q in L]
        a.shape(m([(14, -262, C), (44, -266, C), (58, -190), (50, -120, C), (34, -114), (20, -120, C), (26, -190)]), P['scarf'], ink=.95); [a.ink(m([(24 + i * 9, -120), (24 + i * 9, -108)]), .6) for i in range(3)]; a.ink(m([(36, -240), (42, -190), (38, -140)]), .45)
    def clipped(s, v): pass
    def cape(s, v):                        # a soft scarf round his neck, one end hanging
        a, P = s.a, s.pal; n = dict(f=0, q=18, s=34)[v]; k = dict(f=1, q=1, s=.8)[v]; m = lambda L: [(n + x * k,) + tuple(q) for x, *q in L]
        a.shape(m([(-52, -300), (-58, -272), (-34, -250), (4, -242), (40, -250), (54, -272), (48, -300), (0, -290)]), P['scarf'], ink=1.0); a.ink(m([(-46, -278), (-10, -262), (34, -268)]), .55); a.shape(m([(12, -270), (34, -274), (44, -258), (30, -244), (12, -250)]), P['scarf'], ink=.8)
    def head(s, v, e):
        a, P = s.a, s.pal
        def EAR(x, y, f=1): a.shape([(x - 4 * f, y - 28), (x - 24 * f, y - 22), (x - 28 * f, y + 4), (x - 14 * f, y + 30), (x + 6 * f, y + 22)], P['skin'], ink=.9); a.ink([(x - 6 * f, y - 10), (x - 16 * f, y - 4), (x - 10 * f, y + 10)], .5)
        if v == 'f': EAR(-134, -110); EAR(134, -110, -1)
        H = dict(f=[(0, -262), (78, -250), (126, -196), (138, -120), (122, -44), (70, 12), (0, 24), (-70, 12), (-122, -44), (-138, -120), (-126, -196), (-78, -250)],
                 q=[(14, -262), (84, -248), (126, -198), (131, -140), (138, -92), (120, -30), (72, 14), (14, 22), (-58, 2), (-112, -46), (-134, -116), (-120, -196), (-66, -248)],
                 s=[(0, -262), (72, -246), (114, -198), (124, -158), (124, -142), (138, -120), (154, -98), (143, -86), (132, -78), (139, -66), (134, -52), (136, -24), (104, 14), (34, 20), (-46, 0), (-94, -44), (-116, -112), (-106, -190), (-62, -246)])[v]
        s.H = H; a.shape(H, P['skin'], ink=1.1)
        B = dict(f=[(-134, -92, C), (-116, -66), (-84, -44), (-44, -60), (0, -68), (44, -60), (84, -44), (116, -66), (134, -92, C), (134, -36), (106, 14), (74, 32), (52, 46, C), (30, 40), (2, 52, C), (-26, 42), (-50, 46, C), (-76, 30), (-108, 12), (-134, -36)],
                 q=[(-84, -84, C), (-64, -64), (-40, -32), (0, -30), (30, -58), (68, -68), (104, -58), (124, -50), (138, -78, C), (142, -30), (126, 16), (104, 34), (82, 48, C), (60, 42), (34, 48, C), (4, 34), (-22, 30, C), (-52, 4), (-78, -34)],
                 s=[(-36, -84, C), (-12, -68), (14, -34), (56, -30), (86, -56), (118, -68), (140, -66, C), (149, -40), (149, -4), (134, 26), (112, 46, C), (92, 38), (66, 44, C), (36, 28), (10, 24, C), (-14, 0), (-30, -34)])[v]
        a.shape(B, P['beard'], ink=1.0)
        for L in dict(f=[(-98, -24), (-70, 2), (-38, 16), (36, 14), (70, 0), (98, -26), (0, 22)], q=[(-46, -20), (-18, 4), (16, 16), (52, 22), (88, 14), (116, -12)], s=[(-4, -22), (24, 2), (56, 14), (92, 16), (124, -4)])[v]: a.ink([L, (L[0] + 3, L[1] + 9), (L[0] + 8, L[1] + 17)], .5, wob=.3)
        M = dict(f=[(-58, -36), (-36, -60), (-8, -68), (0, -64), (8, -68), (36, -60), (58, -36), (28, -46), (0, -50), (-28, -46)], q=[(16, -36), (34, -60), (60, -69), (68, -65), (76, -69), (100, -60), (118, -38), (94, -46), (68, -50), (42, -46)], s=[(82, -38), (100, -62), (128, -74), (145, -68), (150, -56), (136, -50), (112, -48)])[v]
        a.shape(M, P['beard'], ink=.75)
        W_ = dict(f=[(-130, -78, C), (-160, -100), (-150, -138, C), (-168, -168), (-146, -210), (-120, -258), (-86, -276, C), (-52, -272), (-14, -300), (34, -298), (70, -280, C), (108, -262), (142, -212), (166, -170), (150, -138, C), (160, -100), (130, -78, C), (122, -128), (116, -168), (96, -200, C), (74, -220), (36, -224), (4, -238, C), (-30, -222), (-74, -222), (-96, -200, C), (-116, -168), (-122, -128)],
                  q=[(-84, -58, C), (-104, -34), (-132, -48, C), (-128, -76), (-160, -100), (-152, -140, C), (-164, -184), (-136, -232), (-104, -262, C), (-66, -272), (-24, -302), (30, -300), (68, -278, C), (92, -262), (102, -236), (92, -214, C), (70, -232), (40, -230), (22, -212, C), (4, -204), (-20, -184), (-28, -116, C), (-46, -138), (-84, -142), (-100, -106)],
                  s=[(-36, -54, C), (-56, -26), (-88, -34, C), (-88, -62), (-126, -84), (-122, -126, C), (-142, -170), (-118, -226), (-88, -258, C), (-52, -270), (-10, -300), (40, -296), (74, -272, C), (94, -252), (100, -226), (86, -206, C), (66, -224), (40, -222), (24, -200, C), (10, -168), (12, -112, C), (-6, -132), (-36, -146), (-56, -112)])[v]
        a.shape(W_, P['hair'], ink=1.0)
        for L in dict(f=[[(-96, -232), (-56, -262), (0, -272)], [(96, -232), (56, -262), (10, -272)], [(-134, -170), (-126, -204), (-106, -228)], [(134, -170), (126, -204), (106, -228)]], q=[[(66, -262), (6, -266), (-54, -244), (-92, -200)], [(30, -246), (-20, -236), (-60, -200), (-76, -160)], [(-128, -90), (-128, -140), (-112, -180)]],
                      s=[[(66, -258), (12, -264), (-44, -240), (-82, -194)], [(34, -242), (-10, -228), (-42, -190), (-54, -160)], [(-96, -62), (-108, -110), (-100, -156)]])[v]: a.ink(L, .5, wob=.4)
        if v != 'f': EAR(*dict(q=(-70, -106), s=(-26, -106))[v])
        # the lines of a life outdoors: brow, eye corners
        for L in dict(f=[[(-38, -196), (0, -201), (38, -196)], [(-26, -210), (0, -213), (26, -210)]], q=[[(30, -198), (66, -202), (98, -197)], [(44, -212), (68, -214), (88, -211)]], s=[[(78, -200), (98, -200), (110, -192)]])[v]: a.ink(L, .42)
        for x, y, z in s.EYE[v][:2 if v == 'f' else 1]: g = -1 if x < 0 or v != 'f' else 1; [a.ink([(x + 23 * g * z, y + d), (x + 33 * g * z, y + d * 1.9 - 1)], .42, taper=5) for d in (-3, 4, 10)]
        s.nose(v)
    def nose(s, v):
        a = s.a
        if v == 's': a.ink([(138, -92), (129, -88), (127, -98)], .6); return
        x, y = dict(f=(0, -94), q=(76, -94))[v]; a.ink([(x - 21, y - 4), (x - 20, y + 7), (x - 9, y + 7), (x, y + 13), (x + 10, y + 7), (x + 20, y + 6), (x + 21, y - 5)], .8)
        if v == 'q': a.ink([(x + 8, y - 36), (x + 14, y - 22)], .5)
    # ---- drawn for every frame
    def skirtback(s, p, S, hip, Tw):
        l, r, mid, w = s._hem(S, hip, p.v); A, B = Tw((-w, -60)), Tw((w, -62)); p.a.tag('coatb'); p.a.anchor = (tuple(hip), 0); p.a.shape([(*A, C), (l + 10, HEM - 6, C), ((l + r) / 2, HEM - 12), (r - 10, HEM - 8, C), (*B, C)], s.pal['lining'], ink=.9); p.a.anchor = None
    def _hem(s, S, hip, v):
        w = dict(f=92, q=88, s=68)[v]; fx = [S['footN'][0], S['footF'][0]]; mid = hip[0] + 4; return min(lerp(mid, min(fx), .6) - 66, mid - w - 20), max(lerp(mid, max(fx), .6) + 66, mid + w + 20), mid, w
    def skirt(s, p, S, hip, Tw):
        """The coat below the waist: two open fronts over the shirt. It hangs from him and spreads with his stride."""
        a = p.a; v = p.v; P = s.pal; n, w1 = dict(f=(0, 34), q=(24, 31), s=(56, 15))[v]; l, r, mid, w = s._hem(S, hip, v); y = HEM; c = lerp(l, r, dict(f=.5, q=.62, s=.8)[v]); g = dict(f=34, q=32, s=15)[v]
        A, B, c0, c1 = Tw((-w, -60)), Tw((w, -62)), Tw((n - w1, -58)), Tw((n + w1, -58)); a.anchor = (tuple(hip), 0)
        a.tag('shirt'); d0, d1 = lerp(c0, V(c - g, y), .42), lerp(c1, V(c + g, y), .42); a.shape([(*(c0 - V(6, 0)), C), (*(d0 - V(8, 0)), C), tuple((d0 + d1) / 2 + V(0, 7)), (*(d1 + V(8, 0)), C), (*(c1 + V(6, 0)), C)], P['shirt'], ink=.8)
        a.tag('coatf'); a.shape([(*c1, C), tuple(lerp(c1, V(c + g, y), .5)), (c + g + 5, y - 2, C), (lerp(c + g, r, .5), y + 6), (r, y - 4, C), tuple(lerp(B, V(r, y), .5) + V(3, 0)), (*B, C)], P['tunic'], ink=1.05)
        a.tag('coatn'); a.shape([(*A, C), tuple(lerp(A, V(l, y), .5) + V(-3, 0)), (l, y, C), (lerp(l, c - g, .3), y + 8), (lerp(l, c - g, .66), y + 1), (c - g - 5, y + 5, C), tuple(lerp(c0, V(c - g, y), .5)), (*c0, C)], P['tunic'], ink=1.05); a.anchor = None
        for i, (t, h) in enumerate(((.16, 90), (.34, 60), (.9, 84))): x = lerp(l, r, t); a.tag('fold%d' % i); a.ink([(x, y), (lerp(x, mid, .05), y - h * .5), (lerp(x, mid, .1), y - h)], .55)
        x = lerp(A[0], c0[0], .42); a.tag('pocket'); a.ink([(x - 22, A[1] + 62), (x + 2, A[1] + 65), (x + 24, A[1] + 60)], .8)
    def parchment(s, p, K, Tw):
        """kind 'roll': rolled in the hand. kind 'open': held out to be read."""
        a, P = p.a, s.pal; c = Tw(K['p']); m = lambda x, y: tuple(turn(V(x, y), K['ang']) + c)
        if K['kind'] == 'roll':
            a.anchor = (tuple(c), K['ang']); a.tag('roll'); a.shape([(*m(-78, -14), C), m(0, -15), (*m(76, -14), C), m(82, 0), (*m(76, 14), C), m(0, 15), (*m(-78, 14), C), m(-83, 0)], P['page'], ink=1.0, off=(2, 2)); a.anchor = None
            a.tag('re'); a.ink([m(76, -13), m(70, 0), m(76, 13)], .7); a.ink([m(75, -5), m(78, 0), m(75, 5), m(73, 1)], .55); a.ink([m(-70, 6), m(0, 5), m(66, 7)], .5)
            a.tag('tie'); a.ink([m(38, -15), m(41, 0), m(38, 15)], 2.6, taper=0); a.ink([m(38, -15), m(41, 0), m(38, 15)], 1.4, taper=0, col='#a8483a')
            return
        w, h = K.get('w', 104), K.get('h', 74); a.anchor = (tuple(c), K['ang']); a.tag('sheet'); a.shape([(*m(-w, -h), C), m(0, -h + 7), (*m(w, -h), C), m(w - 4, 0), (*m(w, h), C), m(0, h + 7), (*m(-w, h), C), m(-w + 4, 0)], P['page'], ink=1.0, off=(2, 2))
        for i, g in enumerate((-1, 1)): a.tag('curl%d' % i); y = g * h; a.shape([(*m(-w - 4, y - 9), C), m(0, y - 3), (*m(w + 4, y - 9), C), m(w + 8, y), (*m(w + 4, y + 9), C), m(0, y + 13), (*m(-w - 4, y + 9), C), m(-w - 8, y)], P['page'], ink=.95, off=(2, 2))
        a.anchor = None; k = K.get('size', 34)
        for i, t in enumerate(('FLY FROM', 'THE WRATH', 'TO COME')): x, y = m(0, -h + 46 + i * k * 1.02); a.raw('<text transform="translate(%.1f %.1f) rotate(%.1f)" font-family="Caveat Brush, cursive" font-size="%s" text-anchor="middle" fill="#2b2521">%s</text>' % (x, y, K['ang'], k, t))

def pose(v, **k):
    S = base(v, hasbook=False, face=FACES_['kind'], footN=({'q': -30, 's': -22, 'f': -42}[v], -34, 0.0), footF=({'q': 40, 's': 26, 'f': 42}[v], -34, 0.0), lean=dict(q=1, s=2, f=0)[v], tilt=dict(q=2, s=0, f=0)[v])
    S['n'].update(free=1.0, wrist=dict(q=(-84, -44), s=(-2, -40), f=(-112, -42))[v], ang=94.0 if v == 'f' else 88.0, curl=.5); S['f'].update(free=1.0, wrist=dict(q=(112, -46), s=(34, -42), f=(112, -42))[v], ang=86.0, curl=.5, bend=-1 if v != 's' else 1)
    for a, b in k.items(): S[a] = {**S[a], **b} if a in ('n', 'f') else b
    return S
def held(x, y, ang, near=True): return dict(scroll=dict(kind='roll', p=(x, y), ang=ang)), dict(strap=1.0, rope=(x, y), ropeang=ang if near else ang)
_q, _qn = held(48, -118, 112); _s, _sn = held(92, -126, 112); _f, _fn = held(34, -118, -66)
EPOSES = [('front', 'f', pose('f', **_f, f=_fn), 'Standing'), ('three-quarter', 'q', pose('q', **_q, n=_qn), 'Three-quarter'), ('side', 's', pose('s', **_s, n=_sn), 'Side profile'),
    ('pointing', 'q', pose('q', **_q, n=_qn, f=dict(wrist=(268, -286), ang=-14.0, point=1.0, curl=0.0), face=FACES_['urgent'], tilt=-3), 'Pointing the way'),
    ('parchment', 'q', pose('q', lean=4, tilt=7, hdy=4, scroll=dict(kind='open', p=(76, -92), ang=-2.0), n=dict(strap=1.0, rope=(-26, -86), ropeang=92.0), f=dict(strap=1.0, rope=(178, -94), ropeang=-92.0)), 'Showing the parchment')]
EFACES = [('compassionate', dict(kind=1), 0, 'Compassionate'), ('urgent', dict(urgent=1), -2, 'Urgent'), ('glad', dict(glad=1), -3, 'Glad'), ('grave', dict(grave=1), 5, 'Grave')]
_P = {}
def draw(S, v):
    if v not in _P: _P[v] = Puppet(v, Evangelist)
    return _P[v].svg(S)

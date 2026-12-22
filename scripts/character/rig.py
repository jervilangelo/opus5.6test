"""Builds Christian's animeStudio rigs from the approved drawing code. usage: python3 rig.py
Two rigs, three-quarter (q: acting, dialogue) and side (s: walking, running), each traced 3 times for line boil."""
import json, re, pathlib
from christian import *
ROOT = pathlib.Path(__file__).resolve().parents[2] / 'assets/characters/christian/approved/rig'
REST = dict(q=dict(lean=8, N=(-40, -62, 1), F=(84, -41, 1), feet=(-38, 52), hx=38, tilt=2, hd=(0, 3)), s=dict(lean=12, N=(28, -58, 1), F=(52, -60, 1), feet=(-22, 26), hx=14, tilt=-3, hd=(0, 0)))
THIGH, SHIN = 130, 128
ang = lambda a, b: math.degrees(math.atan2(b[1] - a[1], b[0] - a[0])); norm = lambda d: (d + 180) % 360 - 180

def build(v, boil):
    F = Christian(); R = REST[v]; F.v = v; F.p = {}; F.lean = R['lean']; hip = F.hip = (0, -F.HIP)
    T = F.T = lambda q: (lambda r: (r[0], r[1] - F.HIP) + tuple(q[2:]))(rot(q, R['lean'])); F.TT = lambda L: [T(q) for q in L]
    n = [0]
    def cap(fn, seed):
        n[0] += 1; a = Art(F.st, seed, 'r%d' % n[0]); a.boil = boil; F.a = a; fn(); return ''.join(a.out)
    bones, parts, art = [{'id': 'root'}, {'id': 'ground'}], [], {}
    P2 = lambda p: [round(p[0], 1), round(p[1], 1)]
    bone = lambda i, par, a, b=None, **k: bones.append({'id': i, 'parent': par, 'from': P2(a), **({'to': P2(b)} if b else {}), **k})
    def rigid(i, b, svg, **k): art[i] = svg; parts.append({'id': i, 'type': 'rigid', 'bone': b, 'art': i, **k})
    def switch(i, b, V, default, **k):
        for x, g in V.items(): art[i + '-' + x] = g or '<g/>'
        parts.append({'id': i, 'type': 'switch', 'bone': b, 'variants': {x: i + '-' + x for x in V}, 'default': default, **k})
    def skins(i, bs, svg, **k):
        """Turn a drawn limb into bendable shapes: its colour, then its ink."""
        for j, m in enumerate(re.finditer(r'<path d="([^"]+)" fill="([^"]+)"(?: transform="translate\((\S+) (\S+)\)")?( filter)?', svg)):
            d, c, dx, dy, f = m.groups(); c0 = [0]
            if dx:
                def mv(t): c0[0] += 1; return '%.1f' % (float(t.group()) + float(dx if c0[0] % 2 else dy))
                d = re.sub(r'-?\d+(?:\.\d+)?', mv, d)
            parts.append({'id': i + ('' if not j else '-ink'), 'type': 'skinned', 'path': d, 'bones': bs, 'falloff': 3, 'fill': c, **({'attrs': {'filter': 'url(#a-print)'}} if f else {}), **k})
    # ---- skeleton
    nk = T(F.NECK[v]); bone('hips', 'root', (0, -F.HIP), (0, -F.HIP - 40)); bone('spine', 'hips', (0, -F.HIP), nk)
    ld = T((-120, -190)); bone('load', 'spine', T((-20, -240)), ld, mass=3)
    hp = (nk[0] + R['hd'][0], nk[1] + R['hd'][1]); bone('head', 'spine', hp, (hp[0], hp[1] - 200)); HD = lambda x, y: (lambda r: (r[0] + hp[0], r[1] + hp[1]))(rot((x * .79, y * .85), R['tilt']))
    bone('gaze', 'head', HD(60, -127)); arm = {}
    for w in 'NF':
        sh = T(F.SH[v]['NF'.index(w)]); wr = R[w]; el, wp = ik(sh, T(wr[:2]), *F.ARM, wr[2]); u = ang(el, wp); tip = (wp[0] + 60 * math.cos(math.radians(u)), wp[1] + 60 * math.sin(math.radians(u)))
        bone('arm%s1' % w, 'spine', sh, el); bone('arm%s2' % w, 'arm%s1' % w, el, wp); bone('hand%s' % w, 'arm%s2' % w, wp, tip); arm[w] = (sh, el, wp)
    leg = {}
    for w, sg, fx in (('N', -1, R['feet'][0]), ('F', 1, R['feet'][1])):
        h = (sg * R['hx'], -F.HIP + 8); an = (fx, -34); kn, an = ik(h, an, THIGH, SHIN, -1); leg[w] = (h, kn, an)
        bone('leg%s1' % w, 'hips', h, kn); bone('leg%s2' % w, 'leg%s1' % w, kn, an); bone('foot%s' % w, 'leg%s2' % w, an, (an[0] + 60, an[1] + 26), inheritRotation=False)
    bk = T((74, -102)); bone('bookb', 'spine', bk)
    # ---- parts, back to front
    rigid('shadow', 'ground', '<ellipse cx="0" cy="2" rx="150" ry="13" fill="#6b5138" opacity=".2"/>')
    rigid('burden', 'load', cap(lambda: F.burden(v), 3))
    def arm_parts(w, sfx='', **k):
        sh, el, wp = arm[w]; mid = (el[0] + (wp[0] - el[0]) * .62, el[1] + (wp[1] - el[1]) * .62)
        switch('hand' + w + sfx, 'hand' + w, {**{h: cap(lambda: F.hand(wp, el, h, w), 5) for h in HANDS}, 'grip': ''}, 'rest', **k)
        switch('wrist' + w + sfx, 'arm%s2' % w, {'grip': cap(lambda: F.forearm(el, wp), 6), 'free': cap(lambda: F.a.limb([(el[0] + (wp[0] - el[0]) * .34, el[1] + (wp[1] - el[1]) * .34), wp], [20, 17], F.pal['skin'], cuff=False, w=.85), 6)}, 'free', **k)
        skins('sleeve' + w + sfx, ['arm%s1' % w, 'arm%s2' % w], cap(lambda: F.a.limb([sh, el, mid], [27, 34, 34], F.pal['tunic'], wavy=5), 7), **k)
    def leg_parts(w):
        h, kn, an = leg[w]; fx, fy = an[0], an[1] + 34; P = F.pal
        def shoe():
            a = F.a; ft = [(fx - 24, fy - 30), (fx - 34, fy - 10), (fx - 28, fy), (fx + 10, fy + 1), (fx + 54, fy), (fx + 72, fy - 10), (fx + 56, fy - 26), (fx + 22, fy - 36)]
            a.shape(ft, P['shoe'], ink=.9); a.ink([(x, y + 4) for x, y in ft[1:6]], 1.7); a.ink([(fx - 24, fy - 24), (fx + 24, fy - 20), (fx + 24, fy - 2)], .7)
        rigid('shoe' + w, 'foot' + w, cap(shoe, 8)); skins('trouser' + w, ['leg%s1' % w, 'leg%s2' % w], cap(lambda: F.a.limb([h, kn, (an[0], an[1] + 6)], [48, 42, 36], P['trousers'], wavy=5), 9))
    # clasping the book folds the far elbow the other way: a drawn arm takes over there, so its outline stays whole
    C = F.BOOKS['threeq' if v == 'q' else 'side']
    switch('farArm', 'spine', dict(bend='', held=cap(lambda: F.arm(arm['F'][0], T(F.wrist_at(C, 'far', R['lean'])), -1, 'F', 'grip'), 7)), 'bend')
    arm_parts('F', visibleWhen={'part': 'farArm', 'variant': 'bend'}); leg_parts('F'); leg_parts('N')
    rigid('neck', 'spine', cap(lambda: F.neck(v), 10)); rigid('torso', 'spine', cap(lambda: F.torso(v), 11)); rigid('ropes', 'spine', cap(lambda: F.clipped(v), 12))
    C, O = (F.BOOKS['threeq'], F.BOOKS['read']) if v == 'q' else (F.BOOKS['side'], ('open', 142, -100, 0)); W = lambda k: F.wrist_at(O if k[:4] == 'open' else C, k, R['lean'])
    def tucked(): A.book(F, 'closed', *((-46, -112, -10) if v == 'q' else (4, -108, -6))); F.clipped(v)      # rope passes over the book and holds it
    switch('book', 'bookb', dict(none='', **{k: cap(lambda: F.book('closed:' + k, *C[1:]), 13) for k in ('near', 'both', 'far')}, tucked=cap(tucked, 13), open=cap(lambda: F.book(*O), 13)), 'tucked')
    # the shoulder rope drawn taut into the far fist (side view), as in the approved walking pose
    e2, w2 = ik(arm['F'][0], T((82, -228)), *F.ARM, -1); u = math.radians(ang(e2, w2)); h2 = (w2[0] + 24 * math.cos(u), w2[1] + 24 * math.sin(u)); n0 = T((F.NECK[v][0] - 22, F.NECK[v][1] + 30))
    switch('haul', 'spine', dict(none='', on=cap(lambda: F.rope([n0, ((n0[0] + h2[0]) / 2 + 3, (n0[1] + h2[1]) / 2 - 3), h2], 7), 19)), 'none')
    switch('layer', 'root', dict(under='', over=''), 'under')
    switch('topF', 'handF', dict(none='', **{h: cap(lambda: F.hand(arm['F'][2], arm['F'][1], h, 'F'), 5) for h in ('fist', 'flat', 'hold')}), 'none')
    arm_parts('N', visibleWhen={'part': 'layer', 'variant': 'under'})
    wrap = lambda g: '<g transform="translate(%.1f %.1f) rotate(%s) scale(.79 .85)">%s</g>' % (*hp, R['tilt'], g)
    rigid('headshape', 'head', wrap(cap(lambda: F.head(v, None), 14))); I = range(len(F.EYE[v]))
    switch('eyes', 'gaze', {k: wrap(cap(lambda: [F.eye(v, i, k) for i in I], 15)) for k in ('open', 'sad', 'hope', 'wide', 'read', 'shut', 'strain')}, 'open')
    switch('brows', 'head', {k: wrap(cap(lambda: [F.brow(v, i, k) for i in I], 16)) for k in BROW}, 'neutral')
    switch('mouth', 'head', {k: wrap(cap(lambda: F.mouth(v, k), 17)) for k in list(VISEMES) + ['rest', 'sad', 'smile', 'strain', 'waver', 'firm', 'wail']}, 'rest')
    switch('tears', 'head', {str(k): wrap(cap(lambda: F.tears(v, k), 18)) if k else '' for k in (0, 1, 4)}, '0')
    arm_parts('N', '-over', visibleWhen={'part': 'layer', 'variant': 'over'})
    # ---- arm poses, solved here as rotations so the arms follow the body
    def pose(N, FF, hN='rest', hF='rest', book='none', over=False, top='none', wN=0, wF=0):
        o = {}
        for w, t, h, wr in (('N', N, hN, wN), ('F', FF, hF, wF)):
            sh, el, wp = arm[w]; e2, w2 = ik(sh, T(t[:2]), *F.ARM, t[2]); a1 = norm(ang(sh, e2) - ang(sh, el)); a2 = norm(norm(ang(e2, w2) - ang(el, wp)) - a1)
            o['bones.arm%s1.rotation' % w] = round(a1, 1); o['bones.arm%s2.rotation' % w] = round(a2, 1); o['parts.hand%s.variant' % w] = h; o['parts.wrist%s.variant' % w] = 'grip' if h == 'grip' else 'free'
            if wr: o['bones.hand%s.rotation' % w] = wr
        o.update({'parts.handN-over.variant': hN, 'parts.wristN-over.variant': 'grip' if hN == 'grip' else 'free', 'parts.book.variant': book, 'parts.layer.variant': 'over' if over else 'under', 'parts.topF.variant': top, 'parts.farArm.variant': 'held' if book in ('both', 'far') else 'bend'}); return o
    q = v == 'q'; haul = lambda o: {**o, 'parts.haul.variant': 'on'}
    N1, F1 = W('near') + (1,), W('far') + (-1,)
    # He never puts the book away: it is in his hands, or tucked under the shoulder rope when he needs both.
    ARMS = dict(rest=pose(R['N'], R['F'], book='tucked'), read=pose(W('openN') + (1,), W('openF') + (1,), 'grip', 'grip', 'open'),
        hold=pose(N1, F1, 'grip', 'grip', 'both') if q else pose(N1, (46, -96, 1), 'grip', 'grip', 'near'),
        strap=pose((46, -196, 1), F1, 'fist', 'grip', 'far') if q else haul(pose(N1, (82, -228, -1), 'grip', 'fist', 'near', top='fist')),
        pray=pose((74, -170, 1), (98, -172, 1), 'flat', 'flat', 'tucked', top='flat', over=True, wN=-52, wF=-52) if q else pose((84, -172, 1), (94, -174, 1), 'flat', 'flat', 'tucked', top='flat', over=True, wN=-50, wF=-50),
        weep=pose((58, -322, 1), F1, 'flat', 'grip', 'far', over=True) if q else pose((92, -318, 1), (112, -306, 1), 'flat', 'flat', 'tucked', over=True),
        ears=pose((-72, -366, -1), (118, -330, 1), 'hold', 'hold', 'tucked', over=True) if q else pose((-30, -366, -1), (58, -336, 1), 'hold', 'hold', 'tucked', over=True),
        plead=pose(N1, (206, -196, 1), 'grip', 'open', 'near', wF=-12), point=pose(N1, (252, -262, 1) if q else (212, -262, 1), 'grip', 'point', 'near'))
    EM = {k: {'parts.eyes.variant': e, 'parts.brows.variant': b, 'parts.mouth.variant': m, 'parts.tears.variant': str(t), 'bones.head.rotation': tl - (1 if k != 'read' else 0), **({'bones.head.y': 6} if k in ('read', 'pray', 'weep') else {})} for k, (e, b, m, t, tl) in EXPR.items()}
    kneel = {'bones.hips.y': 122, 'bones.footN.rotation': 158, 'bones.footF.rotation': 158, 'bones.spine.rotation': 5}
    for w, kx in (('N', -8), ('F', 26)): kneel['ik.leg%s.x' % w] = round(kx - 118 - leg[w][2][0], 1); kneel['ik.leg%s.y' % w] = 6
    BODY = dict(stand={}, kneel=kneel, bowed={'bones.spine.rotation': 7, 'bones.hips.y': 5}, tall={'bones.spine.rotation': -4})
    # ---- cycles
    def cycle(D, stance, reach, lift, tr, stride):
        K = 24
        def foot(p):
            p %= 1
            if p <= stance: return reach * (1 - 2 * p / stance), 0, max(0, (p / stance - .72) / .28) * 26 - (1 - min(1, p / stance / .16)) * 14
            t = (p - stance) / (1 - stance); e = t * t * (3 - 2 * t); return reach * (-1 + 2 * e), -lift * math.sin(math.pi * min(1, t * 1.08)) if t < .926 else 0, 26 * (1 - t) ** 1.2 * 1.6 - 14 * t
        def grounded(p):          # when the foot tips, lift the ankle so toe or heel rests on the ground, not under it
            x, y, a = foot(p); q = math.radians(a); dip = max(58 * math.sin(q) + 34 * math.cos(q), -30 * math.sin(q) + 34 * math.cos(q)) - 34; return x, y - max(0, dip), a
        o = {}
        for w, ph in (('N', 0), ('F', .5)):
            f = [grounded(i / K + ph) for i in range(K + 1)]
            for j, c in enumerate(('ik.leg%s.x' % w, 'ik.leg%s.y' % w, 'bones.foot%s.rotation' % w)): o[c] = [[round(i / K * D, 4), round(f[i][j] + (0 if j else -leg[w][2][0]), 1), 'linear'] for i in range(K + 1)]
        for c, fn in tr.items(): o[c] = [[round(i / K * D, 4), round(fn(i / K), 2), 'linear'] for i in range(K + 1)]
        return {'duration': D, 'loop': True, 'stride': stride, 'tracks': o}
    S = lambda x: math.sin(2 * math.pi * x)
    CL = dict(idle={'duration': 4, 'loop': True, 'tracks': {'bones.spine.rotation': [[0, 0], [2, 1.2], [4, 0]], 'bones.head.rotation': [[0, 0], [2.3, 1.6], [4, 0]], 'bones.load.rotation': [[0, 0], [2.2, -1], [4, 0]]}},
        walk=cycle(1.5, .62, 74, 24, {'bones.hips.y': lambda p: 16 + 5 * S(2 * p - .12), 'bones.spine.rotation': lambda p: 9 + 1.8 * S(2 * p - .05), 'bones.load.rotation': lambda p: -1.5 + 2.6 * S(2 * p - .22), 'bones.head.rotation': lambda p: 3 + 2.2 * S(2 * p - .3)}, 238.7),
        run=cycle(.6667, .4, 96, 84, {'bones.hips.y': lambda p: 4 + 15 * S(2 * p - .1), 'bones.spine.rotation': lambda p: 15 + 2.5 * S(2 * p), 'bones.load.rotation': lambda p: 1 + 6 * S(2 * p - .25), 'bones.head.rotation': lambda p: -6 + 3 * S(2 * p - .3)}, 480),
        tremble={'duration': .5, 'loop': True, 'tracks': {'bones.spine.x': [[0, 0, 'linear'], [.083, 2.2, 'linear'], [.167, -1.6, 'linear'], [.25, 1.8, 'linear'], [.333, -2.2, 'linear'], [.417, 1.2, 'linear'], [.5, 0, 'linear']]}},
        sob={'duration': 1.4, 'loop': True, 'tracks': {'bones.spine.rotation': [[0, 0], [.18, -2.4], [.36, 1], [.54, -1.6], [.9, 1.5], [1.4, 0]], 'bones.head.rotation': [[0, 0], [.2, -3], [.45, 2], [.62, -2], [1.4, 0]]}})
    return {'format': 'toon', 'version': 1, 'name': 'christian-' + v, 'meta': {'description': 'Christian, approved Concept A, %s view, facing right. Carries his burden always. Controls: emotion, arms, body, mouth.' % ('three-quarter' if q else 'side')},
        'palette': {}, 'defs': F.st.defs(), 'art': art, 'skeleton': bones, 'parts': parts,
        'anchors': {'head': {'bone': 'head', 'at': P2(HD(60, -127))}, 'hip': {'bone': 'hips', 'at': [0, -F.HIP]}, 'hand': {'bone': 'handN', 'at': P2(arm['N'][2])}, 'handB': {'bone': 'handF', 'at': P2(arm['F'][2])}},
        'ik': [{'id': 'leg' + w, 'bones': ['leg%s1' % w, 'leg%s2' % w], 'bend': 1} for w in 'NF'],
        'controls': {'mouth': {'type': 'viseme', 'part': 'mouth'}, 'emotion': {'type': 'pose', 'poses': EM}, 'arms': {'type': 'pose', 'poses': ARMS}, 'body': {'type': 'pose', 'poses': BODY}},
        'behaviors': [{'type': 'blink', 'id': 'blink', 'part': 'eyes', 'open': 'open', 'closed': 'shut', 'interval': [2.2, 4.8], 'duration': .17}, {'type': 'breathe', 'id': 'breathe', 'bone': 'spine', 'amount': .008, 'period': 3.8}], 'clips': CL}
if __name__ == '__main__':
    ROOT.mkdir(parents=True, exist_ok=True)
    for v in 'qs':
        for b in range(3): (ROOT / ('christian-%s-trace%d.toon.json' % (dict(q='three-quarter', s='side')[v], b + 1))).write_text(json.dumps(build(v, b), separators=(',', ':')))

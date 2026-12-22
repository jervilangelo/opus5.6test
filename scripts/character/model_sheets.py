"""Gate 2 model sheets for Christian: turnaround, expressions, mouths and hands. usage: python3 model_sheets.py"""
import pathlib, re
from christian import *; from build import svg, text, ground, FONT, ROOT
from styles import PAPER
from poses import STILLS, draw as still, Puppet, free, V
class Back(Christian):
    """Back views, with the same corrected hand as every other pose."""
    def arm(s, sh, wr, bend, w, hand):
        el, wr = ik(sh, wr, *s.ARM, bend); P = s.pup = getattr(s, 'pup', None) or Puppet('q'); P.a = s.a; e, q = V(*el), V(*wr); h = free(q, math.degrees(math.atan2(*(q - e)[::-1])), .6, 1); s.a.tag('bk' + w); body = P.palm('b' + w, h, e, e + (q - e) * .6); P.digits('e' + w, h, body, True); s.a.stable = False; A.arm(s, sh, tuple(wr), bend, w, None)
F = Back(); OUT = ROOT / 'approved' / 'model-sheets'; OUT.mkdir(parents=True, exist_ok=True)
title = lambda t, sub: text(90, 112, 'Christian', 78, 'Caveat Brush', 'start') + text(90, 158, t, 36, anchor='start', col='#7a5b41') + (text(90, 194, sub, 26, anchor='start', col='#7d6a58') if sub else '')
save = lambda n, w, h, b, t: (OUT / (n + '.svg')).write_text(svg(w, h, b, '<style>%s</style>' % FONT + F.st.defs(), F.st.paper, title=t))
def put(fn, x, y, k, px, seed=3): a = Art(F.st, seed, px); fn(a); return '<g transform="translate(%.1f %.1f) scale(%.4f)">%s</g>' % (x, y, k, ''.join(a.out))
def turnaround():
    b = title('Turnaround', 'Same height and proportions in every view'); k = 700 / F.TALL
    for y in (1000, 1000 - 292 * k, 1000 - 584 * k, 1000 - F.TALL * k): b += '<path d="M120 %.0fH2480" stroke="#b79f78" stroke-width="1.5" stroke-dasharray="3 9" opacity=".6"/>' % y
    V = [('front', 'Front'), ('threeq', 'Three-quarter'), ('side', 'Side'), ('bq', 'Three-quarter back'), ('b', 'Back')]
    for i, (v, t) in enumerate(V):
        x = 350 + i * 480; b += ground(x, 1002, 140) + (put(lambda a: F.draw_back(a, v), x, 1000, k, 't%d' % i) if v in ('b', 'bq') else '<g transform="translate(%s 1000) scale(%.4f)">%s</g>' % (x, k, re.sub(r'(id="|url\(#)(?=[ukcjmt])', r'\g<1>t%d' % i, still(STILLS[v], dict(front='f', threeq='q', side='s')[v])))) + text(x, 1062, t, 28)
    save('christian-turnaround', 2600, 1140, b, 'Christian turnaround')
def headonly(a, e, v='q'):
    F.a = a; F.v = v; F.lean = 0; F.hip = (0, 0); F.T = lambda q: tuple(q); F.TT = lambda L: [tuple(q) for q in L]; F.head(v, e)
def expressions():
    b = title('Expressions', None)
    for i, (e, t) in enumerate(LABELS.items()):
        x, y = 300 + (i % 5) * 500, 620 + (i // 5) * 530
        b += '<g transform="rotate(%s %s %s)">%s</g>' % (EXPR[e][4], x, y, put(lambda a: headonly(a, e), x, y, 1.12, 'e%d' % i, 5).replace('scale(1.1200)', 'scale(1.02 1.1)', 1)) + text(x, y + 84, t, 30)
    save('christian-expressions', 2600, 1270, b, 'Christian expressions')
def mouths():
    b = title('Mouth shapes', None); names = dict(A='m, b, p', B='s, t, ee', C='eh, a', D='ah', E='oh', F='oo, w', G='f, v', H='l', X='at rest')
    for i, v in enumerate(VISEMES):
        x, y = 200 + i * 275, 420; mx, my, _ = F.MOUTH['q']; i2 = 'mc%d' % i
        def m(a): F.a = a; F.H = None; headonly(a, None); F.mouth('q', v)
        b += '<clipPath id="%s"><circle cx="%s" cy="%s" r="112"/></clipPath><g clip-path="url(#%s)">%s</g>' % (i2, x, y, i2, put(m, x - (mx - 6) * 1.7, y - (my - 6) * 1.7, 1.7, 'm%d' % i, 5)) + ''.join((lambda a: (a.ink(ell(x, y, 112, 111, 14), .9, closed=True), a.out)[1])(Art(F.st, 20 + i, 'mo%d' % i))) + text(x, y + 158, v, 40, 'Caveat Brush') + text(x, y + 190, names[v], 25, col='#7d6a58')
    save('christian-mouths', 2600, 660, b, 'Christian mouth shapes')
if __name__ == '__main__': turnaround(); expressions(); mouths()

"""Builds every Phase One asset. usage: python3 build.py [draft]"""
import sys, os, importlib
from inkpen import *; from styles import PAPER
def figs(): 
    r = {}
    for k in 'abc':
        try: r[k] = getattr(importlib.import_module('concept_' + k), {'a':'A','b':'B','c':'CC'}[k])()
        except ModuleNotFoundError: pass
    return r
def svg(w, h, body, defs, bg=None, vb=None, title=''):
    v = vb or (0, 0, w, h); b = '<rect x="%s" y="%s" width="%s" height="%s" fill="%s" filter="url(#paper)"/>' % (*v, bg) if bg else ''
    return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d"><title>%s</title><defs>%s%s</defs>%s%s</svg>' % (w, h, w, h, title, PAPER if bg else '', defs, b, body)
def fig(F, pose, x, y, s=1, seed=3, px='', expr=None):
    a = Art(F.st, seed, px); F.draw(a, pose, expr); return '<g transform="translate(%s %s) scale(%s)">%s</g>' % (x, y, s, ''.join(a.out))
def bust(F, e, x, y, s=1, seed=5, px=''):
    a = Art(F.st, seed, px); F.bust(a, e); return '<g transform="translate(%s %s) scale(%s)">%s</g>' % (x, y, s, ''.join(a.out))
if __name__ == '__main__' and 'draft' in sys.argv:
    for k, F in figs().items():
        if len(sys.argv) > 2 and k not in sys.argv[2]: continue
        H = getattr(F, 'TALL', 830); sc = 640 / H; b = ''; bs = 440 / (F.BTOP - 90)
        for i, p in enumerate(('front', 'threeq', 'side', 'read', 'carry')): b += fig(F, p, 230 + i * 400, 740, sc, px='%s-%s-' % (k, p))
        for i, e in enumerate(('neutral', 'sad', 'hope')):
            x = 330 + i * 660; b += '<clipPath id="bc%d"><rect x="%d" y="790" width="620" height="460"/></clipPath><g clip-path="url(#bc%d)">%s</g>' % (i, x - 310, i, bust(F, e, x, 790 + 460 + (F.HIP + 90) * bs, bs, px='%s-%s-' % (k, e)))
        open('/tmp/draft_%s.svg' % k, 'w').write(svg(2020, 1270, b, F.st.defs(), F.st.paper))

# ---------------------------------------------------------------- final assets
import base64, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[2] / 'assets/characters/christian'
FONT = ''.join("@font-face{font-family:'%s';src:url(data:font/woff2;base64,%s) format('woff2')}" % (n, base64.b64encode((pathlib.Path(__file__).parent / 'fonts' / f).read_bytes()).decode()) for n, f in (('Patrick Hand', 'patrick-hand-latin-400-normal.woff2'), ('Caveat Brush', 'caveat-brush-latin-400-normal.woff2')))
NAMES = dict(a='Classic Newspaper Cartoon', b='Hand-Drawn Storybook', c='Vintage Television Cartoon')
POSES = [('front', 'standing', 'Standing'), ('threeq', 'three-quarter', 'Three-quarter'), ('side', 'profile', 'Side profile'), ('read', 'reading', 'Reading the book'), ('carry', 'burden', 'Bearing the burden')]
FACES = [('neutral', 'neutral', 'Neutral: weary'), ('sad', 'distressed', 'Distressed'), ('hope', 'hopeful', 'Hopeful')]
LABEL = dict(skin='Skin', hair='Hair', tunic='Tunic', trousers='Trousers', burden='Burden', rope='Rope', book='Book', page='Pages', shoe='Footwear', patch='Patch / cloth', patch2='Sash / patch')
def text(x, y, t, size=26, font='Patrick Hand', anchor='middle', col='#4a3b2f'): return '<text x="%s" y="%s" font-family="%s, cursive" font-size="%s" text-anchor="%s" fill="%s">%s</text>' % (x, y, font, size, anchor, col, t)
def bustbox(F, k, e, x, y, w, h, tag):
    bs = (h - 12) / (F.BTOP - 90); return '<clipPath id="%s"><rect x="%s" y="%s" width="%s" height="%s"/></clipPath><g clip-path="url(#%s)">%s</g>' % (tag, x, y, w, h, tag, bust(F, e, x + w * .56, y + h + (F.HIP + 90) * bs, bs, px=tag + '-'))
def ground(x, y, w): return '<ellipse cx="%s" cy="%s" rx="%s" ry="9" fill="#6b5138" opacity=".16"/>' % (x, y, w)
def swatches(F, x, y, dx=104, r=34):
    o = ''
    for i, (n, c) in enumerate(list(F.pal.items()) + [('ink', F.st.inkcol)]):
        a = Art(F.st, 40 + i, 'sw%s%d' % (F.st.key, i)); a.shape(ell(x + i * dx, y, r, r * .92, 9), c, ink=.7, **({'shade': None} if F.st.key == 'c' else {}))
        o += ''.join(a.out) + text(x + i * dx, y + r + 27, LABEL.get(n, 'Ink'), 19) + text(x + i * dx, y + r + 48, c.upper(), 17, col='#7d6a58')
    return o
OUT = []
def save(p, s): p.parent.mkdir(parents=True, exist_ok=True); p.write_text(s); return p
def main():
    F = figs()
    for k, f in F.items():
        d = ROOT / 'concepts' / ('concept-' + k); sc = 1000 / f.TALL
        for p, n, _ in POSES:
            s = svg(1100, 1200, ground(570, 1120, 210) + fig(f, p, 570, 1120, sc, px='x'), f.st.defs(), title='Christian, concept %s, %s' % (k.upper(), n)); OUT.append((save(d / ('christian-%s-%s.svg' % (k, n)), s), ROOT / 'previews' / ('christian-%s-%s.png' % (k, n)), f.st.paper))
        for e, n, _ in FACES:
            s = svg(1000, 900, bustbox(f, k, e, 0, 0, 1000, 900, 'b'), f.st.defs(), title='Christian, concept %s, %s' % (k.upper(), n)); OUT.append((save(d / ('christian-%s-expression-%s.svg' % (k, n)), s), ROOT / 'previews' / ('christian-%s-expression-%s.png' % (k, n)), f.st.paper))
        # concept sheet
        W, H = 2600, 1750; b = text(90, 112, 'Christian', 78, 'Caveat Brush', 'start') + text(90, 158, 'Concept %s: %s' % (k.upper(), NAMES[k]), 36, anchor='start', col='#7a5b41')
        for i, (p, n, t) in enumerate(POSES): x = 330 + i * 490; b += ground(x, 930, 135) + fig(f, p, x, 930, 690 / f.TALL, px='s%d' % i) + text(x, 988, t, 28)
        for i, (e, n, t) in enumerate(FACES): x = 150 + i * 800; b += bustbox(f, k, e, x, 1040, 700, 440, 'f%d' % i) + text(x + 325, 1520, t, 28)
        n = len(f.pal) + 1; b += swatches(f, 1300 - (n - 1) * 95, 1610, 190, 32); b = b
        OUT.append((save(d / ('christian-%s-concept-sheet.svg' % k), svg(W, H, b, '<style>%s</style>' % FONT + f.st.defs(), f.st.paper, title='Christian concept sheet ' + k.upper())), ROOT / 'previews' / ('christian-%s-concept-sheet.png' % k), None))
        from scenery import SCENES
        out, (x, y, s2), pose = SCENES[k](f); s2 = s2 * 880 / f.TALL
        b = ''.join(out) + '<ellipse cx="%s" cy="%s" rx="150" ry="14" fill="#4b3a22" opacity=".28"/>' % (x - 20, y - 2) + fig(f, pose, x, y, s2, px='ch')
        OUT.append((save(ROOT / 'test-scenes' / ('the-jail-opening-%s.svg' % k), svg(1920, 1080, b, f.st.defs(), f.st.paper, title='The Jail, opening image, concept ' + k.upper())), ROOT / 'test-scenes' / ('the-jail-opening-%s.png' % k), None))
    # comparison: same paper, same height, same order
    W, H = 3480, 2330; b = text(90, 104, 'Christian: three concepts side by side', 66, 'Caveat Brush', 'start') + text(90, 146, 'Same height, same poses, same paper', 30, anchor='start', col='#7a5b41')
    for i, t in enumerate([p[2] for p in POSES] + [q[2] for q in FACES]): b += text(500 + i * 378 if i < 5 else 2510 + (i - 5) * 385, 206, t, 27)
    for r, (k, f) in enumerate(F.items()):
        y = 780 + r * 590; b += text(50, y - 300, k.upper(), 110, 'Caveat Brush', 'start') + ''.join(text(50, y - 256 + j * 30, w, 25, anchor='start', col='#7a5b41') for j, w in enumerate(NAMES[k].split()))
        for i, (p, _, _) in enumerate(POSES): x = 500 + i * 378; b += ground(x, y, 95) + fig(f, p, x, y, 505 / f.TALL, px='c%s%d' % (k, i))
        for i, (e, _, _) in enumerate(FACES): b += bustbox(f, k, e, 2300 + i * 385, y - 330, 375, 330, 'g%s%d' % (k, i))
    y = 2270; b += text(50, y - 60, 'Silhouette', 30, anchor='start') + text(50, y - 28, 'and small size', 25, anchor='start', col='#7a5b41')
    sil = '<filter id="sil" color-interpolation-filters="sRGB" x="-5%" y="-5%" width="110%" height="110%"><feColorMatrix type="matrix" values="0 0 0 0 .2 0 0 0 0 .16 0 0 0 0 .13 0 0 0 1 0"/></filter>'
    for r, (k, f) in enumerate(F.items()):
        for i, p in enumerate(('front', 'side', 'carry')): b += '<g filter="url(#sil)">%s</g>' % fig(f, p, 420 + r * 960 + i * 215, y, 250 / f.TALL, px='l%s%d' % (k, i))
        b += fig(f, 'threeq', 420 + r * 960 + 660, y, 120 / f.TALL, px='m%s' % k) + text(420 + r * 960 + 740, y - 20, k.upper(), 44, 'Caveat Brush')
    OUT.append((save(ROOT / 'comparison/christian-concepts-comparison.svg', svg(W, H, b, '<style>%s</style>' % FONT + sil + ''.join(f.st.defs() for f in F.values()), '#f3e8d0', title='Christian concepts compared')), ROOT / 'comparison/christian-concepts-comparison.png', None))
    # manifest for the renderer: paper-backed copies are temporary, sources stay transparent
    tmp = pathlib.Path('/tmp/christian-build'); tmp.mkdir(exist_ok=True); lines = []
    for src, png, paper in OUT:
        png.parent.mkdir(parents=True, exist_ok=True); s = src
        if paper:
            t = src.read_text(); w, h = t.split('viewBox="0 0 ')[1].split('"')[0].split(); s = tmp / src.name
            s.write_text(t.replace('<defs>', '<defs>' + PAPER, 1).replace('</defs>', '</defs><rect width="%s" height="%s" fill="%s" filter="url(#paper)"/>' % (w, h, paper), 1))
        lines += [str(s), str(png)]
    (tmp / 'list.txt').write_text('\n'.join(lines))
if __name__ == '__main__' and 'draft' not in sys.argv: main()

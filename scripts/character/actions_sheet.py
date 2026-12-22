"""Christian's remaining actions on one sheet, taken straight from the tests. usage: python3 actions_sheet.py, then render.mjs"""
from build import *; from tests import *; import poses
P_ = {}; N = [0]; b = text(90, 112, 'Christian', 78, 'Caveat Brush', 'start') + text(90, 158, 'Kneeling, weeping, pleading and stopping his ears', 36, anchor='start', col='#7a5b41')
for i, (n, t, l) in enumerate([('e', 3.9, 'Going down on one knee'), ('e', 7.6, 'Praying'), ('f', 3.0, 'Weeping'), ('f', 10.1, 'Pleading aloud'), ('g', 6.95, 'Fleeing, stopping his ears')]):
    f = TESTS[n](); P = P_.setdefault(f.view, Puppet(f.view)); S = f(t); g = P.svg(S); p = 'a%d' % i
    for c in 'ukcjmtbnrh': g = g.replace('id="%s' % c, 'id="%s%s' % (p, c)).replace('url(#%s' % c, 'url(#%s%s' % (p, c))
    x = 330 + i * 480; b += ground(x, 960, 135) + '<g transform="translate(%s 960) scale(.8) translate(%s 0)">%s</g>' % (x, -S['x'], g) + text(x, 1022, l, 28)
(ROOT / 'approved/model-sheets/christian-actions.svg').write_text(svg(2600, 1080, b, '<style>%s</style>' % FONT + Newspaper().defs(), '#f3e9d2', title='Christian, actions'))

"""The approved still poses and the five reusable hands, as States of the puppet."""
from puppet import *
def pose(v, **k):
    S = base(v)
    for a, b in k.items():
        if a in ('n', 'f'): S[a] = {**S[a], **b}
        else: S[a] = b
    return S
HIGH_ = dict(book=(100, -112), turn=1.0, phi=78.0, roll=0.0)
ROPE = dict(free=1.0, strap=1.0, rope=(64, -204), ropeang=66.0, bend=-1)
STILLS = dict(front=pose('f'), threeq=pose('q'), side=pose('s'), read=pose('q', **HIGH_, n=dict(slide=1.0), face=FACES_['read'], tilt=13, hdx=6, hdy=8, lean=8),
    carry=pose('s', lean=26, x=-26.0, y=14.0, tilt=5, book=(100, -104), roll=6.0, haul=1, f=ROPE, face=FACES_['strain'], footN=(-118, -40, 24.0), footF=(74, -34, 0.0)))
TURNING = pose('q', **HIGH_, leaf=.3, n=dict(slide=1.0, pinch=1.0), face=FACES_['read'], tilt=12, hdx=6, hdy=8, lean=8)
RESTING = pose('s', hasbook=False, n=dict(free=1.0, wrist=(24, -52), ang=88.0, curl=.6), f=dict(free=1.0, wrist=(60, -56), ang=82.0, curl=.6))
_P = {}
def draw(S, v):
    if v not in _P: _P[v] = Puppet(v)
    return _P[v].svg(S)

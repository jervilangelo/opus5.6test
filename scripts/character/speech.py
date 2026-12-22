"""Speech: turns spoken sounds into a mouth that travels between shapes.

A line is a list of (start second, sound). Timings come from a recording's phoneme alignment, or from scratch() below, which
speaks the line with espeak-ng (free, local, robotic) so lip movement can be judged. The scratch voice is NOT for the series."""
import math, ctypes as C, wave, json, pathlib, functools
import numpy as np
from puppet import even, spline, V, unit

def _arc(P): Q = even(spline(P), 1); n = len(Q) - 1; return np.array([Q[round(i / 8 * n)] for i in range(9)])
def _v(up, lo=None, teeth=0.0, tongue=0.0): u = _arc(up); return dict(mouth=u, low=_arc(lo) if lo else u.copy(), teeth=teeth, tongue=tongue)
def _o(P, **k): return _v(P[:3], [P[0], P[5], P[4], P[3], P[2]], **k)
# the approved mouth sheet, as shapes that can blend: upper lip line, lower lip line, how much of the teeth and tongue shows
SHAPES = dict(X=_v([(-24, 3), (-6, 0), (22, 3)]), A=_v([(-22, 2), (-6, 1), (21, 2)]),
    B=_o([(-22, 0), (0, -4), (22, 0), (13, 8), (0, 10), (-13, 8)], teeth=.8), C=_o([(-20, -2), (0, -7), (20, -2), (15, 12), (0, 18), (-15, 12)], teeth=.8, tongue=.6),
    D=_o([(-22, -5), (0, -12), (22, -5), (19, 16), (0, 28), (-19, 16)], teeth=.9, tongue=1), E=_o([(-14, -2), (0, -8), (14, -2), (12, 11), (0, 17), (-12, 11)]),
    F=_o([(-9, -1), (0, -6), (9, -1), (8, 8), (0, 12), (-8, 8)]), G=_o([(-20, 0), (0, -4), (20, 0), (12, 7), (0, 8), (-12, 7)], teeth=.9), H=_o([(-19, -3), (0, -8), (19, -3), (14, 12), (0, 17), (-14, 12)], tongue=1))
_MAP = [('A', 'p b m'), ('G', 'f v'), ('F', 'w u: U U@ u o~ r r- 3: @2 oU O:'), ('H', 'l l# T D n'), ('B', 's z t d k g N S Z tS dZ j h ? x i i: I I2 I# i@ I@ i@3'), ('C', 'E e e@ eI @ @L 3 a# V @r'), ('D', 'a aI aU A: A@ aa a:'), ('E', '0 O OI O@ o: Oh')]
VIS = {p: v for v, L in _MAP for p in L.split()}
def viseme(p):
    p = p.strip("',%=_:|;#") if p not in VIS else p
    for q in (p, p + ':', p[:2], p[:1]):
        if q in VIS: return VIS[q]
    return 'X'

class Speech:
    """at(t) -> (weights of the mouth shapes, how much he is speaking 0..1). Neighbouring sounds overlap, as real lips do,
    and at the end of a line the mouth settles shut instead of snapping."""
    LEAD = .045                             # lips arrive a little before the sound
    def __init__(s, *lines, sigma=.036):
        s.sg = sigma; s.seg = []; s.on = []
        for t0, ph, end in lines:
            P = [(t0 + a - s.LEAD, viseme(p)) for a, p in ph if not p.startswith('_')] ; E = t0 + end - s.LEAD
            s.on.append((P[0][0], E))
            for (a, v), (b, _) in zip(P, P[1:] + [(E + .3, 'X')]): s.seg.append((a, b, v))
    def at(s, t):
        cdf = lambda q: .5 * (1 + math.erf(q / (s.sg * math.sqrt(2)))); w = {}
        for a, b, v in s.seg:
            k = (cdf(t - a) - cdf(t - b)) * (1.7 if v in 'AG' else 1)      # lips must really meet for p, b, m, f, v
            if k > 1e-4: w[v] = w.get(v, 0) + k
        am = max([0.0] + [min(cdf((t - a) * .7 + .02), cdf((b + .05 - t) * .36)) for a, b in s.on]); return w, am
def speak(face, w, am):
    """Lay the spoken mouth over a face. The feeling stays: sad corners remain low while he talks."""
    T = sum(w.values())
    if T < 1e-4 or am < 1e-3: return face
    f = dict(face); feel = (face['mouth'] - SHAPES['X']['mouth']) * .5; am = min(1, am * min(1, T * 1.3)); feel[3:6] *= .4
    for k in ('mouth', 'low', 'teeth', 'tongue'):
        q = sum(SHAPES[v][k] * n for v, n in w.items()) / T
        if k in ('mouth', 'low'): q = q + feel
        f[k] = face[k] + (q - face[k]) * am
    f['pout'] = face['pout'] * (1 - am); return f

# ---------------------------------------------------------------- the scratch voice (for tests only)
@functools.lru_cache(None)
def _lib():
    import espeakng_loader as L; lib = C.CDLL(L.get_library_path()); sr = lib.espeak_Initialize(1, 0, L.get_data_path().encode(), 1); return lib, sr
def scratch(text, wpm=125, pitch=30):
    """Returns (pcm int16, sample rate, [(second, phoneme)], length)."""
    class U(C.Union): _fields_ = [('number', C.c_int), ('string', C.c_char * 8)]
    class Ev(C.Structure): _fields_ = [('type', C.c_int), ('uid', C.c_uint), ('tp', C.c_int), ('len', C.c_int), ('ap', C.c_int), ('sample', C.c_int), ('ud', C.c_void_p), ('id', U)]
    lib, sr = _lib(); ev = []; pcm = bytearray(); CB = C.CFUNCTYPE(C.c_int, C.POINTER(C.c_short), C.c_int, C.POINTER(Ev))
    def cb(w, n, e):
        if w and n: pcm.extend(C.string_at(w, n * 2))
        i = 0
        while e[i].type:
            if e[i].type == 7: ev.append((e[i].ap / 1000, e[i].id.string.decode()))
            i += 1
        return 0
    c = CB(cb); lib.espeak_SetSynthCallback(c); lib.espeak_SetVoiceByName(b'en'); lib.espeak_SetParameter(1, wpm, 0); lib.espeak_SetParameter(3, pitch, 0); b = text.encode()
    lib.espeak_Synth(b, len(b) + 1, 0, 0, 0, 1, None, None); lib.espeak_Synchronize(); q = [e for e in ev if e[1].startswith('_')]; end = min([a for a, p in q if a > ev[0][0]] [-1:] or [len(pcm) / 2 / sr])
    return np.frombuffer(bytes(pcm), np.int16), sr, [e for e in ev if e[1]], end
CUES = pathlib.Path(__file__).with_name('speech_cues.json')
def line(text, wpm=125, pitch=30):
    """Cached timings, so films draw the same everywhere even without the scratch voice installed."""
    D = json.loads(CUES.read_text()) if CUES.exists() else {}; k = '%s|%d|%d' % (text, wpm, pitch)
    if k not in D: _, _, ph, end = scratch(text, wpm, pitch); D[k] = dict(ph=ph, end=end); CUES.write_text(json.dumps(D, indent=0))
    return D[k]['ph'], D[k]['end']
def soundtrack(cues, T, out):
    """cues: [(start, text, wpm, pitch)]"""
    mix = None
    for t0, tx, w, p in cues:
        x, sr, _, _ = scratch(tx, w, p); mix = np.zeros(int(T * sr) + 1, np.float32) if mix is None else mix; i = int(t0 * sr); n = min(len(x), len(mix) - i); mix[i:i + n] += x[:n]
    with wave.open(str(out), 'wb') as f: f.setnchannels(1); f.setsampwidth(2); f.setframerate(sr); f.writeframes(np.clip(mix * .8, -32000, 32000).astype(np.int16).tobytes())

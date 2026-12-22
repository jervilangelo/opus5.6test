"""Draws tests to video. usage: python3 film.py a|b|c|d [--fps 24] [--out file.mp4] [--stills t,t,... file.png]"""
import sys, io, math, subprocess, pathlib, multiprocessing as mp
import numpy as np, cv2, resvg_py
from tests import *; import build
WID, HEI, SC, GY = 1920, 1080, .92, 948
DEFS = Newspaper().defs(); _p = {}
def stage(name):
    """Paper that stays still, and a long strip of ground that travels with the camera."""
    f = pathlib.Path('/tmp/stage-paper.png')
    if not f.exists(): pathlib.Path('/tmp/stage.svg').write_text(build.svg(WID, HEI, '', '', '#f3e9d2')); subprocess.run(['node', 'render.mjs', '1', '/tmp/stage.svg', str(f)], check=True, stderr=subprocess.DEVNULL)
    g = pathlib.Path('/tmp/stage-ground.png')
    if not g.exists():
        a = Art(Newspaper(), 30, 'g'); L = 7600; r = random.Random(4); a.ink([(x, 60 + r.uniform(-4, 4)) for x in range(0, L + 1, 380)], .8, taper=0); 
        for i in range(48):
            x, y = 80 + i * 157 + r.uniform(-50, 50), 100 + r.uniform(0, 70); [a.ink([(x + q * .5, y), (x + q * .8, y - 9), (x + q * 1.5, y - 19)], .6, taper=10, wob=.4) for q in (-9, 1, 10)]
            if i % 5 == 2: a.ink(ell(x + 60, y + 14, 22, 10, 7), .6, closed=True)
        g.write_bytes(bytes(resvg_py.svg_to_bytes(svg_string='<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="230" viewBox="0 0 %d 230">%s</svg>' % (L, L, ''.join(a.out)))))
    return cv2.imread(str(f))[:, :, :3], cv2.imread(str(g), cv2.IMREAD_UNCHANGED)
def camera(f):
    """Where the page is centred. It follows a walking figure with soft edges, never a jump."""
    if hasattr(f, 'cam'): return f.cam
    if hasattr(f, 'body'): return lambda t: -60.0
    if not hasattr(f, 'gait'): return lambda t: -40.0
    n = int(f.T * 60) + 1; x = np.array([f.gait.at(i / 60)['x'] for i in range(n)]); lead = np.array([f.gait.at(i / 60)['v'] for i in range(n)]) * .22; c = gaussian_filter1d(x + lead, 34, mode='nearest') - 40; return lambda t: float(np.interp(t * 60, np.arange(n), c))
def init(name):
    f = TESTS[name](); _p.update(f=f, P=Puppet(f.view, getattr(f, 'who', None)), cam=camera(f), st=stage(name))
def over(bg, im, x0=0.0):
    a = im[:, :, 3:].astype(np.uint16); return ((im[:, :, :3].astype(np.uint16) * a + bg.astype(np.uint16) * (255 - a) + 127) // 255).astype(np.uint8)
SS = 2.0                                    # approved drawings are kept at double size and moved as pictures
def raster(svg, w, h, vb): 
    im = cv2.imdecode(np.frombuffer(bytes(resvg_py.svg_to_bytes(svg_string='<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="%s"><defs>%s</defs>%s</svg>' % (w, h, vb, DEFS, svg), skip_system_fonts=True)), np.uint8), cv2.IMREAD_UNCHANGED)
    if im.ndim == 2 or im.shape[2] == 3: im = np.dstack([im if im.ndim == 3 else cv2.cvtColor(im, cv2.COLOR_GRAY2BGR), np.full(im.shape[:2], 255, np.uint8)])
    return im
def sprites(P):
    o = {}
    for n, g in P.fix.items():
        im = raster(g, int(760 * SS), int(700 * SS), '-430 -520 760 700').astype(np.float32); im[:, :, :3] *= im[:, :, 3:] / 255; o[n] = cv2.GaussianBlur(im, (0, 0), .55)
    return o
def frame(t):
    f, P = _p['f'], _p['P']; S = f(t); cx = _p['cam'](t); paper, gr = _p['st']; ox = WID / 2 - cx * SC
    if 'sp' not in _p: _p['sp'] = sprites(P)
    fr = over(paper, cv2.warpAffine(gr, np.float32([[1, 0, ox - 2600], [0, 1, GY - 66]]), (WID, HEI), flags=cv2.INTER_LINEAR)); w, h, y0 = 1000, 920, 60; x0 = int(max(0, min(WID - w, ox + S['x'] * SC - 480))); view = fr[y0:y0 + h, x0:x0 + w].astype(np.float32); vb = '%d %d %d %d' % (x0, y0, w, h)
    pre = '<g transform="translate(%.3f %d) scale(%s)">' % (ox, GY, SC); parts = P.draw(S).split('\x00'); parts[0] = '<ellipse cx="%.2f" cy="3" rx="150" ry="13" fill="#6b5138" opacity=".2"/>' % S['x'] + parts[0]
    for i, p in enumerate(parts):
        if i % 2 == 0:
            if not p.strip(): continue
            im = raster(pre + p + '</g>', w, h, vb).astype(np.float32); a = im[:, :, 3:] / 255; view = im[:, :, :3] * a + view * (1 - a)
        else:
            n, m = p.split('|'); m = [float(q) for q in m.split()]; M = np.array([[SC, 0, ox - x0], [0, SC, GY - y0], [0, 0, 1]]) @ np.array([[m[0], m[2], m[4]], [m[1], m[3], m[5]], [0, 0, 1]]) @ np.array([[1 / SS, 0, -430], [0, 1 / SS, -520], [0, 0, 1]])
            im = cv2.warpAffine(_p['sp'][n], np.float32(M[:2]), (w, h), flags=cv2.INTER_LINEAR); view = im[:, :, :3] + view * (1 - im[:, :, 3:] / 255)
    fr[y0:y0 + h, x0:x0 + w] = np.clip(view + .5, 0, 255).astype(np.uint8); return fr
def film(name, out, fps=24, source=None):
    first, one, T, C = source or (init, frame, TESTS[name]().T, getattr(TESTS[name](), 'cues', None)); stage(name)
    ff = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '%dx%d' % (WID, HEI), '-r', str(fps), '-i', '-', '-vf', 'scale=out_color_matrix=bt709:out_range=tv', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', str(out)], stdin=subprocess.PIPE, stderr=subprocess.DEVNULL)
    with mp.Pool(2, first, (name,)) as pool:
        for fr in pool.imap(one, [i / fps for i in range(round(T * fps))], 4): ff.stdin.write(fr.tobytes())
    ff.stdin.close(); assert ff.wait() == 0
    if C and fps == 24:                    # scratch voice, for judging the lips only
        soundtrack(C, T, '/tmp/scratch-%s.wav' % name); tmp = str(out) + '.v.mp4'; pathlib.Path(out).rename(tmp); subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', tmp, '-i', '/tmp/scratch-%s.wav' % name, '-c:v', 'copy', '-c:a', 'aac', '-b:a', '128k', '-movflags', '+faststart', str(out)], check=True); pathlib.Path(tmp).unlink()
    print(out)
if __name__ == '__main__':
    A = sys.argv[1:]; n = A[0]
    if '--stills' in A:
        i = A.index('--stills'); init(n); ts = [float(q) for q in A[i + 1].split(',')]; CR = (slice(180, 1020), slice(500, 1420)) if '--hands' not in A else (slice(420, 800), slice(700, 1120)); K_ = .42 if '--hands' not in A else .95; F = [cv2.resize(frame(t)[CR] if '--wide' not in A else frame(t), None, fx=K_ if '--wide' not in A else .25, fy=K_ if '--wide' not in A else .25, interpolation=cv2.INTER_AREA) for t in ts]; c = 5; h, w = F[0].shape[:2]; o = np.zeros((h * math.ceil(len(F) / c), w * c, 3), np.uint8)
        for j, q in enumerate(F): o[j // c * h:(j // c + 1) * h, j % c * w:(j % c + 1) * w] = q
        cv2.imwrite(A[i + 2], o)
    else: film(n, A[A.index('--out') + 1] if '--out' in A else '/tmp/test-%s.mp4' % n, int(A[A.index('--fps') + 1]) if '--fps' in A else 24)

"""Checks finished films picture by picture. usage: python3 inspect_film.py film.mp4 [...]
Looks for repeated frames, and for small places that change suddenly and then stop: a pop, a flicker or a snap."""
import sys, cv2, numpy as np
for f in sys.argv[1:]:
    c = cv2.VideoCapture(f); fps = c.get(5); F = []
    while True:
        ok, im = c.read()
        if not ok: break
        F.append(cv2.GaussianBlur(cv2.cvtColor(cv2.resize(im, (960, 540), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY), (0, 0), 1.2).astype(np.float32))
    D = [np.abs(b - a) for a, b in zip(F, F[1:])]; tot = np.array([d.mean() for d in D]); cell = [cv2.resize(d, (48, 27), interpolation=cv2.INTER_AREA) for d in D]; C = np.array(cell); hits = []
    for i in range(2, len(C) - 2):
        near = np.max(C[[i - 2, i - 1, i + 1, i + 2]], axis=0); near = cv2.dilate(near, np.ones((3, 3))); ex = C[i] - 1.35 * near; j = np.unravel_index(np.argmax(ex), ex.shape); hits.append((float(ex[j]), (i + 1) / fps, (int(j[1] * 40 + 20), int(j[0] * 40 + 20))))
    hits.sort(reverse=True); print('%s: %d frames at %g fps; repeated frames: %d; quietest change %.4f' % (f.split('/')[-1], len(F), fps, int((tot < .002).sum()), tot.min())); [print('   sudden local change %.1f of 255 at %.2f s, near x,y %s' % h) for h in hits[:7]]

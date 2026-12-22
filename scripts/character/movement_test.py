"""Movement test and key-pose sheet, drawn from the rig. usage: TOON_ROOT=... CHROME=... python3 movement_test.py [poses|video]
12 new drawings a second, held for two frames each at 24 fps, like limited animation of the 1960s."""
import json, subprocess, sys, pathlib, base64, os, shutil
from build import svg, text, FONT, ROOT; from christian import *
HERE = pathlib.Path(__file__).parent; W = pathlib.Path('/tmp/christian-motion'); OUT = ROOT / 'approved'
P = lambda at, c, v, d=.3: dict(at=at, action='pose', control=c, value=v, duration=d); play = lambda at, clip, **k: dict(at=at, action='play', clip=clip, **{'loop': True, 'layer': -1, **k})
def draw(jobs):
    f = W / 'jobs.json'; f.write_text(json.dumps(jobs)); ps = [subprocess.Popen(['node', str(HERE / 'rig_render.mjs'), str(f), str(i), '2']) for i in (0, 1)]; assert all(p.wait() == 0 for p in ps)
def shot(name, tmpl='', w=1920, h=1080):
    (W / (name + '.svg')).write_text(svg(w, h, tmpl, '<style>%s</style>' % FONT + Newspaper().defs(), '#f3e9d2')); return [str(W / (name + '.svg')), str(W / (name + '.png'))]
def chrome(pairs): subprocess.run(['node', str(HERE / 'render.mjs'), '1'] + pairs, check=True)
def poses():
    K = [('three-quarter', 'Reading', 'read', 'read', 'bowed', 'idle', 0), ('three-quarter', 'Gripping the rope', 'strap', 'neutral', 'stand', 'idle', 0), ('side', 'Walking', 'strap', 'strain', 'stand', 'walk', .3), ('side', 'Fleeing, stopping his ears', 'ears', 'cry', 'stand', 'run', .16),
         ('side', 'Praying', 'pray', 'pray', 'kneel', 'idle', 0), ('three-quarter', 'Weeping', 'weep', 'weep', 'bowed', 'sob', 0), ('three-quarter', 'Crying out', 'plead', 'cry', 'tall', 'idle', 0), ('three-quarter', 'Pointing to the light', 'point', 'hope', 'tall', 'idle', 0)]
    draw([dict(view=v, width=1300, height=1100, actor=dict(x=620, y=1040, scale=1.1), duration=3, times=[t, t], out=str(W / ('p%d-' % i)), script=[play(0, cl), P(0, 'arms', a, 0), P(0, 'emotion', e, 0), P(0, 'body', b, 0)]) for i, (v, _, a, e, b, cl, t) in enumerate(K)])
    b = text(90, 112, 'Christian', 78, 'Caveat Brush', 'start') + text(90, 158, 'Key poses, all made with the rig', 36, anchor='start', col='#7a5b41')
    for i, k in enumerate(K): x, y = 10 + (i % 4) * 640, 170 + (i // 4) * 620; b += '<image x="%d" y="%d" width="650" height="550" href="data:image/png;base64,%s"/>' % (x, y, base64.b64encode((W / ('p%d-0000.png' % i)).read_bytes()).decode()) + text(x + 310, y + 580, k[1], 29)
    s, p = shot('poses', b, 2600, 1430); chrome([s, p]); shutil.copy(p, OUT / 'model-sheets/christian-key-poses.png')
SAY = [(0, .1, 'A'), (.1, .2, 'F'), (.2, .36, 'D'), (.36, .46, 'B'), (.5, .6, 'B'), (.6, .76, 'C'), (.76, .92, 'H'), (.98, 1.2, 'C'), (1.3, 1.4, 'B'), (1.4, 1.95, 'F'), (1.95, 2.1, 'X')]     # What shall I do?
SHOTS = [
    ('three-quarter', 9.6, dict(x=900, y=930, scale=.92), 'Reading, conviction, "What shall I do?"', [play(0, 'idle'), P(0, 'arms', 'read', 0), P(0, 'emotion', 'read', 0), P(0, 'body', 'bowed', 0), P(2.5, 'emotion', 'fear', .3), P(2.6, 'body', 'stand', .5), P(3.4, 'arms', 'hold', .4), play(3.3, 'tremble', layer=0, duration=1.5),
        P(4.9, 'emotion', 'cry', .25), P(4.9, 'body', 'tall', .4), P(4.8, 'arms', 'plead', .5), dict(at=5.2, action='say', cues=[dict(start=a, end=b, value=c) for a, b, c in SAY], text='What shall I do?', duration=2.1), P(7.5, 'emotion', 'weep', .3), P(7.4, 'arms', 'weep', .5), P(7.4, 'body', 'bowed', .5), play(7.8, 'sob', layer=0, duration=1.8)]),
    ('side', 6.5, dict(x=480, y=930, scale=.92), 'Walking under the burden', [play(0, 'idle'), P(0, 'arms', 'strap', 0), P(0, 'emotion', 'strain', 0), dict(at=0, action='walkTo', x=1430, duration=6.5, clip='walk')]),
    ('side', 5.0, dict(x=960, y=930, scale=.92), 'Kneeling to pray', [play(0, 'idle'), P(0, 'arms', 'hold', 0), P(.3, 'body', 'bowed', .3), P(.7, 'arms', 'rest', .4), P(.8, 'body', 'kneel', .9), P(1.7, 'arms', 'pray', .5), P(2.0, 'emotion', 'pray', .4)]),
    ('side', 3.6, dict(x=-60, y=930, scale=.92), 'Fleeing, stopping his ears', [play(0, 'idle'), P(0, 'arms', 'ears', 0), P(0, 'emotion', 'cry', 0), dict(at=0, action='walkTo', x=2060, duration=3.6, clip='run')])]
def video():
    import cv2, numpy as np
    draw([dict(view=v, actor=a, duration=d, fps=12, out=str(W / ('s%d' % i)) + '/', script=s) for i, (v, d, a, _, s) in enumerate(SHOTS)])
    pairs = []
    for i, S in enumerate(SHOTS):
        a = Art(Newspaper(), 30 + i, 'g'); a.ink([(-20, 922), (500, 914), (1100, 926), (1940, 916)], .8, taper=60)
        for x, y in ((180, 980), (460, 1010), (1500, 985), (1720, 1020), (1180, 1030)): [a.ink([(x + q * .5, y), (x + q * .8, y - 9), (x + q * 1.5, y - 19)], .6, taper=10, wob=.4) for q in (-9, 1, 10)]
        pairs += shot('bg%d' % i, ''.join(a.out) + text(70, 90, 'Movement test', 46, 'Caveat Brush', 'start') + text(70, 130, S[3], 30, anchor='start', col='#7a5b41'))
    chrome(pairs); mp4 = OUT / 'rig/christian-movement-test.mp4'
    ff = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '1920x1080', '-r', '12', '-i', '-', '-r', '24', '-vf', 'scale=out_color_matrix=bt709:out_range=tv', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', str(mp4)], stdin=subprocess.PIPE)
    for i, S in enumerate(SHOTS):
        bg = cv2.imread(str(W / ('bg%d.png' % i)))[:, :, :3]
        for f in sorted((W / ('s%d' % i)).glob('*.png')):
            im = cv2.imread(str(f), cv2.IMREAD_UNCHANGED); fr = bg.copy(); x, y, w, h = cv2.boundingRect(im[:, :, 3])
            if w: c = im[y:y + h, x:x + w].astype(np.float32); al = c[:, :, 3:] / 255; fr[y:y + h, x:x + w] = (c[:, :, :3] * al + fr[y:y + h, x:x + w] * (1 - al)).astype(np.uint8)
            ff.stdin.write(fr.tobytes())
    ff.stdin.close(); assert ff.wait() == 0; print(mp4)
if __name__ == '__main__':
    shutil.rmtree(W, ignore_errors=True); W.mkdir(); w = sys.argv[1:] or ['poses', 'video']
    if 'poses' in w: poses()
    if 'video' in w: video()

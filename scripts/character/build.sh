#!/usr/bin/env bash
# Rebuild every Phase One SVG, then render the PNG previews. Needs python3, node and playwright's Chromium.
set -e; cd "$(dirname "$0")"
export PW_ROOT="${PW_ROOT:-$(npm root -g)}"
python3 build.py
xargs -a /tmp/christian-build/list.txt node render.mjs "${SCALE:-1}"
# individual previews are palette-compressed to keep the repository light; sheets and scenes stay full colour
python3 - <<'PY'
import glob
from PIL import Image
for f in glob.glob('../../assets/characters/christian/previews/*.png'):
    if 'sheet' not in f: Image.open(f).convert('RGB').quantize(256, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.FLOYDSTEINBERG).save(f)
PY

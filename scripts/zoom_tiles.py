#!/usr/bin/env python3
"""Cut a picture into a 2x3 grid of tiles, or crop given boxes, enlarged for inspection.
usage: zoom_tiles.py picture.png outdir [x0,y0,x1,y1 ...]"""
import sys, os
from PIL import Image
im = Image.open(sys.argv[1]); out = sys.argv[2]; os.makedirs(out, exist_ok=True)
W, H = im.size
boxes = [tuple(map(int, b.split(","))) for b in sys.argv[3:]] or \
        [(c * W // 2, r * H // 3, (c + 1) * W // 2, (r + 1) * H // 3) for r in range(3) for c in range(2)]
for i, b in enumerate(boxes):
    k = 3 if (b[2] - b[0]) < 300 else 1
    im.crop(b).resize(((b[2] - b[0]) * k, (b[3] - b[1]) * k), Image.NEAREST).save(f"{out}/tile{i}.png")
    print(f"{out}/tile{i}.png", b)

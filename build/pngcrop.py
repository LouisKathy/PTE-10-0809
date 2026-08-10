#!/usr/bin/env python3
"""Crop a vertical slice out of an image and upscale it for reading.
Usage: pngcrop.py <img> <y0> <y1> <outname> [scale] [x0] [x1]
y0/y1 may be absolute pixels (>=1) or fractions of height (<1)."""
import sys, os
from PIL import Image
OUT='/tmp/claude-0/-home-user-PTE-10-0809/a4a64f04-410a-51cd-9b5e-b9af0cdf80c3/scratchpad/view'
os.makedirs(OUT, exist_ok=True)
img, y0, y1, name = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), sys.argv[4]
scale = float(sys.argv[5]) if len(sys.argv) > 5 else 1.0
im = Image.open(img).convert('RGB'); W, H = im.size
x0 = int(sys.argv[6]) if len(sys.argv) > 6 else 0
x1 = int(sys.argv[7]) if len(sys.argv) > 7 else W
y0 = int(y0*H) if y0 < 1 else int(y0); y1 = int(y1*H) if y1 <= 1 else int(y1)
c = im.crop((x0, y0, x1, min(y1, H)))
if scale != 1.0: c = c.resize((int(c.size[0]*scale), int(c.size[1]*scale)), Image.LANCZOS)
p = os.path.join(OUT, name+'.png'); c.save(p); print(p, c.size)

#!/usr/bin/env python3
"""把一张逐题裁剪图整张放大存到 build/zoom/（读小字用）。
用法: python3 build/zoom.py <img> [scale] [maxpart_h]
高图会自动按 maxpart_h 切成多段 _p1/_p2…"""
import os, sys
from PIL import Image
OUT='build/zoom'
os.makedirs(OUT, exist_ok=True)
img=sys.argv[1]; scale=float(sys.argv[2]) if len(sys.argv)>2 else 1.8
maxh=int(sys.argv[3]) if len(sys.argv)>3 else 1900
im=Image.open(img).convert('RGB'); W,H=im.size
im=im.resize((int(W*scale),int(H*scale)),Image.LANCZOS); W,H=im.size
stem=os.path.splitext(os.path.basename(img))[0]
if H<=maxh:
    p=os.path.join(OUT,stem+'.png'); im.save(p); print(p, im.size)
else:
    n=(H+maxh-1)//maxh; step=(H+n-1)//n
    for i in range(n):
        y0=max(0,i*step-40); y1=min(H,(i+1)*step)
        p=os.path.join(OUT,'%s_p%d.png'%(stem,i+1)); im.crop((0,y0,W,y1)).save(p); print(p,(W,y1-y0))

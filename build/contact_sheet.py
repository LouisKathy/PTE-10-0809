#!/usr/bin/env python3
"""质检用 contact sheet：把每个 part 的逐题裁剪图缩略拼成大图，一次核对上下边界。"""
import glob, os, sys
from PIL import Image, ImageDraw
OUT='/tmp/claude-0/-home-user-PTE-10-0809/a4a64f04-410a-51cd-9b5e-b9af0cdf80c3/scratchpad/view'
for part in ['listening','reading','speaking','writing']:
    files=sorted(glob.glob('cropped_questions/%s/*.png'%part))
    if not files: continue
    for chunk in range(0,len(files),12):
        sub=files[chunk:chunk+12]
        CW,CH,cols=330,470,4; rows=(len(sub)+cols-1)//cols
        sheet=Image.new('RGB',(cols*CW,rows*CH),(225,228,230)); d=ImageDraw.Draw(sheet)
        for i,f in enumerate(sub):
            im=Image.open(f); im.thumbnail((CW-12,CH-34)); r,c=divmod(i,cols)
            sheet.paste(im,(c*CW+6,r*CH+30)); d.text((c*CW+8,r*CH+10),os.path.basename(f)[:-4],fill=(0,0,0))
        p='%s/sheet_%s_%d.png'%(OUT,part,chunk//12); sheet.save(p); print(p)

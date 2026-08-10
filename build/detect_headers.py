import csv, re, subprocess, sys, os
from collections import defaultdict
from PIL import Image
TYPES=r'(SST|MCM|MCS|HCS|FIB|HIW|WFD|SMW|RS|DI|RA|RL|RTS|ASQ|RO|SGD|SWT|WE|FIBD)'
SCR='/tmp/claude-0/-home-user-PTE-10-0809/a4a64f04-410a-51cd-9b5e-b9af0cdf80c3/scratchpad'
def headers(fn):
    base=os.path.join(SCR,'hdr_'+re.sub(r'\W','',os.path.basename(fn)))
    # upscale 2x for better OCR
    up=base+'_up.png'
    if not os.path.exists(up):
        im=Image.open(fn).convert('RGB'); im=im.crop((390,0,1250,im.size[1]))
        im=im.resize((im.size[0]*2,im.size[1]*2),Image.LANCZOS); im.save(up)
    subprocess.run(['tesseract',up,base,'tsv'],stderr=subprocess.DEVNULL)
    rows=list(csv.DictReader(open(base+'.tsv'),delimiter='\t',quoting=csv.QUOTE_NONE))
    lines=defaultdict(list)
    for r in rows:
        if r.get('level')=='5' and r['text'].strip():
            lines[(r['block_num'],r['par_num'],r['line_num'])].append(r)
    out=[]
    for ws in lines.values():
        ws=sorted(ws,key=lambda w:int(w['left'])); text=' '.join(w['text'] for w in ws)
        top=min(int(w['top']) for w in ws); first=ws[0]['text'].strip(); left=int(ws[0]['left'])
        m=re.match(r'^(\d{1,2})[.,:]?$',first)
        if m and left<=120:
            num=int(m.group(1))
            if 1<=num<=60 and (re.search(TYPES,text) or '#' in text):
                out.append((top//2,num,text[:90]))
    out.sort(); seen=set(); final=[]
    for top,num,text in out:
        if num in seen: continue
        seen.add(num); final.append((top,num,text))
    return final
for fn in sys.argv[1:]:
    print('== %s =='%fn)
    for t,n,tx in headers(fn): print('  y=%6d  #%2d  %s'%(t,n,tx))

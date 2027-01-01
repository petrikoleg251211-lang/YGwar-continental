#!/usr/bin/env python3
"""Country map: python tools/render_countries.py [mod_root] -> YGwar_v26_countries.png"""
import os,sys,re,glob,csv,collections,numpy as np
from PIL import Image,ImageDraw,ImageFont
import scipy.ndimage as ndi
R=sys.argv[1] if len(sys.argv)>1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
defs=[r for r in csv.reader(open(R+'/map/definition.csv',encoding='utf-8'),delimiter=';') if len(r)>=8 and r[0].isdigit()]
im=np.array(Image.open(R+'/map/provinces.bmp').convert('RGB')); H,W=im.shape[:2]
key=(im[...,0].astype(np.int64)<<16)|(im[...,1].astype(np.int64)<<8)|im[...,2]
c2={(int(r[1])<<16)|(int(r[2])<<8)|int(r[3]):int(r[0]) for r in defs}
lk=np.array(sorted(c2)); li=np.array([c2[k] for k in lk]); pid=li[np.searchsorted(lk,key)]
tag_of={}
for fn in glob.glob(R+'/history/states/*.txt'):
    t=open(fn,encoding='utf-8').read(); cores=re.findall(r'add_core_of\s*=\s*(\w+)',t); own=re.search(r'owner\s*=\s*(\w+)',t)
    nat=[c for c in cores if c!='YUG']; tag=nat[-1] if nat else (own.group(1) if own else 'YUG')
    if own and own.group(1)!='YUG': tag=own.group(1)
    for p in re.search(r'provinces\s*=\s*\{([^}]*)\}',t).group(1).split(): tag_of[int(p)]=tag
NAME={'SVN':'SLOVENIA','CRO':'CROATIA','BOS':'BOSNIA &\nHERZEGOVINA','SER':'SERBIA','VOJ':'VOJVODINA','MNT':'MONTENEGRO','KOS':'KOSOVO','MAC':'MACEDONIA','ALB':'ALBANIA','HUN':'HUNGARY','BUL':'BULGARIA','RSK':'RSK','RSB':'REPUBLIKA\nSRPSKA','HRZ':'HERCEG-BOSNA','YUG':'YUG'}
PAL={'SVN':(120,190,120),'CRO':(225,115,115),'BOS':(235,205,105),'SER':(120,145,215),'VOJ':(105,200,200),'MNT':(175,125,200),'KOS':(210,140,175),'MAC':(235,160,85),'ALB':(190,60,85),'BUL':(70,130,90),'HUN':(95,170,95),'RSK':(200,90,90),'RSB':(215,180,70),'HRZ':(225,190,120),'YUG':(190,190,190)}
tags=np.full(pid.max()+1,'',object)
for p,t in tag_of.items(): tags[p]=t
T=tags[pid]
out=np.zeros((H,W,3),np.uint8); out[:]=(168,203,232)
used=sorted(set(tag_of.values()))
for t in used: out[T==t]=PAL.get(t,(150,150,150))
# province borders thin, country borders thick
pb=np.zeros((H,W),bool); pb[:-1]|=pid[:-1]!=pid[1:]; pb[:,:-1]|=pid[:,:-1]!=pid[:,1:]
land=T!=''
out[pb&land]=(out[pb&land]*0.78).astype(np.uint8)
cb=np.zeros((H,W),bool); cb[:-1]|=T[:-1]!=T[1:]; cb[:,:-1]|=T[:,:-1]!=T[:,1:]
cb=ndi.binary_dilation(cb&land,iterations=1)&land; out[cb]=(25,25,25)
S=0.62; img=Image.fromarray(out).resize((int(W*S),int(H*S)),Image.LANCZOS); d=ImageDraw.Draw(img)
try: f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',17)
except: f=ImageFont.load_default()
for t in used:
    m=T==t; dist=ndi.distance_transform_edt(m); y,x=np.unravel_index(dist.argmax(),dist.shape)
    txt=NAME.get(t,t)
    if t=='CRO': ys,xs=np.where(m&(np.arange(H)[:,None]<1000)); x,y=int(np.median(xs)),int(np.median(ys))
    d.multiline_text((x*S,y*S),txt,font=f,fill=(10,10,10),anchor='mm',align='center',stroke_width=2,stroke_fill=(255,255,255))
img.save(os.path.join(R,'YGwar_v26_countries.png')); print('saved',img.size,used)

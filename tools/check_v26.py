#!/usr/bin/env python3
"""Integrity check of the v26 map: python tools/check_v26.py [mod_root]"""
import os,sys,re,csv,glob,collections,numpy as np
from PIL import Image
import scipy.ndimage as ndi
R=sys.argv[1] if len(sys.argv)>1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ok=True
def bad(m): 
    global ok; ok=False; print('FAIL:',m)
defs=[r for r in csv.reader(open(R+'/map/definition.csv',encoding='utf-8'),delimiter=';') if len(r)>=8 and r[0].isdigit()]
K=len(defs); assert [int(r[0]) for r in defs]==list(range(K))
cols=[(int(r[1]),int(r[2]),int(r[3])) for r in defs]
if len(set(cols))!=K: bad('duplicate colours')
im=np.array(Image.open(R+'/map/provinces.bmp').convert('RGB')); H,W=im.shape[:2]; print('size',W,H)
key=(im[...,0].astype(np.int64)<<16)|(im[...,1].astype(np.int64)<<8)|im[...,2]
c2={(c[0]<<16)|(c[1]<<8)|c[2]:i for i,c in enumerate(cols)}
lk=np.array(sorted(c2)); li=np.array([c2[k] for k in lk]); idx=np.searchsorted(lk,key); 
if not (lk[np.minimum(idx,len(lk)-1)]==key).all(): bad('pixel colour not in definition')
pid=li[np.minimum(idx,len(lk)-1)]
cnt=np.bincount(pid.ravel(),minlength=K)
print('provinces without pixels:',[i for i in range(1,K) if cnt[i]==0][:10], ' smallest:',sorted((int(cnt[i]),i) for i in range(1,K))[:4])
if any(cnt[i]==0 for i in range(1,K)): bad('empty province')
for name in ('heightmap','world_normal','terrain','rivers','trees','cities'):
    s=Image.open(R+'/map/%s.bmp'%name).size
    if s!=(W,H): bad('%s size %s'%(name,s))
# connectivity
objs=ndi.find_objects(pid); multi=[]
for i in range(1,K):
    sl=objs[i-1]; m=pid[sl]==i; lab,n=ndi.label(m)
    if n>1:
        mf=(pid==i); lf,nf=ndi.label(mf); par=list(range(nf+1))
        def fd(a):
            while par[a]!=a: par[a]=par[par[a]]; a=par[a]
            return a
        for r in np.nonzero(mf[:,0]&mf[:,-1])[0]:
            a,b=fd(lf[r,0]),fd(lf[r,-1]); par[a]=b
        nn=len({fd(k) for k in range(1,nf+1)})
        if nn>1: multi.append((i,nn))
print('multi-piece provinces:',multi[:15],len(multi))
new_multi=[m for m in multi if m[0]>=(1548 if K>1548 else 1246) or m[0] in __import__('json').load(open(R+'/tools/bulgaria_meta.json'))['freed']] if os.path.exists(R+'/tools/bulgaria_meta.json') else [m for m in multi if m[0]>=1246]
print('(old island provinces in several pieces are normal; new ones:',new_multi,')')
if new_multi: bad('new provinces in several pieces')
pe=np.concatenate([pid,pid[:,:1]],1)
a,b,c,d=pe[:-1,:-1],pe[:-1,1:],pe[1:,:-1],pe[1:,1:]
x=((a!=b)&(a!=c)&(a!=d)&(b!=c)&(b!=d)&(c!=d)).sum(); print('x-crossings',x); 
if x: bad('x-crossings')
# states
land={int(r[0]) for r in defs if r[4]=='land' and r[0]!='0'}; seen=collections.Counter(); sid=[]
for fn in glob.glob(R+'/history/states/*.txt'):
    t=open(fn,encoding='utf-8').read(); sid.append(int(re.search(r'\bid\s*=\s*(\d+)',t).group(1)))
    for p in re.search(r'provinces\s*=\s*\{([^}]*)\}',t).group(1).split(): seen[int(p)]+=1
miss=land-set(seen); dup=[p for p,c in seen.items() if c>1]; sea=[p for p in seen if p not in land]
print('land provinces not in a state:',sorted(miss)[:10],'dup:',dup[:10],'non-land in state:',sea[:10])
if miss or dup or sea: bad('state coverage')
if sorted(sid)!=list(range(1,max(sid)+1)): bad('state ids not sequential')
# strategic regions
sr=collections.Counter()
for fn in glob.glob(R+'/map/strategicregions/*.txt'):
    t=open(fn,encoding='utf-8').read()
    for p in re.search(r'provinces\s*=\s*\{([^}]*)\}',t).group(1).split(): sr[int(p)]+=1
m1=[p for p in range(1,K) if sr[p]==0]; m2=[p for p in sr if sr[p]>1 or p>=K]
print('provinces without strategic region:',m1[:10],'in several / invalid:',m2[:10])
if m1 or m2: bad('strategic regions')
# supply areas
t=open(R+'/map/supplyareas/00_supplyareas.txt').read(); sst=collections.Counter(int(x) for blk in re.findall(r'states=\{([^}]*)\}',t) for x in blk.split())
if set(sst)!=set(sid) or max(sst.values())>1: bad('supply areas vs states')
# text files ids
for fn,col in (('positions.txt',0),('unitstacks.txt',0)):
    ids={int(l.split(';')[0]) for l in open(R+'/map/'+fn) if l.strip()}
    if ids!=set(range(1,K)): bad(fn+' ids mismatch (%d vs %d)'%(len(ids),K-1))
# positions inside own province
bp=0
for l in open(R+'/map/positions.txt'):
    f=l.split(';'); p=int(f[0]); x=int(float(f[1])); y=int(H-float(f[3]))
    if not(0<=y<H and 0<=x<W) or pid[y,x]!=p: bp+=1
print('positions outside their province:',bp)
print('OK' if ok else 'PROBLEMS')

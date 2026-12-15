import sys,json,base64,io;import os;HERE=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,HERE);ROOT=os.path.join(HERE,'..','..')
from render import *
from PIL import Image
WL=.07;SS=3
M={'m':load(os.path.join(ROOT,'models','Mallard_Drake_Duck.glb')),'p':load(os.path.join(ROOT,'models','White_Pekin_Duck.glb'))}
PIT=[.2,.45,.8,1.25];YAW=[(-90+15*i)*math.pi/180 for i in range(13)]
SPEC=[('m',None,240,[0,1,2,3],[[0,1,2,3],[0,1],[0,1]]),('p',None,240,[0,1,2,3],[[0,1,2,3],[0,1],[0,1]]),('c',(246,214,96),130,[0,1],[[0,1]])]
POSE=[0,.7,1.35]
rows=[];meta={}
for key,tint,K,pits,posepits in SPEC:
  parts=M['p' if key=='c' else key];meta[key]={'K':K,'pitch':[PIT[i] for i in pits],'rows':{}}
  for pi in pits:
    poses=[k for k,pp in enumerate(posepits) if pi in pp]
    geo=[[render(pose(parts,-POSE[k] if False else POSE[k]),a,PIT[pi],K,SS,WL,tint) for a in YAW] for k in poses]
    allV=np.concatenate([g[0][:,:2] for gg in geo for g in gg])/SS
    mn=np.floor(allV.min(0))-2;mx=np.ceil(allV.max(0))+2;W,H=int(mx[0]-mn[0]),int(mx[1]-mn[1]);ox,oy=-mn[0],-mn[1]
    for k,gg in zip(poses,geo):
      tiles=[raster(V,T,ox,oy,W,H,WL,SS) for V,T in gg]
      rows.append((key,pi,k,np.concatenate(tiles,1),W,H,ox,oy-WL*math.cos(PIT[pi])*K))
AW=max(r[3].shape[1] for r in rows);AH=sum(r[3].shape[0] for r in rows)
atlas=np.zeros((AH,AW,4),np.uint8);y=0
for key,pi,k,img,W,H,ax,ay in rows:
  atlas[y:y+H,:img.shape[1]]=img
  meta[key]['rows'].setdefault(str(pi),{'w':W,'h':H,'ax':round(float(ax),1),'ay':round(float(ay),1),'y':{}})['y'][str(k)]=y;y+=H
im=Image.fromarray(atlas)
for q in (80,):
  bio=io.BytesIO();im.save(bio,'WEBP',quality=q,alpha_quality=85,method=6);print('webp',q,len(bio.getvalue()),AW,AH)
open(os.path.join(ROOT,'ducks.webp'),'wb').write(bio.getvalue());json.dump(meta,open(os.path.join(HERE,'meta.json'),'w'));print('Paste meta.json into DSPR.meta in index.html')

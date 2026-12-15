import json,struct,subprocess,sys,os,math
import numpy as np
from PIL import Image
D=os.path.dirname(os.path.abspath(__file__))
def load(path):
  b=open(path,'rb').read();cl=struct.unpack('<I',b[12:16])[0];j=json.loads(b[20:20+cl]);o=20+cl;bl=struct.unpack('<I',b[o:o+4])[0];bin_=b[o+8:o+8+bl]
  CT={5126:np.float32,5125:np.uint32,5123:np.uint16,5121:np.uint8};NC={'SCALAR':1,'VEC3':3,'VEC4':4,'VEC2':2}
  def acc(i):
    a=j['accessors'][i];bv=j['bufferViews'][a['bufferView']];dt=CT[a['componentType']];n=NC[a['type']];off=bv.get('byteOffset',0)+a.get('byteOffset',0)
    stride=bv.get('byteStride',0);isz=np.dtype(dt).itemsize*n
    if stride and stride!=isz:
      raw=np.frombuffer(bin_,np.uint8,count=stride*a['count'],offset=off).reshape(a['count'],stride)[:,:isz].copy();return raw.view(dt).reshape(a['count'],n)
    return np.frombuffer(bin_,dt,count=a['count']*n,offset=off).reshape(a['count'],n)
  parts=[]
  for nd in j['nodes']:
    if 'mesh' not in nd:continue
    assert not any(k in nd for k in('matrix','rotation','translation','scale')),nd
    for p in j['meshes'][nd['mesh']]['primitives']:
      A=p['attributes'];col=acc(A['COLOR_0']).astype(np.float32)
      if col.shape[1]==4:col=col[:,:3]
      parts.append(dict(name=nd['name'],P=acc(A['POSITION']).astype(np.float64),N=acc(A['NORMAL']).astype(np.float64),C=col,I=acc(p['indices']).reshape(-1,3).astype(np.int32)))
  return parts
def rotx(P,ang,cy,cz):
  c,s=math.cos(ang),math.sin(ang);Q=P.copy();y=P[:,1]-cy;z=P[:,2]-cz;Q[:,1]=cy+y*c-z*s;Q[:,2]=cz+y*s+z*c;return Q
def pose(parts,flap):
  out=[]
  for p in parts:
    P,N=p['P'],p['N']
    if flap and p['name'] in('wing_L','wing_R'):
      sg=1 if p['name']=='wing_L' else -1;cy=.2
      P=rotx(P,-sg*flap,cy,0);N=rotx(N,-sg*flap,0,0)
    out.append((P,N,p['C'],p['I']))
  return out
def render(parts,alpha,pitch,K,SS,WL,tint=None):
  ca,sa,cp,sp=math.cos(alpha),math.sin(alpha),math.cos(pitch),math.sin(pitch)
  # light in (right, forward, up) ground frame: from upper left, slightly toward the viewer
  L=np.array([-.45,-.35,.82]);L/=np.linalg.norm(L)
  allV=[];allT=[];base=0
  for P,N,C,I in parts:
    def tf(Q):
      gr=Q[:,0]*ca-Q[:,2]*sa;gf=Q[:,0]*sa+Q[:,2]*ca;gu=Q[:,1];return gr,gf,gu
    gr,gf,gu=tf(P);nr,nf_,nu=tf(N);nl=np.sqrt(nr**2+nf_**2+nu**2)+1e-9;nr,nf_,nu=nr/nl,nf_/nl,nu/nl
    sx=gr;sy_up=gf*sp+gu*cp;d=gf*cp-gu*sp
    # view vector toward camera in ground frame: -(forward*cp - up*sp)
    vr,vf,vu=0,-cp,sp
    ndl=np.clip(nr*L[0]+nf_*L[1]+nu*L[2],0,1);hemi=.42+.22*(nu*.5+.5);rim=np.clip(1-np.abs(nr*vr+nf_*vf+nu*vu),0,1)**3
    hx,hf,hu=L[0]+vr,L[1]+vf,L[2]+vu;hl=math.sqrt(hx*hx+hf*hf+hu*hu);spec=np.clip((nr*hx+nf_*hf+nu*hu)/hl,0,1)**28
    col=C.copy()
    if tint is not None:col=col*0+np.array(tint,np.float32)*(col.mean(1,keepdims=True)/230.0)**.5*np.where(col.mean(1,keepdims=True)>150,1,0)+np.where(col.mean(1,keepdims=True)>150,0,col)
    lit=col*(hemi+.78*ndl)[:,None]+(255*(.22*spec+.10*rim))[:,None]
    V=np.stack([sx*K*SS,-sy_up*K*SS,d,lit[:,0],lit[:,1],lit[:,2],P[:,1]],1).astype(np.float32)
    allV.append(V);allT.append(I+base);base+=len(V)
  V=np.concatenate(allV);T=np.concatenate(allT).astype(np.int32)
  mn=V[:,:2].min(0);mx=V[:,:2].max(0);return V,T
def raster(V,T,ox,oy,W,H,WL,SS):
  V=V.copy();V[:,0]+=ox*SS;V[:,1]+=oy*SS
  fn=D+'/tmp.bin'
  with open(fn,'wb') as f:f.write(struct.pack('<ii',len(V),len(T)));f.write(V.tobytes());f.write(T.tobytes())
  r=subprocess.run([D+'/rast',fn,str(W*SS),str(H*SS),str(WL)],capture_output=True,check=True).stdout
  a=np.frombuffer(r,np.uint8).reshape(H*SS,W*SS,4).astype(np.float32)
  # premultiplied box downsample
  al=a[:,:,3:4]/255;pm=a[:,:,:3]*al
  pm=pm.reshape(H,SS,W,SS,3).mean((1,3));al=al.reshape(H,SS,W,SS,1).mean((1,3))
  rgb=np.where(al>1e-4,pm/np.maximum(al,1e-4),0)
  return np.concatenate([rgb,al*255],2).clip(0,255).astype(np.uint8)

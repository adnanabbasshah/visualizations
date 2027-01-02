import sys
import numpy as np
from PIL import Image
from rasterio.warp import reproject,Resampling
from rasterio.transform import from_origin,from_bounds
g=np.load('gr.npz');P=g['P'];A=g['A'];H,W=P.shape;K=4
U=lambda k:np.unpackbits(g['F'+k])[:H*K*W*K].reshape(H*K,W*K)
ks=['20220825_20220831','20220901_20220907','20220908_20220914','20220915_20220921','20220926_20221002','20221003_20221009','20221011_20221017','20221114_20221120']
a=U(ks[0]);last=a.copy()
for i,k in enumerate(ks[1:],2):last=np.where((a>0)&(U(k)>0),i,last).astype('u1')
B=np.stack([(last==i).reshape(H,K,W,K).mean((1,3)) for i in range(1,9)]).astype('f4')
F=B.sum(0);R=P*F*(A>0);print('people',R.sum()/1e6,'by last week',[round(float((P*b*(A>0)).sum()/1e6),2) for b in B],'max',R.max(),np.sort(R.ravel())[-5:])
for lab,s in (('Oct+',B[5:].sum(0)),('Nov',B[7])):print(lab,(P*s*(A>0)).sum()/1e6)
print('prov',[round(float(R[A==i].sum()/1e6),3) for i in range(1,10)])
wk=(B*np.arange(1,9)[:,None,None]).sum(0)/np.maximum(F,1e-6)
n=128;D=np.zeros((7*256,8*256),'f4')
for i in range(8):
  for j in range(7):
    q=np.array(Image.open(f'dem/{85+i}_{49+j}.png').convert('RGB')).astype('f4');D[j*256:j*256+256,i*256:i*256+256]=q[...,0]*256+q[...,1]+q[...,2]/256-32768
L=20037508.342789244;s=2*L/n
o=np.zeros((H,W),'f4');reproject(D,o,src_transform=from_bounds(-L+85*s,L-56*s,-L+93*s,L-49*s,2048,1792),src_crs='EPSG:3857',dst_transform=from_origin(-900000,850000,1000,1000),dst_crs='+proj=laea +lat_0=30.5 +lon_0=70 +datum=WGS84 +units=m',resampling=Resampling.average)
m=A>0;r,c=np.nonzero(m);print('dem',o[m].min(),o[m].max(),'box',r.min(),r.max(),c.min(),c.max())
np.savez_compressed('m.npz',R=R.astype('f4'),F=F,wk=wk.astype('f4'),B7=B[7],D=o,A=A)

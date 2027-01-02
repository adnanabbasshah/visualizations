import json,numpy as np
from scipy.ndimage import distance_transform_edt as edt
from collections import defaultdict
g=np.load('grid.npz');P=g['P'].astype(float);M=g['M'];F=np.load('F50.npy').astype(float)
d,(iy,ix)=edt(M==0,return_indices=True);N=np.where(d<=4,M[iy,ix],0)
C=json.load(open('com_risk.json'));bad=[c for c in C if c[2] is None];C=[c for c in C if c[2] is not None]
nm={};
for f in json.load(open('com.geojson',encoding='utf8'))['features']:
  p=f['properties'];nm[(p['name'].split('/')[0].lower().strip(),p['reg_istat_code_num'])]=p['com_istat_code_num']
have=set(np.unique(M));raw=P*F;K=int(N.max())+1
fl=N.ravel();sr=np.bincount(fl,raw.ravel(),K);sp=np.bincount(fl,P.ravel(),K)
sc=np.zeros(K);flat=np.zeros(K);miss=[];tot=0;got=0;cnt=defaultdict(float);reg=np.zeros(K,int)
for u,n,r,pop,p3,p2,ar,ak in C:
  p2=p2 or 0;tot+=p2;k=u if u in have else nm.get((n.split('/')[0].lower().strip(),r))
  if k is None or k not in have:
    if p2:miss.append((n,r,p2))
    continue
  reg[k]=r;cnt[k]+=p2
for k,p2 in cnt.items():
  if p2<=0:continue
  if sr[k]>=p2*.5:sc[k]=p2/sr[k]
  elif sp[k]>0:flat[k]=p2
out=raw*sc[N]
for k in np.nonzero(flat)[0]:
  m=N==k;w=P[m]*(F[m]+.02);out[m]=w/w.sum()*flat[k]
bad_k=np.unique(N[(out>P+.5)&(N>0)]);left=0
for k in bad_k:
  m=np.nonzero(N==k);p=P[m];x=out[m];T=x.sum();w=p*(F[m]+.02);x=np.minimum(x,p)
  for _ in range(60):
    r=T-x.sum()
    if r<.5:break
    o=x<p-1e-6
    if not o.any():break
    x[o]=np.minimum(x[o]+r*w[o]/w[o].sum(),p[o])
  left+=T-x.sum();x*=T/x.sum();out[m]=x
print('fixed municipalities',len(bad_k),'not placed',left)
print('failed calls',len(bad),'official',tot,'mapped',out.sum(),'missing',sum(m[2] for m in miss),miss[:15])
print('flat used',(flat>0).sum(),flat.sum(),'cells above pop',(out>P*1.05+1).sum(),(out-P).clip(0).sum())
print('max',out.max(),'cells>1',(out>1).sum());rs=sorted(((cnt[k],[c[1] for c in C if c[0]==k][:1]) for k in cnt),reverse=True)[:16];print(rs)
RG=reg[N];print('ER mapped',out[RG==8].sum())
pe=[c for c in C if c[1] in('Pescara','Palermo','Napoli','Milano','Genova','Venezia','Roma','Firenze','Bologna','Cagliari','Olbia','Messina','Bolzano/Bozen')];print([(c[1],c[5],round(out[N==c[0]].max()))for c in pe if (N==c[0]).any()])
big=np.argsort(out.ravel())[::-1][:12];print([(round(out.ravel()[i]),[c[1] for c in C if c[0]==N.ravel()[i]]) for i in big]);print('Sardinia',out[RG==20].sum())
np.savez_compressed('risk.npz',R=out.astype('f4'),M=M,N=N,F=F.astype('f4'),RG=RG)

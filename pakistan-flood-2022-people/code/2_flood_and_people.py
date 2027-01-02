import sys,os,json,zipfile,struct,glob,time;
import numpy as np,rasterio,cv2
from rasterio.warp import reproject,Resampling,transform
from rasterio.transform import from_origin
t0=time.time()
CRS='+proj=laea +lat_0=30.5 +lon_0=70 +datum=WGS84 +units=m';X0,Y0,NX,NY=-900000,850000,1800,1700
T=from_origin(X0,Y0,1000,1000);K=4
def px(a):
    x,y=transform('EPSG:4326',CRS,a[:,0].tolist(),a[:,1].tolist());return np.c_[(np.array(x)-X0)/1000*K-.5,(Y0-np.array(y))/1000*K-.5]
def rings(f):
    b=open(f,'rb').read();o=100;R=[]
    while o<len(b):
        n=struct.unpack('>i',b[o+4:o+8])[0]*2;q=b[o+8:o+8+n];o+=8+n
        if struct.unpack('<i',q[:4])[0]==0:continue
        h=struct.unpack('<i',q[:4])[0];d=2 if h in(5,15,25) else None
        a,p=struct.unpack('<ii',q[36:44]);P=list(struct.unpack(f'<{a}i',q[44:44+4*a]))+[p];C=np.frombuffer(q,'<f8',2*p,44+4*a).reshape(-1,2)
        R+=[C[P[i]:P[i+1]] for i in range(a)]
    return R
from rasterio.features import rasterize
TK=from_origin(X0,Y0,1000/K,1000/K)
def xy(a):
    x,y=transform('EPSG:4326',CRS,a[:,0].tolist(),a[:,1].tolist());return np.c_[x,y]
def rast(R):
    R=[r for r in R if len(r)>3]
    L=np.cumsum([0]+[len(r) for r in R]);P=xy(np.concatenate(R))
    return rasterize([({'type':'Polygon','coordinates':[P[L[i]:L[i+1]].tolist() for i in range(len(R))]},1)],out_shape=(NY*K,NX*K),transform=TK,dtype='uint8')
def frac(m):return cv2.resize(m.astype('f4'),(NX,NY),interpolation=cv2.INTER_AREA)
W=['20220712_20220721','20220825_20220831','20220901_20220907','20220908_20220914','20220915_20220921','20220926_20221002','20221003_20221009','20221011_20221017','20221114_20221120','20220701_20220831']
F={};C={}
for w in W:
    F[w]=rast(rings(f'unosat/VIIRS_{w}_FloodExtent_PAK.shp'));g=f'unosat/VIIRS_{w}_CloudObstruction_PAK.shp'
    C[w]=rast(rings(g)) if os.path.exists(g) else None
    print(w,'flood km2',F[w].sum()/K/K,'cloud',None if C[w] is None else C[w].sum()/K/K,round(time.time()-t0),flush=True)
def warp(f):
    with rasterio.open(f) as r:
        a=r.read(1).astype('f8');a[a<0]=0
        o=np.zeros((NY,NX),'f8');reproject(a,o,src_transform=r.transform,src_crs=r.crs,dst_transform=T,dst_crs=CRS,resampling=Resampling.sum);return o,a.sum()
P,t=warp('pop22.tif');print('pop',t,P.sum())
z=zipfile.ZipFile('pak_admin_boundaries.geojson.zip');g=json.loads(z.read('pak_admin1.geojson'));A=np.zeros((NY,NX),'u1')
for i,f in enumerate(g['features'],1):
    G=f['geometry'];PL=G['coordinates'] if G['type']=='MultiPolygon' else [G['coordinates']]
    m=rast([np.array(r)[:,:2] for p in PL for r in p]);m=m[K//2::K,K//2::K];A[m>0]=i;print(i,f['properties']['adm1_name'],m.sum(),round((P*(m>0)).sum()/1e6,2))
np.savez_compressed('gr.npz',P=P,A=A,**{'F'+w:np.packbits(F[w]) for w in W});np.savez_compressed('fr.npz',**{w:frac(F[w]) for w in W})
m=frac(F[W[-1]]);print('people Jul-Aug',(P*m).sum()/1e6,[(i,round((P*m*(A==i)).sum()/1e6,2)) for i in range(1,10)],round(time.time()-t0))

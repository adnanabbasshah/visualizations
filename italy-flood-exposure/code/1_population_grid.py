import os,urllib.request
for u,f in (("https://raw.githubusercontent.com/openpolis/geojson-italy/master/geojson/limits_IT_municipalities.geojson","com.geojson"),("https://data.worldpop.org/GIS/Population/Global_2015_2030/R2025A/2026/ITA/v1/1km_ua/constrained/ita_pop_2026_CN_1km_R2025A_UA_v1.tif","pop.tif")):
    if not os.path.exists(f):urllib.request.urlretrieve(u,f)
import json,numpy as np,rasterio
from rasterio.warp import reproject,Resampling,transform_geom
from rasterio.features import rasterize
from rasterio.transform import from_origin
G=json.load(open('com.geojson',encoding='utf8'))['features'];print(len(G))
T=from_origin(4060000,2680000,1000,1000);H,W=1270,1090
d=rasterio.open('pop.tif');a=d.read(1);a[a==d.nodata]=0
k=8;ys,xs=np.nonzero(a>0);v=a[ys,xs]/k/k
from rasterio.warp import transform
P=np.zeros((H,W))
o=(np.arange(k)+.5)/k
for oy in o:
  for ox in o:
    lon=d.bounds.left+(xs+ox)*d.res[0];lat=d.bounds.top-(ys+oy)*d.res[1]
    X,Y=transform('EPSG:4326','EPSG:3035',lon,lat);X=np.array(X);Y=np.array(Y)
    c=((X-4060000)/1000).astype(int);r=((2680000-Y)/1000).astype(int);ok=(c>=0)&(c<W)&(r>=0)&(r<H)
    np.add.at(P,(r[ok],c[ok]),v[ok])
print('pop',a.sum(),P.sum())
sh=[(transform_geom('EPSG:4326','EPSG:3035',f['geometry']),f['properties']['com_istat_code_num']) for f in G]
M=rasterize(sh,(H,W),transform=T,fill=0,dtype='int32')
r,c=np.nonzero(M);print('land',len(r),r.min(),r.max(),c.min(),c.max(),'pop off land',P[M==0].sum())
np.savez_compressed('grid.npz',P=P.astype('f4'),M=M)

import json,numpy as np
M=np.load('grid.npz')['M'];t=np.zeros(M.max()+1,int)
for f in json.load(open('com.geojson',encoding='utf8'))['features']:
  p=f['properties'];t[p['com_istat_code_num']]=p['reg_istat_code_num']
np.save('reg.npy',t[M].astype('u1'))

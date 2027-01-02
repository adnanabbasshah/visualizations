import os,urllib.request
os.makedirs('dem',exist_ok=True)
for x in range(66,71):
  for y in range(44,51):
    f=f'dem/{x}_{y}.png'
    if not os.path.exists(f):urllib.request.urlretrieve(f'https://s3.amazonaws.com/elevation-tiles-prod/terrarium/7/{x}/{y}.png',f)
import numpy as np;from PIL import Image
from rasterio.warp import reproject,Resampling
from rasterio.transform import from_origin,from_bounds
D=np.zeros((7*256,5*256),'f4')
for i,x in enumerate(range(66,71)):
  for j,y in enumerate(range(44,51)):
    a=np.array(Image.open(f'dem/{x}_{y}.png').convert('RGB')).astype('f4');D[j*256:j*256+256,i*256:i*256+256]=a[...,0]*256+a[...,1]+a[...,2]/256-32768
R=20037508.342789244;s=2*R/128
T=from_bounds(-R+66*s,R-51*s,-R+71*s,R-44*s,5*256,7*256)
o=np.zeros((1270,1090),'f4');reproject(D,o,src_transform=T,src_crs='EPSG:3857',dst_transform=from_origin(4060000,2680000,1000,1000),dst_crs='EPSG:3035',resampling=Resampling.average)
M=np.load('grid.npz')['M'];print(o[M>0].min(),o[M>0].max(),o[M>0].mean());np.save('dem.npy',o)

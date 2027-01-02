import urllib.request,io,concurrent.futures as cf,numpy as np;from PIL import Image
M=np.load('grid.npz')['M']
B="https://idrogeo.isprambiente.it/geoserver/idrogeo/wms?service=WMS&version=1.1.1&request=GetMap&format=image/png&transparent=true&srs=EPSG:3035&styles=&layers=idrogeo:pericolosita_idraulica_p2"
H,W=M.shape;F=np.zeros((1300,1100),'f4')
def g(rc):
    r,c=rc
    if not (M[r:r+100,c:c+100]>0).any():return 1
    x=4060000+c*1000;y=2680000-r*1000
    for k in range(4):
        try:
            a=np.array(Image.open(io.BytesIO(urllib.request.urlopen(f"{B}&bbox={x},{y-100000},{x+100000},{y}&width=2000&height=2000",timeout=60).read())).convert('RGBA')).astype('f4')
            v=a[...,3]/255*np.clip(a[...,1]/112,0,1);F[r:r+100,c:c+100]=v.reshape(100,20,100,20).mean((1,3));return 1
        except Exception as e:er=e
    print(rc,er);return 0
J=[(r,c) for r in range(0,1300,100) for c in range(0,1100,100)]
with cf.ThreadPoolExecutor(4) as e:print(sum(e.map(g,J)),len(J))
F=F[:H,:W];np.save('F50.npy',F);print('area',F[M>0].sum(),'official 30196')

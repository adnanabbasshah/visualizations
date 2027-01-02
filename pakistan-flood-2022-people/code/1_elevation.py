import urllib.request,os,concurrent.futures as cf,math
Z=7;n=2**Z
tx=lambda l:int((l+180)/360*n);ty=lambda a:int((1-math.asinh(math.tan(math.radians(a)))/math.pi)/2*n)
J=[(x,y) for x in range(tx(59.5),tx(81)+1) for y in range(ty(38.3),ty(22.8)+1)]
def g(p):
    f=f'dem/{p[0]}_{p[1]}.png'
    if os.path.exists(f):return 1
    for k in range(3):
        try:
            b=urllib.request.urlopen(f'https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{Z}/{p[0]}/{p[1]}.png',timeout=15).read();open(f,'wb').write(b);return 1
        except Exception as e:pass
    return 0
with cf.ThreadPoolExecutor(8) as e:print(sum(e.map(g,J)),len(J),J[0],J[-1])

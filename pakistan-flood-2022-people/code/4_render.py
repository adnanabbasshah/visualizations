import sys
import numpy as np,math,time,cv2,re
S=float(sys.argv[1]);OUT=sys.argv[2];SPP=int(sys.argv[3]);AZd=float(sys.argv[4]) if len(sys.argv)>4 else 35
q=np.load('m.npz');R=q['R'];F=q['F'];wk=q['wk'];D=q['D'];A=q['A'];H,W=R.shape;N=4
HM=float(sys.argv[5]) if len(sys.argv)>5 else 190/80000.
R4=R.reshape(H//N,N,W//N,N).sum((1,3));w4=(R*wk).reshape(H//N,N,W//N,N).sum((1,3))/np.maximum(R4,1e-6);print('max4',R4.max(),np.sort(R4.ravel())[-6:])
up=lambda a:np.repeat(np.repeat(a,N,0),N,1)
yy,xx=np.mgrid[:H,:W];pil=((yy%N)<3)&((xx%N)<3)&(up(R4)>=150)&(A>0)
pad=160;pd=lambda a:np.pad(a,pad)
land=pd((A>0).astype('f4'));Dm=pd(np.maximum(D,0)*(A>0));R4u=pd(up(R4)*pil);wu=pd(up(w4));Fp=pd(F);wkp=pd(wk);Ap=pd(A)
SLB=100.
base_h=SLB+cv2.GaussianBlur(Dm,(0,0),1.2)/1000*8
Z=np.where(land>0,base_h,0.);PZ=np.where(R4u>0,Z+R4u*HM,0);Z=np.maximum(Z,PZ).astype('f4')
hx=lambda h:np.array([int(h[i:i+2],16) for i in (1,3,5)])/255.
lin=lambda c:c**2.2
pal=['#f5b942','#f0c75a','#cdd078','#8fcb9a','#48b8a6','#1d9fa6','#0b7d92','#075a78'];C=np.array([lin(hx(c)) for c in pal])
pick=lambda v:np.stack([np.interp(v,np.arange(1,9),C[:,k]) for k in range(3)],-1)
gy,gx=np.gradient(cv2.GaussianBlur(Dm,(0,0),.8)/1000*3.2);sh=np.clip(1+(gx*.75+gy*.65)*.42,.55,1.25)
low,high=lin(hx('#f0e6d2')),lin(hx('#f7f5f0'));t=np.clip((Dm-2500)/3000,0,1)[...,None];mid=lin(hx('#e2d3b8'));t2=np.clip(Dm/1800,0,1)[...,None]
base=(low*(1-t2)+mid*t2)*(1-t)+high*t;base=base*sh[...,None]
f=np.clip(Fp,0,1)[...,None]*.62;base=base*(1-f)+pick(wkp)*f
import json
from collections import defaultdict

from rasterio.warp import transform
riv=np.zeros(land.shape,'u1')
for ft in json.load(open('rivers.json',encoding='utf8'))['features']:
    if ft['properties'].get('name')=='Indus' or ft['properties'].get('name_en')=='Indus':
        g=ft['geometry']
        for L in (g['coordinates'] if g['type']=='MultiLineString' else [g['coordinates']]):
            a=np.array(L)[:,:2];x,y=transform('EPSG:4326','+proj=laea +lat_0=30.5 +lon_0=70 +datum=WGS84 +units=m',a[:,0].tolist(),a[:,1].tolist())
            p=np.c_[(np.array(x)+900000)/1000+pad,(850000-np.array(y))/1000+pad];cv2.polylines(riv,[np.round(p*8).astype('i4')],False,255,5,cv2.LINE_AA,3)
rv=(riv/255.*(land>0))[...,None]*.9;print('river',(riv>0).sum());base=base*(1-rv)+lin(hx('#1f8fb0'))*rv
bd=np.zeros(Ap.shape,bool);A2=Ap
for dd in ((0,1),(1,0)):
    o_=np.roll(A2,dd,(0,1));bd|=(A2!=o_)&(A2>0)&(o_>0)
dis=((Ap==9)|(Ap==6))[...,None];base=np.where(dis,base*.35+.65*lin(hx('#eceae6')),base)
bk=np.zeros(Ap.shape,bool)
KS=np.isin(Ap,(6,9))
for dd in ((0,1),(1,0),(0,-1),(-1,0)):
    o_=np.roll(KS,dd,(0,1));oa=np.roll(Ap,dd,(0,1));bk|=(KS!=o_)&(Ap>0)&(oa>0)
bk=cv2.dilate(bk.astype('u1'),np.ones((2,2),'u1'))>0
base=np.where(bd[...,None],base*.66,base);base=np.where(bk[...,None],lin(hx('#9c4a3c')),base)
col=np.where((R4u>0)[...,None],pick(wu),base);col=np.where(land[...,None]>0,col,1.).astype('f4')
blur=cv2.GaussianBlur(Z,(0,0),5);ao=np.clip(1-.035*np.maximum(blur-Z,0),.5,1).astype('f4');isb=(R4u>0).astype('f4');bh=base_h.astype('f4')
from numba import njit,prange
@njit(fastmath=True)
def march(Z,x,y,z,dx,dy,dz,zmax):
    H,W=Z.shape;i=int(math.floor(x));j=int(math.floor(y));sx=1 if dx>0 else -1;sy=1 if dy>0 else -1
    tx=((i+(sx>0))-x)/dx if dx!=0 else 1e9;ty=((j+(sy>0))-y)/dy if dy!=0 else 1e9
    ax=abs(1/dx) if dx!=0 else 1e9;ay=abs(1/dy) if dy!=0 else 1e9;t=0.;side=0
    while True:
        tn=min(tx,ty)
        if 0<=i<W and 0<=j<H:
            h=Z[j,i];ze=z+dz*t
            if ze<h:return t,i,j,side
            if dz<0:
                tt=(h-z)/dz
                if tt<=tn:return tt,i,j,0
        if dz>0 and z+dz*t>zmax:return -1.,i,j,0
        if dz<0 and z+dz*t<-1:return -1.,i,j,0
        if tx<ty:t=tx;tx+=ax;i+=sx;side=1
        else:t=ty;ty+=ay;j+=sy;side=2
        if (sx>0 and i>=W) or (sx<0 and i<0) or (sy>0 and j>=H) or (sy<0 and j<0):return -1.,i,j,0
@njit(parallel=True,fastmath=True)
def render(Z,col,ao,isb,bh,land,w,h,S,cx,cy,e,az,spp,az_deg):
    im=np.ones((h,w,3),np.float32);zm=Z.max()
    ca,sa=math.cos(az),math.sin(az);rx,ry=ca,sa
    fx,fy=sa,-ca
    dx,dy,dz=fx*math.cos(e),fy*math.cos(e),-math.sin(e)
    for py in prange(h):
        for px in range(w):
            r=g=b=0.
            for s in range(spp):
                u=(px+(s*.618034+.3)%1-w/2)/S;v=(h/2-(py+(s+.5)/spp))/S
                x=cx+rx*u+fx*math.sin(e)*v-dx*1600;y=cy+ry*u+fy*math.sin(e)*v-dy*1600;z=math.cos(e)*v-dz*1600
                k=(zm+1-z)/dz;x+=dx*k;y+=dy*k;z=zm+1
                t,i,j,sd=march(Z,x,y,z,dx,dy,dz,zm)
                if t<0:r+=1;g+=1;b+=1;continue
                X=x+dx*t;Y=y+dy*t;Zz=z+dz*t
                q1=math.sin(px*12.9898+py*78.233)*43758.5453;q2=math.sin(px*39.346+py*11.135)*24634.6345;jx=(q1-math.floor(q1)+s*.7548777)%1.;jy=(q2-math.floor(q2)+s*.5698403)%1.
                A=math.radians(206+az_deg+15+12*(jx-.5));L=math.radians(36+9*(jy-.5))
                lx_,ly,lz=math.cos(A)*math.cos(L),math.sin(A)*math.cos(L),math.sin(L)
                if sd==0 or (isb[j,i]==0 and Zz>100.):nl=lz;ox,oy,oz=0,0,.01;amb=.50
                elif sd==1:
                    q_=-1. if dx>0 else 1.;nl=q_*lx_;ox,oy,oz=q_*.01,0,0;amb=.50
                else:
                    q_=-1. if dy>0 else 1.;nl=q_*ly;ox,oy,oz=0,q_*.01,0;amb=.42
                lit=0.
                if nl>0:
                    tt,_,_,_=march(Z,X+ox,Y+oy,Zz+oz,lx_,ly,lz,zm)
                    if tt<0:lit=nl
                gnd=land[j,i]==0
                if gnd:k_=1.
                else:
                    hh=min((Zz-bh[j,i])/12,1.) if sd>0 and isb[j,i]>0 else 1.
                    if sd>0 and isb[j,i]==0 and Zz>100.:sd=0;nl=lz;ox,oy,oz=0,0,.01;amb=.50;lit=.5
                    k_=(amb*(ao[j,i] if sd==0 else .55+.45*max(hh,0.))+.98*lit)
                sh_=1.-min(max(lit,0.)/.5,1.)
                c0=col[j,i,0];c1=col[j,i,1];c2=col[j,i,2]
                if sd>0 and Zz<=100.:
                    q3=Zz/100.+.035*math.sin(i*.045+j*.06)+.02*math.sin(i*.17-j*.13)
                    if q3>.84:c0,c1,c2=.58,.47,.30
                    elif q3>.80:c0,c1,c2=.80,.72,.54
                    elif q3>.52:c0,c1,c2=.40,.26,.145
                    elif q3>.48:c0,c1,c2=.66,.52,.34
                    elif q3>.2:c0,c1,c2=.235,.145,.085
                    else:c0,c1,c2=.10,.075,.06
                    k_=(.62 if sd==1 else .86)*(.8+.2*Zz/100.)
                r+=c0*k_*(1-.05*sh_);g+=c1*k_*(1-.02*sh_);b+=c2*k_*(1+.05*sh_)
            im[py,px,0]=r/spp;im[py,px,1]=g/spp;im[py,px,2]=b/spp
    return im
if len(sys.argv)>8:col=np.where(land[...,None]>0,0.,1.).astype('f4')
TL=64.
w,h=int(1080*S),int(1350*S);SC=S*float(sys.argv[6] if len(sys.argv)>6 else .74)
CX,CY=[float(v) for v in (sys.argv[7] if len(sys.argv)>7 else '900,850').split(',')]
if __name__=='__main__':
    t=time.time();im=render(Z,col,ao,isb,bh,land.astype('f4'),w,h,SC,pad+CX,pad+CY,math.radians(TL),math.radians(AZd),SPP,AZd);print('s',time.time()-t,im.shape)
    o=(np.clip(im,0,1)**(1/2.2)*255+.5).astype('u1');cv2.imwrite(OUT,o[...,::-1])

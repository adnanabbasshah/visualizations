import sys
import numpy as np,math,time
from numba import njit,prange
import cv2
q=np.load('risk.npz');R=q['R'];M=q['M'];F=q['F'];D=np.load('dem.npy');H,W=R.shape
pad=160
def pd(a):return np.pad(a,pad)
R,land,F,D=pd(R),pd((M>0).astype('f4')),pd(F),pd(D*(M>0))
S=float(sys.argv[1]);OUT=sys.argv[2];SPP=int(sys.argv[3])
HM=182/9000.
Z=np.where(land>0,7.0,0.)+np.where((R>=1)&(land>0),R*HM,0);Z=Z.astype('f4')
E0,AZ=math.radians(52),math.radians(float(sys.argv[4]) if len(sys.argv)>4 else -15)
def hx(h):return np.array([int(h[i:i+2],16) for i in (1,3,5)])/255.
def lin(c):return c**2.2
stops=[(1,'#c9e2e6'),(60,'#86c3d6'),(300,'#3593c4'),(1000,'#1767b0'),(2500,'#153f92'),(5000,'#172160'),(9000,'#0d0f34')]
lx=np.log([s[0] for s in stops]);cs=np.array([lin(hx(s[1])) for s in stops]);v=np.log(np.clip(R,1,9000));RG=pd(np.load('reg.npy').astype('i2'))
col=np.stack([np.interp(v,lx,cs[:,i]) for i in range(3)],-1)
gy,gx=np.gradient(D/1000*3.2);sh=np.clip(1+ (gx*.75+gy*.65)*.72,.52,1.28)
base=lin(hx('#efe8d9'))*sh[...,None];zone=lin(hx('#bcd9e2'))
f=np.clip(F*1.1,0,1)[...,None]*.85;base=base*(1-f)+zone*f
a=np.clip(R/12,0,1)[...,None]*(R>=1)[...,None];col=base*(1-a)+col*a
bd=np.zeros(RG.shape,bool)
for dd in ((0,1),(1,0)):
    o_=np.roll(RG,dd,(0,1));bd|=(RG!=o_)&(RG>0)&(o_>0)
bd&=(R<40);col=np.where(bd[...,None],col*.60,col)
col=np.where(land[...,None]>0,col,1.).astype('f4')
blur=cv2.GaussianBlur(Z,(0,0),5);ao=np.clip(1-.045*np.maximum(blur-Z,0),.45,1).astype('f4')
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
def render(Z,col,ao,w,h,S,cx,cy,e,az,spp):
    im=np.ones((h,w,3),np.float32);zm=Z.max()
    ca,sa=math.cos(az),math.sin(az);rx,ry=ca,sa
    fx,fy=sa,-ca
    dx,dy,dz=fx*math.cos(e),fy*math.cos(e),-math.sin(e)
    for py in prange(h):
        for px in range(w):
            r=g=b=0.
            for s in range(spp):
                u=(px+(s*.618034+.3)%1-w/2)/S;v=(h/2-(py+(s+.5)/spp))/S
                x=cx+rx*u+fx*math.sin(e)*v-dx*900;y=cy+ry*u+fy*math.sin(e)*v-dy*900;z=math.cos(e)*v-dz*900
                k=(zm+1-z)/dz;x+=dx*k;y+=dy*k;z=zm+1

                t,i,j,sd=march(Z,x,y,z,dx,dy,dz,zm)
                if t<0:r+=1;g+=1;b+=1;continue
                X=x+dx*t;Y=y+dy*t;Zz=z+dz*t
                q1=math.sin(px*12.9898+py*78.233)*43758.5453;q2=math.sin(px*39.346+py*11.135)*24634.6345;jx=(q1-math.floor(q1)+s*.7548777)%1.;jy=(q2-math.floor(q2)+s*.5698403)%1.
                A=math.radians(206+12*(jx-.5));L=math.radians(33+9*(jy-.5))
                lx_,ly,lz=math.cos(A)*math.cos(L),math.sin(A)*math.cos(L),math.sin(L)
                if sd==0:nl=lz;ox,oy,oz=0,0,.01;amb=.50
                elif sd==1:
                    q_=-1. if dx>0 else 1.;nl=q_*lx_;ox,oy,oz=q_*.01,0,0;amb=.34
                else:
                    q_=-1. if dy>0 else 1.;nl=q_*ly;ox,oy,oz=0,q_*.01,0;amb=.27
                lit=0.
                if nl>0:
                    tt,_,_,_=march(Z,X+ox,Y+oy,Zz+oz,lx_,ly,lz,zm)
                    if tt<0:lit=nl
                gnd=Z[j,i]==0
                if gnd:k_=1. if sd>0 else (.52+.48*min(lit/.5,1.))*(.3+.7*ao[j,i])
                else:
                    hh=min((Zz-7)/14,1.) if sd>0 and Z[j,i]>7.5 else 1.
                    k_=(amb*(ao[j,i] if sd==0 else .55+.45*max(hh,0.))+.98*lit)
                sh_=1.-min(max(lit,0.)/.5,1.)
                r+=col[j,i,0]*k_*(1-.05*sh_);g+=col[j,i,1]*k_*(1-.02*sh_);b+=col[j,i,2]*k_*(1+.05*sh_)
            im[py,px,0]=r/spp;im[py,px,1]=g/spp;im[py,px,2]=b/spp
    return im
w,h=int(1080*S/1.0),int(1350*S/1.0)
CX,CY=pad+505,pad+630
SC=S*1.03
if __name__=='__main__':
    t=time.time();im=render(Z,col,ao,w,h,SC,CX,CY,E0,AZ,SPP);print('s',time.time()-t,im.shape)
    o=(np.clip(im,0,1)**(1/2.2)*255+.5).astype('u1');cv2.imwrite(OUT,o[...,::-1])

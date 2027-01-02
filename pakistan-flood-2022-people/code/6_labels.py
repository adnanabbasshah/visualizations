import sys
import math,numpy as np;from PIL import Image,ImageDraw,ImageFont
from rasterio.warp import transform
SRC,OUT=sys.argv[1:3];im=Image.open(SRC).convert('RGB');im=Image.fromarray((np.asarray(im).astype('f4')*np.array([252,250,246],'f4')/255+.5).astype('u1'));im=im.resize((im.width*2,im.height*2),Image.LANCZOS);W,H=im.size;k=W/1080
AZ,SCL,CX,CY,HM=.7,.555,905,850,.0031
SC=k*SCL;E,A=math.radians(64),math.radians(AZ);q=np.load('m.npz');D=q['D'];R=q['R'];R4=R.reshape(425,4,450,4).sum((1,3))
def pj(lon,lat,top=False):
    X,Y=transform('EPSG:4326','+proj=laea +lat_0=30.5 +lon_0=70 +datum=WGS84 +units=m',[lon],[lat]);x=(X[0]+900000)/1000;y=(850000-Y[0])/1000
    z=100+max(D[int(y),int(x)],0)/1000*8
    if top:
        a,b=int(y)//4,int(x)//4;s=R4[a-4:a+5,b-4:b+5];i,j=np.unravel_index(s.argmax(),s.shape);x=(b-4+j)*4+1.5;y=(a-4+i)*4+1.5;z=100+s.max()*HM;print('top',s.max())
    X,Y=x-CX,y-CY;u=X*math.cos(A)+Y*math.sin(A);f=X*math.sin(A)-Y*math.cos(A);return W/2+u*SC,H/2-(f*math.sin(E)+z*math.cos(E))*SC
F='C:/Windows/Fonts/';ft=lambda n,s:ImageFont.truetype(F+n,int(s*k));B='palab.ttf';N='pala.ttf';IT='palai.ttf'
d=ImageDraw.Draw(im);INK=(24,28,34);MUT=(98,104,112);BL=(7,90,120);L=58*k
d.text((L,44*k),"Where the water stayed",font=ft(B,46),fill=INK)
d.text((L,111*k),"Pakistan, 2022. Each column is the number of people who lived\nwhere the flood stood in late August. Colour shows how long it stayed.",font=ft(N,19),fill=MUT,spacing=7*k)
def lab(n,lon,lat,lx,ly,an,big=0,top=False,sub=None):
    x,y=pj(lon,lat,top);f=ft(B,22 if big else 17);tx,ty=lx*k,ly*k;b=d.textbbox((tx,ty),n,font=f,anchor=an)
    px=b[2]+6*k if x>b[2] else (b[0]-6*k if x<b[0] else (b[0]+b[2])/2);py=(b[1]+b[3])/2 if (x>b[2] or x<b[0]) else (b[3]+5*k if y>b[3] else b[1]-5*k)
    d.line((px,py,x,y),fill=(60,66,74),width=max(1,int(1.1*k)));r=2.6*k;d.ellipse((x-r,y-r,x+r,y+r),fill=(252,250,246),outline=INK,width=max(1,int(k)));d.text((tx,ty),n,font=f,fill=INK,anchor=an)
    if sub:d.text((b[0] if an[0]=='l' else b[2],b[3]+5*k),sub,font=ft(N,15.5),fill=MUT,anchor='la' if an[0]=='l' else 'ra')
LB=eval(open('labels.txt',encoding='utf8').read())
for l in LB:lab(*l)
x,y=pj(76.6,33.55);f=ft('palabi.ttf',14.5);d.multiline_text((x,y),"Jammu and Kashmir\n(disputed territory)",font=f,fill=(58,50,48),anchor='mm',align='center',spacing=3*k,stroke_width=int(3*k),stroke_fill=(244,242,238))
tx,ty=L,262*k
d.text((tx,ty),"21.8 million",font=ft(B,54),fill=BL);d.text((tx,ty+66*k),"people lived where the\nwater stood, 25 to 31\nAugust 2022",font=ft(N,20),fill=INK,spacing=6*k)
pal=['#f5b942','#f0c75a','#cdd078','#8fcb9a','#48b8a6','#1d9fa6','#0b7d92','#075a78'];hx=lambda h:np.array([int(h[i:i+2],16) for i in (1,3,5)],float)
x0,y0,w_,h_=760*k,1052*k,262*k,12*k
for i in range(int(w_)):
    v=i/w_*7;a=int(min(v,6));c=hx(pal[a])+(hx(pal[a+1])-hx(pal[a]))*(v-a);d.line((x0+i,y0,x0+i,y0+h_),fill=tuple(c.astype(int)))
d.text((x0,y0-26*k),"Water last seen",font=ft(B,16),fill=INK)
for t,v,a in (("Aug",0,'la'),("Sep",.29,'ma'),("Oct",.71,'ma'),("Nov",1,'ra')):d.text((x0+w_*v,y0+h_+6*k),t,font=ft(N,14.5),fill=MUT,anchor=a)
def bar(x,y,v):
    z=v*HM*math.cos(E)*SC;w=3.2*k;c=hx('#1d9fa6');d.rectangle((x-w,y-z,x+w*.4,y),fill=tuple((c*.95).astype(int)));d.rectangle((x+w*.4,y-z,x+w,y),fill=tuple((c*.66).astype(int)));d.rectangle((x-w,y-z-1.5*k,x+w,y-z),fill=tuple((c+(255-c)*.35).astype(int)))
for x,v,t in ((790,10000,"10,000"),(891,40000,"40,000"),(992,80000,"80,000")):bar(x*k,965*k,v);d.text((x*k,971*k),t,font=ft(N,14.5),fill=INK,anchor='ma')
d.text((891*k,991*k),'people per column',font=ft(N,14.5),fill=MUT,anchor='ma')
y=1186*k;d.line((L,y,W-L,y),fill=(196,196,192),width=max(1,int(k)))
def st(x,n,t,a='l'):
    f=ft(B,38);g=ft(N,16.5);w=d.textlength(n,font=f)
    if a=='r':x=W/k-58-(w+12*k+max(d.textlength(q,font=g) for q in t.split('\n')))/k
    d.text((x*k,1196*k),n,font=f,fill=BL);d.text((x*k+w+12*k,1201*k),t,font=g,fill=INK,spacing=4*k)
st(58,"77%","of these people\nlived in Sindh");st(330,"69,000 km\u00b2","under water\nin that week");st(0,"5.7 million","lived where water was\nstill there in November",'r')
d.text((L,1264*k),"Each column covers 4 by 4 km. Flood: UNOSAT, weekly satellite maps from VIIRS, 25 August to 20 November 2022. Water under cloud or dense crops can be missed.\nPeople: WorldPop 2022 estimate, not a count of people affected. No data shown for Jammu and Kashmir; its final status is not agreed.\nData source: UNOSAT, WorldPop R2025A, OCHA, Natural Earth, Terrain Tiles",font=ft(N,12.6),fill=MUT,spacing=4*k)
d.text((W-L,1292.5*k),'Cartography: Adnan Abbas Shah',font=ft(N,12.6),fill=(128,133,138),anchor='ra')
from PIL.PngImagePlugin import PngInfo
mt=PngInfo();mt.add_text('Author','Adnan Abbas Shah');mt.add_text('Copyright','Adnan Abbas Shah, 2027')
im.resize((W//2,H//2),Image.LANCZOS).save(OUT,pnginfo=mt)

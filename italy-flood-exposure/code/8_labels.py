import sys
import math,numpy as np;from PIL import Image,ImageDraw,ImageFont
from rasterio.warp import transform
SRC,OUT=sys.argv[1],sys.argv[2];im=Image.open(SRC).convert('RGB');im=Image.fromarray((np.asarray(im).astype('f4')*np.array([252,250,246],'f4')/255+.5).astype('u1'));im=im.resize((im.width*2,im.height*2),Image.LANCZOS);W,H=im.size;k=W/1080
SC=k*1.03;CX,CY=665,790;E,A=math.radians(52),math.radians(-15)
R=np.pad(np.load('risk.npz')['R'],160);M=np.pad(np.load('risk.npz')['M'],160)
def pj(lon,lat,top=False,srch=6):
    X,Y=transform('EPSG:4326','EPSG:3035',[lon],[lat]);x=(X[0]-4060000)/1000+160;y=(2680000-Y[0])/1000+160;z=7
    if top:
        i,j=int(x),int(y);s=R[j-srch:j+srch+1,i-srch:i+srch+1];a,b=np.unravel_index(s.argmax(),s.shape);x=i-srch+b+.5;y=j-srch+a+.5;z=7+s.max()*182/9000
    X,Y=x-CX,y-CY;u=X*math.cos(A)+Y*math.sin(A);f=X*math.sin(A)-Y*math.cos(A)
    return W/2+u*SC,H/2-(f*math.sin(E)+z*math.cos(E))*SC
F='C:/Windows/Fonts/';ft=lambda n,s:ImageFont.truetype(F+n,int(s*k))
d=ImageDraw.Draw(im);INK=(24,28,34);MUT=(98,104,112);BL=(28,77,150)
L=58*k
d.text((L,44*k),"Where floods could reach people in Italy",font=ft('palab.ttf',44),fill=INK)
d.text((L,110*k),"Each column is one square kilometre. The taller and darker it is,\nthe more people live there in an official flood zone.",font=ft('pala.ttf',19),fill=MUT,spacing=7*k)
C=eval(open('labels.txt',encoding='utf8').read())
for n,lon,lat,lx,ly,an,big,top in C:
    x,y=pj(lon,lat,top);f=ft('palab.ttf',22 if big else 17);tx,ty=lx*k,ly*k
    b=d.textbbox((tx,ty),n,font=f,anchor=an)
    px=b[2]+6*k if x>b[2] else (b[0]-6*k if x<b[0] else (b[0]+b[2])/2);py=(b[1]+b[3])/2 if (x>b[2] or x<b[0]) else (b[3]+5*k if y>b[3] else b[1]-5*k)
    d.line((px,py,x,y),fill=(60,66,74),width=max(1,int(1.1*k)));r=2.6*k;d.ellipse((x-r,y-r,x+r,y+r),fill=(252,250,246),outline=INK,width=max(1,int(k)))
    d.text((tx,ty),n,font=f,fill=INK,anchor=an)
d.text((L,962*k),"6.8 million",font=ft('palab.ttf',60),fill=BL)
d.text((L,1036*k),"people live in these zones,\n11.5% of the population",font=ft('pala.ttf',22),fill=INK,spacing=6*k)
x0,y0=pj(12.05,44.33);tx,ty=772*k,420*k
d.line((tx-7*k,ty,x0,y0),fill=BL,width=int(1.6*k));r=3.4*k;d.ellipse((x0-r,y0-r,x0+r,y0+r),fill=(252,250,246),outline=BL,width=int(1.6*k))
d.text((tx,ty-3*k),"Emilia-Romagna",font=ft('palab.ttf',23),fill=BL,anchor='lm');d.text((tx,ty+21*k),"2.7 million people at risk",font=ft('pala.ttf',17),fill=INK,anchor='lm')
def bar(x,y,v):
    z=v*182/9000*math.cos(E)*SC;w=6*k;q=3*k;t=np.interp(math.log(v),[math.log(a) for a in (1,60,300,1000,2500,5000,9000)],range(7));cs=[(201,226,230),(134,195,214),(53,147,196),(23,103,176),(21,63,146),(23,33,96),(13,15,52)]
    c0=np.array(cs[int(min(t,5))]);c1=np.array(cs[int(min(t,5))+1]);c_=c0+(c1-c0)*(t-min(int(t),5))
    d.rectangle((x-w,y-z,x+w*.35,y),fill=tuple((c_*.92).astype(int)));d.polygon([(x+w*.35,y),(x+w,y-q),(x+w,y-z-q),(x+w*.35,y-z)],fill=tuple((c_*.66).astype(int)));d.polygon([(x-w,y-z),(x-w*.35,y-z-q),(x+w,y-z-q),(x+w*.35,y-z)],fill=tuple((c_+(255-c_)*.28).astype(int)))
ky=672*k
for x,v,t in ((880,1000,"1,000"),(940,4000,"4,000"),(1000,9000,"9,000")):
    bar(x*k,ky,v);d.text((x*k,ky+9*k),t,font=ft('pala.ttf',15),fill=INK,anchor='ma')
d.text((940*k,ky+30*k),"people at risk per km\u00b2",font=ft('pala.ttf',15),fill=MUT,anchor='ma')
y=1186*k;d.line((L,y,W-L,y),fill=(196,196,192),width=max(1,int(k)))
def st(x,n,t,a='l'):
    f=ft('palab.ttf',38);g=ft('pala.ttf',16.5);w=d.textlength(n,font=f)
    if a=='r':x=W/k-58-(w+12*k+max(d.textlength(q,font=g) for q in t.split('\n')))/k
    d.text((x*k,1196*k),n,font=f,fill=BL);d.text((x*k+w+12*k,1201*k),t,font=g,fill=INK,spacing=4*k)
st(58,"40%","of them live in just one\nregion, Emilia-Romagna");st(385,"62%","of that region's people\nlive in a flood zone");st(0,"938,000","people in Tuscany,\nthe second highest",'r')
d.text((L,1264*k),"Flood zone: ISPRA medium hazard (P2), a flood expected about once in 100 to 200 years. Basin authorities map zones separately, so regions are not fully comparable.\nTotals: ISPRA, 2021 population. Within each municipality, columns follow WorldPop 2026.\nData source: ISPRA IdroGEO, WorldPop R2025A, ISTAT, Terrain Tiles",font=ft('pala.ttf',12.6),fill=MUT,spacing=4*k)
d.text((W-L,1292.5*k),'Cartography: Adnan Abbas Shah',font=ft('pala.ttf',12.6),fill=(128,133,138),anchor='ra')
from PIL.PngImagePlugin import PngInfo
mt=PngInfo();mt.add_text('Author','Adnan Abbas Shah');mt.add_text('Copyright','Adnan Abbas Shah, 2027')
im=im.resize((W//2,H//2),Image.LANCZOS);im.save(OUT,pnginfo=mt)

import sys
import cv2,numpy as np
i=cv2.imread(sys.argv[1]).astype('f4');m=cv2.imread(sys.argv[2],0);h,w=m.shape;k=w/1080
land=(m<250).astype('f4');land=cv2.morphologyEx(land,cv2.MORPH_CLOSE,np.ones((3,3)))
n,l,st,_=cv2.connectedComponentsWithStats(land.astype('u1'))
bad=[q for q in range(1,n) if st[q,1]>.79*h or st[q,4]<12*k*k]
land[np.isin(l,bad)]=0
q=int(5*k)|1;land=cv2.morphologyEx(land,cv2.MORPH_OPEN,np.ones((q,q)));land=cv2.erode(land,np.ones((3,3)))
def sf(dx,dy,s,a):
    M=np.float32([[1,0,dx*k],[0,1,dy*k]]);return a*cv2.GaussianBlur(cv2.warpAffine(land,M,(w,h)),(0,0),s*k)
s=1-(1-sf(10,46,20,.34))*(1-sf(4,20,7,.22))
bg=np.full((h,w,3),255.,'f4');sc=np.array([92,74,66],'f4');bg=bg*(1-s[...,None])+sc*s[...,None]
a=cv2.GaussianBlur(land,(0,0),.5)[...,None]*(land[...,None]>0)
cv2.imwrite(sys.argv[3],(i*a+bg*(1-a)).clip(0,255).astype('u1'))

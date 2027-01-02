import cv2,numpy as np
i=cv2.imread('render.png').astype('f4');h,w=i.shape[:2]
i[int(h*.874):]=255
mx=i.max(2);mn=i.min(2)
land=((mx-mn>14)|(mx<140)).astype('u1')
n,l,s,_=cv2.connectedComponentsWithStats(land);land=(s[l,4]>25)&(l>0)
land=cv2.dilate(land.astype('u1'),np.ones((5,5),'u1'))
sea=(1-land).astype('f4')
def b(x,k):return cv2.GaussianBlur(x,(0,0),k)
d=b(sea,5)+1e-4;bl=np.dstack([b(i[...,c]*sea,5)/d for c in range(3)])
a=cv2.GaussianBlur(sea,(0,0),1)[...,None]*sea[...,None]
o=i*(1-a)+bl*a
cv2.imwrite('render_soft.png',o.clip(0,255).astype('u1'))

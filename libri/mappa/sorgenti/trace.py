import numpy as np, cv2
from PIL import Image
S=2
CX,CY=1743.5*S,1757.0*S
im=np.array(Image.open('/tmp/work/m2_7000.png').convert('RGB')).astype(np.int16)
r,g,b=im[...,0],im[...,1],im[...,2]
H,W=r.shape
mx=np.maximum(np.maximum(r,g),b)
ocean=(b>r+40)&(b>g+10)
light=(r>185)&(g>185)&(b>185)
grey=(abs(r-g)<18)&(abs(g-b)<22)&(r>90)&(r<=185)
forest=(g>r+25)&(g>b+5)&(r+g+b<330)
dark=(mx<80)&~ocean
teal=(g>130)&(b>120)&(r<130)&(abs(g-b)<70)&~ocean
yy,xx=np.mgrid[0:H,0:W]
d=np.hypot(xx-CX,yy-CY)/S
ang=(np.degrees(np.arctan2(xx-CX,-(yy-CY)))+360)%360
k=lambda n: cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(n,n))
# ice wall first
ice=((light|grey)&(d>425)&(d<505)).astype(np.uint8)
ice=cv2.morphologyEx(ice,cv2.MORPH_OPEN,k(7)); ice=cv2.morphologyEx(ice,cv2.MORPH_CLOSE,k(9))
n,lab,st,_=cv2.connectedComponentsWithStats(ice,8); keep=np.zeros(n,bool); keep[1:]=st[1:,cv2.CC_STAT_AREA]>=3000; ice=keep[lab].astype(np.uint8)
# class map: 0 sea 1 land 255 unknown(text)
cls=np.where(ocean,0,1).astype(np.uint8)
txt=(light|dark|teal)&(d>505)&(d<1500)
txt|=(d<505)&(d>425)&~(ice>0)&~ocean   # labels near wall
abys=(ang>116)&(ang<159)&(d>=1440)
cls[abys&(light|dark)]=0
txt=cv2.dilate(txt.astype(np.uint8),k(3))>0
cls[txt]=255
known=(cls!=255).astype(np.uint8)
dist,labels=cv2.distanceTransformWithLabels(1-known,cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL)
# map label -> class of that zero pixel
zy,zx=np.nonzero(known==1)  # order: labels enumerate zero pixels in raster order
lut=np.zeros(labels.max()+1,np.uint8); lut[1:len(zy)+1]=cls[zy,zx]
fill=lut[labels]
cls=np.where(cls==255,fill,cls)
frame=(xx<55*S)|(xx>3455*S)|(yy<55*S)|(yy>3480*S)
ns=((cls==1)|frame).astype(np.uint8)
ns=cv2.morphologyEx(ns,cv2.MORPH_OPEN,k(7)); ns=cv2.morphologyEx(ns,cv2.MORPH_CLOSE,k(5))
n,lab,st,_=cv2.connectedComponentsWithStats(ns,8); keep=np.zeros(n,bool); keep[1:]=st[1:,cv2.CC_STAT_AREA]>=350; ns=keep[lab].astype(np.uint8)
inv=1-ns; n,lab,st,_=cv2.connectedComponentsWithStats(inv,8); small=np.zeros(n,bool); small[1:]=st[1:,cv2.CC_STAT_AREA]<250; ns[small[lab]]=1
ns[d<430]=0
land=ns.copy(); land[ice>0]=0
mtn=((grey|light)&(land>0)&(d>505)&(d<1500)).astype(np.uint8); mtn=cv2.morphologyEx(mtn,cv2.MORPH_OPEN,k(11))
fo=(forest&(land>0)&(d<1500)).astype(np.uint8); fo=cv2.morphologyEx(fo,cv2.MORPH_OPEN,k(11))
np.savez_compressed('/tmp/work/masks.npz',land=land,ice=ice,mtn=mtn,forest=fo)
vis=np.full((H,W,3),(200,215,225),np.uint8)
vis[land>0]=(235,222,190); vis[mtn>0]=(150,140,120); vis[fo>0]=(120,150,100); vis[ice>0]=(255,255,255)
Image.fromarray(vis).resize((1750,1768)).save('/tmp/work/trace_vis.png')
Image.fromarray(vis[600:2200,1000:2600]).save('/tmp/work/trace_zoom.png')

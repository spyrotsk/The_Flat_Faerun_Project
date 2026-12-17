# vectorize masks -> pickle of path strings (SVG units)
import numpy as np, cv2, json, pickle
S=2; CX,CY=1743.5*S,1757.0*S
F=5000/3480.0; MX,MY=5150,5850
m=np.load('/tmp/work/masks.npz'); land=m['land'].copy(); ice=m['ice'].copy(); mtn=m['mtn'].copy(); fo=m['forest'].copy()
H,W=land.shape
yy,xx=np.mgrid[0:H,0:W]; d=np.hypot(xx-CX,yy-CY)/S
ang=(np.degrees(np.arctan2(xx-CX,-(yy-CY)))+360)%360
ang=(ang+1.8*np.sin(d/55.0)+0.9*np.sin(d/21.0+1.3))%360
k=lambda n: cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(n,n))
# remove storm junk in abyssal sector
land[(ang>118)&(ang<157)&(d>1490)]=0
# fill holes in ice
inv=(1-ice).astype(np.uint8); n,lab,st,_=cv2.connectedComponentsWithStats(inv,4)
small=np.zeros(n,bool); small[1:]=st[1:,cv2.CC_STAT_AREA]<20000; ice[small[lab]]=1
mtn=cv2.morphologyEx(mtn,cv2.MORPH_CLOSE,k(15)); mtn&=land
R=1490
inner=(land>0)&(d<R)
outer=(land>0)&(d>=R)
def chaikin(p,it=1):
    for _ in range(it):
        q=np.roll(p,-1,axis=0)
        p=np.stack([0.75*p+0.25*q,0.25*p+0.75*q],1).reshape(-1,2)
    return p
def to_path(mask,eps=1.2,minarea=60,smooth=1):
    cs,hier=cv2.findContours(mask.astype(np.uint8),cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE)
    out=[]
    for c in cs:
        if abs(cv2.contourArea(c))<minarea: continue
        a=cv2.approxPolyDP(c,eps,True).reshape(-1,2).astype(float)
        if len(a)<3: continue
        a=chaikin(a,smooth)
        X=MX+(a[:,0]-CX)*F; Y=MY+(a[:,1]-CY)*F
        pts=' '.join(f'{x:.1f},{y:.1f}' for x,y in zip(X,Y))
        out.append('M'+pts+'Z')
    return ''.join(out)
sectors={'titanic':(343,13),'frozen':(13,75),'volcanic':(75,116),'sunken':(159,195),'scorched':(195,253),'irradiated':(253,289),'asgard':(289,343)}
res={}
res['land']=to_path(inner)
res['ice']=to_path(ice>0,eps=1.5,minarea=500)
res['mtn']=to_path(mtn>0,eps=1.5,minarea=200)
for kname,(a0,a1) in sectors.items():
    sel=((ang>=a0)|(ang<a1)) if a0>a1 else ((ang>=a0)&(ang<a1))
    res['w_'+kname]=to_path(outer&sel,eps=2.0,minarea=400)
# glyph sample points
rng=np.random.default_rng(7)
def sample(mask,step):
    pts=[]
    for y in range(0,H,step):
        for x in range(0,W,step):
            jx=x+rng.integers(-step//3,step//3+1); jy=y+rng.integers(-step//3,step//3+1)
            if 0<=jx<W and 0<=jy<H and mask[jy,jx]: pts.append((MX+(jx-CX)*F,MY+(jy-CY)*F))
    return pts
er=cv2.erode(mtn,k(9))
res['mtn_pts']=sample(er>0,16)
res['fo_pts']=sample(cv2.erode(fo,k(5))>0,12)
for kk,v in res.items(): print(kk, len(v))
pickle.dump(res,open('/tmp/work/vec.pkl','wb'))

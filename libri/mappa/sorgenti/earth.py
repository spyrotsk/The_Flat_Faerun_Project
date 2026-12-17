import json, numpy as np, pickle
from shapely.geometry import shape, Polygon, MultiPolygon, box
from shapely.ops import unary_union
S=2; CX,CY=1743.5*S,1757.0*S
F=5000/3480.0; MX,MY=5150,5850
K=2.76*S*F; ROT=0.5
def proj(lon,lat):
    rho=(90-np.asarray(lat))*K; th=np.radians(np.asarray(lon)+ROT)
    return MX+rho*np.sin(th), MY+rho*np.cos(th)
def geom_path(g, minarea=0.0, tol=0.0):
    polys=[g] if g.geom_type=='Polygon' else list(g.geoms)
    out=[]
    for p in polys:
        if p.area<minarea: continue
        for ring in [p.exterior]+list(p.interiors):
            a=np.array(ring.coords)
            if a[:,1].min()<-62: continue
            # densify long segments for projection
            x,y=proj(a[:,0],a[:,1])
            pts=np.c_[x,y]
            # drop near-duplicate pts (<1.2 unit)
            keep=[0]
            for i in range(1,len(pts)):
                if np.hypot(*(pts[i]-pts[keep[-1]]))>=1.2: keep.append(i)
            pts=pts[keep]
            if len(pts)<3: continue
            out.append('M'+' '.join(f'{px:.1f},{py:.1f}' for px,py in pts)+'Z')
    return ''.join(out)
res={}
gj=json.load(open('/tmp/ne/ne_10m_land.geojson'))
paths=[]
for f in gj['features']:
    g=shape(f['geometry'])
    if g.bounds[3]<-60: continue
    g=g.intersection(box(-180,-60,180,90))
    if g.is_empty: continue
    paths.append(geom_path(g,minarea=0.002))
res['earth']=''.join(paths)
lk=json.load(open('/tmp/ne/ne_50m_lakes.geojson'))
res['lakes']=''.join(geom_path(shape(f['geometry']),minarea=0.3) for f in lk['features'])
rv=json.load(open('/tmp/ne/ne_50m_rivers_lake_centerlines.geojson'))
rp=[]
for f in rv['features']:
    if f['properties'].get('scalerank',9)>3: continue
    g=shape(f['geometry']); ls=[g] if g.geom_type=='LineString' else list(g.geoms)
    for l in ls:
        a=np.array(l.coords); x,y=proj(a[:,0],a[:,1])
        rp.append('M'+' '.join(f'{px:.1f},{py:.1f}' for px,py in zip(x,y)))
res['rivers']=''.join(rp)
for k,v in res.items(): print(k,len(v))
pickle.dump(res,open('/tmp/work/earth.pkl','wb'))
# helper print for city coords
for n,(lo,la) in {'London':(-0.13,51.5),'Paris':(2.35,48.86),'Vienna':(16.37,48.21),'Portsmouth':(-1.09,50.8)}.items():
    print(n,proj(lo,la))

import pickle, math, base64, sys, html
sys.path.insert(0,'/tmp/mapgen')
from labels import LANDS, OCEANS, GATES
LANG=sys.argv[1] if len(sys.argv)>1 else 'it'
OUT=sys.argv[2] if len(sys.argv)>2 else f'/tmp/mapgen/map_{LANG}.svg'
EMBED = '--embed' in sys.argv
V=pickle.load(open('/tmp/work/vec.pkl','rb')); E=pickle.load(open('/tmp/work/earth.pkl','rb'))
S=2; CX,CY=1743.5*S,1757.0*S; F=5000/3480.0; MX,MY=5150,5850
def P(x,y): return MX+(x*S-CX)*F, MY+(y*S-CY)*F      # 3500-coords -> svg
def RR(r): return r*S*F                                  # 3500 radius -> svg
W,H=14000,11000
T=lambda it,en: it if LANG=='it' else en
esc=lambda s: html.escape(s,quote=True)
o=[]
a=o.append
# ---------- palette
PAPER='#f3e7c9'; PAPER2='#e6d3a8'; INK='#4a3826'; INK2='#6b5640'
SEA1='#d3e3dc'; SEA2='#b2cbc8'; SEA3='#8fb0b3'; SEAINK='#5f8790'
LAND='#efe1b8'
WASTE={'titanic':('#a9bf94','#5f7a4f'),'frozen':('#eef3f2','#8fa9b3'),'volcanic':('#c99a83','#7a3f2c'),
       'sunken':('#b3c19c','#5d7350'),'scorched':('#eedfa8','#a58a4f'),'irradiated':('#c9cf8e','#6f7a2e'),'asgard':('#e3cfd1','#8b6b72')}
ROUTE={'P':'#9b2d20','W':'#2f5f80','B':'#1f1a17'}
FONT_T="Cinzel, 'Cinzel Decorative', serif"
FONT_B="'IM FELL English', 'IM Fell English', Georgia, serif"
# ---------- header/defs
a(f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{H}" viewBox="0 0 {W} {H}">')
a('<title>The Flat Faerûn Project — '+T('Il Mondo oltre il Muro di Ghiaccio','The World Beyond the Ice Wall')+'</title>')
a('<defs>')
if EMBED:
    css=''
    for fam,fn,st,wt in [('Cinzel','/tmp/fonts/Cinzel%5Bwght%5D.ttf','normal','400 900'),('IM FELL English','/tmp/fonts/IMFeENrm28P.ttf','normal','400'),('IM FELL English','/tmp/fonts/IMFeENit28P.ttf','italic','400')]:
        b=base64.b64encode(open(fn,'rb').read()).decode()
        css+=f"@font-face{{font-family:'{fam}';font-style:{st};font-weight:{wt};src:url(data:font/ttf;base64,{b}) format('truetype');}}\n"
    a(f'<style>{css}</style>')
a(f'''<radialGradient id="gSea" gradientUnits="userSpaceOnUse" cx="{MX}" cy="{MY}" r="{RR(1750)}">
 <stop offset="0" stop-color="{SEA1}"/><stop offset="0.27" stop-color="#cadfd8"/><stop offset="0.52" stop-color="{SEA2}"/><stop offset="0.85" stop-color="#a3c0bf"/><stop offset="1" stop-color="{SEA3}"/></radialGradient>
<radialGradient id="gLand" gradientUnits="userSpaceOnUse" cx="{MX}" cy="{MY}" r="{RR(1500)}">
 <stop offset="0" stop-color="#f4e8c6"/><stop offset="0.3" stop-color="#f1e2b8"/><stop offset="0.31" stop-color="#eedcac"/><stop offset="0.6" stop-color="#ead7a6"/><stop offset="0.61" stop-color="#e5d8ae"/><stop offset="1" stop-color="#dccfa4"/></radialGradient>
<radialGradient id="gPaper" gradientUnits="userSpaceOnUse" cx="{W/2}" cy="{H/2}" r="{W*0.62}">
 <stop offset="0" stop-color="{PAPER}"/><stop offset="0.8" stop-color="#ecdcb6"/><stop offset="1" stop-color="{PAPER2}"/></radialGradient>
<linearGradient id="gIce" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#dfeef3"/></linearGradient>
<path id="landP" d="{V['land']}" fill-rule="evenodd"/>
<path id="earthP" d="{E['earth']}" fill-rule="nonzero"/>
<path id="iceP" d="{V['ice']}" fill-rule="evenodd"/>
<clipPath id="clipMap"><rect x="150" y="850" width="10000" height="10000"/></clipPath>
<clipPath id="clipIce"><use href="#iceP"/></clipPath>
<g id="mt"><path d="M-17,8 L-3,-12 L1,-7 L4,-11 L18,8 Z" fill="#e2cfa3" stroke="none"/><path d="M-3,-12 L1,-7 L4,-11 L18,8 L5,8 Z" fill="#b9a27a"/><path d="M-17,8 L-3,-12 L1,-7 L4,-11 L18,8" fill="none" stroke="{INK2}" stroke-width="2.2" stroke-linejoin="round"/></g>
<g id="tr"><circle r="6.5" fill="#8ea676" stroke="#55703f" stroke-width="1.6"/><line x1="0" y1="6" x2="0" y2="10" stroke="#55703f" stroke-width="1.6"/></g>
<g id="volc"><path d="M-30,16 L-8,-14 L8,-14 L30,16Z" fill="#a8664c" stroke="#5c2c1c" stroke-width="3"/><path d="M-8,-14 Q0,-34 -4,-50 M2,-14 Q10,-30 8,-46" fill="none" stroke="#6b4a3c" stroke-width="3" opacity="0.6"/></g>
<g id="dune"><path d="M-30,6 Q-10,-10 10,0 Q20,4 30,-2" fill="none" stroke="#a58a4f" stroke-width="3"/></g>
<g id="crack"><path d="M-28,0 L-10,-6 L2,4 L16,-3 L30,2" fill="none" stroke="#9fb6be" stroke-width="2.4"/></g>
<g id="pine"><path d="M0,-26 L13,6 L4,6 L4,14 L-4,14 L-4,6 L-13,6Z" fill="#6f8d5c" stroke="#43593a" stroke-width="2.2"/></g>
<g id="reed"><path d="M-10,8 L-6,-10 M0,8 L0,-14 M10,8 L6,-10 M-16,8 L16,8" fill="none" stroke="#5d7350" stroke-width="2.6"/></g>
<g id="glow"><circle r="9" fill="none" stroke="#6f7a2e" stroke-width="2.4"/><circle r="2.5" fill="#6f7a2e"/></g>
<g id="cell"><path d="M-26,-15 L0,-30 L26,-15 L26,15 L0,30 L-26,15Z" fill="none" stroke="#a88f95" stroke-width="2.6"/></g>
</defs>''')

import re as _re
_lg=open('/mnt/project-files/Resources/simbolo-a.svg').read()
_lg=_lg[_lg.index('<svg'):]
_lg=_re.sub(r'<title>.*?</title>','',_lg,flags=_re.S)
_lg=_re.sub(r'<svg[^>]*>','',_lg,count=1).replace('</svg>','')
_lg=_re.sub(r'<metadata.*?</metadata>','',_lg,flags=_re.S)
for _id in ('ice','land','gold','glow'):
    _lg=_lg.replace(f'id="{_id}"',f'id="lg_{_id}"').replace(f'url(#{_id})',f'url(#lg_{_id})')
_cnt=[0]
def logo(cx,cy,size):
    _cnt[0]+=1
    body=_lg if _cnt[0]==1 else _lg.replace('id="lg_','id="lgx_').replace('url(#lg_','url(#lg_')
    a(f'<svg x="{cx-size/2:.0f}" y="{cy-size/2:.0f}" width="{size}" height="{size}" viewBox="0 0 200 200">{body}</svg>')
# ---------- paper
a(f'<rect width="{W}" height="{H}" fill="url(#gPaper)"/>')
# ---------- map area
a('<g clip-path="url(#clipMap)">')
a(f'<rect x="150" y="850" width="10000" height="10000" fill="url(#gSea)"/>')
# faint concentric swell lines in the sea
for rr in range(560,1760,60):
    a(f'<circle cx="{MX}" cy="{MY}" r="{RR(rr):.0f}" fill="none" stroke="{SEAINK}" stroke-width="1.6" stroke-opacity="0.10"/>')
# wastes
import random
random.seed(3)
glyph={'titanic':'pine','frozen':'crack','volcanic':'volc','sunken':'reed','scorched':'dune','irradiated':'glow','asgard':'cell'}
for k,(fill,ink) in WASTE.items():
    d=V['w_'+k]
    a(f'<path d="{d}" fill="{fill}" fill-rule="evenodd" stroke="{ink}" stroke-width="3" stroke-opacity="0.7"/>')
# wastes glyph scatter (clipped to each waste region)
SECT={'titanic':(343,373),'frozen':(13,75),'volcanic':(75,116),'sunken':(159,195),'scorched':(195,253),'irradiated':(253,289),'asgard':(289,343)}
for k,(a0,a1) in SECT.items():
    a(f'<clipPath id="cw_{k}"><path d="{V["w_"+k]}" fill-rule="evenodd"/></clipPath>')
    a(f'<g clip-path="url(#cw_{k})" opacity="0.85">')
    n=0
    for rr in range(1540,2600,46 if k!='volcanic' else 80):
        step=(46 if k!='volcanic' else 90)/RR(rr)*180/math.pi*2.2
        t=a0+random.random()*step
        while t<a1:
            jit=random.uniform(-14,14)
            x=MX+RR(rr+jit)*math.sin(math.radians(t)); y=MY-RR(rr+jit)*math.cos(math.radians(t))
            if 150<x<10150 and 850<y<10850:
                a(f'<use href="#{glyph[k]}" x="{x:.0f}" y="{y:.0f}"/>'); n+=1
            t+=step*random.uniform(0.8,1.3)
    a('</g>')
# coast water-lines (Atlas/Akupara + Earth)
for w,c,op in [(64,SEAINK,0.16),(52,'#c4d8d2',1),(38,SEAINK,0.22),(28,'#c6dad4',1),(14,SEAINK,0.35)]:
    for ref in ('landP','earthP'):
        sw=w if ref=='landP' else w*0.45
        a(f'<use href="#{ref}" fill="none" stroke="{c}" stroke-opacity="{op}" stroke-width="{sw}" stroke-linejoin="round"/>')
# land fill + coast ink
a(f'<use href="#landP" fill="url(#gLand)" stroke="{INK}" stroke-width="3.2" stroke-linejoin="round"/>')
a(f'<use href="#earthP" fill="#f6ebcd" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round"/>')
a(f'<path d="{E["lakes"]}" fill="{SEA1}" stroke="{SEAINK}" stroke-width="0.9"/>')
a(f'<path d="{E["rivers"]}" fill="none" stroke="{SEAINK}" stroke-width="0.9" stroke-opacity="0.8"/>')
# forests + mountains
a('<g>')
for x,y in V['fo_pts']: a(f'<use href="#tr" x="{x:.0f}" y="{y:.0f}"/>')
a('</g>')
a(f'<path d="{V["mtn"]}" fill="#dccba0" fill-opacity="0.55" fill-rule="evenodd"/>')
a('<g>')
for x,y in sorted(V['mtn_pts'],key=lambda p:p[1]): a(f'<use href="#mt" x="{x:.0f}" y="{y:.0f}"/>')
a('</g>')
# ice wall
a(f'<use href="#iceP" fill="url(#gIce)"/>')
a('<g clip-path="url(#clipIce)">')
for rr in range(428,512,6):
    a(f'<circle cx="{MX}" cy="{MY}" r="{RR(rr):.0f}" fill="none" stroke="#9cc0cf" stroke-width="2.2" stroke-opacity="0.55"/>')
a('</g>')
a(f'<use href="#iceP" fill="none" stroke="#4f7385" stroke-width="3.2"/>')
# ring boundaries
def circ(r,dash,col,sw,op=1): a(f'<circle cx="{MX}" cy="{MY}" r="{RR(r):.0f}" fill="none" stroke="{col}" stroke-width="{sw}" stroke-dasharray="{dash}" stroke-opacity="{op}"/>')
circ(1490,'40 22',INK,4,0.55)
circ(414,'14 14',INK,2.5,0.45)   # 60°S: limit of Notum Mundo
a('</g>')
# ---------- text helpers
def halo_text(x,y,txt,size,font,fill=INK,weight='normal',style='normal',ls=0,anchor='middle',halo=PAPER,hw=None,op=1,rot=0):
    hw=hw if hw is not None else size*0.22
    tr=f' transform="rotate({rot:.1f} {x:.0f} {y:.0f})"' if rot else ''
    base=f'x="{x:.0f}" y="{y:.0f}" font-family="{font}" font-size="{size:.0f}" font-weight="{weight}" font-style="{style}" letter-spacing="{ls}" text-anchor="{anchor}"{tr}'
    if hw>0: a(f'<text {base} fill="none" stroke="{halo}" stroke-width="{hw:.1f}" stroke-linejoin="round" stroke-opacity="0.85">{esc(txt)}</text>')
    a(f'<text {base} fill="{fill}" fill-opacity="{op}">{esc(txt)}</text>')
arc_id=[0]
def arc_text(r,ang,txt,size,font,fill,ls=0,weight='normal',style='normal',halo=None,hw=0,span=None,op=1):
    """text centred at angle ang (deg clockwise from up) along circle radius r (svg units)"""
    arc_id[0]+=1; i=f'arc{arc_id[0]}'
    bottom = 100<ang<260
    span = span or 80
    a0,a1=(ang-span,ang+span)
    rr = r - (size*0.35 if not bottom else -size*0.35)
    def pt(t): return MX+rr*math.sin(math.radians(t)), MY-rr*math.cos(math.radians(t))
    if not bottom:
        (x0,y0),(x1,y1)=pt(a0),pt(a1); sweep=1
    else:
        (x0,y0),(x1,y1)=pt(a1),pt(a0); sweep=0
    large=1 if span*2>180 else 0
    a(f'<path id="{i}" d="M{x0:.1f},{y0:.1f} A{rr:.1f},{rr:.1f} 0 {large} {sweep} {x1:.1f},{y1:.1f}" fill="none"/>')
    st=f'font-family="{font}" font-size="{size:.0f}" font-weight="{weight}" font-style="{style}" letter-spacing="{ls}"'
    if halo: a(f'<text {st} fill="none" stroke="{halo}" stroke-width="{hw}" stroke-linejoin="round"><textPath href="#{i}" startOffset="50%" text-anchor="middle">{esc(txt)}</textPath></text>')
    a(f'<text {st} fill="{fill}" fill-opacity="{op}"><textPath href="#{i}" startOffset="50%" text-anchor="middle">{esc(txt)}</textPath></text>')
def polar(x,y):
    X,Y=P(x,y); dx,dy=X-MX,Y-MY
    return math.hypot(dx,dy), (math.degrees(math.atan2(dx,-dy))+360)%360
# ---------- labels: wastes
WN={'titanic':('La Foresta Titanica','The Titanic Forest',0),'frozen':('Le Lande Gelide','The Frozen Wastes',58),
    'volcanic':('Le Lande Vulcaniche','The Volcanic Wastes',95),'sunken':('Le Lande Sommerse','The Sunken Wastes',178),
    'scorched':('Le Lande Bruciate','The Scorched Wastes',222),'irradiated':('Le Lande Irradiate','The Irradiated Wastes',271),
    'asgard':('Le Mura di Asgard','The Walls of Asgard',318)}
a('<g clip-path="url(#clipMap)">')
for k,(it,en,ang) in WN.items():
    r=RR(1640) if k not in ('volcanic','irradiated') else RR(1615)
    if k=='titanic': r=RR(1590)
    arc_text(r,ang,T(it,en).upper(),92,FONT_T,WASTE[k][1],ls=24,weight='700',halo=PAPER,hw=10,span=40)
# ocean labels
for x,y,it,en in OCEANS:
    r,ang=polar(x,y)
    sz=46 if r>RR(500) else 40
    if 'Mare' in it or 'Baia' in it: sz=38
    arc_text(r,ang,T(it,en),sz,FONT_B,'#3f6670',ls=sz*0.32,style='italic',span=35)
# realm labels (big, ghostly)
arc_text(RR(560),180,'ATLAS',150,FONT_T,'#7a6a50',ls=90,weight='700',op=0.35,span=40)
arc_text(RR(735),0,T('IL SECONDO ANELLO','THE SECOND RING'),58,FONT_T,'#7a6a50',ls=30,op=0.6,span=40)
arc_text(RR(1050),180,'AKUPARA',190,FONT_T,'#7a6a50',ls=120,weight='700',op=0.33,span=40)
arc_text(RR(1100),350,T('IL TERZO ANELLO','THE THIRD RING'),58,FONT_T,'#7a6a50',ls=30,op=0.6,span=20)
arc_text(RR(470),180,T('IL MURO DI GHIACCIO','THE ICE WALL'),56,FONT_T,'#3c5f70',ls=40,weight='700',halo='#f4fafc',hw=8,span=45)
arc_text(RR(912),205,T("L'ANELLO MONTANO",'THE MONTANE RING'),60,FONT_T,'#4a3826',ls=40,weight='700',halo='#efe2bd',hw=9,span=45)
arc_text(RR(414)-10,300,T('Primo Anello · 60° S','First Ring · 60° S'),30,FONT_B,INK,ls=8,style='italic',span=30,op=0.75)
arc_text(RR(1490)+50,22,T('Confine di Akupara','Edge of Akupara'),36,FONT_B,INK,ls=10,style='italic',span=20,op=0.7)
a('</g>')
# Notum Mundo labels
NM=[(1700,1720,'Nord America','North America',0),(1590,1900,'Sud America','South America',0),(1795,1940,'Africa','Africa',0),(1910,1690,'Asia','Asia',0),(2080,1520,'Australia','Australia',0),(1735,1830,'Europa','Europe',0)]
for x,y,it,en,_ in NM:
    X,Y=P(x,y); halo_text(X,Y,T(it,en).upper(),30,FONT_T,INK,ls=8,weight='700',hw=6)
X,Y=P(1743.5,1680); halo_text(X,Y-RR(330),'NOTUM MUNDO',62,FONT_T,'#6d3b22',ls=26,weight='700',hw=10)
halo_text(X,Y-RR(330)+46,T('il Mondo Conosciuto, 1830','the Known World, 1830'),34,FONT_B,'#6d3b22',style='italic',hw=7)
# lands
SZ={'L1':(72,34),'L2':(50,28),'L3':(34,0)}
for x,y,k,it,en,sit,sen in LANDS:
    X,Y=P(x,y); s1,s2=SZ[k]
    halo_text(X,Y,T(it,en).upper() if k!='L3' else T(it,en),s1,FONT_T if k!='L3' else FONT_B,INK,ls=s1*0.12 if k!='L3' else 0,weight='700' if k=='L1' else ('600' if k=='L2' else 'normal'),hw=s1*0.28)
    sub=T(sit,sen)
    if sub and s2: halo_text(X,Y+s2*1.25,sub,s2,FONT_B,INK2,style='italic',hw=s2*0.3)
# gates
for name,x,y in GATES:
    X,Y=P(x,y)
    a(f'<g transform="translate({X:.0f},{Y:.0f})"><circle r="26" fill="#f4fafc" stroke="#2f5566" stroke-width="5"/><path d="M0,-12 a7,7 0 1,1 -0.1,0 M-4,-4 L-7,13 L7,13 L4,-4Z" fill="#2f5566"/></g>')
    r,ang=math.hypot(X-MX,Y-MY),(math.degrees(math.atan2(X-MX,-(Y-MY)))+360)%360
    lx=MX+(r+85)*math.sin(math.radians(ang)); ly=MY-(r+85)*math.cos(math.radians(ang))
    halo_text(lx,ly+14,name,40,FONT_B,'#2f5566',style='italic',hw=9,halo='#eef5f3')
# special places
SP=[(663,689,T('Hyperborea','Hyperborea'),T('il Cancello d\'Estate','the Summer Gate')),(440,533,'Valhalla',T("l'Avanguardia Iperborea",'the Hyperborean Vanguard')),
    (3080,450,T('Mare del Riflettore','Spotlight Sea'),'Rupes Nigra'),(640,3213,'Iram',T('la Città dalle Mille Colonne','City of a Thousand Pillars')),
    (3127,3233,T('Tempesta Tiffin','The Tiffin Storm'),'Nibiru')]
for x,y,n1,n2 in SP:
    X,Y=P(x,y); halo_text(X,Y+70,n1.upper(),48,FONT_T,INK,ls=6,weight='700',hw=11); halo_text(X,Y+112,n2,32,FONT_B,INK2,style='italic',hw=8)
# Hyperborea portal
X,Y=P(663,689)
a(f'<g transform="translate({X:.0f},{Y:.0f})"><circle r="44" fill="#d9eef0" stroke="#2f5566" stroke-width="5"/><path d="M0,0 m-30,0 a30,30 0 1,1 30,30 a22,22 0 1,1 -22,-22 a14,14 0 1,1 14,14" fill="none" stroke="#2f5566" stroke-width="4"/></g>')
# Rupes Nigra
X,Y=P(3080,470); a(f'<path d="M{X-20:.0f},{Y+16:.0f} L{X:.0f},{Y-22:.0f} L{X+22:.0f},{Y+16:.0f}Z" fill="#1d1d1d"/>')
# Tiffin storm spiral
X,Y=P(3127,3233)
sp=[]
for i in range(0,720,6):
    t=math.radians(i); rr=12+i*0.55
    sp.append(f'{X+rr*math.cos(t):.0f},{Y+rr*math.sin(t):.0f}')
a(f'<polyline points="{" ".join(sp)}" fill="none" stroke="#5f7b86" stroke-width="10" stroke-linecap="round" opacity="0.55"/>')
for j in range(3):
    sp=[]
    for i in range(0,540,6):
        t=math.radians(i+120*j); rr=40+i*0.62
        sp.append(f'{X+rr*math.cos(t):.0f},{Y+rr*math.sin(t):.0f}')
    a(f'<polyline points="{" ".join(sp)}" fill="none" stroke="#f4f7f6" stroke-width="7" stroke-linecap="round" opacity="0.7"/>')
a(f'<circle cx="{X:.0f}" cy="{Y:.0f}" r="10" fill="#1d1d1d"/>')
# ---------- campaign route
STEPS=[ # code, x,y (3500 coords) , arc
 ('P1–4',None,None,'P'),
 ('P5·W1',1352,1668,'W'),
 ('W2',2470,1475,'W'),('W3',2347,1620,'W'),('W4',1333,1205,'W'),('W5',1380,2125,'W'),('W6',1495,2128,'W'),
 ('B1',2013,795,'B'),('B2',1930,2880,'B'),('B3',2533,2495,'B'),('B4',2660,2210,'B'),('B5',2327,2490,'B'),('B6',2607,2805,'B'),('B7',3127,3233,'B'),('B8',663,689,'B')]
from_eu=(5160,6165)
pts=[]
for c,x,y,arcc in STEPS:
    pts.append(from_eu if x is None else P(x,y))
# polyline with gentle curves
segs=[]
for i in range(len(pts)-1):
    (x0,y0),(x1,y1)=pts[i],pts[i+1]
    mx,my=(x0+x1)/2,(y0+y1)/2; dx,dy=x1-x0,y1-y0; L=math.hypot(dx,dy) or 1
    bend=0.18*L*(1 if i%2 else -1)
    cx,cy=mx-dy/L*bend,my+dx/L*bend
    col=ROUTE[STEPS[i+1][3]]
    a(f'<path d="M{x0:.0f},{y0:.0f} Q{cx:.0f},{cy:.0f} {x1:.0f},{y1:.0f}" fill="none" stroke="{PAPER}" stroke-width="16" stroke-opacity="0.8" stroke-linecap="round"/>')
    a(f'<path d="M{x0:.0f},{y0:.0f} Q{cx:.0f},{cy:.0f} {x1:.0f},{y1:.0f}" fill="none" stroke="{col}" stroke-width="7" stroke-dasharray="26 16" stroke-linecap="round"/>')
offs={'W2':(60,-60),'W3':(70,40),'W6':(70,50),'P5·W1':(-40,-70),'B5':(-80,40),'B3':(60,-50)}
for (c,x,y,arcc),(X,Y) in zip(STEPS,pts):
    ox,oy=offs.get(c,(0,-70))
    col=ROUTE[arcc] if c!='P1–4' else ROUTE['P']
    a(f'<circle cx="{X:.0f}" cy="{Y:.0f}" r="11" fill="{col}" stroke="{PAPER}" stroke-width="4"/>')
    bx,by=X+ox,Y+oy; w=26*len(c)+34
    a(f'<rect x="{bx-w/2:.0f}" y="{by-26:.0f}" width="{w:.0f}" height="52" rx="26" fill="{col}" stroke="#f6ecd2" stroke-width="5"/>')
    a(f'<text x="{bx:.0f}" y="{by+12:.0f}" font-family="{FONT_T}" font-size="34" font-weight="700" fill="#f6ecd2" text-anchor="middle">{esc(c)}</text>')
# ---------- compass rose (frozen wastes)
cxr,cyr=9330,2620
a(f'<g transform="translate({cxr},{cyr})">')
a(f'<circle r="330" fill="none" stroke="{INK}" stroke-width="4"/><circle r="300" fill="none" stroke="{INK}" stroke-width="2"/>')
for i in range(32):
    t=math.radians(i*11.25); L=300 if i%8==0 else (250 if i%4==0 else 215)
    a(f'<line x1="{215*math.sin(t):.0f}" y1="{-215*math.cos(t):.0f}" x2="{300*math.sin(t):.0f}" y2="{-300*math.cos(t):.0f}" stroke="{INK}" stroke-width="{3 if i%4==0 else 1.5}"/>')
for i,(L,wd) in enumerate([(290,48),(200,34)]):
    for q in range(4):
        rot=q*90+i*45
        a(f'<g transform="rotate({rot})"><path d="M0,{-L} L{wd},0 L0,0Z" fill="{INK}"/><path d="M0,{-L} L{-wd},0 L0,0Z" fill="#efe2bd" stroke="{INK}" stroke-width="2"/></g>')
a(f'<circle r="18" fill="{PAPER}" stroke="{INK}" stroke-width="3"/>')
a(f'<text y="-345" font-family="{FONT_T}" font-size="58" font-weight="700" fill="{INK}" text-anchor="middle">{T("CENTRO","CENTRE")}</text>')
a(f'<text y="395" font-family="{FONT_T}" font-size="58" font-weight="700" fill="{INK}" text-anchor="middle">{T("ORLO","RIM")}</text>')
a(f'<text y="440" font-family="{FONT_B}" font-size="30" font-style="italic" fill="{INK2}" text-anchor="middle">{T("la bussola indica il centro, non il nord","the needle points to the centre, not north")}</text>')
a('</g>')
# ---------- map frame
a(f'<rect x="150" y="850" width="10000" height="10000" fill="none" stroke="{INK}" stroke-width="10"/>')
a(f'<rect x="120" y="820" width="10060" height="10060" fill="none" stroke="{INK}" stroke-width="3"/>')
# graduated border ticks (angles from centre)
for t in range(0,360,5):
    rad=math.radians(t); dx,dy=math.sin(rad),-math.cos(rad)
    # intersect ray with frame square
    s=min(abs((5000)/dx) if dx else 1e9, abs((5000)/dy) if dy else 1e9)
    # map centre is (MX,MY)=(5150,5850) = square centre
    x,y=MX+dx*s,MY+dy*s; L=40 if t%30==0 else 20
    a(f'<line x1="{x:.0f}" y1="{y:.0f}" x2="{x-dx*L:.0f}" y2="{y-dy*L:.0f}" stroke="{INK}" stroke-width="{4 if t%30==0 else 2}"/>')
# ---------- title band
a(f'<rect x="120" y="120" width="{W-240}" height="640" fill="none" stroke="{INK}" stroke-width="3"/>')
a(f'<rect x="150" y="150" width="{W-300}" height="580" fill="#efe0bb" stroke="{INK}" stroke-width="8"/>')
halo_text(W/2,420,'THE FLAT FAERÛN PROJECT',230,FONT_T,INK,ls=40,weight='900',hw=0)
halo_text(W/2,545,T('IL MONDO OLTRE IL MURO DI GHIACCIO  ·  ANNO DOMINI 1830','THE WORLD BEYOND THE ICE WALL  ·  ANNO DOMINI 1830'),70,FONT_T,'#6d3b22',ls=18,weight='600',hw=0)
halo_text(W/2,640,T("Carta della spedizione «The Flight of the Eagle» a bordo dell'Aetherius: il Mondo Conosciuto, Atlas e Akupara",'Chart of the «Flight of the Eagle» expedition aboard the Aetherius: the Known World, Atlas and Akupara'),52,FONT_B,INK2,style='italic',hw=0)
for sx in (700,W-700): logo(sx,440,440)
# ---------- right panel
PX,PY,PW=10380,850,3470
a(f'<rect x="{PX}" y="{PY}" width="{PW}" height="10000" fill="#f0e3c2" stroke="{INK}" stroke-width="8"/>')
a(f'<rect x="{PX-30}" y="{PY-30}" width="{PW+60}" height="10060" fill="none" stroke="{INK}" stroke-width="3"/>')
def head(y,txt):
    halo_text(PX+PW/2,y,txt,78,FONT_T,INK,ls=14,weight='700',hw=0)
    a(f'<line x1="{PX+160}" y1="{y+30}" x2="{PX+PW-160}" y2="{y+30}" stroke="{INK}" stroke-width="3"/>')
y=1010+40
head(y,T('LEGENDA','LEGEND'))
y+=120
items=[('land',T('Terre emerse (Notum Mundo, Atlas, Akupara)','Land (Notum Mundo, Atlas, Akupara)')),
       ('mt',T("Montagne · l'Anello Montano",'Mountains · the Montane Ring')),
       ('tr',T('Foreste','Forests')),
       ('ice',T('Il Muro di Ghiaccio','The Ice Wall')),
       ('gate',T('Porta del Muro (4)','Gate of the Wall (4)')),
       ('edge',T('Confine di Akupara · inizio delle Lande','Edge of Akupara · the Wastes begin')),
       ('w',T('Lande esterne (7 regioni)','Outer Wastes (7 regions)')),
       ('rP',T('Rotta: Prologo, Notum Mundo (Liv 1–4)','Route: Prologue, Notum Mundo (Lv 1–4)')),
       ('rW',T('Rotta: La Luna Bianca (Liv 5–12)','Route: The White Moon (Lv 5–12)')),
       ('rB',T('Rotta: La Piramide Nera (Liv 13–20)','Route: The Black Pyramid (Lv 13–20)'))]
for kind,txt in items:
    sx,sy=PX+260,y
    if kind=='land': a(f'<rect x="{sx-70}" y="{sy-34}" width="140" height="56" fill="#ead7a6" stroke="{INK}" stroke-width="3"/>')
    elif kind=='mt':
        for dx in (-40,0,40): a(f'<use href="#mt" x="{sx+dx}" y="{sy}" transform="translate({sx+dx},{sy}) scale(1.5) translate({-(sx+dx)},{-sy})"/>')
    elif kind=='tr':
        for dx in (-40,-12,16,44): a(f'<use href="#tr" x="{sx+dx}" y="{sy-4+(dx%3)*3}"/>')
    elif kind=='ice': a(f'<rect x="{sx-70}" y="{sy-30}" width="140" height="48" fill="#f4fafc" stroke="#4f7385" stroke-width="4"/>')
    elif kind=='gate': a(f'<g transform="translate({sx},{sy-6})"><circle r="26" fill="#f4fafc" stroke="#2f5566" stroke-width="5"/><path d="M0,-12 a7,7 0 1,1 -0.1,0 M-4,-4 L-7,13 L7,13 L4,-4Z" fill="#2f5566"/></g>')
    elif kind=='edge': a(f'<line x1="{sx-80}" y1="{sy-6}" x2="{sx+80}" y2="{sy-6}" stroke="{INK}" stroke-width="4" stroke-dasharray="40 22" stroke-opacity="0.7"/>')
    elif kind=='w':
        for j,kk in enumerate(['titanic','frozen','volcanic','sunken','scorched','irradiated','asgard']):
            a(f'<rect x="{sx-84+j*24}" y="{sy-32}" width="24" height="52" fill="{WASTE[kk][0]}" stroke="{WASTE[kk][1]}" stroke-width="2"/>')
    else:
        col=ROUTE[kind[1]]
        a(f'<path d="M{sx-80},{sy-6} L{sx+80},{sy-6}" stroke="{col}" stroke-width="7" stroke-dasharray="26 16"/><circle cx="{sx+80}" cy="{sy-6}" r="11" fill="{col}" stroke="{PAPER}" stroke-width="4"/>')
    halo_text(PX+400,y+8,txt,44,FONT_B,INK,anchor='start',hw=0)
    y+=98
# itinerary
y+=60
head(y,T('LA ROTTA DELLA CAMPAGNA','THE CAMPAIGN ROUTE'))
y+=110
ITI=[('P',T('PROLOGO · NOTUM MUNDO','PROLOGUE · NOTUM MUNDO'),[
 ('P1',T('Il Disertore','The Defector'),T('Londra','London'),'1'),('P2',T('Le Fosse di Smog','The Smog Pits'),T('Londra','London'),'2'),
 ('P3',T('Il Serraglio','The Menagerie'),T('Vienna','Vienna'),'3'),('P4',T('Il Varo','The Launch'),'Portsmouth','3–4'),
 ('P5',T('La Stazione Zero','Station Zero'),T('Primo Anello','First Ring'),'4')]),
 ('W',T('LA LUNA BIANCA · ATLAS','THE WHITE MOON · ATLAS'),[
 ('W1',T('Il Messaggio','The Message'),T('Stazione Zero','Station Zero'),'5'),('W2',T('Il Porto di Henrettia','Port of Henrettia'),'Henrettia','6'),
 ('W3',T("L'Allucinazione di Dio","God's Hallucination"),'Zerzura','7–8'),('W4',T('Le Valli Silenziose','The Silent Valleys'),'Aten','9'),
 ('W5',T('La Biblioteca Vagabonda','The Wandering Library'),'Thoth','10–11'),('W6',T('La Donna sul Muro','The Woman on the Wall'),"Sentinel's Gate",'12')]),
 ('B',T('LA PIRAMIDE NERA · AKUPARA','THE BLACK PYRAMID · AKUPARA'),[
 ('B1',T("L'Ambasciata Vuota",'The Empty Embassy'),'New Caribbea','13'),('B2',T('La Corona della Tempesta','The Storm Crown'),'Glarnia · Siwasiguo','14'),
 ('B3',T('La Flotta del Falco','The Hawk Fleet'),'Teslanesia','15'),('B4',T('I Figli del Cielo','The Sons of Heaven'),'Amun-Ra','16'),
 ('B5',T('La Sesta Porta','The Sixth Gate'),'Niflheim','17'),('B6',T("L'Occhio Onniveggente",'The All-Seeing Eye'),'Panoptica','18'),
 ('B7',T('Il Raccolto','The Harvest'),T('Tempesta Tiffin','Tiffin Storm'),'19'),('B8',T("Il Cancello d'Estate",'The Summer Gate'),'Hyperborea','20')])]
for arcc,title,rows in ITI:
    halo_text(PX+180,y,title,46,FONT_T,ROUTE[arcc],anchor='start',weight='700',ls=6,hw=0)
    y+=66
    for c,name,place,lv in rows:
        a(f'<rect x="{PX+180}" y="{y-36}" width="96" height="46" rx="23" fill="{ROUTE[arcc]}"/>')
        a(f'<text x="{PX+228}" y="{y-2}" font-family="{FONT_T}" font-size="30" font-weight="700" fill="#f6ecd2" text-anchor="middle">{c}</text>')
        halo_text(PX+300,y,name,40,FONT_B,INK,anchor='start',hw=0)
        halo_text(PX+PW-180,y,f'{place} · {T("Liv","Lv")} {lv}',36,FONT_B,INK2,style='italic',anchor='end',hw=0)
        y+=58
    y+=26
halo_text(PX+PW/2,y+4,T('Ogni tappa ha un bivio: A chiude la campagna con un epilogo, B prosegue.','Every step has a crossroads: A ends the campaign with an epilogue, B goes on.'),33,FONT_B,INK2,style='italic',hw=0)
y+=90
# ---------- Faerûn palimpsest inset
head(y,T('IL PALINSESTO DI FAERÛN','THE FAERÛN PALIMPSEST'))
y+=70
import json, numpy as np
from shapely.geometry import shape, box
IX,IY,IW,IH=PX+150,y,PW-300,2250
lon0,lat0=15,42
def iproj(lon,lat):
    lon=np.asarray(lon,float); lat=np.asarray(lat,float)
    x=(lon-lon0)*np.cos(np.radians(lat0)); yy=-(lat-lat0)
    return x,yy
# bounds lon -14..48 lat 17..64
bx0,_=iproj(-14,lat0); bx1,_=iproj(48,lat0); _,by0=iproj(lon0,64); _,by1=iproj(lon0,17)
sc=min(IW/(bx1-bx0),IH/(by1-by0))
ox=IX+(IW-(bx1-bx0)*sc)/2-bx0*sc; oy=IY-by0*sc
def I(lon,lat):
    x,yy=iproj(lon,lat); return ox+x*sc, oy+yy*sc
a(f'<clipPath id="clipInset"><rect x="{IX}" y="{IY}" width="{IW}" height="{IH}"/></clipPath>')
a(f'<rect x="{IX}" y="{IY}" width="{IW}" height="{IH}" fill="{SEA1}" stroke="{INK}" stroke-width="5"/>')
gj=json.load(open('/tmp/ne/ne_50m_land.geojson'))
dd=[]
clipb=box(-30,5,70,75)
for f in gj['features']:
    g=shape(f['geometry']).intersection(clipb)
    if g.is_empty: continue
    polys=[g] if g.geom_type=='Polygon' else [p for p in getattr(g,'geoms',[]) if p.geom_type=='Polygon']
    for p in polys:
        for ring in [p.exterior]+list(p.interiors):
            c=np.array(ring.coords); X,Y=I(c[:,0],c[:,1])
            dd.append('M'+' '.join(f'{u:.1f},{v:.1f}' for u,v in zip(X,Y))+'Z')
a(f'<g clip-path="url(#clipInset)"><path d="{"".join(dd)}" fill="#f6ebcd" stroke="{INK}" stroke-width="2.4" fill-rule="evenodd"/>')
# graticule
for lo in range(-10,50,10):
    X0,Y0=I(lo,10); X1,Y1=I(lo,70); a(f'<line x1="{X0:.0f}" y1="{Y0:.0f}" x2="{X1:.0f}" y2="{Y1:.0f}" stroke="{SEAINK}" stroke-width="1.2" stroke-opacity="0.4"/>')
for la in range(20,70,10):
    X0,Y0=I(-30,la); X1,Y1=I(70,la); a(f'<line x1="{X0:.0f}" y1="{Y0:.0f}" x2="{X1:.0f}" y2="{Y1:.0f}" stroke="{SEAINK}" stroke-width="1.2" stroke-opacity="0.4"/>')
# Faerûn ghost names (rust, italic)
GH=[(-6,50.5,T('Costa della Spada','Sword Coast'),-58),(18,35.2,T('Mare delle Stelle Cadute','Sea of Fallen Stars'),0),(8,25,'Anauroch',0),(-4,33.6,'Calimshan',0),(34,39.2,'Thay',0),(40,57,'Rashemen',0)]
for lo,la,n,rot in GH:
    X,Y=I(lo,la); halo_text(X,Y,n,52,FONT_B,'#9b2d20',style='italic',hw=0,op=0.8,rot=rot,ls=4)
X,Y=I(-1.2,52.6); halo_text(X-20,Y-40,'Waterdeep?',30,FONT_B,'#9b2d20',style='italic',hw=0,op=0.75)
X,Y=I(10,18.5); halo_text(X,Y,T('↓ Chult (Africa tropicale)','↓ Chult (tropical Africa)'),34,FONT_B,'#9b2d20',style='italic',hw=0,op=0.8)
# 1830 names
NM2=[(-0.13,51.5,T('Londra','London'),'P1·P2',(-20,-18)),(16.37,48.21,'Vienna','P3',(0,-22)),(-1.09,50.8,'Portsmouth','P4',(-10,40)),(2.35,48.86,'Parigi' if LANG=='it' else 'Paris','',(10,30))]
for lo,la,n,code,(dx,dy) in NM2:
    X,Y=I(lo,la)
    a(f'<circle cx="{X:.0f}" cy="{Y:.0f}" r="9" fill="{INK}"/>')
    halo_text(X+16+dx,Y+dy,n,36,FONT_T,INK,anchor='start' if dx>=0 else 'end',weight='700',hw=7, halo='#f6ebcd')
    if code:
        bx=X+(16+dx)+(len(n)*24 if dx>=0 else -len(n)*24-90); 
for lo,la,n in [(3,61,T('Mare del Nord','North Sea')),(-10,44,T('Oceano Atlantico','Atlantic Ocean'))]:
    X,Y=I(lo,la); halo_text(X,Y,n,34,FONT_B,'#3f6670',style='italic',hw=0)
for lo,la,n in [(-4,40,T('Spagna','Spain')),(10,27.5,'Sahara'),(33,42,T('Impero Ottomano','Ottoman Empire')),(40,60,'Russia'),(2,46.5,T('Francia','France'))]:
    X,Y=I(lo,la); halo_text(X,Y,n.upper(),30,FONT_T,INK2,ls=6,hw=0,op=0.85)
a('</g>')
a(f'<rect x="{IX}" y="{IY}" width="{IW}" height="{IH}" fill="none" stroke="{INK}" stroke-width="5"/>')
y=IY+IH+70
for line in [T('In rosso, i nomi della Faerûn del Reset precedente, ancora leggibili sotto','In red, the names of the Faerûn of the previous Reset, still legible under'),
             T("l'Europa del 1830: la mappa bruciata del tomo, ricostruita (Capitolo 1).",'the Europe of 1830: the tome\'s burned map, rebuilt (Chapter 1).')]:
    halo_text(PX+PW/2,y,line,34,FONT_B,INK2,style='italic',hw=0); y+=46

# ---------- true shape diagram
y+=60
head(y,T('LA VERA FORMA DEL MONDO','THE TRUE SHAPE OF THE WORLD'))
print('diagram top',y)
dcx=PX+PW/2-420
RA,RAt,RE=1400,360,120
y0=y+80
cyE=y0+RE; cyT=cyE+RE+RAt-40; cyA=cyT+RAt+RA-90; base=cyA-RA+170
a(f'<clipPath id="clipD"><rect x="{PX+60}" y="{y0-20}" width="{PW-120}" height="{base-y0+20}"/></clipPath>')
a('<g clip-path="url(#clipD)">')
a(f'<circle cx="{dcx}" cy="{cyA}" r="{RA}" fill="#e3d6ad" stroke="{INK}" stroke-width="5"/>')
a(f'<circle cx="{dcx}" cy="{cyT}" r="{RAt}" fill="#eedcac" stroke="{INK}" stroke-width="5"/>')
a(f'<circle cx="{dcx}" cy="{cyE}" r="{RE}" fill="#f6ebcd" stroke="{INK}" stroke-width="5"/>')
a('</g>')
# seams
import math as _m
def seam(cx1,cy1,r1,cx2,cy2,r2):
    # intersection points of two circles
    d=cy2-cy1; x=(r1*r1-r2*r2+d*d)/(2*d); h=_m.sqrt(max(r1*r1-x*x,0))
    return (cx1-h,cy1+x),(cx1+h,cy1+x)
(ex0,ey0),(ex1,ey1)=seam(dcx,cyE,RE,dcx,cyT,RAt)
for X,Y in ((ex0,ey0),(ex1,ey1)): a(f'<circle cx="{X:.0f}" cy="{Y:.0f}" r="16" fill="#f4fafc" stroke="#2f5566" stroke-width="5"/>')
(mx0,my0),(mx1,my1)=seam(dcx,cyT,RAt,dcx,cyA,RA)
for X,Y in ((mx0,my0),(mx1,my1)): a(f'<path d="M{X-26:.0f},{Y+10:.0f} L{X-8:.0f},{Y-22:.0f} L{X:.0f},{Y-12:.0f} L{X+8:.0f},{Y-24:.0f} L{X+28:.0f},{Y+10:.0f}Z" fill="#b9a27a" stroke="{INK2}" stroke-width="3"/>')
lx=PX+PW-1150
def lead(x0,y0,txt,sub,ty):
    a(f'<path d="M{x0:.0f},{y0:.0f} L{lx-30},{ty-12}" stroke="{INK2}" stroke-width="2.5" fill="none"/>')
    halo_text(lx-10,ty,txt,42,FONT_T,INK,anchor='start',weight='700',hw=0)
    if sub: halo_text(lx-10,ty+42,sub,32,FONT_B,INK2,anchor='start',style='italic',hw=0)
lead(dcx+RE*0.6,cyE-RE*0.6,T('LA TERRA','THE EARTH'),'Notum Mundo',cyE-RE*0.6)
lead(ex1,ey1,T('MURO DI GHIACCIO','THE ICE WALL'),T('la cucitura col secondo globo','the seam with the second globe'),ey1+60)
lead(dcx+RAt*0.75,cyT-RAt*0.2,'ATLAS',T('il secondo globo','the second globe'),cyT+40)
lead(mx1,my1,T('ANELLO MONTANO','MONTANE RING'),T('la cucitura col terzo','the seam with the third'),my1+30)
lead(dcx+RAt+60,base-30,'AKUPARA',T('il terzo globo, il più vasto','the third and vastest globe'),base+30)
y=base+60
for line in [T('Vista dalla cupola dei Custodi, il mondo è una serie di anelli;','Seen from the Keepers\' dome the world is a set of rings;'),
             T('percorsa a piedi, è una pila di globi sempre più grandi (Capitolo 31).','walked on foot it is a stack of ever larger globes (Chapter 31).')]:
    halo_text(PX+PW/2,y,line,34,FONT_B,INK2,style='italic',hw=0); y+=46
print('end y',y)

y+=70
head(y,T('LE QUATTRO PORTE DEL MURO','THE FOUR GATES OF THE WALL'))
y+=100
GT=[("Serpent's Gate",T('nord · serpenti marini, Russia e Gran Bretagna','north · sea serpents, Russia and Britain')),
    ("Tiger's Gate",T('ovest · Tigre del Glaciar, sorgenti calde, vulcani','west · Tigre del Glaciar, hot springs, volcanoes')),
    ("Leviathan's Gate",T('est · acque profonde, balene corazzate','east · deep waters, armoured whales')),
    ("Sentinel's Gate",T('sud-ovest · le Sentinelle, i Senti, Neuenschwabenland','south-west · the Sentinels, the Senti, Neuenschwabenland'))]
for n,dsc in GT:
    a(f'<g transform="translate({PX+230},{y-12})"><circle r="22" fill="#f4fafc" stroke="#2f5566" stroke-width="4"/><path d="M0,-10 a6,6 0 1,1 -0.1,0 M-3,-3 L-6,11 L6,11 L3,-3Z" fill="#2f5566"/></g>')
    halo_text(PX+290,y,n,42,FONT_T,INK,anchor='start',weight='700',hw=0)
    halo_text(PX+290,y+44,dsc,34,FONT_B,INK2,anchor='start',style='italic',hw=0)
    y+=112
y+=40
head(y,T('I PARADIGMI DI ATLAS','THE PARADIGMS OF ATLAS'))
y+=96
PD=[('Aten',T('tutto è suono','all is sound')),('Min e Mnevis' if LANG=='it' else 'Min & Mnevis',T('tutto è inganno','all is deceit')),
    ('Geminia',T('tutto nasce in coppia','everything comes in pairs')),('Thoth',T('niente sta mai fermo','nothing ever stops moving'))]
for n,dsc in PD:
    halo_text(PX+560,y,n,40,FONT_T,INK,anchor='end',weight='700',hw=0)
    halo_text(PX+600,y,'— '+dsc,38,FONT_B,INK2,anchor='start',style='italic',hw=0)
    y+=60
halo_text(PX+PW/2,y+20,T('Su Akupara, si dice, le leggi della realtà valgono appena (Capitolo 31).','On Akupara, it is whispered, the laws of reality barely apply (Chapter 31).'),33,FONT_B,INK2,style='italic',hw=0)
print('final y',y)

# seal + tagline at panel bottom
logo(PX+PW/2,9700,900)
halo_text(PX+PW/2,10300,'THE WORLD IS FLAT. THE WALL IS ICE.',58,FONT_T,INK,ls=8,weight='700',hw=0)
halo_text(PX+PW/2,10380,'ROLL FOR WHAT LIES BEYOND.',58,FONT_T,'#6d3b22',ls=8,weight='700',hw=0)
# credits
y=10850-60
halo_text(PX+PW/2,y-46,T("Geografia di Atlas e Akupara adattata da «The World Beyond the Ice Wall» (Ohawhewhe, Dishwasherpossum,","Atlas and Akupara geography adapted from «The World Beyond the Ice Wall» (Ohawhewhe, Dishwasherpossum,"),22,FONT_B,INK2,hw=0)
halo_text(PX+PW/2,y-18,T("Mate888, Indigo, GlarnBoudin, Tiffinstorm, Scriv, Somebody-someone, Bizarroland, Strawguy, Boredombear) · Terra: Natural Earth","Mate888, Indigo, GlarnBoudin, Tiffinstorm, Scriv, Somebody-someone, Bizarroland, Strawguy, Boredombear) · Earth: Natural Earth"),22,FONT_B,INK2,hw=0)
a('</svg>')
open(OUT,'w').write('\n'.join(o))
print(OUT, sum(len(s) for s in o)/1e6,'MB')

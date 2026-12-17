import math
W=600
DEFS='''<defs>
<linearGradient id="ice" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e8f7ff"/><stop offset="0.55" stop-color="#9fd6ef"/><stop offset="1" stop-color="#4f9cc4"/></linearGradient>
<linearGradient id="gold" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e9d8a6"/><stop offset="1" stop-color="#b8913c"/></linearGradient>
<radialGradient id="sky" cx="0.5" cy="0.35" r="0.75"><stop offset="0" stop-color="#1c3557"/><stop offset="1" stop-color="#0b1626"/></radialGradient>
<radialGradient id="glow" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#e8f7ff" stop-opacity="0.85"/><stop offset="1" stop-color="#9fd6ef" stop-opacity="0"/></radialGradient>
<radialGradient id="fire" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#fff4c2"/><stop offset="0.5" stop-color="#f0a030"/><stop offset="1" stop-color="#c0401a" stop-opacity="0"/></radialGradient>
<radialGradient id="void" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#000"/><stop offset="1" stop-color="#3a1e5c" stop-opacity="0"/></radialGradient>
<clipPath id="disc"><circle cx="300" cy="300" r="268"/></clipPath>
</defs>'''
def frame(body, ground="#16324d", horizon=430, title=""):
    ticks=[]
    for i in range(72):
        a=2*math.pi*i/72; r1=281; r2=289 if i%6==0 else 285
        ticks.append(f'<line x1="{300+r1*math.cos(a):.1f}" y1="{300+r1*math.sin(a):.1f}" x2="{300+r2*math.cos(a):.1f}" y2="{300+r2*math.sin(a):.1f}" stroke="#a9842f" stroke-width="{1.6 if i%6==0 else 1}"/>')
    rings=''.join(f'<circle cx="300" cy="300" r="{r}" fill="none" stroke="#9fd6ef" stroke-opacity="0.06" stroke-width="1"/>' for r in range(40,270,38))
    return f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{W}" viewBox="0 0 {W} {W}">
<title>{title}</title>
{DEFS}
<circle cx="300" cy="300" r="298" fill="#0b1626"/>
<g clip-path="url(#disc)">
<rect width="600" height="600" fill="url(#sky)"/>
{rings}
<rect x="0" y="{horizon}" width="600" height="{600-horizon}" fill="{ground}"/>
{body}
</g>
<circle cx="300" cy="300" r="268" fill="none" stroke="url(#gold)" stroke-width="5"/>
<circle cx="300" cy="300" r="276" fill="none" stroke="#d8b25c" stroke-width="1.5"/>
{''.join(ticks)}
<circle cx="300" cy="300" r="293" fill="none" stroke="#d8b25c" stroke-width="2.5"/>
</svg>'''
def human(x, y, h=60, c="#0b1626", op=1):
    "silhouette umana per la scala; y = piedi"
    s=h/60
    return f'''<g transform="translate({x},{y}) scale({s})" fill="{c}" opacity="{op}" stroke="#d8b25c" stroke-width="1.2">
<circle cx="0" cy="-53" r="6"/><path d="M-7,-46 L7,-46 L9,-22 L5,-22 L4,0 L1,0 L0,-20 L-1,0 L-4,0 L-5,-22 L-9,-22 Z"/></g>'''

# ---- scenari riutilizzabili ----
STARS='<g fill="#e8f7ff">'+''.join(f'<circle cx="{x}" cy="{y}" r="{r}"/>' for x,y,r in [(120,120,1.6),(470,95,1.4),(390,160,1.1),(200,80,1.2),(520,230,1.3),(90,250,1),(330,70,1.2),(250,150,0.9),(560,300,1)])+'</g>'
def scene(kind):
    """ritorna (sfondo, colore_suolo, orizzonte)"""
    if kind=='ice':
        return STARS+'<path d="M0,430 L0,372 L60,360 L120,368 L190,350 L260,362 L330,348 L400,360 L470,346 L540,358 L600,352 L600,430 Z" fill="url(#ice)" opacity="0.5"/>', '#1e3c5a', 430
    if kind=='city':
        b=''.join(f'<rect x="{x}" y="{430-h}" width="{w}" height="{h}" fill="#0f1d30" stroke="#a9842f" stroke-width="0.8" opacity="0.9"/>' for x,w,h in [(20,50,120),(75,30,170),(110,60,90),(180,40,140),(400,45,150),(450,70,100),(525,40,180),(330,30,110)])
        b+='<path d="M90,260 v-30 M95,260 v-40 M540,250 v-35" stroke="#a9842f" stroke-width="3"/>'
        b+='<ellipse cx="300" cy="300" rx="320" ry="80" fill="#6d7a7a" opacity="0.18"/>'
        return b, '#1a2533', 430
    if kind=='desert':
        return STARS+'<circle cx="470" cy="150" r="40" fill="#e9d8a6" opacity="0.85"/><path d="M0,430 Q120,380 240,420 T480,405 T600,415 V430 H0Z" fill="#a9842f" opacity="0.6"/>', '#7a5f2a', 430
    if kind=='jungle':
        b=''.join(f'<path d="M{x},430 C{x-5},{y+60} {x+5},{y+30} {x},{y}" stroke="#2f5a3a" stroke-width="6" fill="none"/><path d="M{x},{y} c-40,-5 -60,20 -70,35 M{x},{y} c40,-5 60,20 70,35 M{x},{y} c-20,-25 -50,-25 -60,-20 M{x},{y} c20,-25 50,-25 60,-20" stroke="#3f7a4a" stroke-width="5" fill="none"/>' for x,y in [(70,250),(530,230),(460,300)])
        return b+'<path d="M0,430 Q150,400 300,425 T600,410 V430H0Z" fill="#244a30"/>', '#1d3a26', 430
    if kind=='sea':
        w=''.join(f'<path d="M0,{y} q25,-8 50,0 t50,0 t50,0 t50,0 t50,0 t50,0 t50,0 t50,0 t50,0 t50,0 t50,0 t50,0" fill="none" stroke="#9fd6ef" stroke-opacity="0.25" stroke-width="2"/>' for y in (440,470,505,540))
        return STARS+w, '#123a5a', 420
    if kind=='deep':
        bub=''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="#9fd6ef" stroke-opacity="0.4"/>' for x,y,r in [(100,200,6),(120,160,4),(500,260,5),(480,210,3),(90,330,3)])
        return '<rect width="600" height="600" fill="#0a2a44" opacity="0.7"/>'+bub, '#0a1f33', 560
    if kind=='sky':
        c='<g fill="#e8f7ff" opacity="0.12"><ellipse cx="130" cy="420" rx="120" ry="30"/><ellipse cx="470" cy="450" rx="140" ry="35"/><ellipse cx="300" cy="520" rx="200" ry="40"/></g>'
        return STARS+c, '#0f2440', 600
    if kind=='void':
        return '<rect width="600" height="600" fill="#05070d"/><circle cx="300" cy="300" r="230" fill="#3a1e5c" opacity="0.25"/>'+STARS, '#0a0a14', 600
    if kind=='steppe':
        return STARS+'<path d="M0,430 L80,380 L150,410 L230,360 L320,405 L400,370 L480,400 L600,365 V430Z" fill="#2c4a66" opacity="0.8"/>', '#24405a', 430
    if kind=='temple':
        cols=''.join(f'<rect x="{x}" y="250" width="22" height="180" fill="#2a2416" stroke="#a9842f" stroke-width="1"/>' for x in (40,90,488,538))
        return STARS+cols+'<rect x="30" y="236" width="90" height="16" fill="#a9842f"/><rect x="478" y="236" width="92" height="16" fill="#a9842f"/>', '#3a2f1c', 430
    if kind=='cave':
        return '<path d="M0,0 H600 V140 C520,120 480,170 420,150 C360,130 320,175 260,150 C200,125 150,170 90,145 C50,130 20,150 0,140 Z" fill="#0f1620"/><g fill="#9fd6ef" opacity="0.5"><circle cx="130" cy="210" r="3"/><circle cx="480" cy="230" r="2.5"/><circle cx="410" cy="190" r="2"/></g>', '#141c26', 440
    if kind=='forest':
        t=''.join(f'<path d="M{x},430 L{x-30},{y+90} L{x-12},{y+90} L{x-28},{y+45} L{x-10},{y+45} L{x},{y} L{x+10},{y+45} L{x+28},{y+45} L{x+12},{y+90} L{x+30},{y+90} Z" fill="#1f3d33" stroke="#3f7a4a" stroke-width="1"/>' for x,y in [(60,250),(120,290),(490,260),(545,300),(430,320)])
        return STARS+t, '#1a3028', 430
    raise ValueError(kind)
def figure(kind, body, title):
    bg, ground, hz = scene(kind)
    return frame(bg+body, ground=ground, horizon=hz, title=title)
def shadow(cx=300, cy=468, rx=95, ry=14):
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="#000" opacity="0.35"/>'
GOLD='#d8b25c'; DGOLD='#a9842f'; NAVY='#0b1626'; DARK='#14202f'; ICE='#9fd6ef'; PALE='#e8f7ff'

def hum(skin="#c9a27a", cloth="#3a4a6a", trim=GOLD, head="round", extra="", weapon="", s=1.0, x=300, y=470, legs=None):
    """umanoide stilizzato frontale, alto ~300px a s=1; y = piedi"""
    legs = legs or cloth
    heads = {
      'round': f'<ellipse cx="0" cy="-262" rx="26" ry="31" fill="{skin}" stroke="{trim}" stroke-width="2.5"/>',
      'jackal': f'<path d="M-22,-250 C-26,-280 -14,-295 0,-292 C14,-295 26,-280 22,-250 C16,-236 -16,-236 -22,-250Z M-18,-282 L-26,-330 L-4,-292Z M18,-282 L26,-330 L4,-292Z M-10,-252 L0,-228 L10,-252Z" fill="{skin}" stroke="{trim}" stroke-width="2.5"/>',
      'lizard': f'<path d="M-22,-248 C-30,-280 -10,-300 8,-296 C30,-292 48,-276 50,-262 C40,-252 20,-248 -22,-248Z M-14,-296 l-6,-22 l14,16 l4,-24 l10,22 l8,-18 l2,24Z" fill="{skin}" stroke="{trim}" stroke-width="2.5"/>',
      'grey': f'<path d="M0,-232 C-14,-232 -40,-260 -40,-290 C-40,-320 -20,-334 0,-334 C20,-334 40,-320 40,-290 C40,-260 14,-232 0,-232Z" fill="{skin}" stroke="{trim}" stroke-width="2.5"/><path d="M-30,-286 C-24,-300 -8,-296 -8,-286 C-10,-276 -24,-274 -30,-286Z M30,-286 C24,-300 8,-296 8,-286 C10,-276 24,-274 30,-286Z" fill="#05070d"/>',
      'none': '',
      'helm': f'<ellipse cx="0" cy="-262" rx="26" ry="31" fill="{skin}" stroke="{trim}" stroke-width="2.5"/><path d="M-30,-262 C-30,-300 30,-300 30,-262 L24,-262 C20,-286 -20,-286 -24,-262Z" fill="{trim}"/>',
    }
    body = f'''<g transform="translate({x},{y}) scale({s})">
<path d="M-26,-150 L-30,0 L-6,0 L0,-120 L6,0 L30,0 L26,-150Z" fill="{legs}" stroke="{trim}" stroke-width="2.5"/>
<path d="M-48,-225 C-40,-235 40,-235 48,-225 L40,-140 L-40,-140Z" fill="{cloth}" stroke="{trim}" stroke-width="2.5"/>
<path d="M-48,-225 C-64,-200 -70,-160 -66,-120 L-52,-122 C-52,-160 -46,-190 -36,-205Z" fill="{cloth}" stroke="{trim}" stroke-width="2.5"/>
<path d="M48,-225 C64,-200 70,-160 66,-120 L52,-122 C52,-160 46,-190 36,-205Z" fill="{cloth}" stroke="{trim}" stroke-width="2.5"/>
<circle cx="-59" cy="-116" r="9" fill="{skin}" stroke="{trim}" stroke-width="2"/><circle cx="59" cy="-116" r="9" fill="{skin}" stroke="{trim}" stroke-width="2"/>
<rect x="-10" y="-238" width="20" height="14" fill="{skin}"/>
{heads[head]}
{weapon}
{extra}
</g>'''
    return body

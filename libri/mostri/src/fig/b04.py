from frame import *
import math
FIG={}
EYES='<circle cx="-9" cy="-266" r="3.5" fill="#0b1626"/><circle cx="9" cy="-266" r="3.5" fill="#0b1626"/>'
SPEAR=lambda c=GOLD: f'<path d="M62,-300 L58,10" stroke="#6b4a2a" stroke-width="6"/><path d="M62,-330 l-10,30 h20z" fill="{c}" stroke="{DGOLD}"/>'
# Vogel: testa a cupola con becco
def vogel(feather, beak="#d8b25c", x=300, s=0.85, cloth=None, weapon="", extra="", y=470):
    head=f'<path d="M-30,-250 C-36,-300 -10,-320 10,-318 C32,-316 40,-296 36,-270 L60,-262 L34,-250 C20,-238 -20,-236 -30,-250Z" fill="{feather}" stroke="{GOLD}" stroke-width="2.5"/><path d="M34,-270 L62,-262 L34,-252Z" fill="{beak}"/><circle cx="16" cy="-282" r="5" fill="#ffcf3a"/><circle cx="17" cy="-282" r="2" fill="{NAVY}"/>'
    return hum(skin=feather, cloth=cloth or feather, legs=feather, head="none", s=s, x=x, y=y, weapon=weapon, extra=head+extra)
# 056 Cultista della Terra Rotonda
lant=f'<path d="M-59,-116 v-10 M-74,-126 h30 v-40 h-30z" stroke="#4a4a50" stroke-width="3" fill="#4a4a50"/><path d="M-44,-160 L120,-240 L120,-60Z" fill="#fff4c2" opacity="0.25"/><path d="M-59,-166 c0,-14 10,-20 14,-10" stroke="{PALE}" stroke-width="3" fill="none"/>'
FIG['056']=('city', shadow(300,470,70,10)+hum(skin="#d8c0a8", cloth="#55555e", legs="#3a3a44", s=0.9, weapon=lant,
  extra=f'<path d="M-34,-250 C-40,-300 -10,-320 0,-320 C10,-320 40,-300 34,-250 C34,-230 20,-226 0,-226 C-20,-226 -34,-230 -34,-250Z" fill="#6a6a72" stroke="{GOLD}" stroke-width="2"/><ellipse cx="0" cy="-260" rx="18" ry="22" fill="#d8c0a8"/>'+'<circle cx="-7" cy="-264" r="3" fill="#0b1626"/><circle cx="7" cy="-264" r="3" fill="#0b1626"/>'
  +f'<circle cx="0" cy="-196" r="12" fill="#4f9cc4" stroke="{GOLD}" stroke-width="2"/><path d="M-12,-196 h24 M0,-208 C-6,-200 -6,-192 0,-184 C6,-192 6,-200 0,-208" stroke="{GOLD}" stroke-width="1.5" fill="none"/>'))
# 057 Disgraziato dello Smog
FIG['057']=('city', '<rect width="600" height="600" fill="#6d7a7a" opacity="0.15"/>'+shadow(300,470,70,10)+hum(skin="#8a8f8a", cloth="#3a3a34", legs="#2a2a26", s=0.9,
  extra=f'<circle cx="-9" cy="-266" r="4" fill="#ff5a3a"/><circle cx="9" cy="-266" r="4" fill="#ff5a3a"/><path d="M-10,-246 q10,-6 20,0" stroke="#1a1a1a" stroke-width="2" fill="none"/><g stroke="#7dff9a" stroke-width="2" fill="none"><path d="M-20,-220 l6,30 l-8,20 M20,-210 l-6,26 l8,24 M-60,-160 l4,30 M60,-170 l-4,30"/></g><circle cx="-59" cy="-116" r="12" fill="#1a1a1a"/><circle cx="59" cy="-116" r="12" fill="#1a1a1a"/><path d="M-70,-108 l-8,12 M-62,-104 l-4,14 M70,-108 l8,12 M62,-104 l4,14" stroke="#1a1a1a" stroke-width="3"/><g fill="#6d7a7a" opacity="0.6"><circle cx="20" cy="-300" r="12"/><circle cx="34" cy="-320" r="16"/><circle cx="20" cy="-346" r="18"/></g>'))
# 058 Guardiano del serraglio
chain=''.join(f'<circle cx="{59+i*12}" cy="{-116+i*7}" r="5" fill="none" stroke="#c8c8d0" stroke-width="2"/>' for i in range(10))
FIG['058']=('city', '<g stroke="#a9842f" stroke-width="4">'+''.join(f'<path d="M{x},250 v180"/>' for x in range(400,560,20))+'</g><path d="M390,250 h170 M390,430 h170" stroke="#a9842f" stroke-width="6"/><circle cx="470" cy="360" r="5" fill="#ffcf3a"/><circle cx="490" cy="360" r="5" fill="#ffcf3a"/>'
  +shadow(250,470,70,10)+hum(skin="#d0a080", cloth="#6b4a2a", legs="#3a3a44", s=0.9, x=240, weapon=chain,
  extra=EYES+f'<path d="M-30,-290 C-30,-306 30,-306 30,-290 L36,-284 H-36Z" fill="#3a2a1a"/><path d="M-20,-248 C-10,-238 10,-238 20,-248" stroke="#3a2a1a" stroke-width="6" fill="none"/><circle cx="0" cy="-200" r="6" fill="{GOLD}"/><path d="M-48,-225 C-70,-230 -80,-200 -70,-180" stroke="#c8b080" stroke-width="2" fill="none"/>'
  +''.join(f'<path d="M-90,{-230+i*12} h40" stroke="#c8b080" stroke-width="1.5"/>' for i in range(5))))
# 059 Wendigo
antl=lambda sx: f'<path d="M{sx*14},-300 C{sx*30},-340 {sx*40},-360 {sx*60},-380 M{sx*30},-330 l{sx*20},-6 M{sx*44},-356 l{sx*-4},-20 M{sx*50},-366 l{sx*20},-4" stroke="{PALE}" stroke-width="5" fill="none" stroke-linecap="round"/>'
FIG['059']=('ice', shadow(300,470,60,10)+hum(skin="#8a9098", cloth="#8a9098", legs="#6a7078", s=0.95, trim=ICE,
  extra=antl(-1)+antl(1)+f'<path d="M-24,-286 C-24,-250 -10,-232 0,-230 C10,-232 24,-250 24,-286" fill="#5a6068"/><circle cx="-10" cy="-270" r="5" fill="#05070d"/><circle cx="10" cy="-270" r="5" fill="#05070d"/><circle cx="-10" cy="-270" r="2" fill="#ff5a3a"/><circle cx="10" cy="-270" r="2" fill="#ff5a3a"/><path d="M-10,-246 l3,10 l3,-10 l3,10 l3,-10 l3,10" stroke="{PALE}" stroke-width="1.5" fill="none"/><g stroke="#5a6068" stroke-width="2"><path d="M-30,-210 h60 M-30,-195 h60 M-30,-180 h60"/></g><path d="M-66,-112 l-10,20 M-60,-108 l-4,22 M-54,-110 l4,20 M66,-112 l10,20 M60,-108 l4,22 M54,-110 l-4,20" stroke="#05070d" stroke-width="3"/>'))
# 060 Il primo Wendigo
FIG['060']=('ice', '<rect x="60" y="250" width="480" height="180" fill="#2a3a4a" stroke="#9fd6ef" stroke-width="2" opacity="0.5"/>'+shadow(300,470,80,12)+hum(skin="#8a9098", cloth="#2a3a6a", legs="#6a7078", s=1.1, trim=ICE,
  extra=antl(-1).replace('stroke-width="5"','stroke-width="6"')+antl(1).replace('stroke-width="5"','stroke-width="6"')+f'<path d="M-24,-286 C-24,-250 -10,-232 0,-230 C10,-232 24,-250 24,-286" fill="#5a6068"/><circle cx="-10" cy="-270" r="5" fill="{PALE}"/><circle cx="10" cy="-270" r="5" fill="{PALE}"/><circle cx="-10" cy="-270" r="2" fill="{NAVY}"/><circle cx="10" cy="-270" r="2" fill="{NAVY}"/><path d="M-48,-225 l-10,-6 h24z M48,-225 l10,-6 h-24z" fill="{GOLD}"/><g fill="{GOLD}"><circle cx="-10" cy="-200" r="3"/><circle cx="-10" cy="-180" r="3"/><circle cx="10" cy="-200" r="3"/><circle cx="10" cy="-180" r="3"/></g><rect x="-90" y="-150" width="36" height="46" fill="#6b4a2a" stroke="{GOLD}" stroke-width="2"/><path d="M66,-112 l14,26 M60,-108 l6,28 M54,-110 l-2,26" stroke="#05070d" stroke-width="3"/>')+human(130,468,48))
# 061 Gewirrbeastie
FIG['061']=('steppe', '<rect width="600" height="430" fill="#b07aff" opacity="0.08"/>'+shadow(300,470,140,12)+f'''
<path d="M170,350 C170,290 230,260 320,262 C400,264 440,300 440,350 C440,380 420,400 410,405 L415,462 L390,462 L385,410 L340,412 L340,462 L315,462 L312,412 L260,412 L258,462 L232,462 L230,405 C190,400 170,380 170,350Z" fill="#c8a870" stroke="{GOLD}" stroke-width="3"/>
<g stroke="#8a5aa0" stroke-width="8" fill="none" opacity="0.8"><path d="M230,270 l-6,60 M280,262 l-4,70 M330,262 l-4,70 M380,270 l-6,60"/></g>
<path d="M170,330 C140,310 110,320 90,340 C80,360 85,390 100,400 C120,405 140,390 150,370 C160,360 170,355 178,355Z" fill="#c8a870" stroke="{GOLD}" stroke-width="3"/>
<ellipse cx="92" cy="380" rx="14" ry="18" fill="#a08850" stroke="{GOLD}" stroke-width="2"/><circle cx="88" cy="372" r="3" fill="{NAVY}"/><circle cx="88" cy="388" r="3" fill="{NAVY}"/>
<circle cx="120" cy="345" r="5" fill="{NAVY}"/>
<path d="M140,322 l-6,-20 l16,14z" fill="#c8a870" stroke="{GOLD}" stroke-width="2"/>
<g fill="#b07aff" opacity="0.6"><circle cx="60" cy="390" r="12"/><circle cx="44" cy="370" r="9"/><circle cx="50" cy="410" r="7"/><circle cx="30" cy="392" r="6"/></g>
<g fill="#7dfcff" opacity="0.6"><circle cx="40" cy="350" r="4"/><circle cx="26" cy="420" r="4"/></g>
<path d="M440,330 C470,320 480,340 470,360" stroke="#c8a870" stroke-width="6" fill="none"/>''')
# 062 Granatiere Pilzlander
musket=f'<path d="M59,-116 L70,-340" stroke="#6b4a2a" stroke-width="7"/><path d="M70,-340 L72,-380" stroke="{PALE}" stroke-width="3"/>'
FIG['062']=('steppe', '<g fill="#d8b25c" opacity="0.35">'+''.join(f'<circle cx="{x}" cy="{y}" r="2"/>' for x,y in [(100,200),(140,260),(180,180),(420,220),(470,280),(520,190),(380,150),(220,120),(80,320),(500,340)])+'</g>'
  +shadow(300,470,70,10)+hum(skin="#e0c0a0", cloth="#1f2f5a", legs="#e8e8e8", s=0.9, weapon=musket,
  extra=f'<path d="M-28,-280 C-28,-310 28,-310 28,-280Z" fill="#1a1a22" stroke="{GOLD}" stroke-width="1.5"/><path d="M0,-306 v-24" stroke="{GOLD}" stroke-width="4"/><ellipse cx="0" cy="-334" rx="12" ry="7" fill="#b03a2a"/><g fill="{PALE}"><circle cx="-4" cy="-336" r="2"/><circle cx="5" cy="-333" r="2"/></g><path d="M-20,-256 h40 v14 h-40z" fill="#e8e8e8" stroke="#c8c8c8"/><circle cx="-9" cy="-270" r="4" fill="{GOLD}"/><circle cx="9" cy="-270" r="4" fill="{GOLD}"/><path d="M-48,-225 h96 v8 h-96z" fill="#b03a2a"/><path d="M-36,-210 L36,-150 M36,-210 L-36,-150" stroke="{PALE}" stroke-width="4"/>'))
# 063 Goblin corsaro di Aten
EARSL=lambda c: f'<path d="M-24,-270 C-50,-280 -70,-300 -80,-300 C-66,-284 -50,-262 -26,-256z M24,-270 C50,-280 70,-300 80,-300 C66,-284 50,-262 26,-256z" fill="{c}" stroke="{GOLD}" stroke-width="1.5"/>'
notes='<g fill="#d8b25c">'+''.join(f'<g transform="translate({x},{y})"><ellipse rx="7" ry="5"/><path d="M6,0 v-24 l10,6" stroke="#d8b25c" stroke-width="2" fill="none"/></g>' for x,y in [(120,160),(470,140),(520,230),(90,260),(420,90)])+'</g>'
FIG['063']=('jungle', notes+shadow(300,470,50,8)+hum(skin="#7a9a5a", cloth="#c8b080", legs="#6b4a2a", s=0.6,
  weapon=f'<path d="M-59,-116 L-160,-210" stroke="#6b4a2a" stroke-width="6"/>',
  extra=EARSL("#7a9a5a")+'<circle cx="-9" cy="-266" r="4" fill="#ffcf3a"/><circle cx="9" cy="-266" r="4" fill="#ffcf3a"/><path d="M-12,-248 l4,4 l4,-4 l4,4 l4,-4 l4,4" stroke="#e8f7ff" stroke-width="2" fill="none"/><path d="M-30,-288 C-20,-300 20,-300 30,-288 L36,-282 H-36Z" fill="#b03a2a"/><path d="M30,-200 L80,-150" stroke="#c4a060" stroke-width="6"/>'))
# 064 Sciame del coro
dots=''.join(f'<path d="M{300+r*math.cos(t):.0f},{290+0.7*r*math.sin(t):.0f} l6,-3 l-2,5 z" fill="{["#d8b25c","#9fd6ef","#e8f7ff","#7dfcff"][i%4]}"/>' for i,(r,t) in enumerate([(30+((k*37)%170), k*0.61) for k in range(220)]))
FIG['064']=('forest', '<g fill="none" stroke="#d8b25c" stroke-width="2" opacity="0.5">'+''.join(f'<path d="M80,{y} C200,{y-40} 400,{y+40} 520,{y}"/>' for y in (240,260,280,300,320))+'</g>'+dots
  +'<g fill="none" stroke="#e8f7ff" stroke-width="3" opacity="0.7"><path d="M300,160 a130,130 0 0 1 0,260 M300,140 a150,150 0 0 0 0,300"/></g>'+human(470,470,48))
# 065 Guardiano della Guglia smorzatrice
eng=''.join(f'<path d="M{x},{y} h20 v10 h-20z" fill="none" stroke="#3a3a4a" stroke-width="1.5"/>' for x in (270,310) for y in range(150,400,30))
FIG['065']=('jungle', '<rect width="600" height="600" fill="#05070d" opacity="0.35"/><circle cx="300" cy="290" r="170" fill="#05070d" opacity="0.4" stroke="#9fd6ef" stroke-opacity="0.3" stroke-dasharray="4 8"/>'+shadow(300,470,90,12)+f'''
<path d="M300,60 L250,130 L240,460 L360,460 L350,130Z" fill="#14141a" stroke="{GOLD}" stroke-width="3"/>
{eng}
<path d="M248,190 C200,210 180,260 186,320 L210,320 C210,270 220,240 246,226Z M352,190 C400,210 420,260 414,320 L390,320 C390,270 380,240 354,226Z" fill="#14141a" stroke="{GOLD}" stroke-width="2.5"/>
<rect x="176" y="316" width="44" height="44" fill="#14141a" stroke="{GOLD}" stroke-width="2"/><rect x="380" y="316" width="44" height="44" fill="#14141a" stroke="{GOLD}" stroke-width="2"/>
<path d="M280,110 h40" stroke="#9fd6ef" stroke-width="4"/>
<g stroke="#9fd6ef" stroke-width="3" opacity="0.6"><path d="M120,200 l20,20 M140,200 l-20,20 M460,250 l20,20 M480,250 l-20,20"/></g>''')
# 066 Cavaliere dell'orda Choban
FIG['066']=('steppe', shadow(300,470,160,12)+f'''
<path d="M140,370 C140,310 200,280 300,282 C400,284 460,320 460,370 C460,400 440,410 430,412 L432,462 L405,462 L400,415 L200,415 L196,462 L170,462 L168,410 C150,400 140,390 140,370Z" fill="#7a6a4a" stroke="{GOLD}" stroke-width="3"/>
<g fill="#5a4a30" stroke="{GOLD}" stroke-width="1.5">'''+''.join(f'<path d="M{x},{300-int(10*math.sin((x-160)/280*3.14))} l12,-18 l12,18z"/>' for x in range(170,440,30))+f'''</g>
<path d="M140,360 C110,350 90,370 92,390 C110,396 130,390 150,385Z" fill="#7a6a4a" stroke="{GOLD}" stroke-width="2.5"/><circle cx="108" cy="378" r="3" fill="{NAVY}"/>
<path d="M460,350 C490,350 510,370 520,400 L500,400 C490,380 480,370 460,370Z" fill="#7a6a4a" stroke="{GOLD}" stroke-width="2.5"/><circle cx="520" cy="400" r="10" fill="#5a4a30" stroke="{GOLD}"/>'''
  +vogel("#a07a3a", s=0.5, x=300, y=320, cloth="#6b3a2a", weapon=SPEAR()))
# 067 Tuffatore balikchi
FIG['067']=('sea', '<path d="M0,420 h600 v180 h-600z" fill="#4f9cc4" opacity="0.25"/>'+shadow(300,470,60,8)+vogel("#4a7aa0", beak="#e9d8a6", s=0.85,
  weapon=f'<path d="M59,-116 L62,-320" stroke="#c4a060" stroke-width="5"/><path d="M62,-340 l-8,22 h16z" fill="{PALE}"/><path d="M54,-320 l-10,-8" stroke="{PALE}" stroke-width="3"/>',
  extra=f'<path d="M-66,-120 l-10,14 l8,-2 l2,8 l6,-10" fill="#4a7aa0" stroke="{GOLD}" stroke-width="1.5"/><path d="M-60,-100 C-80,-60 -70,-40 -40,-40 C-20,-50 -30,-90 -48,-104Z" fill="none" stroke="#c8b080" stroke-width="2"/><g fill="{PALE}"><circle cx="-56" cy="-60" r="4"/><circle cx="-46" cy="-54" r="4"/></g>'))
# 068 Cercatore di caverne mayara
FIG['068']=('cave', '<g fill="#7dfcff" opacity="0.7"><path d="M80,430 l10,-30 l10,30z M110,430 l8,-22 l8,22z M500,430 l12,-36 l12,36z"/></g><g fill="#b07aff" opacity="0.7"><path d="M470,430 l8,-24 l8,24z"/></g>'+shadow(300,470,45,8)+vogel("#8a7a6a", s=0.55,
  weapon=f'<path d="M59,-116 L80,-240" stroke="#6b4a2a" stroke-width="7"/><path d="M40,-240 C60,-260 100,-260 120,-230 C100,-240 70,-244 50,-232Z" fill="#c8c8d0" stroke="{GOLD}" stroke-width="2"/>',
  extra=f'<g fill="#7dfcff"><circle cx="-20" cy="-220" r="5"/><circle cx="0" cy="-214" r="5"/><circle cx="20" cy="-220" r="5"/></g><circle cx="0" cy="-196" r="10" fill="#fff4c2"/><circle cx="0" cy="-196" r="24" fill="url(#glow)"/>'))
# 069 Custode della luce buzavchi
FIG['069']=('temple', shadow(300,470,60,8)+vogel("#e8eef4", beak="#c8c8d0", s=0.9, cloth="#6a7aa0",
  weapon=f'<path d="M59,-116 L62,-330" stroke="#c4a060" stroke-width="7"/><circle cx="62" cy="-350" r="16" fill="#fff4c2" stroke="{GOLD}" stroke-width="2"/><circle cx="62" cy="-350" r="70" fill="url(#glow)"/>',
  extra='<path d="M-48,-225 C-60,-150 -64,-60 -60,0 L60,0 C64,-60 60,-150 48,-225Z" fill="#6a7aa0" stroke="#d8b25c" stroke-width="2" opacity="0.9"/>'))
# 070 Maiale dei labirinti
walls=''.join(f'<path d="{d}" fill="none" stroke="#6b4a2a" stroke-width="16" stroke-linecap="round"/>' for d in ["M60,440 v-80 h120","M240,350 h120 v40","M420,360 h120 v80","M100,520 h160","M340,520 h160 v-40"])
FIG['070']=('jungle', walls+'<g fill="#7a4a8a">'+''.join(f'<circle cx="{x}" cy="{y}" r="5"/>' for x,y in [(80,360),(130,358),(270,346),(330,346),(450,356),(520,356),(150,518),(400,518)])+'</g>'+shadow(300,470,100,10)+f'''
<path d="M200,410 C200,370 240,350 300,352 C360,354 390,375 395,410 C398,430 390,440 380,442 L384,470 L364,470 L360,445 L320,446 L318,470 L298,470 L296,446 L250,446 L248,470 L228,470 L226,440 C210,436 200,425 200,410Z" fill="#8a6a4a" stroke="{GOLD}" stroke-width="3"/>
<path d="M200,400 C180,395 160,400 150,410 C150,425 165,432 180,432 C190,430 200,425 205,420Z" fill="#8a6a4a" stroke="{GOLD}" stroke-width="2.5"/>
<ellipse cx="150" cy="418" rx="8" ry="10" fill="#c09070" stroke="{GOLD}" stroke-width="1.5"/>
<path d="M160,428 C150,440 140,440 135,432" stroke="{PALE}" stroke-width="4" fill="none"/>
<circle cx="178" cy="404" r="3" fill="{NAVY}"/><path d="M190,385 l4,-16 l8,14z" fill="#8a6a4a" stroke="{GOLD}" stroke-width="1.5"/>
<g stroke="#5a3a2a" stroke-width="2"><path d="M240,360 l4,-8 M270,354 l4,-8 M300,353 l4,-8 M330,355 l4,-8 M360,362 l4,-8"/></g>
<path d="M395,400 c14,-6 18,6 10,12" stroke="#8a6a4a" stroke-width="4" fill="none"/>''')
# 071 Boschetto mimetico di Mnevis
FIG['071']=('forest', f'''
<g opacity="0.55"><path d="M200,430 v-90 h200 v90z" fill="#8a6a4a" stroke="{GOLD}" stroke-width="2"/><path d="M190,340 L300,270 L410,340Z" fill="#6b2a1a" stroke="{GOLD}" stroke-width="2"/><rect x="285" y="380" width="30" height="50" fill="#fff4c2"/><rect x="225" y="360" width="30" height="24" fill="#fff4c2"/><rect x="345" y="360" width="30" height="24" fill="#fff4c2"/></g>
<g fill="#2f5a3a" stroke="#3f7a4a" stroke-width="2" opacity="0.85"><circle cx="160" cy="250" r="60"/><circle cx="440" cy="250" r="60"/><circle cx="300" cy="200" r="70"/></g>
<path d="M150,300 v130 M450,300 v130 M300,260 v20" stroke="#4a3a2a" stroke-width="18"/>
<g stroke="#3f7a4a" stroke-width="8" fill="none" stroke-linecap="round"><path d="M150,380 C100,400 80,450 120,480 C140,490 160,470 150,455"/><path d="M450,380 C500,400 520,450 480,480 C460,490 440,470 450,455"/><path d="M300,430 C300,480 260,500 230,520"/></g>
<g fill="#b03a2a"><circle cx="140" cy="240" r="6"/><circle cx="460" cy="240" r="6"/><circle cx="300" cy="180" r="6"/></g>'''+human(90,470,45))
# 072 Predatore invisibile di Ysianesia
FIG['072']=('jungle', shadow(300,470,120,10)+f'''
<path d="M180,380 C180,330 230,310 300,312 C370,314 410,330 420,370 C425,390 415,405 405,410 L410,462 L388,462 L383,414 L330,416 L330,462 L308,462 L305,416 L250,416 L248,462 L226,462 L224,410 C195,405 180,395 180,380Z" fill="#9fd6ef" fill-opacity="0.12" stroke="{PALE}" stroke-width="2" stroke-dasharray="8 6"/>
<path d="M180,365 C150,350 120,360 112,380 C110,400 130,410 150,405 C165,400 178,390 185,385Z" fill="#9fd6ef" fill-opacity="0.12" stroke="{PALE}" stroke-width="2" stroke-dasharray="8 6"/>
<path d="M420,360 C460,340 490,350 520,330" stroke="{PALE}" stroke-width="2" stroke-dasharray="8 6" fill="none"/>
<circle cx="135" cy="378" r="4" fill="#ffcf3a"/>
<g fill="#05070d" opacity="0.6">'''+''.join(f'<ellipse cx="{x}" cy="{y}" rx="9" ry="5"/>' for x,y in [(120,520),(170,505),(220,520),(270,505),(470,520),(520,505)])+'</g>'+human(520,470,48))
# 073 Ospite del parassita antilliano
FIG['073']=('jungle', shadow(300,470,130,12)+f'''
<path d="M190,360 C190,310 240,290 300,292 C360,294 400,310 410,350 C415,370 405,385 395,390 L400,462 L378,462 L373,394 L330,396 L330,462 L308,462 L305,396 L250,396 L248,462 L226,462 L224,390 C200,385 190,375 190,360Z" fill="#8a6a4a" stroke="{GOLD}" stroke-width="3"/>
<path d="M195,340 C180,300 170,260 150,240 C130,230 120,240 125,255 C135,270 140,300 150,330Z" fill="#8a6a4a" stroke="{GOLD}" stroke-width="2.5"/>
<path d="M130,240 C120,220 100,210 90,200 M140,236 C140,210 150,190 170,180" stroke="#c8b080" stroke-width="4" fill="none"/>
<circle cx="138" cy="252" r="4" fill="#d8dcd0"/>
<g fill="#b04a7a" stroke="{GOLD}" stroke-width="1.5">'''+''.join(f'<circle cx="{x}" cy="{y}" r="{r}"/>' for x,y,r in [(240,320,14),(290,305,10),(340,330,16),(380,320,9),(300,350,8)])+f'''</g>
<g stroke="#b04a7a" stroke-width="6" fill="none" stroke-linecap="round"><path d="M340,315 C360,260 420,240 460,260 C480,270 470,290 455,285"/><path d="M240,306 C220,250 240,200 280,190"/><path d="M380,312 C420,300 470,320 500,360"/></g>
<g fill="#b04a7a" opacity="0.7">'''+''.join(f'<circle cx="{x}" cy="{y}" r="2"/>' for x,y in [(480,200),(500,220),(470,180),(520,240),(90,300)])+'</g>')
# 074 L'Uomo Qualunque
faces=''.join(f'<g transform="translate({x},{y})"><ellipse rx="26" ry="32" fill="#e8d8b8" stroke="{GOLD}" stroke-width="2.5"/><circle cx="-9" cy="-4" r="3" fill="{NAVY}"/><circle cx="9" cy="-4" r="3" fill="{NAVY}"/><path d="M-8,14 h16" stroke="{NAVY}" stroke-width="2"/></g>' for x,y in [(300,120),(240,140),(360,140),(200,180),(400,180)])
FIG['074']=('void', f'''<path d="M300,250 C200,140 90,140 40,200 C100,210 120,240 130,280 C180,270 240,270 280,290Z M300,250 C400,140 510,140 560,200 C500,210 480,240 470,280 C420,270 360,270 320,290Z" fill="#d8b25c" fill-opacity="0.3" stroke="{GOLD}" stroke-width="2.5"/>
<path d="M200,230 C190,280 180,350 200,420 L400,420 C420,350 410,280 400,230 C360,200 240,200 200,230Z" fill="#6a3a5a" stroke="{GOLD}" stroke-width="3"/>
<ellipse cx="300" cy="340" rx="70" ry="60" fill="#8a4a6a" stroke="{GOLD}" stroke-width="2.5"/>
{faces}
<g fill="url(#gold)" stroke="{DGOLD}" stroke-width="2">'''+''.join(f'<g transform="translate({x},{y})"><circle r="22"/><path d="M0,-14 L4,-4 L14,-4 L6,4 L9,14 L0,8 L-9,14 L-6,4 L-14,-4 L-4,-4Z" fill="{DGOLD}"/></g>' for x,y in [(110,330),(490,330),(160,450),(440,450)])+f'''</g>
<path d="M230,420 l-10,50 M270,420 l-4,50 M330,420 l4,50 M370,420 l10,50" stroke="#6a3a5a" stroke-width="18" stroke-linecap="round"/>''')
# 075 Zhuado
zh=lambda x,c: f'''<g transform="translate({x},0)">
<path d="M-70,460 C-90,400 -80,300 -40,260 C-20,240 20,240 40,260 C80,300 90,400 70,460Z" fill="{c}" stroke="{GOLD}" stroke-width="3"/>
<ellipse cx="0" cy="250" rx="50" ry="44" fill="{c}" stroke="{GOLD}" stroke-width="3"/>
<ellipse cx="-18" cy="244" rx="12" ry="15" fill="{PALE}"/><ellipse cx="18" cy="244" rx="12" ry="15" fill="{PALE}"/>
<circle cx="-16" cy="248" r="7" fill="{NAVY}"/><circle cx="20" cy="248" r="7" fill="{NAVY}"/>
<path d="M-10,272 q10,6 20,0" stroke="{NAVY}" stroke-width="2" fill="none"/></g>'''
FIG['075']=('steppe', shadow(300,470,170,12)+zh(220,"#c890a0")+zh(380,"#a0a8d0")
  +f'<path d="M270,330 C300,300 320,310 330,330" stroke="#c890a0" stroke-width="22" fill="none" stroke-linecap="round"/><path d="M330,340 C300,370 280,360 272,345" stroke="#a0a8d0" stroke-width="20" fill="none" stroke-linecap="round"/>'
  +'<path d="M300,190 c-12,-16 -30,-4 -20,10 l20,20 l20,-20 c10,-14 -8,-26 -20,-10z" fill="#e05a6a" opacity="0.8"/>')
# 076 Moaiman
club=f'<path d="M59,-116 L80,-300" stroke="#1a1a22" stroke-width="14"/><path d="M80,-300 l-14,-40 l28,0z" fill="#1a1a22" stroke="#7dfcff" stroke-width="1.5"/>'
FIG['076']=('sea', '<circle cx="470" cy="130" r="36" fill="#05070d" stroke="#d8b25c" stroke-width="2"/>'+shadow(300,470,90,12)+hum(skin="#7a7a78", cloth="#7a7a78", legs="#5a5a58", s=1.15, weapon=club,
  extra=f'<path d="M-26,-296 h52 v66 h-52z" fill="#7a7a78" stroke="{GOLD}" stroke-width="2.5"/><path d="M-22,-280 h16 M6,-280 h16" stroke="#3a3632" stroke-width="5"/><ellipse cx="-14" cy="-270" rx="6" ry="4" fill="{PALE}"/><ellipse cx="14" cy="-270" rx="6" ry="4" fill="{PALE}"/><circle cx="-14" cy="-270" r="2" fill="#1a1a22"/><circle cx="14" cy="-270" r="2" fill="#1a1a22"/><path d="M0,-268 l-6,24 h12z" fill="#5a5650"/><path d="M-10,-238 h20" stroke="#3a3632" stroke-width="4"/>'
  +'<path d="M-50,-228 C-80,-200 -90,-120 -80,-60 L-56,-70 C-60,-130 -54,-190 -40,-215Z M50,-228 C80,-200 90,-120 80,-60 L56,-70 C60,-130 54,-190 40,-215Z" fill="#b03a2a" stroke="#d8b25c" stroke-width="2"/>')+human(140,468,48))
# 077 Delfino d'assalto di Rapa Nui
FIG['077']=('sea', '<path d="M380,430 l200,0 l-30,40 h-140z" fill="#6b4a2a" stroke="#d8b25c" stroke-width="2"/><path d="M470,430 v-180" stroke="#d8b25c" stroke-width="3"/><path d="M470,260 l70,40 l-70,40z" fill="#e8e8e8" opacity="0.8"/>'+f'''
<path d="M120,420 C140,320 230,240 330,230 C380,226 420,240 440,260 L470,250 L450,280 C440,300 420,320 380,330 C320,340 250,380 200,440Z" fill="#4a5560" stroke="{GOLD}" stroke-width="3"/>
<path d="M200,440 C230,400 300,360 380,330 C340,370 270,410 230,450Z" fill="#c8ccd0" stroke="{GOLD}" stroke-width="2"/>
<path d="M300,240 C300,200 320,180 340,170 C340,200 336,220 330,232Z" fill="#4a5560" stroke="{GOLD}" stroke-width="2.5"/>
<path d="M120,420 C100,440 80,450 60,445 C80,430 90,410 100,400 C90,380 80,370 70,360 C100,360 115,380 125,410Z" fill="#4a5560" stroke="{GOLD}" stroke-width="2.5"/>
<circle cx="410" cy="262" r="5" fill="{PALE}"/><circle cx="410" cy="262" r="2.5" fill="{NAVY}"/>
<path d="M440,276 l4,6 l4,-6 l4,6 l4,-6" stroke="{PALE}" stroke-width="2" fill="none"/>
<g stroke="#e05a4a" stroke-width="4" fill="none"><path d="M260,280 l20,30 M280,270 l20,30 M300,262 l20,30"/></g>
<g fill="{PALE}" opacity="0.8"><circle cx="160" cy="460" r="6"/><circle cx="140" cy="480" r="4"/><circle cx="180" cy="490" r="5"/></g>''')
# 078 Foca predatrice
FIG['078']=('sea', '<path d="M0,430 Q300,400 600,430 V470 H0Z" fill="#c8a870" opacity="0.8"/>'+shadow(300,470,160,12)+f'''
<path d="M120,460 C110,400 160,320 260,300 C340,285 420,310 470,360 C500,390 510,430 500,460Z" fill="#6a6a70" stroke="{GOLD}" stroke-width="3"/>
<path d="M260,300 C240,250 260,200 310,190 C360,185 390,220 380,270 C376,290 360,300 340,302Z" fill="#6a6a70" stroke="{GOLD}" stroke-width="3"/>
<ellipse cx="310" cy="250" rx="34" ry="24" fill="#8a8a90" stroke="{GOLD}" stroke-width="2"/>
<path d="M296,262 l-4,30 l10,-26 M324,262 l4,30 l-10,-26" fill="#e0c870" stroke="#a9842f"/>
<circle cx="292" cy="224" r="5" fill="{NAVY}"/><circle cx="332" cy="224" r="5" fill="{NAVY}"/>
<g fill="#4a4a50" opacity="0.7">'''+''.join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r/2.5:.0f}"/>' for x,y,r in [(200,380,8),(380,360,10),(250,420,9),(420,420,7),(330,400,6)])+f'''</g>
<path d="M480,450 C520,440 550,455 560,470 C530,470 510,465 490,465Z" fill="#6a6a70" stroke="{GOLD}" stroke-width="2"/>
<g fill="#4a4a50" stroke="#a9842f" stroke-width="1"><ellipse cx="80" cy="440" rx="30" ry="12"/><ellipse cx="540" cy="425" rx="24" ry="10"/></g>''')
# 079 Blemmye barbaro
FIG['079']=('sea', shadow(300,470,100,12)+hum(skin="#7a4a30", cloth="#7a4a30", legs="#4a3a2a", head="none", s=1.25,
  extra=f'<path d="M-48,-225 C-40,-240 40,-240 48,-225" stroke="{GOLD}" stroke-width="2.5" fill="#7a4a30"/><path d="M-36,-216 L36,-216 L30,-150 L-30,-150Z" fill="#a08870" stroke="{GOLD}" stroke-width="2"/><path d="M-30,-205 l22,10 M30,-205 l-22,10" stroke="#1a1a1a" stroke-width="4"/><ellipse cx="-16" cy="-190" rx="8" ry="5" fill="#ff5a3a"/><ellipse cx="16" cy="-190" rx="8" ry="5" fill="#ff5a3a"/><path d="M-18,-166 C-10,-176 10,-176 18,-166 L14,-160 L-14,-160Z" fill="#3a1a1a"/><path d="M-14,-166 l3,6 l3,-6 l3,6 l3,-6 l3,6 l3,-6" stroke="{PALE}" stroke-width="1.5" fill="none"/><g stroke="#3a2a1a" stroke-width="2"><path d="M-40,-140 l20,30 M30,-130 l10,40 M-60,-200 l10,20 M55,-190 l-8,20"/></g><circle cx="-59" cy="-116" r="16" fill="#7a4a30" stroke="{GOLD}" stroke-width="2"/><circle cx="59" cy="-116" r="16" fill="#7a4a30" stroke="{GOLD}" stroke-width="2"/>')+human(130,468,46))
# 080 Supremosauro
FIG['080']=('jungle', shadow(330,470,200,14)+f'''
<path d="M200,360 C200,300 260,270 360,272 C450,274 500,310 505,360 C508,390 495,405 485,410 L490,465 L455,465 L450,415 L410,418 L410,465 L375,465 L372,418 L290,418 L288,465 L253,465 L250,410 C220,400 200,385 200,360Z" fill="#7a5a3a" stroke="{GOLD}" stroke-width="3"/>
<path d="M505,350 C540,340 570,360 600,350 L600,380 C570,385 540,380 500,385Z" fill="#7a5a3a" stroke="{GOLD}" stroke-width="2.5"/>
<path d="M220,320 C200,260 180,190 150,140 C140,120 150,100 170,104 C190,110 200,140 215,180 C230,230 245,280 260,300Z" fill="#7a5a3a" stroke="{GOLD}" stroke-width="3"/>
<path d="M150,140 C120,130 100,130 90,140 C100,155 130,160 160,158Z" fill="#7a5a3a" stroke="{GOLD}" stroke-width="2.5"/>
<path d="M100,140 L70,110 L108,132Z" fill="{PALE}" stroke="{DGOLD}" stroke-width="2"/>
<circle cx="135" cy="134" r="4" fill="#ffcf3a"/>
<g stroke="#b8642a" stroke-width="4" fill="none" opacity="0.7"><path d="M280,290 l6,30 M320,282 l6,32 M360,280 l6,32 M400,284 l6,30 M440,292 l6,28"/></g>
<g stroke="#5a3a1a" stroke-width="2"><path d="M180,160 l10,6 M190,190 l10,6 M200,220 l10,6"/></g>'''+human(90,468,40))

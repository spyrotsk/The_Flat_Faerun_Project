from frame import *
import math
FIG={}
SPEAR=lambda c=GOLD: f'<path d="M62,-300 L58,10" stroke="#6b4a2a" stroke-width="6"/><path d="M62,-330 l-10,30 h20z" fill="{c}" stroke="{DGOLD}"/>'
EYES='<circle cx="-9" cy="-266" r="3.5" fill="#0b1626"/><circle cx="9" cy="-266" r="3.5" fill="#0b1626"/>'
EARS=lambda c: f'<path d="M-24,-270 l-22,-14 l20,26z M24,-270 l22,-14 l-20,26z" fill="{c}" stroke="{GOLD}" stroke-width="1.5"/>'
# 031 Leprecauno
FIG['031']=('forest', shadow(280,470,80,10)+hum(skin="#e8c0a0", cloth="#2f6a3a", legs="#5a4a3a", s=0.55, x=260,
  weapon=f'<path d="M59,-116 L70,0" stroke="#4a3020" stroke-width="7"/><circle cx="59" cy="-120" r="10" fill="#4a3020"/>',
  extra=EYES+EARS("#e8c0a0")+f'<path d="M-24,-250 C-20,-210 20,-210 24,-250 C10,-240 -10,-240 -24,-250Z" fill="#c0502a"/><path d="M-40,-286 h80 l-8,-8 h-64z M-26,-294 l4,-40 h44 l4,40z" fill="#2f6a3a" stroke="{GOLD}" stroke-width="2"/><rect x="-24" y="-300" width="48" height="8" fill="{GOLD}"/>')
  +f'''<ellipse cx="400" cy="440" rx="60" ry="30" fill="#7a6a6a" stroke="{GOLD}" stroke-width="2"/><circle cx="458" cy="425" r="20" fill="#7a6a6a" stroke="{GOLD}" stroke-width="2"/><circle cx="465" cy="420" r="3" fill="#ff5a3a"/><path d="M340,445 C300,450 290,470 270,468" stroke="#c09090" stroke-width="4" fill="none"/><path d="M450,405 l4,-12 l8,10" fill="#c09090"/>
<path d="M150,470 h60 l-6,-30 h-48z" fill="#1a1a22" stroke="{GOLD}" stroke-width="2"/><g fill="{GOLD}"><circle cx="165" cy="436" r="7"/><circle cx="180" cy="432" r="7"/><circle cx="195" cy="436" r="7"/><circle cx="172" cy="426" r="6"/></g>''')
# 032 Orco-Brownie cavaliere d'uccello
FIG['032']=('steppe', shadow(300,470,120,12)+f'''
<path d="M200,330 C200,280 260,260 330,270 C400,280 430,320 410,360 C390,390 320,400 260,390 C220,380 200,360 200,330Z" fill="#7a5a3a" stroke="{GOLD}" stroke-width="3"/>
<path d="M400,300 C420,250 420,200 430,170 C440,150 470,150 480,165 C470,180 460,200 455,230 C450,260 440,290 420,320Z" fill="#7a5a3a" stroke="{GOLD}" stroke-width="3"/>
<path d="M478,160 C510,160 520,180 515,195 C500,195 485,190 475,185Z" fill="{GOLD}" stroke="{DGOLD}" stroke-width="2"/>
<circle cx="462" cy="168" r="4" fill="{NAVY}"/>
<path d="M200,320 C170,310 150,330 140,350 C170,345 185,345 205,350Z" fill="#5a3a2a" stroke="{GOLD}" stroke-width="2"/>
<path d="M280,390 L270,462 h-20 M340,390 L350,462 h20" stroke="#d8b25c" stroke-width="8" fill="none"/>'''
  +hum(skin="#8a9a5a", cloth="#6a3a2a", s=0.45, x=300, y=345, extra=EARS("#8a9a5a")+EYES+'<path d="M-26,-262 C-40,-230 -36,-200 -30,-180 M26,-262 C40,-230 36,-200 30,-180" stroke="#2a2a20" stroke-width="6" fill="none"/>',
     weapon='<path d="M59,-116 L140,-260" stroke="#c4a060" stroke-width="5"/><path d="M-59,-116 C-120,-150 -160,-120 -200,-160" stroke="#7aa04a" stroke-width="4" fill="none"/>'))
# 033 Gnomo minatore-inventore
FIG['033']=('cave', '<path d="M60,440 Q120,360 200,440Z" fill="#3a2a1a" stroke="#d8b25c" stroke-width="2"/><path d="M110,440 q20,-30 40,0z" fill="#05070d"/>'+shadow(320,470,70,10)+hum(skin="#e0b090", cloth="#5a4a3a", legs="#3a3a44", s=0.6, x=320,
  weapon=f'<g transform="rotate(25 59 -116)"><rect x="54" y="-200" width="12" height="90" fill="#8a8a90" stroke="{GOLD}"/><path d="M44,-210 h32 v14 h-10 v-6 h-12 v6 h-10z" fill="#8a8a90" stroke="{GOLD}"/></g>',
  extra=EARS("#e0b090")+f'<path d="M-26,-258 C-40,-200 -20,-150 0,-140 C20,-150 40,-200 26,-258 C14,-244 -14,-244 -26,-258Z" fill="#e8e8e8" stroke="{GOLD}" stroke-width="1.5"/><circle cx="-11" cy="-272" r="9" fill="#9fd6ef" stroke="#6b4a2a" stroke-width="3"/><circle cx="11" cy="-272" r="9" fill="#9fd6ef" stroke="#6b4a2a" stroke-width="3"/><path d="M-28,-290 C-28,-320 28,-320 28,-290Z" fill="#c8a040" stroke="{GOLD}"/><circle cx="0" cy="-300" r="6" fill="#fff4c2"/>')
  +'<circle cx="420" cy="380" r="14" fill="#3a3a44" stroke="#d8b25c" stroke-width="2"/><path d="M420,366 l6,-14" stroke="#c0401a" stroke-width="3"/><circle cx="428" cy="348" r="10" fill="url(#fire)"/>')
# 034 Mercenario hobgoblin
sword=f'<path d="M59,-116 L64,-300" stroke="{PALE}" stroke-width="7"/><path d="M44,-120 h30" stroke="{GOLD}" stroke-width="5"/>'
FIG['034']=('sea', shadow(300,470,70,10)+hum(skin="#9a6a5a", cloth="#5a3a2a", legs="#2a2a30", s=0.85, weapon=sword,
  extra=EARS("#9a6a5a")+f'<path d="M-30,-284 C-20,-300 20,-300 30,-284 L34,-274 H-34Z" fill="#b03a2a"/><path d="M-6,-246 l2,8 l2,-8 M6,-246 l-2,8 l-2,-8" fill="{PALE}" stroke="{PALE}" stroke-width="2"/><path d="M-14,-268 l8,2 M14,-268 l-8,2" stroke="#1a1a22" stroke-width="3"/><path d="M-48,-225 h96 v12 h-96z M-40,-200 h80 v12 h-80z" fill="#8a8a90" stroke="{GOLD}"/><circle cx="-12" cy="-262" r="3" fill="#ffcf3a"/><circle cx="12" cy="-262" r="3" fill="#ffcf3a"/>'))
# 035 Allevatore noshyvollo
FIG['035']=('jungle', shadow(260,470,70,10)+hum(skin="#7a4a2a", cloth="#c0502a", legs="#e0a030", s=0.85, x=240, weapon=SPEAR("#c8c8d0"),
  extra=EYES+f'<path d="M-40,-200 c10,10 20,10 30,0 c10,10 20,10 30,0 c10,10 20,10 30,0" stroke="{GOLD}" stroke-width="3" fill="none"/><circle cx="0" cy="-226" r="8" fill="#9fd6ef" stroke="{GOLD}" stroke-width="2"/><path d="M-30,-290 C-30,-310 30,-310 30,-290Z" fill="#2a1a10"/>')
  +f'''<path d="M340,450 C360,420 420,410 470,425 C500,432 520,445 540,440 C520,460 490,465 460,462 C420,470 370,470 340,450Z" fill="#5f9a4a" stroke="{GOLD}" stroke-width="2.5"/>
<path d="M340,450 C320,440 300,445 290,455 C310,460 325,460 345,458Z" fill="#5f9a4a" stroke="{GOLD}" stroke-width="2"/><circle cx="312" cy="450" r="3" fill="#ffcf3a"/>
<path d="M380,462 l-8,10 M420,464 l-4,10 M460,463 l4,10 M500,456 l6,10" stroke="#5f9a4a" stroke-width="5"/>
<g fill="#e0a030"><circle cx="400" cy="425" r="3"/><circle cx="430" cy="420" r="3"/><circle cx="460" cy="425" r="3"/></g>''')
# 036 Corsaro zhenkilashi
dao=lambda xx,rot: f'<g transform="rotate({rot} {xx} -116)"><path d="M{xx},-116 L{xx},-240 C{xx+18},-230 {xx+20},-180 {xx+10},-116Z" fill="{PALE}" stroke="{DGOLD}"/></g>'
FIG['036']=('sea', '<path d="M420,420 l140,0 l-20,30 h-100z" fill="#6b2a1a" stroke="#d8b25c" stroke-width="2"/><path d="M470,420 v-160 M470,270 h70 v120 h-70 M470,300 h70 M470,330 h70 M470,360 h70" stroke="#d8b25c" stroke-width="2" fill="#b03a2a" fill-opacity="0.6"/>'
  +shadow(260,470,70,10)+hum(skin="#e0b080", cloth="#b03a2a", legs="#1a1a22", s=0.85, x=250, weapon=dao(59,10)+dao(-59,-10),
  extra=EYES+f'<path d="M-26,-288 C-20,-300 20,-300 26,-288 Z M0,-298 v-14" stroke="#1a1a22" stroke-width="6" fill="#1a1a22"/><path d="M-48,-160 h96 v12 h-96z" fill="{GOLD}"/><path d="M-40,-225 L0,-160 L40,-225" stroke="{GOLD}" stroke-width="3" fill="none"/>'))
# 037 Guardia lucertola tigaraglana
glaive=f'<path d="M62,-300 L58,10" stroke="#4a3020" stroke-width="6"/><path d="M62,-300 C90,-320 96,-360 70,-380 C74,-350 66,-330 58,-310Z" fill="{PALE}" stroke="{DGOLD}" stroke-width="2"/>'
scales=''.join(f'<path d="M{x},{y} q6,8 12,0" stroke="#7dfcff" stroke-width="2" fill="none"/>' for x in range(-40,40,12) for y in range(-220,-150,12))
FIG['037']=('jungle', shadow(300,470,70,10)+hum(skin="#c89a6a", cloth="#2a6a7a", legs="#2a4a5a", s=0.9, weapon=glaive, head="helm",
  extra=EYES+scales+'<path d="M-20,-252 l6,-6 M20,-252 l-6,-6 M-14,-280 h28" stroke="#1a1a22" stroke-width="2"/>')
  +'<g stroke="#e8f7ff" stroke-width="2" opacity="0.7"><path d="M230,180 l-30,-20 M232,200 l-36,0 M370,180 l30,-20 M368,200 l36,0"/></g>')
# 038 Monaco astrale
FIG['038']=('temple', hum(skin="#b07aff", cloth="#b07aff", legs="#b07aff", trim="#e8d0ff", s=0.9, x=420, extra='') .replace('<g transform','<g opacity="0.35" transform')
  +shadow(260,470,70,10)+hum(skin="#d0a070", cloth="#e0902a", legs="#e0902a", s=0.9, x=240,
  extra=f'<circle cx="-9" cy="-266" r="3" fill="#fff4c2"/><circle cx="9" cy="-266" r="3" fill="#fff4c2"/><path d="M-48,-225 L40,-140" stroke="#b03a2a" stroke-width="12"/><circle cx="-59" cy="-116" r="20" fill="#b07aff" opacity="0.5"/><circle cx="59" cy="-116" r="20" fill="#b07aff" opacity="0.5"/><circle cx="0" cy="-262" r="44" fill="none" stroke="{GOLD}" stroke-width="2" opacity="0.6"/>'))
# 039 Statua del cane di Fu
FIG['039']=('temple', '<rect x="150" y="400" width="300" height="70" fill="#6a6a6a" stroke="#d8b25c" stroke-width="2"/>'+f'''
<g fill="#8a8a8a" stroke="{GOLD}" stroke-width="2.5">
<path d="M220,400 L230,300 C230,250 260,230 300,230 C340,230 370,250 370,300 L380,400Z"/>
<path d="M370,400 C400,380 410,350 400,320 C420,330 430,360 420,400Z"/>
<circle cx="300" cy="200" r="70"/>
</g>
<g fill="#7a7a7a" stroke="{GOLD}" stroke-width="2">'''+''.join(f'<circle cx="{300+72*math.cos(a/14*6.283):.0f}" cy="{200+72*math.sin(a/14*6.283):.0f}" r="16"/>' for a in range(14))+f'''</g>
<circle cx="300" cy="205" r="52" fill="#9a9a9a" stroke="{GOLD}" stroke-width="2"/>
<circle cx="278" cy="190" r="12" fill="{PALE}" stroke="{NAVY}" stroke-width="2"/><circle cx="322" cy="190" r="12" fill="{PALE}" stroke="{NAVY}" stroke-width="2"/>
<circle cx="278" cy="190" r="5" fill="{NAVY}"/><circle cx="322" cy="190" r="5" fill="{NAVY}"/>
<path d="M270,225 C280,250 320,250 330,225 Z" fill="#3a0a0a" stroke="{GOLD}" stroke-width="2"/>
<path d="M276,226 l4,8 l4,-8 M316,226 l4,8 l4,-8" fill="{PALE}"/>
<circle cx="240" cy="380" r="26" fill="#7a7a7a" stroke="{GOLD}" stroke-width="2"/><path d="M220,380 h40 M240,360 v40" stroke="{GOLD}" stroke-width="1.5"/>
<path d="M300,120 C200,80 120,120 80,180" stroke="{PALE}" stroke-width="2" fill="none" opacity="0.4"/>''')
# 040 Principe mercante di Ofir
FIG['040']=('city', shadow(300,470,70,10)+hum(skin="#e6c8a8", cloth="#5a1a3a", legs="#1a1a22", s=0.9,
  weapon=f'<path d="M-59,-116 l-30,10 l4,10 l30,-12z" fill="{PALE}" stroke="{DGOLD}"/>',
  extra=EYES+f'<path d="M-30,-292 C-30,-306 30,-306 30,-292 L40,-286 H-40Z M-24,-292 v-34 h48 v34z" fill="#1a1a22" stroke="{GOLD}" stroke-width="2"/><path d="M-10,-250 q10,6 20,0" stroke="#1a1a22" stroke-width="2" fill="none"/><path d="M-14,-256 c-6,-4 -12,0 -14,4 M14,-256 c6,-4 12,0 14,4" stroke="#1a1a22" stroke-width="2.5" fill="none"/><path d="M-48,-225 L0,-150 L48,-225" stroke="{GOLD}" stroke-width="4" fill="none"/><circle cx="0" cy="-190" r="6" fill="#b03a2a"/>'
  +f'<g transform="translate(59,-116)"><path d="M0,0 C20,0 26,30 10,40 C-10,46 -20,20 -10,6Z" fill="#8a6a2a" stroke="{GOLD}"/></g><g fill="{GOLD}"><circle cx="80" cy="-60" r="5"/><circle cx="90" cy="-40" r="5"/><circle cx="76" cy="-30" r="5"/></g>'))
# 041 Marinaio di Tarshish
pike=f'<path d="M62,-340 L58,10" stroke="#4a3020" stroke-width="6"/><path d="M62,-370 l-8,30 h16z M54,-330 l-16,-8 v12z" fill="{PALE}" stroke="{DGOLD}"/>'
FIG['041']=('sea', shadow(300,470,70,10)+hum(skin="#8a5a3a", cloth="#2a3a6a", legs="#e9dcc0", s=0.9, weapon=pike,
  extra=EYES+f'<path d="M-30,-286 C-34,-316 34,-316 30,-286 C20,-296 -20,-296 -30,-286Z" fill="{PALE}" stroke="{GOLD}" stroke-width="2"/><path d="M-26,-250 C-20,-230 20,-230 26,-250" stroke="#1a1a22" stroke-width="5" fill="none"/>'
  +'<g stroke="#c8b080" stroke-width="2" fill="none"><path d="M-60,-220 C-100,-200 -110,-150 -90,-120 M-80,-210 l-10,80 M-100,-190 l20,50 M-70,-150 l-30,10"/></g>'))
# 042 Ent titanico
FIG['042']=('forest', f'''
<path d="M220,470 C230,400 240,330 230,260 L370,260 C360,330 370,400 380,470 Z" fill="#4a3a2a" stroke="{GOLD}" stroke-width="3"/>
<path d="M220,470 C190,460 160,470 140,480 M380,470 C410,460 440,470 460,480 M260,470 C250,490 230,500 210,510" stroke="#4a3a2a" stroke-width="16" fill="none" stroke-linecap="round"/>
<g fill="#2f5a3a" stroke="#3f7a4a" stroke-width="3"><circle cx="300" cy="150" r="110"/><circle cx="190" cy="190" r="70"/><circle cx="410" cy="190" r="70"/><circle cx="240" cy="110" r="60"/><circle cx="360" cy="110" r="60"/></g>
<path d="M235,290 C190,270 150,230 120,240 C130,260 160,280 180,300 M365,290 C410,270 460,230 480,240 C470,260 440,280 420,300" stroke="#4a3a2a" stroke-width="20" fill="none" stroke-linecap="round"/>
<ellipse cx="275" cy="310" rx="14" ry="10" fill="#ffb030"/><ellipse cx="325" cy="310" rx="14" ry="10" fill="#ffb030"/>
<path d="M275,350 C290,365 310,365 325,350" stroke="#1a1208" stroke-width="5" fill="none"/>
<g stroke="#2a2018" stroke-width="2" fill="none"><path d="M245,380 c10,20 0,40 10,60 M350,380 c-10,20 0,40 -10,60 M300,380 v70"/></g>
<g fill="#7dff9a" opacity="0.7"><circle cx="250" cy="400" r="3"/><circle cx="340" cy="420" r="3"/></g>'''+human(470,470,30)+human(500,470,30))
# 043 Predatore mutato
FIG['043']=('desert', '<rect x="0" y="430" width="600" height="170" fill="#7dff9a" opacity="0.08"/><circle cx="300" cy="360" r="140" fill="#7dff9a" opacity="0.08"/>'+shadow(300,470,130,12)+f'''
<path d="M160,380 C160,320 220,300 300,305 C380,300 430,320 440,360 C445,390 430,410 420,420 L425,465 L400,465 L395,425 L350,428 L350,465 L325,465 L320,430 L260,430 L255,465 L230,465 L230,425 C190,420 160,410 160,380Z" fill="#6a5a4a" stroke="{GOLD}" stroke-width="3"/>
<path d="M440,350 C480,320 520,330 540,350 C520,370 490,380 450,380Z" fill="#6a5a4a" stroke="{GOLD}" stroke-width="2.5"/>
<path d="M160,380 C120,380 90,360 92,335 C95,310 120,300 150,310 C170,320 175,350 165,370Z" fill="#6a5a4a" stroke="{GOLD}" stroke-width="3"/>
<g fill="#7dff9a"><circle cx="110" cy="325" r="4"/><circle cx="124" cy="318" r="4"/><circle cx="118" cy="336" r="3"/><circle cx="134" cy="330" r="3"/></g>
<path d="M95,345 l-2,16 l8,-12 l4,14 l6,-14 l6,12" stroke="{PALE}" stroke-width="2" fill="none"/>
<g fill="#8a7a3a">'''+''.join(f'<circle cx="{x}" cy="{y}" r="{r}"/>' for x,y,r in [(220,340,10),(260,325,7),(330,330,12),(380,345,8),(300,370,9)])+f'''</g>
<path d="M230,465 l-6,8 M240,465 l0,8 M395,465 l-6,8 M405,465 l0,8" stroke="#7dff9a" stroke-width="3"/>
<g stroke="#7dff9a" stroke-width="2" fill="none" opacity="0.5"><path d="M150,280 l10,-15 l10,15 M430,280 l10,-15 l10,15"/></g>''')
# 044 Guerriero di pietra di Mu
mace=f'<path d="M59,-116 L70,-300" stroke="#3a3a40" stroke-width="12"/><ellipse cx="72" cy="-320" rx="32" ry="40" fill="#3a3a40" stroke="{GOLD}" stroke-width="2"/>'
FIG['044']=('jungle', shadow(300,470,100,12)+hum(skin="#8a8a86", cloth="#7a7a76", legs="#6a6a66", s=1.15, weapon=mace, trim=GOLD,
  extra=f'<path d="M-26,-292 h52 v62 h-52z" fill="#8a8a86" stroke="{GOLD}" stroke-width="2.5"/><path d="M-20,-270 h14 M6,-270 h14 M0,-266 v20 M-12,-240 h24" stroke="#2a2a2a" stroke-width="4"/><path d="M-40,-210 h80 M-40,-180 h80 M0,-225 v80" stroke="#5a5a56" stroke-width="3"/><g fill="#3f7a4a"><circle cx="-40" cy="-226" r="8"/><circle cx="-30" cy="-230" r="6"/><circle cx="36" cy="-228" r="7"/></g>')+human(150,468,52))
# 045 Soldato della Guardia Boreale
saber=f'<path d="M59,-116 C70,-180 72,-240 60,-300" stroke="#7dfcff" stroke-width="6" fill="none"/><path d="M44,-120 h30" stroke="{GOLD}" stroke-width="5"/>'
coils=''.join(f'<circle r="{r}" fill="none" stroke="#c08040" stroke-width="3"/>' for r in (14,24,34))
FIG['045']=('city', '<g stroke="#a9842f" stroke-width="6"><path d="M100,430 v-200 M500,430 v-220"/></g><ellipse cx="300" cy="110" rx="90" ry="26" fill="#6b4a2a" stroke="#d8b25c" stroke-width="2"/>'
  +shadow(300,470,70,10)+hum(skin="#e6c8a8", cloth="#e8eef4", legs="#2a3a6a", s=0.9, head="helm", weapon=saber, trim=GOLD,
  extra=EYES+f'<path d="M-48,-225 h96 M0,-225 v80" stroke="#2a3a6a" stroke-width="5"/><g fill="#c08040"><circle cx="-12" cy="-200" r="3"/><circle cx="-12" cy="-180" r="3"/><circle cx="12" cy="-200" r="3"/><circle cx="12" cy="-180" r="3"/></g>'
  +f'<g transform="translate(-70,-130)"><circle r="44" fill="#2a3a6a" stroke="{GOLD}" stroke-width="3"/>{coils}</g>'
  +'<g stroke="#7dfcff" stroke-width="2" fill="none"><path d="M80,-250 l14,-8 l-6,14 l14,-6 M70,-200 l16,4 l-10,8 l16,2"/></g>'))
# 046 Titano d'acqua atlantideo
FIG['046']=('sea', f'''
<path d="M300,90 C250,90 230,130 240,170 C190,180 150,230 150,290 C150,360 180,400 200,430 L400,430 C420,400 450,360 450,290 C450,230 410,180 360,170 C370,130 350,90 300,90Z" fill="#4f9cc4" fill-opacity="0.75" stroke="{PALE}" stroke-width="3"/>
<path d="M150,290 C110,300 90,340 100,380 C120,370 140,350 160,340 M450,290 C490,300 510,340 500,380 C480,370 460,350 440,340" stroke="#4f9cc4" stroke-width="40" fill="none" stroke-linecap="round" opacity="0.85"/>
<ellipse cx="300" cy="145" rx="36" ry="44" fill="#b8913c" stroke="{GOLD}" stroke-width="3"/>
<path d="M282,138 h12 M306,138 h12 M290,165 h20" stroke="#5a3a1a" stroke-width="4"/>
<path d="M240,210 C260,240 340,240 360,210 L370,260 C340,280 260,280 230,260Z" fill="#e8907a" stroke="{GOLD}" stroke-width="2"/>
<g fill="#e8907a" stroke="{GOLD}" stroke-width="1.5"><path d="M250,300 l20,-14 l20,14 l-20,14z"/><path d="M320,320 l16,-10 l16,10 l-16,10z"/></g>
<g fill="{PALE}" opacity="0.8"><path d="M260,360 q10,-8 20,0 q-10,8 -20,0z"/><path d="M330,380 q8,-6 16,0 q-8,6 -16,0z"/></g>
<g stroke="{PALE}" stroke-width="3" fill="none" opacity="0.7"><path d="M120,460 C160,440 200,450 230,470 M370,470 C400,450 440,440 480,460"/><path d="M80,240 c20,-10 30,10 50,0 M470,240 c20,-10 30,10 50,0"/></g>''')
# 047 Sirena meccanica
FIG['047']=('deep', f'''
<path d="M300,300 C320,360 330,420 300,480 C290,500 270,520 240,520 C260,500 270,480 270,460 C250,420 260,360 280,300Z" fill="#b8913c" stroke="{GOLD}" stroke-width="2.5"/>
<g stroke="#5a3a1a" stroke-width="2"><path d="M280,330 h40 M278,360 h44 M280,390 h40 M278,420 h40 M280,450 h30"/></g>
<path d="M240,520 C210,520 190,540 180,560 C210,550 230,550 250,540 M240,520 C240,550 250,570 270,580 C270,560 260,540 250,525" fill="#e8d0c0" stroke="{GOLD}" stroke-width="2"/>
<path d="M270,230 C260,260 270,290 280,305 L320,305 C330,290 340,260 330,230Z" fill="#e8d0c0" stroke="{GOLD}" stroke-width="2.5"/>
<ellipse cx="300" cy="190" rx="26" ry="32" fill="#e8d0c0" stroke="{GOLD}" stroke-width="2.5"/>
<path d="M288,186 h8 M304,186 h8" stroke="#5a3a1a" stroke-width="3"/>
<g stroke="#c08040" stroke-width="3" fill="none"><path d="M280,170 C250,190 240,240 220,280 M290,162 C260,200 250,250 240,300 M320,170 C350,190 360,240 380,280 M310,162 C340,200 350,250 360,300"/></g>
<path d="M330,240 L420,180" stroke="#c8c8d0" stroke-width="6"/><path d="M420,180 l18,-16 l-6,22z" fill="#c8c8d0"/>
<g stroke="#7dfcff" stroke-width="2" fill="none"><path d="M430,190 l14,6 l-8,6 l16,4 M405,165 l6,-14 l6,8 l8,-12"/></g>
<g fill="none" stroke="#9fd6ef" stroke-width="2" opacity="0.6"><path d="M240,190 a60,60 0 0 0 0,60 M220,175 a90,90 0 0 0 0,90 M200,160 a120,120 0 0 0 0,120"/></g>''')
# 048 Guardia alata di Horus
falcon=f'<path d="M-24,-250 C-30,-290 -10,-305 6,-300 C24,-296 30,-280 28,-262 L44,-256 L28,-246 C20,-236 -16,-236 -24,-250Z" fill="#8a5a2a" stroke="{GOLD}" stroke-width="2.5"/><circle cx="10" cy="-274" r="4" fill="{NAVY}"/><path d="M4,-266 l-10,14" stroke="#e9d8a6" stroke-width="3"/>'
wings=f'<path d="M-40,-220 C-120,-300 -200,-300 -250,-260 C-200,-240 -170,-200 -150,-160 C-110,-170 -70,-180 -40,-180Z" fill="#c8a060" stroke="{GOLD}" stroke-width="2.5"/><path d="M40,-220 C120,-300 200,-300 250,-260 C200,-240 170,-200 150,-160 C110,-170 70,-180 40,-180Z" fill="#c8a060" stroke="{GOLD}" stroke-width="2.5"/>'+'<g stroke="#8a5a2a" stroke-width="2"><path d="M-80,-230 l-20,40 M-120,-250 l-20,50 M-170,-260 l-20,50 M80,-230 l20,40 M120,-250 l20,50 M170,-260 l20,50"/></g>'
FIG['048']=('desert', '<path d="M200,430 L300,280 L400,430Z" fill="#a9842f" opacity="0.5"/>'+shadow(300,470,70,10)+hum(skin="#c89a6a", cloth="#b8913c", legs="#e9dcc0", s=0.85, head="none",
  weapon=SPEAR("#fff4c2")+'<circle cx="62" cy="-320" r="22" fill="url(#glow)"/>', extra=falcon).replace('<path d="M-26,-150','<g>'+wings+'</g><path d="M-26,-150',1))
# 049 Golem falco
FIG['049']=('desert', f'''<path d="M120,430 L180,360 L240,430Z M380,430 L440,350 L500,430Z" fill="#a9842f" opacity="0.5"/>
<path d="M300,240 C220,160 120,140 40,170 C90,190 110,210 120,240 C150,240 180,250 210,270Z" fill="#b8753c" stroke="{GOLD}" stroke-width="3"/>
<path d="M300,240 C380,160 480,140 560,170 C510,190 490,210 480,240 C450,240 420,250 390,270Z" fill="#b8753c" stroke="{GOLD}" stroke-width="3"/>
<g stroke="#6a3a1a" stroke-width="2.5"><path d="M90,180 L150,240 M130,170 L180,250 M170,165 L210,260 M510,180 L450,240 M470,170 L420,250 M430,165 L390,260"/></g>
<path d="M260,240 C250,300 260,350 300,380 C340,350 350,300 340,240 C330,210 270,210 260,240Z" fill="#c8853c" stroke="{GOLD}" stroke-width="3"/>
<path d="M280,380 L270,420 L300,400 L330,420 L320,380" fill="#b8753c" stroke="{GOLD}" stroke-width="2"/>
<path d="M300,215 C280,215 268,195 272,175 C276,155 300,148 316,160 C324,166 326,176 324,184 L340,192 L322,200 C318,210 310,215 300,215Z" fill="#c8853c" stroke="{GOLD}" stroke-width="3"/>
<circle cx="306" cy="178" r="7" fill="#ff3a3a"/><circle cx="306" cy="178" r="14" fill="#ff3a3a" opacity="0.3"/>
<g stroke="#6a3a1a" stroke-width="2"><path d="M270,260 h60 M272,290 h56 M278,320 h44"/></g>
<path d="M285,380 l-10,30 l6,0 l4,-20 M315,380 l10,30 l-6,0 l-4,-20" stroke="{PALE}" stroke-width="3" fill="none"/>''')
# 050 Esploratore rapido d'argento
FIG['050']=('steppe', ''.join(f'<path d="M{60+i*20},{230+i*30} h{120-i*10}" stroke="#c8c8d0" stroke-width="3" opacity="{0.15+i*0.08:.2f}"/>' for i in range(6))
  +hum(skin="#e6c8a8", cloth="#c8c8d0", legs="#9aa0a6", s=0.85, x=220, extra='').replace('<g transform','<g opacity="0.25" transform')
  +shadow(360,470,60,8)+hum(skin="#e6c8a8", cloth="#c8c8d0", legs="#9aa0a6", s=0.85, x=360,
  weapon=f'<path d="M59,-116 L100,-170" stroke="{PALE}" stroke-width="4"/><g stroke="#7dfcff" stroke-width="1.5" fill="none"><path d="M96,-180 l8,-4 M104,-170 l8,0"/></g>',
  extra=f'<path d="M-24,-272 h48 v14 h-48z" fill="#1a1a22" stroke="{GOLD}" stroke-width="1.5"/><path d="M-30,-290 C-20,-306 20,-306 30,-290 C10,-296 -10,-296 -30,-290Z" fill="#9aa0a6"/>'))
# 051 Clone difettoso
FIG['051']=('jungle', '<rect width="600" height="430" fill="#4a7a3a" opacity="0.15"/>'+shadow(300,470,70,10)+hum(skin="#c8d0a0", cloth="#d8dce0", legs="#a8acb0", s=0.9,
  extra=f'<circle cx="-11" cy="-268" r="7" fill="{PALE}"/><circle cx="-11" cy="-268" r="3.5" fill="{NAVY}"/><circle cx="11" cy="-264" r="3.5" fill="{NAVY}"/><path d="M-12,-246 q8,-4 18,4" stroke="#5a3a3a" stroke-width="2" fill="none"/><g fill="#9ac06a"><path d="M-30,-240 c-4,10 -2,20 2,24 c2,-8 0,-16 -2,-24z M-60,-110 c-4,12 -2,24 2,30 c2,-10 0,-20 -2,-30z M30,-180 c-4,12 -2,22 2,28 c2,-10 0,-18 -2,-28z"/></g><path d="M66,-120 l8,10 M70,-112 l10,4" stroke="#c8d0a0" stroke-width="5"/><path d="M-40,-200 l30,30 M10,-220 l20,40" stroke="#5a6a5a" stroke-width="2"/>')
  +'<circle cx="420" cy="440" r="30" fill="#9ac06a" opacity="0.35"/><circle cx="440" cy="420" r="18" fill="#9ac06a" opacity="0.3"/>')
# 052 Simulacro d'élite
blades=lambda sx: ''.join(f'<path d="M{sx*59},-116 L{sx*(90+i*14)},{-200+i*10}" stroke="{PALE}" stroke-width="3"/>' for i in range(3))
FIG['052']=('city', '<rect width="600" height="600" fill="#e8f7ff" opacity="0.06"/>'+''.join(hum(skin="#e8dcd0", cloth="#f4f4f4", legs="#dcdcdc", s=0.55, x=x, y=440, trim="#9fd6ef").replace('<g transform','<g opacity="0.35" transform') for x in (110,490))
  +shadow(300,470,70,10)+hum(skin="#e8dcd0", cloth="#f4f4f4", legs="#dcdcdc", s=0.9, trim=ICE, weapon=blades(1)+blades(-1),
  extra=f'<path d="M-26,-282 C-26,-300 26,-300 26,-282 Z" fill="#d8b25c"/><path d="M-14,-266 h8 M6,-266 h8" stroke="{NAVY}" stroke-width="3"/><path d="M-8,-246 h16" stroke="{NAVY}" stroke-width="2"/>'))
# 053 Kraken celeste (gassoso)
FIG['053']=('ice', '<path d="M0,120 C150,60 300,160 450,90 C520,60 580,90 600,80 L600,200 C500,230 380,160 260,210 C150,250 60,190 0,220Z" fill="#7dff9a" opacity="0.12"/>'+f'''
<g stroke="{ICE}" stroke-width="10" fill="none" stroke-linecap="round" opacity="0.85">'''+''.join(f'<path d="M{x},260 C{x+d*20},320 {x-d*30},380 {x+d*10},{440+abs(d)*20}"/>' for x,d in [(200,1),(240,-1),(280,1),(320,-1),(360,1),(400,-1)])+f'''</g>
<path d="M150,260 C150,160 220,110 300,110 C380,110 450,160 450,260 C400,280 200,280 150,260Z" fill="#9fd6ef" fill-opacity="0.45" stroke="{PALE}" stroke-width="3"/>
<circle cx="300" cy="200" r="34" fill="url(#glow)"/><circle cx="300" cy="200" r="14" fill="#4f9cc4"/>
<g fill="{PALE}" opacity="0.8">'''+''.join(f'<path d="M{x},{y} l4,-8 l4,8 l-4,8z"/>' for x,y in [(190,330),(260,380),(330,340),(410,390),(230,440)])+'''</g>'''+human(470,470,45))
# 054 Moai vivente
FIG['054']=('sea', '<rect x="0" y="400" width="600" height="30" fill="#2a3a2a"/>'+f'''
<path d="M220,430 L230,160 C230,110 260,90 300,90 C340,90 370,110 370,160 L380,430Z" fill="#6a6660" stroke="{GOLD}" stroke-width="3"/>
<path d="M230,140 C230,110 370,110 370,140 L370,160 L230,160Z" fill="#8a4a3a" stroke="{GOLD}" stroke-width="2"/>
<path d="M240,190 h50 M310,190 h50" stroke="#3a3632" stroke-width="10"/>
<ellipse cx="265" cy="215" rx="18" ry="10" fill="{PALE}"/><ellipse cx="335" cy="215" rx="18" ry="10" fill="{PALE}"/>
<circle cx="265" cy="215" r="6" fill="#1a1a22"/><circle cx="335" cy="215" r="6" fill="#1a1a22"/>
<path d="M300,200 L280,290 C290,300 310,300 320,290Z" fill="#5a5650" stroke="{GOLD}" stroke-width="2"/>
<path d="M265,320 h70" stroke="#3a3632" stroke-width="8"/>
<path d="M240,340 C250,360 260,370 300,372 C340,370 350,360 360,340" stroke="#3a3632" stroke-width="4" fill="none"/>
<path d="M335,215 L600,140 L600,180Z" fill="#fff4c2" opacity="0.35"/>
<circle cx="335" cy="215" r="20" fill="url(#glow)"/>'''+human(130,428,48))
# 055 Guardiano gravitazionale della Monade
FIG['055']=('void', f'''
<g fill="none" stroke="#6a3a9a" stroke-width="2" opacity="0.6">'''+''.join(f'<ellipse cx="300" cy="300" rx="{r}" ry="{r*0.3:.0f}" transform="rotate({a} 300 300)"/>' for r,a in [(200,-15),(160,10),(240,25)])+f'''</g>
<g fill="#3a3a4a" stroke="{GOLD}" stroke-width="1">'''+''.join(f'<path d="M{300+r*math.cos(t):.0f},{300+r*0.3*math.sin(t):.0f} l6,-6 l6,6 l-6,6z" transform="rotate(-15 300 300)"/>' for r,t in [(200,0.3),(200,1.4),(200,2.6),(200,3.9),(200,5.1)])+f'''</g>
<circle cx="300" cy="300" r="110" fill="#05070d" stroke="#6a3a9a" stroke-width="4"/>
<circle cx="300" cy="300" r="130" fill="url(#void)" opacity="0.8"/>
<path d="M240,300 C270,270 330,270 360,300 C330,330 270,330 240,300Z" fill="#b07aff"/>
<circle cx="300" cy="300" r="14" fill="#05070d"/>
<g stroke="#e8f7ff" stroke-width="1.5" fill="none" opacity="0.5"><path d="M120,140 C200,200 220,240 230,260 M480,140 C400,200 380,240 370,260 M90,450 C180,380 220,350 240,340"/></g>
<path d="M100,150 l10,4 l-4,10z M490,150 l-10,4 l4,10z" fill="#d8b25c"/>''')

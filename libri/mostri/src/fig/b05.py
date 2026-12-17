from frame import *
import math
FIG={}
EYES='<circle cx="-9" cy="-266" r="3.5" fill="#0b1626"/><circle cx="9" cy="-266" r="3.5" fill="#0b1626"/>'
SPEAR=lambda c=GOLD: f'<path d="M62,-300 L58,10" stroke="#6b4a2a" stroke-width="6"/><path d="M62,-330 l-10,30 h20z" fill="{c}" stroke="{DGOLD}"/>'
GREY=lambda: f'<path d="M0,-232 C-14,-232 -40,-260 -40,-290 C-40,-320 -20,-334 0,-334 C20,-334 40,-320 40,-290 C40,-260 14,-232 0,-232Z" fill="#9aa3ad" stroke="{GOLD}" stroke-width="2.5"/><path d="M-30,-286 C-24,-300 -8,-296 -8,-286 C-10,-276 -24,-274 -30,-286Z M30,-286 C24,-300 8,-296 8,-286 C10,-276 24,-274 30,-286Z" fill="#05070d"/>'
# 081 Gyungechus
FIG['081']=('sea', f'''<g transform="translate(300,420) scale(1.5) translate(-300,-400)">
<path d="M80,430 C120,400 220,390 320,392 C420,394 500,405 560,430 Z" fill="#4a5a3a" stroke="{GOLD}" stroke-width="3"/>
<path d="M80,430 C60,420 40,400 50,385 C90,385 120,395 140,405Z" fill="#4a5a3a" stroke="{GOLD}" stroke-width="2.5"/>
<path d="M50,392 l8,10 l6,-10 l6,10 l6,-10 l6,10" stroke="{PALE}" stroke-width="2" fill="none"/>
<circle cx="110" cy="392" r="6" fill="#ffcf3a"/><circle cx="110" cy="392" r="2.5" fill="{NAVY}"/>
<g stroke="#e8d0c0" stroke-width="5" fill="none" stroke-linecap="round">'''+''.join(f'<path d="M{x},{398-int(8*math.sin((x-140)/400*3.14))} c-6,-20 10,-26 2,-46"/>' for x in range(150,500,40))+f'''</g>
<g fill="#b04a7a">'''+''.join(f'<circle cx="{x+2}" cy="{352-int(8*math.sin((x-140)/400*3.14))}" r="4"/>' for x in range(150,500,40))+f'''</g>
<g fill="{ICE}" opacity="0.8"><path d="M200,500 q12,-10 24,0 q-12,10 -24,0z M260,520 q10,-8 20,0 q-10,8 -20,0z M360,505 q12,-10 24,0 q-12,10 -24,0z"/></g></g>''')
# 082 Orso grigio di Thule
FIG['082']=('ice', '<g fill="#c8d0d8" opacity="0.25"><ellipse cx="120" cy="300" rx="160" ry="50"/><ellipse cx="480" cy="340" rx="170" ry="55"/><ellipse cx="300" cy="420" rx="260" ry="40"/></g>'+shadow(300,470,150,12)+f'''
<path d="M170,380 C160,300 230,250 320,255 C410,258 460,300 460,360 C460,390 445,405 435,410 L440,462 L410,462 L405,415 L360,418 L360,462 L330,462 L326,418 L260,418 L256,462 L226,462 L224,410 C190,405 175,395 170,380Z" fill="#7a7a80" stroke="{GOLD}" stroke-width="3"/>
<path d="M190,330 C160,300 120,300 100,320 C90,340 100,370 130,375 C150,378 175,365 185,355Z" fill="#7a7a80" stroke="{GOLD}" stroke-width="3"/>
<path d="M120,305 l-6,-18 l18,10z M160,300 l2,-18 l12,16z" fill="#7a7a80" stroke="{GOLD}" stroke-width="2"/>
<ellipse cx="104" cy="350" rx="12" ry="9" fill="#3a3a40"/><circle cx="135" cy="330" r="4" fill="{PALE}"/>
<path d="M100,362 C90,380 70,390 40,385" stroke="{PALE}" stroke-width="2" fill="none" opacity="0.7"/>
<g stroke="#5a5a60" stroke-width="3"><path d="M240,270 l-6,20 M290,262 l-4,22 M340,262 l-4,22 M390,270 l-4,20"/></g>
<path d="M226,462 l-6,8 M236,462 l0,8 M246,462 l6,8" stroke="#05070d" stroke-width="3"/>
<g stroke="{PALE}" stroke-width="2" fill="none" opacity="0.6"><path d="M60,330 q-14,10 -28,0 M54,350 q-18,10 -34,4"/></g>''')
# 083 Bogb'bo
midges='<g>'+''.join(f'<circle cx="{300+int(60*math.cos(k*1.3))+((k*7)%20)}" cy="{110+int(30*math.sin(k*1.7))+((k*11)%14)}" r="3" fill="{["#ff5a9a","#ffcf3a","#7dfcff","#7dff9a"][k%4]}"/>' for k in range(30))+'</g>'
spirals=''.join(f'<path d="M{x},{y} a6,6 0 1 1 6,6 a10,10 0 1 1 -10,-10" stroke="{c}" stroke-width="2.5" fill="none"/>' for x,y,c in [(-20,-200,"#ff5a9a"),(18,-180,"#7dfcff"),(-30,-120,"#ffcf3a"),(20,-90,"#7dff9a")])
FIG['083']=('forest', midges+shadow(300,470,70,10)+hum(skin="#b08060", cloth="#b08060", legs="#b08060", s=0.85, weapon=SPEAR("#c8c8d0")+'<path d="M-59,-116 L-80,-330" stroke="#6b4a2a" stroke-width="6"/><path d="M-80,-350 l-10,24 h20z" fill="#c8c8d0"/>',
  extra=f'<path d="M-28,-280 C-30,-300 30,-300 28,-280 L28,-270 L-28,-270Z" fill="#5a3a2a"/><path d="M-28,-280 h56" stroke="#8a5a3a" stroke-width="7"/><path d="M-22,-252 C-24,-220 24,-220 22,-252 C10,-244 -10,-244 -22,-252Z" fill="#5a3a2a"/>'+EYES+spirals+'<path d="M-30,-150 h60 v20 h-60z" fill="#6b4a2a"/>'))
# 084 Cavaliere di Avalon
sword=f'<path d="M59,-116 L62,-330" stroke="{PALE}" stroke-width="8"/><path d="M42,-122 h36" stroke="{GOLD}" stroke-width="6"/>'
shield=f'<g transform="translate(-74,-150)"><path d="M-36,-40 h72 v40 C36,30 0,50 0,50 C0,50 -36,30 -36,0Z" fill="#2a4a8a" stroke="{GOLD}" stroke-width="3"/><path d="M0,-34 v76 M-28,-6 h56" stroke="{GOLD}" stroke-width="6"/></g>'
FIG['084']=('forest', '<path d="M430,430 v-150 h30 v-20 h20 v20 h30 v-20 h20 v170z" fill="#3a3a44" stroke="#d8b25c" stroke-width="2"/><path d="M470,260 v-50 l20,10 l-20,10" stroke="#d8b25c" stroke-width="2" fill="#2a4a8a"/>'
  +shadow(280,470,70,10)+hum(skin="#c8ccd4", cloth="#c8ccd4", legs="#a8acb4", s=0.9, x=270, head="helm", weapon=sword,
  extra=f'<path d="M-24,-272 h48 v6 h-48z" fill="#1a1a22"/><path d="M0,-300 C10,-330 30,-340 40,-330 C30,-320 14,-310 4,-296Z" fill="#b03a2a"/><path d="M-50,-225 C-70,-150 -76,-60 -70,-10 L-56,-10 C-56,-80 -50,-160 -40,-210Z" fill="#2a4a8a"/>'+shield))
# 085 Eizvelugi
FIG['085']=('jungle', shadow(300,470,120,12)+f'''
<path d="M300,90 C250,90 230,125 228,160 C200,200 180,290 186,360 C190,430 240,465 300,466 C360,465 410,430 414,360 C420,290 400,200 372,160 C370,125 350,90 300,90Z" fill="#1f3d30" stroke="{GOLD}" stroke-width="3"/>
<path d="M300,180 C268,182 250,240 248,320 C246,400 270,452 300,454 C330,452 354,400 352,320 C350,240 332,182 300,180Z" fill="#efe4c8"/>
<path d="M300,150 L270,140 L300,128 Z" fill="#1f3d30"/><path d="M310,140 L262,150 L304,158 Z" fill="#c8a060" stroke="{DGOLD}" stroke-width="1.5"/>
<circle cx="318" cy="130" r="5" fill="{PALE}"/><circle cx="316" cy="130" r="2.4" fill="{NAVY}"/>
<path d="M196,220 C150,280 130,350 140,420 C160,380 190,320 214,262 Z" fill="#1f3d30" stroke="{PALE}" stroke-width="3"/>
<path d="M404,220 C450,280 470,350 460,420 C440,380 410,320 386,262 Z" fill="#1f3d30" stroke="{PALE}" stroke-width="3"/>
<path d="M140,420 L138,400 M460,420 L462,400" stroke="{PALE}" stroke-width="3"/>
<path d="M268,458 l-22,12 h40 z M332,458 l22,12 h-40 z" fill="#c8a060" stroke="{DGOLD}" stroke-width="1.5"/>'''+human(90,468,45))
# 086 Chupacabra
FIG['086']=('desert', shadow(300,470,90,10)+f'''
<path d="M220,440 C210,390 240,340 300,330 C360,322 400,350 400,400 C400,420 390,430 380,432 L384,466 L364,466 L360,436 L320,438 L320,466 L300,466 L298,438 L250,438 L248,466 L228,466Z" fill="#6a7a5a" stroke="{GOLD}" stroke-width="3"/>
<g fill="#3a4a2a" stroke="{GOLD}" stroke-width="1.5">'''+''.join(f'<path d="M{x},{332+(x-240)*(x-400)//-400} l8,-26 l8,26z"/>' for x in range(244,390,22))+f'''</g>
<path d="M230,400 C200,380 170,370 160,390 C150,410 170,430 200,428 C215,426 225,420 232,414Z" fill="#6a7a5a" stroke="{GOLD}" stroke-width="2.5"/>
<path d="M190,382 l-20,-30 l26,22z M205,380 l-6,-32 l16,28z" fill="#6a7a5a" stroke="{GOLD}" stroke-width="2"/>
<ellipse cx="182" cy="398" rx="9" ry="7" fill="#ff2a2a"/><circle cx="182" cy="398" r="3" fill="#05070d"/>
<path d="M164,414 l-2,14 l6,-12 M176,418 l0,14 l5,-13" stroke="{PALE}" stroke-width="2.5" fill="none"/>
<path d="M400,400 C430,390 450,410 460,380" stroke="#6a7a5a" stroke-width="7" fill="none"/>''')
# 087 Ningen
FIG['087']=('ice', '<rect x="0" y="430" width="600" height="170" fill="#4f9cc4" opacity="0.3"/>'+shadow(220,470,60,10)+f'''
<g fill="#f4f8fb" stroke="{ICE}" stroke-width="2.5">
<path d="M220,170 C180,170 170,210 176,250 C150,300 150,370 170,400 L180,468 L210,468 L215,410 L225,410 L230,468 L260,468 L270,400 C290,370 290,300 264,250 C270,210 260,170 220,170Z"/>
<path d="M176,270 C150,300 140,340 146,370 L160,368 C160,340 168,310 184,290Z M264,270 C290,300 300,340 294,370 L280,368 C280,340 272,310 256,290Z"/>
<path d="M420,330 C390,330 380,360 386,390 C380,420 400,450 420,460 C440,480 470,500 500,500 C480,480 470,470 466,450 C480,420 470,380 456,360 C460,340 450,330 420,330Z"/>
</g>
<circle cx="208" cy="205" r="7" fill="#05070d"/><circle cx="232" cy="205" r="7" fill="#05070d"/><path d="M210,232 h20" stroke="#05070d" stroke-width="2"/>
<circle cx="412" cy="355" r="5" fill="#05070d"/><circle cx="430" cy="355" r="5" fill="#05070d"/>
<path d="M500,500 l20,-14 l-6,22 z" fill="#f4f8fb" stroke="{ICE}" stroke-width="2"/>''')
# 088 Lucertola tatuatrice
FIG['088']=('jungle', f'''
<path d="M140,420 C160,380 220,360 300,362 C380,364 430,380 470,400 C500,410 540,410 560,400 C540,430 500,440 460,436 C420,446 360,450 300,448 C220,446 160,440 140,420Z" fill="#3fae8a" stroke="{GOLD}" stroke-width="3"/>
<path d="M140,420 C110,410 80,412 60,425 C80,440 110,442 140,435Z" fill="#3fae8a" stroke="{GOLD}" stroke-width="2.5"/>
<circle cx="100" cy="420" r="6" fill="#ffcf3a"/><circle cx="101" cy="420" r="2.5" fill="{NAVY}"/>
<g fill="#ff5a9a">'''+''.join(f'<circle cx="{x}" cy="{y}" r="7"/>' for x,y in [(220,390),(280,385),(340,388),(400,396)])+'</g><g fill="#ffcf3a">'+''.join(f'<circle cx="{x}" cy="{y}" r="4"/>' for x,y in [(250,410),(310,408),(370,412)])+f'''</g>
<path d="M190,440 L170,480 L160,470 M230,446 L228,486 M380,446 L390,484 M430,440 L460,476" stroke="#3fae8a" stroke-width="8" fill="none" stroke-linecap="round"/>
<path d="M160,470 L120,500" stroke="{PALE}" stroke-width="2.5"/><circle cx="118" cy="502" r="4" fill="#7d5aff"/>
<path d="M60,530 c20,-20 40,10 60,-10 c20,-20 40,10 60,-10" stroke="#7d5aff" stroke-width="4" fill="none"/>''')
# 089 Gerofante lunare
FIG['089']=('city', '<circle cx="300" cy="110" r="60" fill="#f4f8fb"/><circle cx="300" cy="110" r="100" fill="url(#glow)" opacity="0.5"/>'+shadow(300,470,70,10)+hum(skin="#e8e0d8", cloth="#e8eef4", legs="#c8ccd4", s=0.9, trim="#c8c8d0",
  weapon=f'<path d="M59,-116 L62,-320" stroke="#c8c8d0" stroke-width="6"/><path d="M62,-360 C40,-350 40,-320 62,-312 C50,-325 50,-345 62,-360Z" fill="#f4f8fb" stroke="{ICE}" stroke-width="2"/>',
  extra=f'<path d="M-26,-262 C-26,-296 26,-296 26,-262 C26,-240 14,-232 0,-230 C-14,-232 -26,-240 -26,-262Z" fill="#c8ccd4" stroke="#e8f7ff" stroke-width="2"/><path d="M-18,-268 h10 M8,-268 h10" stroke="#4f9cc4" stroke-width="3"/><path d="M-30,-290 C-20,-330 20,-330 30,-290 C20,-310 -20,-310 -30,-290Z" fill="#c8ccd4"/><path d="M-48,-225 C-64,-140 -70,-60 -62,0 L62,0 C70,-60 64,-140 48,-225Z" fill="#e8eef4" stroke="#c8c8d0" stroke-width="2"/><path d="M-10,-200 a14,14 0 1 0 14,14 a10,10 0 1 1 -14,-14" fill="#c8c8d0"/>'))
# 090 Psiconauta di Polybius
FIG['090']=('void', '<g fill="none" stroke="#b07aff" stroke-width="2" opacity="0.4"><circle cx="300" cy="260" r="80"/><circle cx="300" cy="260" r="130"/><circle cx="300" cy="260" r="180"/></g>'
  +hum(skin="#c8a0ff", cloth="#8a5ad0", legs="#8a5ad0", trim="#e8d0ff", s=0.9, y=450,
  weapon='<path d="M59,-116 L140,-260" stroke="#e8d0ff" stroke-width="8" stroke-linecap="round"/><path d="M59,-116 L140,-260" stroke="#b07aff" stroke-width="20" opacity="0.3"/>',
  extra='<path d="M-16,-266 q8,4 14,0 M2,-266 q8,4 14,0" stroke="#3a1a5a" stroke-width="2.5" fill="none"/>').replace('<g transform','<g opacity="0.8" transform')
  +'<path d="M240,480 q60,10 120,0" stroke="#b07aff" stroke-width="3" fill="none" opacity="0.6"/><g transform="translate(470,500) scale(0.35)"><rect x="-120" y="-30" width="240" height="40" rx="10" fill="#3a3a5a" stroke="#d8b25c" stroke-width="4"/><ellipse cx="-90" cy="-40" rx="30" ry="22" fill="#c9a27a"/></g>')
# 091 Sentinella gravitonica
FIG['091']=('void', '<g fill="#c8a870" stroke="#d8b25c" stroke-width="1">'+''.join(f'<path d="M{x},{y} l6,-8 l6,8 l-6,8z"/>' for x,y in [(110,180),(480,150),(520,300),(80,360),(450,400),(150,260)])+'</g>'+shadow(300,470,120,14)+f'''
<g fill="none" stroke="{ICE}" stroke-opacity="0.35" stroke-width="2"><circle cx="300" cy="300" r="170"/><circle cx="300" cy="300" r="200" stroke-dasharray="4 10"/></g>
<g stroke="{GOLD}" stroke-width="2.5" fill="#3a3a5a" fill-opacity="0.85">
<path d="M300,80 L350,120 L340,170 L260,170 L250,120Z"/>
<path d="M210,180 L390,180 L430,300 L360,370 L240,370 L170,300Z"/>
<path d="M210,185 L140,240 L120,350 L170,360 L185,270Z M390,185 L460,240 L480,350 L430,360 L415,270Z"/>
<path d="M240,370 L220,470 L280,470 L290,380Z M360,370 L380,470 L320,470 L310,380Z"/>
</g>
<g stroke="#b07aff" stroke-width="1.5" opacity="0.8" fill="none"><path d="M210,180 L300,280 L390,180 M170,300 L300,280 L430,300 M300,280 V370"/></g>
<circle cx="300" cy="275" r="30" fill="#05070d" stroke="#b07aff" stroke-width="3"/><circle cx="300" cy="275" r="50" fill="url(#glow)" opacity="0.5"/>
<path d="M280,130 h14 M306,130 h14" stroke="#b07aff" stroke-width="5"/>''')
# 092 Tiranno di Glarnia
FIG['092']=('jungle', '<path d="M0,250 L120,240 L130,430 L0,430Z M470,230 L600,240 L600,430 L460,430Z" fill="#3a4a3a" stroke="#d8b25c" stroke-width="1.5"/><ellipse cx="480" cy="140" rx="60" ry="18" fill="#6b4a2a" stroke="#d8b25c" stroke-width="2"/><path d="M460,158 h40 l-6,10 h-28z" fill="#6b4a2a"/>'+shadow(320,470,170,14)+f'''
<path d="M220,340 C230,280 300,250 380,260 C440,268 480,300 500,330 C540,340 580,320 600,300 L600,350 C570,370 520,370 490,360 C480,380 460,395 440,400 L450,465 L410,465 L405,405 L340,405 L330,465 L290,465 L290,400 C250,390 225,370 220,340Z" fill="#2f5a3a" stroke="{GOLD}" stroke-width="3"/>
<g stroke="#a02a2a" stroke-width="5" fill="none" opacity="0.8"><path d="M300,265 l-6,30 M340,260 l-4,32 M380,262 l-4,32 M420,272 l-6,30"/></g>
<path d="M230,330 C200,300 180,250 160,220 C130,200 90,210 70,230 C60,250 70,280 100,290 C130,300 160,300 190,320Z" fill="#2f5a3a" stroke="{GOLD}" stroke-width="3"/>
<path d="M70,240 C100,250 130,260 160,262 M78,270 C110,275 140,272 162,266" stroke="{GOLD}" stroke-width="2" fill="none"/>
<g fill="{PALE}">'''+''.join(f'<path d="M{x},{248+(x-70)//8} l5,12 l5,-12z"/>' for x in range(80,160,12))+f'''</g>
<circle cx="125" cy="228" r="6" fill="#ffcf3a"/><circle cx="126" cy="228" r="2.5" fill="{NAVY}"/>
<path d="M240,350 l-10,30 l-14,-4 M260,355 l-4,30" stroke="#2f5a3a" stroke-width="8" fill="none"/>'''+human(110,468,36))
# 093 Re del tuono di Siwasiguo
maul=f'<path d="M59,-116 L70,-300" stroke="#6b4a2a" stroke-width="10"/><rect x="36" y="-350" width="70" height="50" rx="6" fill="#c08040" stroke="{GOLD}" stroke-width="3"/>'
FIG['093']=('sky', '<g fill="#3a4a6a" opacity="0.6"><ellipse cx="140" cy="140" rx="140" ry="50"/><ellipse cx="460" cy="160" rx="150" ry="50"/></g><g stroke="#fff4c2" stroke-width="3" fill="none"><path d="M90,180 l-20,50 l20,-4 l-20,50 M520,200 l-18,40 l16,-3 l-14,40"/></g>'
  +hum(skin="#c8703a", cloth="url(#gold)", legs="#8a5a2a", s=1.25, y=520, weapon=maul,
  extra=f'<path d="M-30,-250 C-50,-220 -40,-180 0,-170 C40,-180 50,-220 30,-250Z" fill="#6a7a9a" stroke="{PALE}" stroke-width="1.5"/><path d="M-30,-290 C-50,-310 -40,-330 -20,-320 C-10,-340 10,-340 20,-320 C40,-330 50,-310 30,-290Z" fill="#6a7a9a" stroke="{PALE}" stroke-width="1.5"/><path d="M-28,-300 l6,-30 l10,20 l12,-32 l12,32 l10,-20 l6,30z" fill="{GOLD}" stroke="#fff4c2" stroke-width="1.5"/><circle cx="-9" cy="-266" r="4" fill="#fff4c2"/><circle cx="9" cy="-266" r="4" fill="#fff4c2"/><g stroke="#ff7a3a" stroke-width="2" fill="none"><path d="M-60,-160 l8,20 l-6,14 M60,-170 l-8,20 l6,14 M-20,-60 l6,20 M20,-60 l-6,20"/></g>'))
# 094 Elementale a bobina di Teslanesia
coil=''.join(f'<ellipse cx="300" cy="{y}" rx="{70-abs(y-280)//5}" ry="16" fill="none" stroke="#c08040" stroke-width="7"/>' for y in range(150,420,26))
FIG['094']=('sea', f'''<circle cx="300" cy="280" r="190" fill="url(#glow)" opacity="0.4"/>
<rect x="284" y="130" width="32" height="300" fill="#7dfcff" opacity="0.5"/>{coil}
<circle cx="300" cy="120" r="36" fill="#e8f7ff" stroke="#7dfcff" stroke-width="4"/><circle cx="300" cy="120" r="14" fill="#7dfcff"/>
<g stroke="#e8f7ff" stroke-width="3" fill="none">
<path d="M330,110 l40,-20 l-10,24 l50,-30 l-14,30 l60,-20"/>
<path d="M270,110 l-40,-20 l10,24 l-50,-30 l14,30 l-60,-20"/>
<path d="M240,300 l-50,10 l20,14 l-70,16 l26,10 l-60,30"/>
<path d="M360,300 l50,10 l-20,14 l70,16 l-26,10 l60,30"/></g>
<path d="M240,430 h120 l-14,-20 h-92z" fill="#c08040" stroke="{GOLD}" stroke-width="2"/>''')
# 095 Ammiraglio Falco
falcon=f'<path d="M-24,-250 C-30,-290 -10,-305 6,-300 C24,-296 30,-280 28,-262 L44,-256 L28,-246 C20,-236 -16,-236 -24,-250Z" fill="#6a3a1a" stroke="{GOLD}" stroke-width="2.5"/><circle cx="10" cy="-274" r="4" fill="#ffcf3a"/><path d="M-30,-300 L-20,-330 L-10,-306 L0,-340 L10,-306 L20,-330 L30,-300Z" fill="{GOLD}" stroke="#fff4c2" stroke-width="1.5"/>'
wings=f'<path d="M-40,-220 C-140,-320 -230,-310 -270,-250 C-220,-240 -190,-200 -170,-150 C-120,-160 -80,-170 -40,-170Z M40,-220 C140,-320 230,-310 270,-250 C220,-240 190,-200 170,-150 C120,-160 80,-170 40,-170Z" fill="#8a5a2a" stroke="{GOLD}" stroke-width="3"/>'
khop=f'<path d="M59,-116 L59,-190 C59,-230 104,-240 114,-206 C104,-216 84,-210 77,-186 L75,-116Z" fill="#fff4c2" stroke="{GOLD}" stroke-width="2"/>'
FIG['095']=('desert', '<path d="M180,430 L300,240 L420,430Z" fill="#14141a" stroke="#d8b25c" stroke-width="2"/><g fill="#6b4a2a" stroke="#d8b25c" stroke-width="1.5"><ellipse cx="110" cy="150" rx="34" ry="9"/><ellipse cx="490" cy="130" rx="34" ry="9"/><ellipse cx="420" cy="90" rx="26" ry="7"/></g>'
  +shadow(300,470,80,10)+hum(skin="#c89a6a", cloth="url(#gold)", legs="#e9dcc0", s=1.0, head="none", weapon=khop, extra=falcon+'<circle cx="0" cy="-190" r="12" fill="none" stroke="#14141a" stroke-width="3"/><circle cx="0" cy="-190" r="4" fill="#14141a"/>').replace('<path d="M-26,-150','<g>'+wings+'</g><path d="M-26,-150',1))
# 096 Guerriero Nephilim
FIG['096']=('desert', shadow(300,470,100,12)+hum(skin="#b07a4a", cloth="#3a3a44", legs="#2a2a34", s=1.3, y=480,
  weapon=f'<path d="M59,-116 L59,-200 C59,-250 120,-260 130,-220 C118,-232 90,-226 80,-196 L78,-116Z" fill="#8a8a96" stroke="{GOLD}" stroke-width="2"/>',
  extra=f'<circle cx="-9" cy="-266" r="4" fill="#ffcf3a"/><circle cx="9" cy="-266" r="4" fill="#ffcf3a"/><path d="M-30,-286 C-30,-310 30,-310 30,-286 L32,-250 L22,-250 L22,-282 H-22 V-250 H-32Z" fill="#2a4a8a" stroke="{GOLD}" stroke-width="2"/><path d="M-6,-244 v14 h12 v-14" stroke="#3a2a1a" stroke-width="3" fill="#3a2a1a"/><g stroke="{GOLD}" stroke-width="2" fill="none"><path d="M-30,-210 h12 v12 h-12z M-6,-210 l6,-10 l6,10z M18,-210 a6,6 0 1 0 12,0"/></g><g stroke="#b07a4a" stroke-width="4"><path d="M-70,-110 l-6,14 M-64,-106 l-4,16 M-58,-104 l0,16 M-52,-106 l4,14 M-48,-110 l8,10"/></g>')+human(130,468,36))
# 097 Re dei Nephilim di Amun-Ra
mapl=''.join(f'<circle cx="0" cy="-185" r="{r}" fill="none" stroke="#d8b25c" stroke-width="1.5"/>' for r in (10,20,30))
FIG['097']=('desert', '<path d="M60,430 L140,300 L220,430Z" fill="#a9842f" opacity="0.6"/>'+hum(skin="#b07a4a", cloth="#14141a", legs="#2a2a34", s=1.45, y=520,
  weapon=f'<path d="M62,-360 L58,30" stroke="#8a8a96" stroke-width="8"/><path d="M62,-400 l-12,40 h24z" fill="#fff4c2" stroke="{GOLD}"/>',
  extra=f'<circle cx="-9" cy="-266" r="5" fill="#fff4c2"/><circle cx="9" cy="-266" r="5" fill="#fff4c2"/><path d="M-30,-290 L-24,-330 L-12,-305 L0,-340 L12,-305 L24,-330 L30,-290Z" fill="#8a8a96" stroke="{GOLD}" stroke-width="2"/><path d="M-6,-244 v16 h12 v-16" fill="#3a2a1a"/>{mapl}<path d="M-60,-225 C-80,-150 -90,-60 -80,20 L-60,20 C-62,-60 -56,-150 -44,-215Z M60,-225 C80,-150 90,-60 80,20 L60,20 C62,-60 56,-150 44,-215Z" fill="#6a1a2a" stroke="{GOLD}" stroke-width="2"/>')+human(480,468,32))
# 098 Drago di giada di Xia
body='M60,470 C120,420 80,350 150,320 C220,290 260,360 320,330 C380,300 350,220 410,190 C450,170 490,180 500,150'
FIG['098']=('temple', f'''<path d="{body}" stroke="{GOLD}" stroke-width="52" fill="none" stroke-linecap="round"/>
<path d="{body}" stroke="#3f9a6a" stroke-width="46" fill="none" stroke-linecap="round"/>
<path d="{body}" stroke="#7fd0a0" stroke-width="10" fill="none" stroke-dasharray="6 14"/>
<g fill="{GOLD}">'''+''.join(f'<path d="M{x},{y} l8,-22 l8,22z"/>' for x,y in [(110,330),(160,296),(220,300),(300,318),(370,290),(400,200),(440,170)])+f'''</g>
<path d="M150,340 l-14,40 l10,-4 l0,10 l10,-12 M330,350 l-6,40 l8,-6 l4,10 l4,-14" stroke="#3f9a6a" stroke-width="8" fill="none" stroke-linecap="round"/>
<path d="M480,160 C470,120 500,90 540,100 C570,110 580,140 560,160 C540,175 500,175 480,160Z" fill="#3f9a6a" stroke="{GOLD}" stroke-width="3"/>
<path d="M540,100 C530,70 510,60 500,50 M556,106 C566,76 580,66 590,60" stroke="{GOLD}" stroke-width="4" fill="none"/>
<path d="M565,150 C590,160 600,190 590,220 M560,156 C570,180 560,210 540,230" stroke="#e8f7ff" stroke-width="2" fill="none"/>
<circle cx="530" cy="125" r="6" fill="#ffcf3a"/><circle cx="531" cy="125" r="2.5" fill="{NAVY}"/>
<g fill="#e8f7ff" opacity="0.5"><ellipse cx="460" cy="90" rx="40" ry="12"/><ellipse cx="100" cy="240" rx="50" ry="14"/></g>''')
# 099 Giudice del Cancello di Niflheim
scale=lambda x: f'<path d="M{x},-200 v-40 M{x-30},-240 h60" stroke="{GOLD}" stroke-width="3"/><path d="M{x-30},-240 l-10,30 h20z M{x+30},-240 l-10,30 h20z" fill="none" stroke="{GOLD}" stroke-width="2"/><path d="M{x-44},-210 q14,10 28,0 M{x+16},-210 q14,10 28,0" stroke="{GOLD}" stroke-width="2" fill="{GOLD}"/>'
FIG['099']=('void', '<g fill="none" stroke="#d8b25c" stroke-width="3" opacity="0.6">'+''.join(f'<path d="M{x},440 v-140 a30,30 0 0 1 60,0 v140"/>' for x in (40,130,410,500))+'</g>'
  +shadow(300,470,70,10)+hum(skin="#f4f0e0", cloth="#f4f0e0", legs="#f4f0e0", s=1.0, trim=GOLD,
  weapon=f'<path d="M59,-116 L62,-300" stroke="#fff4c2" stroke-width="5"/><path d="M40,-300 h44 C80,-280 44,-280 40,-300Z" fill="{GOLD}"/>',
  extra=f'<ellipse cx="0" cy="-262" rx="24" ry="29" fill="{GOLD}"/><path d="M-12,-266 h8 M4,-266 h8" stroke="#05070d" stroke-width="2.5"/><path d="M-40,-225 C-120,-290 -170,-280 -200,-240 C-160,-230 -130,-200 -110,-160 C-80,-170 -60,-180 -40,-180Z M40,-225 C120,-290 170,-280 200,-240 C160,-230 130,-200 110,-160 C80,-170 60,-180 40,-180Z" fill="#9fd6ef" fill-opacity="0.35" stroke="{PALE}" stroke-width="2"/>'+scale(-130)+scale(130)))
# 100 Avatar del Sole Nero
rays=''.join(f'<path d="M0,0 L{90*math.cos((a-0.2)/16*6.283):.1f},{90*math.sin((a-0.2)/16*6.283):.1f} L{200*math.cos(a/16*6.283):.1f},{200*math.sin(a/16*6.283):.1f} L{90*math.cos((a+0.2)/16*6.283):.1f},{90*math.sin((a+0.2)/16*6.283):.1f}Z" fill="#05070d" stroke="#6a3a9a" stroke-width="2"/>' for a in range(16))
FIG['100']=('void', f'<g transform="translate(300,280)">{rays}<circle r="100" fill="#05070d" stroke="#b07aff" stroke-width="3"/></g>'
  +hum(skin="#2a1a3a", cloth="#2a1a3a", legs="#2a1a3a", trim="#6a3a9a", s=0.55, y=420, extra='<circle cx="-9" cy="-266" r="4" fill="#b07aff"/><circle cx="9" cy="-266" r="4" fill="#b07aff"/>')
  +'<g fill="#e8f7ff" opacity="0.5"><circle cx="80" cy="500" r="3"/><circle cx="520" cy="480" r="3"/></g>'+''.join(f'<path d="M{x},520 l0,-20" stroke="#6a3a9a" stroke-width="2" opacity="0.5"/>' for x in (120,200,400,480)))
# 101 Guardiano dei Custodi
lance=f'<path d="M59,-116 L200,-200" stroke="#e8f7ff" stroke-width="5"/><path d="M59,-116 L200,-200" stroke="#9fd6ef" stroke-width="14" opacity="0.3"/>'
FIG['101']=('void', '<path d="M160,430 L300,120 L440,430Z" fill="#14141a" stroke="#d8b25c" stroke-width="2" opacity="0.8"/>'+shadow(300,470,50,8)
  +hum(skin="#9aa3ad", cloth="#2a3038", legs="#2a3038", head="none", s=1.0, weapon=lance, trim=ICE, extra=GREY()+'<g stroke="#9fd6ef" stroke-width="1" opacity="0.6"><path d="M-40,-220 l80,80 M40,-220 l-80,80 M-26,-140 v140 M26,-140 v140"/></g>').replace('scale(1.0)','scale(0.85,1.05)'))
# 102 Sorvegliante dei Custodi
FIG['102']=('void', '<g fill="none" stroke="#d8b25c" stroke-width="1.5" opacity="0.5">'+''.join(f'<rect x="{300-w}" y="{430-h}" width="{2*w}" height="20"/>' for w,h in [(200,20),(170,60),(140,100),(110,140),(80,180),(50,220)])+'</g>'
  +hum(skin="#9aa3ad", cloth="#14141a", legs="#14141a", head="none", s=0.9, y=440, trim=GOLD,
  extra=GREY()+f'<circle cx="-19" cy="-287" r="16" fill="none" stroke="{GOLD}" stroke-width="3"/><path d="M-35,-287 L-50,-250" stroke="{GOLD}" stroke-width="1.5"/><path d="M-48,-225 C-64,-140 -70,-60 -62,0 L62,0 C70,-60 64,-140 48,-225Z" fill="#14141a" stroke="{GOLD}" stroke-width="2"/><path d="M-40,-200 h80 M-44,-160 h88 M-50,-120 h100" stroke="{GOLD}" stroke-width="2"/>')
  +'<ellipse cx="300" cy="470" rx="60" ry="10" fill="#9fd6ef" opacity="0.3"/>')
# 103 Occhio di Panoptica
FIG['103']=('void', f'''<g fill="none" stroke="{GOLD}" stroke-width="3">
<ellipse cx="300" cy="300" rx="240" ry="70" transform="rotate(-20 300 300)"/><ellipse cx="300" cy="300" rx="240" ry="70" transform="rotate(20 300 300)"/><ellipse cx="300" cy="300" rx="70" ry="240"/></g>
<g fill="#14141a" stroke="{ICE}" stroke-width="1.5" opacity="0.8">'''+''.join(f'<rect x="{x}" y="{y}" width="50" height="34"/>' for x,y in [(60,120),(490,140),(70,420),(480,420),(270,60)])+f'''</g>
<circle cx="300" cy="300" r="140" fill="#14141a" stroke="{GOLD}" stroke-width="5"/>
<path d="M170,300 C220,210 380,210 430,300 C380,390 220,390 170,300Z" fill="{PALE}" stroke="{GOLD}" stroke-width="3"/>
<circle cx="300" cy="300" r="62" fill="#05070d" stroke="#9fd6ef" stroke-width="4"/>
<g fill="none" stroke="#fff" stroke-width="2">'''+''.join(f'<path d="M300,300 m{40*math.cos(a/6*6.283):.0f},{40*math.sin(a/6*6.283):.0f} a40,40 0 0 1 {-40*math.cos(a/6*6.283)+40*math.cos((a+1)/6*6.283):.0f},{-40*math.sin(a/6*6.283)+40*math.sin((a+1)/6*6.283):.0f}"/>' for a in range(0,6,2))+f'''</g>
<circle cx="300" cy="300" r="16" fill="#fff"/>''')
# 104 Pensiero silenzioso
faces=''.join(f'<g transform="translate({x},{y}) scale(0.5)" opacity="0.6"><ellipse rx="26" ry="32" fill="none" stroke="{PALE}" stroke-width="3"/><circle cx="-9" cy="-4" r="3" fill="{PALE}"/><circle cx="9" cy="-4" r="3" fill="{PALE}"/></g>' for x,y in [(280,200),(320,240),(270,300),(330,330),(290,380),(310,170)])
FIG['104']=('deep', f'''<circle cx="300" cy="290" r="190" fill="none" stroke="{ICE}" stroke-width="2" stroke-dasharray="3 9" opacity="0.6"/>
<path d="M300,100 C240,100 220,150 228,200 C200,240 190,320 200,400 C210,450 240,480 300,500 C360,480 390,450 400,400 C410,320 400,240 372,200 C380,150 360,100 300,100Z" fill="#e8f7ff" fill-opacity="0.18" stroke="{PALE}" stroke-width="2.5"/>
<path d="M228,220 C180,260 150,320 140,380 M372,220 C420,260 450,320 460,380" stroke="{PALE}" stroke-width="12" fill="none" stroke-linecap="round" opacity="0.3"/>
{faces}''')
# 105 Antica drago della tempesta
FIG['105']=('sky', '<rect width="600" height="600" fill="#2a3448" opacity="0.6"/><g stroke="#fff4c2" stroke-width="3" fill="none">'+''.join(f'<path d="M{x},{y} l-14,36 l14,-4 l-14,40"/>' for x,y in [(80,80),(520,90),(150,420),(470,440),(300,40)])+'</g>'+f'''
<path d="M300,260 C200,120 70,90 20,120 C80,160 100,190 110,230 C60,230 40,250 30,280 C110,270 180,290 250,320 Z" fill="#3a4658" stroke="{GOLD}" stroke-width="3"/>
<path d="M300,260 C400,120 530,90 580,120 C520,160 500,190 490,230 C540,230 560,250 570,280 C490,270 420,290 350,320 Z" fill="#3a4658" stroke="{GOLD}" stroke-width="3"/>
<path d="M260,270 C245,340 260,410 300,450 C340,410 355,340 340,270 C330,230 270,230 260,270Z" fill="#4a5668" stroke="{GOLD}" stroke-width="3"/>
<path d="M300,450 C320,510 380,540 440,540 C400,515 360,490 330,440Z" fill="#4a5668" stroke="{GOLD}" stroke-width="2.5"/>
<path d="M300,250 C280,215 278,180 300,158 C322,180 320,215 300,250Z" fill="#4a5668" stroke="{GOLD}" stroke-width="2.5"/>
<path d="M300,165 C275,160 265,135 278,118 L300,128 L322,118 C335,135 325,160 300,165Z" fill="#4a5668" stroke="{GOLD}" stroke-width="2.5"/>
<path d="M282,122 l-18,-40 l26,30 M318,122 l18,-40 l-26,30" fill="{PALE}" stroke="{ICE}" stroke-width="2"/>
<circle cx="290" cy="138" r="4" fill="#7dfcff"/><circle cx="310" cy="138" r="4" fill="#7dfcff"/>
<g fill="{PALE}" opacity="0.7"><path d="M270,300 l6,-10 l6,10z M310,340 l6,-10 l6,10z M290,380 l6,-10 l6,10z"/></g>
<path d="M300,168 L292,200 L304,198 L294,240" stroke="#fff4c2" stroke-width="3" fill="none"/>
<circle cx="300" cy="300" r="260" fill="none" stroke="#7dfcff" stroke-width="2" opacity="0.25"/>''')
# 106 La Donna sul Muro
FIG['106']=('ice', '<rect x="0" y="330" width="600" height="100" fill="url(#ice)" opacity="0.8"/><path d="M0,330 h600" stroke="#e8f7ff" stroke-width="3"/>'
  +'<circle cx="300" cy="200" r="200" fill="url(#glow)" opacity="0.35"/>'
  +f'''<g>
<path d="M300,330 C270,330 250,300 252,250 C254,200 266,150 276,120 L324,120 C334,150 346,200 348,250 C350,300 330,330 300,330Z" fill="#14101a" stroke="#e8f7ff" stroke-width="2.5"/>
<path d="M276,140 C250,170 230,210 210,250 L222,256 C240,220 260,190 282,165Z" fill="#14101a" stroke="#e8f7ff" stroke-width="2"/>
<path d="M324,140 C350,120 370,90 380,60 L392,66 C384,100 364,135 330,165Z" fill="#14101a" stroke="#e8f7ff" stroke-width="2"/>
<rect x="292" y="96" width="16" height="22" fill="#14101a"/>
<ellipse cx="300" cy="78" rx="20" ry="25" fill="#14101a" stroke="#e8f7ff" stroke-width="2.5"/>
<path d="M290,78 q5,3 9,0 M302,78 q5,3 9,0" stroke="#e8f7ff" stroke-width="1.5" fill="none"/>
<path d="M280,64 C270,90 270,130 262,160 M320,64 C330,90 330,130 338,160" stroke="#14101a" stroke-width="8" fill="none"/>
</g>
<g fill="#e8f7ff">'''+''.join(f'<circle cx="{x}" cy="{y}" r="1.6"/>' for x,y in [(270,200),(330,230),(290,280),(315,170),(285,140),(305,300)])+'</g>'
  +'<g stroke="#9fd6ef" stroke-width="2" fill="none" opacity="0.5"><path d="M0,380 l60,10 l40,-8 l70,14 M600,370 l-80,14 l-40,-6"/></g>'
  +''.join(human(x,470,30,op=0.85) for x in (150,180,420)))

from frame import *
import math
FIG={}
SPEAR=lambda c=GOLD: f'<path d="M62,-300 L58,10" stroke="#6b4a2a" stroke-width="6"/><path d="M62,-330 l-10,30 h20z" fill="{c}" stroke="{DGOLD}"/>'
# 010 Guerriero sauro
mac=f'<g transform="rotate(-30 59 -116)"><rect x="54" y="-230" width="12" height="120" fill="#6b4a2a" stroke="{DGOLD}"/>'+''.join(f'<path d="M54,{-225+i*14} l-8,5 l8,5z M66,{-225+i*14} l8,5 l-8,5z" fill="#1a1a22"/>' for i in range(7))+'</g>'
FIG['010']=('jungle', shadow(300,470,80,12)+hum(skin="#5f8a4a", cloth="#2f5a3a", head="lizard", weapon=mac,
  extra=f'<path d="M20,-140 C60,-120 90,-60 120,-10 L104,0 C80,-50 50,-100 20,-120Z" fill="#5f8a4a" stroke="{GOLD}" stroke-width="2.5"/><path d="M-30,-210 h60 v25 h-60z" fill="#3fae8a" stroke="{GOLD}" stroke-width="2"/><circle cx="24" cy="-276" r="4" fill="#ffcf3a"/>'))
# 011 Rapace apicale
FIG['011']=('jungle', shadow(300,470,150,14)+f'''
<path d="M130,300 C190,250 330,250 380,290 C400,310 400,350 380,370 C340,390 270,390 230,370 C180,350 150,330 130,300Z" fill="#4a6a3a" stroke="{GOLD}" stroke-width="3"/>
<path d="M140,300 C100,290 60,300 30,320 C70,320 110,320 160,330Z" fill="#4a6a3a" stroke="{GOLD}" stroke-width="2.5"/>
<path d="M380,300 C400,250 420,200 450,180 C490,160 540,170 560,190 C540,205 500,210 470,215 C450,240 430,280 400,320Z" fill="#4a6a3a" stroke="{GOLD}" stroke-width="3"/>
<path d="M470,215 C500,215 535,205 556,192" stroke="{GOLD}" stroke-width="2"/>
<g fill="{PALE}">'''+''.join(f'<path d="M{x},{200+(x-470)*-0.12:.0f} l4,10 l4,-10z"/>' for x in range(478,550,10))+f'''</g>
<circle cx="480" cy="185" r="5" fill="#ffcf3a"/><circle cx="481" cy="185" r="2" fill="{NAVY}"/>
<g stroke="#b8642a" stroke-width="4" fill="none" opacity="0.8"><path d="M200,280 l10,20 M240,270 l10,22 M280,268 l10,22 M320,272 l10,20"/></g>
<path d="M270,370 L250,430 L230,462 L270,462 L270,440 L295,380Z M330,370 L330,430 L320,462 L360,462 L350,430 L350,380Z" fill="#4a6a3a" stroke="{GOLD}" stroke-width="2.5"/>
<path d="M232,462 c-8,-10 -6,-22 4,-26 M322,462 c-8,-10 -6,-22 4,-26" stroke="{PALE}" stroke-width="4" fill="none"/>
<path d="M380,320 l20,40 l-6,4 l-20,-36z" fill="#4a6a3a" stroke="{GOLD}" stroke-width="2"/>'''+human(110,466,55))
# 012 Scorpione gigante
legs=''.join(f'<path d="M{x},360 L{x+d*30},{330} L{x+d*50},{455}" stroke="#a06a2a" stroke-width="8" fill="none" stroke-linejoin="round"/>' for x,d in [(250,-1),(280,-1),(310,-1),(340,-1)]) 
FIG['012']=('desert', shadow(300,470,170,14)+legs+f'''
<ellipse cx="300" cy="370" rx="110" ry="48" fill="#c48a3a" stroke="{GOLD}" stroke-width="3"/>
<g stroke="#5a3a1a" stroke-width="3" fill="none"><path d="M240,330 v80 M270,325 v90 M300,322 v96 M330,325 v90 M360,330 v80"/></g>
<path d="M400,360 C450,340 470,280 450,220 C430,160 360,140 330,170 C320,180 330,190 340,188 C380,180 420,200 420,250 C420,300 400,330 390,340Z" fill="#c48a3a" stroke="{GOLD}" stroke-width="3"/>
<path d="M336,186 L310,200 L338,172Z" fill="#3a1a0a" stroke="{GOLD}" stroke-width="1.5"/>
<circle cx="318" cy="196" r="10" fill="url(#fire)" opacity="0.8"/>
<path d="M200,360 C160,350 130,330 110,300" stroke="#c48a3a" stroke-width="14" fill="none"/>
<path d="M200,385 C160,400 130,420 110,430" stroke="#c48a3a" stroke-width="14" fill="none"/>
<path d="M110,300 C70,290 60,250 90,240 C100,260 110,270 130,268 C120,250 125,235 140,232 C150,270 140,300 110,300Z" fill="#c48a3a" stroke="{GOLD}" stroke-width="2.5"/>
<path d="M110,430 C70,440 60,480 90,490 C100,470 110,460 130,462 C120,480 125,495 140,498 C150,460 140,430 110,430Z" fill="#c48a3a" stroke="{GOLD}" stroke-width="2.5"/>
<circle cx="200" cy="360" r="4" fill="{NAVY}"/><circle cx="205" cy="375" r="4" fill="{NAVY}"/>''')
# 013 Re Scimmia del Bambù
bam=''.join(f'<g><rect x="{x}" y="60" width="14" height="380" fill="#7aa04a" stroke="#4a6a2a"/>'+''.join(f'<path d="M{x},{y} h14" stroke="#4a6a2a" stroke-width="3"/>' for y in range(100,440,60))+'</g>' for x in (40,80,500,540))
staff=f'<path d="M-140,-160 L150,-60" stroke="#c48a3a" stroke-width="8"/><circle cx="-140" cy="-160" r="8" fill="{GOLD}"/><circle cx="150" cy="-60" r="8" fill="{GOLD}"/>'
FIG['013']=('jungle', bam+shadow(300,470,70,10)+hum(skin="#e0b060", cloth="#b03a2a", head="round", s=0.9, weapon=staff,
  extra=f'<ellipse cx="0" cy="-252" rx="16" ry="12" fill="#f3dcb0"/><circle cx="-9" cy="-266" r="3.5" fill="{NAVY}"/><circle cx="9" cy="-266" r="3.5" fill="{NAVY}"/><path d="M-8,-248 q8,6 16,0" stroke="{NAVY}" stroke-width="2" fill="none"/><circle cx="-28" cy="-266" r="9" fill="#e0b060" stroke="{GOLD}" stroke-width="2"/><circle cx="28" cy="-266" r="9" fill="#e0b060" stroke="{GOLD}" stroke-width="2"/><path d="M-24,-288 l8,-18 l8,14 l8,-18 l8,18 l8,-14 l6,18z" fill="#7aa04a" stroke="{GOLD}" stroke-width="1.5"/><path d="M28,-30 C80,-20 110,-60 100,-100 C95,-120 80,-110 85,-95" stroke="#e0b060" stroke-width="7" fill="none"/>'))
# 014 Mago da battaglia atlantideo
tri=f'<path d="M62,-310 L58,10" stroke="#e8907a" stroke-width="6"/><path d="M44,-350 v40 h36 v-40 M62,-360 v50" stroke="#e8907a" stroke-width="5" fill="none"/>'
FIG['014']=('sea', shadow(300,470,70,10)+hum(skin="#9fc8d8", cloth="#2f6a8a", head="round", weapon=tri,
  extra=f'<path d="M-26,-290 C-30,-250 -40,-230 -44,-210 M26,-290 C30,-250 40,-230 44,-210" stroke="#1f4a6a" stroke-width="8" fill="none"/><path d="M-20,-244 l-6,4 M-20,-238 l-6,4 M20,-244 l6,4 M20,-238 l6,4" stroke="#1f4a6a" stroke-width="2"/><g fill="none" stroke="{PALE}" stroke-width="2"><path d="M-66,-130 c-20,-10 -40,10 -60,0 c-20,-10 -30,10 -50,0"/></g><circle cx="-150" cy="-140" r="24" fill="url(#glow)"/><path d="M-170,-150 q20,-20 40,0 q-20,20 -40,0z" fill="{ICE}"/>'))
# 015 Osservatore (Custode grigio)
FIG['015']=('void', f'<path d="M180,0 L300,320 L420,0Z" fill="{ICE}" opacity="0.08"/>'+shadow(300,480,50,8)+hum(skin="#9aa3ad", cloth="#6a7480", head="grey", s=0.75, x=300, y=480, extra=f'<path d="M-40,-225 v80 M40,-225 v80" stroke="#55606a" stroke-width="1"/>')
  +f'<g fill="none" stroke="{ICE}" stroke-opacity="0.5" stroke-width="2"><circle cx="300" cy="260" r="60"/><circle cx="300" cy="260" r="90"/><circle cx="300" cy="260" r="120"/></g>')
# 016 Ombra del vuoto
FIG['016']=('void', f'''<circle cx="120" cy="140" r="30" fill="url(#fire)" opacity="0.6"/>
<path d="M300,120 C260,120 250,160 255,190 C220,200 200,260 205,320 C205,380 190,430 160,470 C200,460 220,480 250,470 C270,480 290,465 300,480 C320,465 330,480 350,470 C380,480 400,460 440,470 C410,430 395,380 395,320 C400,260 380,200 345,190 C350,160 340,120 300,120Z" fill="#05070d" stroke="#6a3a9a" stroke-width="3"/>
<path d="M255,200 C220,230 180,260 150,320 C180,300 210,290 240,260 M345,200 C380,230 420,260 450,320 C420,300 390,290 360,260" fill="#05070d" stroke="#6a3a9a" stroke-width="2.5"/>
<circle cx="285" cy="165" r="7" fill="#b07aff"/><circle cx="315" cy="165" r="7" fill="#b07aff"/>
<circle cx="285" cy="165" r="16" fill="#b07aff" opacity="0.2"/><circle cx="315" cy="165" r="16" fill="#b07aff" opacity="0.2"/>
<g stroke="#6a3a9a" stroke-width="2" fill="none" opacity="0.6"><path d="M200,470 c-20,-30 10,-50 -10,-80 M400,470 c20,-30 -10,-50 10,-80"/></g>''')
# 017 Guardia anubiana
khop=f'<path d="M59,-116 L59,-180 C59,-220 100,-230 110,-200 C100,-210 80,-205 75,-180 L75,-116Z" fill="#c9a27a" stroke="{DGOLD}" stroke-width="2"/>'
FIG['017']=('desert', shadow(300,470,70,10)+hum(skin="#1a1a22", cloth="#e9dcc0", legs="#1a1a22", head="jackal", weapon=khop,
  extra=f'<path d="M-48,-225 C-30,-200 30,-200 48,-225 L40,-200 C20,-185 -20,-185 -40,-200Z" fill="{GOLD}" stroke="{DGOLD}"/><path d="M-30,-150 h60 v-12 h-60z" fill="{GOLD}"/><circle cx="-9" cy="-272" r="3.5" fill="{GOLD}"/><circle cx="9" cy="-272" r="3.5" fill="{GOLD}"/><path d="M-6,-228 C-40,-200 -80,-200 -110,-210" stroke="url(#fire)" stroke-width="18" fill="none" opacity="0.5"/>'))
# 018 Fenice solare
FIG['018']=('desert', f'''<path d="M200,430 L300,330 L400,430Z" fill="#a9842f" opacity="0.7"/>
<circle cx="300" cy="250" r="190" fill="url(#fire)" opacity="0.55"/>
<path d="M300,230 C240,150 140,120 60,160 C120,170 150,200 160,230 C120,230 100,250 90,270 C150,260 210,270 260,290Z" fill="#f0a030" stroke="#fff4c2" stroke-width="3"/>
<path d="M300,230 C360,150 460,120 540,160 C480,170 450,200 440,230 C480,230 500,250 510,270 C450,260 390,270 340,290Z" fill="#f0a030" stroke="#fff4c2" stroke-width="3"/>
<path d="M280,230 C270,280 280,320 300,340 C320,320 330,280 320,230 C315,200 285,200 280,230Z" fill="#e85a20" stroke="#fff4c2" stroke-width="3"/>
<path d="M290,335 C250,380 240,440 260,500 C280,440 290,400 300,360 C310,400 320,440 340,500 C360,440 350,380 310,335Z" fill="#c0401a" stroke="#fff4c2" stroke-width="2.5"/>
<path d="M300,210 C285,205 280,185 290,172 C300,160 315,165 318,180 L332,186 L316,192 C314,204 308,210 300,210Z" fill="#e85a20" stroke="#fff4c2" stroke-width="2.5"/>
<path d="M296,170 C290,150 300,140 305,130 C306,145 312,150 310,168" fill="#fff4c2"/>
<circle cx="305" cy="182" r="3" fill="#fff"/>''')
# 019 Doppelganger
FIG['019']=('steppe', f'<line x1="300" y1="80" x2="300" y2="480" stroke="{ICE}" stroke-width="2" stroke-dasharray="6 6" opacity="0.6"/>'
  +shadow(200,470,60,10)+shadow(400,470,60,10)
  +hum(skin="#c9a27a", cloth="#3a4a6a", s=0.85, x=200, extra='<circle cx="-9" cy="-266" r="3" fill="#0b1626"/><circle cx="9" cy="-266" r="3" fill="#0b1626"/>')
  +hum(skin="#aab4bd", cloth="#7a8590", legs="#7a8590", s=0.85, x=400, trim=ICE, extra='<circle cx="-9" cy="-266" r="3" fill="#e8f7ff"/><circle cx="9" cy="-266" r="3" fill="#e8f7ff"/><path d="M-40,-200 l30,40 M10,-210 l30,50" stroke="#e8f7ff" stroke-width="2" opacity="0.6"/>'))
# 020 Signore della guerra marziano
rifle=f'<path d="M-70,-130 L90,-180 L96,-168 L-60,-116Z" fill="#55606a" stroke="{GOLD}" stroke-width="2"/><circle cx="96" cy="-176" r="8" fill="#7dfcff"/>'
FIG['020']=('desert', '<rect width="600" height="430" fill="#8a2a1a" opacity="0.25"/>'+''.join(f'<path d="M{x},{y} l-4,14" stroke="#e05a4a" stroke-width="2" opacity="0.7"/>' for x,y in [(80,120),(150,200),(220,90),(400,150),(470,230),(520,110),(350,60),(110,300),(500,320)])
  +shadow(300,470,70,10)+hum(skin="#b0402a", cloth="#3a3a44", head="round", weapon=rifle,
  extra=f'<path d="M-6,-294 C-10,-320 10,-320 6,-294 L4,-280 L-4,-280Z" fill="#1a1a22"/><path d="M-48,-225 l-14,-14 h30z M48,-225 l14,-14 h-30z" fill="#d8d0c0" stroke="{GOLD}"/><path d="M-16,-260 l10,6 M16,-260 l-10,6" stroke="#1a1a22" stroke-width="3"/>'))
# 021 Pianta carnivora venusiana
FIG['021']=('jungle', f'''<rect width="600" height="430" fill="#6a2a8a" opacity="0.18"/>
<g stroke="#4a7a3a" stroke-width="14" fill="none" stroke-linecap="round"><path d="M300,420 C240,440 180,430 120,470"/><path d="M300,420 C360,450 420,440 490,480"/><path d="M300,420 C280,470 260,500 230,540"/></g>
<path d="M300,420 C290,360 300,320 300,300" stroke="#4a7a3a" stroke-width="22"/>
<g stroke="{GOLD}" stroke-width="2.5">
<path d="M300,300 C200,300 130,230 150,170 C200,200 250,230 300,250Z" fill="#b04a9a"/>
<path d="M300,300 C400,300 470,230 450,170 C400,200 350,230 300,250Z" fill="#b04a9a"/>
<path d="M300,260 C230,200 220,130 260,100 C280,150 290,200 300,240Z" fill="#d07ac0"/>
<path d="M300,260 C370,200 380,130 340,100 C320,150 310,200 300,240Z" fill="#d07ac0"/>
</g>
<ellipse cx="300" cy="260" rx="50" ry="30" fill="#3a0a2a" stroke="{GOLD}" stroke-width="2"/>
<g fill="{PALE}">'''+''.join(f'<path d="M{x},{245} l5,12 l5,-12z"/>' for x in range(262,336,12))+f'''</g>
<circle cx="300" cy="200" r="160" fill="#d07ac0" opacity="0.08"/>'''+human(130,468,45)+'''<path d="M120,470 c10,-5 20,-5 30,0" stroke="#4a7a3a" stroke-width="5" fill="none"/>''')
# 022 Sasquatch / Yeti
FIG['022']=('ice', shadow(300,470,90,12)+f'''
<path d="M300,110 C260,110 245,140 245,170 C210,180 190,230 192,290 L170,380 L200,385 L215,320 L225,380 L230,470 L285,470 L295,390 L305,390 L315,470 L370,470 L375,380 L385,320 L400,385 L430,380 L408,290 C410,230 390,180 355,170 C355,140 340,110 300,110Z" fill="#dfe6ea" stroke="{GOLD}" stroke-width="3"/>
<ellipse cx="300" cy="165" rx="30" ry="26" fill="#6a5a50"/>
<circle cx="290" cy="158" r="4" fill="{NAVY}"/><circle cx="310" cy="158" r="4" fill="{NAVY}"/>
<path d="M290,178 q10,5 20,0" stroke="{NAVY}" stroke-width="2" fill="none"/>
<g stroke="#b0bcc4" stroke-width="2" fill="none"><path d="M230,220 l10,14 M260,240 l8,14 M350,220 l-10,14 M330,250 l-8,14 M260,300 l6,12 M340,300 l-6,12"/></g>
<ellipse cx="460" cy="200" rx="34" ry="28" fill="#7a7a80" stroke="{GOLD}" stroke-width="2"/>
<path d="M408,290 C430,260 440,230 450,220" stroke="#dfe6ea" stroke-width="22" fill="none"/>'''+human(130,468,50))
# 023 Guardia della regina amazzone
blow=f'<path d="M-59,-116 L-140,-200" stroke="#6b4a2a" stroke-width="5"/>'
FIG['023']=('jungle', shadow(300,470,70,10)+hum(skin="#a0683a", cloth="#2f5a3a", legs="#a0683a", head="round", weapon=SPEAR()+blow,
  extra=f'<path d="M-30,-290 L-40,-340 L-20,-300 L-14,-350 L-4,-300 L4,-356 L10,-300 L20,-348 L24,-298 L40,-336 L30,-290Z" fill="{GOLD}" stroke="#3fae8a" stroke-width="2"/><path d="M-46,-220 h92 v20 h-92z M-40,-160 h80 v-12 h-80z" fill="{GOLD}"/><path d="M-26,-150 L-30,-60 L30,-60 L26,-150Z" fill="#2f5a3a" stroke="{GOLD}" stroke-width="2"/><path d="M-20,-264 h10 M10,-264 h10" stroke="{GOLD}" stroke-width="3"/>'))
# 024 Golem di cristallo saturniano
FIG['024']=('void', shadow(300,470,110,14)+f'''
<g fill="none" stroke="{ICE}" stroke-opacity="0.35" stroke-width="2"><ellipse cx="300" cy="280" rx="200" ry="40"/><ellipse cx="300" cy="280" rx="240" ry="55"/></g>
<g stroke="{GOLD}" stroke-width="2.5" fill="#c8a870" fill-opacity="0.75">
<path d="M300,100 L340,130 L330,180 L270,180 L260,130Z"/>
<path d="M230,190 L370,190 L400,300 L340,360 L260,360 L200,300Z"/>
<path d="M230,195 L170,240 L150,330 L190,340 L205,270Z M370,195 L430,240 L450,330 L410,340 L395,270Z"/>
<path d="M260,360 L240,470 L290,470 L295,370Z M340,360 L360,470 L310,470 L305,370Z"/>
</g>
<g stroke="{PALE}" stroke-width="1.5" opacity="0.7" fill="none"><path d="M230,190 L300,270 L370,190 M200,300 L300,270 L400,300 M300,270 V360"/></g>
<circle cx="300" cy="265" r="24" fill="#05070d" stroke="{PALE}" stroke-width="2"/><circle cx="300" cy="265" r="40" fill="url(#glow)" opacity="0.6"/>
<g fill="#c8a870" stroke="{GOLD}" stroke-width="1.5"><path d="M120,250 l10,-12 l10,12 l-10,12z M470,300 l8,-10 l8,10 l-8,10z M500,220 l6,-8 l6,8 l-6,8z M90,320 l6,-8 l6,8 l-6,8z"/></g>
<path d="M285,140 h10 M305,140 h10" stroke="#7dfcff" stroke-width="4"/>''')
# 025 Occultista del Sole Nero
sun='<g transform="translate(0,-200)">'+''.join(f'<path d="M0,0 L{14*math.cos(a/12*6.283):.1f},{14*math.sin(a/12*6.283):.1f} L{26*math.cos((a+0.6)/12*6.283):.1f},{26*math.sin((a+0.6)/12*6.283):.1f}Z" fill="#05070d" stroke="#c8c8d0" stroke-width="1"/>' for a in range(12))+'</g>'
bigsun='<g transform="translate(450,130) scale(0.75)">'+''.join(f'<path d="M0,0 L{60*math.cos(a/12*6.283):.1f},{60*math.sin(a/12*6.283):.1f} L{110*math.cos((a+0.6)/12*6.283):.1f},{110*math.sin((a+0.6)/12*6.283):.1f}Z" fill="#05070d" stroke="#6a3a9a" stroke-width="1.5"/>' for a in range(12))+'<circle r="40" fill="#05070d" stroke="#6a3a9a" stroke-width="2"/></g>'
FIG['025']=('ice', bigsun+shadow(300,470,70,10)+hum(skin="#e6dcd0", cloth="#14141a", legs="#14141a", head="round", trim="#c8c8d0",
  extra=sun+'<path d="M-30,-292 C-30,-310 30,-310 30,-292 L36,-286 H-36Z" fill="#14141a" stroke="#c8c8d0" stroke-width="1.5"/><circle cx="-59" cy="-116" r="22" fill="#6a3a9a" opacity="0.6"/><circle cx="-59" cy="-116" r="10" fill="#05070d"/>'))
# 026 Kraken abissale
tent=''.join(f'<path d="{d}" stroke="#7a1a2a" stroke-width="{w}" fill="none" stroke-linecap="round"/>' for d,w in [("M250,450 C200,380 120,360 90,260 C80,220 110,200 120,230",24),("M350,450 C400,380 480,360 510,260 C520,220 490,200 480,230",24),("M280,460 C260,360 200,300 210,200 C215,170 240,170 235,195",18),("M320,460 C340,360 400,300 390,200 C385,170 360,170 365,195",18)])
FIG['026']=('sea', f'<path d="M160,330 L200,250 L230,330Z" fill="#6b4a2a" stroke="{GOLD}"/><path d="M200,250 v-70 l40,60z" fill="{PALE}"/>'+tent+f'''
<g fill="none" stroke="#e05a6a" stroke-width="2" opacity="0.7">'''+''.join(f'<circle cx="{x}" cy="{y}" r="4"/>' for x,y in [(110,300),(100,270),(490,300),(500,270),(225,260),(375,260)])+f'''</g>
<path d="M200,470 C200,410 250,380 300,380 C350,380 400,410 400,470Z" fill="#5a0f1f" stroke="{GOLD}" stroke-width="3"/>
<circle cx="300" cy="440" r="26" fill="#ffcf3a" stroke="{GOLD}" stroke-width="2"/><ellipse cx="300" cy="440" rx="6" ry="20" fill="{NAVY}"/>''')
# 027 Balena del cielo
FIG['027']=('sky', f'''
<path d="M70,300 C90,220 220,190 330,200 C430,210 500,250 520,290 C530,310 560,290 580,250 C590,300 570,340 540,350 C560,370 580,400 575,430 C550,400 520,380 500,370 C440,400 330,410 230,390 C140,375 60,350 70,300Z" fill="#1f3a6a" stroke="{GOLD}" stroke-width="3"/>
<path d="M80,320 C150,360 300,385 460,360 C420,395 300,400 200,385 C140,375 90,350 80,320Z" fill="#e8f7ff" opacity="0.85"/>
<g stroke="#4f9cc4" stroke-width="2" opacity="0.7"><path d="M120,340 l-6,20 M160,350 l-6,22 M200,358 l-6,22 M240,362 l-6,22 M280,364 l-6,22"/></g>
<path d="M250,330 C230,370 200,410 170,430 C220,420 260,390 290,350Z" fill="#1f3a6a" stroke="{GOLD}" stroke-width="2.5"/>
<circle cx="130" cy="290" r="6" fill="{PALE}"/><circle cx="130" cy="290" r="3" fill="{NAVY}"/>
<g fill="#7dfcff">'''+''.join(f'<circle cx="{x}" cy="{y}" r="3"/>' for x,y in [(200,230),(240,222),(280,218),(320,220),(360,226),(400,236),(440,250)])+f'''</g>
<g fill="none" stroke="{PALE}" stroke-width="2" opacity="0.6"><path d="M60,250 q-20,-10 -30,-30 M50,270 q-30,-5 -40,-20"/></g>
<path d="M330,140 l30,0 l-6,10 h-18z" fill="#6b4a2a" stroke="{GOLD}"/><ellipse cx="345" cy="120" rx="24" ry="14" fill="#8a6a4a" stroke="{GOLD}"/>''')
# 028 Blemmye bruta
axe=f'<path d="M62,-300 L58,10" stroke="#6b4a2a" stroke-width="8"/><path d="M62,-290 C110,-310 120,-250 62,-240Z M58,-290 C10,-310 0,-250 58,-240Z" fill="#c8c8d0" stroke="{GOLD}" stroke-width="2"/>'
FIG['028']=('sea', shadow(300,470,90,12)+hum(skin="#8a5a3a", cloth="#8a5a3a", legs="#5a4a3a", head="none", s=1.15, weapon=axe,
  extra=f'<path d="M-48,-225 C-40,-240 40,-240 48,-225" stroke="{GOLD}" stroke-width="2.5" fill="#8a5a3a"/><ellipse cx="-18" cy="-200" rx="10" ry="7" fill="{PALE}"/><ellipse cx="18" cy="-200" rx="10" ry="7" fill="{PALE}"/><circle cx="-18" cy="-200" r="4" fill="{NAVY}"/><circle cx="18" cy="-200" r="4" fill="{NAVY}"/><path d="M-30,-214 l20,4 M30,-214 l-20,4" stroke="#3a2a1a" stroke-width="3"/><path d="M0,-196 l-5,16 h10z" fill="#6a4a2a"/><path d="M-16,-168 q16,8 32,0" stroke="#3a1a1a" stroke-width="3" fill="none"/><path d="M-40,-150 h80 v40 h-80z" fill="#5a4a3a" stroke="{GOLD}" stroke-width="2"/>')+human(140,468,50))
# 029 Panotti
ear=lambda sx: f'<path d="M{sx*14},-270 C{sx*60},-330 {sx*150},-330 {sx*170},-260 C{sx*180},-200 {sx*120},-150 {sx*60},-170 C{sx*40},-180 {sx*20},-220 {sx*14},-250Z" fill="#e0a090" stroke="{GOLD}" stroke-width="2.5"/><path d="M{sx*30},-255 C{sx*70},-300 {sx*130},-290 {sx*150},-250 M{sx*40},-230 C{sx*80},-240 {sx*120},-230 {sx*140},-210" stroke="#b07060" stroke-width="2" fill="none"/>'
FIG['029']=('steppe', shadow(300,470,50,8)+hum(skin="#e0b090", cloth="#6a4a8a", head="round", s=0.6, y=420,
  weapon=f'<path d="M59,-116 l20,-30 l6,4 l-18,30z" fill="{PALE}" stroke="{DGOLD}"/>',
  extra=ear(-1)+ear(1)+f'<circle cx="-9" cy="-266" r="3.5" fill="{NAVY}"/><circle cx="9" cy="-266" r="3.5" fill="{NAVY}"/><path d="M-10,-246 q10,8 20,0" stroke="{NAVY}" stroke-width="2" fill="none"/>')
  +'<g stroke="#9fd6ef" stroke-width="2" fill="none" opacity="0.6"><path d="M300,450 v14 M290,452 l-6,10 M310,452 l6,10"/></g>')
# 030 Cinocefalo delle Pescadores
FIG['030']=('jungle', '<path d="M420,430 L420,360 L470,330 L520,360 L520,430Z" fill="#6b4a2a" stroke="#d8b25c" stroke-width="2" transform="rotate(-6 470 380)"/><path d="M455,430 v-40 h24 v40z" fill="#0b1626" transform="rotate(-6 470 380)"/>'
  +shadow(280,470,70,10)+hum(skin="#9aa0a6", cloth="#c8b080", legs="#4a5a8a", head="round", s=0.85, x=280,
  extra=f'<ellipse cx="0" cy="-258" rx="16" ry="12" fill="#2a2a30"/><circle cx="-12" cy="-274" r="9" fill="#ffcf3a" stroke="{NAVY}" stroke-width="2"/><circle cx="12" cy="-274" r="9" fill="#ffcf3a" stroke="{NAVY}" stroke-width="2"/><circle cx="-12" cy="-274" r="4" fill="{NAVY}"/><circle cx="12" cy="-274" r="4" fill="{NAVY}"/><path d="M-30,-296 C-20,-310 20,-310 30,-296 L40,-290 H-40Z" fill="#4a3a2a" stroke="{GOLD}" stroke-width="1.5"/>'
  +''.join(f'<path d="M{20+i*14},{-40+i*6} C{40+i*20},{-20} {60+i*20},{0} {70+i*16},{-10}" stroke="{"#e8e8e8" if i%2 else "#2a2a30"}" stroke-width="10" fill="none"/>' for i in range(0))
  +f'<path d="M24,-60 C80,-60 110,-20 120,40" stroke="#2a2a30" stroke-width="10" fill="none" stroke-dasharray="14 10"/><path d="M24,-60 C80,-60 110,-20 120,40" stroke="#e8e8e8" stroke-width="10" fill="none" stroke-dasharray="10 14" stroke-dashoffset="12"/>'))

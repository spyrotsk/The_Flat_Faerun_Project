from frame import *
FIG={}
# 001 Assassino a orologeria: figura snella d'ottone sui tetti
FIG['001']=('city', shadow(300,470,70,10)+f'''
<circle cx="470" cy="120" r="34" fill="{PALE}" opacity="0.8"/>
<g stroke="{DGOLD}" stroke-width="2.5" fill="url(#gold)">
<ellipse cx="300" cy="150" rx="26" ry="32"/>
<path d="M268,190 h64 l10,110 h-84 z"/>
<path d="M276,300 l-14,160 h22 l16,-150 z M324,300 l14,160 h-22 l-16,-150 z"/>
<path d="M268,195 l-40,70 l14,8 l42,-62 z"/>
<path d="M332,195 l46,48 l-10,10 l-44,-40 z"/>
</g>
<g stroke="{DGOLD}" stroke-width="1.5" fill="none"><path d="M272,220 h56 M270,245 h60 M266,270 h68"/><circle cx="300" cy="235" r="14"/><path d="M300,235 l0,-10 M300,235 l7,4"/></g>
<path d="M372,250 L452,190 L458,198 L380,258 Z" fill="{PALE}" stroke="{DGOLD}" stroke-width="1.5"/>
<ellipse cx="290" cy="145" rx="6" ry="4" fill="#7dff9a"/><ellipse cx="312" cy="145" rx="6" ry="4" fill="#7dff9a"/>
<g fill="{PALE}" opacity="0.5"><circle cx="250" cy="200" r="10"/><circle cx="238" cy="188" r="7"/><circle cx="350" cy="200" r="9"/><circle cx="362" cy="186" r="6"/></g>''')
# 002 Picchiatore mutato dal Vril
FIG['002']=('city', shadow(300,470,90,12)+f'''
<g stroke="{GOLD}" stroke-width="2.5" fill="#3b4a3a">
<circle cx="300" cy="150" r="30"/>
<path d="M240,190 C250,180 350,180 360,190 L380,300 L340,320 L260,320 L220,300 Z"/>
<path d="M262,320 l-12,146 h34 l16,-120 l16,120 h34 l-12,-146 z" fill="#2a3340"/>
<path d="M240,195 C200,220 190,280 200,320 l26,-4 C222,280 236,240 258,220 Z"/>
<path d="M360,195 C400,215 418,250 420,290 l-26,6 C390,260 378,240 350,225 Z"/>
</g>
<g stroke="#7dff9a" stroke-width="2" fill="none" opacity="0.9"><path d="M265,200 l10,30 l-6,25 M330,210 l-8,26 l10,30 M210,250 l8,30 M405,250 l-6,25 M290,135 l6,10"/></g>
<circle cx="290" cy="150" r="5" fill="#7dff9a"/><circle cx="312" cy="150" r="5" fill="#7dff9a"/>
<path d="M286,168 q14,8 28,0" stroke="{PALE}" stroke-width="2" fill="none"/>
<rect x="404" y="120" width="12" height="190" fill="#6b4a2a" stroke="{DGOLD}" transform="rotate(12 410 215)"/>
<rect x="390" y="100" width="56" height="34" fill="#55606a" stroke="{GOLD}" stroke-width="2" transform="rotate(12 418 117)"/>''')
# 003 Mammut del terrore
FIG['003']=('steppe', shadow(300,470,170,16)+f'''
<path d="M140,300 C130,220 200,170 290,170 C380,165 450,210 455,280 L460,330 C470,380 450,400 440,400 L430,460 L395,460 L390,400 L330,405 L325,462 L290,462 L285,400 L230,400 L220,460 L185,460 L180,390 C150,370 140,340 140,300Z" fill="#6b3f24" stroke="{GOLD}" stroke-width="3"/>
<path d="M140,300 C110,300 100,340 112,380 C120,410 108,440 92,450 C112,456 135,430 135,400 C140,370 150,350 160,345Z" fill="#6b3f24" stroke="{GOLD}" stroke-width="3"/>
<path d="M160,340 C120,380 120,440 190,440 C150,420 150,380 175,355Z" fill="{PALE}" stroke="{DGOLD}" stroke-width="2"/>
<path d="M190,345 C170,400 200,450 250,430 C215,420 205,385 210,350Z" fill="{PALE}" stroke="{DGOLD}" stroke-width="2"/>
<circle cx="190" cy="275" r="5" fill="#ff5a3a"/>
<g stroke="#8b5a3a" stroke-width="2" fill="none" opacity="0.8"><path d="M240,200 l-6,20 M280,190 l-5,22 M330,190 l-4,22 M380,200 l-4,22 M420,230 l-5,20 M260,300 l-5,20 M350,300 l-5,22"/></g>
<g fill="{PALE}" opacity="0.7"><circle cx="300" cy="175" r="4"/><circle cx="350" cy="178" r="3"/><circle cx="250" cy="185" r="3"/></g>'''+human(520,466,55))
# 004 Antenato gigante (Alti Bianchi)
FIG['004']=('steppe', '''<g fill="#d8b25c" opacity="0.5"><path d="M40,430 L55,250 L70,430Z M500,430 L520,200 L540,430Z M550,430 L562,280 L574,430Z"/></g>'''+shadow(300,470,80,12)+f'''
<g stroke="{DGOLD}" stroke-width="2.5">
<path d="M300,90 c-22,0 -30,18 -28,40 c2,20 14,32 28,32 c14,0 26,-12 28,-32 c2,-22 -6,-40 -28,-40z" fill="#f3ecdf"/>
<path d="M272,100 c-6,30 -8,60 -4,80 l12,-10 c-4,-30 0,-55 6,-70z M328,100 c6,30 8,60 4,80 l-12,-10 c4,-30 0,-55 -6,-70z" fill="{PALE}"/>
<path d="M252,170 h96 l16,140 h-128 z" fill="url(#gold)"/>
<path d="M236,310 h128 l-16,40 h-96z" fill="{DGOLD}"/>
<path d="M262,350 l-8,116 h32 l12,-100 l12,100 h32 l-8,-116z" fill="url(#gold)"/>
<path d="M252,175 c-30,20 -40,80 -36,120 l20,-2 c0,-40 10,-80 24,-100z M348,175 c30,20 40,70 46,100 l-18,6 c-8,-30 -18,-70 -36,-90z" fill="url(#gold)"/>
</g>
<circle cx="300" cy="235" r="20" fill="none" stroke="{NAVY}" stroke-width="2"/><g stroke="{NAVY}" stroke-width="2"><path d="M300,205 v-8 M300,265 v8 M270,235 h-8 M330,235 h8"/></g>
<path d="M392,60 L388,470" stroke="{GOLD}" stroke-width="5"/><path d="M392,40 l-12,30 h24z" fill="{PALE}" stroke="{GOLD}"/>
<circle cx="392" cy="55" r="22" fill="url(#glow)"/>
<path d="M288,128 h8 M306,128 h8" stroke="#4f9cc4" stroke-width="3"/>'''+human(170,468,52))
# 005 Drago della tempesta
FIG['005']=('sky', f'''
<g fill="#6d7a8a" opacity="0.5"><ellipse cx="160" cy="130" rx="130" ry="40"/><ellipse cx="450" cy="110" rx="150" ry="45"/></g>
<path d="M300,250 C230,150 120,120 50,140 C100,170 120,200 130,230 C90,230 70,250 60,270 C120,265 170,280 230,300 Z" fill="#3d5266" stroke="{GOLD}" stroke-width="3"/>
<path d="M300,250 C370,150 480,120 550,140 C500,170 480,200 470,230 C510,230 530,250 540,270 C480,265 430,280 370,300 Z" fill="#3d5266" stroke="{GOLD}" stroke-width="3"/>
<g stroke="{ICE}" stroke-width="1.5" fill="none" opacity="0.8"><path d="M290,255 L180,170 L150,200 L90,160 M310,255 L420,170 L450,200 L510,160"/></g>
<path d="M270,260 C260,320 270,380 300,420 C330,380 340,320 330,260 C320,230 280,230 270,260Z" fill="#4a6178" stroke="{GOLD}" stroke-width="3"/>
<path d="M300,420 C310,470 350,500 400,500 C370,480 340,460 320,410Z" fill="#4a6178" stroke="{GOLD}" stroke-width="2.5"/>
<path d="M300,250 C285,220 280,190 300,170 C320,190 315,220 300,250Z" fill="#4a6178" stroke="{GOLD}" stroke-width="2.5"/>
<path d="M300,175 C280,170 272,150 282,135 L300,145 L318,135 C328,150 320,170 300,175Z" fill="#4a6178" stroke="{GOLD}" stroke-width="2.5"/>
<path d="M285,140 l-12,-28 l18,20 M315,140 l12,-28 l-18,20" fill="{PALE}" stroke="{DGOLD}"/>
<circle cx="292" cy="152" r="3" fill="{ICE}"/><circle cx="308" cy="152" r="3" fill="{ICE}"/>
<path d="M300,178 L290,215 L305,212 L292,260 L322,205 L306,208 L316,178Z" fill="{PALE}" stroke="{ICE}" stroke-width="1"/>
<g stroke="{PALE}" stroke-width="2.5" fill="none"><path d="M80,60 l-20,50 l18,-4 l-18,50" /><path d="M520,330 l-18,40 l16,-3 l-14,40"/></g>''')
# 007 Regina dei vermi dei ghiacci
FIG['007']=('ice', '''<rect x="0" y="430" width="600" height="170" fill="#9fd6ef" opacity="0.25"/>'''+f'''
<path d="M600,520 C520,520 470,470 440,430 C400,380 380,320 360,280 C330,220 300,180 250,170" stroke="#cfe6f3" stroke-width="96" fill="none" stroke-linecap="round"/>
<path d="M600,520 C520,520 470,470 440,430 C400,380 380,320 360,280 C330,220 300,180 250,170" stroke="{GOLD}" stroke-width="100" fill="none" stroke-linecap="round" opacity="0.0"/>
<g stroke="#9fb8c8" stroke-width="3" fill="none">'''+''.join(f'<path d="M{x-40},{y-10} q40,30 80,-10"/>' for x,y in [(500,490),(455,445),(420,390),(390,330),(360,270),(320,215)])+f'''</g>
<circle cx="250" cy="170" r="58" fill="#dbeef8" stroke="{GOLD}" stroke-width="3"/>
<circle cx="242" cy="166" r="40" fill="{NAVY}"/>
<g fill="{PALE}" stroke="{ICE}" stroke-width="1">'''+''.join(f'<path d="M{242+40*__import__("math").cos(a/8*6.283):.0f},{166+40*__import__("math").sin(a/8*6.283):.0f} L{242+22*__import__("math").cos((a+0.5)/8*6.283):.0f},{166+22*__import__("math").sin((a+0.5)/8*6.283):.0f} L{242+40*__import__("math").cos((a+1)/8*6.283):.0f},{166+40*__import__("math").sin((a+1)/8*6.283):.0f}Z"/>' for a in range(8))+f'''</g>
<g fill="#ff7a3a" opacity="0.8"><circle cx="210" cy="118" r="4"/><circle cx="196" cy="140" r="4"/><circle cx="290" cy="118" r="4"/><circle cx="300" cy="140" r="4"/></g>
<path d="M190,215 C130,260 80,300 40,330" stroke="url(#glow)" stroke-width="60" fill="none" opacity="0.7"/>'''+human(120,470,48)+'''<circle cx="110" cy="420" r="10" fill="url(#fire)"/>''')
# 008 Leviatano
FIG['008']=('sea', f'''
<path d="M60,430 C80,360 180,320 300,318 C440,316 520,360 545,430 Z" fill="#3c4a4e" stroke="{GOLD}" stroke-width="3"/>
<g fill="#5b6a62" stroke="{DGOLD}" stroke-width="1.5">'''+''.join(f'<path d="M{x},{y} l18,-26 l18,26z"/>' for x,y in [(150,360),(200,342),(250,332),(300,330),(350,332),(400,340),(450,355)])+f'''</g>
<g><path d="M290,330 v-60" stroke="#6b4a2a" stroke-width="5"/><circle cx="290" cy="262" r="26" fill="#3f7a4a"/><circle cx="270" cy="275" r="18" fill="#2f5a3a"/>
<path d="M380,334 v-40" stroke="#6b4a2a" stroke-width="4"/><circle cx="380" cy="290" r="18" fill="#3f7a4a"/></g>
<path d="M545,430 C565,400 590,380 600,385 L600,440 Z" fill="#3c4a4e" stroke="{GOLD}" stroke-width="2.5"/>
<path d="M90,430 C70,400 80,380 100,385" stroke="{GOLD}" stroke-width="3" fill="none"/>
<circle cx="110" cy="400" r="6" fill="{PALE}"/><circle cx="110" cy="400" r="3" fill="{NAVY}"/>
<ellipse cx="320" cy="400" rx="38" ry="18" fill="url(#glow)"/><ellipse cx="320" cy="400" rx="12" ry="7" fill="#7dfcff"/>
<path d="M170,300 c-6,-30 4,-50 0,-80 M175,300 c10,-28 20,-40 30,-70" stroke="{PALE}" stroke-width="3" fill="none" opacity="0.7"/>
<g stroke="{PALE}" stroke-width="2" fill="none"><path d="M220,180 q8,-8 16,0 q8,-8 16,0 M420,200 q6,-6 12,0 q6,-6 12,0"/></g>
<path d="M470,470 l40,0 l-8,14 h-26z" fill="#6b4a2a" stroke="{GOLD}"/><path d="M490,470 v-40 l18,30z" fill="{PALE}"/>''')
# 009 Tigre del Glaciar
FIG['009']=('ice', '''<path d="M0,430 h600 v170 h-600z" fill="#e8f7ff" opacity="0.18"/>'''+shadow(300,468,160,14)+f'''
<path d="M150,380 C140,320 200,280 280,285 C360,280 420,290 450,320 C470,340 470,380 460,400 L470,462 L440,462 L430,410 L400,415 L405,462 L375,462 L365,410 L250,410 L245,462 L215,462 L210,405 C180,410 160,400 150,380Z" fill="#dfe8ee" stroke="{GOLD}" stroke-width="3"/>
<path d="M450,320 C490,300 520,330 540,300 C540,340 500,350 465,345Z" fill="#dfe8ee" stroke="{GOLD}" stroke-width="2.5"/>
<g stroke="#5b6b7a" stroke-width="5" fill="none" stroke-linecap="round"><path d="M250,290 l-8,30 M290,288 l-6,34 M330,288 l-4,32 M370,292 l-4,30 M410,300 l-6,28"/></g>
<path d="M150,380 C110,380 80,350 85,320 C90,290 120,275 150,285 C175,292 185,320 180,345Z" fill="#dfe8ee" stroke="{GOLD}" stroke-width="3"/>
<path d="M90,330 C70,335 60,350 70,360 L110,365Z" fill="#c8d3dc" stroke="{GOLD}" stroke-width="2"/>
<path d="M98,350 l-4,40 l12,-36z M120,352 l-2,42 l12,-40z" fill="{PALE}" stroke="{DGOLD}" stroke-width="1.5"/>
<path d="M120,300 l5,-18 l12,14z" fill="#dfe8ee" stroke="{GOLD}" stroke-width="2"/>
<circle cx="120" cy="318" r="5" fill="#ffcf3a"/><circle cx="121" cy="318" r="2" fill="{NAVY}"/>
<g fill="{PALE}" opacity="0.9"><circle cx="480" cy="455" r="4"/><circle cx="500" cy="440" r="3"/><circle cx="520" cy="458" r="4"/></g>''')

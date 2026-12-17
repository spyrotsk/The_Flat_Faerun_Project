import sys; sys.path.insert(0,'/tmp/mm/src'); from frame import *
body='''
<!-- stelle e aurora -->
<path d="M40,170 C160,120 260,190 380,140 C470,105 540,150 580,130 L580,190 C520,205 460,170 380,200 C260,245 160,175 40,225 Z" fill="#9fd6ef" opacity="0.10"/>
<g fill="#e8f7ff"><circle cx="120" cy="120" r="1.6"/><circle cx="470" cy="95" r="1.4"/><circle cx="390" cy="160" r="1.1"/><circle cx="200" cy="80" r="1.2"/><circle cx="520" cy="230" r="1.3"/></g>
<!-- muro di ghiaccio all'orizzonte -->
<path d="M0,430 L0,372 L60,360 L120,368 L190,350 L260,362 L330,348 L400,360 L470,346 L540,358 L600,352 L600,430 Z" fill="url(#ice)" opacity="0.55"/>
<!-- stagni -->
<ellipse cx="170" cy="490" rx="150" ry="26" fill="#4f9cc4" opacity="0.55"/>
<ellipse cx="470" cy="520" rx="120" ry="20" fill="#4f9cc4" opacity="0.45"/>
<!-- sentinelle lontane -->
<g fill="#0b1626" stroke="#9fd6ef" stroke-width="1" opacity="0.8">
<path d="M78,432 c-8,0 -10,-30 -6,-44 c2,-8 10,-8 12,0 c4,14 2,44 -6,44z"/>
<path d="M520,430 c-8,0 -10,-30 -6,-44 c2,-8 10,-8 12,0 c4,14 2,44 -6,44z"/>
<path d="M440,428 c-6,0 -8,-22 -5,-33 c2,-6 8,-6 9,0 c3,11 2,33 -4,33z"/>
</g>
<!-- ombra -->
<ellipse cx="300" cy="468" rx="95" ry="14" fill="#000" opacity="0.35"/>
<!-- corpo del pinguino gigante -->
<path d="M300,120 C262,120 246,150 244,178 C228,210 206,290 212,360 C216,420 250,462 300,464 C350,462 384,420 388,360 C394,290 372,210 356,178 C354,150 338,120 300,120 Z" fill="#14202f" stroke="#d8b25c" stroke-width="3"/>
<!-- petto bianco/ghiaccio -->
<path d="M300,196 C270,198 254,250 252,320 C250,400 272,452 300,454 C328,452 350,400 348,320 C346,250 330,198 300,196 Z" fill="url(#ice)"/>
<!-- macchia gialla-oro del collo -->
<path d="M262,178 C250,196 258,226 276,226 C270,206 272,190 262,178 Z" fill="#d8b25c"/>
<path d="M338,178 C350,196 342,226 324,226 C330,206 328,190 338,178 Z" fill="#d8b25c"/>
<!-- becco -->

<path d="M296,160 L350,168 L300,176 Z" fill="#e9d8a6" stroke="#a9842f" stroke-width="1.5"/>
<!-- occhi (fissano lontano) -->
<circle cx="318" cy="150" r="5" fill="#e8f7ff"/><circle cx="320" cy="150" r="2.4" fill="#0b1626"/>
<!-- pinne -->
<path d="M222,240 C196,290 190,350 200,392 C212,370 228,320 236,268 Z" fill="#14202f" stroke="#d8b25c" stroke-width="2.5"/>
<path d="M378,240 C404,290 410,350 400,392 C388,370 372,320 364,268 Z" fill="#14202f" stroke="#d8b25c" stroke-width="2.5"/>
<!-- brina sulle pinne -->
<path d="M206,360 l6,6 M210,340 l6,6 M394,360 l-6,6 M390,340 l-6,6" stroke="#e8f7ff" stroke-width="2" stroke-linecap="round"/>
<!-- zampe -->
<path d="M268,458 l-22,12 h40 z M332,458 l22,12 h-40 z" fill="#d8b25c" stroke="#a9842f" stroke-width="1.5"/>
'''+human(150,468,62)+'''
<!-- metro di scala -->
<g stroke="#d8b25c" stroke-width="1.5" fill="none" opacity="0.9"><path d="M110,466 V406 M104,466 h12 M104,406 h12"/></g>
<g stroke="#d8b25c" stroke-width="1.5" opacity="0.9"><path d="M430,464 V122 M424,464 h12 M424,122 h12"/></g>
'''
open(sys.argv[1],'w').write(frame(body, ground="#1e3c5a", horizon=430, title="Sentinel"))

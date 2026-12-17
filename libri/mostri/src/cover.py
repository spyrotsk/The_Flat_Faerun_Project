import sys; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from frame import *
import math
# copertina: sigillo con il disco piatto e silhouette di creature lungo il muro di ghiaccio
rings=''.join(f'<circle cx="300" cy="320" r="{r}" fill="none" stroke="#d8b25c" stroke-width="1.2" opacity="0.5"/>' for r in (60,110,160))
body=f'''{STARS}
<circle cx="300" cy="320" r="200" fill="url(#ice)" opacity="0.9"/>
<circle cx="300" cy="320" r="170" fill="#1e3c5a"/>
{rings}
<circle cx="300" cy="320" r="40" fill="#e9d8a6" stroke="#a9842f" stroke-width="2"/>
<g fill="#0b1626" stroke="#d8b25c" stroke-width="1.5">
<path d="M300,120 c-16,0 -22,-40 -14,-60 c4,-12 24,-12 28,0 c8,20 2,60 -14,60z"/>
<path d="M140,190 C130,160 150,140 170,150 C180,130 200,140 196,160 C200,180 170,200 140,190Z"/>
<path d="M430,170 C450,140 490,140 500,170 C480,165 470,175 470,190 C450,190 440,185 430,170Z"/>
<path d="M90,380 C80,350 100,330 120,340 L130,300 L140,345 C150,360 130,390 90,380Z"/>
<path d="M480,400 C500,380 530,380 540,400 C520,410 500,420 480,400Z"/>
</g>
<path d="M300,320 m-150,0 a150,150 0 1 0 300,0 a150,150 0 1 0 -300,0" fill="none" stroke="#d8b25c" stroke-width="2" stroke-dasharray="2 10"/>'''
open(sys.argv[1],'w').write(frame(body, ground="#0b1626", horizon=600, title="Monster Manual"))

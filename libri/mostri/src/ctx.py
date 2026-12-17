import sys,re
t=open('/tmp/ffp/English/Story_Bible.md',encoding='utf-8').read().split('\n')
for term in sys.argv[1:]:
    print('==',term); n=0
    for i,l in enumerate(t):
        if re.search(term,l,re.I):
            j=re.search(term,l,re.I).start(); print(f'{i+1}: ...{l[max(0,j-150):j+450]}'); n+=1
            if n>=3: break

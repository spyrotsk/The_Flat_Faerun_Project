"""Assembla il Manuale dei Mostri (IT/EN) dalle schede del repo + prosa + figure."""
import re, sys, os, unicodedata
REPO, OUT = sys.argv[1], sys.argv[2]
SRC = os.path.dirname(os.path.abspath(__file__))
L = {
 'it': dict(file='Italian/Monster_Manual.md', title='Manuale dei Mostri', sub='Bestiario della Terra Infinita',
   region='Regione', cr='Grado di Sfida', sheet='### Scheda', hooks='### Agganci per il Master',
   toc='Indice', intro_h='Come leggere questo manuale', fig='Figura', todo='*Descrizione in preparazione.*',
   intro='''Ogni creatura occupa una pagina: una **figura** in stile sigillo (la sagoma umana, quando c'è, indica la scala), un **motto** raccolto sul campo, quattro paragrafi di **descrizione** (Aspetto, Habitat ed ecologia, Tattiche, Nella campagna), la **scheda** di gioco identica a quella del repository e alcuni **agganci** pronti per il master. Le creature seguono l'ordine delle regioni del bestiario.'''),
 'en': dict(file='English/Monster_Manual.md', title='Monster Manual', sub='Bestiary of the Infinite Earth',
   region='Region', cr='Challenge', sheet='### Stat Block', hooks='### Adventure Hooks',
   toc='Contents', intro_h='How to Read This Manual', fig='Figure', todo='*Description in progress.*',
   intro='''Each creature takes one page: a seal-style **figure** (the human silhouette, when present, shows scale), an **epigraph** gathered in the field, four paragraphs of **description** (Appearance, Habitat and Ecology, Tactics, In the Campaign), the game **stat block** exactly as in the repository, and a few ready-made **adventure hooks** for the DM. Creatures follow the order of the bestiary's regions.'''),
}
def slug(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii','ignore').decode().lower()
    s = re.sub(r'\(.*?\)', '', s)
    return re.sub(r'[^a-z0-9]+', '-', s).strip('-')
def parse(path):
    regions, mons, cur_reg, cur, part = [], [], None, None, None
    for line in open(path, encoding='utf-8'):
        line = line.rstrip('\n')
        if line.startswith('# ') and mons:
            if 'Appendi' in line: break
            part = line[2:].strip(); cur = None; continue
        if line.startswith('## '):
            cur_reg = line[3:].strip(); regions.append(cur_reg); cur = None; continue
        if line.startswith('### '):
            cur = dict(name=line[4:].strip().strip('*'), region=cur_reg, part=part, lines=[]); mons.append(cur); continue
        if line.strip() == '---': cur = None; continue
        if cur is not None: cur['lines'].append(line)
    for m in mons:
        while m['lines'] and not m['lines'][-1].strip(): m['lines'].pop()
        m['type'] = m['lines'][0].strip() if m['lines'] else ''
        m['block'] = '\n'.join(m['lines'][1:]).strip('\n')
        c = re.search(r'\*\*(?:Challenge|Grado di Sfida)\*\*:\s*([^\n]+)', m['block'])
        m['cr'] = c.group(1).strip() if c else '—'
    return mons
data = {k: parse(os.path.join(REPO, v['file'])) for k, v in L.items()}
assert len(data['it']) == len(data['en'])
os.makedirs(os.path.join(OUT, 'img'), exist_ok=True)
for lang, cfg in L.items():
    mons = data[lang]; os.makedirs(os.path.join(OUT, lang), exist_ok=True)
    out = [f"# {cfg['title']}\n\n*{cfg['sub']}*\n\n![](../img/000-copertina.svg)\n",
           '<div style="page-break-after: always;"></div>\n',
           f"## {cfg['intro_h']}\n\n{cfg['intro']}\n\n## {cfg['toc']}\n"]
    reg = None; done = 0; prt = None
    for i, m in enumerate(mons, 1):
        if m['part'] != prt:
            prt = m['part']; out.append(f"\n### {prt}\n")
        if m['region'] != reg:
            reg = m['region']; out.append(f"\n**{reg}**\n")
        out.append(f"{i}. [{m['name']}](#m{i:03d})")
    out.append('\n<div style="page-break-after: always;"></div>\n')
    for i, m in enumerate(mons, 1):
        en = data['en'][i-1]; sid = f"{i:03d}-{slug(en['name'])}"
        img = f"../img/{sid}.svg"
        prosa_p = os.path.join(SRC, 'prosa', lang, f"{i:03d}.md")
        prosa = open(prosa_p, encoding='utf-8').read().strip() if os.path.exists(prosa_p) else ''
        if prosa: done += 1
        head = (f'<a id="m{i:03d}"></a>\n\n## {m["name"]}\n\n{m["type"]}  \n'
                f"*{m['region']}* · **{cfg['cr']}:** {m['cr']}\n")
        fig = f'![{cfg["fig"]}: {m["name"]}]({img})\n' if os.path.exists(os.path.join(OUT, 'img', sid + '.svg')) else ''
        sheet = f"{cfg['sheet']}\n\n{m['block']}\n"
        if prosa and cfg['hooks'] in prosa:
            a, b = prosa.split(cfg['hooks'], 1); body = f"{a.strip()}\n\n{sheet}\n{cfg['hooks']}{b}\n"
        else:
            body = f"{prosa or cfg['todo']}\n\n{sheet}"
        out.append(f"{head}\n{fig}\n{body}\n<div style=\"page-break-after: always;\"></div>\n")
    txt = open(os.path.join(REPO, cfg['file']), encoding='utf-8').read()
    k = txt.find('\n# Appendi')
    if k >= 0: out.append(txt[k+1:].strip() + '\n')
    fn = os.path.join(OUT, lang, ('Manuale_dei_Mostri' if lang == 'it' else 'Monster_Manual') + '.md')
    open(fn, 'w', encoding='utf-8').write('\n'.join(out))
    print(lang, len(mons), 'mostri,', done, 'con prosa')
# elenco id per le figure
with open(os.path.join(SRC, 'ids.txt'), 'w') as f:
    for i, m in enumerate(data['en'], 1): f.write(f"{i:03d}-{slug(m['name'])}\t{m['name']}\t{data['it'][i-1]['name']}\t{m['type']}\n")

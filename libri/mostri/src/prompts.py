#!/usr/bin/env python3
"""Genera i prompt per le illustrazioni dei mostri (prompt-immagini.md e .csv).

Uso: python3 src/prompts.py
"""
import csv, glob, importlib.util, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, 'src')

STYLE = ("Official Dungeons & Dragons 5th edition Monster Manual illustration, traditional fantasy "
         "digital painting with visible brushstrokes, watercolor and gouache texture, full-body subject "
         "isolated on a clean aged parchment paper background with soft faded edges, natural lighting, "
         "realistic anatomical detail, no border, no frame, no text")
NEGATIVE = ("text, letters, words, watermark, signature, logo, frame, border, vignette box, photo, "
            "3d render, cgi, anime, cartoon, cropped body, multiple subjects, busy background, scenery")

GROUND = {
    'ice': 'a small patch of snow and blue ice under its feet',
    'city': 'a few cobblestones and a wisp of coal smoke at its feet',
    'desert': 'a little drift of golden sand at its feet',
    'jungle': 'a few tropical leaves and ferns at its base',
    'sea': 'a hint of sea foam and dark water at its base',
    'deep': 'a faint swirl of deep dark water around it',
    'sky': 'a few wisps of cloud around it',
    'void': 'a faint haze of starry darkness fading into the parchment around it',
    'steppe': 'a tuft of dry grass and earth at its feet',
    'temple': 'a cracked flagstone at its feet',
    'cave': 'a few rocks and a glowing crystal at its feet',
    'forest': 'moss, roots and fallen leaves at its feet',
}
SCALE = {
    'Tiny': 'tiny creature, small enough to sit in a palm',
    'Small': 'small creature, about the height of a child',
    'Medium': 'human-sized creature',
    'Large': 'large creature, clearly bigger than a human',
    'Huge': 'huge creature, several times the height of a human',
    'Gargantuan': 'gargantuan colossal creature of immense scale',
}
FORMAT = {  # (proporzioni, dimensione consigliata)
    'Tiny': ('1:1', '2048x2048'), 'Small': ('2:3', '1365x2048'), 'Medium': ('2:3', '1365x2048'),
    'Large': ('1:1', '2048x2048'), 'Huge': ('3:2', '2048x1365'), 'Gargantuan': ('3:2', '2048x1365'),
}


def scenes():
    out = {}
    for f in sorted(glob.glob(os.path.join(SRC, 'fig', 'b*.py'))):
        import sys
        sys.path.insert(0, SRC)
        s = importlib.util.spec_from_file_location('fig', f)
        m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
        out.update({k: v[0] for k, v in m.FIG.items()})
    return out


def clean(t):
    t = re.sub(r'[*_`]', '', t)
    return re.sub(r'\s+', ' ', t).strip()


def main():
    sc = scenes()
    rows = []
    for line in open(os.path.join(SRC, 'ids.txt'), encoding='utf-8'):
        slug, en, it, typ = line.rstrip('\n').split('\t')
        num = slug[:3]
        typ = clean(typ)
        size = typ.split()[0]
        prose = open(os.path.join(SRC, 'prosa', 'en', num + '.md'), encoding='utf-8').read()
        app = re.search(r'### Appearance\s*\n(.+?)(?=\n###|\Z)', prose, re.S).group(1)
        desc = clean(app)
        kind = typ.split(',')[0]
        prompt = (f"{STYLE}. Subject: {clean(en)}, a {kind.lower()} ({SCALE.get(size, '')}). "
                  f"{desc} Only {GROUND.get(sc.get(num), 'a little ground at its feet')}, "
                  f"the rest of the background is plain parchment.")
        ratio, px = FORMAT.get(size, ('1:1', '2048x2048'))
        rows.append({'n': num, 'file': f'img/{slug}.png', 'en': clean(en), 'it': clean(it),
                     'size': size, 'ratio': ratio, 'px': px, 'prompt': prompt, 'negative': NEGATIVE})

    with open(os.path.join(ROOT, 'prompt-immagini.csv'), 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f)
        w.writerow(['numero', 'file', 'nome_en', 'nome_it', 'taglia', 'proporzioni', 'pixel', 'prompt', 'negative_prompt'])
        for r in rows:
            w.writerow([r['n'], r['file'], r['en'], r['it'], r['size'], r['ratio'], r['px'], r['prompt'], r['negative']])

    md = ['# Prompt per le illustrazioni del Manuale dei Mostri', '',
          'Un prompt in inglese per ogni mostro, tutti con lo stesso stile fisso in apertura. '
          'Salva ogni immagine finita con il nome indicato in **File** dentro la cartella `img/` '
          '(PNG, oppure lo stesso nome con .jpg o .webp), poi lancia `./rigenera_pdf.sh`: '
          'i PDF useranno le illustrazioni al posto delle figure a sigillo. '
          'I mostri senza immagine tengono la figura SVG.', '',
          '**Formato consigliato**: PNG, almeno 2048 px sul lato lungo. Proporzioni in base alla taglia: '
          'Minuscola 1:1, Piccola e Media 2:3 (verticale), Grande 1:1, Enorme e Mastodontica 3:2 (orizzontale).', '',
          '**Negative prompt** (per i generatori che lo supportano, uguale per tutti):', '',
          '```', NEGATIVE, '```', '',
          'Esiste anche `prompt-immagini.csv` con gli stessi dati, comodo per generarle in blocco.', '']
    for r in rows:
        md += [f"## {r['n']}. {r['it']} / {r['en']}", '',
               f"**File**: `{r['file']}` · **Taglia**: {r['size']} · **Formato**: {r['ratio']}, {r['px']} px", '',
               '```', r['prompt'], '```', '']
    open(os.path.join(ROOT, 'prompt-immagini.md'), 'w', encoding='utf-8').write('\n'.join(md))
    print(len(rows), 'prompt')


if __name__ == '__main__':
    main()

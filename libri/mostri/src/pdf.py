#!/usr/bin/env python3
"""Compila il manuale dei mostri in PDF (stile manuale D&D).

Uso: python3 src/pdf.py it|en [cartella di uscita]
Richiede: pandoc, google-chrome (headless), pypdf.
"""
import os, re, subprocess, sys, tempfile, html
from pypdf import PdfReader, PdfWriter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONTS = os.path.join(ROOT, 'src', 'fonts')
BOOKS = {
    'it': ('it/Manuale_dei_Mostri.md', 'Manuale dei Mostri', 'Bestiario della Terra Infinita',
           'Manuale_dei_Mostri_IT.pdf', 'Ambientazione per D&D 5E'),
    'en': ('en/Monster_Manual.md', 'Monster Manual', 'Bestiary of the Endless Earth',
           'Monster_Manual_EN.pdf', 'A Campaign Setting for D&D 5E'),
}
BREAK = '<div style="page-break-after: always;"></div>'

CSS = r"""
@font-face{font-family:Cinzel;src:url('file://%(f)s/Cinzel.ttf');font-weight:400 900}
@font-face{font-family:Garamond;src:url('file://%(f)s/EBGaramond.ttf');font-weight:400 800}
@font-face{font-family:Garamond;font-style:italic;src:url('file://%(f)s/EBGaramond-Italic.ttf');font-weight:400 800}
@page{size:A4;margin:15mm 15mm 17mm 15mm;background:#f3e9d2;
  @bottom-left{content:"The Flat Faer\00FBn Project";font-family:Cinzel;font-size:7pt;color:#7a5a2a}
  @bottom-right{content:counter(page);font-family:Cinzel;font-size:8pt;color:#7a5a2a}}
@page cover{margin:0;background:#0b1626;@bottom-left{content:none}@bottom-right{content:none}}
html{-webkit-print-color-adjust:exact;print-color-adjust:exact}
body{font-family:Garamond;font-size:10pt;line-height:1.28;color:#1d150c;margin:0}
a{color:inherit;text-decoration:none}
h1,h2,h3,h4{font-family:Cinzel;color:#58180d;font-weight:700}
.cover{page:cover;height:297mm;width:210mm;position:relative;background:#0b1626;color:#d8b25c;text-align:center;overflow:hidden}
.cover .frame{position:absolute;inset:10mm;border:0.6mm solid #a9842f;outline:0.25mm solid #d8b25c;outline-offset:-2.2mm}
.cover img{width:150mm;margin-top:52mm}
.cover .t1{font-family:Cinzel;font-size:13pt;letter-spacing:.45em;margin-top:22mm;color:#e9d8a6}
.cover .t2{font-family:Cinzel;font-size:38pt;font-weight:700;letter-spacing:.06em;margin:3mm 0 0;color:#d8b25c}
.cover .t3{font-family:Garamond;font-style:italic;font-size:15pt;color:#cfe8f5;margin-top:3mm}
.cover .t4{position:absolute;bottom:18mm;width:100%%;font-family:Cinzel;font-size:8pt;letter-spacing:.3em;color:#a9842f}
.cover .top{position:absolute;top:22mm;width:100%%;font-family:Cinzel;font-size:9pt;letter-spacing:.5em;color:#a9842f}
.page{break-after:page}
.page:last-child{break-after:auto}
.intro h2,.toc h2,.appendix h1{font-size:20pt;border-bottom:1.2pt solid #c9ad6a;padding-bottom:2mm;margin:0 0 4mm}
.intro p{font-size:11pt}
.toc{columns:3;column-gap:6mm;font-size:8.6pt;line-height:1.18}
.toc h2{column-span:all}
.toc .reg{font-family:Cinzel;font-weight:700;color:#58180d;font-size:7.4pt;margin:2.4mm 0 .8mm;break-after:avoid}
.toc .part{font-family:Cinzel;font-weight:700;color:#1d150c;font-size:9pt;margin:3mm 0 1mm;border-bottom:.6pt solid #c9ad6a;break-after:avoid}
.toc .row{display:flex;gap:1mm;break-inside:avoid}
.toc .row .n{flex:1;overflow:hidden;white-space:nowrap}
.toc .row .n::after{content:" . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .";color:#a08a5a}
.toc .row .p{color:#58180d;font-weight:600}
.mon .head{display:flex;gap:6mm;align-items:center;margin-bottom:3mm}
.mon .fig{flex:0 0 58mm}
.mon .fig img{width:58mm;height:58mm;display:block}
.mon .hd{flex:1}
.mon .fig.raster{flex:0 0 auto;max-width:78mm}
.mon .fig.raster img{width:auto;height:auto;max-width:78mm;max-height:66mm;mix-blend-mode:multiply}
.tight .fig.raster img{max-width:62mm;max-height:52mm}
.mon h2{font-size:21pt;line-height:1.05;margin:0 0 1.5mm;letter-spacing:.02em}
.mon .meta{font-style:italic;font-size:10pt;border-top:1.4pt solid #c9ad6a;padding-top:1.5mm;margin:0}
.mon .meta strong{font-style:normal;font-family:Cinzel;font-size:8pt;color:#58180d}
.mon blockquote{margin:3mm 0 0;padding:2mm 3mm;border-left:2pt solid #c9ad6a;background:#ece0c3;font-size:10pt}
.mon blockquote p{margin:0}
.mon .body{columns:2;column-gap:6mm;column-fill:balance}
.mon h3{font-size:9.5pt;letter-spacing:.06em;margin:2.4mm 0 .6mm;border-bottom:.6pt solid #c9ad6a;break-after:avoid}
.mon p{margin:0 0 1.6mm;text-align:justify;hyphens:auto}
.stat{margin-top:3mm!important;background:#fdf1dc;border-top:3pt solid #e69a28;border-bottom:3pt solid #e69a28;padding:1.5mm 2.5mm;margin:2.5mm 0;box-shadow:0 0 1.5mm #c9b48a;font-size:9.3pt;line-height:1.2}
.stat h3{border:none!important;color:#7a200d;font-size:10.5pt!important;margin:0 0 1mm!important}
.stat>ul{columns:2;column-gap:6mm}
.stat ul{list-style:none;padding:0;margin:0}
.stat>ul>li{break-inside:avoid}
.stat ul ul{padding-left:3mm}
.stat li{margin:.4mm 0}
.stat>ul>li{border-bottom:.4pt solid #e3c99a;padding-bottom:.4mm}
.stat strong{color:#7a200d}
.hooks ul{padding-left:4mm;margin:0;columns:2;column-gap:6mm}
.hooks li{break-inside:avoid}
.hooks li{margin:0 0 1.2mm}
.tight .fig:not(.raster){flex-basis:44mm}.tight .fig:not(.raster) img{width:44mm;height:44mm}
.tight .head{margin-bottom:1.5mm}.tight h2{font-size:18pt}
.tight .body,.tight .hooks{font-size:9.4pt;line-height:1.2}.tight .stat{font-size:8.7pt;line-height:1.13}
.appendix{font-size:9pt}
.appendix p{text-align:justify}
.appendix table{border-collapse:collapse;width:100%%;font-size:8.4pt;margin:3mm 0}
.appendix th{font-family:Cinzel;color:#58180d;text-align:left;border-bottom:1.2pt solid #58180d;padding:1mm}
.appendix td{vertical-align:top;padding:1.2mm 1mm;border-bottom:.4pt solid #d9c398}
.appendix tr:nth-child(even) td{background:#ebdfc2}
.appendix td:first-child{white-space:nowrap}
"""


def pandoc(md):
    return subprocess.run(['pandoc', '-f', 'markdown-auto_identifiers', '-t', 'html5'],
                          input=md, capture_output=True, text=True, check=True).stdout


def monster(chunk, imgdir, tight=()):
    mid = re.search(r'<a id="(m\d+)"></a>', chunk).group(1)
    name = re.search(r'^## (.+)$', chunk, re.M).group(1).strip()
    fig = re.search(r'!\[[^\]]*\]\(\.\./img/([^)]+)\)', chunk).group(1)
    raster = ''
    for ext in ('.png', '.jpg', '.jpeg', '.webp'):
        cand = os.path.splitext(fig)[0] + ext
        if os.path.exists(os.path.join(imgdir, cand)):
            fig, raster = cand, ' raster'
            break
    src_img = f'file://{imgdir}/{fig}'
    if raster:  # copia ridotta (circa 300 dpi a stampa) per non gonfiare il PDF
        from PIL import Image
        cache = os.path.join(tempfile.gettempdir(), 'mm-raster')
        os.makedirs(cache, exist_ok=True)
        dst = os.path.join(cache, os.path.splitext(fig)[0] + '.jpg')
        im = Image.open(os.path.join(imgdir, fig)).convert('RGB')
        im.thumbnail((920, 920))
        im.save(dst, quality=88)
        src_img = 'file://' + dst
    after_name = chunk.split('## ' + name, 1)[1]
    im = re.search(r'!\[.*?\]\(\.\./img/[^)]+\)', after_name)
    meta, rest = after_name[:im.start()], after_name[im.end():]
    quote = ''
    m = re.match(r'\s*((?:>.*\n?)+)', rest)
    if m:
        quote, rest = m.group(1), rest[m.end():]
    # sezioni: prosa | scheda | agganci
    parts = re.split(r'^(### .+)$', rest, flags=re.M)
    body = parts[0]
    secs = list(zip(parts[1::2], parts[2::2]))
    out, prose = [], []
    for h, txt in secs:
        title = h[4:].strip()
        if title in ('Scheda', 'Stat Block'):
            out.append('<div class="stat">' + pandoc(h + '\n' + txt) + '</div>')
        elif title.startswith('Agganci') or title.startswith('Adventure Hooks'):
            out.append('<div class="hooks">' + pandoc(h + '\n' + txt) + '</div>')
        else:
            prose.append(pandoc(h + '\n' + txt))
    cls = 'page mon tight' if mid in tight else 'page mon'
    return f'''<section class="{cls}" id="{mid}">
<div class="head"><div class="fig{raster}"><img src="{src_img}"></div>
<div class="hd"><h2>{html.escape(name)}</h2><div class="meta">{pandoc(meta)}</div>{('<blockquote>' + pandoc(re.sub(r'^> ?', '', quote, flags=re.M)) + '</blockquote>') if quote else ''}</div></div>
<div class="body">{pandoc(body) if body.strip() else ''}{''.join(prose)}</div>{''.join(out)}</section>''', mid, name


def toc(md_toc, pages, lang):
    lines, out = md_toc.splitlines(), []
    title = 'Indice' if lang == 'it' else 'Contents'
    out.append(f'<h2>{title}</h2>')
    for ln in lines:
        ln = ln.strip()
        if ln.startswith('### '):
            out.append(f'<div class="part">{html.escape(ln[4:])}</div>')
        elif ln.startswith('**') and ln.endswith('**'):
            out.append(f'<div class="reg">{html.escape(ln.strip("*"))}</div>')
        else:
            m = re.match(r'\d+\. \[(.+)\]\(#(m\d+)\)', ln)
            if m:
                p = pages.get(m.group(2), '00')
                out.append(f'<a class="row" href="#{m.group(2)}"><span class="n">{html.escape(m.group(1))}</span><span class="p">{p}</span></a>')
    return '<section class="page toc">' + '\n'.join(out) + '</section>'


def build_html(lang, pages, tight=()):
    src, title, sub, _, setting = BOOKS[lang]
    md = open(os.path.join(ROOT, src), encoding='utf-8').read()
    chunks = [c.strip() for c in md.split(BREAK)]
    imgdir = os.path.join(ROOT, 'img')
    secs, ids = [], []
    secs.append(f'''<section class="cover"><div class="frame"></div>
<div class="top">THE FLAT FAER&Ucirc;N PROJECT</div>
<img src="file://{imgdir}/000-copertina.svg">
<div class="t1">{html.escape(setting.upper())}</div>
<div class="t2">{html.escape(title)}</div>
<div class="t3">{html.escape(sub)}</div>
<div class="t4">GITHUB.COM/SPYROTSK/THE_FLAT_FAERUN_PROJECT</div></section>''')
    for c in chunks[1:]:
        if c.startswith('<a id="m'):
            s, mid, name = monster(c, imgdir, tight)
            secs.append(s); ids.append((mid, name))
        elif c.startswith('# Appendi'):
            secs.append('<section class="page appendix">' + pandoc(c) + '</section>')
        else:
            # introduzione + indice
            intro, idx = re.split(r'^## (?:Indice|Contents)\s*$', c, flags=re.M)
            secs.append('<section class="page intro">' + pandoc(intro) + '</section>')
            secs.append(toc(idx, pages, lang))
    css = CSS % {'f': FONTS}
    return f'<!DOCTYPE html><html lang="{lang}"><head><meta charset="utf-8"><title>{html.escape(title)}</title><style>{css}</style></head><body>{"".join(secs)}</body></html>', ids


def chrome(htmlfile, pdf):
    subprocess.run(['google-chrome', '--headless=new', '--no-sandbox', '--disable-gpu',
                    '--no-pdf-header-footer', '--generate-pdf-document-outline',
                    f'--print-to-pdf={pdf}', 'file://' + htmlfile],
                   check=True, capture_output=True)


def find_pages(pdf, ids):
    r = PdfReader(pdf)
    texts = [(p.extract_text() or '') for p in r.pages]
    pages, start = {}, 2
    for mid, name in ids:
        key = re.sub(r'[\s-]+', '', name)[:16]
        for i in range(start, len(texts)):
            t = texts[i]
            if key in re.sub(r'[\s-]+', '', t) and ('Grado di Sfida' in t or 'Challenge' in t):
                pages[mid] = i + 1; start = i + 1; break
    return pages


def main():
    lang = sys.argv[1]
    outdir = sys.argv[2] if len(sys.argv) > 2 else os.path.join(ROOT, 'pdf')
    os.makedirs(outdir, exist_ok=True)
    _, title, sub, fname, _ = BOOKS[lang]
    tmp = tempfile.mkdtemp()
    hf, raw = os.path.join(tmp, 'book.html'), os.path.join(tmp, 'raw.pdf')
    pages, tight = {}, set()
    # passate: 1) impagina, 2) stringe i mostri che sforano, 3) numeri di pagina nell'indice
    for n in range(3):
        doc, ids = build_html(lang, pages, tight)
        open(hf, 'w', encoding='utf-8').write(doc)
        chrome(hf, raw)
        new = find_pages(raw, ids)
        if n == 0:
            v = [new.get(m, 0) for m, _ in ids] + [len(PdfReader(raw).pages) - 1]
            tight = {ids[k][0] for k in range(len(ids)) if v[k + 1] - v[k] > 1}
            print('stretti:', sorted(tight))
        if new == pages and n:
            break
        pages = new
    missing = [m for m, _ in ids if m not in pages]
    w = PdfWriter(clone_from=raw)
    w.add_metadata({'/Title': f'The Flat Faerûn Project: {title}', '/Author': 'The Flat Faerûn Project',
                    '/Creator': 'The Flat Faerûn Project', '/Producer': 'The Flat Faerûn Project',
                    '/Subject': sub, '/Keywords': 'D&D 5E, bestiary, Flat Faerun'})
    out = os.path.join(outdir, fname)
    with open(out, 'wb') as f:
        w.write(f)
    print(out, len(PdfReader(out).pages), 'pagine; senza pagina:', missing)


if __name__ == '__main__':
    main()

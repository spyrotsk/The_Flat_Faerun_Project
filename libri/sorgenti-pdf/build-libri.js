// node build.js storia|mostri it|en
const fs = require('fs');
const path = require('path');
const { marked } = require('marked');
const { chromium } = require('playwright-core');
const { PDFDocument } = require('pdf-lib');

const BOOK = process.argv[2];
const LANG = process.argv[3];
const A = '/home/user/work/pdfb/assets';
const RES = '/home/user/spyrotsk/the_flat_faerun_project/Resources';
const LIB = '/mnt/project-files/libri';
const OUT = '/home/user/work/pdfb/out';
fs.mkdirSync(OUT, { recursive: true });
const f = p => 'file://' + p;
const REPO_URL = 'https://github.com/spyrotsk/The_Flat_Faerun_Project';

const COMMON = {
  it: {
    toc: 'Indice',
    disclaimerTitle: 'Opera di fantasia',
    disclaimer: 'La Terra piatta, il Muro di Ghiaccio, i Custodi, il Vril, la Rupes Nigra, i globi sovrapposti e ogni cospirazione di queste pagine sono inventati per un gioco di ruolo. Niente di tutto questo è vero, per quanto ne sia convinto lo zio che ne parla su internet. Personaggi, nazioni ed eventi storici reali sono usati liberamente in una storia alternativa; ogni somiglianza con società segrete realmente esistenti è puramente casuale (o almeno così vogliono farvi credere).',
    credits: 'Le mappe e molti nomi, popoli e luoghi vengono dal progetto collaborativo di worldbuilding "The World Beyond the Ice Wall" di Ohawhewhe e coautori (Dishwasherpossum, Mate888, Indigo, GlarnBoudin, Tiffinstorm, Scriv, Somebody-someone, Bizarroland, Strawguy, Boredombear). Tutto il merito per le mappe e le idee originali va a loro. Faerûn, Toril e i nomi dei Forgotten Realms appartengono a Wizards of the Coast e sono usati come omaggio.',
    compat: 'Compatibile con le regole della 5a edizione di Dungeons &amp; Dragons. Materiale non ufficiale, creato da fan.',
    repoLabel: 'Il progetto è libero e aperto ai contributi: segnalate errori o proponete modifiche su',
    map1: 'Tavola I — AD 1830: Il Volo dell\'Aquila (Atlas e il Mondo Conosciuto)',
    map2: 'Tavola II — Il Mondo oltre il Muro di Ghiaccio (Terra, Atlas e Akupara)',
    tagline: 'Anno Domini 1830. La Luna è tornata bianca. Oltre il Muro di Ghiaccio vi aspetta un mondo intero.',
  },
  en: {
    toc: 'Contents',
    disclaimerTitle: 'A work of fiction',
    disclaimer: 'The flat Earth, the Ice Wall, the Keepers, Vril, Rupes Nigra, the stacked globes and every conspiracy in these pages are made up for a tabletop game. None of it is true, however convinced your uncle on the internet may be. The real historical people, nations and events that appear here are used freely, in an alternate history; any resemblance to actual secret societies is purely coincidental (or so they want you to think).',
    credits: 'The maps and many names, peoples and places come from the collaborative worldbuilding project "The World Beyond the Ice Wall" by Ohawhewhe and co-authors (Dishwasherpossum, Mate888, Indigo, GlarnBoudin, Tiffinstorm, Scriv, Somebody-someone, Bizarroland, Strawguy, Boredombear). All credit for the original maps and ideas goes to them. Faerûn, Toril and the Forgotten Realms names belong to Wizards of the Coast and are used as a homage.',
    compat: 'Compatible with the fifth edition rules of Dungeons &amp; Dragons. Unofficial fan-made content.',
    repoLabel: 'The project is free and open to contributions: report errors or suggest changes at',
    map1: 'Plate I — AD 1830: The Flight of the Eagle (Atlas and the Known World)',
    map2: 'Plate II — The World Beyond the Ice Wall (Earth, Atlas and Akupara)',
    tagline: 'Anno Domini 1830. The Moon has turned white again. Beyond the Ice Wall, a whole world is waiting.',
  },
}[LANG];

const BOOKS = {
  storia: {
    it: { src: 'storia/Libro_della_Storia_IT.md', title: 'Il Libro della Storia', subtitle: 'La Terra Infinita · Ambientazione per D&amp;D 5e', out: 'Libro_della_Storia_IT.pdf' },
    en: { src: 'storia/Book_of_the_Story_EN.md', title: 'The Book of the Story', subtitle: 'The Infinite Earth · A Campaign Setting for D&amp;D 5e', out: 'Book_of_the_Story_EN.pdf' },
  },
  mostri: {
    it: { src: 'mostri/it/Manuale_dei_Mostri.md', title: 'Manuale dei Mostri', subtitle: 'Bestiario della Terra Infinita · Per D&amp;D 5e', out: 'Manuale_dei_Mostri_IT.pdf', stat: 'Scheda' },
    en: { src: 'mostri/en/Monster_Manual.md', title: 'Monster Manual', subtitle: 'Bestiary of the Infinite Earth · For D&amp;D 5e', out: 'Monster_Manual_EN.pdf', stat: 'Stat Block' },
  },
}[BOOK][LANG];

let idn = 0;
const toc = [];
const stripEmoji = s => s.replace(/[\u{1F300}-\u{1FAFF}\u{2600}-\u{27BF}\u{FE0F}]/gu, '').trim();
function md2html(md, collect) {
  md = md.replace(/^> \[!(NOTE|TIP|WARNING)\]\n/gm, '> ');
  const renderer = new marked.Renderer();
  renderer.heading = function ({ tokens, depth }) {
    const clean = stripEmoji(this.parser.parseInline(tokens));
    const id = 'h' + (++idn);
    if (collect && depth <= collect) toc.push({ depth, text: clean.replace(/<[^>]+>/g, ''), id });
    return `<h${depth} id="${id}">${clean}</h${depth}>\n`;
  };
  return marked.parse(md, { renderer, gfm: true });
}

let md = fs.readFileSync(path.join(LIB, BOOKS.src), 'utf8');
let content = '';
let tocHtml = '';

if (BOOK === 'storia') {
  // drop the file's own title block and hand-written index: the PDF builds its own
  md = md.slice(md.search(/^## Intro/m));
  let html = md2html(md, 2).replace(/<h1 /g, '<h1 class="part" ').replace(/<hr>/g, '');
  content = `<section class="content">${html}</section>`;
  tocHtml = `<section class="toc"><h2>${COMMON.toc}</h2>` + toc.map(t =>
    `<div class="toc-${t.depth === 1 ? 'part' : 'ch'}"><a href="#${t.id}">${t.text}</a></div>`).join('') + '</section>';
} else {
  md = md.replace(/\.\.\/img\//g, f(A + '/img/'));
  const chunks = md.split(/<div style="page-break-after: always;"><\/div>/);
  // chunk 0: title + cover image; chunk 1: how to read + index; then creatures; last may hold appendix
  const intro = chunks[1];
  const [howto, index] = intro.split(/^## (?:Indice|Contents)\s*$/m);
  content += `<section class="content intro">${md2html(howto)}</section>`;
  tocHtml = `<section class="toc mtoc"><h2>${COMMON.toc}</h2>${md2html(index)}</section>`;
  for (const c of chunks.slice(2)) {
    if (!c.trim()) continue;
    let html = md2html(c);
    if (/^\s*<h1/.test(html) || !/<a id="m\d+"/.test(c)) { // appendix
      content += `<section class="content appendix">${html.replace(/<h1 /g, '<h1 class="part" ')}</section>`;
      continue;
    }
    // split head (name, meta, figure, epigraph) from body (h3 sections)
    const i = html.indexOf('<h3');
    let head = html.slice(0, i), body = html.slice(i);
    // stat block: from the stat h3 to the next h3
    const re = new RegExp(`(<h3 id="[^"]+">${BOOKS.stat}</h3>[\\s\\S]*?)(?=<h3 )`);
    body = body.replace(re, m => `<div class="stat">${m}</div>`);
    content += `<section class="creature">${head}<div class="cols">${body}</div></section>`;
  }
}

const css = fs.readFileSync(A + '/fonts.css', 'utf8') + `
@page { size: A4; margin: 0 0 11mm 0; }
@page cover { margin: 0; }
html { background: #f4ead2; }
body { margin: 0; font-family: 'EB Garamond', 'FFSym', Georgia, serif; font-size: 10pt; line-height: 1.32; color: #1d1a14;
  -webkit-print-color-adjust: exact; print-color-adjust: exact; }
a { color: inherit; text-decoration: none; }
.cover { page: cover; height: 297mm; width: 210mm; position: relative; overflow: hidden; break-after: page; background: #0d0b08; }
.cover.map { background: #0d0b08 url('${f(A + '/Map2_s.jpg')}') 50% 62%/auto 116% no-repeat; }
.cover .veil { position: absolute; inset: 0; background: linear-gradient(180deg, rgba(10,8,5,.82) 0%, rgba(10,8,5,.25) 38%, rgba(10,8,5,.25) 62%, rgba(10,8,5,.9) 100%); }
.cover .t { position: absolute; top: 16mm; left: 0; right: 0; text-align: center; color: #f3e2b3; }
.cover .logo { width: 186mm; padding: 5mm 6mm; background: rgba(10,14,24,.82); border-top: 1px solid #c9ad6a; border-bottom: 1px solid #c9ad6a; box-sizing: border-box; }
.cover .band { display: inline-block; margin-top: 6mm; padding: 3mm 10mm 4mm; background: rgba(10,8,5,.78); border-top: 1px solid #c9ad6a; border-bottom: 1px solid #c9ad6a; }
.cover .booktitle { font-family: 'Cinzel Decorative', serif; font-weight: 900; font-size: 30pt; text-shadow: 0 2px 6px #000; letter-spacing: 1pt; }
.cover .sub { font-family: 'Cinzel', serif; font-size: 12pt; letter-spacing: 2pt; margin-top: 3mm; text-shadow: 0 1px 4px #000; }
.cover .art { position: absolute; top: 92mm; left: 30mm; width: 150mm; height: 150mm; }
.cover .b { position: absolute; bottom: 20mm; left: 18mm; right: 18mm; text-align: center; color: #f3e2b3; font-style: italic; font-size: 13pt; text-shadow: 0 1px 4px #000; }
.cover .auth { font-family: 'Cinzel', serif; font-style: normal; font-size: 9pt; letter-spacing: 1pt; margin-top: 4mm; }
.front { break-after: page; padding-top: 40mm !important; text-align: center; }
.front .sym { width: 34mm; margin-bottom: 4mm; }
.front h2 { font-family: 'Cinzel', serif; color: #58180d; font-size: 18pt; border-bottom: 2px solid #c9ad6a; display: inline-block; padding: 0 8mm 2mm; }
.front p { max-width: 130mm; margin: 4mm auto; font-size: 11pt; text-align: justify; }
.front .small { font-size: 9pt; color: #5b4a30; text-align: center; }
.toc { break-after: page; column-count: 2; column-gap: 9mm; }
.toc > h2 { column-span: all; font-family: 'Cinzel', serif; color: #58180d; font-size: 22pt; text-align: center; margin: 0 0 6mm; border-bottom: 2px solid #c9ad6a; }
.toc-part { font-family: 'Cinzel', serif; font-size: 9.5pt; color: #58180d; margin: 3mm 0 .8mm; break-after: avoid; }
.toc-ch { font-size: 9pt; margin-left: 3mm; line-height: 1.3; }
.mtoc h3 { font-family: 'Cinzel', serif; font-size: 10pt; color: #58180d; margin: 3mm 0 1mm; break-after: avoid; }
.mtoc p { margin: 1.5mm 0 .5mm; font-size: 9pt; break-after: avoid; }
.mtoc p strong { color: #58180d; }
.mtoc ol { margin: 0 0 1mm; padding-left: 6mm; font-size: 8.8pt; line-height: 1.25; }
.plate { break-before: page; break-after: page; text-align: center; }
.plate img { max-width: 100%; max-height: 245mm; border: 3px solid #58180d; box-shadow: 0 0 0 1px #c9ad6a; }
.plate .cap { font-family: 'Cinzel', serif; color: #58180d; margin-top: 3mm; font-size: 10pt; }
.book-title { break-before: page; break-after: page; text-align: center; padding-top: 80mm !important; }
.book-title .sym { width: 42mm; margin-bottom: 8mm; }
.book-title div { font-family: 'Cinzel Decorative', serif; font-weight: 900; color: #58180d; font-size: 30pt; }
.book-title .orn { font-size: 18pt; color: #c9ad6a; margin-top: 4mm; font-family: serif; }
.front, .toc, .plate, .book-title, .content, .creature { padding: 14mm 14mm 3mm; box-decoration-break: clone; -webkit-box-decoration-break: clone; }
.content { column-count: 2; column-gap: 8mm; column-fill: auto; }
.content.intro { break-after: page; }
.content.appendix { break-before: page; }
h1.part { column-span: all; break-before: page; font-family: 'Cinzel Decorative', serif; font-weight: 900; color: #58180d; font-size: 21pt;
  text-align: center; margin: 0 0 4mm; padding-bottom: 2mm; border-bottom: 3px double #c9ad6a; }
.content > h1.part:first-child, .appendix h1.part { break-before: auto; }
h1.part + p { column-span: all; text-align: center; font-style: italic; }
h2 { font-family: 'Cinzel', serif; font-weight: 700; color: #58180d; font-size: 14pt; margin: 4mm 0 1.5mm; line-height: 1.15;
  border-bottom: 2px solid #c9ad6a; padding-bottom: .8mm; break-after: avoid; }
h3 { font-family: 'Cinzel', serif; font-weight: 700; color: #58180d; font-size: 11pt; margin: 3mm 0 1mm; break-after: avoid; }
h4 { font-family: 'Cinzel', serif; color: #58180d; font-size: 10pt; margin: 2mm 0 1mm; }
p { margin: 0 0 1.6mm; text-align: justify; hyphens: auto; }
.content h2 + p::first-letter { font-family: 'Cinzel Decorative', serif; float: left; font-size: 30pt; line-height: .85; color: #58180d; padding: 1mm 1.2mm 0 0; }
ul, ol { margin: 0 0 1.6mm; padding-left: 4.5mm; }
li { margin: .4mm 0; }
li::marker { color: #58180d; }
strong { color: #2b1d0e; }
blockquote { background: #e0e5c1; border-top: 3px solid #1d1a14; border-bottom: 3px solid #1d1a14; margin: 2mm 0; padding: 2mm 3mm;
  box-shadow: 0 2px 4px rgba(0,0,0,.25); break-inside: avoid; font-size: 9.4pt; }
blockquote p { margin: 0; }
table { width: 100%; border-collapse: collapse; font-size: 8.6pt; margin: 2mm 0 3mm; break-inside: auto; }
th { font-family: 'Cinzel', serif; font-weight: 700; text-align: left; padding: .8mm 1.2mm; color: #2b1d0e; }
td { padding: .8mm 1.2mm; vertical-align: top; }
tbody tr:nth-child(odd) { background: #e0e5c1; }
/* creature pages */
.creature { break-before: page; }
.creature h2 { font-size: 18pt; margin-top: 0; }
.creature h2 + p { font-size: 9.6pt; margin-bottom: 1mm; text-align: left; }
.creature p:has(> img) { text-align: center; margin: 0; }
.creature img { height: 66mm; }
.creature > blockquote { margin: 1mm 18mm 2.5mm; text-align: center; font-size: 9.6pt; }
.creature > blockquote p + p { margin-top: .8mm; font-size: 8.8pt; }
.cols { column-count: 2; column-gap: 7mm; font-size: 9.2pt; line-height: 1.27; }
.cols h3 { font-size: 10pt; margin: 2mm 0 .6mm; }
.cols > h3:first-child { margin-top: 0; }
.creature.t1 img { height: 50mm; } .creature.t1 .cols { font-size: 8.8pt; line-height: 1.22; } .creature.t1 .stat { font-size: 8.1pt; }
.creature.t2 img { height: 38mm; } .creature.t2 .cols { font-size: 8.4pt; line-height: 1.18; } .creature.t2 .stat { font-size: 7.8pt; break-inside: auto; }
.creature.t3 img { height: 30mm; } .creature.t3 .cols { font-size: 8pt; line-height: 1.14; } .creature.t3 .stat { font-size: 7.4pt; break-inside: auto; } .creature.t3 h2 { font-size: 15pt; }
.stat { background: #fdf1dc; border-top: 4px solid #e69a28; border-bottom: 4px solid #e69a28; box-shadow: 0 0 4px rgba(0,0,0,.35);
  padding: 1.6mm 2.6mm; margin: 2mm 0 2.5mm; font-size: 8.5pt; line-height: 1.22; break-inside: avoid; }
.stat h3 { color: #7a200d; margin: 0 0 1mm !important; padding-bottom: .8mm;
  background: linear-gradient(90deg, #922610, #922610 70%, transparent) bottom/100% 2px no-repeat; }
.stat ul { list-style: none; padding: 0; margin: 0; }
.stat > ul > li { margin: .3mm 0; }
.stat > ul > li > strong:first-child { color: #7a200d; }
.stat ul ul { padding-left: 2.5mm; margin-top: .2mm; }
@font-face { font-family: 'FFSym'; src: url('file:///usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'); unicode-range: U+2190-21FF, U+25A0-25FF, U+2600-26FF; }
`;

const LOGO = f(RES + '/logo-orizzontale-a.svg');
const SYM = f(RES + '/simbolo-a.svg');
const coverHtml = `<section class="cover ${BOOK === 'storia' ? 'map' : ''}"><div class="veil"></div>
 ${BOOK === 'mostri' ? `<img class="art" src="${f(A + '/img/000-copertina.svg')}">` : ''}
 <div class="t"><img class="logo" src="${LOGO}"><div class="band"><div class="booktitle">${BOOKS.title}</div><div class="sub">${BOOKS.subtitle}</div></div></div>
 <div class="b">${COMMON.tagline}<div class="auth">github.com/spyrotsk/The_Flat_Faerun_Project</div></div></section>`;

let body = `<section class="front"><img class="sym" src="${SYM}"><br><h2>${COMMON.disclaimerTitle}</h2>
 <p>${COMMON.disclaimer}</p><p>${COMMON.credits}</p>
 <p class="small">${COMMON.repoLabel}<br><a href="${REPO_URL}" style="color:#58180d;font-weight:600">${REPO_URL}</a></p>
 <p class="small">${COMMON.compat}</p></section>${tocHtml}`;
if (BOOK === 'storia') body += `<section class="plate"><img src="${f(A + '/Map1.jpg')}"><div class="cap">${COMMON.map1}</div></section>
<section class="plate"><img src="${f(A + '/Map2.jpg')}"><div class="cap">${COMMON.map2}</div></section>`;
body += `<section class="book-title"><img class="sym" src="${SYM}"><div>${BOOKS.title}</div><div class="orn">❧ ✦ ☙</div></section>${content}`;

const wrap = b => `<!DOCTYPE html><html lang="${LANG}"><head><meta charset="utf-8"><title>The Flat Faerûn Project</title><style>${css}</style></head><body>${b}</body></html>`;
const hp = path.join(OUT, `${BOOK}_${LANG}.html`), cp = path.join(OUT, `${BOOK}_${LANG}_cover.html`);
fs.writeFileSync(hp, wrap(body)); fs.writeFileSync(cp, wrap(coverHtml));

(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--allow-file-access-from-files', '--no-sandbox'] });
  const page = await browser.newPage();
  await page.goto(f(hp), { waitUntil: 'load', timeout: 300000 });
  await page.evaluate(() => document.fonts.ready);
  await page.emulateMedia({ media: 'print' });
  await page.setViewportSize({ width: 794, height: 1123 });
  const fit = await page.evaluate(async () => {
    const MM = 96 / 25.4, max = 285 * MM, out = [];
    for (const s of document.querySelectorAll('.creature')) {
      for (const k of ['', 't1', 't2', 't3']) {
        s.classList.remove('t1', 't2', 't3'); if (k) s.classList.add(k);
        await new Promise(r => requestAnimationFrame(r));
        // in screen layout the section grows; measure real content bottom
        const cols = s.querySelector('.cols'); const h = s.getBoundingClientRect().height;
        if (h <= max) break;
        if (k === 't3') out.push(s.querySelector('h2').textContent + ' ' + Math.round(h / MM));
      }
    }
    return [document.querySelectorAll('.creature.t1').length, document.querySelectorAll('.creature.t2').length, document.querySelectorAll('.creature.t3').length, out];
  });
  console.log('fit', JSON.stringify(fit));
  const footer = `<div style="-webkit-print-color-adjust:exact;background:#f4ead2;width:100%;height:11mm;margin:0;box-sizing:border-box;font-family:Georgia,serif;font-size:8px;color:#58180d;padding:2mm 14mm 0;display:flex;justify-content:space-between;">
    <span>The Flat Faerûn Project · ${BOOKS.title}</span><span class="pageNumber"></span></div>`;
  const tmp = path.join(OUT, BOOKS.out);
  await page.pdf({ path: tmp, format: 'A4', printBackground: true, preferCSSPageSize: true,
    displayHeaderFooter: true, headerTemplate: '<div></div>', footerTemplate: footer, outline: true, tagged: true, timeout: 600000 });
  const c = await browser.newPage();
  await c.goto(f(cp), { waitUntil: 'load' });
  await c.evaluate(() => document.fonts.ready);
  const coverPdf = await c.pdf({ format: 'A4', printBackground: true, preferCSSPageSize: true });
  await browser.close();
  const main = await PDFDocument.load(fs.readFileSync(tmp));
  const cov = await PDFDocument.load(coverPdf);
  const [p0] = await main.copyPages(cov, [0]);
  main.insertPage(0, p0);
  const t = 'The Flat Faerûn Project · ' + BOOKS.title.replace(/&amp;/g, '&');
  main.setTitle(t); main.setAuthor('The Flat Faerûn Project'); main.setSubject(REPO_URL);
  main.setCreator('The Flat Faerûn Project'); main.setProducer('The Flat Faerûn Project');
  fs.writeFileSync(tmp, await main.save());
  console.log('ok', BOOKS.out, main.getPageCount(), fs.statSync(tmp).size);
})();

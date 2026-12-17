# Manuale dei Mostri / Monster Manual

- `it/Manuale_dei_Mostri.md` e `en/Monster_Manual.md`: 106 creature, una pagina ciascuna.
- `img/`: figure SVG (condivise tra le due lingue), `000-copertina.svg` è la copertina.
- `anteprima-figure.png`: provino di tutte le figure.
- `src/`: sorgenti. La prosa sta in `src/prosa/{it,en}/NNN.md`, le figure in `src/fig/b0*.py`.

Rigenerare (serve Python 3; per i PNG di prova anche `cairosvg` e `Pillow`):

    python3 src/render.py .                 # figure SVG in img/
    python3 src/cover.py img/000-copertina.svg
    python3 src/build.py <clone del repo> . # markdown IT/EN

Le schede di gioco vengono lette dal `Monster_Manual.md` del repository: se cambiano lì, basta rilanciare `build.py`.

## PDF

`python3 src/pdf.py it pdf` e `python3 src/pdf.py en pdf` generano `pdf/Manuale_dei_Mostri_IT.pdf` e `pdf/Monster_Manual_EN.pdf` (A4, Cinzel + EB Garamond in `src/fonts/`, una pagina per mostro, indice con numeri di pagina). Servono pandoc, google-chrome (headless) e pypdf.

## Illustrazioni dipinte (opzionali)

`prompt-immagini.md` / `prompt-immagini.csv` (rigenerabili con `python3 src/prompts.py`) contengono un prompt per mostro e il nome del file. Mettendo le immagini in `img/` con quei nomi (.png/.jpg/.webp) e lanciando `./rigenera_pdf.sh`, i PDF le usano al posto delle figure SVG.

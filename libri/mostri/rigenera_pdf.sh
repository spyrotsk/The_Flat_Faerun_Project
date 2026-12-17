#!/bin/sh
# Rigenera i PDF del manuale. Se in img/ c'e' un'illustrazione NNN-slug.png (o .jpg/.webp)
# viene usata al posto della figura SVG con lo stesso nome.
cd "$(dirname "$0")" || exit 1
n=$(ls img/*.png img/*.jpg img/*.jpeg img/*.webp 2>/dev/null | wc -l)
echo "Illustrazioni trovate: $n su 106"
python3 src/pdf.py it pdf && python3 src/pdf.py en pdf

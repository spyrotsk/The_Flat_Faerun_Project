# provino: python3 sheet.py out.png file1.svg file2.svg ...
import sys, io, cairosvg
from PIL import Image
fs = sys.argv[2:]; n = len(fs); cols = min(n, 4); rows = (n + cols - 1)//cols; S = 280
im = Image.new('RGB', (cols*S, rows*S), 'white')
for i, f in enumerate(fs):
    png = cairosvg.svg2png(url=f, output_width=S); im.paste(Image.open(io.BytesIO(png)), ((i%cols)*S, (i//cols)*S))
im.save(sys.argv[1])

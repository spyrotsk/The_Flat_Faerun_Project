import sys, os, glob, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from frame import *
OUT = sys.argv[1]; only = sys.argv[2:] 
ids = {l.split('\t')[0][:3]: l.split('\t')[0] for l in open(os.path.join(os.path.dirname(__file__), 'ids.txt'))}
FIG = {}
for f in sorted(glob.glob(os.path.join(os.path.dirname(__file__), 'fig', 'b*.py'))):
    spec = importlib.util.spec_from_file_location(os.path.basename(f)[:-3], f); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    FIG.update(m.FIG)
os.makedirs(os.path.join(OUT, 'img'), exist_ok=True)
for k, (kind, body) in sorted(FIG.items()):
    if only and k not in only: continue
    open(os.path.join(OUT, 'img', ids[k] + '.svg'), 'w').write(figure(kind, body, ids[k]))
print(len(FIG), 'figure')

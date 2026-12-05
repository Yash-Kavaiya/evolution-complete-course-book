"""peek.py pdf first last out.png [res] : montage of pages"""
import sys, subprocess, glob, tempfile
from PIL import Image
pdf, a, b, out = sys.argv[1:5]; r = sys.argv[5] if len(sys.argv) > 5 else "45"
d = tempfile.mkdtemp(); subprocess.run(["pdftoppm", "-r", r, "-png", "-f", a, "-l", b, pdf, f"{d}/p"], check=True)
ims = [Image.open(f) for f in sorted(glob.glob(f"{d}/p-*.png"))]
w, h = ims[0].size; cols = min(4, len(ims)); rows = (len(ims)+cols-1)//cols
m = Image.new("RGB", (w*cols, h*rows), "white")
for i, im in enumerate(ims): m.paste(im, ((i % cols)*w, (i//cols)*h))
m.save(out); print(len(ims), m.size)

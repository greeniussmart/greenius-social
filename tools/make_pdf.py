"""Spoji PNG slajdove u PDF karusel za LinkedIn (document post).
python3 tools/make_pdf.py posts/2026-w50/li_karusel.pdf slajd1.png slajd2.png ...
Slajdovi: 1080x1350 (format "ig" iz render.py). 6-10 slajdova, jedna ideja po slajdu,
zadnji slajd = CTA (greenius.hr/kalkulator ili "Pošaljite nam tlocrt")."""
import sys
from PIL import Image
out, files = sys.argv[1], sys.argv[2:]
imgs = [Image.open(f).convert("RGB") for f in files]
imgs[0].save(out, save_all=True, append_images=imgs[1:], resolution=150)
print("ok", out, len(imgs), "stranica")

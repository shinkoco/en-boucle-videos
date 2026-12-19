"""Miniature (couverture) d'un Short EN BOUCLE : le visage d'Anyme + 3 à 6 mots forts.
Usage : python3 tools/make_miniature.py source.mp4 temps crop_x "TEXTE" sortie.jpg [style A|B] [zoom]
A = texte en haut (bandeaux vert acide sur graphite, ferré à gauche) ; B = texte en bas, plus gros, dégradé sombre.
Envoyée à YouTube par Zernio via media_items[].thumbnail (URL raw GitHub).
"""
import os, subprocess, sys, tempfile
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_enboucle as M

src, t, cx, texte, out = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), sys.argv[4], sys.argv[5]
style = sys.argv[6] if len(sys.argv) > 6 else "A"; zoom = float(sys.argv[7]) if len(sys.argv) > 7 else 1.0
tmp = tempfile.mktemp(suffix=".png")
w = f"ih*9/16/{zoom}"; h = f"ih/{zoom}"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t), "-i", src, "-frames:v", "1", "-vf",
                f"crop={w}:{h}:max(0\\,min(iw-{w}\\,iw*{cx}-{w}/2)):(ih-{h})*0.35,scale=1080:1920,eq=contrast=1.08:saturation=1.15", tmp], check=True)
im = Image.open(tmp).convert("RGB")
d = ImageDraw.Draw(im, "RGBA")
if style == "A":
    f = M.font("Unbounded", 104, 900)
    M.band_text(d, M.SAFE_L, M.SAFE_T + 40, texte, f, M.LIME, M.INK, M.SAFE_R - M.SAFE_L, 132)
else:
    for y in range(900, 1920):
        d.line([(0, y), (1080, y)], fill=(17, 19, 24, int(225 * (y - 900) / 1020)))
    f = M.font("Unbounded", 92, 900)
    lines = M.wrap(d, texte.upper(), f, M.SAFE_R - M.SAFE_L - 32)
    M.band_text(d, M.SAFE_L, 1500 - 118 * len(lines), texte, f, M.LIME, M.INK, M.SAFE_R - M.SAFE_L, 118)
im.save(out, quality=92); os.remove(tmp)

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
subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t), "-i", src, "-frames:v", "1", tmp], check=True)
full = Image.open(tmp).convert("RGB"); W0, H0 = full.size
cw, ch = H0 * 9 / 16 / zoom, H0 / zoom
x0 = max(0, min(W0 - cw, W0 * cx - cw / 2))
# le visage d'Anyme doit tomber SOUS le texte (vers 55 % de la hauteur) : on cale la découpe sur le visage détecté
y0 = (H0 - ch) * 0.35
try:
    import cv2, numpy as np
    img = cv2.cvtColor(np.array(full), cv2.COLOR_RGB2BGR)
    det = cv2.FaceDetectorYN.create(os.path.join(M.HERE, "yunet.onnx"), "", (W0, H0), 0.6)
    _, faces = det.detect(img)
    if faces is not None:
        inside = [f for f in faces if x0 <= f[0] + f[2] / 2 <= x0 + cw] or list(faces)
        f = max(inside, key=lambda f: f[2] * f[3]); fy = f[1] + f[3] / 2
        y0 = fy - 0.55 * ch
        if y0 < 0:  # pas assez de marge au-dessus : on zoome pour pouvoir descendre le visage
            ch2 = min(ch, fy / 0.55); cw = ch2 * 9 / 16; x0 = max(0, min(W0 - cw, f[0] + f[2] / 2 - cw / 2)); ch = ch2; y0 = 0
        y0 = max(0, min(H0 - ch, y0))
except Exception as e:
    print("détection visage impossible :", e)
im = full.crop((int(x0), int(y0), int(x0 + cw), int(y0 + ch))).resize((1080, 1920), Image.LANCZOS)
from PIL import ImageEnhance
im = ImageEnhance.Contrast(im).enhance(1.08); im = ImageEnhance.Color(im).enhance(1.15)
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

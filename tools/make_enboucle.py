#!/usr/bin/env python3
"""EN BOUCLE — moteur de montage (template officiel validé le 18/12/2026).

Usage : python3 make_enboucle.py spec.json out.mp4

spec.json :
{
  "src": "clip.mp4",            # source 16:9 (clip ou VOD Twitch)
  "start": 3.5, "end": 30.0,    # extrait (secondes, dans la source)
  "crop_x": 0.66,               # centre horizontal du recadrage 9:16 (0..1 de la largeur)
  "num": 1,                      # numéro de séquence (EN_BOUCLE.EXE · LE MOMENT · 001)
  "rubrique": "LE MOMENT",      # LE MOMENT | ANYME.EXE | LE CHAOS | CONTEXTE PERDU | LA PÉPITE
  "hook": "Il teste le simulateur de règles.",   # accroche EN BOUCLE (factuelle)
  "hook_secs": null,          # auto : 1,5 à 3 s selon la longueur de l'accroche
  "captions": [[4.1, 6.9, "Trois, deux, *un*"], ...],  # temps SOURCE ; *mot* = surligné vert
  "devine": {"at": 8.6, "secs": 3.0, "question": "Il tient combien de temps ?",
             "a": "Il lâche direct", "b": "Il tient jusqu'au bout"},   # optionnel
  "end_secs": 0.8,               # carte de fin courte (rétention)
  "track": true,                # suivi automatique du visage (YuNet)
  "cut_bottom": 0.14            # optionnel : coupe le bas de l'image (texte incrusté par le stream)
}
"""
import json, os, subprocess, sys, tempfile
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1920
LIME, INK, OFF = (181, 255, 66), (17, 19, 24), (233, 233, 233)
SAFE_L, SAFE_R, SAFE_T, SAFE_B = 120, 960, 300, 420
HERE = os.path.dirname(os.path.abspath(__file__))
F = {k: os.path.join(HERE, "fonts", k + ".ttf") for k in ("Unbounded", "InterTight", "JetBrainsMono")}
ARROW = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(name, size, weight):
    f = ImageFont.truetype(F[name], size)
    try:
        f.set_variation_by_axes([weight])
    except Exception:
        pass
    return f


def wrap(d, text, fnt, maxw):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if d.textlength(t.replace("*", ""), font=fnt) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    # pas de ponctuation orpheline (« ?! » seul sur une ligne)
    if len(lines) > 1 and len(lines[-1].replace("*", "")) <= 3:
        last = lines.pop(); lines[-1] += " " + last
    return lines


def canvas():
    return Image.new("RGBA", (W, H), (0, 0, 0, 0))


def bar(d, y, rubrique, num, bg=LIME, fg=INK):
    f = font("JetBrainsMono", 26, 700)
    parts = ["EN_BOUCLE.EXE", f"{rubrique} · {num:03d}", "—  □  ×"]
    x, pad, gap = SAFE_L, 20, 28
    widths = [d.textlength(p, font=f) for p in parts]
    d.rectangle([x, y, x + pad * 2 + sum(widths) + gap * 2, y + 52], fill=bg)
    cx = x + pad
    for i, (p, w) in enumerate(zip(parts, widths)):
        col = fg if i != 1 else tuple(int(fg[k] * 0.65 + bg[k] * 0.35) for k in range(3))
        d.text((cx, y + 12), p, font=f, fill=col)
        cx += w + gap
    return y + 52


def band_text(d, x, y, text, fnt, fg, bg, maxw, lh, padx=16):
    """Texte sur bandeau noir ligne par ligne (signature EN BOUCLE)."""
    for line in wrap(d, text.upper(), fnt, maxw - padx * 2):
        w = d.textlength(line, font=fnt)
        d.rectangle([x, y, x + w + padx * 2, y + lh], fill=bg)
        d.text((x + padx, y + (lh - fnt.size) // 2 - 4), line, font=fnt, fill=fg)
        y += lh
    return y


def signature(d):
    f = font("Unbounded", 32, 900)
    txt = "EN BOUCLE"
    w = d.textlength(txt, font=f)
    y = H - SAFE_B - 70
    d.rectangle([SAFE_L, y, SAFE_L + w + 24 + 50, y + 70], fill=LIME)
    d.text((SAFE_L + 24, y + 14), txt, font=f, fill=INK)
    d.text((SAFE_L + 24 + w + 10, y + 12), "↻", font=ImageFont.truetype(ARROW, 36), fill=INK)


def hook_png(spec, path):
    im = canvas(); d = ImageDraw.Draw(im)
    y = bar(d, SAFE_T, spec.get("rubrique", "LE MOMENT"), spec.get("num", 1))
    size = 76
    while size > 52:
        f = font("Unbounded", size, 900)
        if len(wrap(d, spec["hook"].upper(), f, SAFE_R - SAFE_L - 32)) <= 4:
            break
        size -= 4
    band_text(d, SAFE_L, y + 8, spec["hook"], f, LIME, INK, SAFE_R - SAFE_L, int(size * 1.25))
    signature(d)
    im.save(path)


def base_png(path):
    im = canvas(); signature(ImageDraw.Draw(im)); im.save(path)


def caption_png(text, path):
    im = canvas(); d = ImageDraw.Draw(im)
    f = font("InterTight", 68, 800)
    y = 1180
    for line in wrap(d, text.upper(), f, SAFE_R - SAFE_L):
        x = SAFE_L
        for i, word in enumerate(line.split()):
            hot = word.startswith("*") and word.rstrip("?!.,").endswith("*") or "*" in word
            clean = word.replace("*", "")
            w = d.textlength(clean, font=f)
            if hot:
                d.rectangle([x - 8, y - 2, x + w + 8, y + 84], fill=LIME)
                d.text((x, y), clean, font=f, fill=INK)
            else:
                d.text((x, y), clean, font=f, fill="white", stroke_width=5, stroke_fill=INK)
            x += w + d.textlength(" ", font=f) + (8 if hot else 0)
        y += 92
    im.save(path)


def devine_png(spec, n, path):
    dv = spec["devine"]
    im = Image.new("RGBA", (W, H), (17, 19, 24, 140)); d = ImageDraw.Draw(im)
    y = bar(d, SAFE_T, "DEVINE LA SUITE", spec.get("num", 1))
    y = band_text(d, SAFE_L, y + 8, dv["question"], font("Unbounded", 72, 900), LIME, INK, SAFE_R - SAFE_L, 92)
    y = max(y + 90, 880)
    fa, fl = font("InterTight", 44, 800), font("Unbounded", 32, 900)
    for letter, txt in (("A", dv["a"]), ("B", dv["b"])):
        d.rectangle([SAFE_L, y, SAFE_R, y + 116], fill=INK, outline=LIME, width=4)
        d.rectangle([SAFE_L + 20, y + 22, SAFE_L + 92, y + 94], fill=LIME)
        d.text((SAFE_L + 56, y + 58), letter, font=fl, fill=INK, anchor="mm")
        d.text((SAFE_L + 120, y + 32), txt.upper(), font=fa, fill="white")
        y += 144
    y += 30
    d.text((SAFE_L, y), f"> RÉPONSE DANS {n}…", font=font("JetBrainsMono", 28, 700), fill=LIME)
    y += 50
    total = dv.get("secs", 3.0)
    d.rectangle([SAFE_L, y, SAFE_R, y + 12], fill=(233, 233, 233, 70))
    d.rectangle([SAFE_L, y, SAFE_L + int((SAFE_R - SAFE_L) * (1 - (n - 1) / total)), y + 12], fill=LIME)
    d.text((SAFE_L, y + 36), "Écris A ou B en commentaire.", font=font("InterTight", 32, 800), fill=OFF)
    signature(d)
    im.save(path)


def end_png(spec, path, bg=None):
    """Carte de fin : dernière image du clip, assombrie et teintée graphite, éléments vert acide."""
    if bg and os.path.exists(bg):
        from PIL import ImageFilter, ImageEnhance
        im = Image.open(bg).convert("RGB").resize((W, H)).filter(ImageFilter.GaussianBlur(6))
        im = ImageEnhance.Color(im).enhance(0.35)
        im = Image.blend(im, Image.new("RGB", (W, H), INK), 0.62)
    else:
        im = Image.new("RGB", (W, H), INK)
    d = ImageDraw.Draw(im)
    y = bar(d, SAFE_T, "FIN", spec.get("num", 1))
    f = font("Unbounded", 150, 900)
    d.text((SAFE_L, y + 60), "EN", font=f, fill=LIME)
    d.text((SAFE_L, y + 220), "BOUCLE", font=f, fill=LIME)
    d.text((SAFE_L, y + 390), "↻", font=ImageFont.truetype(ARROW, 150), fill=LIME)
    fs = font("Unbounded", 36, 800)
    d.text((SAFE_L, y + 620), "LE MEILLEUR D'ANYME.", font=fs, fill="white")
    d.text((SAFE_L, y + 670), "ENCORE ET ENCORE.", font=fs, fill="white")
    by = H - SAFE_B - 100
    d.text((SAFE_L, by - 56), "> PROCHAIN MOMENT : TRÈS VITE", font=font("JetBrainsMono", 28, 700), fill=LIME)
    fb = font("Unbounded", 40, 900)
    w = d.textlength("ABONNE-TOI", font=fb)
    d.rectangle([SAFE_L, by, SAFE_L + w + 60, by + 90], fill=LIME)
    d.text((SAFE_L + 30, by + 22), "ABONNE-TOI", font=fb, fill=INK)
    im.save(path)


def run(cmd):
    subprocess.run(cmd, check=True)


def overlay_chain(vin, pngs):
    """pngs = [(path, t0, t1)] ; renvoie (entrées, filtre)."""
    inputs, filt, last = [], [], vin
    for i, (p, t0, t1) in enumerate(pngs):
        inputs += ["-i", p]
        filt.append(f"[{last}][{i + 1}:v]overlay=0:0:enable='between(t,{t0:.2f},{t1:.2f})'[o{i}]")
        last = f"o{i}"
    return inputs, filt, last


def track(src, t0, t1, cx, step=0.25):
    """Suivi du visage (YuNet) : centre horizontal lissé, en fraction de largeur, toutes les `step` s."""
    import cv2, numpy as np
    sw, sh = 640, 360
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t0}", "-t", f"{t1 - t0}", "-i", src,
                          "-vf", f"fps={1 / step},scale={sw}:{sh}", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"],
                         capture_output=True).stdout
    frames = np.frombuffer(raw, np.uint8).reshape(-1, sh, sw, 3)
    det = cv2.FaceDetectorYN.create(os.path.join(HERE, "yunet.onnx"), "", (sw, sh), 0.7)
    xs = []
    for f in frames:
        _, faces = det.detect(f)
        if faces is not None and len(faces):
            x, y, w, h = max(faces, key=lambda r: r[2] * r[3])[:4]
            xs.append((x + w / 2) / sw if w * h > 0.004 * sw * sh else None)
        else:
            xs.append(None)
    # changements de plan de la source (jump cuts) : histogrammes de couleur d'une image à l'autre
    hists = [cv2.normalize(cv2.calcHist([f], [0, 1, 2], None, [8, 8, 8], [0, 256] * 3), None).flatten() for f in frames]
    cuts = [0] + [i for i in range(1, len(hists)) if cv2.compareHist(hists[i - 1], hists[i], cv2.HISTCMP_CORREL) < 0.55] + [len(xs)]
    if not xs:
        return [(0, cx)]
    ZONE, EDGE, HOLD, GLIDE = 0.06, 0.10, max(1, int(0.5 / step)), 0.6
    keys, cur = [], cx
    for sa, sb in zip(cuts, cuts[1:]):
        seg = xs[sa:sb]
        known = [v for v in seg if v is not None]
        if not known:  # pas de visage dans ce plan : on garde le cadrage
            keys.append((sa * step, cur)); continue
        last = known[0]
        for j, v in enumerate(seg):
            seg[j] = last = v if v is not None else last
        med = [float(np.median(seg[max(0, j - 3):j + 4])) for j in range(len(seg))]
        cur = float(np.median(med[:4]))  # nouveau plan : recadrage NET, sans glissement
        keys.append((sa * step, cur))
        t_out, j = 0, 0
        while j < len(med):
            if abs(med[j] - cur) > ZONE:
                t_out += 1
                if t_out >= HOLD or abs(med[j] - cur) > EDGE:
                    tgt = float(np.median(med[j:j + 4]))
                    t0 = max((sa + j - t_out + 1) * step - 0.25, keys[-1][0])  # anticipe : on connaît la suite
                    keys.append((t0, cur))
                    for k in range(1, 9):  # courbe en S : démarrage et arrêt en douceur
                        u = k / 8
                        keys.append((t0 + GLIDE * u, cur + (tgt - cur) * u * u * (3 - 2 * u)))
                    cur, t_out = tgt, 0
                    j = max(j + 1, int((t0 + GLIDE) / step) - sa)
                    continue
            else:
                t_out = 0
            j += 1
        keys.append((sb * step - 0.04, cur))  # tenu jusqu'à la coupe suivante
    keys.sort(key=lambda k: k[0])
    out = [keys[0]]
    for t, v in keys[1:]:
        if t > out[-1][0] + 1e-3:
            out.append((t, v))
    return out


def xexpr(keys):
    """Expression ffmpeg (interpolation linéaire) du centre x au temps t."""
    if len(keys) > 40:  # ffmpeg limite l'imbrication des expressions : on allège les points
        step = -(-len(keys) // 40)
        keys = keys[::step] + ([keys[-1]] if (len(keys) - 1) % step else [])
    e = f"{keys[-1][1]:.4f}"
    for (ta, a), (tb, b) in reversed(list(zip(keys, keys[1:]))):
        e = f"if(lt(t\\,{tb:.2f})\\,{a:.4f}+({b - a:.4f})*(t-{ta:.2f})/{tb - ta:.2f}\\,{e})"
    return e


def piece(src, t0, t1, cx, pngs, out, follow=True, cb=0.0):
    keys = track(src, t0, t1, cx) if follow else [(0, cx)]
    c = xexpr(keys) if follow else f"{cx}"
    k = 1 - cb  # cb = part du bas coupée (sous-titres incrustés du stream)
    crop = f"crop=ih*{k}*9/16:ih*{k}:max(0\\,min(iw-ih*{k}*9/16\\,iw*({c})-ih*{k}*9/32)):0,scale={W}:{H},setsar=1,fps=30"
    inputs, filt, last = overlay_chain("v0", pngs)
    run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t0}", "-t", f"{t1 - t0}", "-i", src, *inputs,
         "-filter_complex", ";".join([f"[0:v]{crop}[v0]"] + filt), "-map", f"[{last}]", "-map", "0:a",
         "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-c:a", "aac", "-ar", "48000", "-ac", "2", out])
    return keys


def still(img, secs, pngs, out):
    inputs, filt, last = overlay_chain("b", pngs)
    run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-t", f"{secs}", "-i", img, *inputs,
         "-f", "lavfi", "-t", f"{secs}", "-i", "anullsrc=r=48000:cl=stereo",
         "-filter_complex", ";".join([f"[0:v]scale={W}:{H},setsar=1,fps=30[b]"] + filt),
         "-map", f"[{last}]", "-map", f"{len(pngs) + 1}:a", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
         "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest", out])


def syserr_png(text, path):
    """Fenêtre SYSTEM ERROR : barre verte EN_BOUCLE.EXE + corps graphite, texte original court."""
    im = canvas(); d = ImageDraw.Draw(im)
    x0, x1, y = SAFE_L, SAFE_R - 60, 760
    fm, ft = font("JetBrainsMono", 26, 700), font("Unbounded", 46, 900)
    lines = wrap(d, text.upper(), ft, x1 - x0 - 64)
    h = 52 + 30 + 40 + len(lines) * 62 + 34
    d.rectangle([x0 + 10, y + 10, x1 + 10, y + h + 10], fill=(17, 19, 24, 150))  # ombre portée
    d.rectangle([x0, y, x1, y + h], fill=INK, outline=LIME, width=4)
    d.rectangle([x0, y, x1, y + 52], fill=LIME)
    d.text((x0 + 20, y + 12), "EN_BOUCLE.EXE", font=fm, fill=INK)
    d.text((x1 - 20, y + 12), "—  □  ×", font=fm, fill=INK, anchor="ra")
    d.text((x0 + 32, y + 52 + 30), "⚠ ERREUR SYSTÈME", font=font("JetBrainsMono", 28, 700), fill=LIME)
    yy = y + 52 + 30 + 52
    for ln in lines:
        d.text((x0 + 32, yy), ln, font=ft, fill="white"); yy += 62
    im.save(path)


STICKERS = ["choque", "mort_de_rire", "ko", "suspect", "enerve", "en_larmes", "malaise", "404"]


def sticker_pngs(name, tmp, tag, cx=None, cy=None, size=400):
    """Sticker (famille B) : 4 images pour l'apparition « pop » (0,2 s) + l'image finale.
    Placé à droite, sous le visage, dans la zone de sécurité, sans toucher aux sous-titres."""
    src = Image.open(os.path.join(HERE, "stickers", name + ".png")).convert("RGBA")
    cx = SAFE_R - 200 if cx is None else cx  # centre du sticker (par défaut : à droite, sous le visage)
    cy = 900 if cy is None else cy
    out = []
    for i, k in enumerate((0.45, 0.8, 1.12, 1.0)):
        im = canvas(); w = int(size * k)
        im.alpha_composite(src.resize((w, w)), (cx - w // 2, cy - w // 2))
        path = os.path.join(tmp, f"{tag}_{i}.png"); im.save(path); out.append(path)
    return out


def rawframe(src, t, cx, cb, out):
    k = 1 - cb
    run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t}", "-i", src, "-frames:v", "1", "-vf",
         f"crop=ih*{k}*9/16:ih*{k}:max(0\\,min(iw-ih*{k}*9/16\\,iw*{cx}-ih*{k}*9/32)):0,scale={W}:{H}", out])


def freeze_clip(img, secs, pngs, out, zoom=1.06):
    """Arrêt sur image : noir et blanc + léger zoom, overlays (signature, sous-titre, SYSTEM ERROR)."""
    zw, zh = int(W * zoom) // 2 * 2, int(H * zoom) // 2 * 2
    inputs, filt, last = overlay_chain("b", pngs)
    run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-t", f"{secs}", "-i", img, *inputs,
         "-f", "lavfi", "-t", f"{secs}", "-i", "anullsrc=r=48000:cl=stereo",
         "-filter_complex", ";".join([f"[0:v]hue=s=0,eq=contrast=1.15,scale={zw}:{zh},crop={W}:{H},setsar=1,fps=30[b]"] + filt),
         "-map", f"[{last}]", "-map", f"{len(pngs) + 1}:a", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
         "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest", out])


def main(spec_path, out):
    spec = json.load(open(spec_path))
    tmp = tempfile.mkdtemp()
    P = lambda n: os.path.join(tmp, n)
    s, e, cx = spec["start"], spec["end"], spec.get("crop_x", 0.5)
    follow, cb = spec.get("track", True), spec.get("cut_bottom", 0.0)
    hook_png(spec, P("hook.png")); base_png(P("base.png"))
    caps = []
    for i, (a, b, txt) in enumerate(spec.get("captions", [])):
        caption_png(txt, P(f"c{i}.png")); caps.append((P(f"c{i}.png"), a, b))
    hs = spec.get("hook_secs") or max(1.5, min(3.0, 0.5 + len(spec["hook"]) * 0.045))
    # Effets : 2 au maximum par clip (RUNBOOK). freeze = arrêt sur image ; system_error = fenêtre EXE.
    fx = spec.get("effects", [])[:2]
    errs = []
    for i, f in enumerate(fx):
        if f["type"] == "system_error":
            syserr_png(f["text"], P(f"err{i}.png"))
            read = min(4.5, max(3.0, 1.5 + 0.4 * len(f["text"].split())))  # lecture : 3 s mini, ~0,4 s/mot, 4,5 s maxi
            errs.append({"at": f["at"], "frames": [(P(f"err{i}.png"), 0.0, f.get("secs") or read)]})
        elif f["type"] == "sticker":  # choisi par Claude selon la réaction réelle (image + son), jamais sur un simple mot
            assert f["name"] in STICKERS, f["name"]
            fr = sticker_pngs(f["name"], tmp, f"st{i}")
            d = f.get("secs", 1.6)
            errs.append({"at": f["at"], "frames": [(p, j * 0.05, 0.05) for j, p in enumerate(fr[:3])] + [(fr[3], 0.15, d - 0.15)]})
    kinds = [f["type"] for f in fx]
    if "sticker" in kinds and "system_error" in kinds:
        raise SystemExit("sticker et SYSTEM ERROR occupent la même zone : choisir l'un ou l'autre")
    if kinds.count("sticker") > 1:
        raise SystemExit("1 sticker maximum par clip")
    st_at = [round(f["at"], 2) for f in fx if f["type"] == "sticker"]  # gel un peu plus long quand le sticker y apparaît
    stops = [("freeze", f["at"], f.get("secs") or (0.6 if round(f["at"], 2) in st_at else 0.4)) for f in fx if f["type"] == "freeze"]
    if spec.get("devine"):
        stops.append(("devine", spec["devine"]["at"], spec["devine"].get("secs", 3.0)))
    stops.sort(key=lambda x: x[1])
    frz = {round(t, 2): d for k, t, d in stops if k == "freeze"}

    def local(t0, t1):  # overlays d'un morceau [t0,t1] de la source, en temps locaux
        L = [(P("hook.png"), 0, hs)] if t0 == s else []
        L.append((P("base.png"), hs if t0 == s else 0, t1 - t0))
        for p, a, b in caps:
            if b > t0 and a < t1:
                L.append((p, max(0, a - t0), min(t1, b) - t0))
        for ef in errs:  # SYSTEM ERROR / sticker : s'il démarre sur un arrêt sur image, il commence PENDANT le gel
            sh = frz.get(round(ef["at"], 2), 0)
            for p, off, dur in ef["frames"]:
                a, b = max(off, sh), off + dur  # temps de l'effet après le gel
                if b <= a:
                    continue
                sa, sb = ef["at"] + a - sh, ef["at"] + b - sh  # en temps source
                if sb > t0 and sa < t1:
                    L.append((p, max(0, sa - t0), min(t1, sb) - t0))
        return L

    parts, t0 = [], s
    for i, (kind, t, d) in enumerate(stops + [("end", e, 0)]):
        keys = piece(spec["src"], t0, t, cx, local(t0, t), P(f"p{i}.mp4"), follow, cb); parts.append(P(f"p{i}.mp4"))
        if kind == "freeze":
            x_at = keys[-1][1] if keys else cx
            rawframe(spec["src"], t, x_at, cb, P(f"raw{i}.png"))
            pngs = [(P("base.png"), 0, d)] + [(p, 0, d) for p, a, b in caps if a <= t < b] + [(p, off, min(off + dur, d)) for ef in errs if abs(ef["at"] - t) < 0.05 for p, off, dur in ef["frames"] if off < d]
            freeze_clip(P(f"raw{i}.png"), d, pngs, P(f"f{i}.mp4")); parts.append(P(f"f{i}.mp4"))
        elif kind == "devine":
            run(["ffmpeg", "-v", "error", "-y", "-sseof", "-0.05", "-i", P(f"p{i}.mp4"), "-frames:v", "1", "-update", "1", P(f"dvf{i}.png")])
            n = int(round(d)); pngs = []
            for k in range(n):
                devine_png(spec, n - k, P(f"d{i}_{k}.png")); pngs.append((P(f"d{i}_{k}.png"), k, k + 1))
            still(P(f"dvf{i}.png"), n, pngs, P(f"dv{i}.mp4")); parts.append(P(f"dv{i}.mp4"))
        t0 = t
        last_keys = keys
    rawframe(spec["src"], max(s, e - 0.1), last_keys[-1][1] if last_keys else cx, cb, P("last.png"))
    end_png(spec, P("end.png"), P("last.png"))
    still(P("end.png"), spec.get("end_secs", 2.0), [], P("end.mp4")); parts.append(P("end.mp4"))
    n = len(parts)
    ins = sum([["-i", p] for p in parts], [])
    run(["ffmpeg", "-v", "error", "-y", *ins, "-filter_complex",
         "".join(f"[{i}:v][{i}:a]" for i in range(n)) + f"concat=n={n}:v=1:a=1[v][a]",
         "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
         "-pix_fmt", "yuv420p", "-c:a", "aac", "-movflags", "+faststart", out])


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])

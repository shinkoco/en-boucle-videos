"""EN BOUCLE RACONTÉ — prototype (19/12/2026) : voix off éditoriale + extraits d'Anyme en illustration.

Fiche JSON :
{
  "src": "stream.mp4", "crop_x": 0.4, "cut_bottom": 0.0, "track": true,
  "num": 2, "rubrique": "RACONTÉ", "hook": "Il lance son live sans le vouloir.",
  "title": "LIVE LANCÉ PAR ACCIDENT",            # bandeau discret, tout le long (pas de logo)
  "timeline": [                                  # morceaux de la source, dans l'ordre ; "crop_x"/"track" possibles par morceau (plusieurs personnes : cadrer sur Anyme)
    {"clip": [0, 8], "speed": 1.0, "duck": 0.15, "vo": "vo/A1.wav", "vo_at": 0.3, "vocap": "texte"},
    {"clip": [8, 23.4]}                          # sans vo : son d'Anyme plein, sous-titres de sa parole
  ],
  "speech": [[8.1, 10.2, "Non mais les gars, c'est pas *prévu*"]],   # en temps source
  "end_vo": "vo/A2.wav", "end_vocap": "texte", "end_secs": 2.5
}
COMPILATION / RÉCAP (02/01/2027) : chaque morceau peut avoir sa propre source et ses propres sous-titres :
  {"clip": [12, 20], "src": "autre.mp4", "speech": [[12.5, 14, "texte"]], "label": "N°3"}
  "src" absent = source principale ; "speech" du morceau en temps de SA source (sinon "speech" global si même source) ;
  "label" = petite étiquette vert acide sous le bandeau-titre pendant tout le morceau (ex. « N°2 », « MARDI »).
Pas de badge EN BOUCLE pendant le clip : la signature n'apparaît que sur la carte de fin.
"""
import json, os, subprocess, sys, tempfile
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_enboucle as M

W, H, INK, LIME = M.W, M.H, M.INK, M.LIME


def dur(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p],
                                capture_output=True, text=True).stdout)


def hook_png(spec, path):
    im = M.canvas(); d = ImageDraw.Draw(im)
    y = M.bar(d, M.SAFE_T, spec.get("rubrique", "RACONTÉ"), spec.get("num", 1))
    size = 76
    while size > 52:
        f = M.font("Unbounded", size, 900)
        if len(M.wrap(d, spec["hook"].upper(), f, M.SAFE_R - M.SAFE_L - 32)) <= 4:
            break
        size -= 4
    M.band_text(d, M.SAFE_L, y + 8, spec["hook"], f, LIME, INK, M.SAFE_R - M.SAFE_L, int(size * 1.25))
    im.save(path)


def title_png(spec, path):
    im = M.canvas(); d = ImageDraw.Draw(im)
    M.band_text(d, M.SAFE_L, M.SAFE_T, spec["title"], M.font("Unbounded", 34, 900), LIME, INK, M.SAFE_R - M.SAFE_L, 52)
    im.save(path)


def end_card(spec, path, bg, with_vo):
    """Carte de fin : seul endroit où la signature EN BOUCLE apparaît. Avec voix off, on retire les lignes
    secondaires pour laisser la chute respirer (sous-titre posé sous la flèche)."""
    M.end_png(spec, path, bg)
    if not with_vo:
        return
    from PIL import ImageFilter, ImageEnhance
    im = Image.open(bg).convert("RGB").resize((W, H)).filter(ImageFilter.GaussianBlur(6))
    im = ImageEnhance.Color(im).enhance(0.35); im = Image.blend(im, Image.new("RGB", (W, H), INK), 0.62)
    d = ImageDraw.Draw(im)
    y = M.bar(d, M.SAFE_T, "FIN", spec.get("num", 1))
    f = M.font("Unbounded", 150, 900)
    d.text((M.SAFE_L, y + 60), "EN", font=f, fill=LIME); d.text((M.SAFE_L, y + 220), "BOUCLE", font=f, fill=LIME)
    from PIL import ImageFont
    d.text((M.SAFE_L, y + 390), "↻", font=ImageFont.truetype(M.ARROW, 150), fill=LIME)
    by = H - M.SAFE_B - 100; fb = M.font("Unbounded", 40, 900); w = d.textlength("ABONNE-TOI", font=fb)
    d.rectangle([M.SAFE_L, by, M.SAFE_L + w + 60, by + 90], fill=LIME); d.text((M.SAFE_L + 30, by + 22), "ABONNE-TOI", font=fb, fill=INK)
    im.save(path)


def vocap_png(text, path, y=1180):
    """Sous-titre de la voix off : bandeaux graphite, texte blanc (la parole d'Anyme garde le style habituel)."""
    im = M.canvas(); d = ImageDraw.Draw(im)
    f = M.font("InterTight", 60, 800)
    M.band_text(d, M.SAFE_L, y, text.replace("*", ""), f, (255, 255, 255), INK, M.SAFE_R - M.SAFE_L, 80, padx=18)
    im.save(path)


def sticker_spot(frame_png):
    """Place le sticker là où il ne touche ni le visage (menton compris), ni le titre, ni les sous-titres."""
    import cv2
    img = cv2.imread(frame_png); h, w = img.shape[:2]
    det = cv2.FaceDetectorYN.create(os.path.join(M.HERE, "yunet.onnx"), "", (w, h), 0.6)
    _, faces = det.detect(img)
    boxes = [] if faces is None else [(f[0] - 40, f[1] - 40, f[0] + f[2] + 40, f[1] + f[3] * 1.45 + 40) for f in faces]
    size = 340; r = size // 2 + 10
    for cx, cy in [(M.SAFE_R - 170, 760), (M.SAFE_L + 170, 760), (M.SAFE_R - 170, 970), (M.SAFE_L + 170, 970), (M.SAFE_R - 170, 560), (M.SAFE_L + 170, 560)]:
        if all(cx + r < x0 or cx - r > x1 or cy + r < y0 or cy - r > y1 for x0, y0, x1, y1 in boxes):
            return cx, cy, size
    return M.SAFE_R - 150, 970, 280


def split_vocap(text, total):
    """Découpe le texte de la voix off en phrases réparties au prorata de leur longueur."""
    import re
    parts = [p.strip() for p in re.split(r"(?<=[.!?…:])\s+", text) if p.strip()]
    n = sum(len(p) for p in parts); t, out = 0.0, []
    for p in parts:
        d = total * len(p) / n; out.append((p, t, t + d)); t += d
    return out


def main(spec_path, out):
    spec = json.load(open(spec_path)); base = os.path.dirname(os.path.abspath(spec_path))
    A = lambda p: p if os.path.isabs(p) else os.path.join(base, p)
    tmp = tempfile.mkdtemp(); P = lambda n: os.path.join(tmp, n)
    src, cx, cb, follow = A(spec["src"]), spec.get("crop_x", 0.5), spec.get("cut_bottom", 0.0), spec.get("track", True)
    hook_png(spec, P("hook.png")); title_png(spec, P("title.png"))
    hs = spec.get("hook_secs", 3.0)
    caps = []
    for i, (a, b, txt) in enumerate(spec.get("speech", [])):
        M.caption_png(txt, P(f"c{i}.png")); caps.append((P(f"c{i}.png"), a, b))
    caps_main = caps
    parts, elapsed, last_keys = [], 0.0, [(0, cx)]
    main_src = src
    for i, seg in enumerate(spec["timeline"]):
        a, b = seg["clip"]; sp = seg.get("speed", 1.0); vo = seg.get("vo")
        src = A(seg["src"]) if seg.get("src") else main_src
        if "speech" in seg:
            caps = []
            for k, (ca, cbb, txt) in enumerate(seg["speech"]):
                M.caption_png(txt, P(f"c{i}_{k}.png")); caps.append((P(f"c{i}_{k}.png"), ca, cbb))
        elif src != main_src:
            caps = []
        else:
            caps = caps_main
        L = []
        if seg.get("label"):
            im = M.canvas(); d = ImageDraw.Draw(im)
            M.band_text(d, M.SAFE_L, M.SAFE_T + 70, seg["label"], M.font("Unbounded", 44, 900), INK, LIME, M.SAFE_R - M.SAFE_L, 64)
            im.save(P(f"lab{i}.png")); L.append((P(f"lab{i}.png"), 0, b - a))
        if elapsed < hs:  # accroche au tout début, puis bandeau-titre discret
            L.append((P("hook.png"), 0, min(b - a, (hs - elapsed) * sp)))
            L.append((P("title.png"), min(b - a, (hs - elapsed) * sp), b - a))
        else:
            L.append((P("title.png"), 0, b - a))
        if vo:
            vd = dur(A(vo)); at = seg.get("vo_at", 0.2)
            for k, (txt, t0, t1) in enumerate(split_vocap(seg.get("vocap", ""), vd)):
                vocap_png(txt, P(f"v{i}_{k}.png")); L.append((P(f"v{i}_{k}.png"), (at + t0) * sp, (at + t1) * sp))
            w0, w1 = at * sp, (at + vd) * sp  # parole d'Anyme sous-titrée avant/après la voix off
            for p, ca, cbb in caps:
                for x0, x1 in ((max(0, ca - a), min(w0, cbb - a)), (max(w1, ca - a), min(b, cbb) - a)):
                    if x1 - x0 > 0.25:
                        L.append((p, x0, x1))
        else:
            for p, ca, cbb in caps:
                if cbb > a and ca < b:
                    L.append((p, max(0, ca - a), min(b, cbb) - a))
        st = spec.get("sticker")
        if st and a <= st["at"] < b:
            kk = M.track(src, a, b, cx) if follow else [(0, cx)]
            xa = min(kk, key=lambda q: abs(q[0] - (st["at"] - a)))[1]
            M.rawframe(src, st["at"] + 0.3, xa, cb, P("stf.png"))
            scx, scy, ssz = sticker_spot(P("stf.png"))
            fr = M.sticker_pngs(st["name"], tmp, "st", scx, scy, ssz); o = st["at"] - a; dd = st.get("secs", 1.6)
            L += [(p, o + j * 0.05, o + j * 0.05 + 0.05) for j, p in enumerate(fr[:3])] + [(fr[3], o + 0.15, min(b - a, o + dd))]
        last_keys = M.piece(src, a, b, seg.get("crop_x", cx), L, P(f"raw{i}.mp4"), seg.get("track", follow), cb)
        # vitesse + mixage : son d'Anyme baissé sous la voix off
        duck = seg.get("duck", 0.15 if vo else 1.0)
        fa = f"[0:a]volume={duck}" + (f",atempo={sp}" if sp != 1.0 else "") + "[a0]"
        fv = f"[0:v]setpts=PTS/{sp}[v]" if sp != 1.0 else "[0:v]null[v]"
        ins = ["-i", P(f"raw{i}.mp4")]
        if vo:
            ms = int(seg.get("vo_at", 0.2) * 1000)
            ins += ["-i", A(vo)]
            fa += f";[1:a]aresample=48000,aformat=channel_layouts=stereo,adelay={ms}|{ms},volume=1.5[vo];[a0][vo]amix=inputs=2:duration=first:normalize=0[a]"
        else:
            fa = fa.replace("[a0]", "[a]")
        M.run(["ffmpeg", "-v", "error", "-y", *ins, "-filter_complex", fv + ";" + fa, "-map", "[v]", "-map", "[a]",
               "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-c:a", "aac", "-ar", "48000", "-ac", "2", P(f"p{i}.mp4")])
        parts.append(P(f"p{i}.mp4")); elapsed += (b - a) / sp
    # carte de fin (seul endroit où la signature EN BOUCLE apparaît), avec la conclusion de la voix off
    a, b = spec["timeline"][-1]["clip"]
    M.rawframe(src, b - 0.1, last_keys[-1][1], cb, P("last.png"))
    ev = spec.get("end_vo"); es = spec.get("end_secs", 2.5)
    end_card(spec, P("end.png"), P("last.png"), bool(ev))
    pngs = []
    if ev:
        vd = dur(A(ev)); es = max(es, vd + 0.9)
        for k, (txt, t0, t1) in enumerate(split_vocap(spec.get("end_vocap", ""), vd)):
            vocap_png(txt, P(f"e{k}.png"), y=980); pngs.append((P(f"e{k}.png"), 0.2 + t0, 0.2 + t1))
    M.still(P("end.png"), es, pngs, P("end0.mp4"))
    if ev:
        M.run(["ffmpeg", "-v", "error", "-y", "-i", P("end0.mp4"), "-i", A(ev), "-filter_complex",
               "[1:a]aresample=48000,aformat=channel_layouts=stereo,adelay=200|200,volume=1.5[vo];[0:a][vo]amix=inputs=2:duration=first:normalize=0[a]",
               "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", P("end.mp4")])
    else:
        os.rename(P("end0.mp4"), P("end.mp4"))
    parts.append(P("end.mp4")); total = elapsed + es
    n = len(parts); ins = sum([["-i", p] for p in parts], [])
    # barre de progression vert acide en haut (habillage dynamique, pas un logo)
    M.run(["ffmpeg", "-v", "error", "-y", *ins, "-f", "lavfi", "-i", f"color=c=0xB5FF42:s={W}x10:r=30",
           "-filter_complex", "".join(f"[{i}:v][{i}:a]" for i in range(n)) + f"concat=n={n}:v=1:a=1[cv][a];"
           f"[cv][{n}:v]overlay=x='-W+W*t/{total:.2f}':y=0:shortest=1[v]",
           "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
           "-pix_fmt", "yuv420p", "-c:a", "aac", "-movflags", "+faststart", out])


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])

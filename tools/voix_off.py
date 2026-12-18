"""Voix off EN BOUCLE : voix québécoise de référence (clonée, timbre identique sur tous les clips).

Usage : /tmp/qw/bin/python tools/voix_off.py DOSSIER "cle=Texte de la phrase" ["cle2=..."]
- Applique tools/voix/prononciation.json (mot entier, insensible à la casse) au texte LU, jamais aux sous-titres.
- Écrit DOSSIER/cle.wav.
Installation (une fois par session) : python3 -m venv /tmp/qw && /tmp/qw/bin/pip install -q qwen-tts
Le modèle Qwen/Qwen3-TTS-12Hz-1.7B-Base (~4 Go) se télécharge au premier appel.
"""
import json, os, re, sys, time
import numpy as np, soundfile as sf, torch
from qwen_tts import Qwen3TTSModel

HERE = os.path.dirname(os.path.abspath(__file__))
REF = os.path.join(HERE, "voix", "ref_enboucle.wav")
REF_TEXT = "Anyme est en plein tournage. Il n'a pas prévu de streamer. Et pourtant... son live vient de se lancer."
DICO = {k.lower(): v for k, v in json.load(open(os.path.join(HERE, "voix", "prononciation.json"))).items() if not k.startswith("_")}


def lu(texte):
    for mot in sorted(DICO, key=len, reverse=True):
        texte = re.sub(rf"(?<![\w']){re.escape(mot)}(?![\w])", DICO[mot], texte, flags=re.IGNORECASE)
    return texte


if __name__ == "__main__":
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    m = Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-Base", device_map="cpu", dtype=torch.bfloat16, low_cpu_mem_usage=True)
    for arg in sys.argv[2:]:
        k, t = arg.split("=", 1); torch.manual_seed(7); s = time.time()
        w, sr = m.generate_voice_clone(text=lu(t), language="French", ref_audio=REF, ref_text=REF_TEXT)
        sf.write(os.path.join(out, k + ".wav"), np.asarray(w[0], dtype=np.float32).squeeze(), sr)
        print(k, "|", lu(t), "|", round(time.time() - s), "s", flush=True)

"""Veille EN BOUCLE : quels moments d'Anyme les chaînes de clips publient en ce moment (REPÉRAGE uniquement).

Usage : python3 tools/veille.py [nb_par_chaine=25] > veille.json
On NE télécharge JAMAIS les montages de ces chaînes : on s'en sert pour savoir QUELS moments marchent,
puis on retrouve l'ORIGINAL (clip Twitch d'Anyme, VOD Twitch, ou vidéo YouTube d'Anyme) et on fait notre propre version racontée.
"""
import json, subprocess, sys

CHAINES = {
    "023 TEAM": "https://www.youtube.com/@023team/shorts",
    "Anyme_CLIP023": "https://www.youtube.com/@Anyme023_Clips/shorts",
    "La_Twitcherie_FR": "https://www.youtube.com/@La_Twitcherie_FR/shorts",
    "Anyme TV (shorts officiels)": "https://www.youtube.com/@AnymeTV/shorts",
}


def liste(url, n):
    r = subprocess.run(["yt-dlp", "--flat-playlist", "--playlist-end", str(n), "--print",
                        "%(id)s\t%(title)s\t%(view_count)s", url], capture_output=True, text=True, timeout=180)
    out = []
    for ligne in r.stdout.splitlines():
        i, t, v = (ligne.split("\t") + ["", "", ""])[:3]
        if t and not t.startswith("ssstik"):
            out.append({"id": i, "titre": t, "vues": int(v) if v.isdigit() else None, "url": f"https://www.youtube.com/shorts/{i}"})
    return out


if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 25
    res = {nom: liste(url, n) for nom, url in CHAINES.items()}
    json.dump(res, sys.stdout, ensure_ascii=False, indent=1)

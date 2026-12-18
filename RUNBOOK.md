# EN BOUCLE — runbook

Chaîne de clips consacrée à **Anyme023** (Twitch / YouTube). Média indépendant, non affilié à Anyme.
Signature : **« EN BOUCLE ↻ — Le meilleur d'Anyme. Encore et encore. »**
Ce dépôt est SÉPARÉ de TELLR : ne jamais toucher au dépôt, aux tâches ni aux comptes de TELLR, Tamko, Partners in Vice, Kess Quiz, TRAME.

## Décisions de Mathieu (18/12/2026 — font foi)
- Une seule personne : Anyme023. Pas de partenariat demandé : on assume le risque, retrait immédiat si Anyme ou son équipe le demande.
- But : aller vite. **5 clips par jour**, TikTok + YouTube Shorts, publication 100 % automatique (jamais de brouillon).
- « Repost amélioré » : chaque clip apporte une vraie valeur ajoutée (accroche, mise en scène, effets narratifs, Devine la suite, plus tard voix off). Jamais d'astuce anti-détection (miroir, vitesse, son pitché).
- Sources : Twitch en principal (clips + VOD, 100 % cloud : `tools/twitch_anyme.py`, `tools/twitch_dl.py`). YouTube (Anyme TV) en complément via le Mac de Mathieu, lancé à la main par lui le soir (à brancher plus tard).
- Voix off survoltée : dernière grande évolution (pas avant validation des effets).

## Charte (template officiel validé le 18/12)
- Canvas de référence : https://claude.ai/artifact/RkdVeniTQHouiH7Rm3opp6
- Couleurs : vert acide #B5FF42, graphite #111318, blanc cassé #E9E9E9, violet #6657FF (rare).
- Polices : Unbounded 900 (accroches, logo), Inter Tight 800 (sous-titres), JetBrains Mono 700 (barres EXE). Tout ferré à gauche, jamais centré.
- Accroche : barre `EN_BOUCLE.EXE · RUBRIQUE · NNN` + phrase en Unbounded vert sur bandeau noir. 1,5 à 3 s selon la longueur.
- Sous-titres : capitales blanches contour graphite ; UN mot surligné vert par bloc = le mot qui porte l'émotion, la surprise ou la punchline (choisi par Claude, jamais au hasard).
- Signature permanente « EN BOUCLE ↻ » dans un pavé vert.
- Carte de fin : dernière image du clip floutée/assombrie + EN BOUCLE ↻ vert, 2 s.
- Avatar = version A (fond noir, EN BOUCLE ↻ empilé).
- Zones de sécurité TikTok : haut 300 px, côtés 120 px, bas 420 px (1080×1920).

## Deux formats
- **LE MOMENT** (par défaut) : accroche → extrait → sous-titres → chute → carte de fin.
- **DEVINE LA SUITE** (format signature, CONDITIONNEL) : seulement si le passage a une vraie anticipation. Question courte, deux réponses réellement plausibles, 3 s, révélation immédiate.
- Rubriques : LE MOMENT, ANYME.EXE, LE CHAOS, CONTEXTE PERDU, LA PÉPITE. Numéro de séquence incrémenté (published.json).

## Effets (règles)
- Maximum 2 effets par vidéo. Aucun effet décoratif sans raison narrative. Jamais sur le visage ni sur les sous-titres.
- Freeze frame : 0,4 s, noir et blanc + léger zoom, au pic de la réaction (pic de volume du son près de la phrase).
- SYSTEM ERROR : texte original, court, drôle, contextuel (ex. « DOULEUR.EXE a cessé de fonctionner »). Reste à l'écran 3 s mini, ~0,4 s par mot, 4,5 s MAXI (doit ponctuer, pas interrompre).
- Flash couleur : 1 maximum, < 150 ms, jamais répété (pas de stroboscope).
- Stickers (bibliothèque officielle, famille B, `tools/stickers/`) : choque, mort_de_rire, ko, suspect, enerve, en_larmes, malaise, 404. 1 maximum par clip, compté dans les 2 effets, jamais avec SYSTEM ERROR (même zone). Choisi selon la réaction RÉELLE (regarder les images et écouter), jamais sur un simple mot de la transcription. Apparition « pop » 0,2 s, ~1,6 s à l'écran.
- Arrêt sur image + effet : le sticker ou SYSTEM ERROR démarre PENDANT le gel (même `at`), puis reste quand le mouvement reprend. Gel 0,6 s avec un sticker, 0,4 s avec SYSTEM ERROR.
- ALTERNANCE (décidée le 18/12) — le contenu décide d'abord :
  - SYSTEM ERROR = quand « ça bugue » : raisonnement improbable, logique perdue, échec absurde, Anyme qui plante (texte drôle et original).
  - Sticker = émotion pure et lisible : rire, choc, colère, larmes, malaise, K.O.
  - Aucun effet = quand le moment se suffit (la réaction parle seule).
  - Équilibre sur les 5 clips du jour : environ 2 SYSTEM ERROR, 2 stickers, 1 sans effet. Jamais le même type d'effet 2 clips de suite, jamais le même sticker 2 fois le même jour.
  - Noter l'effet utilisé dans published.json (`effet`: system_error | sticker:<nom> | aucun) pour l'analyse des 2 semaines.
- Chaos Meter : reporté. Plus tard : format LE CHAOS uniquement, ≤ 25 % des publications.
- Test 2 semaines : styles alternés sur des clips DIFFÉRENTS (jamais 2 versions du même extrait). Comparer les médianes (rétention 3 s, durée moyenne, complétion, relectures, commentaires/vues) dans le HUB.

## Fabrication d'un clip
1. `pip install --break-system-packages -q faster-whisper pillow opencv-python-headless` ; ffmpeg requis.
2. Trouver : `python3 tools/twitch_anyme.py clips LAST_DAY` (puis LAST_WEEK). Télécharger : `python3 tools/twitch_dl.py nom=<slug>`.
3. Transcrire : `python3 tools/transcribe_words.py nom.mp4`. Garder uniquement les moments compréhensibles sans contexte.
4. Écrire la fiche (voir docstring de `tools/make_enboucle.py`, exemple `clips/tests/test5_regles.json`). `cut_bottom` si le stream incruste du texte en bas.
5. Rendu : `python3 tools/make_enboucle.py fiche.json out.mp4` (~1 min). Vérifier 4 images (début, effet, devine, fin).
6. Exclure : nudité (y compris dans les jeux), contenu sexuel, haine, harcèlement, mineurs, drames privés.

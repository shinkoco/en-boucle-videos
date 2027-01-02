# EN BOUCLE — runbook

Chaîne de clips consacrée à **Anyme023** (Twitch / YouTube). Média indépendant, non affilié à Anyme.
Signature : **« EN BOUCLE ↻ — Le meilleur d'Anyme. Encore et encore. »**
Ce dépôt est SÉPARÉ de TELLR : ne jamais toucher au dépôt, aux tâches ni aux comptes de TELLR, Tamko, Partners in Vice, Kess Quiz, TRAME.

## Décisions de Mathieu (18/12/2026 — font foi)
- (ANCIEN, REMPLACÉ le 22/12 par « TOUT EN AUTOMATIQUE » en bas du fichier) TIKTOK = BROUILLONS UNIQUEMENT (Mathieu, 18/12, fait foi, remplace « publication 100 % automatique » pour TikTok) : compte neuf à chauffer, chaque vidéo est envoyée en BROUILLON (tiktokSettings.draft = true, publishNow) et c'est Mathieu qui la publie à la main dans l'appli. JAMAIS de publication directe ni programmée sur TikTok. YouTube reste en publication automatique.
- Une seule personne : Anyme023. Pas de partenariat demandé : on assume le risque, retrait immédiat si Anyme ou son équipe le demande.
- But : aller vite. **5 clips par jour**, TikTok + YouTube Shorts, publication 100 % automatique (jamais de brouillon).
- « Repost amélioré » : chaque clip apporte une vraie valeur ajoutée (accroche, mise en scène, effets narratifs, Devine la suite, plus tard voix off). Jamais d'astuce anti-détection (miroir, vitesse, son pitché).
- Sources YouTube : circuit du Mac décrit dans sources/README.md (todo.txt écrit par la tâche, Mathieu lance REPLIK-sources.command le soir, sources dans la Release « sources »). Max 3 nouvelles entrées par jour dans todo.txt, vidéos d'Anyme (Anyme TV, etc.) de moins de 25 min ou passages précis.
- Sources : Twitch en principal (clips + VOD, 100 % cloud : `tools/twitch_anyme.py`, `tools/twitch_dl.py`). YouTube (Anyme TV) en complément via le Mac de Mathieu, lancé à la main par lui le soir (à brancher plus tard).
- Voix off survoltée : dernière grande évolution (pas avant validation des effets).

## RÈGLE N°1 — Mathieu, 19/12/2026 (NON NÉGOCIABLE, prime sur tout le reste)
Le 19/12, les 5 clips étaient du gameplay GTA et des captures d'écran où on ne voyait pas Anyme : tous supprimés. PLUS JAMAIS ÇA.
- ON VOIT ANYME : son visage bien visible sur au moins 80 % du clip ET sur la première image (miniature). Interdit : gameplay seul (GTA ou autre jeu), captures d'écran, écran de chat, clip sans sa tête. Un passage de jeu n'est accepté que si sa facecam est grande et que c'est SA réaction qui fait le clip.
- SOURCES, dans cet ordre (Mathieu, 20/12 : YOUTUBE = SOURCE PRINCIPALE, au moins 4 clips sur 5 dès que la Release a assez d'extraits ; Twitch seulement en complément, la qualité y est souvent moins bonne) : 1) les vidéos YouTube d'Anyme (Anyme TV, vlogs, IRL, sorties, avec Léa et ses potes), récupérées via le script du Mac (Release « sources ») ; 2) Twitch, UNIQUEMENT des moments drôles où on voit sa tête (facecam ou IRL).
- DRÔLE OU RIEN : fou rire, chute, moment absurde, réaction forte. Vérifier qu'il se passe vraiment quelque chose dans les 3 premières secondes. Un moment « moyen » est rejeté.
- Modèle à suivre : 023 TEAM (son visage en gros plan, moments IRL, accroche courte au-dessus de sa tête).
- 5 CLIPS PAR JOUR OBLIGATOIRES (Mathieu, 20/12 ; nombre réglable : NB_CLIPS ci-dessous). On ne s'arrête jamais à 1 ou 2 : on CLASSE tous les candidats où l'on voit Anyme et on prend les 5 meilleurs. S'il en manque, on élargit (plus d'extraits de la Release, Twitch LAST_MONTH, autres passages des mêmes vidéos) avant de baisser le nombre. Moins de 5 seulement si les sources sont réellement vides, et le récap l'explique.
- NB_CLIPS = 5
- Jamais deux fois le même moment (vérifier published.json ET les prototypes de clips/tests/).
- YouTube (19/12) : chaîne PRINCIPALE @Anyme0233 + Anyme TV. Priorité aux NOUVEAUTÉS (une vidéo sortie la veille passe en premier), puis aux ANCIENS CARTONS (≥ 500 k vues sur la chaîne principale). On prend leurs MEILLEURS MOMENTS comme les clippeurs : mode « top » du script du Mac (courbe « Les plus revus »), voir sources/README.md.
- VEILLE (19/12) : `python3 tools/veille.py > /tmp/veille.json` liste les derniers Shorts de 023 TEAM, Anyme_CLIP023, La_Twitcherie_FR et des Shorts d'Anyme TV. Sert UNIQUEMENT au REPÉRAGE (quels moments marchent en ce moment, souvent repris par plusieurs chaînes = moment fort). On ne télécharge JAMAIS leurs montages : on retrouve l'ORIGINAL (vidéo YouTube d'Anyme → ligne `top` dans todo.txt avec plus de moments ; clip Twitch d'Anyme ; VOD Twitch) et on fait NOTRE version racontée. Si un moment est déjà partout, notre récit doit apporter un angle en plus.
- Vidéos sur un clash ou un drama entre créateurs (ex. Byilhan) : uniquement les moments drôles, la voix off ne prend jamais parti et ne se moque de personne.

## FORMAT RACONTÉ — fait foi depuis le 18/12 au soir (remplace tout ce qui suit en cas de conflit)
Pourquoi : le 1er clip TikTok (ancien format, extrait habillé) a été classé « contenu non original » et retiré du Pour toi. EN BOUCLE devient un média qui RACONTE et COMMENTE les moments d'Anyme ; l'extrait sert d'illustration. Prototype validé : `clips/tests/raconte_exemple.json` (A5).
- Structure : accroche courte (≤ 3 s) → voix off qui pose le contexte sur le début de l'extrait (son d'Anyme baissé) → Anyme seul, son plein, sous-titré → 1 commentaire éditorial ponctuel au milieu (souvent sur un ralenti 0,6) → chute mémorable dite sur la carte de fin. 25 à 45 s.
- Voix off : la voix québécoise de référence (`tools/voix/ref_enboucle.wav`), TOUJOURS clonée avec `tools/voix_off.py` (jamais une autre voix, jamais VoiceDesign). Phrases courtes, rythmées, naturelles, pas de ton pub.
- Prononciation : dictionnaire `tools/voix/prononciation.json` appliqué automatiquement (streamer = « strimé », subs = « seubs »…). Écrire les scripts en orthographe normale. Mathieu ajoute les mots au fil de l'eau ; si une prononciation douteuse apparaît (nom propre, anglicisme), la signaler dans le récap avec la graphie proposée, sans modifier le dictionnaire.
- VÉRITÉ : la voix off ne dit QUE ce qu'on voit ou entend dans l'extrait (ou ce qui est sûr et vérifiable). Jamais d'information inventée pour enrichir le récit. Ton complice, jamais moqueur envers Anyme ou ses invités.
- Pas de remplissage : la qualité du récit passe avant la quantité de voix off. Si un clip n'a besoin que d'une intro et d'une chute, on ne met pas de commentaire au milieu.
- La chute : une phrase courte, drôle, qui correspond à ce qu'on voit (ex. « Moralité : même quand il ne stream pas… il stream. »).
- MINIATURE (style A validé le 19/12) : `python3 tools/make_miniature.py source.mp4 <temps> <crop_x> "3 à 6 MOTS" clips/AAAA-MM-JJ/miniature_NNN.jpg A <zoom 1.1-1.2>` : le visage d'Anyme au pic de sa réaction (bouche ouverte, mains sur la tête, fou rire), net, centré ; texte en haut en bandeaux vert acide, qui intrigue sans donner la chute. Envoyée au Short YouTube via media_items[].thumbnail (URL raw GitHub). Vérifier l'image avant envoi (visage dégagé, pas flou).
- Déclaration YouTube « contenu synthétique » = OUI (voix off générée par IA), décision du 18/12.
- Sous-titres : voix off en bandeaux graphite / texte blanc ; parole d'Anyme au style habituel (1 mot vert). AUCUN passage parlé sans sous-titre.
- Pas de badge EN BOUCLE pendant le clip : bandeau-titre discret en haut (sans logo) + barre de progression lime ; la signature EN BOUCLE n'apparaît QUE sur la carte de fin.
- Effets : 1 MAXIMUM par clip, seulement s'il renforce une vraie réaction. Sticker placé automatiquement hors du visage et des sous-titres (`sticker` dans la fiche). SYSTEM ERROR = occasionnel (≈ 1 clip sur 5, quand « ça bugue »). Beaucoup de clips sans effet : la voix fait le travail.
- Choix des moments : RÉCENTS (moins de 7 jours de préférence) et peu repris ; jamais les grands classiques déjà repostés partout. Le moment doit avoir besoin d'être raconté (contexte, situation, chute).
- Fabrication : script (2 à 3 phrases de voix off + chute) → `/tmp/qw/bin/python tools/voix_off.py vo "v1=…" "v2=…" "fin=…"` → fiche (docstring de `tools/make_raconte.py`) → `python3 tools/make_raconte.py fiche.json out.mp4` → vérifier 5 images (accroche, voix off, sticker éventuel, commentaire, fin) + durée des voix (chaque voix doit tenir dans son morceau : vo_at + durée ≤ (fin − début) / speed).
- Installation voix (une fois par run) : `python3 -m venv /tmp/qw && /tmp/qw/bin/pip install -q qwen-tts` (le modèle ~4 Go se télécharge au premier appel, ~30 s par phrase sur CPU).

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

## YOUTUBE PROGRAMMÉ (Mathieu, 20/12 13:50 — remplace la règle « YouTube en privé » du 19/12)
- YouTube : chaque Short est PROGRAMMÉ (scheduled_for) au créneau conseillé, visibilité public, avec miniature. TikTok reste en brouillon.

## (ANCIEN, remplacé) YOUTUBE AUSSI EN « BROUILLON » (19/12 au soir)
- Chaîne trop neuve : TOUT arrive en brouillon, YouTube compris. Chaque Short est envoyé tout de suite en PRIVÉ (publish_now + platformSpecificData.visibility = "private"), avec titre, description, tags, miniature et réglages complets. JAMAIS public, jamais programmé. Mathieu le passe lui-même en public au créneau conseillé.
- Le récap donne pour chaque clip : le créneau conseillé, le lien YouTube Studio de la vidéo privée et la légende TikTok.

## Plateformes (décision du 19/12)
- On reste sur TikTok et YouTube uniquement. Quand la monétisation sera atteinte : passage à des vidéos d'1 minute ou plus (TikTok Creator Rewards) et ouverture d'une Page Facebook (mêmes vidéos). Pas de X ni d'Instagram pour l'instant.

## Comptes (créés le 18/12, connectés à Zernio)
- Zernio : TikTok enboucle023 = `6b2559b1c2b14f710117cc47` ; YouTube enboucle023 = `6b2559c278b0ac9ac0b6c0ce`. NE JAMAIS publier sur les comptes Zernio de TELLR ni Partners in Vice.
- Test du 18/12 : clip 001 publié en direct sur TikTok par erreur (non distribué, compte neuf) ; Mathieu le supprime à la main (l'API ne permet pas de supprimer sur TikTok) et il a été renvoyé en brouillon. YouTube publié le 18/12 à 17:35.
- TikTok : posts_create_post avec publishNow et tiktokSettings {draft:TRUE (brouillon envoyé dans l'appli TikTok de Mathieu), privacyLevel PUBLIC_TO_EVERYONE, allowComment/Duet/Stitch true, contentPreviewConfirmed true, expressConsentGiven true}. YouTube : platformSpecificData {title ≤ 95 car., visibility public, categoryId "24", madeForKids false, containsSyntheticMedia false, firstComment, defaultLanguage "fr", defaultAudioLanguage "fr"} + tags SEO (≤ 15). Vidéo = URL raw GitHub (attendre le code 200).
- TikTok @enboucle023 (secours @enboucle_023) — nom affiché « EN BOUCLE | Le meilleur d'Anyme ».
- Bio TikTok (160 caractères max) : « Le meilleur d'Anyme023, remonté et raconté ↻ Accroches, sous-titres, arrêts sur image, Devine la suite. Média indépendant, non officiel. »
- YouTube « EN BOUCLE », @enboucle023. Description : « Bienvenue sur EN BOUCLE ↻ — Les moments les plus marquants d'Anyme023, racontés autrement. Chaque clip est sélectionné puis remonté par nos soins : accroche et mise en contexte originales, sous-titres et mise en scène EN BOUCLE, arrêts sur image, réactions et « Devine la suite », un rythme pensé pour raconter le moment. Réactions, séquences cultes, moments absurdes, discussions et extraits mémorables : on sélectionne les passages qui méritent de tourner en boucle. Un média indépendant consacré aux moments de live d'Anyme023. Cette chaîne n'est pas officielle et n'est pas affiliée à Anyme023. EN BOUCLE — Le meilleur d'Anyme. Encore et encore. »
- Avatar = version verte (graphite sur #B5FF42), bannière YouTube = B « Bandeau ». Jamais le portrait d'Anyme dans l'habillage du compte.

## Légendes et hashtags (modèles validés le 18/12 — font foi)
- Ton : chaque texte donne envie de voir le moment SANS raconter la chute. Jamais de phrase générique (« Vous n'êtes pas prêts »), jamais d'intention ou de fait inventé. 0 ou 1 emoji, seulement s'il apporte quelque chose (😭 gênant/drôle, 💀 absurde).
- Légende TikTok (BROUILLON) :
  [1 phrase courte qui présente le moment, avec un angle]
  (ligne vide) Le meilleur d'Anyme. Encore et encore. ↻
  (ligne vide) 5 hashtags de la LISTE DE HASHTAGS (en bas du fichier).
  PAS de « média indépendant, non officiel » dans les légendes (c'est dans la bio).
- Hashtags TikTok (LISTE DE MATHIEU, 23/12, remplace toutes les anciennes listes) : voir « LISTE DE HASHTAGS » en bas du fichier. 5 hashtags par légende, en rotation.
- Hashtags YouTube : 3 seulement, pris dans la LISTE DE HASHTAGS en bas du fichier (#anyme023 + 1 de plateforme + 1 d'humour ou de streams).
- Tags YouTube : 10 à 15. Socle : anyme, anyme023, anyme twitch, clip anyme, clip anyme023, streamer anyme, live anyme, twitch français, streamer français, clips twitch ; + sujet exact, personnes présentes, contexte. Pas de bourrage (le titre compte bien plus).
- Mots-clés de la chaîne YouTube (réglés à la main par Mathieu dans Studio) : « Anyme, Anyme023, Anyme Twitch, streamer Anyme, live Anyme, clips Anyme, clip Anyme023, best of Anyme, extraits Anyme, moments Anyme, moments cultes Anyme, réactions Anyme, Twitch français, Twitch FR, streamer français, streamers français, clips Twitch, extraits Twitch, moments Twitch, meilleurs moments Twitch, live français, clips de live, réactions en live, humour Twitch, moments drôles Twitch, débat Twitch, discussion Twitch, réaction streamer, culture Twitch, actualité streamers, EN BOUCLE FR ».
- Horaires (décision du 19/12, test 14 jours à partir du 20/12, sans changer le format en même temps) : 07:30, 10:00, 12:30, 16:30, 18:45 (Paris) — corrigés le 19/12 : rien après 19 h, comme les plages les plus fréquentes de 023 TEAM (7 h, 9 h, 11 h, 13 h, 17 h, 19 h). Hypothèse de test, pas une conclusion. Mêmes créneaux visés sur TikTok (Mathieu publie les brouillons) et YouTube (programmés). Créneau déjà passé au moment du run = programmé le lendemain. Bilan après 14 jours : vues à 24 h et 48 h, durée moyenne, complétion, abonnés gagnés par vidéo.
- YouTube Short :
  - Titre : « Anyme » au début, naturel, descriptif, sans surenchère (95 car. max, pas besoin de les remplir).
  - Description : 1 phrase sur le moment / ligne vide / « Le meilleur d'Anyme. Encore et encore. ↻ » / ligne vide / 3 hashtags (voir LISTE DE HASHTAGS). La mention non officielle reste dans la description de la chaîne, pas dans chaque vidéo.
  - Mots-clés : ~10 adaptés au clip (anyme, anyme023, anyme twitch, clip anyme, best of anyme, twitch français, streamer français, [sujet], [invité éventuel]).
  - Premier commentaire : SEULEMENT si une vraie question suscite des réponses (« À sa place, tu aurais réagi comment ? », « Vous êtes d'accord avec lui ? », Devine la suite : « A ou B ? Tu as trois secondes pour choisir. »).
- Analyse 2 semaines : vues issues de la recherche, termes de recherche, rétention, interactions.

## Voix off
Voir FORMAT RACONTÉ en haut (voix québécoise clonée, dictionnaire de prononciation). L'ancien projet de « deuxième personnage survolté » est abandonné.


## PAS DE LIENS DANS LES DESCRIPTIONS (Mathieu, 20/12 19:22)
Aucun lien cliquable (http, https, www, twitch.tv/…, youtu.be/…) dans les descriptions YouTube, les légendes TikTok ni la description de la chaîne. Pas de « 🎥 Extrait de la vidéo d'Anyme : <lien> » ni de « Ses lives : … ». Vérifier avant l'envoi : aucune chaîne « http » ni « .tv/ » ni « .com » dans les textes. Les liens ne vont que dans le récap à Mathieu.


## PLUS DE MENTION « IA » (ANCIEN, REMPLACÉ le 23/12 par « MENTION IA : OUI » en bas du fichier) (Mathieu, 20/12 22:51, dès le 21/12)
On ne coche plus « contenu généré par IA » : TikTok tiktok_settings.videoMadeWithAi = false ; YouTube containsSyntheticMedia = false. Valable pour tous les envois à partir du 21/12.

## PLUS DE MINIATURE YOUTUBE (ANCIEN, REMPLACÉ le 25/12 par « MINIATURE = CAPTURE DU CLIP » en bas) (Mathieu, 21/12 08:32)
On ne génère plus de miniature : pas d'appel à tools/make_miniature.py, pas de champ thumbnail dans media_items YouTube (YouTube choisit l'image lui-même). Cette règle remplace la section « miniature style A ». Les outils et les anciennes miniatures restent dans le dépôt, sans usage.


## TOUT EN AUTOMATIQUE, YOUTUBE ET TIKTOK (Mathieu, 22/12 13:05, dès le 23/12) — FAIT FOI
- Plus de brouillon TikTok : la tâche PROGRAMME les 5 clips sur TikTok @enboucle023 ET sur YouTube, aux mêmes créneaux (07:30, 10:00, 12:30, 16:30, 18:45 Paris), sans intervention de Mathieu.
- TikTok : posts_create_post avec scheduled_for + timezone Europe/Paris et tiktok_settings {draft:false, privacyLevel:"PUBLIC_TO_EVERYONE", allowComment:true, allowDuet:true, allowStitch:true, contentPreviewConfirmed:true, expressConsentGiven:true, videoMadeWithAi:false}. Jamais publish_now. Vérifier statut « scheduled » et draft false. Même vidéo, même créneau que le Short YouTube (TikTok à l'heure pile ou +5 min).
- Autres règles inchangées : aucun lien dans les textes, pas de mention IA, pas de miniature. Si TikTok refuse une programmation, réessayer une fois, puis le noter dans le récap (pas de brouillon de secours).


## LISTE DE HASHTAGS (Mathieu, 23/12 — FAIT FOI, supprime les anciennes listes : #twitchfr #humourtwitch #momentdrole #clipsdetwitch #reaction #debat #insolite #gtarp #vlog, etc.)
Seuls ces hashtags sont autorisés, en minuscules, jamais d'autres :
- ANYME : #anyme023 #anyme #anymecore #anymeedit #anymesvideos
- TWITCH : #twitch #twitchclips #twitchstream #twitchgaming #twitchlive
- YOUTUBE : #youtube #youtubevideo #youtubegaming #youtubevideos #youtubeclips
- STREAMS : #streams #streaming #streamers #streamclips
- HUMOUR : #humour #humours #fun #drole #drole_videos #drolehumour
Rotation (pour ne jamais publier deux jours de suite le même jeu de hashtags) :
- TikTok, 5 hashtags : #anyme023 + #anyme toujours ; 1 autre ANYME en rotation (#anymecore, #anymeedit, #anymesvideos) ; 1 de la famille de la plateforme d'origine du moment (TWITCH si extrait de live Twitch, YOUTUBE si extrait d'un vlog YouTube) ; 1 d'HUMOUR ou de STREAMS en alternance. #twitchgaming et #youtubegaming seulement si le moment est vraiment dans un jeu.
- YouTube, 3 hashtags : #anyme023 + 1 de la famille de la plateforme d'origine + 1 d'HUMOUR ou de STREAMS.
- Tenir un compteur de rotation dans published.json (champ hashtags de chaque clip) et prendre à chaque clip les hashtags les moins utilisés récemment.

## MENTION « IA » : OUI (Mathieu, 23/12 23:04 — FAIT FOI, remplace « PLUS DE MENTION IA », dès le 24/12)
On repasse à la mention « contenu généré par IA » sur TOUS les envois : TikTok tiktok_settings.videoMadeWithAi = TRUE ; YouTube containsSyntheticMedia = TRUE (et posts_update_post_metadata contains_synthetic_media true si besoin). Partout où ce fichier dit « videoMadeWithAi false », « containsSyntheticMedia false » ou « pas de mention IA », c'est désormais true / mention IA oui.

## CADRAGE PLUS FLUIDE (Mathieu, 24/12 : « le suivi des visages fait mal à la tête, la caméra bouge par à-coups »)
tools/make_enboucle.py track() refait : plan fixe tant qu'Anyme reste au centre ; s'il s'en écarte, glissement doux en courbe en S (0,6 s) qui démarre juste AVANT son déplacement ; recadrage net (sans glissement) à chaque changement de plan de la source ; médiane glissante contre les sauts du détecteur. Ne pas revenir à l'ancien suivi image par image.

## 8 MOMENTS PAR GROSSE VIDÉO (Mathieu, 25/12 00:46 — FAIT FOI)
Pour inonder les réseaux plus longtemps : dans sources/todo.txt, « top | 8 » pour toute NOUVELLE vidéo d'Anyme et pour toute vidéo ≥ 1 million de vues ; « top | 5 » pour les autres. Une vidéo n'est déclarée épuisée (done.txt) qu'après avoir tiré les 8 moments (ou tous les bons). Plusieurs clips d'une même vidéo sont normaux, mais pas deux le même jour.

## MINIATURE = CAPTURE DU CLIP (Mathieu, 25/12 00:48 — FAIT FOI, remplace « PLUS DE MINIATURE »)
On ne CRÉE plus de miniature (jamais make_miniature.py), mais on donne à YouTube une CAPTURE nette du clip pendant l'accroche (gros texte vert + titre visibles, visage d'Anyme) :
python3 tools/thumb_frame.py clips/AAAA-MM-JJ/enboucle_NNN.mp4 clips/AAAA-MM-JJ/enboucle_NNN.jpg
Contrôle visuel (texte lisible, Anyme net), commit + push, attendre 200 sur l'URL raw, puis YouTube media_items = [{"type":"video","url":<mp4 raw>,"thumbnail":<jpg raw>}]. Si YouTube refuse la miniature, publier quand même sans, et le noter dans le récap.

## ACCROCHES ET TITRES PLUS PUNCHY (Mathieu, 25/12 22:12 — FAIT FOI)
Accroche à l'écran (hook, 3 premières secondes) : 2 à 6 mots, qui créent une TENSION ou une QUESTION, jamais une description plate. Elle donne envie de voir la chute sans la révéler, et ne ment jamais.
- Leviers : contraste (« Il fait 1m60. Il jure 1m80. »), défi ou pari (« Il n'a jamais pêché. Pari tenu ? »), chiffre ou détail fou (« 3 heures pour un dessert »), réaction (« Il ne s'y attendait PAS »), question directe au spectateur (« Tu aurais osé ? »).
- À bannir : les phrases d'état neutres (« On attend le nectar. », « Il est au resto. »), les accroches qui racontent tout, les mots creux (« incroyable », « dingue ») sans détail concret.
- Exemples : « On attend le nectar. » → « 45 min pour UN verre » (si c'est ce qu'on voit) ; « Il n'avait jamais pêché. » → « 1re pêche. 1er poisson ? » ; « Elle est trempée, l'attraction. » → « Il savait. Il y est allé. ».
Titre YouTube : 40 à 70 caractères, « Anyme » au début, puis le contraste ou l'enjeu, pas un résumé (« Anyme jure qu'il fait 1m80… la toise répond », pas « Anyme et son pote se chamaillent sur leur taille »). Majuscule sur UN mot fort maximum, pas de clickbait mensonger.
Avant d'envoyer : relis chaque accroche et chaque titre et demande-toi « est-ce que je swipe ? ». Si oui, réécris.

## MORALITÉS DE FIN PLUS PUNCHY (Mathieu, 25/12 22:13 — FAIT FOI)
La moralité (end_vocap / voix de fin) est la CHUTE : courte, drôle, qui claque et donne envie de revoir ou de commenter.
- 4 à 10 mots après « Moralité : ». Un seul rythme : tournure, puis coup final. Le dernier mot est le plus fort.
- Leviers : renversement (ce qu'il dit ≠ ce qu'on voit), exagération assumée, phrase proverbe détournée, pique tendre à Anyme, constat absurde.
- À bannir : redire ce qu'on vient de voir (« dans ce vestiaire, il y a des chaussettes… et une pomme de terre »), les « … mais » mous, les phrases longues.
- Exemples (25/12) : « au menu, il n'y avait rien… à part des bouteilles » → « Moralité : ici, le menu se boit. » ; « la plongée ne le stresse pas… à l'entendre » → « Moralité : zéro stress. Zéro. Promis. » ; « le setup est là… quelque part sous les boules » → « Moralité : son clavier a besoin d'un sauveteur. » ; « il chante mal… mais le refrain est en vietnamien » → « Moralité : faux en deux langues, c'est du talent. »
- Toujours vrai par rapport à ce qu'on voit, jamais méchant ni vulgaire, jamais sur le physique d'une autre personne. Lis-la à voix haute : si elle ne fait pas sourire, réécris.

## EXTRAITS ARCHIVÉS (26/12 — FAIT FOI)
sources/archive.txt liste les extraits de la Release jugés inutilisables (un nom par ligne, sans .mp4). Ils restent dans la Release (la session n'a pas le droit de les supprimer) mais la tâche ne doit JAMAIS les télécharger ni les considérer : candidats = <id>_topN.mp4 de la Release, MOINS ceux de published.json, MOINS ceux de sources/archive.txt, MOINS ceux qui commencent par archive_. Tout nouvel extrait inutilisable : ajoute son nom à archive.txt.

## DURÉE ET COUPE (Mathieu, 26/12 13:01 — FAIT FOI)
Constat : clip « cache-cache » (040) = 14 s, coupé alors qu'Anyme parlait encore, alors que l'extrait source faisait 90 s.
- DURÉE MINIMUM 30 s (cible 35-45 s, max 58 s). Un clip de moins de 30 s n'est PAS publié : on prolonge avec la suite de la scène dans l'extrait (90 s disponibles), ou on prend un autre candidat.
- JAMAIS couper pendant qu'Anyme parle : la dernière coupe tombe à la FIN d'une phrase (vérifie dans la transcription mot à mot : fin du dernier mot + 0,3 s), idéalement juste après sa réaction ou la chute de la scène.
- Raconte la scène jusqu'au bout (mise en place → action → réaction/chute). On coupe seulement l'inutile (silences, passages incompréhensibles), pas la suite.
- Contrôle avant envoi : ffprobe ≥ 30 s, et la transcription des 2 dernières secondes ne se termine pas au milieu d'une phrase.

## MOITIÉ YOUTUBE / MOITIÉ TWITCH (Mathieu, 26/12 13:03 — FAIT FOI, remplace « Twitch en dernier recours »)
Sur 5 clips par jour : alternance 3 YouTube + 2 Twitch un jour, 2 YouTube + 3 Twitch le lendemain (regarde la veille dans published.json).
Twitch (aucun passage par le Mac) :
1. Repérage : python3 tools/twitch_anyme.py clips LAST_WEEK (puis LAST_MONTH) → clips les plus vus, avec VOD et seconde (« vod_id@offset »). Un clip très vu = un moment que les viewers ont aimé.
2. SCÈNE ENTIÈRE : ne pas monter le clip Twitch seul (10-30 s, souvent coupé). Télécharger le passage de la VOD autour : yt-dlp --download-sections "*<offset-45>-<offset+60>" -o /tmp/tw/<vod>_<offset>.mp4 https://www.twitch.tv/videos/<vod_id> (fonctionne depuis le cloud). Si la VOD n'existe plus, prendre le clip lui-même (yt-dlp https://clips.twitch.tv/<slug>) seulement s'il fait ≥ 25 s et contient la chute.
3. RÈGLE N°1 inchangée : on voit Anyme (facecam plein cadre, IRL, discussion, réaction). Gameplay avec petite webcam : non, sauf si la webcam peut être recadrée en plein écran et reste nette.
4. Mêmes règles de montage : 30-58 s, scène entière jusqu'à la chute, jamais de coupe en pleine phrase.
5. published.json : "source": "twitch", "twitch_vod", "offset", "twitch_clip" (slug). Jamais deux fois le même moment (même VOD à ± 60 s).
S'il n'y a pas assez de bons moments Twitch, compléter avec YouTube (et inversement) : 5 clips toujours.

## PLUS DE MATIÈRE : LES LIVES TWITCH EN PRIORITÉ (Mathieu, 31/12 10:27 — FAIT FOI)
Constat : les grosses chaînes de clips postent des dizaines de vidéos par jour parce qu'elles puisent dans les LIVES (Anyme : ~10 lives de 5 à 8 h en décembre = 50+ h de matière). Nous ne regardions que ses vidéos YouTube (rares) et les 5 clips Twitch les plus vus.
1. REPÉRAGE VIRAL : python3 tools/twitch_anyme.py clips LAST_WEEK ET clips LAST_MONTH (jusqu'à 50 clips chacun) + python3 tools/twitch_anyme.py vods 10. Regroupe les clips par VOD et par moment (offsets à ± 90 s) : un moment clippé par PLUSIEURS viewers = moment viral, priorité n°1 ; puis les clips aux vues les plus hautes. Examine au moins 15 moments Twitch différents avant de conclure qu'il n'y en a pas.
2. SCÈNE ENTIÈRE : passage de VOD autour du moment (règle MOITIÉ YOUTUBE / MOITIÉ TWITCH).
3. RÈGLE N°1 ASSOUPLIE POUR TWITCH (Mathieu, 31/12) : un passage de jeu est accepté SI la webcam d'Anyme peut être recadrée en plein écran 9:16 et reste nette (source ≥ 1080p, webcam ≥ environ 1/4 de la largeur de l'image), avec sa vraie réaction ; on montre sa tête, le jeu peut apparaître en petit ou pas du tout. Webcam minuscule ou floue après zoom : toujours non. Écran de chat, sponsor, nudité, vulgarité lourde : toujours non.
4. Twitch peut fournir PLUS de la moitié des clips si YouTube manque (et inversement) : 5 clips visés.
5. 4 CLIPS ACCEPTÉS les jours de vraie pénurie (Mathieu, 31/12) : mieux vaut 4 bons clips qu'un 5e moyen, à condition d'avoir réellement examiné au moins 15 moments Twitch + toute la Release. Le récap dit combien de moments ont été examinés et pourquoi le 5e manque.
6. Sources YouTube du Mac : la tâche ajoute jusqu'à 8 lignes par jour dans sources/todo.txt (au lieu de 4).


## RÉCAP COURT (Mathieu, 02/01/2027 — FAIT FOI, remplace le détail de l'étape 6 du récap)
Le récap final est COURT : X/5 clips programmés ; pour chaque clip une ligne (créneau, durée, source, titre, lien YouTube s'il existe) ; une phrase sur la raison si moins de 5. Rien d'autre : pas de détail des moments examinés ni des écartés, pas de check-list, pas de détail technique. Mentionner seulement un vrai problème qui demande une action de Mathieu.

## 2 NOUVEAUX FORMATS (Mathieu, 02/01/2027 — FAIT FOI) : COMPILATION THÉMATIQUE + RÉCAP DE LA SEMAINE
But : avoir assez de matière sans baisser la qualité. RÈGLE N°1 inchangée (on voit Anyme sur chaque moment).
Outil : tools/make_raconte.py accepte désormais, par morceau de timeline, "src" (autre vidéo), "speech" (sous-titres de ce morceau, en temps de sa source) et "label" (étiquette « N°3 », « MARDI »…).

### A. COMPILATION THÉMATIQUE — 1 par jour (remplace 1 des 5 clips classiques, créneau 16:30)
- 4 ou 5 mini-moments de 7 à 12 s chacun, tous sur UN thème précis et drôle : « Anyme face à la peur », « Anyme et la mauvaise foi », « Anyme perd ses nerfs », « Anyme en cuisine », « Les réactions d'Anyme aux cadeaux »… Format « TOP » : du N°4/N°3 au N°1 (le plus fort en dernier), label par morceau.
- Matière : les moments trop courts pour un clip seul, les passages secondaires des extraits YouTube et des VOD Twitch, et AUSSI des moments déjà publiés (le format est différent ; jamais plus de 2 moments déjà publiés par compilation).
- Voix off : 1 phrase d'intro (le thème), rien entre les moments (juste le label), moralité punchy à la fin. Chaque moment garde sa chute et ses sous-titres.
- Durée 45 à 58 s. Accroche = le thème en tension (« Il ne perd JAMAIS… presque »). Titre : « Anyme : top 4 de ses pires mauvaises fois ».
- published.json : "format": "compilation", "moments": [{source, id ou vod, début, fin}], pour ne jamais refaire la même compilation ; un thème ne revient pas avant 14 jours.

### B. RÉCAP DE LA SEMAINE — le DIMANCHE (en plus de la compilation, remplace 1 autre clip classique, créneau 18:45)
- Les 5 meilleurs moments des 7 derniers jours (les clips EN BOUCLE qui ont le plus de vues cette semaine, via Zernio / analytics si disponible, sinon ceux choisis comme les plus forts), 8 à 11 s chacun, label par jour (« LUNDI », « MERCREDI »…) ou par rang.
- Accroche : « Sa semaine en 50 secondes ». Titre : « Anyme : sa semaine la plus folle (du 29/12 au 04/01) » avec les vraies dates. Moralité punchy.
- published.json : "format": "recap", "semaine": "AAAA-Www".

Répartition : lundi à samedi = 4 clips classiques + 1 compilation ; dimanche = 3 clips classiques + 1 compilation + 1 récap. Si une compilation ou un récap n'atteint pas le niveau (moins de 4 bons moments), on met un clip classique à la place.

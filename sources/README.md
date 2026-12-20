# Sources YouTube d'EN BOUCLE (téléchargées depuis le Mac de Mathieu)

Twitch reste la source principale (100 % cloud). YouTube (Anyme TV et autres chaînes d'Anyme) bloque les téléchargements depuis le cloud, pas depuis le Mac.
Circuit (script `REPLIK-sources.command` du dépôt shinkoco/replik-videos, qui traite aussi `en-boucle`) :
1. La tâche quotidienne repère des vidéos YouTube d'Anyme (le LISTAGE marche depuis le cloud : `yt-dlp --flat-playlist --print "%(id)s|%(title)s|%(duration)s" https://www.youtube.com/@AnymeTV/videos`) et écrit les liens dans `todo.txt` au format `id | lien | début | fin` (`auto` = vidéo entière de 25 min max ; sinon un passage en secondes), puis pousse.
2. Mathieu lance le script le soir sur son Mac : chaque source (1080p max) et son `<id>.info.json` partent dans la Release GitHub « sources » de ce dépôt.
3. La tâche lit la Release (`gh api repos/shinkoco/en-boucle-videos/releases` puis téléchargement des assets) et monte. Quand une source est épuisée, elle ajoute son id dans `done.txt` ; le Mac fait le ménage au passage suivant.
4. Release vide = Twitch uniquement. La tâche ne dépend JAMAIS de ce circuit.

## Chaînes YouTube d'Anyme (19/12)
- Chaîne PRINCIPALE : https://www.youtube.com/@Anyme0233/videos (vlogs, concepts, GP Explorer, voyages) — la plus importante.
- Anyme TV : https://www.youtube.com/@AnymeTV/videos (concepts, jeux IRL, parcs).
- Les titres listés depuis le cloud peuvent être traduits en anglais par YouTube : c'est normal.

## Mode « top » (vidéos longues, comme les clippeurs)
Ligne `id | lien | top | N` : le Mac lit la courbe « Les plus revus » de YouTube, garde les N pics les plus regardés (hors intro/générique, espacés d'au moins 2 min) et télécharge chacun en extrait de ~90 s : assets `<id>_top1.mp4`, `<id>_top2.mp4`… + `<id>.info.json`. Quand tous les extraits d'une vidéo sont utilisés ou écartés, mettre `<id>` dans done.txt (le Mac supprime les _top*).

## Priorités (Mathieu, 19/12)
1. Les NOUVEAUTÉS : toute nouvelle vidéo de la chaîne principale ou d'Anyme TV, ajoutée le jour même en `top` (4 ou 5 moments).
2. Les ANCIENS CARTONS : vidéos déjà très vues (≥ 500 k vues sur la principale, ≥ 400 k sur Anyme TV), en `top` 3, en piochant dans les plus vues non encore traitées.
Exclure les clips musicaux officiels. Jusqu'à 4 nouvelles lignes par jour (nouveautés d'abord, puis anciens cartons), en `top 5` ou `top 6`, pour qu'il y ait toujours au moins 15 extraits non utilisés dans la Release.

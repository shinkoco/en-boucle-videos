# Sources YouTube d'EN BOUCLE (téléchargées depuis le Mac de Mathieu)

Twitch reste la source principale (100 % cloud). YouTube (Anyme TV et autres chaînes d'Anyme) bloque les téléchargements depuis le cloud, pas depuis le Mac.
Circuit (script `REPLIK-sources.command` du dépôt shinkoco/replik-videos, qui traite aussi `en-boucle`) :
1. La tâche quotidienne repère des vidéos YouTube d'Anyme (le LISTAGE marche depuis le cloud : `yt-dlp --flat-playlist --print "%(id)s|%(title)s|%(duration)s" https://www.youtube.com/@AnymeTV/videos`) et écrit les liens dans `todo.txt` au format `id | lien | début | fin` (`auto` = vidéo entière de 25 min max ; sinon un passage en secondes), puis pousse.
2. Mathieu lance le script le soir sur son Mac : chaque source (1080p max) et son `<id>.info.json` partent dans la Release GitHub « sources » de ce dépôt.
3. La tâche lit la Release (`gh api repos/shinkoco/en-boucle-videos/releases` puis téléchargement des assets) et monte. Quand une source est épuisée, elle ajoute son id dans `done.txt` ; le Mac fait le ménage au passage suivant.
4. Release vide = Twitch uniquement. La tâche ne dépend JAMAIS de ce circuit.

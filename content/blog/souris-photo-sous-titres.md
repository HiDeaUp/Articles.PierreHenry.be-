+++
title = "Je cherchais ma souris. Pourquoi est-ce que tu souris ?"
slug = "souris-photo-sous-titres"
date = "2027-01-01T14:14:06+00:00"
draft = false
description = "Deux vidéos, une photo et cinq secondes d’écart entre les sous-titres. J’ai comparé huit secondes de son en Python pour savoir si je me répétais."
summary = "À 7 min 11, je te propose d’utiliser davantage ton clavier. À 4 min 03, j’aimerais quand même bien que tu regardes dans ma direction. Les deux fois, j’ai dit « souris »."
tags = ["Python", "sous-titres", "YouTube", "audio", "montage vidéo"]
priority = true
priority_topics = ["tech"]
original_title = "LA STRATÉGIE SECRÈTE QUI ÉLIMINE LE GASPILLAGE ET MULTIPLIE TES RÉSULTATS"
source_youtube = "https://www.youtube.com/watch?v=GEoscKcte2E"
+++

Dis, tu veux bien me rendre un tout petit service ? Je recherche le passage où je t’explique que tu perds un temps fou à utiliser ta souris.

Tiens, suppose que je te passe les sous-titres de mes vidéos et que je te demande de me retrouver ce fameux passage. Tu tapes « souris » et tu m’envoies le lien.

Ah, tu m’en as envoyé trois ! Merci, c’est gentil à toi.

Je clique sur [le premier](https://youtube.com/watch?v=t5fnTejGqUE&t=238s).

Je te propose de prendre une photo de nous deux. Je viens de regarder passer le train et d’aller chercher une sous-tasse pour mon café.

« Souris ! »

Ah ben oui, évidemment !

## Tu m’as envoyé deux fois la même vidéo

C’est ce que j’allais te dire en ouvrant [ton deuxième lien](https://youtube.com/watch?v=GEoscKcte2E&t=238s).

« Mais enfin, Pierre-Henry, regarde un petit peu les titres. Et puis, il y en a une qui dure plus longtemps que l’autre. »

Tu as tout à fait raison. Dis, je vais quand même aller voir à quel moment je t’ai demandé de sourire. Je reprends les 17 fichiers de sous-titres que j’ai sous la main sur mon Mac et je fais la recherche moi-même. Effectivement, j’ai trois fois le mot *souris*.

| Ce que je suis occupé à te raconter | Début du passage |
| --- | --- |
| Je vais faire une photo de toi et de moi. | 3 min 58,760 s |
| Je te demande de sourire. | 4 min 03,860 s |
| Je te parle de ma souris et des raccourcis clavier. | 7 min 11 s |

Dans la première transcription, le mot *souris* est tout à la fin de la phrase où je te parle de la photo. Dans l’autre, je commence pratiquement le sous-titre par « Voilà, souris ».

Entre les deux, j’ai tout de même eu le temps d’attendre un peu plus de cinq secondes que tu veuilles bien sourire !

Enfin, soit. Allons écouter ça de plus près.

{{< figure src="/images/blog/poncha-souris.webp" alt="Deux portes vertes sous une enseigne où on lit « Poncha »." title="Tu avais lu quoi, toi ?" caption="Je te l’aurais demandée en te parlant des deux portes vertes. Toi, tu l’aurais peut-être classée sous « Poncha ». – Photo de Pierre-Henry" >}}

## Tu me remets les deux à quatre minutes et trois secondes ?

J’aurais pu regarder si mes deux fichiers audio étaient identiques. C’est d’ailleurs ce que j’ai fait. Voici les douze premiers caractères de leur empreinte SHA-256.

- A, le deuxième lien (celui de 4 min 03,860), 10 min 31, en arrondissant : `3daf2bbf4498`.
- B, le premier lien (celui de 3 min 58,760), 10 min 36 : `d48d1f476a03`.

Mes deux fichiers sont bel et bien différents. Tu me connais, je suis tout à fait capable de te raconter deux fois la même chose. De là à avoir un train qui passe au bon moment, les deux fois, pendant que je vais chercher ma sous-tasse…

Alors, j’ai pris huit secondes dans A, à partir de 4 min 03. J’ai cherché dans tout le fichier B le passage qui leur ressemblait le plus. J’ai essayé en partant de zéro, puis de vingt millisecondes, de quarante millisecondes, etc. Je voulais retrouver les moments où je parle un petit peu plus fort, où je m’arrête, où je recommence à parler.

Et tu sais où je les ai retrouvées ?

**À 4 min 03.**

Je retourne voir mes sous-titres. Le premier va de 3 min 58 à 4 min 08. Le deuxième va de 4 min 03 à 4 min 33.

De 4 min 03,860 à 4 min 08,240, tu peux très bien être en train de lire l’un ou l’autre. L’heure que j’avais lue, c’était celle à laquelle il fallait afficher toute la phrase. Moi, ce qui m’intéressait, c’était le moment où j’avais prononcé un seul mot de cette phrase.

Tu imagines un petit peu si j’avais coupé cinq secondes au début d’une des vidéos pour les synchroniser ?

## Tu peux essayer avec deux de tes enregistrements

Maintenant que j’ai retrouvé le passage, je te montre comment vérifier deux extraits sans devoir refaire toute ma recherche. J’ai deux fichiers WAV en mono, PCM 16 bits, à 16 kHz. J’ai fait le test avec Python 3.12, sans installer quoi que ce soit en plus. Choisis deux passages de huit secondes avec un petit peu de conversation. Si tu me donnes huit secondes de silence complet, je ne pourrai pas calculer de corrélation.

Je prends 320 échantillons à la fois. À 16 000 échantillons par seconde, ça me fait 50 petites mesures par seconde. Au bout de huit secondes, j’ai 400 nombres qui me donnent une idée de la façon dont le volume a varié.

```python {linenos=false}
import math
import statistics
import struct
import wave

def volume(path, start):
    with wave.open(str(path), "rb") as audio:
        if audio.getparams()[:3] != (1, 2, 16000):
            raise ValueError("WAV mono, 16 bits, 16 kHz")
        audio.setpos(round(start * 16000))
        values = []
        for _ in range(400):
            frame = audio.readframes(320)
            if len(frame) < 640:
                raise ValueError("Il me manque du son")
            x = struct.unpack("<320h", frame)
            values.append(math.log1p(sum(v*v for v in x) / 320))
        return values

def compare(a, b, t, u):
    return round(statistics.correlation(volume(a, t), volume(b, u)), 4)
```

Chez moi, `a.wav` et `b.wav`, ce sont les deux fichiers dont je viens de te parler. `c.wav`, c’est celui où je te parle réellement de [ma souris d’ordinateur](https://youtube.com/watch?v=l17wdjtRK-A&t=428s).

```python {linenos=false}
print(compare("a.wav", "b.wav", 243, 238))
print(compare("a.wav", "b.wav", 243, 243))
print(compare("a.wav", "c.wav", 243, 431))
```

Voilà ce que j’obtiens chez moi.

```text {linenos=false}
0.0601
0.9992
-0.0002
```

Regarde un petit peu le deuxième chiffre. Il est quasiment égal à 1. Les deux courbes de volume montent et descendent quasiment en même temps. Si j’avais simplement remonté le volume d’une de mes deux vidéos, les deux courbes pourraient encore très bien se ressembler. Pour le premier essai, j’ai commencé cinq secondes plus tôt dans B, à 3 min 58. Dans le troisième, tu as droit à ma voix, au même mot et à une petite explication concernant ton clavier. Tu vois le comble ? C’est justement le résultat dont le coefficient est le plus proche de zéro qui répond à ma question du départ !

## Avance un petit peu. Tu vas voir, j’ai parlé trop vite.

[Un petit peu plus loin dans la vidéo](https://youtube.com/watch?v=GEoscKcte2E&t=332s), je suis justement occupé à faire le montage d’une autre vidéo. Et qu’est-ce que je t’explique ? Que je dois la rejouer pour savoir de quoi je suis occupé à parler. Je trouve quand même ça un petit peu fort, étant donné que c’est moi qui l’ai enregistrée !

J’ai refait l’essai à 12 secondes, à 2 min 30 et à 8 min 20. Chaque fois, j’ai retrouvé dans B les huit secondes que j’avais prises dans A au même endroit, avec un coefficient supérieur à 0,99.

Je vais donc bien volontiers te faire gagner du temps si tu veux retrouver le moment où je te demande de sourire. Par contre, si tu me demandes lequel des deux fichiers tu peux effacer, là, attends un petit peu.

Je fais un dernier petit essai à 10 min 18. Ce qui m’amuse, c’est qu’à la fin, je t’explique justement que j’aime bien les vidéos qui vont droit au but.

```python {linenos=false}
print(compare("a.wav", "b.wav", 618, 618))
print(compare("a.wav", "b.wav", 618, 623.6))
```

Au même endroit dans les deux fichiers, j’obtiens **0,0697**. Tiens, tiens… Je décale le départ dans B de 5,6 secondes, dans l’autre sens par rapport à mon premier essai. Et là, j’obtiens **0,9235**.

Tu peux aller écouter ça en comparant [A à 10 min 18](https://youtube.com/watch?v=GEoscKcte2E&t=618s) avec [B à 10 min 23](https://youtube.com/watch?v=t5fnTejGqUE&t=623s). Je te laisse un petit peu d’avance pour le deuxième.

Si tu avais eu la gentillesse de me synchroniser la fin, j’aurais eu un petit problème avec la photo. Et si tu m’avais synchronisé la photo, j’aurais eu un petit problème avec la fin !

Si je devais me faire un petit outil de montage, je lui demanderais bien de m’ouvrir les deux vidéos, l’une à côté de l’autre, au passage où je parle de la même chose. Je vais quand même garder la main sur le bouton « Supprimer ».

Imagine que j’aie réutilisé la même explication dans deux de mes formations et qu’en réenregistrant mon écran, la deuxième fois, j’aie enfin pensé à te montrer **où j’avais cliqué**.

J’ai l’air malin, moi, avec mon 0,9992 !

---

Dis, si le mot « train » avait été mal retranscrit, qu’est-ce que tu aurais tapé pour retrouver le moment où je le regarde passer ? Écoute un petit peu [la première vidéo](https://youtube.com/watch?v=t5fnTejGqUE&t=184s). Et puis, sans faire de recherche cette fois-ci, regarde au même endroit dans [la deuxième](https://youtube.com/watch?v=GEoscKcte2E&t=184s).

Donne-moi ton mot en commentaire. Moi, figure-toi que pour retrouver mon train, j’aurais tapé « sous-tasse » !

Ah oui, j’oubliais. Si tu as encore le troisième lien, tu veux bien me le renvoyer ? C’était quand même celui-là que je t’avais demandé au départ !

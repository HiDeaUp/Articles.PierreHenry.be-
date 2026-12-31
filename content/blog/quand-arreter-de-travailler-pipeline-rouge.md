+++
title = "Encore cinq minutes, le temps que mon test passe au vert…"
slug = "quand-arreter-de-travailler-pipeline-rouge"
date = "2026-12-29T20:28:00+00:00"
draft = false
description = "Un test échoue juste avant de quitter le boulot. Qui attend le résultat ce soir ? Ce que je vérifie avant de fermer mon ordinateur."
summary = "Les cinq minutes que je m’accorde pour relancer un test peuvent me prendre la soirée. Voilà ce que je vérifie avant de fermer mon ordinateur."
tags = ["développement logiciel", "revue de code", "équilibre de vie", "gestion du temps", "tech"]
priority = true
priority_topics = ["tech", "time management"]
original_title = "Ton travail déborde parce que tu n’arrêtes jamais"
source_medium = "https://medium.com/@phenrysay/a2fb82edd454"
source_youtube = "https://www.youtube.com/watch?v=0tBBlbhsRyA"
+++

Tu viens de fermer ton ordinateur. Ça y est, tu as fini ta journée. Et là, tu te dis : « Ah ben tiens, je sais pourquoi le test ne passe pas ! »

Tu fais quoi, toi ?

Moi, ce qui m’amuse, c’est la facilité avec laquelle je peux te dire que je n’ai pas le temps de faire une petite balade de vingt minutes. Par contre, rouvrir mon ordinateur pour vérifier un truc qui va me prendre cinq minutes, ça, j’ai le temps.

D’ailleurs, dans les cinq minutes, j’ai rarement compté le temps que va prendre le pipeline. Ni la remarque de mon collègue sur ma pull request. Et il a raison, en plus. Du coup, j’ai envie de lui répondre. Pour lui répondre correctement, autant que je fasse la petite modification tout de suite, non ?

Tiens, je viens de les trouver, mes vingt minutes.

{{< figure src="/images/blog/fin-de-journee.webp" alt="Le soleil au ras de l’eau et une vague qui vient se briser sur les rochers." title="Dis, tu crois qu’il va m’attendre, lui, le temps que mon test passe au vert ?" caption="Dis, tu crois qu’il va m’attendre, lui, le temps que mon test passe au vert ? – Photo de Pierre-Henry" >}}

## J’attendais d’avoir fini

J’ai longtemps attendu que mon code fonctionne, que les revues soient terminées et que les logs me paraissent corrects pour m’autoriser à couper. En tant que développeur, j’ai trouvé un petit inconvénient à cette façon de procéder. Pendant que je termine ma revue, quelqu’un d’autre a le temps d’ouvrir une deuxième pull request.

Et si je me sers de l’IA pour écrire le code plus rapidement, je peux très bien me retrouver avec deux fois plus de code à relire avant de partir.

Alors, quand je vois du rouge, la première chose que j’ai envie de savoir, c’est **qui est embêté à l’heure actuelle ?**

Supposons que je travaille sur une branche à moi. J’ai ajouté un test ce matin, il échoue et ma modification n’est pas en production. Je suis bien ennuyé parce que j’avais envie de terminer ce soir. Mais si je ferme mon ordinateur, qu’est-ce qui va se passer pour toi qui utilises l’application ?

Absolument rien.

Par contre, si tu viens de payer et que tu ne peux plus accéder à ton compte depuis le dernier déploiement, là, je vais m’assurer que quelqu’un s’en occupe. Si je suis d’astreinte, je prends l’incident en charge. Si je passe le relais, je veux savoir qui le reprend et si cette personne a bien reçu les informations.

Le petit carré rouge, lui, se ressemble assez bien dans les deux cas.

## Le message que j’aime bien retrouver le lendemain

Ce qui me donne envie de rouvrir mon ordinateur, c’est aussi la peur d’oublier l’idée que je viens d’avoir. Ça m’embêterait de passer une demi-heure demain matin à retrouver ce que je sais maintenant.

Du coup, je peux très bien m’écrire quelque chose comme ceci :

> Relancer le test avec deux salles de sport qui portent le même nom. Vérifier laquelle arrive en dernière position sur la première page. Si ça change d’une exécution à l’autre, regarder le tri.

Ça me prend quelques secondes. Et le lendemain matin, même si j’ai complètement oublié à quoi je pensais la veille, je sais quoi essayer en ouvrant mon éditeur.

Ce que je trouve assez drôle, c’est que j’accepte facilement de laisser un test au rouge quand je fais du développement piloté par les tests. C’est même ce que je cherche à obtenir au départ. Pourquoi faudrait-il absolument qu’il passe au vert juste au moment où j’ai envie d’aller manger ?

## À quel moment as-tu fini ta journée ?

Si tu me réponds « dès que j’ai fini », je serais curieux de savoir ce que tu entends par *fini*. La petite modification ? La revue de ton collègue ? La mise en production ? Tu risques d’avoir trois heures de fin assez différentes.

La prochaine fois que tu te diras « encore cinq minutes », essaie de noter ce que tu allais vérifier. Puis demande-toi qui attend réellement le résultat ce soir. Il y a des jours où la réponse, c’est moi, tout simplement.

Une fois l’ordinateur fermé, il m’arrive encore de continuer à programmer dans ma tête. C’est d’ailleurs pour ça que je me suis créé [un petit sas de décompression après le travail](/blog/creer-un-sas-de-decompression-pour-mieux-couper-apres-le-travail/).

Et toi, quelle est la dernière chose que tu as rouverte « juste pour cinq minutes » ? Et à quelle heure as-tu finalement fermé ton ordinateur ?

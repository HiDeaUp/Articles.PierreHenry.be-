+++
title = "J’ai touché le ballon violet et me voilà déjà jeudi !"
slug = "ballon-violet"
date = "2027-01-01T16:57:17+00:00"
draft = false
description = "Dans mon appli React Native, deux boutons transparents permettaient de changer de jour. Je te montre ce qu’ils pouvaient intercepter au bord de l’écran."
summary = "J’ai deux boutons à te montrer. Ça risque d’être un petit peu compliqué, j’ai fait exprès qu’on ne les voie pas."
tags = ["React Native", "développement mobile", "accessibilité", "tests", "MealSnap"]
priority = true
priority_topics = ["tech"]
original_title = "La routine SECRÈTE qui TRANSFORME tes journées en machine à productivité"
source_youtube = "https://www.youtube.com/watch?v=s42QfTgZ0jo"
+++

Tu veux bien mettre ton doigt sur le ballon violet, tout à droite de ma photo ?

{{< figure src="/images/blog/ballon-violet.webp" alt="Une grappe de ballons multicolores devant un mur de briques. Un ballon violet dépasse du côté droit, à mi-hauteur." title="Celui qui dépasse, à droite." caption="Tu vois le ballon violet devant la fenêtre ? Garde ton doigt dessus deux petites secondes. – Photo de Pierre-Henry" >}}

C’est fait ?

Jeudi.

« Comment ça, jeudi ? »

Ben, on était mercredi, tu viens de me demander de passer au jeudi.

« Je ne t’ai rien demandé du tout. C’est toi qui m’as demandé de mettre mon doigt sur ce ballon ! »

Oui, je sais. Sur mon blog, heureusement pour toi, tu peux t’amuser à appuyer autant de fois que tu le souhaites sur la photo. J’aimerais bien te montrer ce qui aurait pu se passer si j’avais mis cette même photo dans une ancienne version de mon application.

## Attends, il faut que je réactive mon Wi-Fi

J’étais occupé à t’expliquer ce que j’arrivais à faire en consacrant [une demi-heure par-ci, trois quarts d’heure par-là](https://youtube.com/watch?v=s42QfTgZ0jo&t=458s) à un projet personnel. Et comme j’adore programmer, qu’est-ce que je fais au beau milieu de ma vidéo sur les habitudes ? Je vais te chercher une vidéo de mon application pour que tu puisses voir ce que je suis occupé à développer.

J’avais [refait le petit menu du haut](https://youtube.com/watch?v=s42QfTgZ0jo&t=479s), avec les jours de la semaine. Je suis tout content, je vais te montrer ça.

Ah ben oui, évidemment, [si je coupe Internet](https://youtube.com/watch?v=s42QfTgZ0jo&t=490s), je vais avoir un petit peu de mal à te la montrer…

Si tu veux passer directement à la démonstration, j’ai fini par la retrouver [à 8 min 51](https://youtube.com/watch?v=s42QfTgZ0jo&t=531s).

Dans MealSnap, tu peux aller voir ce que tu as mangé hier, avant-hier, etc. Tu sélectionnes le jour qui t’intéresse. Et là, je t’explique que tu peux également faire glisser ton doigt sur l’écran pour passer d’un jour à l’autre.

Tu as entendu [la comparaison que je te fais](https://youtube.com/watch?v=s42QfTgZ0jo&t=550s) avec les applications de rencontres ? Un match, pas de match…

Bon, ici, si tu glisses vers la gauche, tu as quand même toutes tes chances de revoir ton plat de spaghettis.

## Et toi, qu’est-ce que tu as fait avec ton doigt ?

Remets-le un petit peu sur le ballon violet.

Est-ce que tu as glissé vers la gauche ?

Ben non.

Alors, pourquoi est-ce que je t’embête avec mon histoire de jeudi ?

Après avoir revu ma vidéo, je suis retourné dans l’historique Git de mon application. Je cherchais le bout de code qui me permettait de passer du mercredi au jeudi en glissant le doigt vers la gauche. J’ai retrouvé quelque chose de beaucoup plus amusant.

J’avais également prévu le cas où tu ne ferais **absolument aucun mouvement** avec ton doigt une fois que tu l’aurais posé sur l’écran. Tu le poses, tu le relèves. C’est tout.

J’avais envie que quelqu’un qui utilise la commande vocale de son iPhone puisse, lui aussi, passer au jour suivant. J’avais donc ajouté un bouton auquel j’avais donné le nom de « Next day ». De l’autre côté, j’avais mis « Previous day ».

Tu vas me dire : « Il me semblait bien que je n’avais pas vu de boutons dans ta vidéo. »

J’aurais pu te laisser regarder pendant une heure. J’avais mis `backgroundColor: 'transparent'`.

Dans ma version de l’époque, tu pouvais donc faire deux choses pour te retrouver jeudi. Glisser vers la gauche ou simplement appuyer à droite. Dans les deux cas, j’appelais la même fonction pour sélectionner le jour suivant. En appuyant à gauche, tu retournais au mardi.

## Tu me prêtes une latte ?

En Belgique, si je te demande une latte, tu vas probablement me passer ta règle. Si je suis occupé à programmer dans un café et que je demande la même chose en anglais, je risque d’avoir un petit peu de mal à mesurer mon écran.

Je vais donc te donner les dimensions. Imaginons que j’affiche ma photo sur toute la largeur d’un écran de 356 points. Dans mon exemple, je l’ai placée en dessous de l’en-tête de mon application. Je te laisse toute la place qu’il te faut pour la regarder.

Enfin, presque toute la place.

J’avais réservé une bande de 44 points à gauche et une autre de 44 points à droite. Elles commençaient 140 points en dessous du haut du composant et descendaient jusqu’en bas. J’avais même pris soin de donner à mes boutons un `zIndex` de 1000 pour qu’ils se retrouvent au-dessus du contenu.

Tu peux faire le calcul avec moi.

```javascript
const largeur = 356;
const bouton = 44;

function quiRecoitMonAppui(x) {
  if (x < bouton) return 'Hier';
  if (x >= largeur - bouton) return 'Demain';
  return 'La photo';
}

console.log(quiRecoitMonAppui(316));
console.log(quiRecoitMonAppui(300));
```

```text
Demain
La photo
```

C’est une petite simulation en JavaScript. Je me limite ici à la position horizontale de ton doigt à la hauteur du ballon, dans le cas où les deux boutons passent devant la photo et reçoivent les appuis. Si tu veux la refaire, copie le premier bloc dans un fichier `ballon.js` et exécute `node ballon.js`.

Ma petite photo fait 178 de large sur 190 de haut en pixels. Pour te faciliter le calcul, je double les deux nombres et je l’affiche sur 356 points de large et 380 de haut. Le centre du ballon violet est à peu près à 158 sur l’original. Deux fois 158, ça me fait 316. Mon bouton de droite commence à 356 moins 44, c’est-à-dire à 312.

Relève ton doigt. Repose-le 16 points plus à gauche, à 300. Regarde bien où tu es.

**Tu es toujours sur le même ballon.**

Tu imagines la conversation que l’on pourrait avoir tous les deux au téléphone ?

« Mais enfin, je viens de le faire dix fois, ça fonctionne très bien chez moi. Tu es certain que tu as appuyé sur le bon ballon ?

– Tu en vois beaucoup, toi, des ballons violets devant cette fenêtre ? »

## Tu les as mangés quand, tes spaghettis ?

J’ai pris des ballons pour pouvoir te montrer exactement où je voulais que tu poses ton doigt. Il n’y a pas de ballons dans mon journal alimentaire.

Par contre, imagine que j’affiche la photo de ton assiette et que tu veuilles l’agrandir. Ça m’intéresse de savoir si tu as appuyé au milieu de l’assiette ou sur le petit morceau de pain que je vois tout à droite.

Dans mon exemple, tu me dis que tu as appuyé sur le pain et que ta photo a disparu.

Moi, développeur, la première chose que je vais probablement faire, c’est d’aller vérifier si j’ai bien reçu la photo de ton repas. Je vais regarder dans mes logs, vérifier l’URL, voir si j’arrive toujours à la télécharger. Elle est là. Je la vois très bien.

Dis, tu veux bien me lire la date qui est affichée au-dessus de ton assiette ?

C’est quand même comique. Si tu m’avais écrit « quand j’appuie sur ma photo, je passe au lendemain », je serais allé directement voir comment j’avais programmé le changement de jour. Tu m’écris « ma photo a disparu » et me voilà occupé à la télécharger une deuxième fois.

Et si, le jeudi, tu avais également mangé des spaghettis ? Bon amusement pour m’expliquer ce qui vient de se passer !

## Tu veux voir ce que j’ai supprimé ?

Le 4 août 2026, plusieurs mois après avoir enregistré cette vidéo, j’ai supprimé ces deux boutons transparents. Je suis retourné voir ce que j’avais gardé. Le geste, lui, est toujours là. Dans les deux versions, j’aurais pu te faire exactement la même démonstration en faisant glisser mon doigt.

Et si, en faisant mes tests, je glisse de droite à gauche, puis de gauche à droite, j’arrive au mercredi, je suis content et je ferme l’application. Je viens de passer deux fois au-dessus de mon bouton sans avoir appuyé une seule fois dessus !

Si tu développes une application en React Native, je te propose de faire quelque chose que j’aurais bien aimé te montrer dans ma vidéo. Sur ta version de développement, donne une couleur de fond à tes boutons transparents. Mets-moi du rouge, du vert, ce que tu veux. Pour une fois, tu peux vraiment te laisser aller au niveau du design. :-)

Avant de lui montrer tes jolies couleurs, demande à ton collègue d’ouvrir la photo. Laisse-le faire. Regarde l’endroit où il pose son doigt. Affiche les couleurs, demande-lui de te remontrer cet endroit. Tu verras tout de suite si vous êtes occupés à tester le même bouton.

Et pendant que tu y es, fais-moi plaisir, fais un troisième essai. Active le contrôle vocal sur ton iPhone. Pose-le sur la table et essaie de passer au jeudi **sans le toucher**. Quel nom vas-tu donner à ce que tu veux activer ?

Tu peux aussi activer VoiceOver, le lecteur d’écran, et parcourir les éléments un par un. Est-ce que tu retrouves le jour qui t’intéresse ? Qu’est-ce que tu entends quand tu le sélectionnes ?

J’avais prévu une annonce après le changement de jour. Encore faut-il que tu puisses me le demander, ce changement de jour ! Si j’enlève le seul bouton que tu arrivais à actionner à la voix, je t’ai peut-être résolu un problème que tu n’avais jamais eu et je viens de t’en créer un autre.

Tu vois, j’étais parti pour te montrer tout ce qu’on pouvait ajouter à une application en y consacrant une demi-heure par jour.

Ce qui m’embête quand je regarde ma vidéo, c’est que je te demande, à toi, de regarder ce que je fais avec mon doigt. J’aurais bien voulu pouvoir faire l’inverse.

---

Tu as [mon livre](https://livre.ph7.me) en main ? Laisse ton marque-page là où il est et montre-moi du doigt le dernier mot que tu as lu. Tu as vu la différence de précision entre les deux ? Si tu veux me faire essayer ton application, [indique-moi sous la vidéo](https://youtube.com/watch?v=s42QfTgZ0jo) où tu aimerais que je mette mon doigt. Tu peux être certain que je vais commencer par appuyer juste à côté. :-)

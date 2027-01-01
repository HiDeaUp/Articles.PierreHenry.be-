+++
title = "Tu vois où j’ai mis mon guillemet en PHP ? Ben non, je me promène !"
slug = "php-trim-sans-regarder"
date = "2027-01-01T16:38:04+00:00"
draft = false
description = "Je t’explique comment fonctionne trim() en PHP 8 pendant que tu te promènes. Combien de guillemets reste-t-il si j’enlève le point ?"
summary = "J’ai repris vingt-quatre secondes de ma formation en PHP. Il m’a suffi d’un « là » pour t’obliger à sortir ton GSM de ta poche."
tags = ["PHP 8", "trim", "arguments nommés", "formation en ligne", "audio", "pédagogie"]
priority = true
priority_topics = ["tech"]
original_title = "De l'Idée à la Passion : Comment un Projet Personnel Peut Transformer ta Vie"
source_youtube = "https://www.youtube.com/watch?v=MxRCyr05gI8"
+++

« Eh bien, je vais mettre une double quote là. »

Ah oui ? Et tu veux bien me dire où c’est, là ?

« Ben, à l’endroit où se trouve mon curseur ! »

Imagine que tu me téléphones.

« Mais enfin, Pierre-Henry, tu m’as dit que je pouvais t’écouter en me promenant. J’ai mis mes écouteurs, j’ai lancé ta vidéo et j’ai glissé mon GSM dans ma poche.

À peine sorti de chez moi, je dois déjà regarder où tu mets ta souris !

Tu aurais quand même pu attendre que j’arrive au premier palmier ! »

Ça t’amuserait d’écouter les deux passages ? J’ai retrouvé les deux enregistrements.

{{< figure src="/images/blog/sans-regarder.webp" alt="Entre les troncs des palmiers, le soleil éclaire la pelouse et un chemin ombragé." title="On fait un petit tour ?" caption="Ton écran, tu peux déjà l’éteindre. Moi, je vais essayer de ne plus te montrer le mien du doigt. – Photo de Pierre-Henry" >}}

## Je te prête mes sous-titres ?

[À 4 min 19](https://youtube.com/watch?v=MxRCyr05gI8&t=259s), je t’explique que tu peux très bien proposer une version audio de ta formation. J’aime bien écouter des choses en me promenant et je trouve ça très pratique de pouvoir continuer à suivre un cours de cette manière-là.

Tu sais quand je commence à m’emmêler les pinceaux ? [Dix-sept secondes plus tard](https://youtube.com/watch?v=MxRCyr05gI8&t=276s), quand je me mets à te parler de ce que je te montre à l’écran.

Et [à 5 min 08](https://youtube.com/watch?v=MxRCyr05gI8&t=308s), je te précise que, lorsque je partage mon écran, je fais une exception.

J’ai quand même voulu faire l’essai avec un de mes cours. J’avais un tout petit montage de vingt-quatre secondes. Tu vas me dire que, sur vingt-quatre secondes, je n’aurai pas le temps de te perdre en cours de route.

C’est bien mal me connaître !

Tu peux aller m’écouter [à 3 min 24 dans mon cours sur les arguments nommés en PHP 8](https://youtube.com/watch?v=s57rOWlZsq4&t=204s). Je t’explique comment indiquer à la fonction `trim()` les caractères à enlever au début et à la fin d’un texte. Et je te dis ceci.

« Eh bien, je vais mettre une double quote **là**. »

Tu veux que je t’envoie les sous-titres ? Je viens de les ouvrir, on peut y lire exactement la même chose.

*Là.*

Ça va mieux maintenant que tu l’as par écrit ?

## Tu m’enlèves les deux guillemets, s’il te plaît ?

Allez, je vais te la refaire. Tu peux même la lire à haute voix à quelqu’un qui n’a jamais programmé. Pour le moment, évite de lui montrer le reste de l’article. Tu vas comprendre pourquoi.

Imagine que tu me demandes ce qu’a dit un de mes copains. Ma réponse tient en trois mots.

*Il dit « oui ».*

Tu vois, il y a deux guillemets autour du *oui*. À présent, tu prends la phrase tout entière, le point y compris, et tu la mets également entre guillemets.

Combien en as-tu ?

Quatre. On est bien d’accord. On va prendre quatre fois le même caractère. Le guillemet droit que tu as sur ton clavier.

Je voudrais enlever le premier et le dernier. Ceux qui se trouvent autour de mon *oui*, j’aimerais bien les garder.

Toi, tu retires un guillemet au début et un guillemet à la fin. Moi, je vais enlever tous les guillemets que je rencontre en partant de chaque extrémité. Dès que j’arrive à un autre caractère, je m’arrête de ce côté-là.

On a le même résultat.

Pour le moment.

## Oh, tu peux enlever le point. Qu’est-ce que ça change ?

Il y a quand même quelque chose que j’aimerais essayer avec toi. On va retirer le point juste avant le tout dernier guillemet.

Ma phrase se termine par quoi, maintenant ?

Par deux guillemets l’un à côté de l’autre. Si je te dis d’enlever le tout premier et le tout dernier, il t’en restera combien ?

Deux, évidemment.

Et si je te dis d’enlever les guillemets qui se trouvent aux deux extrémités de la phrase **jusqu’à ce que tu tombes sur un autre caractère**, combien t’en restera-t-il ?

Un seul.

Ce qui m’embête un petit peu, c’est qu’on vient de se mettre d’accord sur le résultat à obtenir, on a même fait un essai ensemble et on n’avait toujours pas compris la même chose.

Tu vas quand même finir par me demander :

« Dis, dans ton exemple, tu fais laquelle des deux opérations ? »

## Il m’en reste un, de guillemet

Voici l’exemple que j’ai préparé pour le petit montage. Je te le remets avec le nom des deux arguments. Tu peux le faire tourner avec PHP 8.

```php
<?php
$texte = '"Il dit "oui"."';
$resultat = trim(
    string: $texte,
    characters: '"'
);
echo $resultat, PHP_EOL;
```

Tu obtiens ceci.

```text
Il dit "oui".
```

Tu vas voir deux petites apostrophes sur la ligne de `$texte`. Elles servent à délimiter ma chaîne de caractères en PHP. Elles ne font pas partie du texte. Et avec `characters: '"'`, j’indique à PHP que le seul caractère à enlever aux extrémités, c’est le guillemet droit.

Maintenant, enlève le point entre les deux derniers guillemets. Tu me laisses le point-virgule bien tranquille, s’il te plaît. J’en ai encore besoin, de celui-là !

```php
$texte = '"Il dit "oui""';
```

Tu relances le même petit programme.

```text
Il dit "oui
```

Ah ben, où est-il passé, celui qui fermait le *oui* ?

Dans le premier exemple, à droite, je retire un guillemet et je tombe sur un point. Je m’arrête. Dans le deuxième exemple, j’enlève un guillemet et, tiens, qu’est-ce que je trouve juste derrière ? Encore un guillemet ! Je l’enlève également. Je m’arrête au *i* de *oui*.

Pour voir l’intérêt du nom `characters` [que j’ajoute à 3 min 29](https://youtube.com/watch?v=s57rOWlZsq4&t=209s), je te réécris le même appel comme j’aurais pu le faire avant PHP 8.

`trim($texte, '"')`

Cet appel donne exactement le même résultat. Avec les arguments nommés de PHP 8, j’ai la possibilité de t’indiquer, à l’endroit même où j’appelle la fonction, à quoi sert le petit guillemet qui se promène à côté de mon texte.

## Il me manque encore un petit bout d’enregistrement

Personnellement, assis devant mon ordinateur, je suis très content de pouvoir regarder où tu mets le curseur. Et si je veux refaire ton exercice, tu veux bien me passer ton bout de code ? Ça m’évitera de mettre ta vidéo sur pause toutes les deux secondes pour recopier ce que tu as écrit.

Tu es toujours occupé à te balader, toi ? Tu veux bien me prêter tes oreilles encore quelques secondes ?

> Dis, dans ma phrase, tu te rappelles le petit point que tu as mis après le « oui » ? Tu veux bien le déplacer tout à la fin, après le dernier guillemet ? Remets bien tes quatre guillemets, avec le point tout à fait à droite. Combien de guillemets me reste-t-il après avoir réutilisé la même fonction ?

Si tu commences par la fin, tu tombes tout de suite sur un point. Tu le laisses bien tranquille. Du coup, de ce côté-là, tu n’as enlevé aucun guillemet. À gauche, tu en as enlevé un. Sur les quatre, il t’en reste donc trois.

Dis, je peux quand même te poser une dernière petite question ? Est-ce que je t’ai laissé le temps de la trouver, la réponse ?

J’aurais quand même pu attendre que tu arrives au deuxième palmier !

---

Tu veux bien faire une petite expérience avec quelqu’un qui n’a pas lu l’article ? Pose-lui ma dernière question, celle avec le point tout à la fin. Si tu as [mon livre](https://livre.ph7.me) sous la main, sers-t’en pour cacher ma réponse. Puis [dis-moi sous la vidéo](https://youtube.com/watch?v=MxRCyr05gI8) combien de temps il lui a fallu pour te répondre.

Je vais te dire pourquoi. Je cherche la durée du petit blanc que je devrais laisser là.

Oui, je sais.

*Où ça, là ?*

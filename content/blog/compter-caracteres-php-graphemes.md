+++
title = "Combien de caractères dans « café » ? Mon vieux script PHP me répond 4 ou 5"
slug = "compter-caracteres-php-graphemes"
date = "2026-12-30T22:52:16+00:00"
lastmod = "2026-12-30T22:52:16+00:00"
draft = false
description = "Je rouvre mon compteur de 2014. Deux cafés identiques à l’écran, deux longueurs en PHP. Essaie le test en UTF-8 avec mb_strlen et grapheme_strlen."
summary = "Tu as droit à quatre caractères. Je te laisse écrire café, puis je te demande de raccourcir le mien. Quelle lettre est-ce que tu enlèves ?"
tags = ["PHP", "Unicode", "JavaScript", "UTF-8", "formulaires", "accessibilité"]
priority = true
priority_topics = ["tech"]
original_title = "Service de comptage de caractères (signes) en Ajax"
source_01script = "https://01script.com/compteur-de-signes/"
+++

Je vais te demander un petit service. Tu veux bien me supprimer un caractère dans le mot **café** ?

Tu m’enlèves le *é*. Il me reste *caf*. Jusque-là, je pense qu’on est tous les deux d’accord.

Maintenant, si je te dis que pour passer de *café* à *caf*, mon petit script PHP peut très bien passer de cinq à trois, tu vas me dire que j’ai quand même réussi à me compliquer la vie pour faire une soustraction.

Et tu sais ce qui m’amuse ? En avril 2014, lorsque j’ai présenté [mon compteur de signes sur 01script](https://01script.com/compteur-de-signes/), je m’étais donné la peine de préciser que tu pouvais compter tes caractères **avec ou sans les espaces**.

J’aurais peut-être dû te demander comment tu avais écrit ton *é* !

## Tiens, qu’est-ce que j’avais mis dans mon fichier ajax.php ?

À l’époque, tu pouvais commencer à écrire ton texte et voir directement le nombre de caractères, de mots, de phrases, etc. Je donnais entre autres l’exemple du webmaster qui désirait connaître la longueur de sa balise `title`.

J’avais mis [le code source du projet](https://github.com/pH-7/ajax-character-counter) à ta disposition. Ce qui est chouette, c’est que je peux encore aujourd’hui te montrer la ligne en question dans [ajax.php](https://github.com/pH-7/ajax-character-counter/blob/master/ajax.php).

```php
$iText = mb_strlen($sText, PH7_ENCODING);
```

Tu te dis peut-être que j’ai oublié de mettre le *mb* devant *strlen*.

Eh bien, figure-toi que j’avais justement pensé à le mettre ! Tu peux même aller voir au début du fichier, je vérifiais si la fonction était disponible.

{{< figure src="/images/blog/cafe-quatre-lettres.webp" alt="Un café dans une tasse en verre, avec de la mousse et une paille." title="Le mien est un peu long, je te l’accorde. Mais de là à me compter cinq caractères dans « café » !" caption="Le mien est un peu long, je te l’accorde. Mais de là à me compter cinq caractères dans « café » ! – Photo de Pierre-Henry" >}}

Je te propose de faire un petit essai. Tu peux reprendre ces quelques lignes dans un fichier PHP. Si tu as les extensions **mbstring** et **intl**, tu peux faire le test complet.

```php
<?php
$mot = "caf\u{00E9}";
$autre = "cafe\u{0301}";

foreach ([$mot, $autre] as $texte) {
    printf("%d octets, %d points de code, %d graphèmes\n",
        strlen($texte),
        mb_strlen($texte, 'UTF-8'),
        grapheme_strlen($texte)
    );
}
```

Voilà ce que j’obtiens avec les deux cafés.

```text
5 octets, 4 points de code, 4 graphèmes
6 octets, 5 points de code, 4 graphèmes
```

Je t’ai mis les codes dans l’exemple pour que, si tu recopies le tout, tu puisses reproduire la différence. Si je t’avais simplement écrit deux fois *café*, tu aurais été bien avancé pour savoir ce que j’avais fait !

Dans le premier cas, j’ai un *é* tout fait. Dans le deuxième, j’ai un *e* auquel je viens ajouter un accent aigu. Tu as donc bien cinq éléments dans le deuxième cas. Le *c*, le *a*, le *f*, le *e* et l’accent.

Retire le dernier point de code à chacun de ces deux mots. Dans le premier cas, il te reste *caf*. Dans le second, il te reste *cafe*. Tu viens de retirer uniquement l’accent !

## Pourquoi est-ce que je garderais quand même les trois résultats ?

Si tu m’envoies ton fichier et que tu veux que je te dise quelle place prend le mot en UTF-8, ça m’intéresse de savoir qu’il me faut cinq ou six octets. Avec [strlen](https://www.php.net/manual/fr/function.strlen.php), j’ai ma réponse.

Si tu me demandes ce que [mb_strlen](https://www.php.net/manual/fr/function.mb-strlen.php) va te donner pour que tu puisses retrouver le même résultat que dans mon ancien programme, je vais te répondre quatre ou cinq, suivant la manière dont le mot a été composé.

Par contre, si on est tous les deux occupés à remplir un formulaire et que tu me dis qu’il te reste quatre caractères, je trouverais quand même assez comique de devoir te demander de quel ordinateur tu as copié ton café pour savoir si tu peux le coller dans la case.

Pour ce champ-là, je préfère compter les [graphèmes](https://www.php.net/manual/fr/function.grapheme-strlen.php). Dans les deux cas, tu peux y mettre ton café.

**Et si je supprime tout le dernier graphème ?** Il me reste bien les trois caractères que tu m’avais promis au début de cet article.

Le code ci-dessus suppose que ton texte est bien en UTF-8. Sur un vrai formulaire, je vérifie aussi que le calcul a réussi avant de comparer le résultat à ma limite. Si je ne sais pas lire ce que tu m’as envoyé, je préfère te le signaler plutôt que d’afficher zéro.

## Tiens, et si tu tapes ton petit texte sans l’envoyer ?

Il y a quelque chose d’autre qui m’a interpellé en rouvrant le projet. Je te laisse jeter un petit coup d’œil à [mon fichier JavaScript](https://github.com/pH-7/ajax-character-counter/blob/master/ajax.js). Rassure-toi, tu vas bien vite en avoir fait le tour.

Dans cette version, à chaque événement `keyup` dans la zone de texte, mon code jQuery récupérait tout ce que tu avais tapé et l’envoyait à mon fichier PHP pour faire le calcul.

Tu sais ce que je lui envoyais lorsque tu arrivais au *f* de ton café ?

Déjà le *c*, le *a* et le *f*.

Et quand tu arrivais à la fin de ton article, qu’est-ce que je faisais ? Je lui renvoyais tout ton article. Alors que toi, tu voulais tout simplement savoir si tu avais encore de la place pour mettre un point d’interrogation !

Aujourd’hui, pour afficher ce petit chiffre, je peux très bien laisser ton texte chez toi. Essaie ceci dans la console de ton navigateur :

```js
const compteur = new Intl.Segmenter('fr', {
    granularity: 'grapheme'
});

for (const mot of ['caf\u00e9', 'cafe\u0301']) {
    console.log(mot.length, [...compteur.segment(mot)].length);
}
```

La première colonne, c’est la longueur que te donne JavaScript en unités UTF-16. Tu vas retrouver quatre et cinq. Avec [Intl.Segmenter](https://developer.mozilla.org/fr/docs/Web/JavaScript/Reference/Global_Objects/Intl/Segmenter), tu obtiens quatre et quatre dans la deuxième colonne.

Dans mon formulaire, je mettrais ce calcul sur l’événement `input` pour que tu puisses également coller ton texte avec ta souris. Puis, au moment où tu décides de me l’envoyer, je refais la vérification en PHP. Ça ne servirait pas à grand-chose de mettre une jolie limite de quatre graphèmes à gauche de ton écran si, à droite, tu te fais recaler dès que tu cliques sur le bouton.

Tu veux savoir par quoi je commencerais si je devais retravailler sur ce projet ? J’ouvrirais deux fois le formulaire. Je mettrais quatre caractères comme limite. J’introduirais le premier café à gauche, le deuxième à droite. J’enverrais les deux.

Et, tant que la personne qui vient de me programmer le formulaire est encore là, je lui demanderais de rester une petite seconde.

C’est chouette, les deux sont passés. Maintenant, si j’y ajoute un *s*, qu’est-ce que tu me dis ?

Si tu acceptes mes deux cafés au singulier et que tu les refuses tous les deux au pluriel, c’est bon. Je t’offre le tien !

---

Si tu as envie de reprendre [mon compteur PHP](https://github.com/pH-7/ajax-character-counter), ajoute un troisième essai avec un mot de chez toi. Et si les deux compteurs ne sont pas d’accord, viens me montrer ton exemple sur [ma chaîne en français](https://fr-youtube.ph7.me). Ça me plairait assez bien de voir ce que tu as trouvé !

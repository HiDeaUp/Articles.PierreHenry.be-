+++
title = "PHP m’a fermé la friterie à minuit. Tu m’expliques ça, toi ?"
slug = "canard-vendredi-minuit"
date = "2027-01-01T17:42:26+00:00"
draft = false
description = "Un petit canard jaune, un coup de fil et deux dates dans une boucle PHP. Comment une friterie ouverte jusqu’à 2 h du matin se retrouve-t-elle fermée dès minuit ?"
summary = "Le temps que tu ailles demander à tout le monde ce qu’il veut sur ses frites, mon site a fermé la friterie. Tu saurais me prêter ton canard deux petites secondes ?"
tags = ["PHP", "débogage", "rubber duck debugging", "horaires", "tests", "programmation"]
priority = true
priority_topics = ["tech"]
original_title = "De la routine à l'extraordinaire : le SECRET d'une vie PALPIPANTE"
source_youtube = "https://www.youtube.com/watch?v=kcDtM394n0U"
+++

« Dis, tu ne saurais pas me prendre une petite frite en passant ? »

Attends, je vais voir si c’est encore ouvert. Oui, bien sûr ! Avec quoi ?

« Attends, je vais demander. »

Tu reviens avec ta petite liste. Je me disais aussi… Une petite frite pour vous tous ?

Ah ben non, désolé, c’est fermé.

« Mais enfin, tu viens de me dire que c’était ouvert ! »

Eh bien oui. Seulement, quand tu m’as téléphoné, on était vendredi. Le temps que tu ailles demander ce que tout le monde voulait sur ses frites, on est déjà samedi.

Tu aurais pu me dire directement que tu voulais de la mayonnaise. :-)

## Il est minuit une

{{< figure src="/images/blog/vendredi-au-port.webp" alt="Au bord de l’eau, les lumières rouges, jaunes et blanches du port se reflètent dans la nuit." title="Tu vois les petites lumières de l’autre côté ?" caption="Laquelle s’éteint à minuit ? Si tu le sais rien qu’en regardant ma photo, tu es beaucoup plus fort que moi. – Photo de Pierre-Henry" >}}

Imagine que je me promène le long de l’eau, là où j’ai pris cette photo. Pour arriver chez toi, je passe devant une friterie.

De là où je suis, je vois très bien les lumières de l’autre côté. Pour te dire si le monsieur est encore occupé à faire des frites, par contre…

Ah, mais attends un petit peu. Imaginons que ce soit moi qui lui aie fait son site. J’ai mon GSM sur moi.

Pour les besoins de l’exercice, le patron ouvre une fois par semaine. Il commence le vendredi à 22 h et il termine à deux heures du matin. Laisse-lui son horaire un petit peu spécial, j’ai envie de te faire essayer quelque chose.

Quand tu ouvres sa page sur ton GSM, tu as une petite mention, *ouvert* ou *fermé*, juste au-dessus du numéro de téléphone.

À 23 h 59, je te dis que c’est ouvert.

À 0 h 01, je te dis que c’est fermé.

Entre-temps, me voilà devant la friterie. Il y a un monsieur derrière le comptoir qui est occupé à me préparer tes frites. J’hésite à lui montrer mon site.

## Tu as deux minutes à me consacrer ?

Je t’ai encore au téléphone ? Dis, toi qui voulais juste une petite frite, tu vas peut-être pouvoir me dépanner.

Tu veux bien m’écouter deux secondes ? Je vais t’expliquer comment je m’y suis pris pour te dire que c’était fermé.

Je regarde quel jour on est et je vais chercher tous les services qui commencent ce jour-là.

Pour chacun de ces services, je regarde si on se situe entre l’heure d’ouverture et l’heure de fermeture.

Alors ici, on est le samedi, donc je commence par laisser tomber tout ce qui a commencé le vendredi…

Ah !

Ben oui, évidemment.

Merci beaucoup. Tu peux raccrocher, j’ai trouvé !

Et dire que j’allais t’expliquer que j’avais déjà vidé mon cache, rafraîchi ma page et relancé mon serveur !

Dans [un passage de ma formation](https://youtube.com/watch?v=kcDtM394n0U&t=1541s), je t’explique un petit peu comment ça se passe entre développeurs. Tu es occupé à chercher, tu ne vois absolument pas où tu as fait ta bêtise. Tu appelles un collègue. Tu lui montres par où [passe ta requête](https://youtube.com/watch?v=kcDtM394n0U&t=1553s), où tu l’envoies, ce que tu vas en faire dans ta fonction, ce que tu retournes à l’utilisateur, etc.

Et là, [en lui expliquant ce que tu fais](https://youtube.com/watch?v=kcDtM394n0U&t=1566s), tu comprends pourquoi ça ne fonctionne pas.

Ça m’aurait quand même bien embêté de t’avoir fait venir jusque chez moi pour te dire, à peine arrivé, que tu pouvais déjà repartir.

Il y a d’ailleurs [un petit canard jaune](https://youtube.com/watch?v=kcDtM394n0U&t=1593s) qui peut te rendre exactement le même service. Si tu fais du développement informatique, tu as peut-être déjà eu l’occasion d’essayer le *rubber duck debugging*.

## Je te donne ma recette

Je t’ai préparé un petit exercice en PHP pour recommencer notre coup de téléphone autant de fois qu’on veut. Je vais d’abord te montrer ma version corrigée. Tu peux copier le programme dans un fichier `friterie.php` et l’exécuter avec `php friterie.php`.

J’ai même choisi la date. Ça m’ennuierait de devoir attendre vendredi prochain pour voir si ça fonctionne.

```php
<?php

$zone = new DateTimeZone('Europe/Brussels');

$services = [
    'vendredi soir' => [
        new DateTimeImmutable('2026-12-04 22:00', $zone),
        new DateTimeImmutable('2026-12-05 02:00', $zone),
    ],
];

function estOuvert(DateTimeImmutable $quand, array $services): bool
{
    foreach ($services as [$debut, $fin]) {
        if ($debut <= $quand && $quand < $fin) {
            return true;
        }
    }

    return false;
}

foreach ([
    '2026-12-04 21:59',
    '2026-12-04 22:00',
    '2026-12-04 23:59',
    '2026-12-05 00:01',
    '2026-12-05 01:59',
    '2026-12-05 02:00',
] as $date) {
    $instant = new DateTimeImmutable($date, $zone);
    echo $date, ' ', estOuvert($instant, $services)
        ? 'ouvert' : 'fermé', PHP_EOL;
}
```

```text
2026-12-04 21:59 fermé
2026-12-04 22:00 ouvert
2026-12-04 23:59 ouvert
2026-12-05 00:01 ouvert
2026-12-05 01:59 ouvert
2026-12-05 02:00 fermé
```

Tu as vu le temps que je viens de te faire gagner ? On vient de passer tout un vendredi soir ensemble et tu n’as même pas eu le temps d’éplucher une pomme de terre.

À 1 h 59, je te sers encore. À 2 h pile, c’est fermé. Dans mon exemple, je me suis arrangé avec le patron, il a vraiment envie de partir à deux heures. D’où le `<` devant `$fin`. À l’ouverture, par contre, tu peux déjà rentrer à 22 h pile.

Tu sais dans quel horaire je viens d’aller chercher la réponse à ta question du samedi à minuit une ?

Dans mon horaire du vendredi.

Le service a commencé le 4 décembre à 22 h. Regarde un peu ce que j’ai mis juste en dessous. Le 5 décembre à 2 h. J’ai fait tout l’effort d’écrire la date du samedi. Tu sais ce que je m’apprêtais à faire avant de lire ces deux lignes ?

Mettre toute la soirée à la poubelle parce qu’elle avait commencé la veille !

## Dis, tu veux bien me remettre mon erreur ?

Il y a un petit truc que j’adore faire quand je t’explique un bug. Quand je viens de l’enlever et que j’ai compris pourquoi ça fonctionnait, je me demande si je serais encore capable de te le remettre. Rajoute ceci à l’intérieur de la boucle qui parcourt les services, juste avant la comparaison des heures.

```php
if ($debut->format('Y-m-d') !== $quand->format('Y-m-d')) {
    continue;
}
```

Tu relances le petit programme.

```text
2026-12-04 21:59 fermé
2026-12-04 22:00 ouvert
2026-12-04 23:59 ouvert
2026-12-05 00:01 fermé
2026-12-05 01:59 fermé
2026-12-05 02:00 fermé
```

Tu te souviens de ta petite liste de sauces ? Tu viens de me la donner au mauvais moment.

Le samedi à minuit une, j’arrive sur mon service du vendredi. Il a démarré le 4, on est le 5. Avec mon `continue`, je passe directement au service suivant. Dans mon exemple, je n’en ai qu’un. Je sors donc de la boucle et je te réponds que c’est fermé.

Laisse mon erreur dans la boucle. Rajoute dans `$services` un deuxième service. Le samedi 5 décembre à midi jusqu’à quatorze heures, en 2026 également. Rajoute midi et quatorze heures à tes essais.

Il est minuit une. Avec mon erreur, le vendredi passe à la trappe. Est-ce que je vais trouver le samedi dans la liste ? Bien sûr que je vais le trouver ! À quelle heure commence-t-il ?

À midi. Je te conseille de ne pas m’attendre pour souper.

Je me vois bien faire la démonstration au patron. « Regardez, samedi à midi, c’est ouvert. À quatorze heures, c’est fermé. Vous êtes d’accord avec moi ? »

On vient de vérifier deux fois que ça fonctionne le samedi. Et on a toujours notre problème du samedi !

Tu mettrais où, toi, ton petit affichage pour me montrer le problème ?

Tu veux bien essayer de m’afficher le début du service que tu es en train de regarder, à l’intérieur du `foreach` ? Garde uniquement le 5 décembre à minuit une dans la liste de tes essais. J’ai laissé les deux services, celui du vendredi soir et celui du samedi midi.

`echo $debut->format('d/m H:i'), PHP_EOL;`

Si tu mets ça juste avant la comparaison des heures, tu vas voir uniquement `05/12 12:00`. Tiens, il est passé où, mon vendredi soir ?

Remonte ton affichage de trois lignes, juste **avant** le premier `if`, celui qui contient le `continue`.

Cette fois-ci, tu vois d’abord `04/12 22:00`, puis `05/12 12:00`. Tu l’avais donc bien, ton vendredi soir. Entre les deux endroits où tu as mis ton affichage, je me suis arrangé pour le faire disparaître.

Tu vois pourquoi j’aurais bien aimé que tu aies mis ton petit canard avant le `if` ?

## Tu veux que je pose la question à qui ?

Je me vois très bien en train de t’expliquer que les deux services sont dans ma base de données. Toi, tu es occupé à manger tes frites. Tu vas peut-être tout simplement me demander quand a commencé le service du monsieur qui me les a préparées.

« Vendredi, à dix heures du soir. »

Ah oui, tiens. Tu vois que je suis encore occupé à te parler du vendredi. Ça faisait déjà quelques lignes que je ne lui avais plus laissé l’occasion d’intervenir, à celui-là.

Tu as envie d’essayer ? Il y a une chose que je te demanderais de me faire à voix haute. Tu veux bien terminer ceci ?

« Le samedi, je peux laisser tomber tout ce qui a commencé le vendredi parce que… »

Parce que quoi ?

Dans la vidéo, je fais une petite parenthèse pour les développeurs et puis [je reviens à toi](https://youtube.com/watch?v=kcDtM394n0U&t=1603s). Tu n’as peut-être jamais écrit une ligne de PHP de ta vie. Je te propose d’essayer devant ton miroir. D’ailleurs, tu vas pouvoir m’aider une deuxième fois.

La semaine suivante, le patron me demande de lui rajouter un récapitulatif de ses ventes du samedi.

Tu as toujours le ticket de caisse que je t’ai laissé avec tes frites ? Tu veux bien regarder la date de l’achat ?

Samedi 5 décembre à 0 h 01.

Me voilà son premier client du samedi. Et si personne ne vient après moi, je suis aussi son dernier client du vendredi soir. Tu me mets où, toi ?

Tu sais ce que j’ai failli faire ? Je viens de passer tout ce temps à retrouver le service du vendredi soir. J’étais tout content, j’allais pouvoir me resservir de ma petite fonction pour le récapitulatif.

Seulement, si je veux savoir combien j’ai dépensé le 5, je vais compter tes frites dans mes dépenses du 5. Le patron, lui, aimerait peut-être bien retrouver ma commande en faisant la caisse du vendredi soir. On a chacun un exemplaire du même ticket. Ça m’embêterait que tu aies été me changer la date sur le mien.

« Dis, tu ne saurais pas le lui demander ? »

Ben oui. Tu sais ce que j’ai fait tout à l’heure, tout content d’avoir trouvé mon erreur ? Je t’ai dit que tu pouvais raccrocher.

Je voudrais quand même essayer de poser la question au patron et, pour une fois, le laisser terminer sa phrase. « Moi, quand je fais ma caisse le samedi… » Tu vois qu’il me manque un petit morceau ? Il me manque ce qu’il va me raconter après le *samedi*.

Ah, au fait, tu sais ce que je viens de retrouver dans ma poche ?

Ta petite liste. J’ai pris un pot de mayonnaise en plus.

Je viens de me rendre compte qu’on n’a toujours rien commandé pour le canard. :-)

---

Si tu as [mon livre](https://livre.ph7.me) sous la main et que tu ne trouves pas de canard, pose-le debout sur ton bureau. À quel mot de ta phrase t’es-tu interrompu ? Tu veux bien [me mettre le début de ta phrase sous la vidéo](https://youtube.com/watch?v=kcDtM394n0U) ? Et si tu préfères faire l’expérience en te promenant, je te laisse [mon autre exercice en PHP](/blog/php-trim-sans-regarder/). Tu peux déjà fermer ton ordinateur.

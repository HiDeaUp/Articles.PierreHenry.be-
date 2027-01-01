+++
title = "Je t’avais demandé d’enlever le forum de Dolphin. Il est où, mon PDF ?"
slug = "dolphin-forum-groupes-piece-jointe"
date = "2027-01-01T09:48:00+00:00"
draft = false
description = "Dans Dolphin 7.4.2, le groupe garde le nom du PDF et le forum héberge le fichier. Une requête SQL et un test avant de remplacer Orca."
summary = "Le groupe de randonnée est toujours là. Je retrouve le message, le nom du fichier et même sa taille. Pour la balade de dimanche, tu veux bien me renvoyer le plan ?"
tags = ["BoonEx Dolphin", "Orca", "PHP", "SQL", "migration", "logiciel libre"]
priority = true
priority_topics = ["tech"]
+++

Dis, tu veux bien me renvoyer le petit PDF que tu avais mis sur le forum ?

« Lequel ? »

Ben, celui où tu nous expliquais par où passer pour la balade de dimanche.

« Ah oui, le plan ! Mais dis, Pierre-Henry, tu m’avais demandé de l’enlever, le forum. »

Oui, enfin, je t’avais demandé d’enlever le forum du site. Le plan, je l’avais mis dans **le groupe de randonnée**.

On fait comment, maintenant ? On se donne rendez-vous où, dimanche ?

## Tu te souviens d’Orca ?

En relisant un de mes vieux brouillons sur 01Script, je me suis rappelé les petits noms que BoonEx donnait à ses logiciels. À l’époque, je travaillais beaucoup avec Dolphin. C’était un logiciel écrit en PHP qui te permettait, entre autres, de créer ton propre réseau social.

Dans ce fameux brouillon, je te parlais de Ray, pour le chat, et d’Orca, pour le forum. Dans mes notes, je racontais qu’on pouvait à l’époque les installer séparément. Tiens, je me demande si tu te souviens encore de ces noms-là ?

En relisant ça, je me suis demandé ce que je ferais si tu me disais aujourd’hui :

« Tiens, j’ai trouvé un autre forum qui me plaît beaucoup mieux. Tu saurais me remplacer celui de Dolphin ? Ah oui, au fait, les groupes, ça fonctionne très bien. Tu me les laisses, hein ! »

Et voilà comment je me retrouve à chercher un plan de randonnée que je viens d’inventer pour t’expliquer mon petit problème.

{{< figure src="/images/blog/plan-balade-dimanche.webp" alt="Une haute tige au premier plan et, en contrebas, de l’eau entourée de collines sous les nuages." title="Je vois très bien où on va. On y descend par où ?" caption="Je vois très bien où on va. On y descend par où ? – Photo de Pierre-Henry" >}}

## Je te l’ai même retrouvé dans la base de données !

Si tu me dis que ton plan est dans le groupe, je vais tout naturellement commencer par fouiller dans les tables du groupe.

Je te propose de regarder avec moi le code de Dolphin que BoonEx a publié sur GitHub. Dans [la configuration du forum](https://github.com/boonex/dolphin.pro/blob/9f403c67c005828ff74c9490d86bf00ec3aafcbb/modules/boonex/forum/install/config.php#L16-L27), tu retrouves le nom `BxOrca`. Le module indique qu’il est compatible avec Dolphin 7.4.2. Je m’en tiens ici à cette copie du code.

Pour le chat, si le nom de Ray te dit encore quelque chose, amuse-toi à suivre [l’appel à `getApplicationContent`](https://github.com/boonex/dolphin.pro/blob/9f403c67c005828ff74c9490d86bf00ec3aafcbb/modules/boonex/chat/classes/BxChatModule.php#L26-L33). Tu vas retrouver [le répertoire de Ray](https://github.com/boonex/dolphin.pro/blob/9f403c67c005828ff74c9490d86bf00ec3aafcbb/flash/modules/global/inc/header.inc.php#L35-L41) sous le nom de `flash/`. La fonction [vérifie même si le chat est installé et activé](https://github.com/boonex/dolphin.pro/blob/9f403c67c005828ff74c9490d86bf00ec3aafcbb/flash/modules/global/inc/content.inc.php#L168-L181) avant d’aller plus loin.

Revenons à notre balade. Tu as publié ton message dans la discussion du groupe. Pour les besoins de notre petit exercice, je vais lui donner le numéro 42.

Petite précision si tu comptes faire le ménage. Garde une sauvegarde des fichiers et de la base avant de faire tes essais. La [désinstallation du module Groupes](https://github.com/boonex/dolphin.pro/blob/9f403c67c005828ff74c9490d86bf00ec3aafcbb/modules/boonex/groups/install/sql/uninstall.sql#L20-L30) supprime entre autres la table des pièces jointes.

Sur une copie locale de la base de données, avec le préfixe d’origine `bx_groups_`, voici la requête que tu peux essayer en remplaçant 42 par le numéro de ton message.

```sql
SELECT post_id, att_name, att_hash
FROM bx_groups_forum_attachments
WHERE post_id = 42
ORDER BY att_hash;
```

Tu retrouves dans [la table des pièces jointes du groupe](https://github.com/boonex/dolphin.pro/blob/9f403c67c005828ff74c9490d86bf00ec3aafcbb/modules/boonex/groups/install/sql/install.sql#L263-L273) le nom que j’ai choisi pour l’exemple, `sortie.pdf`. Chouette ! À côté, dans `att_hash`, tu as, par exemple, `abC2345678`.

Je t’avoue qu’en lisant `att_hash`, j’aurais bien été tenté de calculer une empreinte du PDF. Dolphin tire dix caractères au hasard et vérifie si l’identifiant est déjà pris. [Voilà comment Dolphin génère ce nom](https://github.com/boonex/dolphin.pro/blob/9f403c67c005828ff74c9490d86bf00ec3aafcbb/modules/boonex/forum/classes/DbForum.php#L981-L995).

Tu veux bien me garder ce C majuscule ? On va en avoir besoin tout à l’heure.

## a, ab, abC… Tu en as encore pour longtemps ?

Pour savoir où aller chercher ce fameux PDF, j’ai été voir comment Dolphin s’y prenait lui-même lorsqu’on lui demandait un export des données d’un membre.

Dans [le code qui s’occupe de l’export des groupes](https://github.com/boonex/dolphin.pro/blob/9f403c67c005828ff74c9490d86bf00ec3aafcbb/modules/boonex/groups/classes/BxGroupsExport.php#L59-L77), tu peux lire ceci.

```php
$this->_sFilesBaseDir = 'modules/boonex/forum/data/attachments/';
```

Ah ben tiens ! Tu veux bien relire le nom du répertoire juste après `boonex/` ?

Je suis occupé à exporter les données du membre qui a publié le plan dans le groupe et me voilà dans le répertoire du forum !

La petite fonction `_getFilePath` prend le premier caractère de l’identifiant, puis les deux premiers, puis les trois premiers. Elle rajoute enfin l’identifiant en entier.

Pour ton fichier, ça donne ceci, à partir de la racine du site.

```text
modules/boonex/forum/data/attachments/a/ab/abC/abC2345678
```

Imagine que tu aies copié les tables du groupe et que tu aies laissé le répertoire du forum sur l’ancien serveur. Tu peux très bien me montrer le nom de mon PDF, sa taille, le message auquel il était attaché et même l’heure à laquelle tu l’as envoyé. Et moi, je suis toujours aussi embêté pour retrouver mon chemin dimanche matin !

## Et si c’était uniquement l’export qui faisait ça ?

Si tu me dis que ça fait des années que tu n’as plus demandé un export, je veux bien te croire. Par contre, le petit plan, tu l’as téléchargé hier.

Alors, je suis allé voir ce qui se passait quand je cliquais sur ta pièce jointe.

[Le forum du groupe](https://github.com/boonex/dolphin.pro/blob/9f403c67c005828ff74c9490d86bf00ec3aafcbb/modules/boonex/forum/integrations/groups/config.php#L9-L13) charge la configuration commune du forum et fixe le préfixe des tables en `bx_groups_`. Pour les fichiers, il garde [le répertoire commun](https://github.com/boonex/dolphin.pro/blob/9f403c67c005828ff74c9490d86bf00ec3aafcbb/modules/boonex/forum/integrations/base/config.php#L16-L44). Quand je clique, [la méthode de téléchargement](https://github.com/boonex/dolphin.pro/blob/9f403c67c005828ff74c9490d86bf00ec3aafcbb/modules/boonex/forum/classes/Forum.php#L2288-L2315) vérifie les droits d’accès et va lire le fichier. Et là, tiens, tu vas reconnaître [mes trois petits sous-répertoires](https://github.com/boonex/dolphin.pro/blob/9f403c67c005828ff74c9490d86bf00ec3aafcbb/modules/boonex/forum/inc/util.inc.php#L277-L280).

Maintenant, si tu veux bien, retourne dans [la configuration du module Groupes](https://github.com/boonex/dolphin.pro/blob/9f403c67c005828ff74c9490d86bf00ec3aafcbb/modules/boonex/groups/install/config.php#L79-L84). À la ligne 81, dans la liste des dépendances, tu t’attends à trouver quoi ?

Moi, à ce stade-ci, j’aurais mis ma main au feu que j’allais y trouver le forum.

```php
'dependencies' => array(
),
```

Tu comprends pourquoi j’ai préféré aller rechercher ton fichier ?

## Tu veux bien choisir le fichier toi-même ?

Je te demanderais de me rendre un petit service avant de toucher à quoi que ce soit. Prends une pièce jointe dans un groupe que tu comptes conserver. Télécharge-la avec ton compte de membre et mets-la de côté. Si tu as publié le message, demande aussi un export de tes données. Cherche le PDF dans l’archive et garde-la précieusement.

Sur une copie isolée du site, fais le changement que tu avais prévu. Pour simuler le départ de l’ancien forum, vérifie que la copie se débrouille toute seule, même quand elle n’a plus accès à l’ancien répertoire des pièces jointes. Retourne dans le groupe, ouvre le même message et télécharge à nouveau le fichier. Compare les deux fichiers octet par octet. Refais ton export et ouvre la deuxième archive. Tu y retrouves bien le même plan ?

Tu sais pourquoi je tiens tant à ce que ce soit toi qui choisisses la pièce jointe ? Si tu me laisses faire, je vais créer une discussion sur le nouveau forum, y joindre un joli petit PDF, le télécharger et te dire que tout fonctionne à merveille. Et puis tu vas me demander le tien. Ah bon, tu voulais celui de la semaine passée ?

---

J’avais raconté sur [PierreWriter ce que j’avais appris en travaillant avec Dolphin](https://pierrewriter.com/2026/12/01/dolphin-2026-independance-numerique/). Si tu as encore un de ces sites sous la main, je serais curieux de savoir ce que tu as retrouvé dans le répertoire du forum. Et si, par hasard, tu as retrouvé mon plan, tu veux bien me dire par où on descend jusqu’à l’eau ?

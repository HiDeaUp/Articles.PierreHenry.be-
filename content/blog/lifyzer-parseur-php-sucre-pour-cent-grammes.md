+++
title = "Mon parseur PHP a gardé le sucre. Où sont passés les 100 g ?"
slug = "lifyzer-parseur-php-sucre-pour-cent-grammes"
date = "2026-12-29T23:16:09+00:00"
draft = false
description = "En rouvrant le code de Lifyzer, je passe de mes nuits à programmer à Dublin à une question sur la quantité de sucres dans une portion de 50 g."
summary = "Derrière le petit bip du scanner, deux tableaux PHP. Je te montre où regarder dans mon code pour comprendre ce que le chiffre veut dire."
tags = ["PHP", "Lifyzer", "Swift", "développement mobile", "open source"]
priority = true
priority_topics = ["tech"]
original_title = "Comment (et pourquoi) construire un projet d’apprentissage (c’est la nouvelle école)"
source_medium = "https://medium.com/@phenrysay/edbbe98e938b"
source_youtube = "https://www.youtube.com/watch?v=4g_GdxZbcVM"
+++

Quand je te dis que je passais une nuit blanche par semaine au Starbucks à Dublin, tu te demandes peut-être un petit peu ce que je pouvais bien fabriquer là toute la nuit.

Eh bien, entre autres, je m’occupais du sucre.

Tu vas me dire que pour quelqu’un qui est installé dans un Starbucks, c’est assez logique.

Seulement, le sucre qui m’intéressait se trouvait dans un fichier CSV. Et si tu programmes un petit peu en PHP, je vais même te montrer l’endroit exact où il passe. Il m’a fallu un petit temps pour le retrouver moi-même, d’ailleurs !

À l’époque, je développais **Lifyzer**, une application qui te permettait de scanner un produit alimentaire. Du côté de St Stephen’s Green, il y avait un Starbucks ouvert vingt-quatre heures sur vingt-quatre. Qu’est-ce que j’ai pu passer comme temps dans ce café ! Il a fermé depuis. Le code, lui, est toujours là. Et tu peux aller fouiner dedans tant que tu veux, je l’ai mis en open source.

{{< figure src="/images/blog/lifyzer-parseur-php-sucre-pour-cent-grammes.webp" alt="Deux morceaux de fromage et un couteau sur une assiette, au milieu de la table." title="Tu en as pris combien, de fromage ?" caption="Tu en as pris combien, de fromage ? – Photo de Pierre-Henry" >}}

## Tu vois les deux morceaux de fromage ?

Juste pour s’amuser, imaginons que tu aies l’emballage de l’un de ces deux fromages. Tu le retournes, tu scannes le code-barres et tu aimerais bien savoir ce qu’il y a dedans.

Toi, tu as fait un petit bip, c’est terminé. De mon côté, j’ai encore une petite question. Je vais chercher ça où, moi ?

Tiens, ouvre [mon convertisseur en PHP](https://github.com/Lifyzer/Data-Parser-System/blob/main/src/Parser/Converter.php#L189-L220). Tu descends jusqu’à la méthode `replaceKeys`. Tu vas voir deux tableaux, l’un en dessous de l’autre.

Dans le premier, tu as `code`. Dans le deuxième, à la même position, tu as `DbColumn::BARCODE`. Un peu plus bas, tu as `sugars_100g`. Et en face, si tu veux, dans l’autre tableau, tu trouves `DbColumn::SUGAR`.

Fais défiler la page jusqu’à ce que le premier tableau disparaisse de ton écran. Tu vois ce qui m’ennuie un petit peu ici ?

D’ailleurs, comme c’est moi qui ai écrit le code, je peux me permettre de le critiquer, hein !

Si je te montre uniquement [la colonne que j’avais appelée `sugar`](https://github.com/Lifyzer/Data-Parser-System/blob/main/src/Parser/DbProductColumns.php), avec la valeur 2 dedans, qu’est-ce que tu vas m’afficher sur ton téléphone ? Deux grammes dans le morceau que tu as dans ton assiette ? Dans tout l’emballage ? Pour cent grammes ?

Tout à coup, tu as quand même assez bien envie de retourner voir comment s’appelait la colonne au départ !

## Ah, le « 100 g », il était quand même bien utile

Prenons un chiffre tout à fait fictif. Ce sera plus facile. Deux grammes de sucres pour cent grammes de produit. Tu en prends cinquante grammes. Tu as donc un gramme de sucres dans ta portion.

Et maintenant, tu me dis que le calcul est super facile. Oui, tout à fait. Seulement, si je te passe le chiffre 2 et que j’ai oublié de te dire à quoi il se rapporte, tu peux être le meilleur développeur du monde, je te souhaite bien du plaisir pour retrouver mon gramme !

Tu peux même faire un autre petit exercice. Retourne dans le fichier et regarde la ligne de `generateData` où j’appelle `replaceKeys`. Qu’est-ce que je lui passe comme paramètre ? Le nom de la colonne. Et qu’est-ce que je mets de l’autre côté du signe égal ? La valeur que j’ai lue, si elle est bien là.

Je pourrais te demander de passer l’après-midi à améliorer la méthode qui change les noms des colonnes. Je serais déjà très content si, en fin d’après-midi, tu pouvais me montrer où tu as conservé l’information qui nous permet de faire le calcul pour les cinquante grammes.

D’ailleurs, si je reconstruisais cette petite partie aujourd’hui, j’aurais bien envie de commencer par écrire un test avec toi. Tu me donnes deux portions différentes du même produit et tu me demandes combien il y a de sucres dans chacune d’elles. Je te laisse choisir les quantités.

Pour une portion de 50 g, tu dois trouver 1 g. Pour 150 g, tu dois trouver 3 g. Et si tu n’as pas reçu la quantité de sucres dans le fichier de départ, qu’est-ce que tu vas afficher ?

Pour le troisième test, essaie donc de comparer deux fiches. Sur la première, la quantité de sucres est renseignée à zéro. Pour la deuxième, je ne t’ai rien communiqué du tout. J’aimerais quand même bien que tu puisses faire la différence entre les deux quand tu prends ton téléphone. Sinon, pour te proposer un produit sans sucres, il me suffirait d’effacer une case dans mon fichier CSV !

## Et moi qui voulais développer une application mobile…

Je trouve ça assez amusant parce que, quand je te raconte que j’ai développé une application pour iPhone, tu t’attends probablement à ce que je te montre du Swift. Et nous voilà tous les deux occupés à nous balader dans du code PHP, à regarder ce qu’est devenue une colonne d’un fichier CSV.

Pour Lifyzer, j’ai également programmé en Java pour Android. Il y avait également les API, mon CMS en PHP et, ma foi, mon fameux parseur. J’ai écrit pas mal de tests unitaires. Et quand je retourne dans le code, tiens, voilà un objet valeur, voilà comment j’avais déclaré mes types à l’époque… Il y a des choses qui me font encore énormément plaisir à revoir et d’autres que j’écrirais différemment aujourd’hui.

Si tu me demandes combien de temps il faut pour apprendre tout ça avant de faire ta première application, ma foi, ça risque de te décourager un petit peu.

Par contre, si tu me demandes ce qu’il te faut pour démarrer, j’aurais bien envie de te dire de retourner l’emballage de ce que tu es en train de manger. Choisis une seule ligne. Est-ce que tu arriverais à la faire apparaître correctement sur ton écran ?

Tu vas avoir des questions. À mon avis, tu vas même en avoir auxquelles je n’ai jamais pensé. C’est ça qui est chouette !

C’est un peu comme si je te proposais d’aller acheter des pommes ou d’apprendre à planter un pommier. Pour ce soir, si tu as faim, je te conseille quand même d’aller acheter tes pommes. Pour apprendre à jardiner, par contre, tu vas vite avoir fait le tour du rayon fruits et légumes !

Si tu trouves que je me suis compliqué la vie avec mes deux tableaux, tu as probablement tout à fait raison. Montre-moi comment tu t’y prendrais dans [le projet Lifyzer](https://github.com/Lifyzer/Data-Parser-System). Pour une fois que tu peux me montrer mon propre code et me dire « Tiens, Pierre-Henry, tu te souviens pourquoi tu as fait ça ? », profites-en !

Je te montre d’autres projets sur [ma chaîne en français](https://fr-youtube.ph7.me).

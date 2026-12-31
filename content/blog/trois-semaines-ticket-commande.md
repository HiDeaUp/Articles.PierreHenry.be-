+++
title = "Ça fait trois semaines que je suis ici. Tu veux que je t’explique le logiciel ?"
slug = "trois-semaines-ticket-commande"
date = "2026-12-31T00:56:07+00:00"
draft = false
description = "Le développeur qui connaissait le produit s’en va. Je me donne trente minutes pour suivre une commande de burrito du téléphone à la caisse."
summary = "Mon collègue a passé cinq ans et demi sur le produit. Le prochain développeur va venir me poser ses questions. Par quelle flèche commencer ?"
tags = ["développement logiciel", "transmission", "historique Git", "prise de notes", "apprentissage"]
priority = true
priority_topics = ["tech"]
original_title = "Comprendre l'incompréhensible"
source_youtube = "https://www.youtube.com/watch?v=CdviP83ocsk"
+++

Il y a quand même quelque chose d’assez comique. Je suis en train de faire une vidéo pour t’expliquer comment je m’y prends pour comprendre un logiciel sur lequel je n’ai jamais travaillé. Et au beau milieu de la vidéo, je bloque.

Je suis en train de te dire que j’adore me prélasser dans un jacuzzi. Et si, par la même occasion, je peux réfléchir à un problème informatique, pourquoi ne pas joindre…

Joindre quoi, encore ?

Et là, je suis occupé à te sortir toutes sortes de combinaisons assez folkloriques. Je te demande même d’attendre un petit peu, le temps que j’aille voir dans mes notes.

Ah voilà ! **Joindre l’utile à l’agréable !**

Maintenant, imagine que la personne qui te demande de patienter parce qu’elle n’arrive pas à retrouver une expression en français, c’est celle à qui tu vas demander, dans quelques jours, de t’expliquer le fonctionnement du système de commandes de tes restaurants.

Eh bien, pour la petite histoire, cette personne-là, c’était moi.

## Tu commandes un burrito sur ton téléphone

À l’époque où je t’ai fait cet enregistrement, ça faisait à peu près trois semaines que j’avais commencé à travailler comme développeur senior dans une société qui s’occupait, entre autres, des applications d’une chaîne de restaurants spécialisés dans les burritos.

Alors, toi, tu as faim. Tu prends ton téléphone, tu choisis ce que tu as envie de manger et tu passes ta commande.

De mon côté, j’ai déjà un petit peu plus de boulot si je veux t’expliquer ce qui vient de se passer.

Il y a l’application que tu as utilisée. Dans le restaurant, il y a une tablette sur laquelle on reçoit le ticket de ta commande. Et puis il y a le système de caisse du restaurant, le fameux POS, le *point of sale*. Ta commande doit également s’y retrouver, avec celles des autres clients.

Tu vois, je peux très bien te dessiner tout ça sur une feuille de papier. Je peux même le faire le tout premier jour où je rentre dans la société, pour autant que tu m’aies donné ces quelques informations.

Par contre, si au moment où je trace une flèche entre deux de ces éléments tu m’arrêtes et tu me demandes comment je sais que ça se passe dans ce sens-là, eh bien là, on va éventuellement devoir reprendre un petit café ensemble.

{{< figure src="/images/blog/trois-semaines-ticket-commande.webp" alt="Mon portable fermé sur une table en bois à côté d’un petit pot de bambous dans un café." title="Mon portable sur la table du café. Par où commencerais-tu pour retrouver la commande ?" caption="Mon portable sur la table du café. Par où commencerais-tu pour retrouver la commande ? – Photo de Pierre-Henry" >}}

## Le nouveau va pouvoir demander au nouveau

Le développeur qui connaissait le produit sur le bout des doigts travaillait dans la société depuis cinq ans et demi. Une semaine après mon arrivée, il a remis sa démission.

Il y avait bien d’autres développeurs dans la société. Seulement, ils travaillaient sur d’autres produits. Et le collègue qui allait s’en aller avait encore toute une série de choses à terminer, entre autres des versions des applications à préparer.

Alors, bien évidemment, je lui posais des questions quand j’en avais la possibilité.

Et puis, tu sais à quoi je pensais ? À la personne qui allait arriver pour le remplacer.

Si tu es cette personne-là, que tu rentres dans le bureau et que tu demandes qui peut t’expliquer un petit peu comment tout ça fonctionne, il y a de fortes chances pour qu’on te dise de venir me trouver.

Chouette ! Viens t’asseoir à côté de moi. Ça fait trois semaines que je suis ici. Qu’est-ce que tu veux savoir ?

## Donne-moi une demi-heure pour cette flèche-là

Je me donnais, par exemple, trente minutes pour retrouver dans le code la raison pour laquelle une chose se faisait d’une certaine manière. Je mettais mon minuteur en route. Et j’étais parti jouer à l’archéologue.

Pour te donner une idée de ce que je veux dire, reprenons ta commande. Je vais te proposer une petite expérience que tu peux faire avec ton propre logiciel.

Tu viens de me montrer le ticket sur la tablette. Je voudrais savoir d’où vient le numéro que je lis sur ce ticket.

Tu vas peut-être me dire que c’est le numéro de la commande.

Oui, ça, je m’en doutais un petit peu ! Ma question, c’est de savoir **qui lui a donné ce numéro**.

Est-ce que je le connais déjà quand je te confirme ta commande sur ton téléphone ? Est-ce qu’il me faut une réponse de la caisse pour pouvoir te le communiquer ? Et si tu me téléphones au restaurant en me donnant ce numéro-là, est-ce que la personne qui décroche sait retrouver ta commande avec ce que tu viens de lui donner ?

Remarque que je ne t’ai toujours pas dit comment on avait implémenté ça dans la société. Si je te donne directement la réponse, tu vas avoir tendance à aller la rechercher dans ton application à toi. Et tu as peut-être fait ça tout à fait différemment de nous !

Ce qui m’intéresse, si on est tous les deux devant ton écran, c’est que tu me montres l’endroit où, pour la toute première fois, tu vois apparaître ce numéro. Et si, à cet endroit-là, tu me montres que tu l’as reçu de quelqu’un d’autre, eh bien, on va aller dire bonjour à ce quelqu’un d’autre !

## Tu peux remonter encore un petit peu ?

J’allais revoir les anciennes notes. Je regardais l’historique des commits, c’est-à-dire les modifications successives qu’on avait apportées au code. Ce qui est assez amusant, quand tu fais ça, c’est que tu peux te retrouver à lire du code que tu n’aurais jamais eu l’idée d’écrire toi-même.

Et là, tu as évidemment ta petite idée sur la manière dont tu aurais fait ça beaucoup plus simplement.

Tiens, allons voir un petit peu comment c’était avant.

Ah ben, c’est comique, c’est exactement comme ça que j’aurais fait !

Si ça t’arrive, va quand même voir la modification suivante avant de remettre en place ce qu’on s’est donné la peine d’enlever. Qu’est-ce qu’on a dû modifier en même temps ? Est-ce qu’il y avait une explication dans les notes de l’époque ? Qui était là à ce moment-là ?

C’est d’ailleurs une des choses que je voulais te partager dans cette vidéo. Tu vas parfois éliminer d’office quelqu’un en te disant qu’il ne va certainement pas pouvoir t’aider. Il ne travaille même pas sur le produit.

Si je te demande à toi qui es derrière la caisse de m’expliquer mon code, on risque effectivement de passer un assez mauvais après-midi tous les deux.

Par contre, si je te demande ce que tu me fais répéter quand je te téléphone pour retrouver ma commande, tu vas pouvoir me répondre beaucoup plus rapidement que moi. Et il y a quand même quelque chose d’assez extraordinaire. Ça fait une demi-heure que je suis occupé à chercher un numéro. Tu vas peut-être me dire que la première chose que tu me demandes, c’est dans quel restaurant j’ai commandé !

## Et après les trente minutes ?

Si tu veux, je vais te montrer le genre de note que tu peux laisser à la personne qui va te succéder. Imaginons qu’on ait retrouvé le numéro sur le ticket et dans le message reçu par la tablette. On a même retrouvé le morceau de code qui recopie le numéro du message sur le ticket.

Je serais bien ennuyé d’écrire dans mes notes que j’ai trouvé d’où vient ce numéro. J’ai trouvé où on l’a recopié !

Alors, à côté de la flèche, j’indiquerais le nom du fichier et de la fonction qui font la copie. Je mettrais un lien vers la modification que j’ai été lire. Et juste à côté, je laisserais ma question. Est-ce que celui qui m’a envoyé le message a lui-même attribué le numéro ?

Tu peux faire le test avec un de tes collègues. Donne-lui ta feuille. Est-ce qu’il va passer les trente prochaines minutes à refaire exactement la même recherche que toi ?

Si je n’ai pas trouvé, qu’est-ce que je vais bien pouvoir raconter à mon collègue quand j’aurai l’occasion de l’attraper entre deux préparations de versions ?

Je peux lui demander de m’expliquer le système de commandes. Tu sais comme moi le temps que ça va prendre. D’ailleurs, je suis assez curieux de savoir par où il va commencer.

Ou alors je peux lui montrer mon petit dessin, lui indiquer jusqu’où j’ai été, lui montrer la modification que j’ai retrouvée et lui demander pourquoi je n’arrive plus à suivre ma commande à partir de cet endroit-là.

S’il me dit que je suis occupé à regarder le mauvais programme depuis une demi-heure, eh bien, je suis déjà excessivement content de le savoir !

Je prenais beaucoup de notes. Sur mon ordinateur, j’utilisais entre autres Bear. Et il m’arrivait également, quand j’étais occupé à marcher et que je voulais vite me rappeler quelque chose, d’enregistrer une petite note vocale avec ma montre.

Tu vois, j’ai fini par retrouver l’expression « joindre l’utile à l’agréable ». J’aurais très bien pu te dire que ça allait me revenir, terminer la vidéo et passer à autre chose.

Et toi, de ton côté, tu serais éventuellement toujours occupé à attendre que je termine ma phrase.

C’est un petit peu ce qui me préoccupait avec le développeur qui allait venir s’asseoir à côté de moi. Si je lui dis que j’ai déjà vu ça quelque part, que je sais très bien comment ça fonctionne et qu’il faut simplement que ça me revienne, il va être bien avancé !

Si tu étais à sa place, tu sais ce que j’aimerais pouvoir te dire ?

Tiens, prends le bic. Dessine-moi un petit peu comment tu penses que ta commande arrive sur cette tablette.

Et avant que tu ne me demandes si tu as le droit de regarder dans mes notes, je vais quand même te dire quelque chose. Tu as eu la gentillesse de patienter pendant que j’allais rechercher une bête expression en français dans les miennes. Je peux quand même bien te les prêter pour que tu retrouves ton burrito !

---

Sur [ma chaîne en français](https://fr-youtube.ph7.me), je te laisse le plaisir de me voir chercher mes mots. Et toi, si tu devais passer la main demain, quelle est la première chose que tu prendrais le temps de montrer à ton remplaçant ?

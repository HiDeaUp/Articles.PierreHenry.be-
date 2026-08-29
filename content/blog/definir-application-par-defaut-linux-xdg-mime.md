+++
title = "Définir une application par défaut sous Linux avec xdg-mime"
slug = "definir-application-par-defaut-linux-xdg-mime"
date = "2012-01-21T16:17:13+01:00"
draft = false
description = "Comment identifier et changer l’application Linux associée à un type de fichier avec xdg-mime, sans modifier un fichier système en tant que root."
summary = "Le bureau Linux associe les applications aux types MIME. xdg-mime permet d’identifier le type, choisir son gestionnaire et vérifier le résultat."
tags = ["Linux", "Ubuntu", "xdg-mime", "types MIME", "applications", "ligne de commande"]
priority = true
priority_topics = ["tech"]
original_title = "Comment définir un programme par défaut sous Ubuntu"
source_01script = "https://01script.com/comment-changer-un-programme-par-defaut-ubuntu/"
+++

Mon article original modifiait `/etc/gnome/defaults.list` avec un éditeur lancé en tant que root. Cette méthode dépendait d’une ancienne configuration d’Ubuntu et pouvait être annulée par une mise à jour.

Je change maintenant cette association au niveau de mon compte avec `xdg-mime`. J’utilise ainsi le système d’association des types MIME au lieu de modifier un fichier de la distribution.

## Identifier le type MIME

Le bureau Linux choisit une application à partir du type MIME du fichier, pas uniquement de son extension.

Je commence avec un fichier réel :

```bash
xdg-mime query filetype ./notes.txt
```

Pour un fichier texte, le résultat sera souvent :

```text
text/plain
```

Je ne suppose pas que chaque fichier Markdown, image ou archive possède le même type sur tous les systèmes. Je vérifie un fichier que je veux réellement ouvrir.

## Vérifier le gestionnaire actuel

Je peux ensuite demander quelle entrée de bureau gère ce type MIME :

```bash
xdg-mime query default text/plain
```

La commande retourne un identifiant comme `org.gnome.TextEditor.desktop` ou `geany.desktop`. Un fichier `.desktop` décrit comment lancer une application graphique installée et quels types de fichiers elle prend en charge.

## Trouver le fichier desktop de l’application

Si je ne connais pas cet identifiant, je cherche dans les répertoires habituels. Pour Geany, par exemple :

```bash
find /usr/share/applications ~/.local/share/applications \
  -iname '*geany*.desktop' 2>/dev/null
```

L’identifiant donné à `xdg-mime` correspond normalement au nom du fichier, pas à son chemin complet.

## Choisir l’application et vérifier le résultat

Pour ouvrir les fichiers texte avec Geany :

```bash
xdg-mime default geany.desktop text/plain
xdg-mime query default text/plain
```

J’exécute ces commandes dans ma session graphique et sans `sudo`. Le manuel de `xdg-mime` traite le changement de gestionnaire comme une action de l’utilisateur du bureau. L’environnement peut aussi appliquer ses propres règles, donc je relance toujours la requête après la modification.

Je termine par un contrôle complet :

```bash
xdg-open ./notes.txt
```

Si une autre application s’ouvre encore, je vérifie que le fichier `.desktop` existe, déclare le bon type MIME et correspond à la valeur retournée par la requête. Les associations sont enregistrées dans des fichiers `mimeapps.list` avec un ordre de priorité défini, mais je préfère l’outil en ligne de commande pour une modification normale.

La [spécification des associations MIME de freedesktop.org](https://specifications.freedesktop.org/mime-apps/latest-single/) explique comment le gestionnaire par défaut est choisi. Le [manuel de `xdg-mime`](https://portland.freedesktop.org/doc/xdg-mime.html) décrit les commandes utilisées ici.

La leçon durable de mon ancien article reste utile : lorsqu’un réglage manque dans l’interface graphique, je vérifie l’association MIME avant de modifier un fichier système.

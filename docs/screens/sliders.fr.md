---
layout: page
title: Diaporamas
parent: Affichage
permalink: /diaporamas/
page_id: sliders
nav_order: 300
---

# Diaporamas

Un **diaporama** est une série d'images — les partenaires, des photos du tournoi, les affiches des prochains évènements — qu'un écran **Diaporama** affiche l'une après l'autre, tout seul.

Il faut distinguer deux choses :

- le **diaporama** contient les images. Les diaporamas sont disponibles pour tous les évènements de l'application : les partenaires du club ne sont ainsi saisis qu'une fois ;
- l'**écran diaporama** appartient à un évènement, affiche un diaporama et décide comment : la durée d'affichage de chaque image, leur ordre, le nombre d'images affichées à la fois. Plusieurs écrans peuvent afficher le même diaporama, chacun à sa façon.

---

## Afficher un diaporama {#showing-a-slider}

Cliquez sur **Créer un écran** dans l'onglet **Affichage → Écrans**, choisissez le type <i class="bi-images"></i> **Diaporama**, puis le diaporama à afficher. S'il n'y en a pas encore, le bouton **Diaporamas**, à côté de la liste, ouvre la page où vous pouvez [en créer un](#creating-a-slider).

Quand vous choisissez le diaporama, l'écran reprend ses réglages, que vous pouvez ensuite modifier pour cet écran seulement :

- **Secondes par image** — la durée d'affichage de chaque image, 15 secondes si vous ne la changez pas ;
- **Transition entre les images** — un fondu, un glissement ou un balayage depuis la droite, un fondu avec zoom, ou aucune transition ;
- **Nombre de lignes** et **Nombre de colonnes** — pour afficher plusieurs images à la fois, jusqu'à 10 lignes et 10 colonnes. Plusieurs colonnes conviennent à des images en mode portrait sur un écran en mode paysage, et plusieurs lignes à des images en mode paysage sur un écran en mode portrait ;
- **Ordre aléatoire** — au lieu de l'ordre du diaporama. Une image n'est réaffichée qu'une fois qu'un quart des images a été affiché depuis ;
- **Fond des images** — ce qui remplit l'écran autour d'une image qui n'a pas les mêmes proportions : une copie **floutée** de l'image, une couleur **définie à partir des images**, celle des bords de chacune, ou **une couleur de fond unique** pour toutes.

Sur un écran existant, modifier les réglages du diaporama ne change pas ceux de l'écran. Pour les reprendre, cliquez sur **Valeurs par défaut du diaporama**, à droite de **Mise en page**. Quand la [mise à jour en temps réel]({% link docs/screens/screens.fr.md %}#live-update) est activée, les appareils qui affichent l'écran suivent vos modifications au fur et à mesure.

Un écran diaporama s'ouvre, se place dans un [menu]({% link docs/screens/menus.fr.md %}) ou s'envoie à un [canal]({% link docs/screens/display-controllers.fr.md %}) comme tout autre écran.

{: .note }
> :information_source: Un écran diaporama ne peut pas faire partie d'un [écran rotatif]({% link docs/screens/rotators.fr.md %}), puisqu'il change déjà d'image tout seul. Pour afficher une image parmi les autres écrans d'un écran rotatif, utilisez un écran **Image**.

---

## Créer un diaporama {#creating-a-slider}

Les diaporamas se gèrent sur une page à part, ouverte avec le bouton **Diaporamas** de la fenêtre d'un écran diaporama. Comme ils sont communs à tous les évènements, seul·es les organisateur·ices peuvent l'ouvrir : voir les [niveaux d'accès]({% link docs/network/access-levels.fr.md %}). Les personnes qui ne gèrent que les écrans choisissent parmi les diaporamas existants.

Cliquez sur **Nouveau diaporama** et donnez-lui un nom. Vous pouvez ensuite remplir :

- ses **Propriétés** — son nom, une description et sa création (qui l'a créé), affichés sur sa carte dans la liste des diaporamas ;
- les **Propriétés par défaut des écrans** — les réglages de départ d'un nouvel écran diaporama, décrits [plus haut](#showing-a-slider). Les images de la galerie sont affichées sur le fond que vous choisissez.

Cliquez sur **Enregistrer** pour les conserver. Les modifications des images, elles, sont enregistrées aussitôt.

### Ajouter des images {#adding-images}

- **Depuis des fichiers** — choisissez une ou plusieurs images, ou une **archive zip** d'images, qui sont toutes ajoutées d'un coup.
- **Depuis une URL** — l'image est téléchargée et stockée avec le diaporama. Elle s'affiche ensuite sans Internet, et ne suit pas les modifications faites sur son site d'origine.

Les grandes photos sont réduites à la taille d'un écran quand elles sont ajoutées, pour se charger rapidement. Les fichiers qui ne sont pas des images sont ignorés, et un message les cite.

### Trier et supprimer des images {#sorting-and-removing-images}

Dans la **Galerie**, faites glisser les images pour changer leur ordre, ou cliquez sur **Trier par ordre alphabétique** pour les trier par nom de fichier. Cochez les images à supprimer, ou **Tout sélectionner**, puis cliquez sur **Supprimer**.

{: .note }
> :information_source: Toute modification des images d'un diaporama apparaît sur les écrans de tous les évènements qui l'utilisent.

---

## Copier un diaporama sur un autre ordinateur {#copying-a-slider}

Un évènement enregistre le nom de ses diaporamas, pas leurs images. Si vous emportez un évènement sur un autre ordinateur, emportez aussi ses diaporamas : cliquez sur <i class="bi-download"></i> **Exporter** sur la carte du diaporama, ce qui télécharge une archive zip, puis choisissez **Importer un diaporama**, dans le menu du bouton **Nouveau diaporama**, sur l'autre ordinateur. Si le diaporama a été renommé depuis sa création, ou si l'autre ordinateur en a déjà un du même nom, choisissez-le à nouveau dans la fenêtre de l'écran.

Chaque diaporama est un dossier de `custom/sliders`, dans le dossier de _Sharly Chess_, qui contient ses images et un fichier `slider.toml`. Un écran dont le diaporama est introuvable l'indique au lieu d'afficher des images.

La carte d'un diaporama a aussi des boutons pour le **dupliquer** et le **supprimer**. Un diaporama supprimé l'est pour tous les évènements.

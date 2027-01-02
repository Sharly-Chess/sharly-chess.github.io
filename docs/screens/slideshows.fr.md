---
layout: page
title: Diaporamas
parent: Affichage
permalink: /diaporamas/
page_id: slideshows
nav_order: 300
---

# Diaporamas

Un **diaporama** est une série d'images — les partenaires, des photos du tournoi, les affiches des prochains évènements — qu'un écran **Diaporama** affiche l'une après l'autre, tout seul.

Il faut distinguer deux choses :

- le **diaporama** contient les images. Les diaporamas sont disponibles pour tous les évènements de l'application : les partenaires du club ne sont ainsi saisis qu'une fois ;
- l'**écran diaporama** appartient à un évènement, affiche un diaporama et décide comment : la durée d'affichage de chaque image, leur ordre, le nombre d'images affichées à la fois. Plusieurs écrans peuvent afficher le même diaporama, chacun à sa façon.

---

## Afficher un diaporama {#showing-a-slideshow}

Cliquez sur **Créer un écran** dans l'onglet **Affichage → Écrans**, choisissez le type <i class="bi-images"></i> **Diaporama**, puis le diaporama à afficher. S'il n'y en a pas encore, le bouton <i class="bi-images"></i>, à côté de la liste, ouvre la page où vous pouvez [en créer un](#creating-a-slideshow).

Quand vous choisissez le diaporama, l'écran reprend ses réglages, que vous pouvez ensuite modifier pour cet écran seulement :

- **Colonnes** et **Lignes** — pour afficher plusieurs images à la fois, jusqu'à 10 lignes et 10 colonnes. Les images remplissent chaque colonne de haut en bas, puis passent à la suivante ; les places sans image restent vides. Plusieurs colonnes conviennent à des images en mode portrait sur un écran en mode paysage, et plusieurs lignes à des images en mode paysage sur un écran en mode portrait ;
- **Délai (secondes)** — la durée d'affichage de chaque image, 15 secondes si vous ne la changez pas. Avec 0, les images ne défilent pas automatiquement : l'écran garde les premières ;
- **Transition** — un fondu, un glissement ou un balayage depuis la droite, un fondu avec zoom, ou aucune transition entre les images ;
- **Transition multi-colonnes** — ce qui change à chaque fois quand plusieurs colonnes sont affichées : **Remplacer toutes les images**, choix retenu si vous ne le changez pas, ou **Décaler d'une colonne vers la gauche**, les images de la nouvelle colonne arrivant à droite. Les images ne se décalent que si le diaporama en a plus que l'écran n'en affiche, et ce réglage est désactivé avec une seule colonne ;
- **Ordre aléatoire** — au lieu de l'ordre du diaporama. Une image n'est réaffichée qu'une fois qu'un quart des images a été affiché depuis ;
- **Fond des images** — ce qui remplit l'écran autour d'une image qui n'a pas les mêmes proportions : une copie **floutée** de l'image, choix retenu si vous ne le changez pas, une couleur **définie à partir des images**, celle des bords de chacune, ou **une couleur de fond unique** pour toutes, le blanc si vous n'en choisissez pas une autre.

Les **Boutons de navigation**, activés si vous ne les changez pas, sont deux boutons posés sur les bords de l'écran, qui affichent les images précédentes et suivantes. Ce réglage est propre à chaque écran. Avec un délai de 0, ils permettent de faire défiler les images à la main. Ils n'apparaissent pas quand toutes les images tiennent sur l'écran.

L'**Aperçu**, à côté des réglages, joue le diaporama comme ils l'indiquent, comme dans l'[éditeur des diaporamas](#previewing-a-slideshow).

Sur un écran existant, modifier les réglages du diaporama ne change pas ceux de l'écran. Pour les reprendre, cliquez sur **Valeurs par défaut du diaporama**, à droite de **Mise en page**. Quand la [mise à jour en temps réel]({% link docs/screens/screens.fr.md %}#live-update) est activée, les appareils qui affichent l'écran suivent vos modifications au fur et à mesure.

Un écran diaporama s'ouvre, se place dans un [menu]({% link docs/screens/menus.fr.md %}) ou s'envoie à un [canal]({% link docs/screens/display-controllers.fr.md %}) comme tout autre écran.

{: .note }
> :information_source: Un écran diaporama ne peut pas faire partie d'un [écran rotatif]({% link docs/screens/rotators.fr.md %}), puisqu'il change déjà d'image tout seul. Pour afficher une image, ou les pages d'un document PDF, parmi les autres écrans d'un écran rotatif, utilisez un [écran **Image**]({% link docs/screens/screens.fr.md %}#image-screens).

---

## Créer un diaporama {#creating-a-slideshow}

Les diaporamas se gèrent sur une page à part, ouverte avec le lien **Diaporamas** du menu de gauche, ou avec le bouton <i class="bi-images"></i> de la fenêtre d'un écran diaporama. Comme ils sont communs à tous les évènements, seul·es les organisateur·ices peuvent l'ouvrir : voir les [niveaux d'accès]({% link docs/network/access-levels.fr.md %}). Les personnes qui ne gèrent que les écrans choisissent parmi les diaporamas existants.

Cliquez sur **Nouveau diaporama** et donnez-lui un nom. Vous pouvez ensuite remplir :

- ses **Propriétés** — son nom, une description et sa création (qui l'a créé), affichés sur sa carte dans la liste des diaporamas ;
- la **Mise en page (valeurs par défaut)** — les colonnes, les lignes et le fond des images ;
- l'**Enchaînement des images (valeurs par défaut)** — le délai, la transition, la transition multi-colonnes et l'ordre aléatoire.

Les valeurs par défaut sont les réglages de départ d'un nouvel écran diaporama, décrits [plus haut](#showing-a-slideshow).

Cliquez sur **Enregistrer** pour les conserver. Les modifications des images, elles, sont enregistrées aussitôt.

### Prévisualiser le diaporama {#previewing-a-slideshow}

L'**Aperçu** joue le diaporama à mesure que vous changez ses réglages, avant de les enregistrer. Une barre, en dessous, montre le temps restant avant l'image suivante. Les boutons <i class="bi-chevron-left"></i> et <i class="bi-chevron-right"></i> affichent les images précédentes et suivantes sans attendre, y compris avec un délai de 0. Choisissez le **Format** de l'écran auquel il est destiné : paysage ou portrait, 16:9 ou 4:3.

### Ajouter des images {#adding-images}

- **Depuis des fichiers** — choisissez une ou plusieurs images, ou une **archive zip** d'images, qui sont toutes ajoutées d'un coup.
- **Depuis une URL** — l'image est téléchargée et stockée avec le diaporama. Elle s'affiche ensuite sans Internet, et ne suit pas les modifications faites sur son site d'origine.

Les grandes photos sont réduites à la taille d'un écran quand elles sont ajoutées, pour se charger rapidement. Les fichiers qui ne sont pas des images sont ignorés, et un message les cite.

### Voir, trier et supprimer des images {#sorting-and-removing-images}

Les images de la **Galerie** sont affichées sur le fond que vous choisissez. Cliquez sur l'une d'elles pour la voir en plus grand. Les boutons <i class="bi-chevron-left"></i> et <i class="bi-chevron-right"></i>, ou les touches ← et → du clavier, affichent alors l'image précédente et la suivante. Le bouton **Supprimer** de cette fenêtre supprime aussitôt l'image affichée, sans demander de confirmation, et passe à la suivante.

Faites glisser les images pour changer leur ordre, ou cliquez sur **Trier par ordre alphabétique** pour les trier par nom de fichier. Cochez les images à supprimer, ou **Tout sélectionner**, puis cliquez sur **Supprimer**.

{: .note }
> :information_source: Toute modification des images d'un diaporama apparaît sur les écrans de tous les évènements qui l'utilisent.

---

## Copier un diaporama sur un autre ordinateur {#copying-a-slideshow}

Un évènement enregistre le nom de ses diaporamas, pas leurs images. Si vous emportez un évènement sur un autre ordinateur, emportez aussi ses diaporamas : cliquez sur <i class="bi-download"></i> **Exporter** sur la carte du diaporama, ce qui télécharge une archive zip, puis choisissez **Importer un diaporama**, dans le menu du bouton **Nouveau diaporama**, sur l'autre ordinateur. Si le diaporama a été renommé depuis sa création, ou si l'autre ordinateur en a déjà un du même nom, choisissez-le à nouveau dans la fenêtre de l'écran.

Chaque diaporama est un dossier de `custom/slideshows`, dans le dossier de _Sharly Chess_, qui contient ses images et un fichier `slideshow.toml`. Un écran dont le diaporama est introuvable l'indique au lieu d'afficher des images.

La carte d'un diaporama a aussi des boutons pour le **dupliquer** et le **supprimer**. Un diaporama supprimé l'est pour tous les évènements.

---

## Bibliothèque de diaporamas {#slideshow-library}

Ces diaporamas sont prêts à l'emploi. Cliquez sur le nom d'un diaporama pour télécharger son archive zip, puis choisissez **Importer un diaporama**, dans le menu du bouton **Nouveau diaporama**.

| Nom | Description |
|---|---|
| [Champions du monde](/assets/slideshows/histoire_champions_du_monde.fr.zip) | Portraits des champions du monde d'échecs. |
| [Championnes du monde](/assets/slideshows/histoire_championnes_du_monde.fr.zip) | Portraits des championnes du monde d'échecs. |
| [Champions et championnes du monde](/assets/slideshows/histoire_champions_championnes_du_monde.fr.zip) | Portraits des champions et championnes du monde d'échecs. |
| [Champions de France](/assets/slideshows/histoire_champions_de_france.fr.zip) | Portraits de champions de France d'échecs. |
| [Championnes de France](/assets/slideshows/histoire_championnes_de_france.fr.zip) | Portraits de championnes de France d'échecs. |
| [Champions et championnes de France](/assets/slideshows/histoire_champions_championnes_de_france.fr.zip) | Portraits de champions et championnes de France d'échecs. |
| [Histoire des échecs (international)](/assets/slideshows/histoire_international.fr.zip) | L'histoire des échecs à travers ses grandes figures internationales. |
| [Histoire des échecs (FFE)](/assets/slideshows/histoire_ffe.fr.zip) | L'histoire des échecs vue de la Fédération Française des Échecs. |

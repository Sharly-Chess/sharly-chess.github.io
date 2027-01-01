---
layout: page
title: Chevalets et diplômes
parent: Documents
permalink: /chevalets/
page_id: place-cards
nav_order: 352
---

# Guide de personnalisation des chevalets et diplômes

_Sharly Chess_ offre la possibilité de générer des chevalets de table standards :

- **chevalets d'échiquier**, avec simplement les numéros de table, qui permettent aux joueur·euses de se repérer facilement dans la salle ;
- **chevalets des joueur·euses**, qui donne un standing aux évènements et facilitent la saisie des feuilles de partie ;
- **chevalets d'appariement**, qui permettent d'afficher sur les tables à la fois les numéros de table et les informations des joueur·euses ;
- **chevalets d'équipe**, avec le nom des équipes et de leur capitaine, pour les évènements par équipes.

Il imprime aussi des **diplômes** pour les joueur·euses d'une catégorie de prix.

Cette page explique comment personnaliser les chevalets et les diplômes.

## L'éditeur de chevalets {#the-place-card-editor}

Les modèles de chevalets se gèrent depuis le bouton <i class="bi-person-vcard"></i> situé à côté du sélecteur de modèle, dans la section chevalets de la fenêtre [Documents]({% link docs/documents/index.fr.md %}), ou depuis le lien **Modèles et diplômes** du menu de gauche, affiché aux personnes qui peuvent modifier les paramètres de l'application. Les modèles sont communs à tous les évènements.

La **bibliothèque de modèles** liste les **modèles intégrés**, qui ne peuvent pas être modifiés, et vos **modèles personnalisés**. Depuis cette page, vous pouvez :

- créer un **nouveau modèle** (en choisissant un nom et un type : chevalets de joueur·euses, d'échiquier, d'appariement ou d'équipe, ou diplômes) ;
- **dupliquer** n'importe quel modèle — la façon habituelle de partir d'un modèle intégré ;
- **importer** un modèle partagé par quelqu'un d'autre (un fichier `.zip`) ou **exporter** les vôtres ;
- **supprimer** un modèle personnalisé ;
- **ouvrir l'éditeur** sur un modèle personnalisé.

L'**éditeur** affiche le chevalet à ses proportions réelles, avec des **données d'exemple** à la place des champs pour prévisualiser le résultat (et passer d'un·e joueur·euse d'exemple à un·e autre). Vous pouvez :

- ajouter des éléments de **texte** et des **images** (téléversées depuis l'éditeur), puis les déplacer à la souris et ajuster leur largeur en tirant sur leurs bords ;
- définir les **propriétés du chevalet** : nom, unité (mm ou pouces), largeur, hauteur, marge intérieure, et s'il est **recto verso** (pliable) ;
- définir les propriétés de chaque élément dans le panneau latéral : le texte et ses **champs** (avec un préfixe et un suffixe optionnels, affichés seulement si le champ a une valeur), la police, la taille, le style (gras, italique, souligné, barré, capitales), l'alignement, les couleurs, l'opacité, les bordures, le point d'ancrage et l'ordre d'empilement ;
- **annuler** et **rétablir**, zoomer, et afficher ou masquer les contours des éléments.

Les modifications sont enregistrées dans le modèle au fur et à mesure : la prochaine génération de chevalets les utilise.

{: .note }
> :information_source: Un contenu utilisant des expressions Jinja avancées est affiché tel quel dans l'éditeur et ne peut pas être modifié avec l'éditeur de blocs.

---

## Diplômes {#appreciation-certificates}

Les **diplômes** impriment un diplôme par joueur·euse d'une catégorie de prix. Dans la fenêtre Documents, choisissez le type **Diplômes**, puis le tournoi et une **Catégorie de prix** de l'un de ses groupes de prix :

- par défaut, chaque joueur·euse qui répond aux critères de la catégorie reçoit un diplôme, dans l'ordre du classement de la catégorie, qu'il ou elle ait remporté un prix ou non ;
- cochez **Lauréat·es uniquement** pour ne les imprimer que pour les lauréat·es, dans l'ordre des prix ; **Toutes les catégories** d'un groupe de prix peuvent alors être imprimées en une fois ;
- les diplômes peuvent aussi être limités à des joueur·euses choisi·es.

En plus des champs du ou de la joueur·euse, les modèles de diplôme proposent les champs de la **Catégorie de prix** : le groupe de prix, le nom de la catégorie, le classement dans la catégorie (les ex æquo partagent le rang du premier d'entre eux), le nombre de joueur·euses dans la catégorie, la performance (pour les catégories classées à la performance), ainsi que la place et le nom du prix remporté. Les champs du prix restent vides pour un·e joueur·euse qui n'a remporté aucun prix dans la catégorie.

Un modèle de diplôme standard est fourni ; dupliquez-le pour créer le vôtre. Les évènements par équipes n'ont pas de prix : les diplômes n'y sont pas proposés.

## Chevalets recto-verso {#foldable-cards}

Pour imprimer le même contenu sur les deux moitiés du chevalet, afin de pouvoir le plier en deux, cochez **Miroir (recto-verso)** dans le dialogue des documents.

Pour un contenu différent sur chaque face, rendez le modèle **Recto verso (pliable)** dans l'éditeur : l'éditeur affiche alors les deux faces, et un élément glissé sur l'autre face y est déplacé.

## Export des chevalets {#exporting-place-cards}

Si vous souhaitez envoyer les chevalets que vous avez générés (par exemple pour les confier à quelqu'un pour l'impression), il suffit d'enregistrer le fichier HTML produit (tous les éléments y compris les images et les polices sont contenues dans un seul fichier HTML). 

## Bibliothèque de chevalets {#place-cards-library}

la bibliothèque ci-dessous comprend les chevalets standards de _Sharly Chess_ et quelques exemples. N'hésitez pas à contribuer en nous envoyant vos plus beaux chevalets !

{% include_relative place-cards-library-fr.md  %}

---
layout: page
title: Écoles françaises
parent: Pour la France
permalink: /plugins/france/ecoles-francaises
page_id: french-schools-plugin
nav_order: 500
---

# Module _Écoles françaises_

{: .note }
> :information_source: **Dépendance :** _FFE_

Le module **Écoles françaises** est conçu pour aider les arbitres et organisateurs·rices à gérer les tournois des **Championnats scolaires**.

Lorsqu’il est activé pour un évènement, il :

* Ajoute un nouveau type de base de données locale contenant tous les établissements scolaires et collèges de France (téléchargeable depuis _Sources de données_)
* Ajoute un champ **Établissement scolaire** pour chaque joueur·euse
* Remplace les colonnes _Fédération_, _Ligue_ et _Club_ par l’établissement scolaire dans les vues d’écran et les documents
* Ajoute une colonne **Établissement** à l’onglet _Joueurs·euses_ de l’interface d’administration
* Propose le tri **« Par établissement »** dans les documents
* Fournit un **critère de prix** par établissement scolaire
* Ajoute un document **Classement par établissement** pour lister les équipes d’établissement par ordre de classement
* Donne l’établissement des joueur·euses comme [affiliation de leur équipe]({% link docs/team-tournaments/index.fr.md %}#affiliations), avec **Définir les affiliations** › **Établissement** dans l’onglet _Équipes_
* Exporte l’établissement comme club lors de la génération des fichiers _Papi_
* Crée les établissements lors de l'import depuis ChessEvent et _Papi_
* Inclut l’établissement dans les exports vers le site web de la _FFE_

## Utilisation {#utilisation}

Pour profiter pleinement de ce module, commencez par télécharger la **base de données des établissements scolaires** sur votre machine via la section **_Sources de données_** de la barre latérale.

Une fois la base installée, vous pourrez rechercher et associer les écoles par leur nom à l’aide du champ **Établissement scolaire** dans le formulaire des joueur·euses.

## Importer les établissements depuis un fichier {#importing-the-schools-from-a-file}

Dans un [fichier de joueur·euses]({% link docs/running-an-event/importing-players.fr.md %}), la colonne `fra_school_code` donne l'établissement de chaque joueur·euse par son **code UAI**, l'identifiant national des établissements scolaires, comme `0351234A` (sept chiffres et une lettre). L'établissement est cherché dans la base des établissements, qui doit être installée : un code qu'elle ne contient pas est refusé avec _Code UAI non trouvé dans la base de données._

## Le jeu de règles Championnat de France scolaire {#the-french-school-championship-rule-set}

Le module ajoute le jeu de règles **Championnat de France scolaire** pour les phases par équipes du championnat scolaire de la _FFE_ (J03). Choisissez-le sur un tournoi par équipes, puis la **phase** et la **catégorie** :

| | |
|---|---|
| **Phase** | **Phase départementale**, **Phase académique** ou **Finale nationale**. La finale nationale a le nombre de rondes que fixe le règlement, qui ne peut pas être modifié ; les autres phases sont laissées libres, car leur format dépend du nombre d'équipes. |
| **Catégorie** | Les écoles et les collèges jouent sur **8 échiquiers**, avec une liste de 8 à 10 élèves dont au moins 2 filles et 2 garçons ; les lycées jouent sur **4 échiquiers**, avec une liste de 4 ou 5 élèves dont au moins 1 fille et 1 garçon. |

Le jeu de règles fixe aussi les points de partie d'une équipe exempte (5–0 sur 8 échiquiers, 3–0 sur 4), et l'Elo compté pour les élèves qui n'en ont pas lors de la numérotation des équipes : 799 pour les écoles, 999 pour les collèges, 1199 pour les lycées. Ses départages commencent par les points de match, puis **Gains par ordre d'échiquier**.

Les pénalités que décide l'arbitre, comme un maillot d'équipe manquant, se saisissent en [points de bonus et de pénalité]({% link docs/running-an-event/bonus-and-penalty-points.fr.md %}) de la ronde.

### Gains par ordre d'échiquier {#wins-by-board-order}

Un départage par équipes du championnat (art. 5.3.3) : il compare le nombre de parties gagnées à l'échiquier 1, puis, en cas d'égalité, à l'échiquier 2, puis à l'échiquier 3, et ainsi de suite.

## Classement par établissement {#ranking-by-school}

Le document **Classement par établissement** classe les établissements d'un tournoi individuel d'après les résultats de leurs élèves. Ses options :

- la **catégorie** : **Écoles et collèges**, ou **Lycées** ;
- **Max. d'équipes par établissement** : combien d'équipes d'un même établissement peuvent être classées ;
- **Inclure les équipes incomplètes** : classe aussi les équipes auxquelles il manque des élèves, avec les **Filles manquantes** et les **Garçons manquants**. Une équipe est complète avec 8 élèves dont 2 garçons et 2 filles, ou 4 élèves dont 1 garçon et 1 fille pour les lycées.

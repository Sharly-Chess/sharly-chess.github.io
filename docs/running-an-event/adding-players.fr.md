---
layout: page
title: Ajouter des joueur·euses
permalink: /adding-players/
page_id: adding-players
parent: Gérer les joueur·euses
grand_parent: Gérer un événement
nav_order: 20
---

# Ajouter des joueur·euses

**Ajouter**, en haut de l'[onglet Joueur·euses]({% link docs/running-an-event/players-tab.fr.md %}), ouvre la fiche du·de la joueur·euse. Plutôt que de saisir ses informations, recherchez la personne dans la base _FIDE_ ou dans une base nationale ajoutée par un [plug-in]({% link docs/plugins/index.fr.md %}) : la fiche est alors remplie depuis son enregistrement. Voir [Sources de données]({% link docs/player-databases/index.fr.md %}) pour installer et mettre à jour les bases.

La recherche peut être **affinée** grâce au bouton de filtre à côté du champ de recherche : par **fédération**, **genre**, **catégorie d'âge** et **club** (plus la licence et la ligue pour les recherches _FFE_). Le bouton **Utiliser les critères d'un tournoi** remplit les filtres en une seule fois à partir des [critères]({% link docs/running-an-event/creating-a-tournament.fr.md %}#criteria) de n'importe quel tournoi de l'événement — pratique pour inscrire les joueur·euses section par section.

Pour ajouter de nombreux·ses joueur·euses d'un coup depuis un fichier CSV, voir [Importer et exporter des joueur·euses]({% link docs/running-an-event/importing-players.fr.md %}).

## La fiche du·de la joueur·euse {#the-player-form}

![La fenêtre Modifier le·la joueur·euse](/assets/images/players/player-window.fr.webp)

| Section | Champs |
|---|---|
| **Identité** | Le nom et le prénom, la date de naissance (ou seulement l'année), le genre, le mél et le téléphone, le club et la fédération, l'identifiant et le titre _FIDE_. Les identifiants trouvés dans une source de données sont verrouillés : c'est la source qui les donne. Les [plug-ins]({% link docs/plugins/index.fr.md %}) ajoutent leurs propres champs, comme le numéro de licence et la ligue avec le plug-in _FFE_. |
| **Tournoi** | Le **Tournoi** du·de la joueur·euse. **Échiquier fixe** : l'échiquier toujours attribué au·à la joueur·euse, pour une personne en situation de handicap par exemple. **Éligible aux byes** : désactivé, aucun bye d'un demi-point ne peut lui être donné. **Dû** et **Payé** : le droit d'inscription. **Commentaire** : une note à vous, qui peut aussi composer une [catégorie de prix]({% link docs/running-an-event/prize-list.fr.md %}#criteria). |
| **Classements** | Le classement utilisé dans le tournoi, et le classement _FIDE_ officiel avec le coefficient K du·de la joueur·euse (voir [Classements]({% link docs/running-an-event/ratings.fr.md %})). |

Une fois le tournoi commencé, un·e joueur·euse qui y est ajouté·e peut **remplacer** un·e joueur·euse qui part, à partir d'une ronde donnée : il·elle reprend sa place et ses adversaires.

## Joueur·euses dans plusieurs tournois {#players-in-several-tournaments}

Quand l'évènement **autorise les joueur·euses multi-tournois** (voir [Créer un évènement]({% link docs/running-an-event/creating-an-event.fr.md %}#creating-an-event)), un·e même joueur·euse peut être ajouté·e à plusieurs tournois de l'évènement, pour un rapide et un blitz le même week-end par exemple : ajoutez-le·la de nouveau, en choisissant l'autre tournoi. Un·e joueur·euse ne peut être inscrit·e qu'une fois dans chaque tournoi.

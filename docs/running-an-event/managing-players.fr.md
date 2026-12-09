---
layout: page
title: Gérer les joueur·euses
permalink: /gerer-les-joueureuses/
page_id: managing-players
parent: Gérer un événement
nav_order: 300
---

# Gérer les joueur·euses

La liste des joueur·euses, accessible sur l'onglet **Joueur·euses**, affiche toutes les personnes ajoutées à l’événement — tous tournois confondus.

Vous pouvez trier et filtrer le tableau en utilisant les en-têtes de colonnes, ce qui facilite la gestion des participant·es dans les évènements à forte affluence.

## Le tableau des joueur·euses {#the-players-table}

![L'onglet Joueur·euses](/assets/images/players/players-tab.fr.webp)

- Le champ de **recherche**, au-dessus du tableau, trouve les joueur·euses par nom, club, identifiant… ; le compteur à côté indique combien sont affiché·es.
- Cliquez sur un en-tête pour trier selon cette colonne, et utilisez les filtres sous les en-têtes pour n'afficher que certain·es joueur·euses : un tournoi, une fédération, un club, les joueur·euses non pointé·es…
- **Colonnes** choisit les colonnes affichées : les classements, la catégorie d'âge, les coordonnées, les identifiants, les colonnes des plug-ins comme la ligue _FFE_…
- Les icônes de chaque ligne indiquent le pointage du·de la joueur·euse (cliquez pour le·la [pointer ou dépointer]({% link docs/running-an-event/check-in-process.fr.md %})), si une adresse mél ou un téléphone est connu (cliquez pour le copier), et les identifiants, liés à la page du·de la joueur·euse sur le site _FIDE_ ou national.
- Les boutons en haut de l'onglet permettent d'**Ajouter** un·e joueur·euse, d'**Importer** et d'**Exporter** des joueur·euses (voir [Importer et exporter des joueur·euses]({% link docs/running-an-event/importing-players.fr.md %})), de les **Mettre à jour** depuis les [sources de données](#updating-players-from-the-latest-databases), et d'ouvrir le **Pointage**.

Le tableau s'utilise aussi au clavier (voir [Raccourcis clavier]({% link docs/getting-started/keyboard-shortcuts.fr.md %}#in-the-players-table)).

<i class="bi-pencil"></i> ouvre la [fiche du·de la joueur·euse](#the-player-form), et le menu <i class="bi-three-dots"></i> d'une ligne propose :

![Le menu d'une ligne](/assets/images/players/row-menu.fr.webp){: .window}

- **Historique** : l'[historique](#the-tournament-record) du·de la joueur·euse dans le tournoi.
- **Remplacer** : remplace le·la joueur·euse par un·e autre, en gardant ses parties, quand la mauvaise personne a été ajoutée par erreur.
- **Supprimer** : retire le·la joueur·euse de l'évènement. Un·e joueur·euse déjà apparié·e ne peut pas être supprimé·e : déclarez plutôt son [forfait définitif]({% link docs/running-an-event/byes-and-late-arrivals.fr.md %}#players-who-leave-the-tournament).

## Ajouter des joueur·euses

Les joueur·euses peuvent être ajouté·es en cliquant sur le bouton **Ajouter un·e joueur·euse**.

Vous pouvez saisir les informations d’un·e joueur·euse manuellement, mais il est souvent plus rapide et plus fiable d’utiliser la **base _FIDE_** ou une base fédérale locale (disponible via un [plug-in]({% link docs/plugins/index.fr.md %})) pour rechercher et importer les fiches existantes. 
Consultez la section [Bases de données joueur·euses]({% link docs/player-databases/index.fr.md %}) pour plus de détails sur l’installation et l’utilisation de ces bases.

La recherche peut être **affinée** grâce au bouton de filtre à côté du champ de recherche : par **fédération**, **genre**, **catégorie d'âge** et **club** (plus la licence et la ligue pour les recherches _FFE_). Le bouton **Utiliser les critères d'un tournoi** remplit les filtres en une seule fois à partir des [critères]({% link docs/running-an-event/managing-tournaments.fr.md %}#critères) de n'importe quel tournoi de l'événement — pratique pour inscrire les joueur·euses section par section.

Pour ajouter de nombreux·ses joueur·euses d'un coup depuis un fichier CSV, voir [Importer et exporter des joueur·euses]({% link docs/running-an-event/importing-players.fr.md %}).

## La fiche du·de la joueur·euse {#the-player-form}

![La fenêtre Modifier le·la joueur·euse](/assets/images/players/player-window.fr.webp)

| Section | Champs |
|---|---|
| **Identité** | Le nom et le prénom, la date de naissance (ou seulement l'année), le genre, le mél et le téléphone, le club et la fédération, l'identifiant et le titre _FIDE_. Les identifiants trouvés dans une source de données sont verrouillés : c'est la source qui les donne. Les [plug-ins]({% link docs/plugins/index.fr.md %}) ajoutent leurs propres champs, comme le numéro de licence et la ligue avec le plug-in _FFE_. |
| **Tournoi** | Le **Tournoi** du·de la joueur·euse. **Échiquier fixe** : l'échiquier toujours attribué au·à la joueur·euse, pour une personne en situation de handicap par exemple. **Éligible aux byes** : désactivé, aucun bye d'un demi-point ne peut lui être donné. **Dû** et **Payé** : le droit d'inscription. **Commentaire** : une note à vous, qui peut aussi composer une [catégorie de prix]({% link docs/running-an-event/prize-list.fr.md %}#criteria). |
| **Classements** | Le classement utilisé dans le tournoi, et le classement _FIDE_ officiel avec le coefficient K du·de la joueur·euse (voir [Classements]({% link docs/running-an-event/ratings.fr.md %})). |

Une fois le tournoi commencé, un·e joueur·euse qui y est ajouté·e peut **remplacer** un·e joueur·euse qui part, à partir d'une ronde donnée : il·elle reprend sa place et ses adversaires.

## L'historique {#the-tournament-record}

L'historique d'un·e joueur·euse liste ses rondes : le résultat, la couleur et l'adversaire de chaque partie, avec la variation Elo qu'elle entraîne, et le nouveau classement _FIDE_ qui en résulte.

![L'historique d'un·e joueur·euse](/assets/images/players/record-window.fr.webp)

Les rondes pas encore appariées peuvent recevoir un bye depuis l'historique ; les rondes déjà appariées se modifient dans l'[onglet Appariements]({% link docs/running-an-event/managing-pairings.fr.md %}). **Forfait définitif** retire le·la joueur·euse des rondes à venir (voir [Forfaits, absences et retards]({% link docs/running-an-event/byes-and-late-arrivals.fr.md %})).

## Changer de tournoi ou d’équipe

Au début d’un événement, il est courant que certain·es joueur·euses souhaitent changer de tournoi — par exemple, passer de la section Open à celle des moins de 1600 Elo.
Vous pouvez faire passer les joueur·euses d’un tournoi à un autre directement dans la colonne **Tournoi** du tableau des joueur·euses.

Dans un **événement par équipes**, ce même tableau propose à la place une colonne **Équipe**, ce qui permet de déplacer un·e joueur·euse d’une équipe à une autre de la même façon.

### Joueur·euses dans plusieurs tournois {#players-in-several-tournaments}

Quand l'évènement **autorise les joueur·euses multi-tournois** (voir [Créer un évènement]({% link docs/running-an-event/creating-an-event.fr.md %}#creating-an-event)), un·e même joueur·euse peut être ajouté·e à plusieurs tournois de l'évènement, pour un rapide et un blitz le même week-end par exemple : ajoutez-le·la de nouveau, en choisissant l'autre tournoi. Un·e joueur·euse ne peut être inscrit·e qu'une fois dans chaque tournoi.

## Mettre à jour les joueur·euses depuis les bases récentes {#updating-players-from-the-latest-databases}

Pour garder à jour les informations des joueur·euses, _Sharly Chess_ compare votre liste avec les versions les plus récentes de vos [sources de données]({% link docs/player-databases/index.fr.md %}). Le menu **Mettre à jour** de la page Joueur·euses (également dans le menu **Actions** › **Mettre à jour les joueur·euses** d’un tournoi) propose :

| **Classements des joueur·euses** | Vérifie les classements de chaque joueur·euse avec la liste _FIDE_ et sa liste nationale. Voir [Vérifier les classements avec les listes]({% link docs/running-an-event/ratings.fr.md %}#vérifier-les-classements-avec-les-listes). |
| **Données des joueur·euses depuis :** _source_ | Met à jour l’identité des joueur·euses depuis la source choisie : nom, identifiant _FIDE_, identifiant national, titre, titre féminin, catégorie, genre, fédération et club. Les classements ne sont jamais modifiés ici. |

Dans les deux cas, les différences détectées vous sont présentées pour validation avant d’être appliquées.

Les classements affichés dans le tableau des joueur·euses, et la section **Classements** de la fiche du·de la joueur·euse, sont décrits dans la page [Classements]({% link docs/running-an-event/ratings.fr.md %}).

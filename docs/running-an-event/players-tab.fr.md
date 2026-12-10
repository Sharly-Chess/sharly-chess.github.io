---
layout: page
title: L'onglet Joueur·euses
permalink: /players-tab/
page_id: players-tab
parent: Gérer les joueur·euses
grand_parent: Gérer un événement
nav_order: 10
---

# L'onglet Joueur·euses

L'onglet **Joueur·euses** liste toutes les personnes inscrites à l'évènement, tous tournois confondus.

![L'onglet Joueur·euses](/assets/images/players/players-tab.fr.webp)

- Le champ de **recherche**, au-dessus du tableau, trouve les joueur·euses par nom, club, identifiant… ; le compteur à côté indique combien sont affiché·es.
- Cliquez sur un en-tête pour trier selon cette colonne, et utilisez les filtres sous les en-têtes pour n'afficher que certain·es joueur·euses : un tournoi, une fédération, un club, les joueur·euses non pointé·es…
- **Colonnes** choisit les colonnes affichées : les classements, la catégorie d'âge, les coordonnées, les identifiants, les colonnes des plug-ins comme la ligue _FFE_…
- Les icônes de chaque ligne indiquent le pointage du·de la joueur·euse (cliquez pour le·la [pointer ou dépointer]({% link docs/running-an-event/check-in-process.fr.md %})), si une adresse mél ou un téléphone est connu (cliquez pour le copier), et les identifiants, liés à la page du·de la joueur·euse sur le site _FIDE_ ou national.
- Les boutons en haut de l'onglet permettent d'**Ajouter** un·e joueur·euse, d'**Importer** et d'**Exporter** des joueur·euses (voir [Importer et exporter des joueur·euses]({% link docs/running-an-event/importing-players.fr.md %})), de les **Mettre à jour** depuis les [sources de données]({% link docs/running-an-event/updating-players.fr.md %}), et d'ouvrir le **Pointage**.

Le tableau s'utilise aussi au clavier (voir [Raccourcis clavier]({% link docs/getting-started/keyboard-shortcuts.fr.md %}#in-the-players-table)).

<i class="bi-pencil"></i> ouvre la [fiche du·de la joueur·euse]({% link docs/running-an-event/adding-players.fr.md %}#the-player-form), et le menu <i class="bi-three-dots"></i> d'une ligne propose :

![Le menu d'une ligne](/assets/images/players/row-menu.fr.webp){: .window}

- **Historique** : l'[historique](#the-tournament-record) du·de la joueur·euse dans le tournoi.
- **Remplacer** : remplace le·la joueur·euse par un·e autre, en gardant ses parties, quand la mauvaise personne a été ajoutée par erreur.
- **Supprimer** : retire le·la joueur·euse de l'évènement. Un·e joueur·euse déjà apparié·e ne peut pas être supprimé·e : déclarez plutôt son [forfait définitif]({% link docs/running-an-event/byes-and-late-arrivals.fr.md %}#players-who-leave-the-tournament).

## L'historique {#the-tournament-record}

L'historique d'un·e joueur·euse liste ses rondes : le résultat, la couleur et l'adversaire de chaque partie, avec la variation Elo qu'elle entraîne, et le nouveau classement _FIDE_ qui en résulte.

![L'historique d'un·e joueur·euse](/assets/images/players/record-window.fr.webp)

Les rondes pas encore appariées peuvent recevoir un bye depuis l'historique ; les rondes déjà appariées se modifient dans l'[onglet Appariements]({% link docs/running-an-event/managing-pairings.fr.md %}). **Forfait définitif** retire le·la joueur·euse des rondes à venir (voir [Forfaits, absences et retards]({% link docs/running-an-event/byes-and-late-arrivals.fr.md %})).

## Changer de tournoi ou d'équipe {#changing-tournaments-and-teams}

Au début d’un événement, il est courant que certain·es joueur·euses souhaitent changer de tournoi — par exemple, passer de la section Open à celle des moins de 1600 Elo.
Vous pouvez faire passer les joueur·euses d’un tournoi à un autre directement dans la colonne **Tournoi** du tableau des joueur·euses.

Dans un **événement par équipes**, ce même tableau propose à la place une colonne **Équipe**, ce qui permet de déplacer un·e joueur·euse d’une équipe à une autre de la même façon.

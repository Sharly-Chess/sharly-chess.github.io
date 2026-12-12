---
layout: page
title: L'onglet Tournois
permalink: /tournaments-tab/
page_id: tournaments-tab
parent: Gérer les tournois
grand_parent: Gérer un événement
nav_order: 20
---

# L'onglet Tournois

Chaque tournoi de l'évènement est une carte, ou une ligne de la liste (les boutons à côté de **Détails** passent de l'une à l'autre) :

![L'onglet Tournois, un tournoi en cours](/assets/images/tournaments/tournaments-tab.fr.webp)

La carte affiche l'état du tournoi et son avancement (rondes appariées sur le total), ses joueur·euses et leur fourchette de classement, sa cadence, son système d'appariement, ses critères et ses départages, avec le bouton <i class="bi-gear"></i> qui les règle (voir [Départages]({% link docs/running-an-event/tie-breaks.fr.md %})). Les connexions aux sites où le tournoi est mis en ligne, s'il y en a, sont aussi listées. **Détails** en affiche davantage : la récupération des classements, le calendrier, les arbitres…

Faites glisser une carte par <i class="bi-arrows-move"></i> pour réordonner les tournois : c'est l'ordre des sélecteurs, des documents et des écrans.

En bas de la carte, <i class="bi-pencil"></i> modifie le tournoi, <i class="bi-copy"></i> le duplique et <i class="bi-trash"></i> le supprime, après une confirmation qui liste ce qui disparaît avec lui. **Appariements** ouvre son [onglet Appariements]({% link docs/running-an-event/managing-pairings.fr.md %}).

Un tournoi **dupliqué** a les réglages de l'original, avec ses départages et ses [prix]({% link docs/running-an-event/prize-list.fr.md %}), mais ni joueur·euses ni appariements : utilisez-le pour les autres tournois d'un évènement.

## Le menu Actions {#the-actions-menu}

![Le menu Actions d'un tournoi](/assets/images/tournaments/actions-menu.fr.webp){: .window}

- **Mettre à jour les joueur·euses** : les classements et les données des joueur·euses depuis les dernières listes (voir [Classements]({% link docs/running-an-event/ratings.fr.md %}#checking-the-ratings-against-the-lists)).
- **Documents** : les [documents]({% link docs/documents/index.fr.md %}) du tournoi.
- **Importer** et **Exporter** : voir [Importer et exporter des tournois]({% link docs/running-an-event/importing-tournaments.fr.md %}).
- **Supprimer les joueur·euses non apparié·es** : une fois le tournoi commencé, supprime les joueur·euses qui n'ont jamais été apparié·es, comme les inscrit·es qui ne sont pas venu·es.
- **Choisir un·e joueur·euse au hasard** : tire au sort un·e joueur·euse du tournoi, et affiche son échiquier dans la ronde en cours, pour une tombola entre deux rondes.

![La fenêtre Joueur·euse aléatoire](/assets/images/tournaments/random-player-window.fr.webp){: .window}

Les [plug-ins]({% link docs/plugins/index.fr.md %}) peuvent ajouter leurs propres entrées, comme un lien vers la page du tournoi sur le site de la _FFE_.

Le menu **Actions** en haut de l'onglet regroupe les actions sur tous les tournois, comme la [répartition des joueur·euses]({% link docs/running-an-event/distributing-players.fr.md %}).

## Modifier un tournoi commencé {#changing-a-tournament-once-it-has-started}

La plupart des réglages peuvent encore être modifiés une fois le tournoi commencé, comme le nombre de rondes pour en ajouter une, ou les départages. En [mode FIDE]({% link docs/running-an-event/fide-mode.fr.md %}#settings-that-are-fixed), les réglages dont dépendent les appariements sont figés, et les modifier demande un double avertissement et est consigné.

---
layout: page
title: Points de bonus et de pénalité
permalink: /bonus-and-penalty-points/
page_id: bonus-and-penalty-points
parent: Règles et classements
nav_order: 250
---

# Points de bonus et de pénalité

Les points de bonus et de pénalité sont des points que l'arbitre donne à un·e joueur·euse ou à une équipe, ou qu'il·elle lui retire, lors d'une ronde, en plus des résultats de ses parties : une sanction, comme une pénalité pour une équipe venue sans ses maillots, ou une compensation. Chacun a un motif.

Ils peuvent être donnés dans tous les tournois sauf en [système coupe]({% link docs/running-an-event/knockout.fr.md %}), qui classe selon la ronde atteinte plutôt que selon les points.

---

## Pour un·e joueur·euse {#for-a-player}

Dans un tournoi individuel, ouvrez l'[historique]({% link docs/running-an-event/players-tab.fr.md %}#the-tournament-record) du·de la joueur·euse (**Historique**, dans le menu de sa ligne de l'onglet Joueur·euses). Le bouton <i class="bi-plus-slash-minus"></i> d'une ronde ouvre la fenêtre **Points de bonus/pénalité** :

- **Points** : les points donnés, ou retirés avec un signe moins, par demi-points ;
- **Motif** : la raison, telle qu'elle sera montrée à qui lit le classement.

Videz les points pour les retirer. Les points s'affichent ensuite en badge à côté du·de la joueur·euse dans cette ronde, dans l'onglet Appariements et dans l'historique : survolez-le pour lire le motif.

---

## Pour une équipe {#for-a-team}

Dans un tournoi par équipes, les points sont donnés à l'**équipe**, pas à ses joueur·euses. Ouvrez l'historique de l'équipe depuis son nom dans l'onglet Appariements : le bouton <i class="bi-plus-slash-minus"></i> d'une ronde ouvre la même fenêtre, avec :

- **PM** : les points de match, pour les systèmes qui apparient les équipes entre elles ([suisse, toutes-rondes, coupe par équipes]({% link docs/team-tournaments/pairing-systems.fr.md %})). Un tournoi [Molter]({% link docs/team-tournaments/molter-tables.fr.md %}), décompté en points de partie seulement, n'en a pas ;
- **PP** : les points de partie ;
- **Motif**.

Le badge de l'équipe, dans l'onglet Appariements, est vert pour un bonus et rouge pour une pénalité. Quand les points de partie d'une ronde changent le score d'un match, le score avec les points s'affiche en petit sous le score des échiquiers : c'est lui qui décide du vainqueur du match. Le score d'une équipe dans un match ne descend jamais sous zéro.

### Les points fixés par le jeu de règles {#points-set-by-the-rule-set}

Certains jeux de règles donnent ou retirent eux-mêmes des points, d'après les résultats de la ronde. La fenêtre les affiche sous **Jeu de règles appliqué**, avec le motif, et les points que vous saisissez s'y ajoutent. Avec le [plug-in FFE]({% link docs/plugins/france/ffe.fr.md %}#team-competitions) :

| Jeu de règles | Points retirés |
|---|---|
| **Coupe Jean-Claude Loubatière** | 1 point de partie par partie perdue par forfait, sans faire descendre le score du match sous zéro. |
| **Championnat de France Féminin (N1F / N2F)**, **Coupe de la Parité** | 1 point de partie par échiquier forfait au-dessus d'un échiquier où une partie a été jouée. |

---

## Ce qu'ils changent {#what-they-change}

- **Le classement** : les points s'ajoutent au score du·de la joueur·euse ou de l'équipe, et comptent dans les [départages]({% link docs/running-an-event/tie-breaks.fr.md %}) qui utilisent les scores.
- **Les appariements** : les joueur·euses et les équipes sont apparié·es selon leur score avec les points.
- **Pas les parties** : les résultats des parties restent tels qu'ils ont été joués, et sont transmis ainsi à la _FIDE_.
- **Le TRF** : les points sont exportés comme points anormaux (enregistrements 299) du [fichier TRF]({% link docs/running-an-event/importing-tournaments.fr.md %}), et relus à l'import. Les points fixés par un jeu de règles sont exportés comme s'ils avaient été saisis à la main.
- **Le [journal]({% link docs/running-an-event/journal.fr.md %})** consigne chaque modification.

---
layout: page
title: Événements par équipes
permalink: /tournois-par-equipes/
page_id: team-tournaments
parent: Gérer un événement
nav_order: 600
---

# Événements par équipes

Un **événement** est soit un **événement par équipes**, soit un événement
individuel — jamais les deux. Dans un événement par équipes, les joueur·euses
concourent en **équipes**, les équipes sont appariées entre elles, et le
classement s'établit en scores d'équipe. Cette page est une vue d'ensemble ; voir
les pages filles pour le détail.

---

## Mettre en place les équipes {#setting-up-teams}

L'onglet **Équipes** liste les équipes de chaque tournoi, avec leur pointage,
leur liste de joueur·euses, leur Elo moyen et leur affiliation.

![L'onglet Équipes](/assets/images/teams/teams-tab.fr.webp)

**Créer une équipe**, ou <i class="bi-pencil"></i> sur une équipe, ouvre son
formulaire :

![La fenêtre Modifier l'équipe](/assets/images/teams/team-window.fr.webp){: .window}

- **Nom** et **Fédération**.
- **Table fixe** : le numéro de table toujours attribué à l'équipe, pour un·e
  joueur·euse en situation de handicap par exemple. Le modifier ne renumérote que
  les rondes appariées ensuite.
- **Affiliation (club, ligue…)** : le club ou la ligue que représente l'équipe (voir [Affiliations](#affiliations)).
- **Capitaine** : un·e joueur·euse de l'équipe, ou le nom saisi d'un·e capitaine
  qui ne joue pas.

La **liste de joueur·euses** d'une équipe est ordonnée. Sa **composition** pour une
ronde est formée des premier·ères joueur·euses de la liste, un·e par échiquier,
sauf si vous la modifiez pour cette ronde ; les équipes sont **pointées** en
bloc avant de pouvoir être appariées (voir
[Dérouler les rondes par équipes]({% link docs/team-tournaments/running-team-rounds.fr.md %})).

### Affiliations {#affiliations}

L'affiliation d'une équipe est le club, la ligue ou l'établissement qu'elle
représente. Elle est affichée dans l'onglet Équipes, où l'on peut la rechercher,
et le **Suisse par équipes** l'utilise pour séparer les équipes de même
affiliation (voir [Systèmes d'appariement par équipes]({% link docs/team-tournaments/pairing-systems.fr.md %}#team-swiss)).

Plutôt que de la saisir équipe par équipe, **Définir les affiliations**, en haut
de l'onglet Équipes, fixe l'affiliation de toutes les équipes de l'évènement à
partir de leurs joueur·euses :

- **Club des joueur·euses** : le club des joueur·euses ;
- **Ligue**, avec le [plug-in FFE]({% link docs/plugins/france/ffe.fr.md %}) : la
  ligue des joueur·euses ;
- **Établissement**, avec le [plug-in Compétitions scolaires françaises]({% link docs/plugins/france/french-schools.fr.md %}) :
  l'établissement des joueur·euses.

Une équipe ne reçoit une affiliation que si tou·tes ses joueur·euses ont la même
valeur : une équipe sans joueur·euse, un·e joueur·euse sans club, ou des
joueur·euses de deux clubs laissent l'équipe inchangée. Un message indique combien
d'équipes ont été modifiées, et combien sont restées inchangées ; la modification
est consignée dans le [journal]({% link docs/running-an-event/journal.fr.md %}).

---

## Systèmes d'appariement {#systèmes-dappariement}

Cinq systèmes apparient les équipes ; choisissez celui qui convient à votre
format (voir [Systèmes d'appariement par équipes]({% link docs/team-tournaments/pairing-systems.fr.md %})) :

- **Suisse par équipes** — apparie des équipes entières selon le classement à
  chaque ronde ; idéal pour les grands plateaux. Gère les exempts et la protection
  entre équipes apparentées.
- **Toutes‑rondes par équipes** (Berger) — chaque équipe rencontre toutes les
  autres ; calendrier fixe généré d'emblée.
- **Scheveningen** — un match entre deux équipes où chaque joueur·euse d'une
  équipe rencontre chaque joueur·euse de l'autre, en autant de rondes que
  d'échiquiers (ou deux fois plus, en double ronde).
- **[Coupe par équipes]({% link docs/running-an-event/knockout.fr.md %})** — une coupe : les équipes sont réparties dans
  un tableau, l'équipe perdante est éliminée et la gagnante continue. Élimination
  simple ou double, confrontations en un ou deux matchs.
- **[Molter]({% link docs/team-tournaments/molter-tables.fr.md %})** — un système à tableau fixe pour les **petits
  tournois par équipes en quelques rondes**, où tout le monde joue à chaque ronde
  et personne n'est exempt. _Sharly Chess_ génère les tableaux automatiquement.
  Voir **[Tableaux Molter]({% link docs/team-tournaments/molter-tables.fr.md %})**.

---

## Décompte des points {#décompte-des-points}

Les résultats d'équipe s'agrègent sur les échiquiers :

- **Points de partie (PP)** — la somme des résultats individuels des échiquiers.
  Toujours disponibles.
- **Points de match (PM)** — attribués selon l'issue du match (par ex. 2 / 1 / 0
  pour gain / nul / perte). Disponibles sur les **systèmes de match par équipes**
  (Suisse par équipes, Toutes‑rondes, Coupe par équipes) — **pas** le Molter ni le
  Scheveningen, qui se décomptent uniquement en points de partie.

Vous choisissez le **score principal** pour le classement. Les égalités sont
tranchées par les départages que vous configurez — ceux‑ci peuvent inclure le
score secondaire ainsi qu'un mélange de départages **par équipes** et de départages
standards (Buchholz, Sonneborn‑Berger, confrontation directe…). Voir [Décompte par équipes]({% link docs/team-tournaments/scoring-tie-breaks.fr.md %}) et [Les départages par équipes]({% link docs/running-an-event/tie-breaks.fr.md %}#team-tie-breaks).

---

## Documents et écrans {#documents-et-écrans}

Les tournois par équipes ajoutent les **classements par équipes**, les **feuilles
de match**, la **grille toutes-rondes** (toutes‑rondes), et à l'écran l'affichage du
**pointage des équipes**, des **matchs** et du **classement par équipes**.

{: .note }

> :information_source: Les plugins de fédération peuvent ajouter des jeux de
> règles, des règles de composition et des documents propres à chaque compétition,
> par‑dessus ces systèmes. Voir la page du plugin concerné pour le détail.

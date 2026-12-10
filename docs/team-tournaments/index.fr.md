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

## Mettre en place les équipes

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
- **Affiliation (club, ligue…)** : voir ci‑dessous.
- **Capitaine** : un·e joueur·euse de l'équipe, ou le nom saisi d'un·e capitaine
  qui ne joue pas.

- Les **équipes** appartiennent à un événement et sont affectées à un tournoi.
  Chaque équipe a un nom, une **liste de joueur·euses** ordonnée et un·e
  **capitaine** facultatif·ve (un membre joueur ou un nom non‑joueur libre).
- Chaque équipe peut porter une **affiliation** facultative (club, ligue…),
  utilisée par le **Suisse par équipes** pour éviter d'apparier entre elles les
  équipes d'un même club ou d'une même ligue.
- La **composition** d'une équipe pour une ronde est, par défaut, les _N_
  premier·ères joueur·euses de la liste (où _N_ est le nombre d'échiquiers) ; vous
  pouvez la modifier ronde par ronde.
- Les équipes **pointent** en tant qu'unité avant de pouvoir être appariées.

---

## Systèmes d'appariement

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

## Décompte des points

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

## Documents et écrans

Les tournois par équipes ajoutent les **classements par équipes**, les **feuilles
de match**, la **grille toutes-rondes** (toutes‑rondes), et à l'écran l'affichage du
**pointage des équipes**, des **matchs** et du **classement par équipes**.

{: .note }

> :information_source: Les plugins de fédération peuvent ajouter des jeux de
> règles, des règles de composition et des documents propres à chaque compétition,
> par‑dessus ces systèmes. Voir la page du plugin concerné pour le détail.

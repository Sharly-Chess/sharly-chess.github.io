---
layout: page
title: Dérouler les rondes par équipes
permalink: /derouler-rondes-equipes/
page_id: running-team-rounds
parent: Événements par équipes
grand_parent: Gérer un événement
nav_order: 100
---

# Dérouler les rondes par équipes

Une fois les équipes en place et un [système d'appariement]({% link docs/team-tournaments/pairing-systems.fr.md %})
choisi, chaque ronde suit la même boucle. L'essentiel reprend le déroulé d'un
événement individuel ; cette page couvre ce qui est propre aux équipes.

## Compositions {#line-ups}

La **composition** d'une équipe pour une ronde est l'ordre dans lequel ses
joueur·euses occupent les échiquiers — l'échiquier 1 est le premier échiquier.

- Par défaut, ce sont les _N_ premier·ères joueur·euses de la **liste** (où _N_ est
  le nombre d'échiquiers par équipe), dans l'ordre de la liste.
- Vous pouvez **modifier** la composition pour une ronde donnée — par exemple pour
  reposer un·e joueur·euse ou aligner un·e remplaçant·e. Les trous sont permis.

Dans l'onglet **Appariements**, chaque match affiche les deux équipes, avec un
bouton <i class="bi-list-ol"></i> à côté de chacune, et les échiquiers en
dessous.

![Une ronde d'un suisse par équipes](/assets/images/teams/team-pairings.fr.webp)

Le bouton <i class="bi-list-ol"></i> ouvre les **Compositions** de l'équipe :

![La fenêtre Compositions d'une équipe](/assets/images/teams/lineup-window.fr.webp){: .window}

Choisissez la **Ronde**, puis faites glisser les joueur·euses entre les
**Échiquiers** et le **Banc des remplaçant·es** : un échiquier laissé vide est un
trou dans la composition. **Rétablir l'ordre** revient à l'ordre de la liste.

## Pointage {#check-in}

Les équipes **pointent en tant qu'unité** avant de pouvoir être appariées : pointer
une équipe la marque présente pour la ronde. Vous pouvez le faire depuis l'écran
d'administration ou depuis un écran de pointage dédié sur un autre appareil.

## Appariements et match {#pairings-and-the-match}

Générez les appariements de la ronde comme d'habitude. Un appariement d'équipes est
un **match** : un ensemble d'échiquiers entre deux équipes (ou, en
[Molter]({% link docs/team-tournaments/molter-tables.fr.md %}), des échiquiers
individuels entre équipes). Les couleurs suivent le système.

## Saisie des résultats {#saisie-des-résultats}

Saisissez le résultat de chaque **échiquier** ; le résultat du match s'agrège
automatiquement en points de partie — et en points de match sur les systèmes qui en
ont. Comme pour un événement individuel, les joueur·euses peuvent saisir leurs
résultats depuis un écran, l'arbitre confirmant.

## Exempts {#exempts}

- **Exempt d'appariement (PAB)** — avec un nombre impair d'équipes, le **Suisse par
  équipes** attribue un exempt à une équipe chaque ronde. Son score est configurable
  (voir [Décompte]({% link docs/team-tournaments/scoring-tie-breaks.fr.md %})).
- **Exempts manuels** — l'arbitre peut accorder à une équipe un exempt à
  **demi‑point (HPB)**, **point entier (FPB)** ou **zéro point (ZPB)** pour une
  ronde, sous réserve des permissions d'exempt du tournoi.

---
layout: page
title: Décompte & départages
permalink: /decompte-equipes/
page_id: team-scoring
parent: Événements par équipes
nav_order: 200
---

# Décompte & départages par équipes

Le résultat d'une équipe dans un match se construit à partir de ses échiquiers
individuels. Deux scores peuvent être tenus.

## Points de partie et points de match

- **Points de partie (PP)** — la somme des résultats individuels des échiquiers
  (1 / ½ / 0). Toujours disponibles, sur tous les systèmes.
- **Points de match (PM)** — attribués selon l'issue du match entier. Disponibles
  sur le **Suisse par équipes**, le **Toutes‑rondes par équipes** et la **Coupe par
  équipes**. Le **Molter** et le **Scheveningen** se décomptent **uniquement en
  points de partie** — ils n'ont pas de volet points de match.

Les valeurs des points de match sont configurables par tournoi. Les valeurs par
défaut sont **2 / 1 / 0** pour gain / nul / perte. La valeur d'un **exempt
d'appariement** est aussi configurable (par défaut un nul en Suisse par équipes,
un gain sinon).

---

## Score principal

Vous choisissez le **score principal** du classement — points de match ou points
de partie. Par défaut, ce sont les **points de match** (sur les systèmes qui en
ont). L'autre est le **score secondaire** ; il ne tranche pas les égalités à lui
seul — vous décidez de l'utiliser ou non comme départage (voir ci‑dessous).

---

## Départages

À égalité de score principal, _Sharly Chess_ applique les départages que vous avez
configurés, dans l'ordre choisi. Deux familles sont disponibles.

**Départages spécifiques aux équipes :**

- **Points de match vs points de partie** — le score secondaire (celui qui n'est
  pas principal). Disponible uniquement sur les systèmes ayant des points de match.
- **Sonneborn‑Berger étendu** — un Sonneborn‑Berger pondéré par les scores des
  adversaires, en quatre variantes selon que l'on utilise les points de match ou de
  partie pour son propre résultat et pour la pondération.
- **Scores + force du calendrier (SSSC)** — combine le score d'une équipe et la
  force de son calendrier.
- **Confrontation directe étendue** — les résultats entre les équipes à égalité.
- **Nombre d'échiquiers** — pour chaque échiquier, son numéro multiplié par les
  points de partie qui y ont été marqués, le tout additionné : plus c'est bas,
  mieux c'est. Il récompense les points marqués sur les premiers échiquiers.
- **Résultats des premiers échiquiers** — les points de partie marqués à
  l'échiquier 1, puis à l'échiquier 2 en cas d'égalité, et ainsi de suite.
- **Élimination du dernier échiquier** — les points de partie marqués sur tous
  les échiquiers, puis sans le dernier en cas d'égalité, puis sans les deux
  derniers, et ainsi de suite.

Ces trois départages comptent les points marqués à chaque échiquier sur tout le
tournoi, quel que soit le·la joueur·euse qui y a joué. Ce sont les départages de
qualification d'une [coupe par équipes]({% link docs/running-an-event/knockout.fr.md %}),
et ils peuvent suivre la confrontation directe étendue dans un suisse ou un
toutes‑rondes, comme le prévoient les règlements _FIDE_.

**Départages standards** — beaucoup des départages individuels s'appliquent aussi
aux équipes : Buchholz (et ses variantes), Sonneborn‑Berger, Koya, confrontation
directe, scores progressifs, et d'autres.

{: .note }

> :information_source: Les départages pertinents dépendent du système : ceux qui
> font référence aux points de match (comme _Points de match vs points de partie_)
> ne sont proposés que là où les points de match existent — donc pas pour le Molter.

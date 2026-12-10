---
layout: page
title: L'onglet Appariements
permalink: /gerer-les-appariements/
page_id: managing-pairings
parent: Gérer un événement
nav_order: 500
---

# L'onglet Appariements

L'onglet **Appariements** est celui où se joue un tournoi, ronde après ronde : vous appariez la ronde, la publiez, saisissez les résultats au fil des parties, et gérez les joueur·euses qui arrivent en retard, prennent un bye ou quittent le tournoi. Cette page décrit l'onglet lui-même ; les pages suivantes décrivent chaque étape :

- **[Apparier une ronde]({% link docs/running-an-event/pairing-a-round.fr.md %})** : générer, vérifier, publier et désapparier les appariements, d'un tournoi ou de tous à la fois.
- **[Saisir les résultats]({% link docs/running-an-event/entering-results.fr.md %})** : la fenêtre de l'échiquier, le clavier, les parties ajournées et les corrections.
- **[Byes, absences et retards]({% link docs/running-an-event/byes-and-late-arrivals.fr.md %})** : les joueur·euses qui ne sont pas apparié·es comme les autres, l'historique d'un·e joueur·euse et les points de bonus ou de pénalité.

{: .note }
> :information_source: Dans un évènement par équipes, l'onglet affiche les **matchs** entre les équipes, chacun avec ses échiquiers, plutôt qu'une liste de parties, sauf dans un tournoi [Molter]({% link docs/team-tournaments/molter-tables.fr.md %}), où les échiquiers mêlent les joueur·euses de plusieurs équipes. Voir [Dérouler les rondes par équipes]({% link docs/team-tournaments/running-team-rounds.fr.md %}#pairings-and-the-match).

---

## L'onglet en un coup d'œil {#the-tab-at-a-glance}

![L'onglet Appariements pendant une ronde](/assets/images/pairings/pairings-tab.fr.webp)

1. **Recherche de joueur·euse** : tapez un nom pour trouver l'échiquier d'un·e joueur·euse.
2. **Rondes** : la première, la précédente, la suivante et la dernière ronde, et une liste pour aller directement à l'une d'elles. Une fois le tournoi terminé, la liste propose aussi son **Classement**.
3. **Tournois** : le tournoi précédent et le suivant de l'évènement, et une liste pour aller directement à l'un d'eux.
4. **Tous les tournois** : apparie ou publie d'un coup les tournois de l'évènement. Son badge indique combien sont prêts (voir [Apparier tous les tournois à la fois]({% link docs/running-an-event/pairing-a-round.fr.md %}#pairing-all-the-tournaments-at-once)).
5. **La barre d'outils de la ronde** :
   - **Info** ouvre les [informations d'appariement](#the-pairing-information) de la ronde.
   - **Protections** ouvre les [appariements interdits]({% link docs/running-an-event/prohibited-pairings.fr.md %}) du tournoi.
   - **Écarts** apparaît, avec un compteur, dès que le tournoi comporte une modification sortant des règles ou des recommandations de la _FIDE_ (voir [Mode FIDE]({% link docs/running-an-event/fide-mode.fr.md %}#deviations)).
   - Le bouton qui porte le nom du système d'appariement ouvre les **paramètres d'appariements** du tournoi.
   - **Apparier**, **Désapparier**, **Publier** et **Dépublier** apparaissent quand ils peuvent servir (voir [Apparier une ronde]({% link docs/running-an-event/pairing-a-round.fr.md %})).
6. **Tous / En jeu** : affiche tous les échiquiers, ou seulement les parties encore en cours. Le nombre de parties en cours est indiqué dans l'en-tête **Échiquier**.
7. **Saisie / Contrôle** : le comportement des [raccourcis clavier]({% link docs/running-an-event/entering-results.fr.md %}#entering-results-from-the-keyboard).
8. **Les joueur·euses qui ne sont pas sur un échiquier** : les joueur·euses **à apparier**, les **absent·es** et celles et ceux qui ont un **forfait ou un bye** à cette ronde, avec leur classement et leur état de pointage. Cliquez sur un·e joueur·euse pour lui donner un bye, le·la marquer absent·e ou l'apparier à la main (voir [Byes, absences et retards]({% link docs/running-an-event/byes-and-late-arrivals.fr.md %})). La colonne disparaît une fois tous les joueur·euses placé·es sur un échiquier.
9. **Les points** de chaque joueur·euse avant la ronde. Dans un [système accéléré]({% link docs/running-an-event/accelerations.fr.md %}), la colonne **Pts** inclut les points virtuels utilisés par l'appariement, et les points réels sont donnés entre crochets.
10. **Le résultat de chaque échiquier** : cliquez dessus pour ouvrir la [fenêtre de l'échiquier]({% link docs/running-an-event/entering-results.fr.md %}#the-board-window).

Cliquez sur le nom d'un·e joueur·euse, sur un échiquier ou dans la colonne de gauche, pour ouvrir son [historique]({% link docs/running-an-event/byes-and-late-arrivals.fr.md %}#the-players-record).

Quelques détails du tableau :

- Un numéro d'échiquier encadré est une **table fixe** : l'échiquier sur lequel un·e joueur·euse joue toujours.
- Un échiquier dont la partie ne compte pas pour le classement final, parce qu'un·e de ses joueur·euses n'a pas joué la moitié de ses parties (règle _FIDE_ 6.6), l'indique au survol.
- Une partie ajournée affiche **adj.** à la place du résultat.

{: .note }
> :information_source: L'onglet s'adapte au [système d'appariement]({% link docs/running-an-event/pairing-systems.fr.md %}) : un toutes-rondes n'a pas de liste de joueur·euses à apparier, et un [système coupe]({% link docs/running-an-event/knockout.fr.md %}) affiche à la place qui est encore en lice dans le tableau. Les tournois par équipes affichent chaque match avec ses échiquiers (voir [Les rondes par équipes]({% link docs/team-tournaments/running-team-rounds.fr.md %})).

---

## Les mises à jour en direct {#live-updates}

L'onglet suit ce qui se passe ailleurs sans être rechargé. Un résultat saisi sur un autre ordinateur, sur un téléphone ou sur un [écran de saisie des résultats]({% link docs/screens/screens.fr.md %}#accepting-input), et un pointage fait à l'accueil ou sur un écran de pointage, apparaissent aussitôt : les échiquiers dont le résultat change s'illuminent brièvement, et les joueur·euses qui se pointent passent d'une liste à l'autre. Une fois le dernier résultat de la ronde saisi, le bouton vers la ronde suivante apparaît.

Rien ne bouge sous vos yeux : tant que vous tapez, choisissez dans une liste ou avez une fenêtre ouverte, la mise à jour attend que vous ayez terminé.

L'administration fonctionne aussi sur **téléphone** : les résultats peuvent être saisis, et les appariements vérifiés, depuis la salle de jeu.

---

## Les informations d'appariement {#the-pairing-information}

Le bouton **Info** ouvre les informations d'appariement de la ronde : les joueur·euses regroupé·es par score, avec ce que le moteur d'appariement prend en compte pour chacun·e.

![Les informations d'appariement d'une ronde](/assets/images/pairings/pairing-info.fr.webp)

| Colonne | Signification |
|---|---|
| **N°** | Le numéro d'appariement du·de la joueur·euse. |
| **Préf.** | La couleur que le·la joueur·euse devrait recevoir : en minuscule pour une préférence faible, en majuscule pour une préférence forte, et soulignée pour une préférence absolue (une couleur qu'il ou elle doit recevoir). Survolez-la pour lire laquelle. |
| **Flotteurs** | Si le·la joueur·euse a été déplacé·e vers un groupe de score supérieur ou inférieur il y a deux rondes et à la dernière ronde. |
| **C2** | Si le·la joueur·euse peut encore être exempt·e (critère _FIDE_ C2) : on ne peut l'être qu'une seule fois. |
| **Adversaires** | Les numéros d'appariement des adversaires déjà rencontré·es. |
| **Couleurs** | Les couleurs jouées jusqu'ici. |

Servez-vous-en pour comprendre un appariement, ou pour vérifier un appariement fait à la main.

---

## Le classement {#the-ranking}

Une fois un tournoi terminé, son **Classement** est proposé à la fin de la liste des rondes, après la dernière ronde.

![Le classement d'un tournoi terminé](/assets/images/pairings/ranking.fr.webp)

Le classement donne pour chaque joueur·euse son rang, son classement Elo, sa catégorie, son genre, sa fédération, ses points, ses départages et sa performance. Survolez l'icône à côté d'un nom pour voir les parties du·de la joueur·euse. Un·e joueur·euse qui a déclaré forfait définitif est signalé·e par **Forfait définitif**, et les joueur·euses retiré·es du classement, parce qu'ils ou elles n'ont pas joué la moitié de leurs parties (règle _FIDE_ 6.6), sont listé·es à part sous **Non classé·es**.

Quand le tournoi utilise le [départage **Manuel**]({% link docs/running-an-event/tie-breaks.fr.md %}#the-manual-tie-break), les joueur·euses encore à égalité peuvent être déplacé·es à la souris pour fixer leur ordre, et **Réinitialiser le départage manuel** les remet en place. Le classement d'un tournoi en cours est donné par les [documents]({% link docs/documents/index.fr.md %}) et les [écrans de classement]({% link docs/screens/screens.fr.md %}).

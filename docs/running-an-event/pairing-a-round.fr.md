---
layout: page
title: Apparier une ronde
permalink: /apparier-une-ronde/
page_id: pairing-a-round
parent: L'onglet Appariements
grand_parent: Événements individuels
nav_order: 10
---

# Apparier une ronde

Une ronde passe par trois étapes dans l'[onglet Appariements]({% link docs/running-an-event/managing-pairings.fr.md %}) : vous l'**appariez**, vérifiez les appariements, puis les **publiez** pour que les joueur·euses les voient. Cette page décrit chaque étape, pour un tournoi ou pour tous les tournois de l'évènement à la fois.

---

## Avant d'apparier {#before-pairing}

Avant que la ronde ne soit appariée, la colonne de gauche liste les joueur·euses **à apparier**, avec leur état de pointage, et celles et ceux qui sont absent·es ou ont un forfait ou un bye.

![Une ronde qui attend d'être appariée](/assets/images/pairings/round-to-pair.fr.webp)

Vérifiez la liste : marquez absent·es les joueur·euses qui ne sont pas arrivé·es, et donnez leur bye à celles et ceux qui l'ont demandé (voir [Byes, absences et retards]({% link docs/running-an-event/byes-and-late-arrivals.fr.md %})). Si vous utilisez le [pointage]({% link docs/running-an-event/check-in-process.fr.md %}), les joueur·euses qui se sont pointé·es sont déjà marqué·es présent·es.

Le bouton **Apparier** ne peut pas être utilisé, et indique pourquoi, quand :

- le tournoi compte moins de joueur·euses que de rondes ;
- un résultat manque dans une ronde précédente ;
- tous les joueur·euses restant à apparier sont absent·es : un bouton **Marquer tou·tes les joueur·euses « Présent·e »** apparaît alors à côté.

---

## Apparier {#pairing}

Cliquez sur **Apparier**. Son menu propose deux choix :

![Le bouton Apparier et son menu](/assets/images/pairings/pair-menu.fr.webp){: .window}

- **Apparier** génère les appariements, à publier plus tard.
- **Apparier et publier** génère les appariements et les publie aussitôt, quand vous n'avez pas besoin de les vérifier avant.

Le bouton garde le dernier choix que vous avez fait, pour tout l'évènement.

Selon la ronde, une ou plusieurs fenêtres s'ouvrent avant que les appariements ne soient générés.

### Le rappel des classements {#the-ratings-reminder}

Avant la première ronde, et avant la première ronde de chaque [période de classement]({% link docs/running-an-event/rating-periods.fr.md %}), une fenêtre rappelle que les classements des joueur·euses doivent peut-être être mis à jour. Son menu **Mettre à jour** ouvre la mise à jour des classements ou une source de données ; **Continuer** poursuit l'appariement.

![Le rappel de mise à jour des classements](/assets/images/pairings/ratings-reminder.fr.webp){: .window}

Voir [Classements]({% link docs/running-an-event/ratings.fr.md %}#vérifier-les-classements-avec-les-listes).

### Les joueur·euses absent·es {#the-absent-players}

Quand des joueur·euses sont marqué·es absent·es, la fenêtre **Joueur·euses absent·es** demande quoi faire de chacun·e :

![La fenêtre des joueur·euses absent·es](/assets/images/pairings/absents.fr.webp){: .window}

- **Ne pas apparier à la ronde N (forfait)** : le·la joueur·euse reçoit un forfait (zéro point) pour cette ronde, reste dans le tournoi, et reste absent·e pour les rondes suivantes, où la fenêtre posera de nouveau la question.
- **Forfait définitif** : le·la joueur·euse reçoit un forfait pour cette ronde et toutes les suivantes, et perd les byes qu'il ou elle avait demandés.
- **Apparier à la ronde N** : le·la joueur·euse est apparié·e, et marqué·e présent·e pour les rondes suivantes, par exemple parce que l'on sait qu'il ou elle est en route.

**Appliquer à tout·es** fixe le même choix pour tous les joueur·euses d'un coup. **Valider** (ou **Valider et apparier**) applique les choix et poursuit l'appariement.

Quand plus de la moitié des joueur·euses sont absent·es, ce qui signifie le plus souvent que le pointage n'a pas été fait, la fenêtre propose deux choix à la place : **Marquer « Présent·e » (recommandé)**, pour apparier tout le monde, ou **Ne pas apparier à la ronde N**, pour n'apparier que les présent·es. Chacun indique combien de joueur·euses seront apparié·es.

### Les paramètres d'appariements {#the-pairing-settings}

Avant la première ronde, quand le système d'appariement a des paramètres, la fenêtre **Paramètres d'appariements** permet de les vérifier une dernière fois. Ils ne peuvent plus être modifiés une fois la première ronde appariée.

![Les paramètres d'un système accéléré](/assets/images/pairings/pairing-settings.fr.webp){: .window}

- **Couleur initiale** : la couleur donnée au·à la joueur·euse le mieux classé·e à la première ronde, ou **Aléatoire**. Les autres couleurs de la ronde en découlent.
- **Groupes d'accélération**, pour un [système accéléré]({% link docs/running-an-event/accelerations.fr.md %}) : les numéros d'appariement de chaque groupe, avec les plages recommandées et le nombre de joueur·euses de chaque groupe. **Imprimer les règles** imprime les règles du système, à afficher dans la salle de jeu.
- Pour un [toutes-rondes]({% link docs/running-an-event/pairing-systems.fr.md %}#round-robin) : la façon dont les numéros d'appariement sont choisis (ils peuvent être tirés au sort) et, pour un toutes-rondes double, si les deux dernières rondes du premier cycle sont inversées.
- Pour un tournoi [Keizer]({% link docs/running-an-event/keizer.fr.md %}) ou en [système coupe]({% link docs/running-an-event/knockout.fr.md %}), les paramètres du système, décrits sur sa page.

### Les autres avertissements {#other-warnings}

_Sharly Chess_ s'arrête avant d'apparier, et indique pourquoi, quand :

- la ronde précédente n'est pas terminée : la fenêtre liste les joueur·euses restant à apparier, les absent·es sans forfait ni bye et les échiquiers sans résultat ;
- le système d'appariement jouera un autre nombre de rondes que celui du calendrier, comme un toutes-rondes quand le nombre de joueur·euses change : la fenêtre donne les deux nombres et demande s'il faut continuer ;
- un appariement enfreindrait un critère absolu du système d'appariement : la fenêtre le nomme, et demande une confirmation.

Quand une partie précédente est [ajournée]({% link docs/running-an-event/entering-results.fr.md %}#adjourned-games), l'appariement se fait en comptant la partie comme nulle, et une fenêtre l'indique :

![La ronde a été appariée avec une partie ajournée](/assets/images/pairings/adjourned-info.fr.webp){: .window}

---

## Publier les appariements {#publishing-the-pairings}

Une ronde que vous venez d'apparier n'est pas encore publique : les écrans continuent d'afficher la ronde précédente, et les services en ligne (_Sharly-Chess.com_, _Chess-Results_, le site de la _FFE_, les envois personnalisés) ne la reçoivent pas. Vous pouvez vérifier les appariements, les modifier et les imprimer avant que quiconque ne les voie. Un bandeau le rappelle tant que le tournoi est affiché sur un écran ou configuré pour un service en ligne.

![Une ronde appariée mais pas encore publiée](/assets/images/pairings/unpublished.fr.webp)

Quand les appariements sont prêts, cliquez sur **Publier** : les écrans affichent la nouvelle ronde, et les services en ligne la reçoivent lors de leur prochain envoi.

- Une ronde peut être publiée lorsque toutes les rondes précédentes sont terminées (tous leurs résultats saisis ; une partie ajournée est considérée saisie), et pas pendant qu'elle est appariée manuellement.
- Publier une ronde publie aussi les rondes précédentes qui ne le sont pas encore : dans un toutes-rondes, vous pouvez passer directement à la ronde qui va commencer.
- La dernière ronde publiée peut être **dépubliée** tant qu'aucune de ses parties n'a de résultat, pour masquer à nouveau ses appariements le temps de les corriger.
- Désapparier une ronde publiée la dépublie : l'apparier à nouveau ne l'affiche pas avant que vous ne la publiiez.
- Les résultats des rondes qui suivent la dernière ronde publiée ne sont pas publics : les écrans et les services en ligne les affichent comme non joués. Les forfaits et les byes, qui font partie des appariements, sont affichés.
- Quand le tournoi est affiché sur des écrans ou envoyé à des services en ligne, les résultats d'une ronde se saisissent une fois celle-ci publiée. La [fenêtre de l'échiquier]({% link docs/running-an-event/entering-results.fr.md %}#results-of-a-round-not-published-yet) peut toutefois la déverrouiller, pour saisir des résultats à l'avance.

Lorsqu'une ronde précédente n'est pas terminée, le bandeau indique la ronde qui retient la publication.

Dans les systèmes dont les appariements sont connus d'avance (Toutes-rondes, Toutes-rondes par équipes, Molter et Scheveningen), chaque ronde appariée est envoyée aux services en ligne dès qu'elle l'est, publiée ou non, et peut être imprimée. Publier une ronde fait alors passer les écrans à cette ronde et envoie ses résultats. Dans un **toutes-rondes**, toutes les rondes sont appariées d'un coup avec le bouton **Apparier le tournoi**, et c'est la publication de la ronde suivante qui fait avancer le tournoi : une fois la ronde précédente terminée, elle devient la ronde en cours.

---

## Apparier tous les tournois à la fois {#pairing-all-the-tournaments-at-once}

Quand un évènement compte plusieurs tournois, le bouton **Tous les tournois**, en haut à droite de l'onglet, les apparie ou les publie d'un coup. Son badge indique combien de tournois sont prêts.

![La fenêtre Tous les tournois](/assets/images/pairings/all-tournaments.fr.webp){: .window}

La fenêtre liste :

- **À apparier** : les tournois dont la ronde suivante peut être appariée : les tournois suisses, Keizer et en système coupe.
- **À publier** : les tournois dont une ronde appariée attend d'être publiée, comme les toutes-rondes et les tournois à tables fixes, une fois les rondes précédentes terminées.
- **Indisponibles** : les tournois qui doivent être appariés depuis leur propre page, et pourquoi. La première ronde, une ronde qui ouvre une nouvelle [période de classement]({% link docs/running-an-event/rating-periods.fr.md %}) et une ronde qui demande une confirmation s'apparient toujours depuis la page de leur tournoi.

Cochez les tournois et les rondes à traiter, puis choisissez **Apparier**, **Apparier et publier** ou **Publier**. Les joueur·euses absent·es de chaque tournoi coché sont listé·es en dessous, avec les mêmes choix que la [fenêtre des absent·es](#the-absent-players) et un **Appliquer à tout·es**. Un tournoi que vous décochez, comme un blitz ponctuel, reste décoché la fois suivante.

---

## Apparier les joueur·euses laissé·es de côté {#pairing-the-players-left-out}

Quand des joueur·euses restent en dehors d'une ronde déjà appariée, par exemple un·e joueur·euse dont vous avez annulé le forfait, **Appariements complémentaires** apparie entre eux les joueur·euses à apparier, sans toucher aux échiquiers déjà appariés. Pour apparier un·e seul·e joueur·euse à la main, voir [Les retards]({% link docs/running-an-event/byes-and-late-arrivals.fr.md %}#late-arrivals).

---

## Désapparier une ronde {#unpairing-a-round}

**Désapparier** supprime tous les appariements de la ronde. Le bouton est proposé tant qu'aucune partie de la ronde n'a de résultat.

Désapparier une ronde publiée demande d'abord une confirmation :

![L'avertissement affiché avant de désapparier une ronde publiée](/assets/images/pairings/unpair-warning.fr.webp){: .window}

Les joueur·euses sont peut-être déjà installé·es, et les modifications faites à la main sont perdues : mieux vaut corriger les appariements à la main (voir [Les retards]({% link docs/running-an-event/byes-and-late-arrivals.fr.md %}#late-arrivals)). Confirmer fait aussi passer la ronde en **mode non sécurisé**, où les autres modifications protégées sont permises sans avertissement ; le mode prend fin quand vous affichez une autre ronde.

{: .note }
> :information_source: En [mode FIDE]({% link docs/running-an-event/fide-mode.fr.md %}), les modifications que le règlement _FIDE_ n'autorise pas sont refusées, sauf si le tournoi quitte le mode FIDE, et celles qu'il autorise sont confirmées et consignées une à une.

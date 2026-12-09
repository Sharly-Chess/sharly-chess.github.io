---
layout: page
title: Saisir les résultats
permalink: /saisir-les-resultats/
page_id: entering-results
parent: L'onglet Appariements
grand_parent: Événements individuels
nav_order: 20
---

# Saisir les résultats

Les résultats se saisissent dans l'[onglet Appariements]({% link docs/running-an-event/managing-pairings.fr.md %}), échiquier par échiquier à la souris ou rapidement au clavier. Ils peuvent aussi être saisis par les joueur·euses elles-mêmes et eux-mêmes, sur une tablette dans la salle de jeu.

---

## La fenêtre de l'échiquier {#the-board-window}

Cliquez sur le résultat d'un échiquier pour ouvrir sa fenêtre.

![La fenêtre de l'échiquier, avec les résultats non comptabilisés, les pénalités et l'ajournement affichés](/assets/images/pairings/board-window.fr.webp){: .window}

- **1 – 0**, **½ – ½** et **0 – 1** : le résultat de la partie.
- **1 – F**, **F – F** et **F – 1** : un forfait, quand un·e joueur·euse n'a pas joué. **F – F** ne donne la partie à personne.
- **Effacer le résultat** supprime le résultat, pour une partie saisie par erreur.
- **Désapparier** retire les deux joueur·euses de l'échiquier, par exemple quand ils ou elles ont joué contre le mauvais adversaire. Ils et elles retournent dans la liste des joueur·euses à apparier.
- **Permuter Blancs/Noirs** échange les couleurs, quand les joueur·euses se sont assis·es du mauvais côté de l'échiquier.

**Accéder aux résultats non homologués, pénalisés et ajournés** affiche les résultats rarement utiles :

- **Non comptabilisés pour le classement Elo** : **1 – 0 (U)**, **½ – ½ (U)** et **0 – 1 (U)** comptent dans le tournoi mais ne sont pas envoyés pour le classement, pour une partie jouée mais qui ne doit pas être classée.
- **Pénalité** : **½ – 0**, **0 – 0** et **0 – ½**, quand l'arbitre donne à l'un·e des joueur·euses ou aux deux moins de points que la partie ne leur en aurait donné, à titre de sanction. **Pénalité non comptabilisée pour le classement Elo** donne les mêmes résultats, sans les envoyer pour le classement.
- **Ajournée**, pour une partie qui n'est pas terminée (voir [Les parties ajournées](#adjourned-games)).

---

## Saisir les résultats au clavier {#entering-results-from-the-keyboard}

Avec une liste de résultats imprimée, le clavier est le moyen le plus rapide de les saisir :

1. Vérifiez que **Saisie** est sélectionné, en haut à droite de l'onglet.
2. Cliquez sur un échiquier, n'importe où sur sa ligne sauf sur le bouton du résultat, pour le sélectionner.
3. Tapez le résultat. L'échiquier suivant est aussitôt sélectionné : vous pouvez taper le résultat suivant sans attendre.

| Touche | Résultat |
|---|---|
| **1** | Victoire Blancs (dans un évènement par équipes, l'équipe de gauche) |
| **2** | Victoire Noirs (dans un évènement par équipes, l'équipe de droite) |
| **3** | Nulle |
| **0** | Pas de résultat : efface le résultat |
| **A** | Ajournée, dans les systèmes qui le permettent |
| **↑** / **↓** | L'échiquier du dessus ou du dessous |
| **Maj** + **←** / **→** | La ronde précédente ou suivante |
| **Maj** + **↑** / **↓** | Le tournoi précédent ou suivant |

Les chiffres du pavé numérique fonctionnent aussi. Les raccourcis sont rappelés dans l'infobulle de **Raccourcis clavier**, au-dessus des boutons. Voir [Raccourcis clavier]({% link docs/getting-started/keyboard-shortcuts.fr.md %}) pour tous les autres. En [mode FIDE]({% link docs/running-an-event/fide-mode.fr.md %}#corriger-la-ronde-précédente), un résultat modifié dans la ronde précédente est confirmé échiquier par échiquier.

---

## Contrôler les résultats {#checking-the-results}

Une fois tous les résultats saisis, vous pouvez les contrôler en les tapant une seconde fois :

1. Sélectionnez **Contrôle**, en haut à droite de l'onglet.
2. Cliquez sur le premier échiquier, puis retapez les résultats à partir de la même liste.

Tant que le résultat tapé correspond à celui qui a été saisi, l'échiquier suivant est sélectionné. Sinon, l'échiquier passe en rouge, un son est émis, et les touches sont ignorées jusqu'à ce que vous sélectionniez de nouveau un échiquier : vérifiez la feuille de partie, corrigez le résultat si besoin, puis continuez.

![Un résultat qui ne correspond pas, en mode Contrôle](/assets/images/pairings/verify-mismatch.fr.webp)

**En jeu**, à côté de **Tous**, n'affiche que les parties encore en cours, ce qui permet de voir les résultats qui manquent encore avant la fin de la ronde.

![Les parties encore en cours](/assets/images/pairings/in-play.fr.webp)

---

## Les résultats saisis par les joueur·euses {#results-entered-by-the-players}

Plutôt que de saisir les résultats vous-même, vous pouvez laisser les joueur·euses saisir le leur sur une tablette ou un ordinateur dans la salle de jeu : tout écran d'appariements peut accepter la saisie des résultats (voir [Saisie sur l'écran]({% link docs/screens/single-screens.fr.md %}#accepting-input)). Cela fait gagner du temps à la table d'arbitrage et évite les erreurs, chacun·e vérifiant le résultat de sa propre partie.

Les résultats saisis sur un écran, ou par un·e autre arbitre, apparaissent aussitôt dans votre onglet.

{: .tip }
> :point_right: Afficher les résultats de la ronde sur un vidéoprojecteur permet aux joueur·euses de vérifier que leur partie a été correctement enregistrée, ce qui réduit les erreurs et les questions.

---

## Les parties ajournées {#adjourned-games}

Dans les tournois suisses et toutes-rondes, individuels ou par équipes, une partie qui ne peut pas être terminée à temps peut être enregistrée comme **Ajournée**. Son échiquier affiche **adj.** :

- La partie compte comme nulle jusqu'à ce que son résultat soit saisi, ce qui peut se faire à tout moment, même plusieurs rondes plus tard.
- La ronde est considérée comme terminée : la ronde suivante peut être publiée et appariée. Une fenêtre indique alors que la ronde a été appariée avec une partie ajournée comptée comme nulle.
- Le classement indique qu'il est provisoire, et le TRF donne la partie comme un résultat inconnu.

En [mode FIDE]({% link docs/running-an-event/fide-mode.fr.md %}), et dans les tournois suisses par équipes, un résultat autre qu'une nulle saisi après l'appariement de la ronde suivante demande une confirmation et est consigné.

---

## Les résultats d'une ronde pas encore publiée {#results-of-a-round-not-published-yet}

Quand le tournoi est affiché sur des écrans ou envoyé à des services en ligne, les résultats d'une ronde se saisissent une fois la ronde [publiée]({% link docs/running-an-event/pairing-a-round.fr.md %}#publishing-the-pairings), pour que les écrans n'affichent jamais de résultats pour des appariements que les joueur·euses n'ont pas vus. La fenêtre de l'échiquier d'une telle ronde le signale, et son bouton **Déverrouiller** permet tout de même de saisir des résultats, par exemple pour enregistrer à l'avance les forfaits d'un·e joueur·euse dont on sait qu'il ou elle ne viendra pas. Ces résultats restent cachés au public jusqu'à la publication de la ronde.

---

## Corriger les résultats {#correcting-results}

Tout résultat peut être corrigé en rouvrant la fenêtre de son échiquier.

Pour éviter les modifications accidentelles, _Sharly Chess_ vous avertit avant que vous ne modifiiez une ronde passée. Vous pouvez alors passer en **mode non sécurisé**, qui permet les autres modifications de la même ronde sans avertissement. Afficher une autre ronde fait sortir de ce mode.

En [mode FIDE]({% link docs/running-an-event/fide-mode.fr.md %}#corriger-la-ronde-précédente), il n'y a pas de mode non sécurisé : chaque modification de la ronde précédente est confirmée et consignée, et les rondes plus anciennes ne peuvent pas être modifiées sans quitter le mode FIDE. Un résultat erroné d'une ronde plus ancienne peut toutefois être [corrigé pour le rapport Elo]({% link docs/running-an-event/fide-mode.fr.md %}#corriger-une-partie-pour-le-rapport-elo), sans modifier les appariements ni le classement.

---
layout: page
title: Chess960
parent: Plug-ins (extensions)
permalink: /plugins/chess960
page_id: plugins-chess960
nav_order: 160
---

# Chess960

Aux échecs Chess960 (aussi appelés échecs aléatoires Fischer), les parties commencent à partir de l'un des 960 placements possibles des pièces sur la première rangée, le Roi entre les deux Tours et les Fous sur des cases de couleurs opposées. La même position de départ est en général tirée pour tous les échiquiers d'une ronde, juste avant la ronde.

Le plug-in **Chess960** montre cette position aux joueur·euses, sur les écrans de la salle de jeu. Appariez et arbitrez le tournoi comme d'habitude : le plug-in ne change ni les appariements ni les résultats.

Pour l'utiliser, [installez le plug-in]({% link docs/plugins/index.fr.md %}), et activez-le dans la section **Plug-ins** de la configuration de l'évènement.

## L'écran Chess960 {#the-chess960-screen}

Dans l'onglet **Affichage** › **Écrans**, choisissez **Créer un écran** › **Chess960**.

![La fenêtre d'un nouvel écran Chess960](/assets/images/plugins/chess960-window.fr.webp){: .window}

- **Numéro de la position de départ** : le numéro de la position, de 1 à 960. L'échiquier à côté affiche la position au fil de la saisie. La position 518 est la position de départ habituelle des échecs.
- **Tirer au sort** tire un numéro au hasard.
- **Voir toutes les positions Chess960** ouvre le document **Toutes les positions Chess960**, qui liste chaque position avec son numéro : imprimez-le pour tirer la position à la main, aux dés ou dans une liste.

Les autres réglages sont ceux de tous les [écrans]({% link docs/screens/single-screens.fr.md %}). Tant qu'aucun numéro n'est donné, l'écran indique que la position n'est pas encore choisie.

Avant chaque ronde, modifiez l'écran et donnez-lui le nouveau numéro : les écrans qui l'affichent sont mis à jour aussitôt. Ajoutez l'écran à un [écran rotatif]({% link docs/screens/rotators.fr.md %}) pour l'afficher en alternance avec les appariements.

---
layout: page
title: Chess960
parent: Plugins
permalink: /plugins/chess960
page_id: plugins-chess960
nav_order: 160
---

# Chess960

In Chess960 (also called Fischer random chess), the games start from one of the 960 possible shuffles of the pieces on the first rank, with the King between the two Rooks and the Bishops on squares of opposite colours. The same start position is usually drawn for all the boards of a round, just before the round.

The **Chess960** plugin shows that position to the players, on the screens of the playing hall. Pair and run the tournament as usual: the plugin does not change the pairings or the results.

To use it, [install the plugin]({% link docs/plugins/index.en.md %}), and turn it on in the **Plugins** section of the event's configuration.

## The Chess960 screen {#the-chess960-screen}

On the **Display** › **Screens** tab, choose **Create a screen** › **Chess960**.

![The window of a new Chess960 screen](/assets/images/plugins/chess960-window.en.webp){: .window}

- **Start position number**: the number of the position, from 1 to 960. The board next to it shows the position as you type. Position 518 is the usual start position of chess.
- **Randomize** draws a number at random.
- **See all Chess960 positions** opens the **All Chess960 positions** document, which lists every position with its number: print it to draw the position by hand, with dice or from a list.

The other settings are those of every [screen]({% link docs/screens/single-screens.en.md %}). Until a number is given, the screen says that the position is not set yet.

Before each round, edit the screen and give it the new number: the screens showing it are updated at once. Add the screen to a [rotator]({% link docs/screens/rotators.en.md %}) to show it in turn with the pairings.

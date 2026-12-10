---
layout: page
title: The Tournaments tab
permalink: /tournaments-tab/
page_id: tournaments-tab
parent: Managing Tournaments
grand_parent: Running an Event
nav_order: 20
---

# The Tournaments tab

Each tournament of the event is a card, or a line of the list (the buttons next to **Details** switch between the two):

![The Tournaments tab, one tournament under way](/assets/images/tournaments/tournaments-tab.en.webp)

The card shows the state of the tournament and its progress (rounds paired out of the total), its players and their rating range, its time control, its pairing system, its criteria and its tie-breaks, with the <i class="bi-gear"></i> button that sets them (see [Tie-breaks]({% link docs/running-an-event/tie-breaks.en.md %})). The connections to the sites the tournament is uploaded to, if any, are listed too. **Details** shows more: the rating retrieval, the schedule, the arbiters…

Drag a card by <i class="bi-arrows-move"></i> to reorder the tournaments: the order is that of the selectors, the documents and the screens.

At the bottom of the card, <i class="bi-pencil"></i> edits the tournament, <i class="bi-copy"></i> duplicates it and <i class="bi-trash"></i> deletes it, after a confirmation that lists what goes with it. **Pairings** opens its [Pairings tab]({% link docs/running-an-event/managing-pairings.en.md %}).

A **duplicated** tournament has the settings of the original, with its tie-breaks and its [prizes]({% link docs/running-an-event/prize-list.en.md %}), but no players and no pairings: use it for the other sections of an event.

## The Actions menu {#the-actions-menu}

![The Actions menu of a tournament](/assets/images/tournaments/actions-menu.en.webp){: .window}

- **Update players**: the players' ratings and data from the latest lists (see [Ratings]({% link docs/running-an-event/ratings.en.md %}#checking-the-ratings-against-the-lists)).
- **Documents**: the [documents]({% link docs/documents/index.en.md %}) of the tournament.
- **Import** and **Export**: see [Importing and exporting tournaments]({% link docs/running-an-event/importing-tournaments.en.md %}).
- **Delete unpaired players**: once the tournament has started, deletes the players who were never paired, such as the registered players who did not come.
- **Choose a random player**: draws a player of the tournament, and shows their board in the current round, for a prize draw between rounds.

![The Random player window](/assets/images/tournaments/random-player-window.en.webp){: .window}

[Plugins]({% link docs/plugins/index.en.md %}) can add their own items, such as a link to the page of the tournament on the _FFE_ site.

The **Actions** menu at the top of the tab holds the actions on all the tournaments, such as [distributing the players]({% link docs/running-an-event/distributing-players.en.md %}).

## Changing a tournament once it has started {#changing-a-tournament-once-it-has-started}

Most settings can still be changed once a tournament has started, such as the number of rounds to add a round, or the tie-breaks. In [FIDE mode]({% link docs/running-an-event/fide-mode.en.md %}#settings-that-are-fixed), the settings that the pairings depend on are fixed, and changing them takes a double warning and is logged.

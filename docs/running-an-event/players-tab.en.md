---
layout: page
title: The Players tab
permalink: /players-tab/
page_id: players-tab
parent: Managing Players
grand_parent: Running an Event
nav_order: 10
---

# The Players tab

The **Players** tab lists all the players of the event, across all its tournaments.

![The Players tab](/assets/images/players/players-tab.en.webp)

- The **search** field, above the table, finds players by name, club, identifier…; the counter next to it says how many players are shown.
- Click a heading to sort by that column, and use the filters under the headings to show only some players: a tournament, a federation, a club, the players not checked in…
- **Columns** chooses the columns shown: the ratings, the age category, the contact details, the identifiers, the plugins' columns such as the _FFE_ league…
- The icons of each row show the check-in status of the player (click it to [check them in or out]({% link docs/running-an-event/check-in-process.en.md %})), whether an email or a phone number is known (click to copy it), and the identifiers, linked to the player's page on the _FIDE_ or national site.
- The buttons at the top of the tab **Add** a player, **Import** and **Export** players (see [Importing and exporting players]({% link docs/running-an-event/importing-players.en.md %})), **Update** them from the [data sources]({% link docs/running-an-event/updating-players.en.md %}), and open the **Check-in**.

The players table can be used from the keyboard, too (see [Keyboard shortcuts]({% link docs/getting-started/keyboard-shortcuts.en.md %}#in-the-players-table)).

<i class="bi-pencil"></i> opens the [player form]({% link docs/running-an-event/adding-players.en.md %}#the-player-form), and the <i class="bi-three-dots"></i> menu of a row offers:

![The menu of a row](/assets/images/players/row-menu.en.webp){: .window}

- **Record**: the [tournament record](#the-tournament-record) of the player.
- **Replace**: replaces the player by another one, keeping their games, when the wrong player was added by mistake.
- **Delete**: removes the player from the event. A player who has already been paired cannot be deleted: [withdraw]({% link docs/running-an-event/byes-and-late-arrivals.en.md %}#players-who-leave-the-tournament) them instead.

## The tournament record {#the-tournament-record}

The record of a player lists their rounds: the result, the colour and the opponent of each game, with the rating change it brings, and the new _FIDE_ rating it leads to.

![The tournament record of a player](/assets/images/players/record-window.en.webp)

The rounds not paired yet can be given a bye from the record; the rounds already paired are changed on the [Pairings tab]({% link docs/running-an-event/managing-pairings.en.md %}). **Withdraw from tournament** withdraws the player from the rounds to come (see [Byes, absences and late arrivals]({% link docs/running-an-event/byes-and-late-arrivals.en.md %})).

## Changing tournaments and teams {#changing-tournaments-and-teams}

At the start of an event, it's common for players to switch between tournaments — for example, from an Open section to an under 1600 Elo section. You can update a player’s tournament assignment directly from the **Tournament** field in the Players table.

In a **team event** the same table instead offers a **Team** field, so you can move a player from one team to another the same way.

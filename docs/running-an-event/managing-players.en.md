---
layout: page
title: Managing Players
permalink: /managing-players/
page_id: managing-players
parent: Running an Event
nav_order: 300
---

# Managing Players

The player list, accessible via the **Players** item in the navigation menu, displays all players added to the Event — across all Tournaments.

You can sort and filter the table using the column headers, making it easy to manage large lists of participants.

## The players table {#the-players-table}

![The Players tab](/assets/images/players/players-tab.en.webp)

- The **search** field, above the table, finds players by name, club, identifier…; the counter next to it says how many players are shown.
- Click a heading to sort by that column, and use the filters under the headings to show only some players: a tournament, a federation, a club, the players not checked in…
- **Columns** chooses the columns shown: the ratings, the age category, the contact details, the identifiers, the plugins' columns such as the _FFE_ league…
- The icons of each row show the check-in status of the player (click it to [check them in or out]({% link docs/running-an-event/check-in-process.en.md %})), whether an email or a phone number is known (click to copy it), and the identifiers, linked to the player's page on the _FIDE_ or national site.
- The buttons at the top of the tab **Add** a player, **Import** and **Export** players (see [Importing and exporting players]({% link docs/running-an-event/importing-players.en.md %})), **Update** them from the [data sources](#updating-players-from-the-latest-databases), and open the **Check-in**.

The players table can be used from the keyboard, too (see [Keyboard shortcuts]({% link docs/getting-started/keyboard-shortcuts.en.md %}#in-the-players-table)).

<i class="bi-pencil"></i> opens the [player form](#the-player-form), and the <i class="bi-three-dots"></i> menu of a row offers:

![The menu of a row](/assets/images/players/row-menu.en.webp){: .window}

- **Record**: the [tournament record](#the-tournament-record) of the player.
- **Replace**: replaces the player by another one, keeping their games, when the wrong player was added by mistake.
- **Delete**: removes the player from the event. A player who has already been paired cannot be deleted: [withdraw]({% link docs/running-an-event/byes-and-late-arrivals.en.md %}#players-who-leave-the-tournament) them instead.

## Adding Players

Players can be added using the **Add Player** button.

While you can enter a player's details manually, it’s often quicker and more reliable to use the **_FIDE_ database** or a local federation database (provided via a
[plugin]({% link docs/plugins/index.en.md %})) to search and import existing player records. See the [Player Databases]({% link docs/player-databases/index.en.md %}) section for more details on installing and using these databases.

The search can be **narrowed** with the filter button next to the search field: by **federation**, **gender**, **age category** and **club** (plus licence and league for _FFE_ searches). The **Use a tournament's criteria** button fills the filters in one go from the [criteria]({% link docs/running-an-event/managing-tournaments.en.md %}#criteria) of any tournament of the event — handy when registering players section by section.

To add many players at once from a CSV file, see [Importing and exporting players]({% link docs/running-an-event/importing-players.en.md %}).

## The player form {#the-player-form}

![The Edit player window](/assets/images/players/player-window.en.webp)

| Section | Fields |
|---|---|
| **Identity** | The name and first name, the date of birth (or only the year), the gender, the email and phone number, the club and the federation, the _FIDE_ ID and title. The identifiers found in a data source are locked: a data source sets them. [Plugins]({% link docs/plugins/index.en.md %}) add their own fields, such as the licence number and the league with the _FFE_ plugin. |
| **Tournament** | The **Tournament** of the player. **Fixed board**: the board the player is always given, for a player with a disability for instance. **Eligible for byes**: turned off, no half-point bye can be given to the player. **Owed** and **Paid**: the entry fee. **Comment**: a note of your own, which can also make up a [prize category]({% link docs/running-an-event/prize-list.en.md %}#criteria). |
| **Ratings** | The rating used in the tournament, and the official _FIDE_ rating with the player's K factor (see [Ratings]({% link docs/running-an-event/ratings.en.md %}#the-player-form)). |

Once the tournament has started, a player added to it can **replace** a player who leaves, from a given round: they take over their seat and their opponents.

## The tournament record {#the-tournament-record}

The record of a player lists their rounds: the result, the colour and the opponent of each game, with the rating change it brings, and the new _FIDE_ rating it leads to.

![The tournament record of a player](/assets/images/players/record-window.en.webp)

The rounds not paired yet can be given a bye from the record; the rounds already paired are changed on the [Pairings tab]({% link docs/running-an-event/managing-pairings.en.md %}). **Withdraw from tournament** withdraws the player from the rounds to come (see [Byes, absences and late arrivals]({% link docs/running-an-event/byes-and-late-arrivals.en.md %})).

## Changing Tournaments and Teams

At the start of an event, it's common for players to switch between tournaments — for example, from an Open section to an under 1600 Elo section. You can update a player’s tournament assignment directly from the **Tournament** field in the Players table.

In a **team event** the same table instead offers a **Team** field, so you can move a player from one team to another the same way.

### Players in several tournaments {#players-in-several-tournaments}

When the event **allows multi-tournament players** (see [Creating an event]({% link docs/running-an-event/creating-an-event.en.md %}#creating-an-event)), the same player can be added to several tournaments of the event, for a rapid and a blitz on the same weekend for instance: add them again, choosing the other tournament. A player can be entered only once in each tournament.

## Updating Players from the Latest Databases

To keep the players' information up to date, _Sharly Chess_ compares your player list with the latest versions of your [data sources]({% link docs/player-databases/index.en.md %}). The **Update** menu of the Players page (also in the **Actions** › **Update players** menu of a tournament) offers:

| **Player ratings** | Checks each player's ratings against the _FIDE_ list and their national list. See [Checking the ratings against the lists]({% link docs/running-an-event/ratings.en.md %}#checking-the-ratings-against-the-lists). |
| **Player data from:** _source_ | Updates the players' identity from the chosen source: name, _FIDE_ ID, national ID, title, women's title, category, gender, federation and club. The ratings are never changed here. |

In both cases, the differences found are shown for you to review and confirm before they are applied.

The ratings shown in the players table, and the **Ratings** section of the player form, are described on the [Ratings]({% link docs/running-an-event/ratings.en.md %}) page.

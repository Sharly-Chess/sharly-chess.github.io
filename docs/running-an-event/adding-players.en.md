---
layout: page
title: Adding players
permalink: /adding-players/
page_id: adding-players
parent: Managing Players
grand_parent: Running an Event
nav_order: 20
---

# Adding players

**Add**, at the top of the [Players tab]({% link docs/running-an-event/players-tab.en.md %}), opens the player form. Rather than typing a player's details, search for them in the _FIDE_ database or in a national database added by a [plugin]({% link docs/plugins/index.en.md %}): the form is then filled in from their record. See [Data sources]({% link docs/player-databases/index.en.md %}) for installing and updating the databases.

The search can be **narrowed** with the filter button next to the search field: by **federation**, **gender**, **age category** and **club** (plus licence and league for _FFE_ searches). The **Use a tournament's criteria** button fills the filters in one go from the [criteria]({% link docs/running-an-event/creating-a-tournament.en.md %}#criteria) of any tournament of the event — handy when registering players section by section.

To add many players at once from a CSV file, see [Importing and exporting players]({% link docs/running-an-event/importing-players.en.md %}).

## The player form {#the-player-form}

![The Edit player window](/assets/images/players/player-window.en.webp)

| Section | Fields |
|---|---|
| **Identity** | The name and first name, the date of birth (or only the year), the gender, the email and phone number, the club and the federation, the _FIDE_ ID and title. The identifiers found in a data source are locked: a data source sets them. [Plugins]({% link docs/plugins/index.en.md %}) add their own fields, such as the licence number and the league with the _FFE_ plugin. |
| **Tournament** | The **Tournament** of the player. **Fixed board**: the board the player is always given, for a player with a disability for instance. **Eligible for byes**: turned off, no half-point bye can be given to the player. **Owed** and **Paid**: the entry fee. **Comment**: a note of your own, which can also make up a [prize category]({% link docs/running-an-event/prize-list.en.md %}#criteria). |
| **Ratings** | The rating used in the tournament, and the official _FIDE_ rating with the player's K factor (see [Ratings]({% link docs/running-an-event/ratings.en.md %}#the-player-form)). |

Once the tournament has started, a player added to it can **replace** a player who leaves, from a given round: they take over their seat and their opponents.

## Players in several tournaments {#players-in-several-tournaments}

When the event **allows multi-tournament players** (see [Creating an event]({% link docs/running-an-event/creating-an-event.en.md %}#creating-an-event)), the same player can be added to several tournaments of the event, for a rapid and a blitz on the same weekend for instance: add them again, choosing the other tournament. A player can be entered only once in each tournament.

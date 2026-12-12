---
layout: page
title: Pairing a round
permalink: /pairing-a-round/
page_id: pairing-a-round
parent: The Pairings tab
grand_parent: Running an Event
nav_order: 10
---

# Pairing a round

A round goes through three steps on the [Pairings tab]({% link docs/running-an-event/managing-pairings.en.md %}): you **pair** it, check the pairings, then **publish** them so that the players see them. This page describes each step, for one tournament or for all the tournaments of the event at once.

---

## Before pairing {#before-pairing}

Before the round is paired, the left column lists the players **to pair**, with their check-in status, and the players who are absent or have a bye.

![A round waiting to be paired](/assets/images/pairings/round-to-pair.en.webp)

Check that the list is right: mark absent the players who have not arrived, and give their byes to those who asked for one (see [Byes, absences and late arrivals]({% link docs/running-an-event/byes-and-late-arrivals.en.md %})). If you use the [check-in]({% link docs/running-an-event/check-in-process.en.md %}), the players who checked in are already marked present.

The **Pair** button cannot be used, and says why, when:

- the tournament has fewer players than rounds;
- a result is missing in an earlier round;
- every player left to pair is absent: a **Mark all players as "Present"** button then appears next to it.

---

## Pairing {#pairing}

Click **Pair**. Its menu offers two choices:

![The Pair button and its menu](/assets/images/pairings/pair-menu.en.webp){: .window}

- **Pair** generates the pairings, to be published later.
- **Pair and publish** generates the pairings and publishes them at once, for when you do not need to check them first.

The button keeps the choice you made last, for the whole event.

Depending on the round, one or more windows open before the pairings are generated.

### The ratings reminder {#the-ratings-reminder}

Before the first round, and before the first round of each [rating period]({% link docs/running-an-event/rating-periods.en.md %}), a window reminds you that the players' ratings may need to be brought up to date. Its **Update** menu opens the ratings update or a data source; **Continue** goes on with the pairing.

![The reminder to update the ratings](/assets/images/pairings/ratings-reminder.en.webp){: .window}

See [Ratings]({% link docs/running-an-event/ratings.en.md %}#checking-the-ratings-against-the-lists).

### The absent players {#the-absent-players}

When players are marked absent, the **Absent players** window asks what to do with each of them:

![The absent players window](/assets/images/pairings/absents.en.webp){: .window}

- **Do not pair at round N (Zero-Point Bye)**: the player receives a zero-point bye for this round, stays in the tournament, and remains absent for the next rounds, where the window will ask again.
- **Definitive withdrawal**: the player receives a zero-point bye for this round and every later round, and loses the half-point and full-point byes they had asked for.
- **Pair at round N**: the player is paired, and marked present for the next rounds, for instance because they are known to be on their way.

**Apply to all** sets the same choice for every player at once. **Validate** (or **Validate and pair**) applies the choices and goes on with the pairing.

When more than half of the players are absent, which usually means that the check-in was not done, the window offers two choices instead: **Mark as "Present" (recommended)**, to pair everyone, or **Do not pair for round N**, to pair only the players present. Each says how many players will be paired.

### The pairing settings {#the-pairing-settings}

Before the first round, when the pairing system has settings, the **Pairing settings** window lets you check them one last time. They cannot be changed once the first round is paired.

![The pairing settings of an accelerated system](/assets/images/pairings/pairing-settings.en.webp){: .window}

- **Seed colour**: the colour given to the highest ranked player in round 1, or **Random**. The other colours of the round follow from it.
- **Acceleration groups**, for an [accelerated system]({% link docs/running-an-event/accelerations.en.md %}): the pairing numbers of each group, with the recommended ranges and the number of players of each group. **Print the rules** prints the rules of the system, which can then be posted in the playing hall.
- For a [round-robin]({% link docs/running-an-event/pairing-systems.en.md %}#round-robin): how the pairing numbers are chosen (they can be drawn at random) and, for a double round-robin, whether the last two rounds of the first cycle are reversed.
- For a [Keizer]({% link docs/running-an-event/keizer.en.md %}) or [knock-out]({% link docs/running-an-event/knockout.en.md %}) tournament, the settings of the system, described on its page.

### Other warnings {#other-warnings}

_Sharly Chess_ stops before pairing, and says why, when:

- the previous round is not finished: the window lists the players still to pair, the absent players without a bye and the boards without a result;
- the pairing system will play a different number of rounds than the schedule was set up with, as a round-robin does when the number of players changes: the window gives both numbers and asks whether to continue;
- a pairing would break an absolute criterion of the pairing system: the window names it, and asks for a confirmation.

When an earlier game is [adjourned]({% link docs/running-an-event/entering-results.en.md %}#adjourned-games), the pairing goes ahead with the game counted as a draw, and a window says so:

![The round was paired with an adjourned game](/assets/images/pairings/adjourned-info.en.webp){: .window}

---

## Publishing the Pairings {#publishing-the-pairings}

A round you have just paired is not public yet: the screens keep showing the previous round, and the online services (_Sharly-Chess.com_, _Chess-Results_, the _FFE_ website, custom uploads) do not receive it. You can check the pairings, change them, and print them, before anyone sees them. A banner says so as long as the tournament is shown on a screen or set up for an online service.

![A round paired but not published yet](/assets/images/pairings/unpublished.en.webp)

When the pairings are ready, click **Publish**: the screens show the new round and the online services receive it at their next upload.

- A round can be published once every round before it is finished (all its results entered; an adjourned game counts as entered), and not while it is being paired by hand.
- Publishing a round also publishes the rounds before it that are not published yet, so in a round-robin you can go straight to the round about to start.
- The last published round can be **unpublished** as long as none of its games has a result, to hide its pairings again while you correct them.
- Unpairing a published round unpublishes it, so pairing it again does not show it before you publish it.
- The results of the rounds after the last published one are not public: the screens and the online services show them as not played yet. The byes, which are part of the pairings, are shown.
- When the tournament is shown on screens or sent to online services, the results of a round are entered once it is published. The [board window]({% link docs/running-an-event/entering-results.en.md %}#results-of-a-round-not-published-yet) can still unlock it, to enter results in advance.

When an earlier round is not finished, the banner names the round that holds the publication back.

In the systems whose pairings are known in advance (Round-Robin, Team Round-Robin, Molter and Scheveningen), every paired round is sent to the online services at once, published or not, and can be printed. Publishing a round then moves the screens on to it and sends its results. In a **round-robin**, every round is paired at once with the **Pair tournament** button, and publishing the next round is what moves the tournament on: once the previous round is finished, that round becomes the round being played.

---

## Pairing all the tournaments at once {#pairing-all-the-tournaments-at-once}

When an event has several tournaments, the **All tournaments** button, at the top right of the tab, pairs or publishes them in one go. Its badge tells how many tournaments are ready.

![The All tournaments window](/assets/images/pairings/all-tournaments.en.webp){: .window}

The window lists:

- **To pair**: the tournaments whose next round can be paired: the Swiss, Keizer and knock-out tournaments.
- **To publish**: the tournaments with a paired round waiting to be published, such as the round-robins and fixed-table tournaments, once the rounds before it are finished.
- **Not available**: the tournaments that must be paired from their own page, and why. The first round, a round that opens a new [rating period]({% link docs/running-an-event/rating-periods.en.md %}) and a round that needs a confirmation are always paired from the page of their tournament.

Tick the tournaments and rounds to handle, then choose **Pair**, **Pair and publish** or **Publish**. The absent players of every ticked tournament are listed below, with the same choices as the [absent players window](#the-absent-players) and an **Apply to all**. A tournament you untick, such as a one-off blitz, stays unticked the next time.

---

## Pairing the players left out {#pairing-the-players-left-out}

When players are left out of a round that is already paired, such as a player whose bye you cancelled, **Complementary pairings** pairs the players to pair with each other, without changing the boards already paired. To pair a single player by hand, see [Late arrivals]({% link docs/running-an-event/byes-and-late-arrivals.en.md %}#late-arrivals).

---

## Unpairing a round {#unpairing-a-round}

**Unpair** deletes all the pairings of the round. It is offered as long as no game of the round has a result.

Unpairing a published round asks for a confirmation first:

![The warning shown before unpairing a published round](/assets/images/pairings/unpair-warning.en.webp){: .window}

The players may already have sat down, and the changes you made by hand are lost, so it is better to correct the pairings by hand (see [Late arrivals]({% link docs/running-an-event/byes-and-late-arrivals.en.md %}#late-arrivals)). Confirming also puts the round in **unsafe mode**, where the other protected changes are allowed without a warning; the mode ends when you display another round.

{: .note }
> :information_source: In [FIDE mode]({% link docs/running-an-event/fide-mode.en.md %}), the changes that the _FIDE_ regulations do not allow are refused unless the tournament leaves FIDE mode, and those they allow are confirmed and logged one by one.

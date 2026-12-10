---
layout: page
title: Check-in Process
permalink: /check-ins/
page_id: check-ins
parent: Running an Event
nav_order: 400
---

# The Check-in Process

The check-in tells _Sharly Chess_ which players are in the playing hall before a round is paired. When the round is paired, the players who have not checked in are not paired by surprise: _Sharly Chess_ asks what to do with each of them. In a team event, the teams are checked in as a whole (see [Running team rounds]({% link docs/team-tournaments/running-team-rounds.en.md %}#check-in)).

Players can be checked in in several ways, which can be used together:

- **at the desk**, from the **Players** tab of the admin interface, by you or by other members of the [staff]({% link docs/network/staff.en.md %}) on their own computers;
- **on a check-in screen**, on a tablet or a computer in the hall, where the players check themselves in, or where volunteers check them in to share the work;
- **online**, from the players' own phones, for an event linked to _Sharly-Chess.com_ (see [Online check-in]({% link docs/events/check-in.en.md %})).

Check-ins made in one place appear at once everywhere else, without reloading the page.

{: .tip }
> :point_right: If you have a projector at the venue, display a check-in screen that does not accept input: the players can see at a glance whether they have been checked in.

---

## Present and absent {#present-and-absent}

Each player has a check-in status, shown in the check-in column of the **Players** tab:

{: .icon-list }
> - <i class="bi-check-circle-fill" style="color: #198754;"></i> **Present**: the player will be paired.
> - <i class="bi-x-circle-fill" style="color: #dc3545;"></i> **Absent**: the player will not be paired by default.
> - <i class="bi-circle-half"></i> <i class="bi-0-circle-fill"></i> <i class="bi-1-circle-fill"></i> **Half-Point Bye**, **Zero-Point Bye** or **Full-Point Bye**: the player has a bye for the next round, and will not be paired.
> - <i class="bi-sign-stop"></i> **Withdrawn**: the player has left the tournament.

The status is kept from one round to the next: a player who checked in on the first day stays present for the later rounds, until they are marked absent.

Players added before the first round is paired start absent, since they still have to check in. Players added once the tournament has started start present, so that they are paired in the next round.

---

## Checking players in at the desk {#checking-players-in-at-the-desk}

On the **Players** tab, click a player's icon in the check-in column to switch them between **Present** and **Absent**.

![The check-in column of the Players tab](/assets/images/check-in/players-check-in.en.webp){: .window .wide}

- Type a name in the search box to find a player quickly.
- The filter of the check-in column, in its header, shows only the players with some statuses: for instance only the absent players, to see who is still missing.
- Clicking the icon of a player who has a bye cancels the bye, and clicking that of a withdrawn player brings them back to the tournament, each after a confirmation.

Players can also be marked present or absent from the [Pairings tab]({% link docs/running-an-event/byes-and-late-arrivals.en.md %}#players-who-are-not-on-a-board), before the round is paired.

---

## The Check-in window {#the-check-in-window}

The **Check-in** button, at the top of the **Players** tab, opens the check-in window, which shows where the check-in of each tournament stands.

![The Check-in window](/assets/images/check-in/check-in-window.en.webp){: .window .wide}

- **Absent**, **Present** and **Byes** count the players of each status; **Byes** counts the players who have a bye for the next round.
- The **Screens** switch allows the players of the tournament to check in on the [check-in screens](#check-in-screens). Turned off, the screens show the list of registered players, but no longer accept check-ins.
- For an event linked to _Sharly-Chess.com_, the **Sharly-Chess.com** column opens and closes the [online check-in]({% link docs/events/check-in.en.md %}#opening-the-online-check-in) of each tournament.
- The <i class="bi-arrow-counterclockwise"></i> button of a tournament resets its check-in: every player is marked **Absent**, or every player **Present**. The players' byes are left as they are.

![Resetting the check-in of a tournament](/assets/images/check-in/reset-check-in.en.webp){: .window}

Opening and closing the check-in, and checking players in, are two separate actions in the [access levels]({% link docs/network/access-levels.en.md %}): a volunteer at the desk can check players in without being able to open or close the check-in.

---

## Check-in screens {#check-in-screens}

A check-in screen lists the players of one or more tournaments. To let players check in on it, create a **Check-in** screen on the **Display → Screens** tab, with **Players can check in on this screen** turned on (see [Screens]({% link docs/screens/screens.en.md %}#accepting-input)). Several columns, or a smaller font, fit a long list of players on the screen.

![A check-in screen](/assets/images/check-in/check-in-screen.en.webp)

A player taps their name, then **Check in**. A player who tapped the wrong name can undo it in the same way, with **Cancel the check-in**.

![Checking in on a screen](/assets/images/check-in/check-in-screen-window.en.webp){: .window}

The screen accepts check-ins only while the **Screens** switch of the tournament is on in the [Check-in window](#the-check-in-window), and if the [access levels]({% link docs/network/access-levels.en.md %}) allow check-ins from the public screens.

---

## Pairing the round {#pairing-the-round}

When the round is about to start, there is nothing to close: pair the round. If some players are still absent, the **Absent players** window asks what to do with each of them: give them a zero-point bye for the round, withdraw them from the tournament, or pair them anyway (see [The absent players]({% link docs/running-an-event/pairing-a-round.en.md %}#the-absent-players)).

{: .tip }
> :point_right: Turn the **Screens** switch off once the round is paired, so that a late player does not check in on a screen and believe they are paired. A player who arrives after the pairing is handled at the desk (see [Late arrivals]({% link docs/running-an-event/byes-and-late-arrivals.en.md %}#late-arrivals)).

---

## Checking in at every round {#checking-in-at-every-round}

In some events, the players must check in again before each round, for instance on each day of a weekend tournament. Before the check-in of the round, reset the check-in of the tournament with **Mark all players as "Absent"**: the players then check in again as for the first round, and the players who asked for a bye keep it.

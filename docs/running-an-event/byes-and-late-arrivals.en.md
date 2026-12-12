---
layout: page
title: Byes, absences and late arrivals
permalink: /byes-and-late-arrivals/
page_id: byes-and-late-arrivals
parent: The Pairings tab
grand_parent: Running an Event
nav_order: 30
---

# Byes, absences and late arrivals

Not every player plays every round: some ask for a bye, some do not turn up, some arrive after the round was paired, and some leave the tournament. This page describes how to handle them on the [Pairings tab]({% link docs/running-an-event/managing-pairings.en.md %}).

---

## The kinds of bye {#the-kinds-of-bye}

| Bye | Points | When |
|---|---|---|
| **Zero-point bye** | 0 | The player is not paired in this round, for instance because they are absent. |
| **Half-point bye** | ½ | The player asked not to be paired in this round. The tournament sets how many a player may take, and in which rounds (see [Creating a tournament]({% link docs/running-an-event/creating-a-tournament.en.md %})). |
| **Pairing-allocated bye** | Set by the tournament, usually 1 | Given by the pairing to the player left over when the number of players to pair is odd. A player can only ever receive one. |
| **Full-point bye** | 1 | No longer recommended by _FIDE_. It can only be given from the player's record. |

---

## Players who are not on a board {#players-who-are-not-on-a-board}

Before the round is paired, and as long as some players are not on a board, the left column of the tab lists the players **to pair**, the **absent** players, and the players with a **bye**. Click a player to open their window:

![The window of a player to pair](/assets/images/pairings/unpaired-player.en.webp){: .window}

- **Mark as "Absent"** (or **Mark as "Present"**): the player's check-in status. The absent players are dealt with when the round is paired (see [The absent players]({% link docs/running-an-event/pairing-a-round.en.md %}#the-absent-players)).
- **Zero-Point Bye** and **Half-Point Bye** give the player a bye for this round. A player who already has a bye can have it cancelled with **Cancel "Zero-Point Bye"** or **Cancel "Half-Point Bye"**.
- **Pair as WHITE** or **Pair as BLACK** puts the player on a board by hand (see [Late arrivals](#late-arrivals)).

When the button of a half-point bye cannot be used, hover over it to read why:

- the tournament's limit of byes is reached for this player;
- byes are not allowed in the last rounds of the tournament;
- the player is not eligible for byes (_FIDE_ C.05:6.7.4), as set in the player form.

The _FIDE_ regulations allow one half-point bye per player and tournament: giving a second one asks for a confirmation.

---

## Late arrivals {#late-arrivals}

A player who arrives after the round was paired can still play, if there is an opponent for them:

- **The player who received the pairing-allocated bye** is the natural opponent: open the window of the late arrival, and choose **Pair as BLACK** (or **Pair as WHITE**) **vs** that player.

  ![Pairing a late arrival against the player who received the pairing-allocated bye](/assets/images/pairings/late-arrival.en.webp){: .window}

- **Otherwise**, choose **Pair as WHITE**: the player sits on a new board, **awaiting an opponent**, until another late arrival is paired against them.

If several players are left to pair, **Complementary pairings** pairs them with each other (see [Pairing the players left out]({% link docs/running-an-event/pairing-a-round.en.md %}#pairing-the-players-left-out)).

### In FIDE mode {#in-fide-mode}

In [FIDE mode]({% link docs/running-an-event/fide-mode.en.md %}#manual-pairing), the first change to the pairings of the round starts a **manual pairing** of the round, after a warning:

![The warning shown before changing the pairings by hand](/assets/images/pairings/manual-pairing-warning.en.webp){: .window}

As long as the manual pairing is in progress, a banner says so, and the next round cannot be paired. When your changes are done, click **Validate the pairings**, in the banner; **Cancel editing** puts the pairings back as they were.

![The banner of a manual pairing in progress](/assets/images/pairings/manual-pairing.en.webp)

The pairings are then checked against those of the pairing engine. When they differ, the window lists the players whose opponent or colour changed:

![Pairings that differ from the engine's](/assets/images/pairings/validate-pairings.en.webp){: .window wide}

**Continue**, then **Validate anyway**, keeps your pairings: the change is logged, and recorded in the TRF of the tournament. It then appears under **Deviations** on the tab.

---

## The player's record {#the-players-record}

Click a player's name, on a board or in the left column, to open their **tournament record**.

![The tournament record of a player](/assets/images/pairings/player-record.en.webp){: .window wide}

The record gives, for each round, the player's score, result, colour, opponent, the opponent's federation and rating and, for a rated player, the estimated **rating change**, with the new _FIDE_ rating it would give at the end of the table.

- **The rounds not yet paired** each have a list, to give the player a **Half-Point Bye**, a **Zero-Point Bye** or a **Full-Point Bye** in advance, for instance when a player says on the first day that they will miss round 5. The number of byes the player has, and the tournament's limit, are given below the table.
- **Withdraw from tournament** withdraws the player: they receive a zero-point bye for every later round. A withdrawn player can come back with **Return to tournament**, except in the last round.
- **Edit Player** opens the player form.

To change a round already paired, go back to that round on the Pairings tab, and use the buttons next to the player's name.

### Bonus and penalty points {#bonus-and-penalty-points}

The <i class=\"bi-plus-slash-minus\"></i> button of a round gives the player bonus or penalty points for that round: see [Bonus and penalty points]({% link docs/running-an-event/bonus-and-penalty-points.en.md %}).

---

## Players who leave the tournament {#players-who-leave-the-tournament}

A player who leaves for good can be withdrawn:

- from the [Absent players window]({% link docs/running-an-event/pairing-a-round.en.md %}#the-absent-players), with **Definitive withdrawal**, when they do not turn up for a round;
- from their record, with **Withdraw from tournament**, at any time.

A withdrawn player is no longer paired, and their half-point and full-point byes are removed. A withdrawn player who can no longer play half of the games of the tournament is dropped from the final standings, and their games do not count for the others (_FIDE_ rule 6.6).

In a round-robin, a player who leaves can also be [replaced by a newcomer]({% link docs/running-an-event/pairing-systems.en.md %}#replacing-a-player), who takes over their seat.

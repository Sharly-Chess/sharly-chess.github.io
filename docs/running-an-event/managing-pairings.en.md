---
layout: page
title: The Pairings tab
permalink: /managing-pairings/
page_id: managing-pairings
parent: Running an Event
nav_order: 500
---

# The Pairings tab

The **Pairings** tab is where a tournament is run, round after round: you pair the round, publish it, enter the results as the games finish, and deal with the players who arrive late, take a bye or leave. This page describes the tab itself; the next pages describe each step:

- **[Pairing a round]({% link docs/running-an-event/pairing-a-round.en.md %})**: generating, checking, publishing and unpairing the pairings, one tournament or all of them at once.
- **[Entering results]({% link docs/running-an-event/entering-results.en.md %})**: the board window, the keyboard, adjourned games and corrections.
- **[Byes, absences and late arrivals]({% link docs/running-an-event/byes-and-late-arrivals.en.md %})**: the players who are not paired as usual, the player's record, and bonus or penalty points.

{: .note }
> :information_source: In a team event, the tab shows the **matches** between the teams, each with its boards, rather than a list of games, except in a [Molter]({% link docs/team-tournaments/molter-tables.en.md %}) tournament, where the boards mix the players of several teams. See [Running team rounds]({% link docs/team-tournaments/running-team-rounds.en.md %}#pairings-and-the-match).

---

## The tab at a glance {#the-tab-at-a-glance}

![The Pairings tab during a round](/assets/images/pairings/pairings-tab.en.webp)

1. **Player search**: type a name to find the board of a player.
2. **Rounds**: the first, previous, next and last rounds, and a selector to go straight to one. Once the tournament is finished, the selector also offers its **Ranking**.
3. **Tournaments**: the previous and next tournaments of the event, and a selector to go straight to one.
4. **All tournaments**: pairs or publishes the tournaments of the event at once. Its badge tells how many are ready (see [Pairing all the tournaments at once]({% link docs/running-an-event/pairing-a-round.en.md %}#pairing-all-the-tournaments-at-once)).
5. **The toolbar of the round**:
   - **Info** opens the [pairing information](#the-pairing-information) of the round.
   - **Prohibited** opens the [prohibited pairings]({% link docs/running-an-event/prohibited-pairings.en.md %}) of the tournament.
   - **Deviations** appears, with a count, as soon as the tournament holds a change outside the _FIDE_ rules or recommendations (see [FIDE mode]({% link docs/running-an-event/fide-mode.en.md %}#deviations)).
   - The button named after the pairing system opens the **pairing settings** of the tournament.
   - **Pair**, **Unpair**, **Publish** and **Unpublish** appear when they can be used (see [Pairing a round]({% link docs/running-an-event/pairing-a-round.en.md %})).
6. **All / In play**: shows every board, or only the games still being played. The number of games in play is given in the **Board** heading.
7. **Entry / Verify**: how the [keyboard shortcuts]({% link docs/running-an-event/entering-results.en.md %}#entering-results-from-the-keyboard) behave.
8. **The players who are not on a board**: the players **to pair**, the **absent** players and the players with a **bye** in this round, each with their rating and check-in status. Click a player to give them a bye, mark them absent or pair them by hand (see [Byes, absences and late arrivals]({% link docs/running-an-event/byes-and-late-arrivals.en.md %})). The column disappears once every player is on a board.
9. **Points**: each player's points before the round. In an [accelerated system]({% link docs/running-an-event/accelerations.en.md %}), the **Pts** column includes the virtual points the pairing uses, and the real points are given in brackets.
10. **The result of each board**: click it to open the [board window]({% link docs/running-an-event/entering-results.en.md %}#the-board-window).

Click a player's name, on a board or in the left column, to open their [tournament record]({% link docs/running-an-event/byes-and-late-arrivals.en.md %}#the-players-record).

A few details of the table:

- A board number in a box is a **fixed table**: the board a player always plays on.
- A board whose game does not count for the final standings, because one of its players has not played half of their games (_FIDE_ rule 6.6), says so when you hover over it.
- An adjourned game shows **adj.** instead of a result.

{: .note }
> :information_source: The tab adapts to the [pairing system]({% link docs/running-an-event/pairing-systems.en.md %}): a round-robin has no list of players to pair, and a [knock-out]({% link docs/running-an-event/knockout.en.md %}) shows who is still in the bracket instead. Team tournaments show each match with its boards (see [Running team rounds]({% link docs/team-tournaments/running-team-rounds.en.md %})).

---

## Live updates {#live-updates}

The tab follows what happens elsewhere without being reloaded. A result entered on another computer, on a phone or on a [result entry screen]({% link docs/screens/screens.en.md %}#accepting-input), and a check-in made at the desk or on a check-in screen, appear at once: the boards whose result changes light up briefly, and the players who check in move between the lists. Once the last result of the round is in, the button to the next round appears.

Nothing changes under your feet: while you are typing, choosing in a list or have a window open, the update waits until you have finished.

The administration also works on a **phone**, so results can be entered, and the pairings checked, from the playing hall.

---

## The pairing information {#the-pairing-information}

The **Info** button opens the pairing information of the round: the players grouped by score, with what the pairing engine takes into account for each of them.

![The pairing information of a round](/assets/images/pairings/pairing-info.en.webp)

| Column | Meaning |
|---|---|
| **No.** | The pairing number of the player. |
| **Pref.** | The colour the player should receive: in lower case for a weak preference, in capitals for a strong one, and underlined for an absolute one (a colour the player must receive). Hover over it to read which. |
| **Floats** | Whether the player was moved up or down to another score group two rounds ago and in the last round. |
| **C2** | Whether the player may still receive the pairing-allocated bye (_FIDE_ criterion C2): a player can only ever receive one. |
| **Opponents** | The pairing numbers of the opponents already met. |
| **Colour history** | The colours played so far. |

Use it to understand a pairing, or to check a pairing made by hand.

---

## The ranking {#the-ranking}

Once a tournament is finished, its **Ranking** is offered at the end of the round selector, after the last round.

![The ranking of a finished tournament](/assets/images/pairings/ranking.en.webp)

The ranking gives each player's rank, rating, category, gender, federation, points, tie-breaks and performance. Hover over the icon next to a name to see the player's games. A player who withdrew is marked **Withdrawn**, and the players dropped from the standings, because they did not play half of their games (_FIDE_ rule 6.6), are listed apart under **Not ranked**.

When the tournament uses the [**Manual** tie-break]({% link docs/running-an-event/tie-breaks.en.md %}#the-manual-tie-break), the players who are still tied can be dragged into their order, and **Reset manual tie-break** puts them back. The ranking of a tournament that is still being played is given by the [documents]({% link docs/documents/index.en.md %}) and the [ranking screens]({% link docs/screens/screens.en.md %}).

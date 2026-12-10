---
layout: page
title: Tie-breaks
permalink: /tie-breaks/
page_id: tie-breaks
parent: Rules and rankings
nav_order: 200
---

# Tie-breaks

Tie-breaks rank the players, or the teams, who finish on the same score. _Sharly Chess_ computes them as described in the _FIDE_ tie-break regulations (C.07), including the handling of byes, forfeits and withdrawals, and shows them in the ranking, on the documents and on the screens.

The tie-breaks of a team tournament are set in the same window; the [Team tie-breaks](#team-tie-breaks) section lists those specific to teams.

{: .warning }
> :warning: Set the tie-breaks before the tournament starts: the _FIDE_ regulations require them to be published beforehand. A new tournament has the points as its only criterion, and _Sharly Chess_ reminds you of it when you pair the first round.

---

## The Tie-breaks window {#the-tie-breaks-window}

On the **Tournaments** tab, the **Tie-breaks** line of each tournament shows its tie-breaks. The <i class="bi-gear"></i> button next to them opens the **Tie-breaks** window.

![The Tie-breaks window](/assets/images/tie-breaks/tie-breaks-window.en.webp){: .window}

The list holds the **ranking criteria**, in order: the players are ranked on the first criterion, then, when they are level, on the second, and so on. **PTS - Points** comes first as a rule; a criterion placed above it would outrank the score.

- **Add tie-break** adds a tie-break at the end of the list.
- Drag a tie-break by its handle <i class="bi-grip-horizontal"></i> to move it.
- The <i class="bi-pencil"></i> button changes a tie-break's options, and the <i class="bi-trash"></i> button deletes it. The tournament must keep at least one criterion.
- **Direct encounter** can be used several times, for instance once after the points and again lower down: its <i class="bi-copy"></i> button duplicates it.
- The <i class="bi-info-circle-fill"></i> icon of each tie-break explains how it is computed.

A red <i class="bi-exclamation-triangle-fill" style="color: #dc3545;"></i> marks a tie-break that cannot be used in this tournament, and is ignored in the ranking; hover over it to read why. An orange <i class="bi-exclamation-triangle-fill" style="color: #ffc107;"></i> marks a tie-break that works but is not recommended here, for instance a rating-based tie-break with players whose rating is estimated.

### Tie-break sets {#tie-break-sets}

**Quick-apply a tie-break set** replaces the whole list with a ready-made set:

- the **System** sets, recommended for the pairing system of the tournament (see [below](#the-recommended-sets));
- your **Custom** sets;
- the tie-breaks of the other **Event tournaments** using the same pairing system, to give all the sections the same tie-breaks.

A set that cannot be used in this tournament is greyed out, and says why when you hover over it.

To reuse your own list in other tournaments, open **Custom sets**, type a name in **Save current tie-breaks as custom set**, and click **Save**. Custom sets are kept for each pairing system, and are offered in all your events. **Manage custom sets** lists them, and deletes those you no longer need.

---

## Choosing a tie-break {#choosing-a-tie-break}

**Add tie-break** opens a window where you choose the **Type** of the tie-break, then its options. Only the tie-breaks that suit the pairing system of the tournament are offered: the Buchholz tie-breaks are not offered in round-robins, and the Koya system is not offered in Swiss tournaments.

![Editing a tie-break](/assets/images/tie-breaks/tie-break-form.en.webp){: .window}

**Create and add another**, in the menu of the **Create** button, keeps the window open to add the next tie-break.

### Player's record {#players-record}

| Tie-break | What it counts |
|---|---|
| **WIN** - Number of wins | The rounds where the player scored the points of a win, played or not. |
| **WON** - Number of games won | The games won over the board. |
| **BPG** - Games played with black | The games played over the board with Black. |
| **BWG** - Games won with Black | The games won over the board with Black. |
| **PS** - Progressive scores | The sum of the player's scores after each round. |
| **REP** - Rounds one Elected to Play | The rounds where the player did not take a bye and did not lose by forfeit. |
| **STD** - Standard points | The points counted 1, ½, 0, for a tournament that scores wins and draws differently. |
| **TPN** - Tournament pairing number | The pairing numbers, lowest first. |
| **KA** - Kashdan | 4 points for a win, 2 for a draw, 1 for a loss and 0 for an unplayed game (_US Chess_). |

### Opponents' records {#opponents-records}

| Tie-break | What it counts |
|---|---|
| **BH** - Buchholz | The sum of the scores of the player's opponents. _Not in round-robins._ |
| **FB** - Fore Buchholz | The Buchholz, counting all the games of the last round as draws, so that it can be known before the last round ends. _Not in round-robins._ |
| **SOB** - Sum of Buchholz | The sum of the Buchholz of the opponents played over the board. _Not in round-robins._ |
| **AOB** - Average of opponents Buchholz | The average Buchholz of the opponents played over the board. _Not in round-robins._ |
| **SB** - Sonneborn-Berger | The score of each opponent, multiplied by the points scored against them. |
| **KS** - Koya system | The points scored against the players who made at least half of the maximum score. _Not in Swiss tournaments._ |

### Ratings {#ratings}

| Tie-break | What it counts |
|---|---|
| **ARO** - Average rating of opponents | The average rating of the opponents played over the board. |
| **TPR** - Tournament performance rating | The performance rating of the player. |
| **APRO** - Average performance rating of opponents | The average performance rating of the opponents played over the board. |
| **PTP** - Perfect tournament performance | The lowest rating at which the player's expected score would reach their actual score. |
| **APPO** - Average perfect performance of opponents | The average perfect performance of the opponents played over the board. |
| **RTNG** - Rating | The players' ratings, highest first. |

### Others {#others}

| Tie-break | What it counts |
|---|---|
| **DE** - Direct encounter | The results of the games between the tied players. |
| **MAN** - Manual | The order you set by hand, once the tournament is finished (see [Manual tie-break](#the-manual-tie-break)). |

[Plugins]({% link docs/plugins/index.en.md %}) can add their own tie-breaks. The [FFE plugin]({% link docs/plugins/france/ffe.en.md %}), for instance, adds the Buchholz, performance, sum of Buchholz and Kashdan tie-breaks as computed by _Papi_, marked **(PAPI)**.

{: .note }
> :information_source: In a [Keizer]({% link docs/running-an-event/keizer.en.md %}) tournament, the tie-breaks based on scores are not offered. In a [knock-out]({% link docs/running-an-event/knockout.en.md %}), the window sets the **Advancement tie-breaks** instead, which decide who goes through when a match is level; the ranking follows the round each player reached.

---

## Options {#options}

The options offered depend on the tie-break. The name and the acronym of the tie-break show the options chosen: **BH/C1** is the Buchholz with the lowest value cut, **BH/M1/P** the median Buchholz counting forfeits as played.

| Option | Effect | Tie-breaks |
|---|---|---|
| **Cut values** | **Cut 1** or **Cut 2** leaves out the one or two least significant values; **Median 1** or **Median 2** also leaves out the most significant ones. For the progressive scores, the cut leaves out the first rounds. | BH, FB, ARO (cut and median); SB, PS (cut) |
| **Forfeits played** | Counts the games won or lost by forfeit as played against the scheduled opponent. Always on in round-robins. | BH, FB, SB, DE |
| **Use Fore Buchholz** | Computes the opponents' Buchholz as a Fore Buchholz. | SOB, AOB |
| **Limit adjustment** | Moves the limit of the Koya system up or down, in half-points, from 50% of the maximum score. | KS |
| **Reverse order** | Ranks the highest pairing numbers, or the lowest ratings, first. | TPN, RTNG |
| **Unrated players** | The rating given to the players who have neither a _FIDE_ nor a national rating: their **estimated rating**, or a **fixed rating** (1400 by default). | Rating tie-breaks |
| **Player estimation explained in the rules** | Confirms that the rules of the tournament say how unrated players are rated. | Rating tie-breaks |

### Unrated players and rating tie-breaks {#unrated-players-and-rating-tie-breaks}

![A rating-based tie-break](/assets/images/tie-breaks/rating-tie-break.en.webp){: .window}

The _FIDE_ regulations allow rating-based tie-breaks with unrated players only if the rules of the tournament say how they are rated. As long as the tournament has unrated players, a rating-based tie-break is therefore ignored, until you turn on **Player estimation explained in the rules**, or, with a fixed rating, confirm that the rules give them that rating. Players with no rating and no estimate can only be counted with a fixed rating.

When the tournament is reported to _FIDE_ over several [rating periods]({% link docs/running-an-event/rating-periods.en.md %}), the window offers **Rating read by rating-based tie-breaks**: the **First rating** of each player (the default, as recommended by _FIDE_), the rating of **Each game's own period**, or the rating of one period.

---

## Byes, forfeits and withdrawals {#byes-forfeits-and-withdrawals}

The unplayed games are handled as the _FIDE_ regulations describe, without any setting:

- an unplayed game counts, in the player's own Buchholz, against a virtual opponent with the player's own score;
- the cuts leave out the voluntary unplayed games first;
- the players removed from the ranking because they played less than half of their games (_FIDE_ rule 6.6) are left out of all the tie-breaks.

The tie-breaks computed with the rules in force until March 2026 are marked as legacy: they keep their values, but can no longer be created or changed.

---

## The recommended sets {#the-recommended-sets}

| Set | Tie-breaks |
|---|---|
| **Sharly Chess recommendation** (Swiss) | PTS, BH/C1, DE, BH, SB, WIN |
| **FIDE recommendation (2019)** (Swiss) | PTS, BH/C1, BH, SB, PS, DE, WIN, BWG |
| **FIDE recommendation - Unrated (2019)** (Swiss) | PTS, BH/C1, BH, DE, ARO, WIN, BWG, BPG, SB |
| **FIDE recommendation (2019)** (round-robin) | PTS, DE, WIN, SB, KS |

Plugins can add their own sets, such as those of the French youth championships with the FFE plugin.

---

## Team tie-breaks {#team-tie-breaks}

When teams are level on the primary score, _Sharly Chess_ applies the tie-breaks
you have configured, in the order you set. Two families are available.

**Team-specific tie-breaks:**

- **Match points vs game points** — the secondary score (the one not used as
  primary). Available only on systems that have match points.
- **Extended Sonneborn-Berger** — a Sonneborn-Berger weighted by opponents'
  scores, with four variants depending on whether match points or game points are
  used for your own result and for the weighting.
- **Scores + Schedule Strength (SSSC)** — combines a team's score with the
  strength of its schedule.
- **Extended Direct Encounter** — results between the tied teams.
- **Board count** — for each board, the board number multiplied by the game
  points scored on it, added up: the lower, the better. It rewards the points
  scored on the top boards.
- **Top board results** — the game points scored on board 1, then on board 2 if
  still level, and so on down.
- **Bottom board elimination** — the game points scored on all the boards,
  then without the last board if still level, then without the last two, and so
  on.

The three board tie-breaks count the points scored on each board over the whole
tournament, whoever played on it. They are the advancement tie-breaks of a
[team knock-out]({% link docs/running-an-event/knockout.en.md %}), and can follow
the Extended Direct Encounter in a Swiss or a round-robin, as the _FIDE_
regulations describe.

**Standard tie-breaks** — many of the individual tie-breaks can also be applied to
teams: Buchholz (and its variants), Sonneborn-Berger, Koya, direct encounter,
progressive scores, and others.

{: .note }

> :information_source: Which tie-breaks make sense depends on the system: those
> that reference match points (such as _Match points vs game points_) are offered
> only where match points exist — so not for Molter.

---

## The Manual tie-break {#the-manual-tie-break}

With **MAN - Manual** in the list, the players still level on every criterion above it can be ordered by hand once the tournament is finished: on the **Pairings** tab, choose **Ranking** at the end of the list of rounds, then drag the tied players into the order you want (see [The ranking]({% link docs/running-an-event/managing-pairings.en.md %}#the-ranking)). Use it for a play-off, or for a drawing of lots. **Reset manual tie-break** puts them back.

In the ranking, the **Manual** and **Direct encounter** columns show how many places each player moved: ▲ for up, ▼ for down.

---

## Once the tournament has started {#once-the-tournament-has-started}

In [FIDE mode]({% link docs/running-an-event/fide-mode.en.md %}), the tie-breaks are fixed once the first round is paired. **Change the tie-breaks…** unlocks them after two warnings: the change is not compliant with the _FIDE_ regulations, and is recorded in the TRF of the tournament, with the round and the former list.

![Changing the tie-breaks after the start, in FIDE mode](/assets/images/tie-breaks/tie-breaks-locked.en.webp){: .window}

A snapshot of the tournament is taken before the change, and the change is written in the [journal]({% link docs/running-an-event/journal.en.md %}). The window locks again the next time it is opened.

---

## In the ranking, documents and screens {#in-the-ranking-documents-and-screens}

The ranking, the printed rankings and the cross-tables have a column for each criterion, headed by its acronym; hover over it to read the full name. On [ranking screens]({% link docs/screens/screens.en.md %}#columns-displayed) and documents, **First tie-break** and **Other tie-breaks** hide the tie-break columns to save room.

Some sites show fewer tie-breaks than _Sharly Chess_: _Chess-Results_ shows the first six, and the _FFE_ website those that _Papi_ knows. The tournament then shows a warning, but the order of the ranking stays the same.

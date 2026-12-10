---
layout: page
title: Bonus and penalty points
permalink: /bonus-and-penalty-points/
page_id: bonus-and-penalty-points
parent: Rules and rankings
nav_order: 250
---

# Bonus and penalty points

Bonus and penalty points are points the arbiter gives to a player, or to a team, or takes away from them, in a round, on top of the results of their games: a sanction, such as a penalty for a team that turns up without its shirts, or a compensation. Each comes with a reason.

They can be given in any tournament except a [knock-out]({% link docs/running-an-event/knockout.en.md %}), which ranks the players on the round they reached rather than on points.

---

## For a player {#for-a-player}

In an individual tournament, open the [tournament record]({% link docs/running-an-event/players-tab.en.md %}#the-tournament-record) of the player (**Record**, in the menu of their row on the Players tab). The <i class="bi-plus-slash-minus"></i> button of a round opens the **Bonus / penalty points** window:

- **Points**: the points given, or taken away with a minus sign, in half-points;
- **Reason**: why, as it will be shown to whoever reads the ranking.

Clear the points to remove them. The points then show as a badge next to the player in that round, on the Pairings tab and in the record: hover over it to read the reason.

---

## For a team {#for-a-team}

In a team tournament, the points are given to the **team**, not to its players. Open the record of the team from its name on the Pairings tab: the <i class="bi-plus-slash-minus"></i> button of a round opens the same window, with:

- **MP**: the match points, for the systems that pair teams against each other ([Team Swiss, round-robin, knock-out]({% link docs/team-tournaments/pairing-systems.en.md %})). A [Molter]({% link docs/team-tournaments/molter-tables.en.md %}) tournament, scored in game points only, has none;
- **GP**: the game points;
- **Reason**.

The badge of the team, on the Pairings tab, is green for a bonus and red for a penalty. When the game points of a round change the score of a match, the score with the points shows in small under the score of the boards: it is that score which decides who wins the match. A team's score in a match never goes below zero.

### Points set by the rule set {#points-set-by-the-rule-set}

Some rule sets give or take points themselves, from the results of the round. The window shows them under **Rule set applied**, with the reason, and the points you enter are added to them. With the [FFE plugin]({% link docs/plugins/france/ffe.en.md %}#team-competitions):

| Rule set | Points taken away |
|---|---|
| **Jean-Claude Loubatière Cup** | 1 game point for each game lost by forfeit, without taking the score of the match below zero. |
| **FFE Women championship (N1F / N2F)**, **Mixed Cup** | 1 game point for each board forfeited above a board on which a game was played. |

---

## What they change {#what-they-change}

- **The ranking**: the points are added to the score of the player or the team, and count in the [tie-breaks]({% link docs/running-an-event/tie-breaks.en.md %}) that use the scores.
- **The pairings**: the players and the teams are paired on their score with the points.
- **Not the games**: the results of the games stay as they were played, and are reported to _FIDE_ as such.
- **The TRF**: the points are exported as abnormal points (records 299) of the [TRF file]({% link docs/running-an-event/importing-tournaments.en.md %}), and read back when it is imported. The points set by a rule set are exported as if they had been entered by hand.
- **The [journal]({% link docs/running-an-event/journal.en.md %})** records every change.

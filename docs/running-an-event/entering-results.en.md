---
layout: page
title: Entering results
permalink: /entering-results/
page_id: entering-results
parent: The Pairings tab
grand_parent: Running an Event
nav_order: 20
---

# Entering results

Results are entered on the [Pairings tab]({% link docs/running-an-event/managing-pairings.en.md %}), one board at a time with the mouse or quickly from the keyboard. They can also be entered by the players themselves, on a tablet in the playing hall.

---

## The board window {#the-board-window}

Click the result of a board to open its window.

![The board window, with the unrated, penalty and adjourned results shown](/assets/images/pairings/board-window.en.webp){: .window}

- **1 – 0**, **½ – ½** and **0 – 1**: the result of the game.
- **1 – F**, **F – F** and **F – 1**: a forfeit, when a player did not play. **F – F** gives the game to neither player.
- **Clear result** removes the result, for a game entered by mistake.
- **Unpair** takes the two players off the board, for instance when they played the wrong opponent. They go back to the list of players to pair.
- **Permute White/Black** swaps the colours, when the players sat on the wrong side of the board.

**Access unrated, penalty and adjourned results** shows the results that are rarely needed:

- **Unrated**: **1 – 0 (U)**, **½ – ½ (U)** and **0 – 1 (U)** count in the tournament but are not sent for rating, for a game played but not to be rated.
- **Penalty**: **½ – 0**, **0 – 0** and **0 – ½**, when the arbiter gives one or both players fewer points than the game would have given them, as a sanction. **Unrated penalty** gives the same results, not sent for rating.
- **Adjourned**, for a game that is not finished (see [Adjourned games](#adjourned-games)).


---

## Entering results from the keyboard {#entering-results-from-the-keyboard}

With a printed list of results, the keyboard is the fastest way to enter them:

1. Make sure **Entry** is selected, at the top right of the tab.
2. Click a board, anywhere on its row except the result button, to select it.
3. Type the result. The next board is selected at once, so you can type the next result straight away.

| Key | Result |
|---|---|
| **1** | White wins (in a team event, the team on the left) |
| **2** | Black wins (in a team event, the team on the right) |
| **3** | Draw |
| **0** | No result: clears the result |
| **A** | Adjourned, in the systems that allow it |
| **↑** / **↓** | The board above or below |
| **Shift** + **←** / **→** | The previous or next round |
| **Shift** + **↑** / **↓** | The previous or next tournament |

The number keys of the numeric keypad work too. The shortcuts are listed in the tooltip of **Keyboard shortcuts**, above the buttons. See [Keyboard shortcuts]({% link docs/getting-started/keyboard-shortcuts.en.md %}) for all the others. In [FIDE mode]({% link docs/running-an-event/fide-mode.en.md %}#correcting-the-previous-round), a result changed in the previous round is confirmed board by board.

---

## Checking the results {#checking-the-results}

Once all the results are in, you can check them by typing them a second time:

1. Select **Verify**, at the top right of the tab.
2. Click the first board, then type the results again from the same list.

As long as the result you type matches the one entered, the next board is selected. When it does not, the board turns red, a sound plays, and the keys are ignored until you select a board again: check the score sheet of that game, correct the result if needed, then go on.

![A result that does not match in Verify mode](/assets/images/pairings/verify-mismatch.en.webp)

**In play**, next to **All**, shows only the games still being played, which helps to see which results are still missing before the end of the round.

![The games still in play](/assets/images/pairings/in-play.en.webp)

---

## Results entered by the players {#results-entered-by-the-players}

Instead of entering the results yourself, you can let the players enter their own on a tablet or a computer in the playing hall: any pairings screen can be set to accept results (see [Accepting input]({% link docs/screens/screens.en.md %}#accepting-input)). This saves time at the arbiters' table and avoids errors, as each player checks the result of their own game.

The results entered on a screen, or by another arbiter, appear on your tab at once.

{: .tip }
> :point_right: Showing the results of the round on a projector lets the players check that their game was recorded correctly, which reduces errors and questions.

---

## Adjourned games {#adjourned-games}

In Swiss and round-robin tournaments, individual or team, a game that cannot be finished in time can be recorded as **Adjourned**. Its board shows **adj.**:

- The game counts as a draw until its result is entered, which can be done at any time, even several rounds later.
- The round counts as finished, so the next round can be published and paired. A window then says that the round was paired with an adjourned game counted as a draw.
- The standings say that they are provisional, and the TRF gives the game as an unknown result.

In [FIDE mode]({% link docs/running-an-event/fide-mode.en.md %}), and in team Swiss tournaments, a result other than a draw entered after the next round was paired asks for a confirmation and is logged.

---

## Results of a round not published yet {#results-of-a-round-not-published-yet}

When the tournament is shown on screens or sent to online services, the results of a round are entered once the round is [published]({% link docs/running-an-event/pairing-a-round.en.md %}#publishing-the-pairings), so that the screens never show results for pairings the players have not seen. The board window of such a round says so, and its **Unlock** button lets you enter results anyway, for instance to record in advance the forfeits of a player you know will not come. Those results stay hidden from the public until the round is published.

---

## Correcting results {#correcting-results}

Any result can be corrected by opening its board window again.

To avoid accidental changes, _Sharly Chess_ warns you before you change a past round. You can then enter **unsafe mode**, which allows the other changes to the same round without a warning. Displaying another round leaves this mode.

In [FIDE mode]({% link docs/running-an-event/fide-mode.en.md %}#correcting-the-previous-round), there is no unsafe mode: each change to the previous round is confirmed and logged, and older rounds cannot be changed without leaving FIDE mode. A wrong result of an older round can still be [corrected for the rating report]({% link docs/running-an-event/fide-mode.en.md %}#correcting-a-game-for-the-rating-report), without changing the pairings or the standings.

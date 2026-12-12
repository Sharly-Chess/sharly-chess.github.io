---
layout: page
title: Importing and exporting tournaments
permalink: /importing-tournaments/
page_id: importing-tournaments
parent: Managing Tournaments
grand_parent: Running an Event
nav_order: 40
---

# Importing and exporting tournaments

_Sharly Chess_ reads and writes the formats used between chess programs and by the rating servers:

| To… | Use |
|---|---|
| Send the results to _FIDE_ or a federation | The [TRF export](#exporting-a-tournament) of the tournament. |
| Continue in _Sharly Chess_ a tournament started in another program | The [TRF import](#importing-a-tournament). |
| Send the games to a broadcast or a game-entry tool | The [PGN export](#exporting-a-tournament). |
| Move an event to another computer, give it to another arbiter, or keep a copy of it | The [event export]({% link docs/running-an-event/creating-an-event.en.md %}#exporting-and-importing-an-event), in the SCE format. |

To import or export players only, see [Importing and exporting players]({% link docs/running-an-event/importing-players.en.md %}).

---

## Exporting a tournament {#exporting-a-tournament}

On the **Tournaments** tab, open the **Actions** menu of the tournament, then **Export**.

![The Export menu of a tournament](/assets/images/tournament-io/export-menu.en.webp){: .window}

| Format | Contents |
|---|---|
| **TRF26 (final)** | The final report of the tournament, in the TRF26 format of _FIDE_, with the games [corrected for the rating report]({% link docs/running-an-event/fide-mode.en.md %}#correcting-a-game-for-the-rating-report). Offered once every game of the last round has its result. |
| **TRF26 (ITDX)** | Before that, a partial TRF, to exchange data while the tournament is under way: the games without a result are exported as unknown results. The file name ends with `-itdx`. |
| **PGN (last round)** | The games of the current round, with their results, to transfer the pairings to a broadcast or to enter the moves of the games. |
| **PGN (all rounds)** | The same for all the rounds paired so far. |

A tournament reported to _FIDE_ over several [rating periods]({% link docs/running-an-event/rating-periods.en.md %}) also has a TRF file for each period, listed below the TRF26 entry (see [Exporting a slice]({% link docs/running-an-event/rating-periods.en.md %}#exporting-a-slice)). [Plugins]({% link docs/plugins/index.en.md %}) can add their own formats, such as **PAPI** with the [FFE plugin]({% link docs/plugins/france/ffe.en.md %}).

The TRF export is not offered for the pairing systems whose score is not a count of game points, such as Keizer.

### The data loss warning {#the-data-loss-warning}

A TRF file holds the tournament as the rating servers need it, but not everything _Sharly Chess_ knows about it: the screens, the prizes, the timers, the players' contact details, the settings… Before a TRF (or a _Papi_) export, a window reminds you of it:

![The warning shown before a TRF export](/assets/images/tournament-io/data-loss-window.en.webp){: .window}

- **Export event (SCE format)** exports the whole event instead, with all its data (see [Exporting and importing an event]({% link docs/running-an-event/creating-an-event.en.md %}#exporting-and-importing-an-event)): use it to move or keep a copy of the event.
- **Export players (CSV format)** exports the players of the tournament, with all their data.
- **Export tournament (… format)** downloads the TRF file: use it to send the results.

---

## Importing a tournament {#importing-a-tournament}

A tournament started in another program can be continued in _Sharly Chess_ from its TRF file. On the **Tournaments** tab:

- **Import a tournament** › **TRF file** creates a new tournament from the file;
- **Actions** › **Import** › **TRF file**, on a tournament that has not started yet, replaces its players with those of the file. A checkbox then asks you to confirm that its players will be deleted.

![The Import TRF file window](/assets/images/tournament-io/trf-import-window.en.webp){: .window}

- **File**: a `.trf` file, in the TRF06, TRF16 or TRF26 format. The version is recognised automatically.
- **Rating**: the time control of the ratings in the file (Standard, Rapid or Blitz), which becomes that of the tournament.

As soon as the file is chosen, it is read and checked, and the window says what it will do:

- a red message explains an error that prevents the import, such as an unknown federation, a player given twice, or a pairing system that _Sharly Chess_ cannot reproduce;
- a yellow message lists what was filled in for an older file (TRF06 or TRF16), which lacks some of the TRF26 data: the pairing system, the tie-breaks, the meaning of the byes… Check these assumptions, and correct the tournament after the import if needed;
- the same message lists what the file holds but _Sharly Chess_ will not import, such as unknown tie-breaks.

The import brings in the tournament's dates, rounds, pairing system, tie-breaks, acceleration and prohibited pairings, the players with their ratings, and all the pairings and results, byes and forfeits included. The players' check-in is not imported. An imported tournament is in [FIDE mode]({% link docs/running-an-event/fide-mode.en.md %}), and a [backup]({% link docs/running-an-event/backups.en.md %}) is taken before the import.

A team TRF file can only be imported into a team event, and an individual one into an individual event.

### The pairing check {#the-pairing-check}

After the import, _Sharly Chess_ pairs each imported round again with its own pairing engine, and compares the result with the pairings of the file. When they differ, a window shows, for each round, the pairs that differ:

![Imported pairings that differ from those of the pairing engine](/assets/images/tournament-io/imported-pairings.en.webp){: .window .wide}

A difference is not always a mistake: the arbiter may have paired a late arrival by hand, or the other program may follow the rules differently. It is a breach of the integrity of the pairings, though: it is logged, and recorded in the TRF of the tournament. **Keep the tournament** to continue with it, or **Delete the tournament…** to import a corrected file.

When an older file had to be completed, the window also lists the assumptions made, since a wrong one, such as a wrong pairing system, can make a round differ.

[Plugins]({% link docs/plugins/index.en.md %}) can add their own importers, such as **Papi file** with the [FFE plugin]({% link docs/plugins/france/ffe.en.md %}), and **ChessEvent** with the [ChessEvent plugin]({% link docs/plugins/france/chessevent.en.md %}). These do not run the pairing check.

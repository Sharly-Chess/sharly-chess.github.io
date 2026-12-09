---
layout: page
title: Journal
permalink: /journal/
page_id: journal
parent: Running an Event
nav_order: 160
---

# Journal

Each event keeps a journal of what is done to it: results, pairings, players, teams, tournaments and staff accounts, with when it was done, by whom and from where. When a result is disputed, or a player says they were checked in, the journal tells what happened.

Open it with **Journal** in the sidebar of the event.

![The Journal page](/assets/images/journal/journal.en.webp)

The most recent entries come first, and older ones are loaded as you scroll down. The page follows the event as it happens: an entry written from another device, a screen or a plugin appears on top straight away.

---

## The columns {#the-columns}

| Column | Contents |
|---|---|
| **Date** | When the action was done, to the minute. |
| **Tournament** | The tournament it concerns, if any. |
| **Round** | The round it concerns, if any. |
| **Action** | What was done, in one sentence, with an icon for its category. A [note](#adding-a-note) is shown as written. |
| **Who** | **Administrator**, or the name of the [staff account]({% link docs/network/staff.en.md %}) it was done from. A deleted account is still named, followed by _(deleted account)_. **Nobody** is shown for what _Sharly Chess_ did on its own. |
| **Where** | **This computer** (the one running _Sharly Chess_), **Another device** of the [network]({% link docs/network/index.en.md %}), **Screen [name]** for a check-in or a result entered on a screen, or the name of a plugin, such as _Sharly-Chess.com_ or _ChessEvent_, for what it brought in. Hover over **Another device** or a screen to see the address of the device. |

The sentences are put together in the language of whoever reads the journal, but the players, teams and tournaments are named as they were at the time: renaming a player, or deleting them, does not change the entries that name them.

---

## What gets recorded {#what-gets-recorded}

| Category | Actions |
|---|---|
| **Results** | Results entered, changed or cleared; knock-out winners; bonus and penalty points; illegal moves; games [corrected for the rating report]({% link docs/running-an-event/fide-mode.en.md %}#correcting-a-game-for-the-rating-report); the manual tie-break. |
| **Pairings** | Rounds paired, unpaired, published and unpublished; boards paired or unpaired by hand; manual pairing; colours swapped; byes; pairing settings; [prohibited pairings]({% link docs/running-an-event/prohibited-pairings.en.md %}); round-robin schedules. |
| **Players** | Players added, edited, renamed, moved, replaced, deleted, withdrawn or brought back; check-in; imports; renumbering; updates from a data source. |
| **Teams** | The same for teams, and their line-ups and players. |
| **Tournaments** | Tournaments created, imported, renamed or deleted; the number of rounds; the [tie-breaks]({% link docs/running-an-event/tie-breaks.en.md %}); the pairing system; the opening and closing of the online check-in; the settings; leaving [FIDE mode]({% link docs/running-an-event/fide-mode.en.md %}). |
| **Event** | The event created, imported or restored from a [backup]({% link docs/running-an-event/backups.en.md %}); its settings; staff accounts and their access levels. |
| **Notes** | The [notes](#adding-a-note) written by the arbiters. |

The screens, the timers and the prizes are not recorded: they show the event, or come after its arbitration, and are not part of it.

{: .note }
> :information_source: The **Deviations** button of the Pairings tab is something else: it lists only the breaches of the integrity of the pairings and the changes to the fixed settings of a tournament, which are also written in its TRF file (see [FIDE mode]({% link docs/running-an-event/fide-mode.en.md %}#deviations)).

---

## Filtering the journal {#filtering-the-journal}

The four lists above the table narrow it down:

- **Tournament**: one tournament, or **All the tournaments**.
- **Category**: one of the categories above, or **Everything**.
- **Who**: one person, or **Everyone**.
- **Where**: one place, such as one device of the network or one screen, or **Everywhere**.

The lists only offer what the journal holds.

---

## Adding a note {#adding-a-note}

The actions do not say everything: a decision, an appeal, a remark. **Add a note** (or the `+` key) writes one in the journal.

![The Add a note to the journal window](/assets/images/journal/note-window.en.webp){: .window}

- **Note**: the text of the note.
- **Tournament**: the tournament it concerns, or **None in particular**. The note is given the current round of the tournament.

A note can be deleted with the <i class="bi-trash"></i> button at the end of its row. The other entries can be neither changed nor deleted.

---

## Downloading the journal {#downloading-the-journal}

**Download** saves the whole journal, whatever the filters, as a CSV file named `<event id>-journal.csv`, which opens in any spreadsheet. It has a column for each column of the page, plus the **Category**, the **Note** and the **Address** of the device.

---

## Who can see the journal {#who-can-see-the-journal}

The administrator, and the staff accounts allowed to **View the journal of the event and write notes in it**, which comes with the **Chief Arbitration** access level (see [Access levels]({% link docs/network/access-levels.en.md %})).

## The journal and copies of the event {#the-journal-and-copies-of-the-event}

- An [exported event]({% link docs/running-an-event/importing-tournaments.en.md %}#exporting-an-event) takes its journal along, unless **Include the journal** is turned off. It is also left out with the players, since it names them.
- A **duplicated** event starts with an empty journal, whose first entry says which event it is a copy of.

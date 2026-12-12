---
layout: page
title: Synchronisation
parent: Sharly-Chess.com
permalink: /integration/synchronisation
page_id: integration-synchronisation
nav_order: 200
---

# _Sharly-Chess.com_ — Synchronisation

An event created on _Sharly-Chess.com_ is imported into _Sharly Chess_, which then keeps the two in step: registrations made online arrive in _Sharly Chess_, changes made in _Sharly Chess_ go back to the site, and the pairings and results are published there as the tournaments go on.

---

## Connecting an event {#connecting-an-event}

On the list of events, **Import from Sharly-Chess.com** opens the site in your browser. Sign in, choose the event and authorise _Sharly Chess_: the event is created with its tournaments and their registrations.

Everything about the link is then found in the **Data transfer** menu of the event, under **Sharly-Chess.com**.

---

## The Sharly-Chess.com window {#the-sharly-chess-com-window}

**Data transfer** › **Sharly-Chess.com**, in the sidebar of the event, opens the window that follows the link. Its two sections match the two directions of the link.

### Registrations and tournament settings {#registrations-and-tournament-settings}

Changes made here or on _Sharly-Chess.com_ are merged both ways:

- **Players**: registrations, player details and check-ins. A player registered online appears in _Sharly Chess_; a player added, changed or deleted in _Sharly Chess_ is added, changed or deleted on the site.
- **Tournaments**: their name, dates, number of rounds, time control and the other settings the site holds.

**Synchronize now** synchronises at once, and **Last synchronisation** says when it was last done. With **Synchronize automatically** on, _Sharly Chess_ synchronises every 3 minutes, and every minute while a check-in is open.

When the same detail of a player or of a tournament has been changed on both sides since the last synchronisation, _Sharly Chess_ cannot choose between the two values: **Resolve player conflicts** or **Resolve tournament conflicts** shows them side by side so you can pick one. Everything else goes on synchronising in the meantime.

**Resolve duplicated players** lists the players that exist on one side and could not be created on the other because they were already there, so that one of the two can be deleted.

**Import a Sharly-Chess.com tournament** brings in a tournament of the event that this computer does not hold yet, and **Upload a local tournament** creates on the site a tournament that only exists here.

### Pairings and results {#pairings-and-results}

The pairings and the results are published from this computer to _Sharly-Chess.com_ only. Each tournament has a line, with the date of its **Last upload** and its status:

| Status | |
|---|---|
| **Not started** | The tournament has not started yet: there is nothing to upload. |
| **Never uploaded** | The tournament has never been uploaded. |
| **Up to date** | Nothing has changed since the last upload. |
| **Modified** | Pairings or results have changed since the last upload. |
| **Pending** | An upload is planned. |
| **Ongoing** | The tournament is being uploaded. |
| **Failure** | The last upload failed: hover over the status to read why. |

**Upload** sends one tournament, and **Upload all tournament results** all of them. A tournament is also uploaded automatically as soon as its pairings or results change.

### When the link fails {#when-the-link-fails}

A banner at the top of the window says what stops the link: no internet connection, the site not reachable at the moment, the event deleted on the site, or **Authorisation failed or expired**. **Retry** tries again; **Authorisation** connects this computer to the event again, by signing in on the site.

---

## What the link sets and locks {#what-the-link-sets-and-locks}

The event imported from _Sharly-Chess.com_ has the **Sharly-Chess.com** plugin turned on: this is what links it. Some settings of the event are then controlled from the site, and cannot be changed in _Sharly Chess_: their field says _This field is controlled from Sharly-Chess.com_. They are:

- the **Age categories** of the event, with their reference date and the month they change;
- **Allow multi-tournament players**, while no player plays several tournaments.

Change them on the site: the next synchronisation brings them in.

Some actions are refused while the tournaments are linked:

- a player cannot be moved from a tournament synchronised with _Sharly-Chess.com_ to one that is not;
- the players can be distributed between the tournaments only when all of them are synchronised.

The link works for individual events only.

---

## Several computers on one event {#several-computers-on-one-event}

Several computers can be connected to the same event at the same time: the organisers handling registrations, the arbiters each running their tournaments. A computer can hold every tournament of the event, or only some of them.

**Connect each computer on its own**, with **Import from Sharly-Chess.com**, rather than copying the event file from one to the other (see [Copying an event to another computer](#copying-an-event-to-another-computer) below). A computer that only runs some of the tournaments can delete the others once the event is imported: their players stay registered on the site. **Import a Sharly-Chess.com tournament** brings one back later.

The site is the meeting point: each computer sends what it changed and receives what the others changed.

- **Each computer only sends the details it changed.** One person correcting a player's club while another checks the same player in does not undo either change.
- **The same detail changed on two computers** before they synchronise is a conflict, resolved on the computer that synchronises second.
- **Only one computer pairs a tournament and uploads its results.** Results uploaded from two computers for the same tournament replace each other on the site.

### A player removed online after playing {#a-player-removed-online-after-playing}

A registration may be cancelled or deleted on the site — by a player, or by an organiser on another computer — once the player has already played. The computer that holds the pairings does not drop the player on its own: the player stays in the tournament as they are, and **Players removed on Sharly-Chess.com** lists them in the **Sharly-Chess.com** window. The **Data transfer** menu shows an error badge until each is dealt with:

- **Withdraw** gives the player a zero-point bye in every round that holds nothing for them yet; the rounds already played, and any bye they had asked for, are kept.
- **Keep** leaves the player in the tournament and registers them on the site again at the next synchronisation.

Check this list before pairing the next round.

### A player moved to another tournament {#a-player-moved-to-another-tournament}

When a player is moved, online or on another computer, to a tournament this computer does not hold, the player leaves this computer's tournament. A player who has already played stays where they are, and is moved back on the site.

### Changes the site refuses {#changes-the-site-refuses}

If the site refuses a change — a value it does not accept, or a momentary error on its side — the last synchronisation shows a failure, the **Data transfer** menu shows an error badge, and the change is sent again at the next synchronisation. The logs say which change was refused and why.

---

## Copying, duplicating and restoring {#copying-duplicating-and-restoring}

### Copying an event to another computer {#copying-an-event-to-another-computer}

The connection to _Sharly-Chess.com_ belongs to the computer that made it. When an event file is copied to another computer, the copy does not use that connection: its first synchronisation stops with _Authorisation failed or expired_, and the original computer carries on as before.

The **Authorisation** button of the **Sharly-Chess.com** window connects the copy on its own, after which both computers synchronise. If the original no longer needs to, it is simpler to stop using it.

### Duplicating an event {#duplicating-an-event}

A **duplicated** event is not linked to _Sharly-Chess.com_: it is a copy to look at, and nothing of it is uploaded or synchronised. The **Sharly-Chess.com** plugin is turned off in the copy, which frees the fields the site controlled. The event it was taken from keeps the link.

### Restoring a backup {#restoring-a-backup}

Restoring a [backup]({% link docs/running-an-event/backups.en.md %}) of a linked event rolls back the rounds and the results, and the next upload sends them to the site. It does not roll back the players: _Sharly-Chess.com_ holds that list, and the next synchronisation brings back the registrations, check-ins and player details as they stand on the site, including those added, changed or deleted since the backup. Make those corrections again after restoring, or make them on the site.


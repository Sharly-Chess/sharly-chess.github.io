---
layout: page
title: Chess-Results.com
parent: Plugins
permalink: /plugins/chess-results
page_id: plugins-chess-results
nav_order: 200
---

This plug-in allows you to publish tournaments on the [_Chess-Results.com_](https://chess-results.com/Default.aspx?lan=1) website.

Manual uploading can be accessed from the side bar (`Upload` > `Chess-Results.com`).
You can also enable automatic uploads (via the tournament settings) so that any changes to the tournament are updated in real time on _Chess-Results.com_.

---

## How _Chess-Results.com_ recognises a tournament

_Chess-Results.com_ knows each tournament by two numbers:

- its **number**, which is in its address (`chess-results.com/tnr1501491.aspx`);
- the **creator ID** it was created under, shown on its public page ("Creator/Last Upload: Sharly Chess 57311").

Every upload sends both, and the settings page of the tournament, where it is changed or deleted, is reached with both. A tournament keeps its creator ID for good: it cannot be changed.

Each person and each organiser on _Sharly-Chess.com_ has one creator ID, given with their first tournament. A tournament is created under the creator ID of the person or organiser it is uploaded for: its **owner**.

| What | Where it is kept |
|---|---|
| The number and creator ID of each tournament | In the event, on the computer |
| The owner of the event, and the key it uploads with | In the event, on the computer |
| The creator ID of each person and organiser | On _Sharly-Chess.com_ |
| The list of the tournaments uploaded for each person and organiser | On _Sharly-Chess.com_ |
| The list of the events uploading as each person and organiser | On _Sharly-Chess.com_ |

## Who an event uploads as

New tournaments are uploaded to _Chess-Results.com_ as a person or an organiser on _Sharly-Chess.com_, so that they can still be found there if the computer or the event is lost:

- **An event on _Sharly-Chess.com_** uploads as its organiser, under the organiser's creator ID, without signing in and with nothing to choose.
- **Any other event**: click **Sign in to Sharly-Chess.com** in the _Chess-Results.com_ window, once per event. The site opens in your browser; once you have signed in, you come back to the event, choose **Upload this event as** yourself or one of the organisers you are an arbiter of, and **Save**. The window then shows **Uploaded as** with the name and creator ID.

The event keeps a key that lets it upload as that person or organiser, and nothing else: your sign-in is not kept on the computer. Two events on the same computer can therefore be uploaded for different people or organisers, and a copy of the event file sent to someone else gives them no access to your account.

The choice can be changed with **Change**. Once tournaments of the event are on _Chess-Results.com_, they keep the creator ID they were created under, so **Change** lists them first: those not finished are deleted from _Chess-Results.com_ when you confirm with **Delete and choose again**, and their next upload creates new tournaments. A tournament finished for more than about a week can no longer be deleted on _Chess-Results.com_: tick the box to leave it there as it is, and its next upload creates a new tournament.

A tournament already on _Chess-Results.com_ keeps uploading without signing in: everything its uploads need is in the event.

For each tournament, the _Chess-Results.com_ window shows its number, its creator ID and who it belongs to. The card of the tournament shows its number, and its creator ID when you hover it.

## Managing the tournaments on _Sharly-Chess.com_

The tournaments uploaded for you are listed on _Sharly-Chess.com_ under **Account** > **Chess-Results.com tournaments**, and those of an organiser on the organiser's **Chess-Results.com** page, with the creator ID at the top. **Manage** opens the settings page of a tournament on _Chess-Results.com_, to change or delete it, from any computer.

The same page lists the events uploading as you or as the organiser, with who chose it and when they were last used. If a computer or an event file is lost, **Revoke** stops its key: its tournaments stay on _Chess-Results.com_, and someone can sign in from the event again.

## Several computers on the same event

When several computers hold the same event on _Sharly-Chess.com_, the first one to upload a tournament creates it on _Chess-Results.com_ and the others update that same tournament. Each upload replaces what is online, so the last computer to upload is the one whose data is shown.

## Tournaments uploaded before signing in

Before _Sharly-Chess.com_ handed out creator IDs, each computer used one of its own. Once you have chosen who an event uploads as, its earlier tournaments are listed on _Sharly-Chess.com_ too. While you are signed in, the _Chess-Results.com_ window also lists the other events of this computer whose tournaments cannot be found on _Sharly-Chess.com_ yet, and lets you choose who each of them was uploaded as: its organiser on _Sharly-Chess.com_ is offered first, otherwise yourself. The tournaments keep the creator ID they were created under, and their pages on _Chess-Results.com_ do not change; the arbiters of the owner you choose will see that creator ID.

Your computer's creator ID becomes yours on _Sharly-Chess.com_ if nobody holds it yet, so that your earlier tournaments and your new ones share it. It never becomes an organiser's: organisers always get a creator ID of their own.

## A restored or imported event

A backup restored as a separate copy, a duplicated event, or an event imported again, no longer knows its tournaments on _Chess-Results.com_, so that it does not update them by mistake, nor who it uploads as: sign in to _Sharly-Chess.com_ from it again. To update the tournaments of the original rather than create new ones, use **Attach an existing tournament** in the _Chess-Results.com_ menu of each card: choose the tournament in the list of the tournaments of the event's owner (the list shows once you have chosen who the event uploads as), or give its number. The next upload updates that tournament, at the same address. A tournament already attached to another event on this computer is marked as such, so that you do not attach two events to it by mistake.

## Deleting a tournament from _Chess-Results.com_

Use **Delete from Chess-Results.com** in the _Chess-Results.com_ menu of the tournament's card. The tournament is deleted from _Chess-Results.com_ and its automatic upload turned off; its next upload creates a new tournament, at a new address. _Chess-Results.com_ no longer lets a tournament be deleted about a week after it ends: the window then offers to forget it, leaving it online as it is.

A tournament deleted on _Chess-Results.com_ itself, for example from its settings page, is forgotten as soon as the _Chess-Results.com_ window opens, which checks the event's tournaments there, or at its next upload, which _Chess-Results.com_ refuses: _Chess-Results.com_ gives its number to the next tournament created, by anyone, so its links would otherwise lead to someone else's tournament. The window says so, and the tournament is no longer uploaded automatically: upload it by hand to create a new tournament, and automatic upload resumes. A finished tournament is shown as such.

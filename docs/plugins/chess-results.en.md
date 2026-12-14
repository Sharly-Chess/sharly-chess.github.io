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
| The list of the events connected for each person and organiser | On _Sharly-Chess.com_ |

## Connecting an event to _Sharly-Chess.com_

To upload a new tournament, the event must be connected to _Sharly-Chess.com_, once:

- **An event on _Sharly-Chess.com_** is connected on its own, through its link to the site, when the _Chess-Results.com_ window opens. It belongs to its organiser: its tournaments are uploaded for the organiser, under the organiser's creator ID, with nothing to choose.
- **Any other event** is connected with the **Connect this event to Sharly-Chess.com** button of the _Chess-Results.com_ window. It opens the site in your browser; once you have signed in, you come back to the event and choose who its tournaments are uploaded for: yourself, or one of the organisers you are an arbiter of. **Connect** saves the choice.

The event keeps a key that lets it upload for that owner, and nothing else: your sign-in is not kept on the computer. Two events on the same computer can therefore be uploaded for different people or organisers, and a copy of the event file sent to someone else gives them no access to your account.

The owner can be changed with **Change** until a tournament of the event is on _Chess-Results.com_; after that, it can no longer change.

A tournament already on _Chess-Results.com_ keeps uploading without connecting: everything its uploads need is in the event.

For each tournament, the _Chess-Results.com_ window shows its number, its creator ID and who it belongs to. The card of the tournament shows its number, and its creator ID when you hover it.

## Managing the tournaments on _Sharly-Chess.com_

The tournaments uploaded for you are listed on _Sharly-Chess.com_ under **Account** > **Chess-Results.com tournaments**, and those of an organiser on the organiser's **Chess-Results.com** page, with the creator ID at the top. **Manage** opens the settings page of a tournament on _Chess-Results.com_, to change or delete it, from any computer.

The same page lists the events connected to upload for you or for the organiser, with who connected them and when they were last used. If a computer or an event file is lost, **Revoke** stops its key: its tournaments stay on _Chess-Results.com_, and the event can be connected again.

## Several computers on the same event

When several computers hold the same event on _Sharly-Chess.com_, the first one to upload a tournament creates it on _Chess-Results.com_ and the others update that same tournament. Each upload replaces what is online, so the last computer to upload is the one whose data is shown.

## Tournaments uploaded before connecting

Before _Sharly-Chess.com_ handed out creator IDs, each computer used one of its own. A connected event adds its earlier tournaments to its owner's list. While you are signed in to connect an event, the _Chess-Results.com_ window also lists the other events of this computer whose tournaments are in no list yet, and lets you connect each of them for the person or organiser it was uploaded for: its organiser on _Sharly-Chess.com_ is offered first, otherwise yourself. The tournaments keep the creator ID they were created under, and their pages on _Chess-Results.com_ do not change; the arbiters of the owner you choose will see that creator ID.

Your computer's creator ID becomes yours on _Sharly-Chess.com_ if nobody holds it yet, so that your earlier tournaments and your new ones share it. It never becomes an organiser's: organisers always get a creator ID of their own.

## A restored or imported event

A backup restored as a separate copy, or an event imported again, no longer knows its tournaments on _Chess-Results.com_, so that it does not update them by mistake. To update them again, use **Attach an existing tournament** in the _Chess-Results.com_ menu of each card: choose the tournament in the list of the tournaments of the event's owner (the event must be connected for the list to show), or give its number. The next upload updates that tournament, at the same address. A tournament already attached to another event on this computer is marked as such, so that you do not attach two events to it by mistake.

## A tournament deleted on _Chess-Results.com_

If you delete a tournament on _Chess-Results.com_, use **Upload as a new tournament** in the _Chess-Results.com_ menu of its card: the next upload creates a new tournament, at a new address.

---
layout: page
title: ChessEvent
parent: For France
permalink: /plugins/france/chessevent
page_id: chessevent-plugin
nav_order: 500
---

# The _ChessEvent_ plugin

_ChessEvent_ is the online registration platform used for many tournaments organised in France, run by the Brittany Chess League. The **ChessEvent** plugin imports the players registered there into your tournaments, with their registration and their check-in, and imports them again at any time to pick up the late registrations.

The plugin needs the [FFE plugin]({% link docs/plugins/france/ffe.en.md %}), installed with it, and works for individual events whose federation is FRA. [Install it]({% link docs/plugins/index.en.md %}), then turn it on in the **Plugins** section of the event's configuration.

---

## The ChessEvent account {#the-chessevent-account}

When the plugin is turned on, the event's configuration asks for the credentials used for all its tournaments:

- **ChessEvent user name** and **ChessEvent password**: those of your account on the platform;
- **ChessEvent event**: the identifier of the event on the platform, found in the address of its page.

{% figure [caption: "An event on the _ChessEvent_ platform"] %}
![An event on the _ChessEvent_ platform](/assets/images/chessevent/chessevent-example.jpg)
{% endfigure %}

Here, the identifier of the event is `BRE_35_Bretagnejeunes2025`, and that of one of its tournaments `Tournoi U12`.

---

## Importing a tournament {#importing-a-tournament}

On the **Tournaments** tab, choose **Import a tournament** › **ChessEvent**. The user name, password and event are those of the event, shown as _defined in the event_: fill them in only to use others for this tournament. Give the **ChessEvent tournament**, the name of the tournament on the platform, such as `Tournoi U12`.

A new tournament is created with the players registered on _ChessEvent_, and their check-in.

---

## Synchronising the tournaments {#synchronising-the-tournaments}

**Data transfer** › **ChessEvent**, in the sidebar of the event, opens **Synchronize tournaments with ChessEvent**. Each tournament has a line, with its **ChessEvent tournament**, its **Status** and the date of its **Last synchronisation**.

{: .warning }
> :warning: Synchronising a tournament **overwrites all of its player data** with that of _ChessEvent_: the players are deleted and imported again. Changes made to the players in _Sharly Chess_ are lost. Tick **I confirm that I have read and acknowledged the warning** to synchronise.

The button of a line synchronises that tournament, and **Synchronize all tournaments** all of them. Once a tournament has started, it can no longer be synchronised: its status becomes **Started**.

| Status | |
|---|---|
| **Never synchronized** | The tournament has not been synchronised yet. |
| **Success** | The last synchronisation succeeded. |
| **Not configured**, **Settings error** | The user name, the password, the event or the tournament is missing: hover over the status to see which. |
| **Started** | The tournament has started: the plugin no longer changes it. |
| **Connection failed**, **Authentication failed**, **Unauthorized access** | _ChessEvent_ could not be reached, or refused the user name and password. |
| **Event not found**, **Tournament not found** | The identifier of the event or the name of the tournament is not that of the platform. |
| **Unexpected error** | Something else went wrong: the logs say what. |

{: .tip }
> :point_right: Correct the players' details on _ChessEvent_ rather than in _Sharly Chess_ until the tournament starts: the next synchronisation would undo the corrections made in _Sharly Chess_.

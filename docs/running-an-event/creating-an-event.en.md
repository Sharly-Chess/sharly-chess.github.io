---
layout: page
title: Creating and Managing Events
permalink: /creating-an-event/
page_id: creating-an-event
parent: Running an Event
nav_order: 100
---

# Creating and Managing Events

## The list of events {#the-list-of-events}

The sidebar of the home page sorts the events by their dates: **Current** (under way today), **Upcoming** and **Passed**, and **Archived** for those you have put aside. The number next to each list is the number of its events.

![The list of the passed events](/assets/images/events/events-list.en.webp)

Each line gives the dates of the event, its tags, its number of tournaments and players, and its type. <i class="bi-eye" style="color: #198754;"></i> marks a public event. The arrow at the start of a line opens it, to show its organiser, its content and its plugins; **Details** opens every line, and the buttons next to it switch between the list and cards.

![An event opened in the list](/assets/images/events/event-open.en.webp)

The buttons at the end of a line [export](#exporting-and-importing-an-event) the event, show its [backups]({% link docs/running-an-event/backups.en.md %}), edit its properties, [duplicate](#duplicating-an-event) it and [archive](#archiving-restoring-and-deleting) it.

An event marked <i class="bi-exclamation-triangle-fill" style="color: #dc3545;"></i> uses a [plugin]({% link docs/plugins/index.en.md %}) that is not installed: install the plugin to open it.

---

## Creating an event {#creating-an-event}

Events are created from the arbiter’s home page by clicking the **Create an event** button.

Only the **Name** is required: every other field has a default value, and can be changed later.

| **Public event** | Only allowed users can see private events. Relevant if you're using other devices on your [network]({% link docs/network/index.en.md %}) to display [Screens]({% link docs/screens/index.en.md %}): only events marked as _public_ will be accessible from those devices. |
| **Allow multi-tournament players** | Allow a player to take part in several tournaments of the event. Individual events only; it can't be turned off once the event has multi-tournament players. |
| **Federation** | The chess federation responsible for the event. This information will be included in the TRF export.  Note that the availablility of federation specific plugins also depend on this field.  You can set a default federation for all Events in your _Sharly Chess_ settings. |
| **Event type** | Whether this is an _individual_ event or a _team_ event. It is chosen here, at creation, and **cannot be changed afterwards** — it determines the pairing systems, documents and screens available. See [Team events]({% link docs/team-tournaments/index.en.md %}). |
| **Name** | Required. A user-friendly name, used for display purposes (e.g. on [Screens]({% link docs/screens/index.en.md %})). |
| **Rating retrieval by default** | The kind of rating the default sequence of the tournaments looks for first, and the one it falls back on, unless they [choose another sequence]({% link docs/running-an-event/creating-a-tournament.en.md %}#ratings). |
| **Unrated players** | The rating of the players no list rates and for whom no value is typed, 1400 by default. Each tournament may set its own (see [Ratings]({% link docs/running-an-event/creating-a-tournament.en.md %}#ratings)). When a federation plugin prescribes this rating, the field is disabled. |
| **Check the ratings against the lists** | On by default. Warns on the Players page when the rating lists give some players a different rating (see [Ratings]({% link docs/running-an-event/ratings.en.md %}#automatic-check)). |
| **Location** | The location of the event (e.g. city or venue). |
| **Tags** | Free labels to organise and filter the list of events. Tags are shared by all the events of this installation, and are removed when an event is exported or imported. |

The event has no dates of its own: it runs from the start of its first tournament to the end of its last one.

Two sections are collapsed by default:

| **Age categories** | The **Base date** on which the players' age categories are worked out, by default the start date of each tournament (useful for long events crossing two sporting seasons), and the **Start of the sporting season**, January by default. |
| **Organiser** | The **Organiser**, the **Home page**, the **Director** (the person in charge of the event) and the **Contact email**. The home page must be a valid URL and the email a valid address. |

You can also activate any plugins that you'll need for this event. Some ask for more information: for example, a ChessEvent user needs a password.

### The unique ID {#the-unique-id}

Each event has a **Unique ID**, such as `open_de_liffre_2026`: it names the file of the event and appears in the addresses of its pages, those of its screens included. It is shown at the top of the event's configuration window, where <i class="bi-pencil"></i> changes it; the [championships]({% link docs/championship/index.en.md %}) that use the event follow. Since the addresses of the screens change with it, choose it before the event starts. A duplicated or imported event whose ID is already used receives a number, such as `open_de_liffre_2026-2`.

### Tags {#tags}

Tags sort the events of your installation, such as `Youth`, `Club` or `2026`. Choose them in the **Tags** field of the event's configuration; the **Tags** button next to the field creates, renames, recolours and deletes them, or adds ready-made sets. Once tags exist, a tag filter appears above the list of events.

---

## Duplicating an event {#duplicating-an-event}

To run a new edition of an event, duplicate it rather than starting again: click <i class="bi-copy"></i> on its line.

![The Duplicate event window](/assets/images/events/duplicate-window.en.webp)

- **Include players** (**Include teams and players** in a team event): keeps the players, for an event with the same entrants.
- **Include pairings**: keeps the pairings and results as well, for a copy to look at or to try something on.
- **Start date**: moves all the dates of the tournaments and timers so that the event starts on that day.

The other fields are those of the event's configuration, for the copy. The copy keeps the tournaments, their settings, the screens, the timers, the prizes and the staff accounts. It starts with an empty [journal]({% link docs/running-an-event/journal.en.md %}), is not linked to [_Sharly-Chess.com_]({% link docs/events/synchronisation.en.md %}#duplicating-an-event), and does not keep the password of the [Custom upload]({% link docs/plugins/custom-upload.en.md %}).

---

## Archiving, restoring and deleting {#archiving-restoring-and-deleting}

<i class="bi-archive"></i> **archives** an event: it leaves the lists of events and goes to **Archived**, where it is kept until you delete it. Archiving an event that a [championship]({% link docs/championship/index.en.md %}) takes its results from breaks that source: _Sharly Chess_ warns you first.

In the **Archived** list, each event shows the date it was archived, with:

- **Restore**, which puts it back in the lists of events;
- **Delete**, which deletes it for good. This cannot be undone: [export](#exporting-and-importing-an-event) the event first if you may need it again.

---

## Exporting and importing an event {#exporting-and-importing-an-event}

The SCE format (**S**harly **C**hess **E**vent) holds a whole event: its tournaments, players, pairings, screens, prizes, timers and settings. It is the format to use to move an event to another computer, to give it to another arbiter, or to keep a copy of it.

### Exporting an event {#exporting-an-event}

Click **Export** on the event's card, on the home page, or in the event's configuration window, or **Export event (SCE format)** in the [data loss warning]({% link docs/running-an-event/importing-tournaments.en.md %}#the-data-loss-warning).

![The Event export window](/assets/images/tournament-io/event-export-window.en.webp){: .window}

| Option | When it is off |
|---|---|
| **Include players** | The players (and teams) are left out, with the pairings and the journal, which names them: only the tournaments and the settings are exported. On by default. |
| **Include private player data (emails, phone numbers, etc.)** | The players' email addresses and phone numbers are left out. Off by default. |
| **Include IDs and passwords for uploading results** | The connections to the sites the results are uploaded to (_FFE_, _Chess-Results_, _ChessEvent_, _Sharly-Chess.com_, your own server) are left out, so that whoever receives the file cannot upload in your name. Off by default. |
| **Include the journal (what was done, when and by whom)** | The [journal]({% link docs/running-an-event/journal.en.md %}) is left out. On by default. |

The tags of the event are never exported. The file is named after the event: `<event id>.sce`.

### Importing an event {#importing-an-event}

On the home page, choose **Create an event** › **Import an SCE file**, then the file. The event is added to your events: it never replaces an existing one. Its identifier is taken from the file name; if an event already has it, the imported one receives a new one, such as `my-event-2`.

The plugins the event uses are turned on if needed, and an event made with a newer version of _Sharly Chess_ cannot be imported until you update.

{: .tip }
> :point_right: To start a new edition of an event on the same computer, [**Duplicate**](#duplicating-an-event) it rather than exporting and importing it: the duplicate can keep the players, and shift all the dates to the new start date.

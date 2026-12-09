---
layout: page
title: Importing and exporting players
permalink: /importing-players/
page_id: importing-players
parent: Managing Players
grand_parent: Running an Event
nav_order: 10
---

# Importing and exporting players

The **Import** button of the **Players** tab adds the players of a CSV file to a tournament in one go. There are two very different ways to import a file, and choosing the right one matters:

| | [A file of players](#importing-a-file-of-players) | [A file of identifiers](#importing-players-by-identifier) |
|---|---|---|
| **What the file holds** | The players' details: name, first name, date of birth, club, ratings… | Only the players' _FIDE_ or national identifiers. |
| **Where the data comes from** | From the file, taken as it is. | From a [data source]({% link docs/player-databases/index.en.md %}): the _FIDE_ database or a national database. |
| **Players it can import** | Any player. | Only the players found in the data source. |
| **Use it for** | A registration list from a form, a spreadsheet or another program. | A list of identifiers, when all the players are in the database. |

This page covers the players only: importing a whole tournament (TRF or _Papi_ file) is done from the **Tournaments** tab, and importing a whole event from the home page.

---

## The Import window {#the-import-window}

On the **Players** tab, click **Import**.

![The Players import window](/assets/images/players-import/import-window.en.webp){: .window}

- **Tournament**: the tournament the players are added to. It is not asked when the event has a single tournament, nor in a team event, where the file gives the team of each player.
- **CSV file**: the file to import. Only CSV files can be imported: save a spreadsheet as CSV first. The separator (comma, semicolon…) and the encoding are recognised automatically.
- **Fetch from a data source**: to import [by identifier](#importing-players-by-identifier).
- **Delete the existing players**: deletes the players of the tournament before the import, to import a corrected file again. It cannot be used once the tournament has started.
- **Columns**: how many columns are **required**, **optional** and **informative**. Hover over the <i class="bi-info-circle-fill"></i> icons to see their names; they change when you fetch from a data source.

**Import** reads the file and shows a preview before anything is added.

### The preview {#the-preview}

![The preview of an import](/assets/images/players-import/import-preview.en.webp)

Each row of the file is a line of the table:

- the rows that can be imported are ticked: untick those you do not want;
- the rows with an error are marked <i class="bi-exclamation-triangle-fill" style="color: #dc3545;"></i> and cannot be imported. The wrong value is outlined in red: hover over it to read the error;
- **Valid rows** and **Invalid rows** show or hide each kind of row, to review the errors alone; when the tournament already has players, **Existing players** shows or hides the rows of the players already in it.

A row is refused, among other reasons, when the player is **already in the tournament**, or appears twice in the file: two players are the same when they have the same _FIDE_ ID, the same national ID, or the same name, first name and date of birth. The import never updates players already in the tournament: use the [**Update** menu](#checking-the-players-against-a-data-source) for that.

The columns the import does not know are ignored, and counted above the table. Fix the file and import it again, or click **Import** to add the rows that are ticked.

---

## Importing a file of players {#importing-a-file-of-players}

With **Fetch from a data source** turned off, the data of each row is taken as it is in the file.

The first line of the file must hold the names of the columns, exactly as below: in lower case, in English, whatever the language of _Sharly Chess_. Only `last_name` is required.

| Column | Contents |
|---|---|
| `last_name` | The last name. **Required.** |
| `first_name` | The first name. |
| `title` | GM, IM, FM or CM, or a women's title (WGM, WIM, WFM, WCM). |
| `women_title` | WGM, WIM, WFM or WCM. |
| `date_of_birth` | The date of birth, in the **date format** chosen in the [settings]({% link docs/getting-started/accessing-ui.en.md %}) (YYYY-MM-DD by default). |
| `year_of_birth` | The year of birth, when the date is not known. |
| `gender` | M, or W (or F) for women. |
| `federation` | The three-letter _FIDE_ code of the federation (FRA, NED, ENG…). When the column is there, every row needs one. |
| `club` | The club. |
| `fide_id` | The _FIDE_ ID. |
| `national_id` | The national identifier (the licence number in France). |
| `mail`, `phone` | The player's email address and phone number. |
| `owed`, `paid` | The entry fee owed and paid. |
| `check_in` | 1 for a player who is present (see [Check-in Process]({% link docs/running-an-event/check-in-process.en.md %})). |
| `comment` | A comment. |
| `standard_f`, `standard_n`, `standard_e` | The standard rating: _FIDE_ (`f`), national (`n`) or estimated (`e`). |
| `rapid_f`, `rapid_n`, `rapid_e`, `blitz_f`, `blitz_n`, `blitz_e` | The rapid and blitz ratings, in the same way. |
| `rating`, `rating_type` | A single rating, for the time control of the tournament, and its type: F (_FIDE_), N (national) or E (estimated). Always give `rating_type` with `rating`. |
| `team` | _Team events only._ The name of the player's team, created if it does not exist yet. |

[Plugins]({% link docs/plugins/index.en.md %}) add their own columns, such as `ffe_licence` and `ffe_league` with the [FFE plugin]({% link docs/plugins/france/ffe.en.md %}). The exact list is in the tooltips of the **Columns** line.

{: .tip }
> :point_right: The easiest way to get a file in the right format is to [export](#exporting-players) the players of an event as CSV: its first line holds the names of all the columns, and the file can be imported again.

### Then check the players against a data source {#checking-the-players-against-a-data-source}

A file of players is only as good as the data typed into it: names spelt differently, out-of-date clubs, missing titles. Once the file is imported, the recommended procedure is to **check the players against a data source**, from the **Update** menu of the **Players** tab:

![The Update menu of the Players tab](/assets/images/players-import/update-menu.en.webp){: .window}

- **Player data from:** a data source compares the players with that source, **using their identifiers**: the _FIDE_ database by `fide_id`, a national database by `national_id`. It corrects the name, the title, the gender, the federation, the club… of the players it finds.
- **Player ratings** checks their ratings against the lists (see [Ratings]({% link docs/running-an-event/ratings.en.md %}#checking-the-ratings-against-the-lists)).

The differences found are listed for you to accept or reject before anything is changed (see [Updating Players from the Latest Databases]({% link docs/running-an-event/managing-players.en.md %}#updating-players-from-the-latest-databases)). This works only for the players whose identifier is in the file: include the `fide_id` or `national_id` column whenever you can.

---

## Importing players by identifier {#importing-players-by-identifier}

When **Fetch from a data source** is turned on, choose the **Data source**: the **FIDE database**, or a national database installed with the [data sources]({% link docs/player-databases/index.en.md %}). The file then only needs **the identifier of each player**:

- `fide_id` for the _FIDE_ database;
- `national_id` for a national database (the licence number for the _FFE_).

Each player is looked up in the data source, and their name, date of birth, gender, federation, title, club and ratings are taken from it.

![The Import window, fetching from the FIDE database](/assets/images/players-import/import-window-by-id.en.webp){: .window}

{: .warning }
> :warning: Only the players **found in the data source** can be imported this way: a row whose identifier is not in the database is refused with **Value not found in the data source.** Check that the database is installed and up to date, and import the other players with a [file of players](#importing-a-file-of-players).

The preview shows, for each row, the **Imported player** found in the data source:

![The preview of an import by identifier](/assets/images/players-import/import-preview-by-id.en.webp)

The columns the data source provides, such as the name, are **informative**: they are not imported, but compared with the data source, and outlined in orange when they differ, which helps to spot a wrong identifier. The other columns, such as `mail`, `phone`, `owed`, `paid`, `check_in` and `comment`, or `team` in a team event, are imported from the file as usual.

---

## Exporting players {#exporting-players}

**Actions** › **Export**, on the **Players** tab, downloads the players shown in the table, across all the tournaments: filter or search the table first to export only some of them.

| Format | Contents |
|---|---|
| **CSV format**, **ODS format**, **XLSX format** | All the columns of the [file of players](#importing-a-file-of-players), with the tournament of each player. The CSV file can be imported again. |
| **Contact (vCards)** | The name, club, phone and email of each player, to add them to an address book. Players without a phone or an email are left out. |

{: .note }
> :information_source: An exported CSV file is imported again with the dates read in the current date format, and the `tournament` column is ignored: the players go into the tournament chosen in the Import window.

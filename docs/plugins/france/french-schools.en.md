---
layout: page
title: French Schools
parent: For France
permalink: /plugins/france/french-schools
page_id: french-schools-plugin
nav_order: 500
---

# The _French Schools_ Plugin

{: .note }
> :information_source: **Dependency:** _FFE_

The **French Schools** plugin is designed to assist arbiters and organisers running tournaments for the **French Schools Championships**.

When enabled for an event, it:

* Adds a new local database type containing all schools and colleges in France (downloadable from _Data sources_)
* Adds a **School** field for each player
* Replaces the _Federation_, _League_, and _Club_ columns with the player's school in both screen and documents
* Adds a **School** column to the _Players_ tab in the admin interface
* Provides a **“Split by school”** option when generating documents
* Provides a **prize criterion** by school
* Provides **Schools by rank** document to list the school teams by rank
* Sets the school of the players as the [affiliation of their team]({% link docs/team-tournaments/index.en.md %}#affiliations), with **Set affiliations** › **School** on the _Teams_ tab
* Exports the school as the club when generating Papi files
* Creates the schools when importing from ChessEvent and Papi
* Includes the school in data sheet exports

## Usage {#usage}

To make full use of this plugin, first download the **schools database** to your local machine via the **_Data sources_** section in the sidebar.

Once the database is installed, you can search for and assign schools by name using the **School** field in the player form.

## Importing the schools from a file {#importing-the-schools-from-a-file}

In a [file of players]({% link docs/running-an-event/importing-players.en.md %}), the `fra_school_code` column gives the school of each player by its **UAI code**, the national identifier of French schools, such as `0351234A` (seven digits and a letter). The school is looked up in the schools database, which must be installed: a code it does not hold is refused with _UAI code not found in the database_.

## The French School Championship rule set {#the-french-school-championship-rule-set}

The plugin adds the **French School Championship** rule set for the team phases of the _FFE_ school championship (J03). Choose it on a team tournament, then the **phase** and the **category**:

| | |
|---|---|
| **Phase** | **Departmental phase**, **Academic phase** or **National final**. The national final has the number of rounds the regulations fix, which cannot be changed; the other phases are left free, as their format depends on the number of teams. |
| **Category** | Primary schools and middle schools field **8 boards**, from a roster of 8 to 10 pupils with at least 2 girls and 2 boys; high schools field **4 boards**, from a roster of 4 or 5 with at least 1 girl and 1 boy. |

The rule set also sets the game points of an exempt team (5–0 on 8 boards, 3–0 on 4), and the rating counted for the pupils without one when the teams are numbered: 799 for primary schools, 999 for middle schools, 1199 for high schools. Its tie-breaks start with the match points, then **Wins by board order**.

The penalties the arbiter decides, such as a missing team shirt, are entered as [bonus and penalty points]({% link docs/running-an-event/bonus-and-penalty-points.en.md %}) of the round.

### Wins by board order {#wins-by-board-order}

A team tie-break of the championship (art. 5.3.3): it compares the number of games won on board 1, then, if still level, on board 2, then board 3, and so on down the boards.

## Ranking by school {#ranking-by-school}

The **Ranking by school** document ranks the schools of an individual tournament by the results of their pupils. Its options:

- the **category**: **Primary and middle schools**, or **High schools**;
- **Max. teams per school**: how many teams of the same school can be ranked;
- **Include incomplete teams**: also ranks the teams short of pupils, with the **Missing girls** and **Missing boys**. A team is complete with 8 pupils including 2 boys and 2 girls, or 4 pupils including 1 boy and 1 girl for high schools.

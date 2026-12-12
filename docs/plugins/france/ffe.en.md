---
layout: page
title: FFE
parent: For France
permalink: /plugins/france/ffe
page_id: ffe-plugin
nav_order: 400
---

# The _FFE_ Plugin

The _FFE_ plugin provides functionality that's useful for running tournaments associated with the **French Chess Federation** (the _**F**édération **F**rançaise des **É**checs_).

{: .note }
> :information_source: The _FFE_ plugin is automatically activated for tournaments of federation "FRA".

Enabling the plugin adds a number of a features to _Sharly Chess_:

- The ability to define the tournament's _FFE_ certification number and password.
- Uploading of the tournament results to the _FFE_ site, on demand or automatically.
- Three tournament importers, in **Import a tournament** on the **Tournaments** tab: **Papi file**, **JSON file (papi-converter format)** and **Online FFE tournament** (a tournament published on the _FFE_ website, from its certification number), and the export to _Papi_.
- Player search from the online database provided by the _FFE_.
- Downloading and local search of the player database provided by the _FFE_.
- Extra player information including the player's _FFE_ number and license status, and their league.
- _FFE_ rating rules: _FIDE_ ratings first, default sequences and estimates for unrated players (see [Ratings](#ratings)).
- Age categories are updated on 1 September (instead of 1 January). Calculation is still based on the player’s age as of 1 January of the current year.
- Easy access to actions on the _FFE_ website: submitting regulations, managing tournament visibility, and downloading fees.
- _FFE_ specific tie-breaks calculations for compatibility with _Papi_ and the tie-break calculations that are displayed on the _FFE_ site.
- The **"Niçois" accelerated system**, used in many French opens: the players are split by pairing number into three groups, A, B and C. Up to the third-to-last round, group A gets the most virtual points; group B starts with fewer, and gains more as it scores; group C starts with none and gains them as it scores. The exact values are listed in the rules of the [acceleration]({% link docs/running-an-event/accelerations.en.md %}) of the tournament.
- Extra prize criteria for leagues.
- Generating _FFE_ forms needed to manage French tournaments.
- Rule sets for the French **team** competitions, with their roster rules and the _Loubatière_ pairing sheet.

## Ratings {#ratings}

With the _FFE_ plugin, the tournaments look for the _FIDE_ ratings first, then the national ones, and the **Rating retrieval** is locked to the _FFE_ sequence of the cadence:

| **Standard** | _FIDE_ list: standard → _FFE_: _FIDE_ standard › national standard |
| **Rapid** | _FIDE_ list: rapid › standard → _FFE_: _FIDE_ rapid › _FIDE_ standard › national rapid |
| **Blitz** | _FIDE_ list: blitz › standard → _FFE_: _FIDE_ blitz › _FIDE_ standard › national blitz |

A player who holds none of these ratings is given the estimate the _FFE_ list gives them, shown with an "E" as on the federal site. The _FFE_ can give a player another estimate than the one of their category:

- the estimate their club asked for when taking out the licence, if the _FFE_ accepted it, which goes by steps of 50 (1449, 1499, 1549…);
- 1399 at a cadence where they lost a _FIDE_ rating, whatever their age.

Otherwise, and for a player the list does not hold yet, such as a player whose licence is not yet published, the estimate is the one prescribed by the _FFE_ for the player's age category:

| **Standard** | 1399 (adults), 1299 (juniors) |
| **Rapid and blitz** | 1199, 999 up to U14, 799 up to U10 |

These estimates follow the player's category: they change when the category does. The list may still give a player the estimate of a younger category after they have moved up, such as 799 in rapid to a U12: _Sharly Chess_ then uses the estimate of their current category instead. A value typed by the arbiter takes precedence over all of them.

The **Unrated players** fields of the event and the tournaments are disabled; their tooltip recalls these rules. The [rating check]({% link docs/running-an-event/ratings.en.md %}#checking-the-ratings-against-the-lists) proposes the estimate of the list to the players who do not have it yet. See [Ratings]({% link docs/running-an-event/ratings.en.md %}) for how the ratings are shown.

## Team competitions {#team-competitions}

For [team events]({% link docs/team-tournaments/index.en.md %}), the _FFE_ plugin adds rule sets for the official French team competitions. Selecting one on a team tournament applies its roster rules and scoring:

- **Jean-Claude Loubatière Cup** — a 4-board team cup. Roster capped at 5 players, each rated **≤ 1800 Elo** (flagged as a warning), with a mixed Swiss / [Molter]({% link docs/team-tournaments/molter-tables.en.md %}) / round-robin schedule. A game lost by forfeit costs −1 game point, although a match score never goes below zero.
- **FFE Women championship (N1F / N2F)** — the same 4-board format and 5-player roster, but with no Elo cap; instead the roster must consist of women players only (a warning if not).
- **Mixed Cup** (_Coupe de la Parité_) — each match fields **2 men and 2 women**; the roster holds up to 6 players (max 3 of each), with the team's Elo capped at 8000.

The league of the players can also be set as the [affiliation of their team]({% link docs/team-tournaments/index.en.md %}#affiliations), with **Set affiliations** › **League** on the **Teams** tab. The rule sets also take game points away for forfeited boards: see [Points set by the rule set]({% link docs/running-an-event/bonus-and-penalty-points.en.md %}#points-set-by-the-rule-set).

### Loubatière pairing sheet {#loubatière-pairing-sheet}

When a team tournament uses the **Jean-Claude Loubatière Cup** rule set, the plugin adds the **Loubatière pairing sheet** document — one page per team, laid out as the FFE's _fiche d'appariement_ for the arbiter to fill in.

### Sending team competitions to the _FFE_ website {#sending-team-competitions-to-the-ffe-website}

Team tournaments are not sent to the _FFE_ website as a _Papi_ file, but through the site's **team module**: _Sharly Chess_ logs in with the group account, registers the tournament's teams, and fills in one **match report** per match and round with the players' licence numbers, the results and the adjusted scores. Reports that no longer match a pairing are removed, the standings are recomputed on the site and each team's place is set to its _Sharly Chess_ rank. The reports are saved as visible.

To set it up, open the tournament's properties and fill in the _FFE_ section:

| **Account** / **Password** | The account of the group director on the _FFE_ website (administration of team competitions). The password turns green once the site has accepted the credentials. |
| **Competition** | The competition, as listed by the _FFE_ website. When the tournament uses one of the rule sets above, the competition is set by the rule set and cannot be changed. |
| **Division** / **Group** | The division and group of the competition, as listed by the _FFE_ website. For the rule sets above, the division matching the tournament's phase is pre-selected. |

The lists are fetched from the _FFE_ website once the credentials are accepted.

Team competitions are uploaded **only when you ask**, from the **Data transfer** menu: unlike individual tournaments, they are never uploaded automatically, since an upload rewrites the whole group on the site, deleting the match reports and the teams the tournament does not have. The other actions on the _FFE_ website (regulations, visibility, fees) do not apply to team tournaments. Once configured, the tournament card links to the group's page on the _FFE_ website.

Before uploading, _Sharly Chess_ reads the group on the _FFE_ website, and asks for a confirmation when the upload would empty it (the tournament has no match to send while the group holds filled-in match reports, or no team while the group lists some), or when a group not uploaded to from this tournament yet looks like another competition (fewer than half of its teams have the name of a team of the tournament). The confirmation window names the competition, the division and the group, says what will be deleted, and uploads only once the name of the group has been typed.

Every player must have an _FFE_ licence number and every team must have players: otherwise the tournament is shown as **Incompatible**, and its tooltip explains why.

{: .note }
> :information_source: On [Molter]({% link docs/team-tournaments/molter-tables.en.md %}) rounds, the site expects one report per pair of teams: _Sharly Chess_ splits each round accordingly, spreads a team's forfeit penalty over its reports so that none goes below zero, and posts no match points, as the cup ranks Molter phases on game points only.

### Exporting team tournaments to _Papi_ {#exporting-team-tournaments-to-papi}

Team tournaments can also be exported to a _Papi_ file. As the _Papi_ format has no team play, the file describes an **individual Swiss tournament**, where each board is a game of its own and the players are ranked on their game points. The teams, the match points and the bonus / penalty points are left out, and a roster player who was not fielded in a round gets a zero-point bye.

## Tournaments over 30 days {#tournaments-over-30-days}

This section covers the _FFE_ side of [tournaments over 30 days]({% link docs/running-an-event/rating-periods.en.md %}), split into periods for _FIDE_.

The export menu of the tournament also lists a **Papi** file per period, below the whole-tournament entry. As with the TRF, a period's file is the tournament's own file with only that period's games filled in.

The _FFE_ gives **each tranche its own homologation number**, obtained in advance like any other tournament.

- The **first** tranche uses the tournament's own certification number and password, entered as usual in the tournament form. This is also where the complete results are published for the players.
- **Each following period** has its own certification number and password, on its card in the Schedule section.

Uploading the tournament sends it entire under the first registration, then sends the tranche being played under its own. On the data transfer window each tranche reports its own state — never sent, uploading, sent and when, or its own failure. A tranche already submitted can be sent again on its own, from **Upload period N** in the tournament's _FFE_ menu, which is what a correction to a rated tranche needs.

Only the tournament is made visible on the _FFE_ website; the tranches are registrations for rating, not pages for the players.

One thing to plan for: the _FFE_ closes a registration once its tranche has been sent to _FIDE_. Ask the federation to reopen the first one, so that the complete results of the tournament can go on being published there.

## Tournament Display on the _FFE_ Website {#tournament-display-on-the-ffe-website}

Tournament displays in Sharly Chess and on the _FFE_ website may differ:
- _Sharly Chess_ saves board numbers during round pairing and subsequent manual pairings, while the _FFE_ website calculates board numbers each time the tournament is displayed; therefore, the board numbers and order may differ.
- _Sharly Chess_ uses player pairing numbers to create acceleration groups, while the _FFE_ website uses Elo rating thresholds; therefore, the board numbers, order, and the players' virtual points displayed may differ.
- _Sharly Chess_ allows the use of all tiebreaks authorized by _FIDE_ (in addition to those of the _FFE_), but some of these tiebreaks cannot be displayed on the _FFE_ website.

In all cases, the ranking displayed by _Sharly Chess_ and on the _FFE_ website are exactly the same.

## Frequently Asked Questions {#frequently-asked-questions}

{% details Why do the player rankings not match between the online and the local _FFE_ databases? %}

  There is indeed a difference between the ratings (_FIDE_ and national) recorded in the two federal databases (see below).

  {: .text-center}
  ![Ranking differences between the online and local _FFE_ databases](/assets/faq/faq-ffe-rankings.en.jpg)

  This problem has existed for several years (it has been reported to the _FFE_ several times but has never been fixed). Unlike _Papi_, _Sharly Chess_ displays the observed differences before applying them, which is why arbiters are only now discovering this problem.

  In practice, **it is advisable to refer to the online _FFE_ database and only use the local _FFE_ database as a backup** (when the _FFE_ database is not available or there is no internet connection). Search the online _FFE_ database, and switch on **Try before the installed copy** on its row in the [data sources]({% link docs/player-databases/index.en.md %}): players added from the _FIDE_ list and the ratings checks then read the online database too, the installed copy standing in when there is no connection.
{% enddetails %}

{% details How do we upload results to the _FFE_ website? %}

  Once the plugin is activated, results are uploaded from the **Data transfer** menu (left panel), under **FFE**:

  {: .text-center}
  ![The FFE entry of the Data transfer menu](/assets/faq/faq-ffe-upload-1.en.jpg)

  {: .text-center}
  ![Uploading tournaments to the _FFE_ website](/assets/faq/faq-ffe-upload-2.en.jpg)

  Automatic upload is switched on or off for each tournament whose _FFE_ credentials have been entered, with the switch at the start of its row; the switch in the header of the table sets it for all of them at once. The results of these tournaments are then uploaded at regular intervals, without this window having to be opened.

  The card of the tournament shows whether automatic upload is on:

  {: .text-center}
  ![Automatic upload enabled](/assets/faq/faq-ffe-upload-4.en.jpg)

{% enddetails %}

<script>
  if (location.hash) {
    document.querySelector(location.hash)?.setAttribute("open", "");
  }
</script>

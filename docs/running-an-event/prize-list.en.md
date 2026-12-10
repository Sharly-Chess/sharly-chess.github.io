---
layout: page
title: Prizes
permalink: /prize-list/
page_id: prize-list
parent: Rules and rankings
nav_order: 600
---

# Prizes

The **Prizes** tab holds the prize fund of each tournament, and works out who wins what from the standings, at any time of the tournament: before the last round, to see who is in the running, and after it, to hand out the prizes. Prizes are for individual events: team events have none.

Setting up the prizes of a tournament takes four steps:

1. [The prize brackets](#prize-brackets): a player wins at most one prize in each bracket. Most tournaments need only one.
2. [The categories](#prize-categories) of each bracket: the main category, open to everybody, and the categories kept for some players, such as the under-12s or the players rated below 1600.
3. [The criteria](#criteria) of each category: who can win its prizes.
4. [The prizes](#prizes-and-their-values) of each category, place by place.

Then [check who wins what](#who-wins-what).

---

## The Prizes tab {#the-prizes-tab}

![The Prizes tab, the main category open](/assets/images/prizes/prizes-tab.en.webp)

The selector at the top right chooses the tournament. Each line is a category of the current bracket, with:

- its **Criteria**, and the number of **Players** who meet them;
- its number of **Prizes**, and their **Total value**;
- its **Status**: <i class="bi-check-circle-fill" style="color: #198754;"></i> when it is ready;
- its **Actions**: the players of the category and their prizes, edit, copy, delete.

The arrow at the start of a line opens it, to show its prizes and how they are shared. The main category is marked <i class="bi-star-fill" style="color: #ffc107;"></i>. The other categories can be reordered by dragging them by their handle: the order decides between two prizes of the same value (see [below](#how-the-prizes-are-assigned)).

**Details** shows the details of every line, and the buttons next to it switch between the list and cards. The total of the bracket is given under the list.

<i class="bi-gear"></i> **Prize settings** sets the **Prize currency**, the currency in which the monetary prizes are shown. It is that of the federation of the event by default.

---

## Prize brackets {#prize-brackets}

A player can win **only one prize per bracket**, but can win a prize in each bracket. Use a single bracket for the usual rule, "prizes are not cumulative"; add a second bracket for prizes that can be won on top of the others, such as a trophy for the best player of the host club (a **Club** criterion), or a prize for the best game, given to the player you choose (a **Players** criterion).

**Manage the prize brackets** lists the brackets of the tournament.

![The Prize Brackets window](/assets/images/prizes/brackets-window.en.webp){: .window}

- **Add** creates a bracket.
- Each bracket can be renamed, **duplicated**, **copied to other tournaments…** with all its categories and prizes, or deleted.

---

## Prize categories {#prize-categories}

**Create a category** creates a category in the current bracket.

![The Create prize category window](/assets/images/prizes/category-window.en.webp){: .window}

- **Name**: as it is printed on the prize list, such as `U12` or `Best woman`.
- **Define as main category**: the main category is open to all the players: it has no criteria. A bracket has at most one, and choosing another one replaces it.
- **Share the prizes**: only for the main category (see [Shared prizes](#shared-prizes)).
- **Ranking basis**: how the players of the category are ranked before the prizes are assigned: **By final standing**, **By average performance**, or **By best single-round performance**, for a prize of the best performance.
- **Simple criteria**: the most common criteria, a **Rating** range, an **Age** range and a **Gender**, given at once. The others are added afterwards (see [Criteria](#criteria)).

The button menu of **Create a category** also offers two generators, which create several categories at once, each with its criterion and default prizes, to fine-tune afterwards:

- **Generate age categories**: one category for each age category you tick, with its **Number of prize places**.
- **Generate rating categories**: categories by rating band, between a **Minimum rating** and a **Maximum rating** (those of the tournament are proposed). The bands are cut **By number of groups (balanced player counts)**, so that each band holds about as many players, or **By rating step**, every 200 points for instance. **Default prizes** gives the prizes of each category.

![The Generate rating categories window](/assets/images/prizes/generate-rating-window.en.webp){: .window}

The copy button of a category copies it, with its criteria and prizes, in the same bracket; its menu **Copy the category** to another bracket.

---

## Criteria {#criteria}

The criteria of a category say who can win its prizes: a player must meet **all** of them. Click the criteria of a category, in the **Criteria** column, to list them.

![The criteria of a category](/assets/images/prizes/criteria-window.en.webp){: .window}

**Add** creates a criterion:

![The Create criterion window](/assets/images/prizes/criterion-window.en.webp){: .window}

| Type | The players who meet it |
|---|---|
| **Age** | Those of the chosen age categories, such as U12. Below or above a category, such as U12 or younger. |
| **Gender** | The women, or the men. |
| **Rating** | Those whose rating is between a minimum and a maximum. The rating range of the tournament is given as a guide. |
| **Rating type** | Those whose rating is _FIDE_ (F), national (N) or estimated (E): to keep a prize for the unrated players, for instance (see [Ratings]({% link docs/running-an-event/ratings.en.md %}#reading-a-rating)). |
| **Club**, **Federation** | Those of the chosen clubs or federations. |
| **Comment** | Those whose comment is one of the chosen ones: give the same comment to some players to make up a category of your own. |
| **Players** | The players you pick one by one. |

[Plugins]({% link docs/plugins/index.en.md %}) can add criteria, such as the **League** with the [FFE plugin]({% link docs/plugins/france/ffe.en.md %}).

---

## Prizes and their values {#prizes-and-their-values}

Click the number of prizes of a category, in the **Prizes** column, to list them, place by place. **Add** creates prizes:

![The Create prize window](/assets/images/prizes/prize-window.en.webp){: .window}

- **Type**:
  - **Monetary**: an amount of money, such as 100.
  - **Non-monetary**: a prize given as a text, such as `Trophy` or `Chess book`, with a **Value**.
  - **Hybrid**: an amount of money and a **Complementary prize**, such as `100 € + Trophy`, with the **Complementary value** of the trophy.
- **Values**: one prize is created for each value of the list, separated by spaces: `1000 500 300` creates the first three prizes at once.

Every prize has a value, even a trophy: the value tells which prize is the best, when a player could win several in the same bracket.

{: .tip }
> :point_right: A monetary prize does not come before a non-monetary one: a player wins a trophy valued at 60 rather than a prize of 50 €, if both are in the same bracket. Give the trophies the value you want them to have.

---

## Shared prizes {#shared-prizes}

In the main category, players who finish on the same points can share the prizes of their places, instead of having them handed out by the tie-breaks. Turn **Share the prizes** on, and choose the **Prize sharing**:

![The main category, its prizes shared with the Hort system](/assets/images/prizes/sharing-window.en.webp){: .window}

| Prize sharing | Each player of the tie receives |
|---|---|
| **None** | The prize of their place, the tie-breaks deciding. |
| **Average** | The same amount: the prizes of their places, added up and divided between them. |
| **Hort system** | Half the prize of their place, plus half of an equal share: the stronger tie-breaks keep a little advantage. |

**Sharing threshold** is the smallest share worth giving: when a share would be smaller, the last players of the tie (by tie-breaks) receive nothing, so that the others reach it. A warning says so.

Prizes can be shared only when they are all monetary.

---

## Who wins what {#who-wins-what}

The <i class="bi-people"></i> button of a category lists its players in the order of the category, with the prize each of them wins:

![The players of the main category, with their prizes](/assets/images/prizes/winners-window.en.webp)

- The players in green win a prize of this category.
- A player who wins a prize of another category of the bracket is shown with that prize and its category, such as `€70 (1st Vet Sen+)`.
- The ranking used is the current one: the window says after which round.

The prizes are also printed with the [documents]({% link docs/documents/index.en.md %}): **Prize list** (the prizes of each category), **Prize assignment** (who wins what) and **Prize receipts** (a receipt for each monetary prize, to be signed by the winners).

### How the prizes are assigned {#how-the-prizes-are-assigned}

In each bracket, the prizes of the main category are handed out first, by the standings. Then the prizes of the other categories are handed out from the most valuable to the least valuable: each goes to the best-ranked player of its category who has not won a more valuable prize yet. A player who trades a prize of the main category for a more valuable one leaves the main category, and its prizes move up to the next players. When two prizes have the same value, the prize of the category higher in the list goes first.

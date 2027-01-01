---
layout: page
title: Place Cards and Certificates
parent: Documents
permalink: /place-cards/
page_id: place-cards
nav_order: 352
---

# Place Cards and Certificates Customization Guide

_Sharly Chess_ allows you to generate standard **place cards** that help organize and enhance your tournament setup:

- **Player cards** add a touch of class to your event and make it easier for players to complete their scoresheets.
- **Board cards** display the board numbers, helping players quickly find their assigned tables.
- **Pairing cards** combine both board numbers and player information, providing full visibility for each round.
- **Team cards** show the team names and captains in team events.

It also prints **appreciation certificates** for the players of a prize category.

This page explains how to create and customize your own templates.

---

## The place card editor {#the-place-card-editor}

Place card templates are managed from the <i class="bi-person-vcard"></i> button next to the template selector, in the place cards section of the [Documents]({% link docs/documents/index.en.md %}) dialog, or from the **Templates and certificates** link of the sidebar, shown to those who can change the settings of the application. Templates are shared by all events.

The **template library** lists the **built-in templates**, which cannot be edited, and your **custom templates**. From there you can:

- create a **new template** (choose a name and a type: player, board, pairing or team cards, or appreciation certificates);
- **duplicate** any template — the usual way to start from a built-in design;
- **import** a template shared by someone else (a `.zip` file) or **export** yours;
- **delete** a custom template;
- **open the editor** on a custom template.

The **editor** shows the card at its real proportions, with **example data** in place of the placeholders so you can preview the result (and switch between several sample players). You can:

- add **text** items and **images** (uploaded from the editor), then drag them into place and drag their edges to set their width;
- set the **card properties**: name, unit (mm or inches), width, height, padding, and whether the card is **two-sided** (foldable);
- set each item's properties in the side panel: the text and its **fields** (with an optional prefix and suffix shown only when the field has a value), the font, size, style (bold, italic, underline, strikethrough, all caps), alignment, colours, opacity, borders, anchor position and stacking order;
- **undo** and **redo**, zoom, and show or hide the item outlines.

Changes are saved to the template as you go: the next generation of place cards uses them.

{: .note }
> :information_source: Content that uses advanced Jinja expressions is shown as-is in the editor and cannot be edited with the block editor.

---

## Appreciation certificates {#appreciation-certificates}

**Appreciation certificates** print one certificate per player of a prize category. In the Documents dialog, choose **Appreciation Certificates** as the type, then the tournament and a **Prize category** of one of its prize groups:

- by default, every player who matches the criteria of the category gets a certificate, in the order of the category's ranking, whether or not they won a prize;
- tick **Prize winners only** to print them for the prize winners only, in the order of the prizes; **All categories** of a prize group can then be printed at once;
- the certificates can also be restricted to chosen players.

Besides the player fields, certificate templates offer the fields of the **Prize category**: the prize group, the category name, the rank in the category (tied players share the rank of the first of them), the number of players in the category, the performance (for the categories ranked by performance), and the place and name of the prize won. The prize fields are left empty for a player who won no prize in the category.

A standard certificate template is provided; duplicate it to make your own. Team events have no prizes, so certificates are not offered for them.

## Foldable cards {#foldable-cards}

To print the same content on both halves of the card, so that it can be folded in two, tick **Foldable (mirrored top)** in the Documents dialog.

For different content on each side, make the template **Two-sided (foldable)** in the editor: the editor then shows both faces, and an item dragged onto the other face moves there.

## Exporting place cards {#exporting-place-cards}

If you want to share your generated place cards (for example, with someone printing them), simply save the produced **HTML file**.
All resources — including images and fonts — are embedded within a single, self-contained file.

## Place Cards Library {#place-cards-library}

The library below includes standard _Sharly Chess_ place cards and a few examples. Feel free to contribute by sending us your best cards!

{% include_relative place-cards-library-en.md %}

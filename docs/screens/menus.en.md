---
layout: page
title: Menus
parent: Display
permalink: /menus/
page_id: menus
nav_order: 500
---

# Menus

A **menu** lets people move between screens themselves: a navigation bar at the top of the page lists its screens, and tapping one shows it. Menus suit the devices that people use with their hands — the tablets for result entry and check-in, or the spectators' phones.

{% figure [caption: "The 'Pairings by Board' screen in a menu of 4 entries"] %}
![The 'Pairings by Board' screen in a menu of 4 entries](/assets/images/menus-3.en.jpg)
{% endfigure %}

---

## Creating a menu {#creating-a-menu}

The [setup assistant]({% link docs/screens/setup-assistant.en.md %}) creates a menu for you when people need one: to pick their tournament on a result entry or check-in tablet, or to pick the page of a screen over several pages. Such a menu is named after what it is for, such as _Result entry_.

To create one yourself, click **Create a menu** on the **Display → Menus** tab, or on the **Guide** tab. A menu has:

- a **name**, _Menu_ to start with, then _Menu (2)_ and so on. If you clear it, the name is derived from what the menu holds;
- the [channels]({% link docs/screens/display-controllers.en.md %}) it is **designed for**, which offer it first when choosing what they show;
- a setting for its **paged screen submenus**: whether each [screen over several pages]({% link docs/screens/screens.en.md %}#paged-screens) appears as a single entry opening a dropdown of its pages, or has its pages listed directly in the bar. Left on **Automatic**, these screens appear as dropdowns when the menu holds more than one of them, and are expanded otherwise.

---

## Choosing what a menu holds {#choosing-what-a-menu-holds}

Click the menu's **Content** button. It can hold two kinds of entries:

- **Screen types** — every screen of a type at once, shown as _"All … screens"_. Screens of that type created later are added automatically;
- **Screens** — chosen one by one in a single list holding the screens on one page and over several pages, grouped by screen type. Each screen carries a badge for the channels it is designed for and, if it has several pages, its number of pages.

Drag the entries to set their order in the navigation bar. What the menu already holds is greyed out in the lists.

A screen can belong to **several menus** — the pairings can appear both in the players' menu and in the spectators' menu, for example.

The label of each entry is the **menu label** of the screen; if it is empty, a label is derived automatically.

---

## Showing a menu {#showing-a-menu}

A menu has its own address, which opens it on its first entry. Open it with its <i class="bi-eye"></i> **view** button, on this computer or on a device on the network, or send it to a [channel]({% link docs/screens/display-controllers.en.md %}) with its <i class="bi-box-arrow-in-right"></i> button, so that every device following the channel shows the menu — the usual setup for the tablets of the playing hall.

The navigation bar only appears on screens opened through a menu: a screen opened directly shows only itself.

{: .note }
> :information_source: Visitors without a staff account only see the **public** screens of a menu; the private ones are left out.


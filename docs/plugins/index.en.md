---
layout: page
title: Plugins
permalink: /plugins
page_id: plugins
nav_order: 500
---

# Plugins

The core of _Sharly Chess_ runs a _FIDE_ tournament from start to finish. Plugins add what only some events need: the connections to a federation or to an online platform, extra screens, extra pairing rules… Install only those you use, and each event shows only the plugins it turns on.

## The plugins {#the-plugins}

| Plugin | What it adds | Requirements |
|---|---|---|
| [Sharly-Chess.com]({% link docs/events/index.en.md %}) | The online platform of _Sharly Chess_: online registration and check-in, pairings and standings published live. | Individual events |
| [Chess-Results.com]({% link docs/plugins/chess-results.en.md %}) | The tournaments uploaded to _Chess-Results.com_, on demand or automatically. | |
| [Custom upload]({% link docs/plugins/custom-upload.en.md %}) | The documents of the event uploaded to your own website, by FTP, FTPS or SFTP. | |
| [Chess960]({% link docs/plugins/chess960.en.md %}) | A screen showing the Chess960 start position of the round, and a document listing the 960 positions. | |
| [Handicap games]({% link docs/plugins/handicap-games.en.md %}) | Thinking times that depend on the rating difference between the two players. | Individual events |
| [Fédération Française des Échecs]({% link docs/plugins/france/ffe.en.md %}) | Everything specific to the French federation: its player database, the Papi format, the upload of results, its tie-breaks and pairing variations, clubs and leagues. | France |
| [ChessEvent]({% link docs/plugins/france/chessevent.en.md %}) | The players registered on the _ChessEvent_ platform imported into a tournament. | France, individual events; needs the FFE plugin |
| [French School Competitions]({% link docs/plugins/france/french-schools.en.md %}) | The schools of the players, from the national database of the schools, as affiliations and to keep apart players of the same school. | France; needs the FFE plugin |

---

## Installing plugins {#installing-plugins}

Plugins are installed from the **Plugins** tab of the [application window]({% link docs/getting-started/accessing-ui.en.md %}#plugins).

![The Plugins tab, on the FFE plugin](/assets/images/plugins/plugins-tab.en.webp)

The list on the left shows every plugin, with <i class="bi-check-circle-fill" style="color: #198754;"></i> for those installed and the federation of the plugins meant for one. **Search a plugin** filters it. Click a plugin to see what it adds and:

- **Install** or **Uninstall** it.
- **Requirements**: the federation the event must have, or the type of event (individual or team) it works with.
- **Dependencies**: the other plugins it needs, installed together with it.
- **Enabled by default**: whether new events turn the plugin on. Existing events are not changed.
- **Used by**: the events that use it. Click it to list them.

A plugin cannot be uninstalled while an event uses it, or while another installed plugin needs it: the reason is shown on the **Uninstall** button. Turn it off in those events first, or uninstall the other plugin.

---

## Turning a plugin on in an event {#turning-a-plugin-on-in-an-event}

An installed plugin works in an event only once it is turned on there: open the event's **Configuration**, and tick it in the **Plugins** section. Only the plugins that suit the event are offered: a plugin for France, for instance, only in an event whose federation is FRA.

When you [import an event]({% link docs/running-an-event/importing-tournaments.en.md %}#importing-an-event) that uses a plugin, the plugin is turned on automatically.

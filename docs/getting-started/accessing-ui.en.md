---
layout: page
title: The application window
permalink: /accessing-ui/
page_id: accessing-ui
parent: Getting Started
nav_order: 60
---

# The application window

_Sharly Chess_ has two parts:

- **the application window**, which opens when you start _Sharly Chess_. It runs the web server, and holds the settings of the application as a whole: language, data folder, updates, plugins…
- **the web interface**, in your browser, where you run your events. It is a set of web pages served by the application, which is why you need a browser even on your own computer. Other devices of the [network]({% link docs/network/index.en.md %}) can open it too: the screens, the staff, the players entering their results.

{: .tip }
> :point_right: No knowledge of web development is needed: a web server is simply a program that sends web pages to the browsers that connect to it. No internet connection is needed either.

{: .warning }
> :warning: Closing the application window stops _Sharly Chess_: the web interface is no longer reachable, from your browser, the screens or the other devices. _Sharly Chess_ asks you to confirm before it stops.

---

## The first start {#the-first-start}

The first time _Sharly Chess_ starts, its window shows **Welcome to Sharly Chess!** and asks you to confirm four settings:

- **Language**: the language of the application and of the web interface.
- **Federation**: your federation. It must be chosen to start.
- **Date format**: YYYY-MM-DD, DD/MM/YYYY or MM/DD/YYYY, used to show the dates and to read them in the [imported files]({% link docs/running-an-event/importing-players.en.md %}).
- **Name format**: Last First, Last, First, First Last or First, Last.

Click **Start Sharly Chess**. These settings can be changed later in the [Settings](#settings) tab.

---

## The tabs of the window {#the-main-application-window}

### Home {#home}

While the application starts, a progress bar is shown. Then **Open application (browser)** opens the web interface in your default browser.

When a newer version is available, **Updates are available!** appears on top, with **Install** and **Changelog** (see [Updates]({% link docs/getting-started/installation.en.md %}#updates)).

**Need help?** leads to this documentation, to our Discord server, and to our email address.

### Networks {#networks}

The networks your computer is connected to, each with the address of _Sharly Chess_ on it and a QR code to open it from a phone or a tablet. **Refresh networks** looks again, after you connect to another network. See [Network]({% link docs/network/index.en.md %}).

### Plugins {#plugins}

The [plugins]({% link docs/plugins/index.en.md %}) of _Sharly Chess_, to install and uninstall them. It is the same page as **Plugins** in the web interface.

### Logs {#logs}

What the application does, as it does it. It is useful when you report a problem: **Access log files** opens the folder of the log files, to send them to us.

**Log settings** sets the **Minimum level** of the messages shown, and whether to show the level, the date and time, and the colours of each level. **Clear logs** empties the view.

### Settings {#settings}

**General**

| Setting | |
|---|---|
| **Language**, **Federation**, **Date format**, **Name format** | The settings of the [first start](#the-first-start). |
| **Capitalise last names** | Shows the last names in capitals, whatever their spelling in the event. |
| **Administration theme** | **Automatic** (follows your system), **Dark** or **Light**: the colours of the web interface of the arbiters. |
| **Browser on startup** | Opens the web interface in your browser when _Sharly Chess_ starts. |

**Data folder**

The folder where _Sharly Chess_ keeps your events (see [Where the data is]({% link docs/getting-started/installation.en.md %}#where-the-data-is)). **Open** shows it in the file explorer, and **Move** moves the data to another folder. The new folder must be empty, you must be able to write to it, and it can be neither inside the current data folder nor inside or around the backups folder. _Sharly Chess_ warns you when it is synchronised by a cloud service, then restarts to complete the move.

On Windows, **Move to the recommended folder** appears when the data is in a folder that a cloud service synchronises: it moves the data to `%LOCALAPPDATA%\Sharly Chess\data`, and deletes the current folder once the copy has been checked.

**Backups**

- **Activate automatic backups**: the [backups]({% link docs/running-an-event/backups.en.md %}) taken before each important change.
- **Use my own folder**: keeps the backups in a folder you choose with **Change**, rather than beside the data folder. The backups already taken are moved to the new folder; turning the option off moves them back to the default folder.

### About {#about}

The current version of _Sharly Chess_, and its updates:

- **Search for updates** looks for a newer version, and **Install** installs it.
- **Include beta versions in updates** offers the versions being tested before their release too. Turn it on to try the new features early, not for an important tournament.
- **Changelog** lists what changed in each version.

---

## Opening the web interface {#opening-the-web-interface}

**Open application (browser)**, on the **Home** tab, opens the web interface in your default browser. You can also keep it open in a tab, or bookmark it: on the computer running _Sharly Chess_, its address starts with `http://127.0.0.1`.

The web interface opened from this computer is the **administration interface**, where everything can be done. From another device, the [network address]({% link docs/network/index.en.md %}) opens the public pages, and the arbitration pages to the [staff accounts]({% link docs/network/staff.en.md %}) allowed to use them.

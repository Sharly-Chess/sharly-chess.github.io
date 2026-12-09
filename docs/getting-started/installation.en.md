---
layout: page
title: Installation guide (Windows and macOS)
permalink: /installation/
page_id: installation
parent: Getting Started
nav_order: 50
---

# Installing _Sharly Chess_ on Windows and macOS

<div id="install-buttons-container">
    {% include thp_download_button.html platform='windows' %}
    {% include thp_download_button.html platform='macos' %}
</div>

For Linux, see the [Linux installation guide]({% link docs/getting-started/installation-linux.en.md %}).

## Requirements {#requirements}

- **Windows**: Windows 10 or 11, 64-bit.
- **macOS**: a Mac with an Apple processor (M1 or later).
- No internet connection is needed to run a tournament. One is needed to download the [player databases]({% link docs/player-databases/index.en.md %}), to look for updates, and to publish results online.

---

## Windows {#windows}

### Installing {#installing-on-windows}

1. Download the installer, `sharly-chess-installer-<version>.exe`, with the button above.
2. Open it, and choose the language of the installer. It also becomes the language of _Sharly Chess_, which you can change later.
3. Windows asks for the administrator rights, which the installer needs to install the program in `C:\Program Files\Sharly Chess`.
4. **Select data location**: the folder where your events will be kept. The proposed folder, `%LOCALAPPDATA%\Sharly Chess\data`, is the recommended one. Avoid a folder synchronised by a cloud service (OneDrive, Google Drive, Dropbox, iCloud Drive…): the service can lock or roll back the files of an event while _Sharly Chess_ writes them. This page is skipped when _Sharly Chess_ was installed before: the data stays where it is.
5. **Select additional tasks**:
   - **Create a desktop shortcut**.
   - **Microsoft Defender exception list**, when Microsoft Defender is turned on: **Add the program folder** and **Add the data and backups folders**. _Microsoft Defender_ scans each file as it is written, which slows _Sharly Chess_ down, and it may wrongly flag the program. Both options are recommended.
6. Click **Install**, then **Finish** to start _Sharly Chess_.

The installer is signed. If _Microsoft Defender SmartScreen_ still says that it "prevented an unrecognised app from starting", click **More info**, then **Run anyway**.

{: .note }
> :information_source: Another antivirus program may also block _Sharly Chess_ or put it in quarantine. This is a false positive: restore the file from the quarantine, and add the program folder and the data folder to the antivirus exceptions.

### The first start {#the-first-start-on-windows}

The first time it starts, _Sharly Chess_ opens its window and asks you to confirm your settings (language, federation, date format and name format), then **Start Sharly Chess** (see [The application window]({% link docs/getting-started/accessing-ui.en.md %}#the-main-application-window)).

Windows may then ask whether _Sharly Chess_ may communicate on the network. Allow it on the private networks, so that the other devices of the [network]({% link docs/network/index.en.md %}) can reach it: the screens, the staff and the players entering their results.

### Uninstalling {#uninstalling-on-windows}

Open **Settings** › **Apps** › **Installed apps**, find **Sharly Chess**, and choose **Uninstall**.

Your events are kept. To delete them too, delete the `%LOCALAPPDATA%\Sharly Chess` folder (or the data folder you chose instead) once _Sharly Chess_ is uninstalled.

---

## macOS {#macos}

### Installing {#installing-on-macos}

1. Download the disk image, `sharly-chess-<version>-mac.dmg`, with the button above.
2. Open it, and drag **Sharly Chess** onto the **Applications** folder.
3. Eject the disk image, and start _Sharly Chess_ from the **Applications** folder or the Launchpad.

The application is signed and notarised by Apple, so macOS lets it start. The first time, macOS may ask whether _Sharly Chess_ may accept incoming network connections: allow them, so that the other devices of the [network]({% link docs/network/index.en.md %}) can reach it.

As on Windows, the first start asks you to confirm your settings.

### Uninstalling {#uninstalling-on-macos}

Quit _Sharly Chess_, and drag it from the **Applications** folder to the **Bin**.

Your events are kept. To delete them too, delete the `~/Library/Application Support/com.sharlychess.thp` folder (or the data folder you chose instead).

---

## Updates {#updates}

When _Sharly Chess_ starts, it looks for a newer version. When there is one, **Updates are available!** appears at the top of the application window: click **Install**.

- On **Windows**, the updater is downloaded and run. _Sharly Chess_ closes, is updated, and starts again.
- On **macOS**, the update is downloaded, checked, installed, and _Sharly Chess_ starts again.

The **About** tab of the application window shows the current version, and lets you **Search for updates** again, or **Include beta versions in updates** to try the next version before it is released.

Your events, championships and settings are copied to the new version the first time it starts. The data of the previous version is kept as it was, so you can go back to that version by installing it again from the [releases page]({{ site.github_url }}/releases); the changes made with the newer version will then be missing. The data of the versions older than two minor versions (5.0 once 5.3 is installed, for instance) is deleted.

---

## Where the data is {#where-the-data-is}

| | Windows | macOS |
|---|---|---|
| **Data** | `%LOCALAPPDATA%\Sharly Chess\data` | `~/Library/Application Support/com.sharlychess.thp/data` |
| **Backups** | `%LOCALAPPDATA%\Sharly Chess\snapshots` | `~/Library/Application Support/com.sharlychess.thp/snapshots` |

Both folders can be moved from the **Settings** tab of the application window (see [The application window]({% link docs/getting-started/accessing-ui.en.md %}#the-main-application-window)). The [backups]({% link docs/running-an-event/backups.en.md %}) are kept beside the data, not inside it, so that losing one folder does not lose the other.

The data folder holds a folder for each version, with the events of that version:

```
data/
├── v5.3.5/
│   ├── events/          # The events (.sce)
│   ├── championships/   # The championships
│   ├── logs/            # The log of the application
│   └── tmp/             # Temporary files
├── archives/            # The archived events
├── custom/              # Your own files, such as place card templates
└── data_sources/        # The player databases
```

To open an event on another computer, [export it]({% link docs/running-an-event/importing-tournaments.en.md %}#exporting-and-importing-an-event) rather than copying its file.

{: .note }
> :information_source: Up to version 5.1, _Sharly Chess_ for Windows kept its data in `Documents\Sharly Chess`, a folder OneDrive often synchronises. The data is moved from there to `%LOCALAPPDATA%\Sharly Chess\data` the first time a later version starts.

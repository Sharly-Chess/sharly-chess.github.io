---
layout: page
title: Installation guide (Linux)
permalink: /installation-linux/
page_id: installation-linux
parent: Getting Started
nav_order: 52
---

# Installing _Sharly Chess_ on Linux

## Requirements {#requirements}

- An Intel/AMD or ARM computer with a Linux distribution (see below the tested distributions).

## Step 1: Install Flatpak {#step-1-install-flatpak}

The Linux version of _Sharly Chess_ is distributed as a [Flatpak](https://flatpak.org) application. Flatpak may need to be installed first:

###  Fedora / Linux Mint / Pop!_OS {#fedora--linux-mint--pop_os}

Flatpak is **already installed** by default. Skip to step 2.

### Ubuntu / Debian {#ubuntu--debian}

```bash
sudo apt update && sudo apt install -y flatpak
```

### Arch Linux / Manjaro {#arch-linux--manjaro}

```bash
sudo pacman -S flatpak
```

### openSUSE {#opensuse}

```bash
sudo zypper install flatpak
```

### Other distributions {#other-distributions}

See [flathub.org/setup](https://flathub.org/setup) for your distribution.

## Step 2: Graphical integration (optional) {#step-2-graphical-integration-optional}

To install applications from the software centre and open `.flatpakrepo` files by double-clicking:

### GNOME (Ubuntu, Fedora Workstation) {#gnome-ubuntu-fedora-workstation}

```bash
sudo apt install gnome-software-plugin-flatpak    # Ubuntu/Debian
sudo dnf install gnome-software                   # Fedora (already included)
```

> On Ubuntu, this adds "Software" (blue/white icon), distinct from "Ubuntu Software" (Snap Store).

### KDE Plasma (Kubuntu, KDE Neon) {#kde-plasma-kubuntu-kde-neon}

```bash
sudo apt install plasma-discover-backend-flatpak   # Ubuntu/Debian
sudo dnf install discover                          # Fedora (already included)
```

---

## Step 3: Enable Flathub {#step-3-enable-flathub}

Flathub is **not configured by default** on most distributions. It must be added manually. _Sharly Chess_ needs it to download its dependencies (GNOME runtime).

```bash
# Add Flathub in user mode (no sudo required)
flatpak remote-add --user --if-not-exists flathub https://dl.flathub.org/repo/flathub.flatpakrepo
```

Verify that Flathub has been added:

```bash
flatpak remotes --user
# Should show "flathub" in the list
```

> **Note:** If Flathub is already configured at system level (`flatpak remotes` without `--user`), it will work too. But adding with `--user` is preferred as it requires no administrator rights.

---

## Step 4: Restart (required) {#step-4-restart-required}

If you have just installed Flatpak for the **first time**, you **must restart** your computer. Without this:

- Icons will not appear in the menu
- Environment variables will not be correct
- The software centre will not see the Flatpak plugin

---

## Step 5: Install _Sharly Chess_ {#step-5-install-sharly-chess}

```bash
flatpak remote-add --user --if-not-exists sharly-chess \
  https://flatpak.sharly-chess.com/sharly-chess.flatpakrepo

flatpak install --user sharly-chess com.sharlychess.SharlyChess
```

---

## Running _Sharly Chess_ {#running-sharly-chess}

You'll find _Sharly Chess_ in the start menu. Alternatively, from the terminal:

```bash
flatpak run com.sharlychess.SharlyChess
```

The first time it runs, _Sharly Chess_ opens its window and asks you to confirm your settings (language, federation, date format and name format), then **Start Sharly Chess** (see [The application window]({% link docs/getting-started/accessing-ui.en.md %}#the-first-start)). Then, and on the next runs, **Open application (browser)** opens the web interface in your default browser.

---

## Updates {#updates}

_Sharly Chess_ updates automatically alongside your other Flatpak applications. To force an update:

```bash
flatpak update --user
```

---

## Rolling back to a previous version {#rolling-back-to-a-previous-version}

### 1. List available versions

```bash
flatpak remote-info --user --log sharly-chess com.sharlychess.SharlyChess
```

Find the commit hash corresponding to the desired version (e.g. "Version 3.5.1 (x86_64)").

### 2. Roll back to that version

```bash
flatpak update --user --commit=FULL_HASH com.sharlychess.SharlyChess
```

### 3. Pin to prevent automatic updates

```bash
flatpak pin --user com.sharlychess.SharlyChess
```

To remove the pin:

```bash
flatpak pin --user --remove com.sharlychess.SharlyChess
```

---

## Data storage {#data-storage}

Application data is stored in the sandbox of the application, with a folder for each version:

```
~/.var/app/com.sharlychess.SharlyChess/data/
├── v5.3.5/
│   ├── events/          # The events (.sce)
│   ├── championships/   # The championships
│   ├── logs/            # The log of the application
│   └── tmp/             # Temporary files
├── archives/            # The archived events
├── custom/              # Your own files, such as place card templates and slideshows
├── data_sources/        # The player databases
└── snapshots/           # The backups
```

As on Windows and macOS, the events of the previous version are copied to the new version when it first starts (see [Updates]({% link docs/getting-started/installation.en.md %}#updates)).

---

## Complete uninstall {#complete-uninstall}

```bash
# Remove the application (keep data)
flatpak uninstall --user com.sharlychess.SharlyChess

# Remove the application AND all data
flatpak uninstall --user --delete-data com.sharlychess.SharlyChess

# Remove the repository
flatpak remote-delete --user sharly-chess

# (Optional) Also remove the dev repository
flatpak remote-delete --user sharly-chess-dev
```

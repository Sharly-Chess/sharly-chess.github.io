---
layout: page
title: Guide d'installation (Linux)
permalink: /installation-linux/
page_id: installation-linux
parent: Bien démarrer
nav_order: 52
---

# Installer _Sharly Chess_ sur Linux

## Prérequis {#prérequis}

- Un ordinateur Intel/AMD ou ARM avec une distribution Linux (voir les distributions testées ci-dessous).

## Étape 1 : Installer Flatpak {#étape-1-installer-flatpak}

La version Linux de _Sharly Chess_ est distribuée en tant qu'application [Flatpak](https://flatpak.org). Flatpak doit peut-être être installé au préalable :

###  Fedora / Linux Mint / Pop!_OS {#fedora--linux-mint--pop_os}

Flatpak est **déjà installé** par défaut. Passez à l'étape 2.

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

### Autres distributions {#autres-distributions}

Consultez [flathub.org/setup](https://flathub.org/setup) pour votre distribution.

## Étape 2 : Intégration graphique (optionnel) {#étape-2-intégration-graphique-optionnel}

Pour installer des applications depuis le centre de logiciels et ouvrir les fichiers `.flatpakrepo` par double-clic :

### GNOME (Ubuntu, Fedora Workstation) {#gnome-ubuntu-fedora-workstation}

```bash
sudo apt install gnome-software-plugin-flatpak    # Ubuntu/Debian
sudo dnf install gnome-software                   # Fedora (déjà inclus)
```

> Sur Ubuntu, cela ajoute « Logiciels » (icône bleue/blanche), distinct de « Ubuntu Software » (Snap Store).

### KDE Plasma (Kubuntu, KDE Neon) {#kde-plasma-kubuntu-kde-neon}

```bash
sudo apt install plasma-discover-backend-flatpak   # Ubuntu/Debian
sudo dnf install discover                          # Fedora (déjà inclus)
```

---

## Étape 3 : Activer Flathub {#étape-3-activer-flathub}

Flathub n'est **pas configuré par défaut** sur la plupart des distributions. Il doit être ajouté manuellement. _Sharly Chess_ en a besoin pour télécharger ses dépendances (environnement GNOME).

```bash
# Ajouter Flathub en mode utilisateur (sans sudo)
flatpak remote-add --user --if-not-exists flathub https://dl.flathub.org/repo/flathub.flatpakrepo
```

Vérifiez que Flathub a été ajouté :

```bash
flatpak remotes --user
# Devrait afficher « flathub » dans la liste
```

> **Remarque :** Si Flathub est déjà configuré au niveau système (`flatpak remotes` sans `--user`), cela fonctionnera aussi. Mais l'ajout avec `--user` est préférable car il ne nécessite pas de droits administrateur.

---

## Étape 4 : Redémarrer (obligatoire) {#étape-4-redémarrer-obligatoire}

Si vous venez d'installer Flatpak pour la **première fois**, vous **devez redémarrer** votre ordinateur. Sans cela :

- Les icônes n'apparaîtront pas dans le menu
- Les variables d'environnement ne seront pas correctes
- Le centre de logiciels ne verra pas le plugin Flatpak

---

## Étape 5 : Installer _Sharly Chess_ {#étape-5-installer-sharly-chess}

```bash
flatpak remote-add --user --if-not-exists sharly-chess \
  https://flatpak.sharly-chess.com/sharly-chess.flatpakrepo

flatpak install --user sharly-chess com.sharlychess.SharlyChess
```

---

## Lancer _Sharly Chess_ {#lancer-sharly-chess}

Vous trouverez _Sharly Chess_ dans le menu de démarrage. Vous pouvez également le lancer depuis le terminal :

```bash
flatpak run com.sharlychess.SharlyChess
```

Au premier lancement, _Sharly Chess_ ouvre sa fenêtre et vous demande de confirmer vos paramètres (langue, fédération, format des dates et format des noms), puis **Démarrer Sharly Chess** (voir [La fenêtre de l'application]({% link docs/getting-started/accessing-ui.fr.md %}#the-first-start)). Ensuite, et aux lancements suivants, **Ouvrir l'application (navigateur)** ouvre l'interface web dans votre navigateur par défaut.

---

## Mises à jour {#mises-à-jour}

_Sharly Chess_ se met à jour automatiquement en même temps que vos autres applications Flatpak. Pour forcer une mise à jour :

```bash
flatpak update --user
```

---

## Revenir à une version précédente {#revenir-à-une-version-précédente}

### 1. Lister les versions disponibles

```bash
flatpak remote-info --user --log sharly-chess com.sharlychess.SharlyChess
```

Trouvez le hash de commit correspondant à la version souhaitée (ex. : « Version 3.5.1 (x86_64) »).

### 2. Revenir à cette version

```bash
flatpak update --user --commit=HASH_COMPLET com.sharlychess.SharlyChess
```

### 3. Épingler pour empêcher les mises à jour automatiques

```bash
flatpak pin --user com.sharlychess.SharlyChess
```

Pour retirer l'épinglette :

```bash
flatpak pin --user --remove com.sharlychess.SharlyChess
```

---

## Stockage des données {#stockage-des-données}

Les données de l'application sont conservées dans le bac à sable de l'application, avec un dossier par version :

```
~/.var/app/com.sharlychess.SharlyChess/data/
├── v5.3.5/
│   ├── events/          # Les évènements (.sce)
│   ├── championships/   # Les Grands Prix
│   ├── logs/            # Le log de l'application
│   └── tmp/             # Les fichiers temporaires
├── archives/            # Les évènements archivés
├── custom/              # Vos propres fichiers, comme les modèles de chevalets
├── data_sources/        # Les bases de joueur·euses
└── snapshots/           # Les sauvegardes
```

Comme sous Windows et macOS, les évènements de la version précédente sont copiés dans la nouvelle version à son premier démarrage (voir [Mises à jour]({% link docs/getting-started/installation.fr.md %}#updates)).

---

## Désinstallation complète {#désinstallation-complète}

```bash
# Supprimer l'application (conserver les données)
flatpak uninstall --user com.sharlychess.SharlyChess

# Supprimer l'application ET toutes les données
flatpak uninstall --user --delete-data com.sharlychess.SharlyChess

# Supprimer le dépôt
flatpak remote-delete --user sharly-chess

# (Optionnel) Supprimer également le dépôt de développement
flatpak remote-delete --user sharly-chess-dev
```

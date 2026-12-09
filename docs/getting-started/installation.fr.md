---
layout: page
title: Guide d'installation (Windows et macOS)
permalink: /installation/
page_id: installation
parent: Bien démarrer
nav_order: 50
---

# Installer _Sharly Chess_ sous Windows et macOS

<div id="install-buttons-container">
    {% include thp_download_button.html platform='windows' %}
    {% include thp_download_button.html platform='macos' %}
</div>

Pour Linux, voir le [guide d'installation Linux]({% link docs/getting-started/installation-linux.fr.md %}).

## Configuration requise {#requirements}

- **Windows** : Windows 10 ou 11, 64 bits.
- **macOS** : un Mac à processeur Apple (M1 ou plus récent).
- Aucune connexion internet n'est nécessaire pour arbitrer un tournoi. Il en faut une pour télécharger les [bases de joueur·euses]({% link docs/player-databases/index.fr.md %}), chercher les mises à jour et publier les résultats en ligne.

---

## Windows {#windows}

### Installer {#installing-on-windows}

1. Téléchargez l'installeur, `sharly-chess-installer-<version>.exe`, avec le bouton ci-dessus.
2. Ouvrez-le, et choisissez la langue de l'installeur. Elle devient aussi la langue de _Sharly Chess_, que vous pourrez changer ensuite.
3. Windows demande les droits d'administrateur, dont l'installeur a besoin pour installer le programme dans `C:\Program Files\Sharly Chess`.
4. **Sélectionner l'emplacement des données** : le dossier où vos évènements seront conservés. Le dossier proposé, `%LOCALAPPDATA%\Sharly Chess\data`, est celui qui est recommandé. Évitez un dossier synchronisé par un service en ligne (OneDrive, Google Drive, Dropbox, iCloud Drive…) : le service peut verrouiller ou ramener en arrière les fichiers d'un évènement pendant que _Sharly Chess_ les écrit. Cette page n'est pas affichée quand _Sharly Chess_ a déjà été installé : les données restent où elles sont.
5. **Tâches supplémentaires** :
   - **Créer une icône sur le Bureau**.
   - **Liste d'exclusions Microsoft Defender**, quand Microsoft Defender est activé : **Ajouter le dossier du programme** et **Ajouter les dossiers des données et des sauvegardes**. _Microsoft Defender_ analyse chaque fichier à son écriture, ce qui ralentit _Sharly Chess_, et peut signaler le programme à tort. Les deux options sont recommandées.
6. Cliquez sur **Installer**, puis sur **Terminer** pour démarrer _Sharly Chess_.

L'installeur est signé. Si _Microsoft Defender SmartScreen_ indique malgré tout qu'il « a empêché le démarrage d'une application non reconnue », cliquez sur **Informations complémentaires**, puis sur **Exécuter quand même**.

{: .note }
> :information_source: Un autre antivirus peut aussi bloquer _Sharly Chess_ ou le mettre en quarantaine. C'est un faux positif : restaurez le fichier depuis la quarantaine, et ajoutez le dossier du programme et le dossier des données aux exceptions de l'antivirus.

### Le premier démarrage {#the-first-start-on-windows}

Au premier démarrage, _Sharly Chess_ ouvre sa fenêtre et vous demande de confirmer vos paramètres (langue, fédération, format des dates et format des noms), puis **Démarrer Sharly Chess** (voir [La fenêtre de l'application]({% link docs/getting-started/accessing-ui.fr.md %}#the-main-application-window)).

Windows peut alors demander si _Sharly Chess_ peut communiquer sur le réseau. Autorisez-le sur les réseaux privés, pour que les autres appareils du [réseau]({% link docs/network/index.fr.md %}) puissent l'atteindre : les écrans, le staff et les joueur·euses qui saisissent leurs résultats.

### Désinstaller {#uninstalling-on-windows}

Ouvrez **Paramètres** › **Applications** › **Applications installées**, trouvez **Sharly Chess**, et choisissez **Désinstaller**.

Vos évènements sont conservés. Pour les supprimer aussi, supprimez le dossier `%LOCALAPPDATA%\Sharly Chess` (ou le dossier des données que vous avez choisi à la place) une fois _Sharly Chess_ désinstallé.

---

## macOS {#macos}

### Installer {#installing-on-macos}

1. Téléchargez l'image disque, `sharly-chess-<version>-mac.dmg`, avec le bouton ci-dessus.
2. Ouvrez-la, et faites glisser **Sharly Chess** sur le dossier **Applications**.
3. Éjectez l'image disque, et démarrez _Sharly Chess_ depuis le dossier **Applications** ou le Launchpad.

L'application est signée et notariée par Apple : macOS la laisse donc démarrer. La première fois, macOS peut demander si _Sharly Chess_ peut accepter les connexions réseau entrantes : acceptez-les, pour que les autres appareils du [réseau]({% link docs/network/index.fr.md %}) puissent l'atteindre.

Comme sous Windows, le premier démarrage vous demande de confirmer vos paramètres.

### Désinstaller {#uninstalling-on-macos}

Quittez _Sharly Chess_, et faites-le glisser du dossier **Applications** vers la **Corbeille**.

Vos évènements sont conservés. Pour les supprimer aussi, supprimez le dossier `~/Library/Application Support/com.sharlychess.thp` (ou le dossier des données que vous avez choisi à la place).

---

## Mises à jour {#updates}

Au démarrage, _Sharly Chess_ cherche une version plus récente. Quand il y en a une, **Des mises à jour sont disponibles !** apparaît en haut de la fenêtre de l'application : cliquez sur **Installer**.

- Sous **Windows**, le programme de mise à jour est téléchargé et lancé. _Sharly Chess_ se ferme, est mis à jour, et redémarre.
- Sous **macOS**, la mise à jour est téléchargée, vérifiée, installée, et _Sharly Chess_ redémarre.

L'onglet **À propos** de la fenêtre de l'application affiche la version actuelle, et permet de **Rechercher des mises à jour** de nouveau, ou d'**Inclure les versions bêta dans les mises à jour** pour essayer la prochaine version avant sa sortie.

Vos évènements, championnats et paramètres sont copiés dans la nouvelle version à son premier démarrage. Les données de la version précédente sont conservées telles quelles : vous pouvez donc revenir à cette version en l'installant de nouveau depuis la [page des versions]({{ site.github_url }}/releases) ; les modifications faites avec la version plus récente manqueront alors. Les données des versions antérieures de plus de deux versions mineures (la 5.0 une fois la 5.3 installée, par exemple) sont supprimées.

---

## Où sont les données {#where-the-data-is}

| | Windows | macOS |
|---|---|---|
| **Données** | `%LOCALAPPDATA%\Sharly Chess\data` | `~/Library/Application Support/com.sharlychess.thp/data` |
| **Sauvegardes** | `%LOCALAPPDATA%\Sharly Chess\snapshots` | `~/Library/Application Support/com.sharlychess.thp/snapshots` |

Les deux dossiers peuvent être déplacés depuis l'onglet **Paramètres** de la fenêtre de l'application (voir [La fenêtre de l'application]({% link docs/getting-started/accessing-ui.fr.md %}#the-main-application-window)). Les [sauvegardes]({% link docs/running-an-event/backups.fr.md %}) sont conservées à côté des données, et non dedans, pour que la perte d'un dossier n'entraîne pas celle de l'autre.

Le dossier des données contient un dossier par version, avec les évènements de cette version :

```
data/
├── v5.3.5/
│   ├── events/          # Les évènements (.sce)
│   ├── championships/   # Les championnats
│   ├── logs/            # Le log de l'application
│   └── tmp/             # Les fichiers temporaires
├── archives/            # Les évènements archivés
├── custom/              # Vos propres fichiers, comme les modèles de chevalets
└── data_sources/        # Les bases de joueur·euses
```

Pour ouvrir un évènement sur un autre ordinateur, [exportez-le]({% link docs/running-an-event/importing-tournaments.fr.md %}#exporting-and-importing-an-event) plutôt que de copier son fichier.

{: .note }
> :information_source: Jusqu'à la version 5.1, _Sharly Chess_ pour Windows conservait ses données dans `Documents\Sharly Chess`, un dossier que OneDrive synchronise souvent. Les données en sont déplacées vers `%LOCALAPPDATA%\Sharly Chess\data` au premier démarrage d'une version ultérieure.

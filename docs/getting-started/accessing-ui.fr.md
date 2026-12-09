---
layout: page
title: La fenêtre de l'application
permalink: /interface-utilisateur/
page_id: accessing-ui
parent: Bien démarrer
nav_order: 60
---

# La fenêtre de l'application

_Sharly Chess_ a deux parties :

- **la fenêtre de l'application**, qui s'ouvre quand vous démarrez _Sharly Chess_. Elle fait tourner le serveur web, et regroupe les paramètres de l'application dans son ensemble : langue, dossier des données, mises à jour, plug-ins…
- **l'interface web**, dans votre navigateur, où vous gérez vos évènements. Ce sont des pages web servies par l'application ; c'est pourquoi il faut un navigateur, même sur votre propre ordinateur. Les autres appareils du [réseau]({% link docs/network/index.fr.md %}) peuvent aussi l'ouvrir : les écrans, le staff, les joueur·euses qui saisissent leurs résultats.

{: .tip }
> :point_right: Aucune connaissance en développement web n'est nécessaire : un serveur web n'est qu'un programme qui envoie des pages web aux navigateurs qui s'y connectent. Aucune connexion internet n'est nécessaire non plus.

{: .warning }
> :warning: Fermer la fenêtre de l'application arrête _Sharly Chess_ : l'interface web n'est plus accessible, ni depuis votre navigateur, ni depuis les écrans ou les autres appareils. _Sharly Chess_ vous demande de confirmer avant de s'arrêter.

---

## Le premier démarrage {#the-first-start}

Au premier démarrage de _Sharly Chess_, sa fenêtre affiche **Bienvenue dans Sharly Chess !** et vous demande de confirmer quatre paramètres :

- **Langue** : la langue de l'application et de l'interface web.
- **Fédération** : votre fédération. Elle doit être choisie pour démarrer.
- **Format de date** : AAAA-MM-JJ, JJ/MM/AAAA ou MM/JJ/AAAA, pour afficher les dates et les lire dans les [fichiers importés]({% link docs/running-an-event/importing-players.fr.md %}).
- **Format des noms** : Nom Prénom, Nom, Prénom, Prénom Nom ou Prénom, Nom.

Cliquez sur **Démarrer Sharly Chess**. Ces paramètres peuvent être modifiés ensuite dans l'onglet [Paramètres](#settings).

---

## Les onglets de la fenêtre {#the-main-application-window}

### Accueil {#home}

Pendant le démarrage de l'application, une barre de progression est affichée. Ensuite, **Ouvrir l'application (navigateur)** ouvre l'interface web dans votre navigateur par défaut.

Quand une version plus récente est disponible, **Des mises à jour sont disponibles !** apparaît en haut, avec **Installer** et **ChangeLog** (voir [Mises à jour]({% link docs/getting-started/installation.fr.md %}#updates)).

**Besoin d'aide ?** mène à cette documentation, à notre serveur Discord et à notre adresse e-mail.

### Réseaux {#networks}

Les réseaux auxquels votre ordinateur est connecté, chacun avec l'adresse de _Sharly Chess_ sur ce réseau et un QR code pour l'ouvrir depuis un téléphone ou une tablette. **Actualiser les réseaux** les cherche de nouveau, après une connexion à un autre réseau. Voir [Réseau]({% link docs/network/index.fr.md %}).

### Plug-ins {#plugins}

Les [plug-ins]({% link docs/plugins/index.fr.md %}) de _Sharly Chess_, pour les installer et les désinstaller. C'est la même page que **Plug-ins** dans l'interface web.

### Logs {#logs}

Ce que fait l'application, au fur et à mesure. C'est utile pour signaler un problème : **Accéder aux fichiers de logs** ouvre le dossier des fichiers de logs, pour nous les envoyer.

**Paramètres des logs** règle le **Niveau minimum** des messages affichés, et l'affichage du niveau, de la date et de l'heure, et des couleurs de chaque niveau. **Effacer les logs** vide l'affichage.

### Paramètres {#settings}

**Général**

| Paramètre | |
|---|---|
| **Langue**, **Fédération**, **Format de date**, **Format des noms** | Les paramètres du [premier démarrage](#the-first-start). |
| **Noms de famille en majuscules** | Affiche les noms de famille en capitales, quelle que soit leur écriture dans l'évènement. |
| **Thème de l'administration** | **Automatique** (suit votre système), **Sombre** ou **Clair** : les couleurs de l'interface web des arbitres. |
| **Navigateur au démarrage** | Ouvre l'interface web dans votre navigateur au démarrage de _Sharly Chess_. |

**Dossier des données**

Le dossier où _Sharly Chess_ conserve vos évènements (voir [Où sont les données]({% link docs/getting-started/installation.fr.md %}#where-the-data-is)). Le premier bouton l'affiche dans l'explorateur de fichiers, et **Déplacer** déplace les données dans un autre dossier. Le nouveau dossier doit être vide, vous devez pouvoir y écrire, et il ne peut être ni dans le dossier des données actuel, ni dans le dossier des sauvegardes ou autour de lui. _Sharly Chess_ vous avertit quand il est synchronisé par un service en ligne, puis redémarre pour terminer le déplacement.

Sous Windows, **Déplacer vers le dossier recommandé** apparaît quand les données sont dans un dossier synchronisé par un service en ligne : il déplace les données vers `%LOCALAPPDATA%\Sharly Chess\data`, et supprime le dossier actuel une fois la copie vérifiée.

**Sauvegardes**

- **Activer les sauvegardes automatiques** : les [sauvegardes]({% link docs/running-an-event/backups.fr.md %}) prises avant chaque modification importante.
- **Utiliser mon propre dossier** : conserve les sauvegardes dans un dossier que vous choisissez avec **Modifier**, plutôt qu'à côté du dossier des données. Les sauvegardes déjà prises sont déplacées dans le nouveau dossier ; désactiver l'option les ramène dans le dossier par défaut.

### À propos {#about}

La version actuelle de _Sharly Chess_, et ses mises à jour :

- **Rechercher des mises à jour** cherche une version plus récente, et **Installer** l'installe.
- **Inclure les versions bêta dans les mises à jour** propose aussi les versions en test avant leur sortie. Activez-le pour essayer les nouveautés en avance, pas pour un tournoi important.
- **ChangeLog** liste ce qui a changé dans chaque version.

---

## Ouvrir l'interface web {#opening-the-web-interface}

**Ouvrir l'application (navigateur)**, dans l'onglet **Accueil**, ouvre l'interface web dans votre navigateur par défaut. Vous pouvez aussi la garder ouverte dans un onglet, ou l'ajouter aux favoris : sur l'ordinateur qui fait tourner _Sharly Chess_, son adresse commence par `http://127.0.0.1`.

L'interface web ouverte depuis cet ordinateur est l'**interface d'administration**, où tout est possible. Depuis un autre appareil, l'[adresse réseau]({% link docs/network/index.fr.md %}) ouvre les pages publiques, et les pages d'arbitrage aux [comptes du staff]({% link docs/network/staff.fr.md %}) autorisés à les utiliser.

---
layout: page
title: Staff
parent: Réseau
permalink: /staff/
page_id: staff
nav_order: 371
---

# Staff

Les comptes du staff permettent aux autres arbitres et au staff d'un évènement d'utiliser _Sharly Chess_ depuis leur propre appareil, ordinateur portable, tablette ou téléphone, avec seulement les droits que vous leur donnez. Ils indiquent aussi qui est l'arbitre principal·e, les arbitres adjoint·es et les arbitres de chaque tournoi.

Les comptes appartiennent à un **évènement** : créez-les dans l'onglet **Staff** de l'évènement. Ils sont copiés quand l'évènement est [dupliqué]({% link docs/running-an-event/creating-an-event.fr.md %}), et exportés avec lui.

![L'onglet Staff](/assets/images/staff/staff-tab.fr.webp)

L'onglet liste toujours deux comptes qui ne peuvent pas être modifiés :

- **Admin** : l'ordinateur qui fait tourner _Sharly Chess_, qui peut tout faire.
- **Anonyme** : tous les appareils qui ne sont connectés à aucun compte. Ses permissions sont ce que tout le monde peut faire sur le réseau : par défaut, voir les écrans publics, et pointer ou saisir des résultats sur ceux qui l'acceptent.

---

## Créer un compte {#creating-an-account}

**Créer un compte** ouvre le formulaire du compte :

![La fenêtre Créer un compte](/assets/images/staff/account-window.fr.webp)

- **Activer ce compte** : un compte désactivé ne permet plus de se connecter, mais garde ses réglages. Désactivez le compte d'une personne partie, plutôt que de le supprimer.
- **Mot de passe** : seulement pour une personne qui se connectera depuis un autre appareil. Un compte sans mot de passe enregistre un·e arbitre de l'évènement, pour les documents, sans donner aucun accès.
- **Informations** : le nom du membre du staff, ses coordonnées, son identifiant _FIDE_ et son titre d'arbitre. Cherchez dans les [sources de données]({% link docs/player-databases/index.fr.md %}) pour les remplir, comme pour un·e joueur·euse.
- **Rôles** : les tournois où le membre du staff est **Arbitre principal·e**, **Arbitre adjoint·e** ou **Arbitre**. Les rôles sont imprimés sur les documents qui nomment les arbitres, et inscrits dans les fichiers TRF des tournois. Ils ne donnent aucun droit par eux-mêmes.

---

## Donner des permissions {#giving-permissions}

Ce qu'un membre du staff peut faire dépend des **permissions** de son compte. Cliquez sur <i class="bi-shield-check"></i> sur le compte, puis sur **Ajouter** :

![La fenêtre Créer une permission](/assets/images/staff/permission-window.fr.webp){: .window}

- **Niveau d'accès** : ce que le membre du staff peut faire, comme **Appariement** ou **Arbitrage adjoint** (voir [Niveaux d'accès]({% link docs/network/access-levels.fr.md %})).
- **Tournois** : les tournois où il·elle peut le faire, ou **Tous les tournois**.

Un compte peut avoir plusieurs permissions, par exemple **Appariement** dans un tournoi et **Pointage sur écrans publics** dans tous.

---

## Se connecter depuis un autre appareil {#logging-in-from-another-device}

Sur un autre appareil du [réseau]({% link docs/network/index.fr.md %}), ouvrez l'adresse de _Sharly Chess_ et choisissez l'évènement. **Se connecter**, dans le menu latéral, ouvre la fenêtre **Profil** :

![La fenêtre Profil, sans connexion](/assets/images/staff/profile-window.fr.webp){: .window}

Choisissez le **Compte**, tapez son **Mot de passe**, puis **Connexion**. Le menu latéral affiche alors le nom du compte, et les onglets que ses permissions autorisent. **Déconnexion**, dans la même fenêtre, revient au compte anonyme.

La fenêtre **Profil** règle aussi la **Langue** et le **Thème de l'administration** de cet appareil, et liste les permissions du compte.

---

## Niveaux d'accès {#access-levels}

Les niveaux d'accès définissent les opérations que le staff peut effectuer depuis les appareils connectés au serveur _Sharly Chess_ par le réseau.
Vous pouvez aussi modifier les permissions du compte **Anonyme**, par exemple pour interdire l'accès aux écrans publics.

Les niveaux d'accès de _Sharly Chess_ sont organisés de façon hiérarchique :

<img class="no-border" src="../../assets/images/access-levels/access-levels-inheritance-fr.jpg" alt="Héritage des niveaux d'accès">

- 🟢 Les niveaux d'accès « basiques » sont accordés par défaut à tous les appareils connectés (ils peuvent leur être retirés).
- 🟡 Pour bénéficier de niveaux d'accès plus élevés, les appareils du réseau doivent être authentifiés en se connectant avec un compte.
- 🔴 Le niveau d'accès _Administration_ (de l'application) est réservé au serveur _Sharly Chess_.

:point_right: [Voir les actions autorisées de chaque niveau d'accès]({% link docs/network/access-levels.fr.md %})

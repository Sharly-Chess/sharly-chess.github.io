---
layout: page
title: Créer et gérer des évènements
permalink: /creer-un-evenement/
page_id: creating-an-event
parent: Gérer un événement
nav_order: 100
---

# Créer et gérer des évènements

## La liste des évènements {#the-list-of-events}

Le menu latéral de la page d'accueil range les évènements selon leurs dates : **En cours** (aujourd'hui), **À venir** et **Passés**, et **Archivés** pour ceux que vous avez mis de côté. Le nombre à côté de chaque liste est celui de ses évènements.

![La liste des évènements passés](/assets/images/events/events-list.fr.webp)

Chaque ligne donne les dates de l'évènement, ses étiquettes, son nombre de tournois et de joueur·euses, et son type. <i class="bi-eye" style="color: #198754;"></i> marque un évènement public. La flèche en début de ligne l'ouvre, pour afficher son organisateur, son contenu et ses plug-ins ; **Détails** ouvre toutes les lignes, et les boutons voisins passent de la liste aux cartes.

![Un évènement ouvert dans la liste](/assets/images/events/event-open.fr.webp)

Les boutons en bout de ligne [exportent](#exporting-and-importing-an-event) l'évènement, affichent ses [sauvegardes]({% link docs/running-an-event/backups.fr.md %}), modifient ses propriétés, le [dupliquent](#duplicating-an-event) et l'[archivent](#archiving-restoring-and-deleting).

Un évènement marqué <i class="bi-exclamation-triangle-fill" style="color: #dc3545;"></i> utilise un [plug-in]({% link docs/plugins/index.fr.md %}) qui n'est pas installé : installez le plug-in pour l'ouvrir.

---

## Créer un évènement {#creating-an-event}

Les événements se créent depuis la page d’accueil de l’arbitre en cliquant sur le bouton **Créer un évènement**.

Seul le **Nom** est obligatoire : tous les autres champs ont une valeur par défaut, et peuvent être modifiés plus tard.

| **Évènement public** | Seul·es les utilisateur·ices autorisé·es voient les évènements privés. Pertinent si vous utilisez d'autres appareils sur votre [réseau]({% link docs/network/index.fr.md %}) pour afficher des [Écrans]({% link docs/screens/index.fr.md %}) : seuls les évènements marqués comme _publics_ seront accessibles depuis ces appareils. |
| **Autoriser les joueur·euses multi-tournois** | Permet à un·e joueur·euse de participer à plusieurs tournois de l’évènement. Évènements individuels uniquement ; ne peut plus être désactivé une fois que l’évènement a des joueur·euses multi-tournois. |
| **Fédération** | La fédération d’échecs responsable de l’événement. Cette information sera incluse dans l’export TRF. Vous pouvez définir une fédération par défaut pour tous les événements dans les paramètres de _Sharly Chess_. |
| **Type d’événement** | Indique si l’événement est **individuel** ou **par équipes**. Ce choix se fait ici, à la création, et **ne peut plus être modifié ensuite** — il détermine les systèmes d’appariement, les documents et les écrans disponibles. Voir [Événements par équipes]({% link docs/team-tournaments/index.fr.md %}). |
| **Nom** | Obligatoire. Un nom lisible, utilisé à des fins d’affichage (par exemple sur les [Écrans]({% link docs/screens/index.fr.md %})). |
| **Récupération du classement par défaut** | La sorte de classement que la séquence par défaut des tournois recherche d’abord, et celle à laquelle elle se rabat, sauf s’ils [choisissent une autre séquence]({% link docs/running-an-event/creating-a-tournament.fr.md %}#ratings). |
| **Non classé·es** | Le classement des joueur·euses qu’aucune liste ne classe et pour qui aucune valeur n’est saisie, 1400 par défaut. Chaque tournoi peut définir le sien (voir [Classements]({% link docs/running-an-event/creating-a-tournament.fr.md %}#ratings)). Lorsqu’un plug-in fédéral prescrit ce classement, le champ est désactivé. |
| **Vérifier les classements avec les listes** | Activé par défaut. Avertit dans la page Joueur·euses lorsque les listes de classement donnent un classement différent à certain·es joueur·euses (voir [Classements]({% link docs/running-an-event/ratings.fr.md %}#vérification-automatique)). |
| **Lieu** | Le lieu de l’événement (par exemple : ville ou salle). |
| **Étiquettes** | Des libellés libres pour organiser et filtrer la liste des évènements. Les étiquettes sont communes à tous les évènements de cette installation, et sont retirées lorsqu’un évènement est exporté ou importé. |

L’évènement n’a pas de dates propres : il va du début de son premier tournoi à la fin de son dernier.

Deux sections sont repliées par défaut :

| **Catégories d'âge** | La **Date de référence** à laquelle sont calculées les catégories d’âge des joueur·euses, par défaut la date de début de chaque tournoi (utile pour les évènements longs à cheval sur deux saisons sportives), et le **Début de la saison sportive**, janvier par défaut. |
| **Organisateur·ice** | L’**Organisateur·ice**, le **Site web**, le **Directeur·ice** (la personne responsable de l’évènement) et le **Mél de contact**. Le site web doit être une URL valide et le mél une adresse valide. |

Vous pouvez aussi activer les plug-ins dont vous aurez besoin pour cet évènement. Certains demandent des informations supplémentaires : par exemple, un identifiant ChessEvent demande un mot de passe.

### L'identifiant unique {#the-unique-id}

Chaque évènement a un **Identifiant unique**, comme `open_de_liffre_2026` : il nomme le fichier de l'évènement et figure dans les adresses de ses pages, y compris celles de ses écrans. Il est affiché en haut de la fenêtre de configuration de l'évènement, où <i class="bi-pencil"></i> le modifie ; les [championnats]({% link docs/championship/index.fr.md %}) qui utilisent l'évènement suivent. Comme les adresses des écrans changent avec lui, choisissez-le avant le début de l'évènement. Un évènement dupliqué ou importé dont l'identifiant est déjà pris reçoit un numéro, comme `open_de_liffre_2026-2`.

### Étiquettes {#tags}

Les étiquettes rangent les évènements de votre installation, comme `Jeunes`, `Club` ou `2026`. Choisissez-les dans le champ **Étiquettes** de la configuration de l'évènement ; le bouton **Étiquettes** à côté du champ les crée, renomme, recolore et supprime, ou ajoute des jeux tout prêts. Dès qu'il existe des étiquettes, un filtre par étiquette apparaît au-dessus de la liste des évènements.

---

## Dupliquer un évènement {#duplicating-an-event}

Pour une nouvelle édition d'un évènement, dupliquez-le plutôt que de tout recommencer : cliquez sur <i class="bi-copy"></i> sur sa ligne.

![La fenêtre Dupliquer l'évènement](/assets/images/events/duplicate-window.fr.webp)

- **Inclure les joueur·euses** (**Inclure les équipes et les joueur·euses** dans un évènement par équipes) : garde les joueur·euses, pour un évènement aux mêmes participant·es.
- **Inclure les appariements** : garde aussi les appariements et les résultats, pour une copie à consulter ou pour faire un essai.
- **Date de début** : déplace toutes les dates des tournois et des chronomètres pour que l'évènement commence ce jour-là.

Les autres champs sont ceux de la configuration de l'évènement, pour la copie. La copie garde les tournois, leurs réglages, les écrans, les chronomètres, les prix et les comptes du staff. Elle commence avec un [journal]({% link docs/running-an-event/journal.fr.md %}) vide, n'est pas liée à [_Sharly-Chess.com_]({% link docs/events/synchronisation.fr.md %}#duplicating-an-event), et ne garde pas le mot de passe de la [Mise en ligne personnalisée]({% link docs/plugins/custom-upload.fr.md %}).

---

## Archiver, restaurer et supprimer {#archiving-restoring-and-deleting}

<i class="bi-archive"></i> **archive** un évènement : il quitte les listes d'évènements et passe dans **Archivés**, où il est conservé jusqu'à ce que vous le supprimiez. Archiver un évènement dont un [championnat]({% link docs/championship/index.fr.md %}) tire ses résultats casse cette source : _Sharly Chess_ vous prévient d'abord.

Dans la liste **Archivés**, chaque évènement affiche la date de son archivage, avec :

- **Restaurer**, qui le remet dans les listes d'évènements ;
- **Supprimer**, qui le supprime définitivement. C'est irréversible : [exportez](#exporting-and-importing-an-event) d'abord l'évènement si vous risquez d'en avoir besoin.

---

## Exporter et importer un évènement {#exporting-and-importing-an-event}

Le format SCE (**S**harly **C**hess **E**vent) contient tout un évènement : ses tournois, joueur·euses, appariements, écrans, prix, chronomètres et réglages. C'est le format à utiliser pour déplacer un évènement sur un autre ordinateur, le confier à un·e autre arbitre, ou en garder une copie.

### Exporter un évènement {#exporting-an-event}

Cliquez sur **Exporter** sur la carte de l'évènement, sur la page d'accueil, ou dans la fenêtre de configuration de l'évènement, ou sur **Exporter l'évènement (format SCE)** dans l'[avertissement de perte de données]({% link docs/running-an-event/importing-tournaments.fr.md %}#the-data-loss-warning).

![La fenêtre Export d'évènement](/assets/images/tournament-io/event-export-window.fr.webp){: .window}

| Option | Quand elle est désactivée |
|---|---|
| **Inclure les joueur·euses** | Les joueur·euses (et les équipes) sont laissé·es de côté, avec les appariements et le journal, qui les nomme : seuls les tournois et les réglages sont exportés. Activée par défaut. |
| **Inclure les données privées des joueur·euses (mél, tél, etc.)** | Les adresses mél et les numéros de téléphone des joueur·euses sont laissés de côté. Désactivée par défaut. |
| **Inclure les identifiants et mots de passe nécessaires à la mise en ligne des résultats** | Les connexions aux sites où les résultats sont mis en ligne (_FFE_, _Chess-Results_, _ChessEvent_, _Sharly-Chess.com_, votre propre serveur) sont laissées de côté, pour que la personne qui reçoit le fichier ne puisse pas mettre en ligne en votre nom. Désactivée par défaut. |
| **Inclure le journal (ce qui a été fait, quand et par qui)** | Le [journal]({% link docs/running-an-event/journal.fr.md %}) est laissé de côté. Activée par défaut. |

Les étiquettes de l'évènement ne sont jamais exportées. Le fichier porte le nom de l'évènement : `<identifiant de l'évènement>.sce`.

### Importer un évènement {#importing-an-event}

Sur la page d'accueil, choisissez **Créer un évènement** › **Importer un fichier SCE**, puis le fichier. L'évènement est ajouté à vos évènements : il n'en remplace jamais un existant. Son identifiant est tiré du nom du fichier ; si un évènement l'a déjà, l'évènement importé en reçoit un nouveau, comme `mon-evenement-2`.

Les plugins que l'évènement utilise sont activés si besoin, et un évènement créé avec une version plus récente de _Sharly Chess_ ne peut pas être importé avant la mise à jour.

{: .tip }
> :point_right: Pour commencer une nouvelle édition d'un évènement sur le même ordinateur, [**Dupliquez**](#duplicating-an-event)-le plutôt que de l'exporter puis l'importer : le duplicata peut garder les joueur·euses, et décaler toutes les dates à la nouvelle date de début.

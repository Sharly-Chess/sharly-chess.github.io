---
layout: page
title: Importer et exporter des tournois
permalink: /importer-des-tournois/
page_id: importing-tournaments
parent: Gérer les tournois
grand_parent: Gérer un événement
nav_order: 10
---

# Importer et exporter des tournois

_Sharly Chess_ lit et écrit les formats utilisés entre logiciels d'échecs et par les serveurs de classement :

| Pour… | Utilisez |
|---|---|
| Envoyer les résultats à la _FIDE_ ou à une fédération | L'[export TRF](#exporting-a-tournament) du tournoi. |
| Poursuivre dans _Sharly Chess_ un tournoi commencé dans un autre logiciel | L'[import TRF](#importing-a-tournament). |
| Envoyer les parties à une retransmission ou à un outil de saisie des parties | L'[export PGN](#exporting-a-tournament). |
| Déplacer un évènement sur un autre ordinateur, le confier à un·e autre arbitre, ou en garder une copie | L'[export de l'évènement](#exporting-and-importing-an-event), au format SCE. |

Pour importer ou exporter seulement des joueur·euses, voir [Importer et exporter des joueur·euses]({% link docs/running-an-event/importing-players.fr.md %}).

---

## Exporter un tournoi {#exporting-a-tournament}

Dans l'onglet **Tournois**, ouvrez le menu **Actions** du tournoi, puis **Exporter**.

![Le menu Exporter d'un tournoi](/assets/images/tournament-io/export-menu.fr.webp){: .window}

| Format | Contenu |
|---|---|
| **TRF26 (final)** | Le rapport final du tournoi, au format TRF26 de la _FIDE_, avec les parties [corrigées pour le rapport Elo]({% link docs/running-an-event/fide-mode.fr.md %}#corriger-une-partie-pour-le-rapport-elo). Proposé une fois que toutes les parties de la dernière ronde ont leur résultat. |
| **TRF26 (ITDX)** | Avant cela, un TRF partiel, pour échanger des données en cours de tournoi : les parties sans résultat sont exportées comme résultats inconnus. Le nom du fichier se termine par `-itdx`. |
| **PGN (dernière ronde)** | Les parties de la ronde en cours, avec leurs résultats, pour transmettre les appariements à une retransmission ou saisir les coups des parties. |
| **PGN (toutes les rondes)** | La même chose pour toutes les rondes appariées jusqu'ici. |

Un tournoi déclaré à la _FIDE_ sur plusieurs [périodes de classement]({% link docs/running-an-event/rating-periods.fr.md %}) a aussi un fichier TRF par période, listé sous l'entrée TRF26 (voir [Exporter une tranche]({% link docs/running-an-event/rating-periods.fr.md %}#exporter-une-tranche)). Les [plugins]({% link docs/plugins/index.fr.md %}) peuvent ajouter leurs propres formats, comme **PAPI** avec le [plugin FFE]({% link docs/plugins/france/ffe.fr.md %}).

L'export TRF n'est pas proposé pour les systèmes d'appariement dont le score n'est pas un décompte de points de partie, comme le Keizer.

### L'avertissement de perte de données {#the-data-loss-warning}

Un fichier TRF contient le tournoi tel que les serveurs de classement en ont besoin, mais pas tout ce que _Sharly Chess_ en sait : les écrans, les prix, les chronomètres, les coordonnées des joueur·euses, les réglages… Avant un export TRF (ou _Papi_), une fenêtre vous le rappelle :

![L'avertissement affiché avant un export TRF](/assets/images/tournament-io/data-loss-window.fr.webp){: .window}

- **Exporter l'évènement (format SCE)** exporte à la place tout l'évènement, avec toutes ses données (voir [plus bas](#exporting-and-importing-an-event)) : utilisez-le pour déplacer l'évènement ou en garder une copie.
- **Exporter les joueur·euses (format CSV)** exporte les joueur·euses du tournoi, avec toutes leurs données.
- **Exporter le tournoi (format …)** télécharge le fichier TRF : utilisez-le pour envoyer les résultats.

---

## Importer un tournoi {#importing-a-tournament}

Un tournoi commencé dans un autre logiciel peut être poursuivi dans _Sharly Chess_ à partir de son fichier TRF. Dans l'onglet **Tournois** :

- **Importer un tournoi** › **Fichier TRF** crée un nouveau tournoi à partir du fichier ;
- **Actions** › **Importer** › **Fichier TRF**, sur un tournoi qui n'a pas encore commencé, remplace ses joueur·euses par celles et ceux du fichier. Une case à cocher vous demande alors de confirmer que ses joueur·euses seront supprimé·es.

![La fenêtre Importer un fichier TRF](/assets/images/tournament-io/trf-import-window.fr.webp){: .window}

- **Fichier** : un fichier `.trf`, au format TRF06, TRF16 ou TRF26. La version est reconnue automatiquement.
- **Elo** : la cadence des classements du fichier (Standard, Rapide ou Blitz), qui devient celle du tournoi.

Dès que le fichier est choisi, il est lu et vérifié, et la fenêtre indique ce qu'elle va faire :

- un message rouge explique une erreur qui empêche l'import, comme une fédération inconnue, un·e joueur·euse en double, ou un système d'appariement que _Sharly Chess_ ne sait pas reproduire ;
- un message jaune liste ce qui a été complété pour un fichier plus ancien (TRF06 ou TRF16), auquel manquent certaines données du TRF26 : le système d'appariement, les départages, le sens des byes… Vérifiez ces hypothèses, et corrigez le tournoi après l'import si besoin ;
- le même message liste ce que contient le fichier mais que _Sharly Chess_ n'importera pas, comme des départages inconnus.

L'import reprend les dates, les rondes, le système d'appariement, les départages, l'accélération et les appariements interdits du tournoi, les joueur·euses avec leurs classements, et tous les appariements et résultats, byes et forfaits compris. Le pointage des joueur·euses n'est pas importé. Un tournoi importé est en [mode FIDE]({% link docs/running-an-event/fide-mode.fr.md %}), et une [sauvegarde]({% link docs/running-an-event/backups.fr.md %}) est prise avant l'import.

Un fichier TRF par équipes ne peut être importé que dans un évènement par équipes, et un fichier individuel que dans un évènement individuel.

### La vérification des appariements {#the-pairing-check}

Après l'import, _Sharly Chess_ apparie de nouveau chaque ronde importée avec son propre moteur d'appariement, et compare le résultat avec les appariements du fichier. Quand ils diffèrent, une fenêtre affiche, pour chaque ronde, les paires qui diffèrent :

![Des appariements importés différents de ceux du moteur d'appariement](/assets/images/tournament-io/imported-pairings.fr.webp){: .window .wide}

Une différence n'est pas toujours une erreur : l'arbitre a pu apparier un·e retardataire à la main, ou l'autre logiciel appliquer les règles autrement. C'est toutefois une atteinte à l'intégrité des appariements : elle est enregistrée, et consignée dans le TRF du tournoi. **Conserver le tournoi** pour le poursuivre, ou **Supprimer le tournoi…** pour importer un fichier corrigé.

Quand un fichier plus ancien a dû être complété, la fenêtre liste aussi les hypothèses faites, car une hypothèse erronée, comme un mauvais système d'appariement, peut faire différer une ronde.

Les [plugins]({% link docs/plugins/index.fr.md %}) peuvent ajouter leurs propres imports, comme **Fichier Papi** avec le [plugin FFE]({% link docs/plugins/france/ffe.fr.md %}), et **ChessEvent** avec le [plugin ChessEvent]({% link docs/plugins/france/chessevent.fr.md %}). Ceux-ci ne font pas la vérification des appariements.

---

## Exporter et importer un évènement {#exporting-and-importing-an-event}

Le format SCE (**S**harly **C**hess **E**vent) contient tout un évènement : ses tournois, joueur·euses, appariements, écrans, prix, chronomètres et réglages. C'est le format à utiliser pour déplacer un évènement sur un autre ordinateur, le confier à un·e autre arbitre, ou en garder une copie.

### Exporter un évènement {#exporting-an-event}

Cliquez sur **Exporter** sur la carte de l'évènement, sur la page d'accueil, ou dans la fenêtre de configuration de l'évènement, ou sur **Exporter l'évènement (format SCE)** dans l'[avertissement de perte de données](#the-data-loss-warning).

![La fenêtre Export d'évènement](/assets/images/tournament-io/event-export-window.fr.webp){: .window}

| Option | Quand elle est désactivée |
|---|---|
| **Inclure les joueur·euses** | Les joueur·euses (et les équipes) sont laissé·es de côté, avec les appariements et le journal, qui les nomme : seuls les tournois et les réglages sont exportés. Activée par défaut. |
| **Inclure les données privées des joueur·euses (mél, tél, etc.)** | Les adresses mél et les numéros de téléphone des joueur·euses sont laissés de côté. Désactivée par défaut. |
| **Inclure les identifiants et mots de passe nécessaires à la mise en ligne des résultats** | Les connexions aux sites où les résultats sont mis en ligne (_FFE_, _Chess-Results_, _ChessEvent_, _Sharly-Chess.com_, votre propre serveur) sont laissées de côté, pour que la personne qui reçoit le fichier ne puisse pas mettre en ligne en votre nom. Désactivée par défaut. |
| **Inclure le journal (ce qui a été fait, quand et par qui)** | Le [journal]({% link docs/running-an-event/fide-mode.fr.md %}#le-journal) est laissé de côté. Activée par défaut. |

Les étiquettes de l'évènement ne sont jamais exportées. Le fichier porte le nom de l'évènement : `<identifiant de l'évènement>.sce`.

### Importer un évènement {#importing-an-event}

Sur la page d'accueil, choisissez **Créer un évènement** › **Importer un fichier SCE**, puis le fichier. L'évènement est ajouté à vos évènements : il n'en remplace jamais un existant. Son identifiant est tiré du nom du fichier ; si un évènement l'a déjà, l'évènement importé en reçoit un nouveau, comme `mon-evenement-2`.

Les plugins que l'évènement utilise sont activés si besoin, et un évènement créé avec une version plus récente de _Sharly Chess_ ne peut pas être importé avant la mise à jour.

{: .tip }
> :point_right: Pour commencer une nouvelle édition d'un évènement sur le même ordinateur, **Dupliquez**-le plutôt que de l'exporter puis l'importer : le duplicata peut garder les joueur·euses, et décaler toutes les dates à la nouvelle date de début.

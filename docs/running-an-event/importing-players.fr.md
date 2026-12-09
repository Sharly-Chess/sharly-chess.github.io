---
layout: page
title: Importer et exporter des joueur·euses
permalink: /importer-des-joueureuses/
page_id: importing-players
parent: Gérer les joueur·euses
grand_parent: Gérer un événement
nav_order: 10
---

# Importer et exporter des joueur·euses

Le bouton **Importer** de l'onglet **Joueur·euses** ajoute d'un coup à un tournoi les joueur·euses d'un fichier CSV. Il y a deux façons très différentes d'importer un fichier, et bien choisir compte :

| | [Un fichier de joueur·euses](#importing-a-file-of-players) | [Un fichier d'identifiants](#importing-players-by-identifier) |
|---|---|---|
| **Ce que contient le fichier** | Les informations des joueur·euses : nom, prénom, date de naissance, club, classements… | Seulement les identifiants _FIDE_ ou nationaux des joueur·euses. |
| **D'où viennent les données** | Du fichier, prises telles quelles. | D'une [source de données]({% link docs/player-databases/index.fr.md %}) : la base _FIDE_ ou une base nationale. |
| **Joueur·euses importables** | Tou·tes les joueur·euses. | Seulement les joueur·euses trouvé·es dans la source de données. |
| **À utiliser pour** | Une liste d'inscriptions venant d'un formulaire, d'un tableur ou d'un autre logiciel. | Une liste d'identifiants, quand tou·tes les joueur·euses sont dans la base. |

Cette page ne concerne que les joueur·euses : l'import d'un tournoi complet (fichier TRF ou _Papi_) se fait depuis l'onglet **Tournois**, et celui d'un évènement complet depuis la page d'accueil.

---

## La fenêtre d'import {#the-import-window}

Dans l'onglet **Joueur·euses**, cliquez sur **Importer**.

![La fenêtre d'import de joueur·euses](/assets/images/players-import/import-window.fr.webp){: .window}

- **Tournoi** : le tournoi auquel les joueur·euses sont ajouté·es. Il n'est pas demandé quand l'évènement n'a qu'un tournoi, ni dans un évènement par équipes, où le fichier donne l'équipe de chaque joueur·euse.
- **Fichier CSV** : le fichier à importer. Seuls les fichiers CSV peuvent être importés : enregistrez d'abord un tableur au format CSV. Le séparateur (virgule, point-virgule…) et l'encodage sont reconnus automatiquement.
- **Récupérer depuis une source de données** : pour importer [par identifiant](#importing-players-by-identifier).
- **Supprimer les joueur·euses existant·es** : supprime les joueur·euses du tournoi avant l'import, pour importer de nouveau un fichier corrigé. Impossible une fois le tournoi commencé.
- **Colonnes** : combien de colonnes sont **obligatoires**, **facultatives** et **informatives**. Survolez les icônes <i class="bi-info-circle-fill"></i> pour voir leurs noms ; ils changent quand vous récupérez depuis une source de données.

**Importer** lit le fichier et affiche un aperçu avant d'ajouter quoi que ce soit.

### L'aperçu {#the-preview}

![L'aperçu d'un import](/assets/images/players-import/import-preview.fr.webp)

Chaque ligne du fichier est une ligne du tableau :

- les lignes qui peuvent être importées sont cochées : décochez celles que vous ne voulez pas ;
- les lignes qui comportent une erreur sont marquées <i class="bi-exclamation-triangle-fill" style="color: #dc3545;"></i> et ne peuvent pas être importées. La valeur erronée est encadrée en rouge : survolez-la pour lire l'erreur ;
- **Lignes valides** et **Lignes invalides** affichent ou masquent chaque type de ligne, pour ne revoir que les erreurs ; quand le tournoi a déjà des joueur·euses, **Joueur·euses existant·es** affiche ou masque les lignes des joueur·euses qui y sont déjà.

Une ligne est refusée, entre autres, quand le·la joueur·euse est **déjà dans le tournoi**, ou figure deux fois dans le fichier : deux joueur·euses sont les mêmes quand ils ou elles ont le même identifiant _FIDE_, le même identifiant national, ou les mêmes nom, prénom et date de naissance. L'import ne met jamais à jour les joueur·euses déjà dans le tournoi : utilisez pour cela le [menu **Mettre à jour**](#checking-the-players-against-a-data-source).

Les colonnes que l'import ne connaît pas sont ignorées, et comptées au-dessus du tableau. Corrigez le fichier et importez-le de nouveau, ou cliquez sur **Importer** pour ajouter les lignes cochées.

---

## Importer un fichier de joueur·euses {#importing-a-file-of-players}

Quand **Récupérer depuis une source de données** est désactivé, les données de chaque ligne sont prises telles qu'elles sont dans le fichier.

La première ligne du fichier doit contenir le nom des colonnes, exactement comme ci-dessous : en minuscules, en anglais, quelle que soit la langue de _Sharly Chess_. Seule `last_name` est obligatoire.

| Colonne | Contenu |
|---|---|
| `last_name` | Le nom. **Obligatoire.** |
| `first_name` | Le prénom. |
| `title` | GM, IM, FM ou CM, ou un titre féminin (WGM, WIM, WFM, WCM). |
| `women_title` | WGM, WIM, WFM ou WCM. |
| `date_of_birth` | La date de naissance, dans le **format de date** choisi dans les [paramètres]({% link docs/getting-started/accessing-ui.fr.md %}) (AAAA-MM-JJ par défaut). |
| `year_of_birth` | L'année de naissance, quand la date n'est pas connue. |
| `gender` | M, ou W (ou F) pour les femmes. |
| `federation` | Le code _FIDE_ à trois lettres de la fédération (FRA, NED, ENG…). Quand la colonne est présente, chaque ligne doit en avoir un. |
| `club` | Le club. |
| `fide_id` | L'identifiant _FIDE_. |
| `national_id` | L'identifiant national (le numéro de licence en France). |
| `mail`, `phone` | L'adresse mél et le téléphone du·de la joueur·euse. |
| `owed`, `paid` | Le droit d'inscription dû et payé. |
| `check_in` | 1 pour un·e joueur·euse présent·e (voir [Le processus de pointage]({% link docs/running-an-event/check-in-process.fr.md %})). |
| `comment` | Un commentaire. |
| `standard_f`, `standard_n`, `standard_e` | Le classement lent : _FIDE_ (`f`), national (`n`) ou estimé (`e`). |
| `rapid_f`, `rapid_n`, `rapid_e`, `blitz_f`, `blitz_n`, `blitz_e` | Les classements rapide et blitz, de la même façon. |
| `rating`, `rating_type` | Un seul classement, pour la cadence du tournoi, et son type : F (_FIDE_), N (national) ou E (estimé). Donnez toujours `rating_type` avec `rating`. |
| `team` | _Évènements par équipes seulement._ Le nom de l'équipe du·de la joueur·euse, créée si elle n'existe pas encore. |

Les [plugins]({% link docs/plugins/index.fr.md %}) ajoutent leurs propres colonnes, comme `ffe_licence` et `ffe_league` avec le [plugin FFE]({% link docs/plugins/france/ffe.fr.md %}). La liste exacte est dans les infobulles de la ligne **Colonnes**.

{: .tip }
> :point_right: Le plus simple pour obtenir un fichier au bon format est d'[exporter](#exporting-players) les joueur·euses d'un évènement en CSV : sa première ligne contient le nom de toutes les colonnes, et le fichier peut être importé de nouveau.

### Puis vérifier les joueur·euses avec une source de données {#checking-the-players-against-a-data-source}

Un fichier de joueur·euses ne vaut que ce que valent les données qu'on y a tapées : noms orthographiés autrement, clubs périmés, titres manquants. Une fois le fichier importé, la procédure recommandée est de **vérifier les joueur·euses avec une source de données**, depuis le menu **Mettre à jour** de l'onglet **Joueur·euses** :

![Le menu Mettre à jour de l'onglet Joueur·euses](/assets/images/players-import/update-menu.fr.webp){: .window}

- **Données des joueur·euses depuis :** une source de données compare les joueur·euses avec cette source, **à partir de leurs identifiants** : la base _FIDE_ par `fide_id`, une base nationale par `national_id`. Elle corrige le nom, le titre, le genre, la fédération, le club… des joueur·euses qu'elle trouve.
- **Classements des joueur·euses** vérifie leurs classements avec les listes (voir [Classements]({% link docs/running-an-event/ratings.fr.md %}#vérifier-les-classements-avec-les-listes)).

Les différences trouvées sont listées pour que vous les acceptiez ou les refusiez avant toute modification (voir [Mettre à jour les joueur·euses depuis les bases récentes]({% link docs/running-an-event/managing-players.fr.md %}#updating-players-from-the-latest-databases)). Cela ne fonctionne que pour les joueur·euses dont l'identifiant est dans le fichier : ajoutez la colonne `fide_id` ou `national_id` chaque fois que possible.

---

## Importer des joueur·euses par identifiant {#importing-players-by-identifier}

Quand **Récupérer depuis une source de données** est activé, choisissez la **Source de données** : la **Base de données FIDE**, ou une base nationale installée avec les [sources de données]({% link docs/player-databases/index.fr.md %}). Le fichier n'a alors besoin que de **l'identifiant de chaque joueur·euse** :

- `fide_id` pour la base _FIDE_ ;
- `national_id` pour une base nationale (le numéro de licence pour la _FFE_).

Chaque joueur·euse est recherché·e dans la source de données, et son nom, sa date de naissance, son genre, sa fédération, son titre, son club et ses classements en sont tirés.

![La fenêtre d'import, en récupérant depuis la base FIDE](/assets/images/players-import/import-window-by-id.fr.webp){: .window}

{: .warning }
> :warning: Seul·es les joueur·euses **trouvé·es dans la source de données** peuvent être importé·es ainsi : une ligne dont l'identifiant n'est pas dans la base est refusée avec **Valeur non trouvée dans la source de données.** Vérifiez que la base est installée et à jour, et importez les autres joueur·euses avec un [fichier de joueur·euses](#importing-a-file-of-players).

L'aperçu affiche, pour chaque ligne, le·la **Joueur·euse importé·e** trouvé·e dans la source de données :

![L'aperçu d'un import par identifiant](/assets/images/players-import/import-preview-by-id.fr.webp)

Les colonnes que fournit la source de données, comme le nom, sont **informatives** : elles ne sont pas importées, mais comparées avec la source de données, et encadrées en orange quand elles diffèrent, ce qui aide à repérer un identifiant erroné. Les autres colonnes, comme `mail`, `phone`, `owed`, `paid`, `check_in` et `comment`, ou `team` dans un évènement par équipes, sont importées depuis le fichier comme d'habitude.

---

## Exporter des joueur·euses {#exporting-players}

**Actions** › **Exporter**, dans l'onglet **Joueur·euses**, télécharge les joueur·euses affiché·es dans le tableau, tous tournois confondus : filtrez ou cherchez d'abord dans le tableau pour n'en exporter qu'une partie.

| Format | Contenu |
|---|---|
| **Format CSV**, **Format ODS**, **Format XLSX** | Toutes les colonnes du [fichier de joueur·euses](#importing-a-file-of-players), avec le tournoi de chaque joueur·euse. Le fichier CSV peut être importé de nouveau. |
| **Contact (vCards)** | Le nom, le club, le téléphone et le mél de chaque joueur·euse, pour les ajouter à un carnet d'adresses. Les joueur·euses sans téléphone ni mél sont laissé·es de côté. |

{: .note }
> :information_source: Un fichier CSV exporté est importé de nouveau avec les dates lues dans le format de date actuel, et la colonne `tournament` est ignorée : les joueur·euses vont dans le tournoi choisi dans la fenêtre d'import.

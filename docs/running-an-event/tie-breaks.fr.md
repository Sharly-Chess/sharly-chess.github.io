---
layout: page
title: Départages
permalink: /departages/
page_id: tie-breaks
parent: Règles et classements
nav_order: 200
---

# Départages

Les départages classent les joueur·euses, ou les équipes, qui terminent avec le même score. _Sharly Chess_ les calcule comme le décrit le règlement des départages de la _FIDE_ (C.07), y compris le traitement des byes, des forfaits et des abandons, et les affiche dans le classement, sur les documents et sur les écrans.

Les départages d'un tournoi par équipes se règlent dans la même fenêtre ; la section [Les départages par équipes](#team-tie-breaks) liste ceux qui sont propres aux équipes.

{: .warning }
> :warning: Définissez les départages avant le début du tournoi : le règlement _FIDE_ impose qu'ils soient publiés à l'avance. Un nouveau tournoi n'a que les points comme critère, et _Sharly Chess_ vous le rappelle au moment d'apparier la première ronde.

---

## La fenêtre Départages {#the-tie-breaks-window}

Dans l'onglet **Tournois**, la ligne **Départages** de chaque tournoi affiche ses départages. Le bouton <i class="bi-gear"></i> à côté ouvre la fenêtre **Départages**.

![La fenêtre Départages](/assets/images/tie-breaks/tie-breaks-window.fr.webp){: .window}

La liste contient les **critères de classement**, dans l'ordre : les joueur·euses sont classé·es sur le premier critère, puis, à égalité, sur le deuxième, et ainsi de suite. **PTS - Points** vient normalement en premier ; un critère placé au-dessus passerait avant le score.

- **Ajouter un départage** ajoute un départage en fin de liste.
- Faites glisser un départage par sa poignée <i class="bi-grip-horizontal"></i> pour le déplacer.
- Le bouton <i class="bi-pencil"></i> modifie les options d'un départage, et le bouton <i class="bi-trash"></i> le supprime. Le tournoi doit garder au moins un critère.
- La **Confrontation directe** peut être utilisée plusieurs fois, par exemple juste après les points et de nouveau plus bas : son bouton <i class="bi-copy"></i> la duplique.
- L'icône <i class="bi-info-circle-fill"></i> de chaque départage explique comment il est calculé.

Un <i class="bi-exclamation-triangle-fill" style="color: #dc3545;"></i> rouge signale un départage qui ne peut pas être utilisé dans ce tournoi, et qui est ignoré dans le classement ; survolez-le pour lire pourquoi. Un <i class="bi-exclamation-triangle-fill" style="color: #ffc107;"></i> orange signale un départage qui fonctionne mais n'est pas recommandé ici, par exemple un départage sur le classement Elo avec des joueur·euses dont le classement est estimé.

### Les ensembles de départages {#tie-break-sets}

**Appliquer un ensemble de départages** remplace toute la liste par un ensemble tout prêt :

- les ensembles **Système**, recommandés pour le système d'appariement du tournoi (voir [plus bas](#the-recommended-sets)) ;
- vos ensembles **Personnalisés** ;
- les départages des autres **Tournois de l'évènement** qui utilisent le même système d'appariement, pour donner les mêmes départages à toutes les sections.

Un ensemble qui ne peut pas être utilisé dans ce tournoi est grisé, et indique pourquoi au survol.

Pour réutiliser votre propre liste dans d'autres tournois, ouvrez **Ensembles personnalisés**, tapez un nom dans **Enregistrer les départages actuels comme ensemble personnalisé**, puis cliquez sur **Enregistrer**. Les ensembles personnalisés sont conservés pour chaque système d'appariement, et proposés dans tous vos évènements. **Gérer les ensembles personnalisés** les liste, et supprime ceux dont vous n'avez plus besoin.

---

## Choisir un départage {#choosing-a-tie-break}

**Ajouter un départage** ouvre une fenêtre où vous choisissez le **Type** du départage, puis ses options. Seuls les départages adaptés au système d'appariement du tournoi sont proposés : les départages Buchholz ne sont pas proposés dans les toutes-rondes, et le système Koya ne l'est pas dans les tournois suisses.

![Modifier un départage](/assets/images/tie-breaks/tie-break-form.fr.webp){: .window}

**Créer et ajouter à nouveau**, dans le menu du bouton **Créer**, garde la fenêtre ouverte pour ajouter le départage suivant.

### Historique du·de la joueur·euse {#players-record}

| Départage | Ce qu'il compte |
|---|---|
| **WIN** - Nombre de victoires | Les rondes où le·la joueur·euse a marqué les points d'une victoire, jouée ou non. |
| **WON** - Nombre de parties gagnées | Les parties gagnées sur l'échiquier. |
| **BPG** - Nombre de parties jouées avec les Noirs | Les parties jouées sur l'échiquier avec les Noirs. |
| **BWG** - Nombre de parties gagnées avec les Noirs | Les parties gagnées sur l'échiquier avec les Noirs. |
| **PS** - Scores cumulés | La somme des scores du·de la joueur·euse après chaque ronde. |
| **REP** - Rondes désigné comme jouant | Les rondes où le·la joueur·euse n'a pas pris de bye et n'a pas perdu par forfait. |
| **STD** - Points standards | Les points comptés 1, ½, 0, pour un tournoi qui compte autrement les victoires et les nulles. |
| **TPN** - Numéro d'appariement | Les numéros d'appariement, du plus petit au plus grand. |
| **KA** - Kashdan | 4 points pour une victoire, 2 pour une nulle, 1 pour une défaite et 0 pour une partie non jouée (_US Chess_). |

### Historique des adversaires {#opponents-records}

| Départage | Ce qu'il compte |
|---|---|
| **BH** - Buchholz | La somme des scores des adversaires du·de la joueur·euse. _Pas dans les toutes-rondes._ |
| **FB** - Fore Buchholz | Le Buchholz, en comptant toutes les parties de la dernière ronde comme nulles, pour qu'il soit connu avant la fin de la dernière ronde. _Pas dans les toutes-rondes._ |
| **SOB** - Somme des Buchholz | La somme des Buchholz des adversaires rencontré·es sur l'échiquier. _Pas dans les toutes-rondes._ |
| **AOB** - Moyenne du Buchholz des adversaires | Le Buchholz moyen des adversaires rencontré·es sur l'échiquier. _Pas dans les toutes-rondes._ |
| **SB** - Sonneborn-Berger | Le score de chaque adversaire, multiplié par les points marqués contre lui ou elle. |
| **KS** - Système Koya | Les points marqués contre les joueur·euses qui ont fait au moins la moitié du score maximal. _Pas dans les tournois suisses._ |

### Classements {#ratings}

| Départage | Ce qu'il compte |
|---|---|
| **ARO** - Moyenne des classements des adversaires | Le classement Elo moyen des adversaires rencontré·es sur l'échiquier. |
| **TPR** - Performance | La performance du·de la joueur·euse. |
| **APRO** - Moyenne des performances des adversaires | La performance moyenne des adversaires rencontré·es sur l'échiquier. |
| **PTP** - Performance parfaite | Le plus petit classement pour lequel le score attendu du·de la joueur·euse atteindrait son score réel. |
| **APPO** - Moyenne des performances parfaites des adversaires | La performance parfaite moyenne des adversaires rencontré·es sur l'échiquier. |
| **RTNG** - Elo | Les classements Elo des joueur·euses, du plus fort au plus faible. |

### Autres {#others}

| Départage | Ce qu'il compte |
|---|---|
| **DE** - Confrontation directe | Les résultats des parties entre les joueur·euses à égalité. |
| **MAN** - Manuel | L'ordre que vous fixez à la main, une fois le tournoi terminé (voir [Le départage manuel](#the-manual-tie-break)). |

Les [plugins]({% link docs/plugins/index.fr.md %}) peuvent ajouter leurs propres départages. Le [plugin FFE]({% link docs/plugins/france/ffe.fr.md %}), par exemple, ajoute les départages Buchholz, performance, somme des Buchholz et Kashdan tels que les calcule _Papi_, marqués **(PAPI)**.

{: .note }
> :information_source: Dans un tournoi [Keizer]({% link docs/running-an-event/keizer.fr.md %}), les départages fondés sur les scores ne sont pas proposés. Dans un [système coupe]({% link docs/running-an-event/knockout.fr.md %}), la fenêtre définit à la place les **Départages de qualification**, qui décident qui se qualifie quand un match est à égalité ; le classement suit le tour atteint par chaque joueur·euse.

---

## Les options {#options}

Les options proposées dépendent du départage. Le nom et l'acronyme du départage indiquent les options choisies : **BH/C1** est le Buchholz tronqué de la plus faible valeur, **BH/M1/P** le Buchholz médian qui compte les forfaits comme joués.

| Option | Effet | Départages |
|---|---|---|
| **Élaguer des valeurs** | **Tronqué 1** ou **Tronqué 2** retire la ou les deux valeurs les moins significatives ; **Médian 1** ou **Médian 2** retire aussi les plus significatives. Pour les scores cumulés, l'élagage retire les premières rondes. | BH, FB, ARO (tronqué et médian) ; SB, PS (tronqué) |
| **Forfaits joués** | Compte les parties gagnées ou perdues par forfait comme jouées contre l'adversaire prévu. Toujours activé dans les toutes-rondes. | BH, FB, SB, DE |
| **Utiliser le Fore Buchholz** | Calcule le Buchholz des adversaires comme un Fore Buchholz. | SOB, AOB |
| **Ajustement de la limite** | Déplace la limite du système Koya vers le haut ou vers le bas, en demi-points, à partir de 50 % du score maximal. | KS |
| **Inverser l'ordre** | Classe en premier les numéros d'appariement les plus grands, ou les classements les plus faibles. | TPN, RTNG |
| **Joueur·euses non classé·es** | Le classement donné aux joueur·euses qui n'ont ni classement _FIDE_ ni classement national : leur **Elo estimé**, ou un **Elo fixe** (1400 par défaut). | Départages sur le classement |
| **Estimation expliquée dans le règlement** | Confirme que le règlement du tournoi indique comment les joueur·euses non classé·es sont estimé·es. | Départages sur le classement |

### Les joueur·euses non classé·es et les départages sur le classement {#unrated-players-and-rating-tie-breaks}

![Un départage sur le classement](/assets/images/tie-breaks/rating-tie-break.fr.webp){: .window}

Le règlement _FIDE_ n'autorise les départages sur le classement avec des joueur·euses non classé·es que si le règlement du tournoi indique comment ils ou elles sont estimé·es. Tant que le tournoi a des joueur·euses non classé·es, un départage sur le classement est donc ignoré, jusqu'à ce que vous activiez **Estimation expliquée dans le règlement**, ou, avec un Elo fixe, que vous confirmiez que le règlement leur donne ce classement. Les joueur·euses sans classement ni estimation ne peuvent être compté·es qu'avec un Elo fixe.

Quand le tournoi est déclaré à la _FIDE_ sur plusieurs [périodes de classement]({% link docs/running-an-event/rating-periods.fr.md %}), la fenêtre propose **Classement utilisé par les départages** : le **Premier classement** de chaque joueur·euse (par défaut, comme le recommande la _FIDE_), le classement de **La période de chaque partie**, ou celui d'une période.

---

## Les byes, les forfaits et les abandons {#byes-forfeits-and-withdrawals}

Les parties non jouées sont traitées comme le décrit le règlement _FIDE_, sans aucun réglage :

- une partie non jouée compte, dans le Buchholz du·de la joueur·euse, contre un adversaire virtuel ayant son propre score ;
- les élagages retirent d'abord les parties non jouées volontairement ;
- les joueur·euses retiré·es du classement parce qu'ils ou elles ont joué moins de la moitié de leurs parties (règle _FIDE_ 6.6) sont exclu·es de tous les départages.

Les départages calculés selon les règles en vigueur jusqu'en mars 2026 sont signalés comme obsolètes : ils gardent leurs valeurs, mais ne peuvent plus être créés ni modifiés.

---

## Les ensembles recommandés {#the-recommended-sets}

| Ensemble | Départages |
|---|---|
| **Recommendation Sharly Chess** (suisse) | PTS, BH/C1, DE, BH, SB, WIN |
| **Recommendation FIDE (2019)** (suisse) | PTS, BH/C1, BH, SB, PS, DE, WIN, BWG |
| **Recommendation FIDE - Non classé·es (2019)** (suisse) | PTS, BH/C1, BH, DE, ARO, WIN, BWG, BPG, SB |
| **Recommendation FIDE (2019)** (toutes-rondes) | PTS, DE, WIN, SB, KS |

Les plugins peuvent ajouter leurs propres ensembles, comme ceux des championnats de France jeunes avec le plugin FFE.

---

## Les départages par équipes {#team-tie-breaks}

À égalité de score principal, _Sharly Chess_ applique les départages que vous avez
configurés, dans l'ordre choisi. Deux familles sont disponibles.

**Départages spécifiques aux équipes :**

- **Points de match vs points de partie** — le score secondaire (celui qui n'est
  pas principal). Disponible uniquement sur les systèmes ayant des points de match.
- **Sonneborn‑Berger étendu** — un Sonneborn‑Berger pondéré par les scores des
  adversaires, en quatre variantes selon que l'on utilise les points de match ou de
  partie pour son propre résultat et pour la pondération.
- **Scores + force du calendrier (SSSC)** — combine le score d'une équipe et la
  force de son calendrier.
- **Confrontation directe étendue** — les résultats entre les équipes à égalité.
- **Nombre d'échiquiers** — pour chaque échiquier, son numéro multiplié par les
  points de partie qui y ont été marqués, le tout additionné : plus c'est bas,
  mieux c'est. Il récompense les points marqués sur les premiers échiquiers.
- **Résultats des premiers échiquiers** — les points de partie marqués à
  l'échiquier 1, puis à l'échiquier 2 en cas d'égalité, et ainsi de suite.
- **Élimination du dernier échiquier** — les points de partie marqués sur tous
  les échiquiers, puis sans le dernier en cas d'égalité, puis sans les deux
  derniers, et ainsi de suite.

Ces trois départages comptent les points marqués à chaque échiquier sur tout le
tournoi, quel que soit le·la joueur·euse qui y a joué. Ce sont les départages de
qualification d'une [coupe par équipes]({% link docs/running-an-event/knockout.fr.md %}),
et ils peuvent suivre la confrontation directe étendue dans un suisse ou un
toutes‑rondes, comme le prévoient les règlements _FIDE_.

**Départages standards** — beaucoup des départages individuels s'appliquent aussi
aux équipes : Buchholz (et ses variantes), Sonneborn‑Berger, Koya, confrontation
directe, scores progressifs, et d'autres.

{: .note }

> :information_source: Les départages pertinents dépendent du système : ceux qui
> font référence aux points de match (comme _Points de match vs points de partie_)
> ne sont proposés que là où les points de match existent — donc pas pour le Molter.

---

## Le départage manuel {#the-manual-tie-break}

Avec **MAN - Manuel** dans la liste, les joueur·euses encore à égalité sur tous les critères placés au-dessus peuvent être ordonné·es à la main une fois le tournoi terminé : dans l'onglet **Appariements**, choisissez **Classement** à la fin de la liste des rondes, puis faites glisser les joueur·euses à égalité dans l'ordre voulu (voir [Le classement]({% link docs/running-an-event/managing-pairings.fr.md %}#the-ranking)). Utilisez-le pour un barrage, ou pour un tirage au sort. **Réinitialiser le départage manuel** les remet en place.

Dans le classement, les colonnes **Manuel** et **Confrontation directe** indiquent de combien de places chaque joueur·euse s'est déplacé·e : ▲ vers le haut, ▼ vers le bas.

---

## Une fois le tournoi commencé {#once-the-tournament-has-started}

En [mode FIDE]({% link docs/running-an-event/fide-mode.fr.md %}), les départages sont figés une fois la première ronde appariée. **Modifier les départages…** les déverrouille après deux avertissements : la modification n'est pas conforme au règlement _FIDE_, et elle est inscrite dans le TRF du tournoi, avec la ronde et la liste précédente.

![Modifier les départages après le début, en mode FIDE](/assets/images/tie-breaks/tie-breaks-locked.fr.webp){: .window}

Un instantané du tournoi est pris avant la modification, et la modification est inscrite dans le [journal]({% link docs/running-an-event/journal.fr.md %}). La fenêtre se verrouille de nouveau à sa prochaine ouverture.

---

## Dans le classement, les documents et les écrans {#in-the-ranking-documents-and-screens}

Le classement, les classements imprimés et les grilles américaines ont une colonne par critère, avec son acronyme en en-tête ; survolez-le pour lire le nom complet. Sur les [écrans de classement]({% link docs/screens/screens.fr.md %}#columns-displayed) et les documents, **Premier départage** et **Autres départages** masquent les colonnes des départages pour gagner de la place.

Certains sites affichent moins de départages que _Sharly Chess_ : _Chess-Results_ affiche les six premiers, et le site de la _FFE_ ceux que connaît _Papi_. Le tournoi affiche alors un avertissement, mais l'ordre du classement reste le même.

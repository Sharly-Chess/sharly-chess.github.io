---
layout: page
title: Byes, absences et retards
permalink: /byes-absences-et-retards/
page_id: byes-and-late-arrivals
parent: L'onglet Appariements
grand_parent: Événements individuels
nav_order: 30
---

# Byes, absences et retards

Les joueur·euses ne jouent pas toutes et tous chaque ronde : certain·es demandent un bye, d'autres ne se présentent pas, arrivent après l'appariement de la ronde, ou quittent le tournoi. Cette page décrit comment les gérer dans l'[onglet Appariements]({% link docs/running-an-event/managing-pairings.fr.md %}).

---

## Les forfaits et les byes {#the-kinds-of-bye}

| Dans _Sharly Chess_ | Points | Quand |
|---|---|---|
| **Forfait** (bye à zéro point) | 0 | Le·la joueur·euse n'est pas apparié·e à cette ronde, par exemple parce qu'il ou elle est absent·e. |
| **Bye** (bye à un demi-point) | ½ | Le·la joueur·euse a demandé à ne pas être apparié·e à cette ronde. Le tournoi fixe combien un·e joueur·euse peut en prendre, et à quelles rondes (voir [Gérer les tournois]({% link docs/running-an-event/managing-tournaments.fr.md %})). |
| **Exempt** (bye attribué par l'appariement) | Fixé par le tournoi, en général 1 | Donné par l'appariement au·à la joueur·euse restant quand le nombre de joueur·euses à apparier est impair. On ne peut l'être qu'une seule fois. |
| **Bye point entier** | 1 | Il n'est plus recommandé par la _FIDE_, et ne se donne que depuis l'historique du·de la joueur·euse. |

---

## Les joueur·euses qui ne sont pas sur un échiquier {#players-who-are-not-on-a-board}

Avant que la ronde ne soit appariée, et tant que des joueur·euses ne sont pas sur un échiquier, la colonne de gauche de l'onglet liste les joueur·euses **à apparier**, les **absent·es**, et celles et ceux qui ont un **forfait ou un bye**. Cliquez sur un·e joueur·euse pour ouvrir sa fenêtre :

![La fenêtre d'un·e joueur·euse à apparier](/assets/images/pairings/unpaired-player.fr.webp){: .window}

- **Marquer « Absent·e »** (ou **Marquer « Présent·e »**) : l'état de pointage du·de la joueur·euse. Les absent·es sont traité·es au moment de l'appariement de la ronde (voir [Les joueur·euses absent·es]({% link docs/running-an-event/pairing-a-round.fr.md %}#the-absent-players)).
- **Forfait** et **Bye** donnent au·à la joueur·euse un forfait ou un bye pour cette ronde. Un forfait ou un bye déjà donné s'annule avec **Annuler « Forfait »** ou **Annuler « Bye »**.
- **Apparier avec les BLANCS** ou **Apparier avec les NOIRS** place le·la joueur·euse sur un échiquier à la main (voir [Les retards](#late-arrivals)).

Quand le bouton **Bye** ne peut pas être utilisé, survolez-le pour lire pourquoi :

- la limite de byes du tournoi est atteinte pour ce·tte joueur·euse ;
- les byes ne sont pas permis lors des dernières rondes du tournoi ;
- le·la joueur·euse ne peut pas recevoir de bye (_FIDE_ C.05:6.7.4), comme indiqué dans sa fiche.

Le règlement _FIDE_ permet un bye par joueur·euse et par tournoi : en donner un second demande une confirmation.

---

## Les retards {#late-arrivals}

Un·e joueur·euse qui arrive après l'appariement de la ronde peut encore jouer, s'il y a un·e adversaire pour lui ou elle :

- **Le·la joueur·euse exempt·e** est l'adversaire tout trouvé : ouvrez la fenêtre du·de la retardataire, et choisissez **Apparier avec les NOIRS** (ou **avec les BLANCS**) **contre** ce·tte joueur·euse.

  ![Apparier un·e retardataire contre le·la joueur·euse exempt·e](/assets/images/pairings/late-arrival.fr.webp){: .window}

- **Sinon**, choisissez **Apparier avec les BLANCS** : le·la joueur·euse est placé·e sur un nouvel échiquier, **en attente d'adversaire**, jusqu'à ce qu'un·e autre retardataire soit apparié·e contre lui ou elle.

Si plusieurs joueur·euses restent à apparier, **Appariements complémentaires** les apparie entre eux (voir [Apparier les joueur·euses laissé·es de côté]({% link docs/running-an-event/pairing-a-round.fr.md %}#pairing-the-players-left-out)).

### En mode FIDE {#in-fide-mode}

En [mode FIDE]({% link docs/running-an-event/fide-mode.fr.md %}#appariement-manuel), la première modification des appariements de la ronde ouvre un **appariement manuel** de la ronde, après un avertissement :

![L'avertissement affiché avant de modifier les appariements à la main](/assets/images/pairings/manual-pairing-warning.fr.webp){: .window}

Tant que l'appariement manuel est en cours, un bandeau le signale, et la ronde suivante ne peut pas être appariée. Une fois vos modifications faites, cliquez sur **Valider les appariements**, dans le bandeau ; **Annuler la modification** remet les appariements tels qu'ils étaient.

![Le bandeau d'un appariement manuel en cours](/assets/images/pairings/manual-pairing.fr.webp)

Les appariements sont alors comparés à ceux du moteur d'appariement. Quand ils diffèrent, la fenêtre liste les joueur·euses dont l'adversaire ou la couleur a changé :

![Des appariements qui diffèrent de ceux du moteur](/assets/images/pairings/validate-pairings.fr.webp){: .window wide}

**Continuer**, puis **Valider quand même**, conserve vos appariements : la modification est consignée, et enregistrée dans le TRF du tournoi. Elle apparaît ensuite sous **Écarts** dans l'onglet.

---

## L'historique du·de la joueur·euse {#the-players-record}

Cliquez sur le nom d'un·e joueur·euse, sur un échiquier ou dans la colonne de gauche, pour ouvrir son **historique**.

![L'historique d'un·e joueur·euse](/assets/images/pairings/player-record.fr.webp){: .window wide}

L'historique donne, pour chaque ronde, le score du·de la joueur·euse, son résultat, sa couleur, son adversaire, la fédération et le classement de l'adversaire et, pour un·e joueur·euse classé·e, la **variation Elo** estimée, avec le nouveau classement _FIDE_ qu'elle donnerait en bas du tableau.

- **Les rondes pas encore appariées** ont chacune une liste, pour donner à l'avance un **Bye**, un **Forfait** ou un **Bye point entier**, par exemple quand un·e joueur·euse prévient dès le premier jour qu'il ou elle manquera la ronde 5. Le nombre de byes du·de la joueur·euse, et la limite du tournoi, sont indiqués sous le tableau.
- **Forfait définitif** retire le·la joueur·euse du tournoi : il ou elle reçoit un forfait pour chaque ronde suivante. Un·e joueur·euse qui a déclaré forfait définitif peut revenir avec **Retour au tournoi**, sauf à la dernière ronde.
- **Modifier joueur·euse** ouvre la fiche du·de la joueur·euse.

Pour modifier une ronde déjà appariée, revenez à cette ronde dans l'onglet Appariements, et utilisez les boutons à côté du nom du·de la joueur·euse.

### Les points de bonus et de pénalité {#bonus-and-penalty-points}

Le bouton **+/-** d'une ronde ouvre les **Points de bonus/pénalité** du·de la joueur·euse pour cette ronde : un nombre de **Points**, positif ou négatif, et un **Motif**.

Ces points comptent pour le classement du tournoi et sont utilisés par l'appariement. Ils ne changent pas les résultats des parties, qui sont transmis à la _FIDE_ tels qu'ils ont été joués.

---

## Les joueur·euses qui quittent le tournoi {#players-who-leave-the-tournament}

Un·e joueur·euse qui s'en va pour de bon peut déclarer forfait définitif :

- depuis la [fenêtre des absent·es]({% link docs/running-an-event/pairing-a-round.fr.md %}#the-absent-players), avec **Forfait définitif**, quand il ou elle ne se présente pas à une ronde ;
- depuis son historique, avec **Forfait définitif**, à tout moment.

Un·e joueur·euse en forfait définitif n'est plus apparié·e, et ses byes sont supprimés. S'il ou elle ne peut plus jouer la moitié des parties du tournoi, il ou elle est retiré·e du classement final, et ses parties ne comptent plus pour les autres (règle _FIDE_ 6.6).

Dans un toutes-rondes, un·e joueur·euse qui s'en va peut aussi être [remplacé·e par un·e nouvel·le venu·e]({% link docs/running-an-event/pairing-systems.fr.md %}#replacing-a-player), qui reprend sa place.

---
layout: page
title: Le processus de pointage
permalink: /pointage/
page_id: check-ins
parent: Gérer un événement
nav_order: 400
---

# Le processus de pointage

Le pointage indique à _Sharly Chess_ quels joueur·euses sont dans la salle avant l'appariement d'une ronde. Au moment de l'appariement, les joueur·euses qui ne se sont pas pointé·es ne sont pas apparié·es par surprise : _Sharly Chess_ demande quoi faire de chacun·e. Dans un évènement par équipes, ce sont les équipes qui sont pointées (voir [Dérouler les rondes par équipes]({% link docs/team-tournaments/running-team-rounds.fr.md %}#check-in)).

Les joueur·euses peuvent être pointé·es de plusieurs façons, utilisables ensemble :

- **à l'accueil**, depuis l'onglet **Joueur·euses** de l'interface d'administration, par vous ou par d'autres membres du [staff]({% link docs/network/staff.fr.md %}) sur leur propre ordinateur ;
- **sur un écran de pointage**, sur une tablette ou un ordinateur dans la salle, où les joueur·euses se pointent elles-mêmes et eux-mêmes, ou bien où des bénévoles les pointent pour se répartir le travail ;
- **en ligne**, depuis le téléphone des joueur·euses, pour un évènement lié à _Sharly-Chess.com_ (voir [Pointage en ligne]({% link docs/events/check-in.fr.md %})).

Un pointage fait à un endroit apparaît aussitôt partout ailleurs, sans recharger la page.

{: .tip }
> :point_right: Si vous disposez d'un vidéoprojecteur dans la salle, affichez un écran de pointage qui n'accepte pas la saisie : les joueur·euses voient d'un coup d'œil s'ils ou elles ont bien été pointé·es.

---

## Présent·e et absent·e {#present-and-absent}

Chaque joueur·euse a un état de pointage, affiché dans la colonne de pointage de l'onglet **Joueur·euses** :

{: .icon-list }
> - <i class="bi-check-circle-fill" style="color: #198754;"></i> **Présent·e** : le·la joueur·euse sera apparié·e.
> - <i class="bi-x-circle-fill" style="color: #dc3545;"></i> **Absent·e** : le·la joueur·euse ne sera pas apparié·e par défaut.
> - <i class="bi-circle-half"></i> <i class="bi-0-circle-fill"></i> <i class="bi-1-circle-fill"></i> **Bye**, **Forfait** ou **Bye point entier** : le·la joueur·euse a un bye ou un forfait pour la ronde suivante, et ne sera pas apparié·e.
> - <i class="bi-sign-stop"></i> **Forfait définitif** : le·la joueur·euse a quitté le tournoi.

L'état est conservé d'une ronde à l'autre : un·e joueur·euse pointé·e le premier jour reste présent·e pour les rondes suivantes, jusqu'à ce qu'il ou elle soit marqué·e absent·e.

Les joueur·euses ajouté·es avant l'appariement de la première ronde sont d'abord absent·es, puisqu'ils ou elles doivent encore se pointer. Celles et ceux ajouté·es une fois le tournoi commencé sont d'abord présent·es, pour être apparié·es à la ronde suivante.

---

## Pointer les joueur·euses à l'accueil {#checking-players-in-at-the-desk}

Dans l'onglet **Joueur·euses**, cliquez sur l'icône d'un·e joueur·euse dans la colonne de pointage pour le·la faire passer de **Présent·e** à **Absent·e**, et inversement.

![La colonne de pointage de l'onglet Joueur·euses](/assets/images/check-in/players-check-in.fr.webp){: .window .wide}

- Tapez un nom dans la zone de recherche pour trouver rapidement un·e joueur·euse.
- Le filtre de la colonne de pointage, dans son en-tête, n'affiche que les joueur·euses de certains états : par exemple les seul·es absent·es, pour voir qui manque encore.
- Cliquer sur l'icône d'un·e joueur·euse qui a un bye ou un forfait l'annule, et cliquer sur celle d'un·e joueur·euse en forfait définitif le·la fait revenir dans le tournoi, chaque fois après une confirmation.

Les joueur·euses peuvent aussi être marqué·es présent·es ou absent·es depuis l'[onglet Appariements]({% link docs/running-an-event/byes-and-late-arrivals.fr.md %}#players-who-are-not-on-a-board), avant l'appariement de la ronde.

---

## La fenêtre de pointage {#the-check-in-window}

Le bouton **Pointage**, en haut de l'onglet **Joueur·euses**, ouvre la fenêtre de pointage, qui montre où en est le pointage de chaque tournoi.

![La fenêtre de pointage](/assets/images/check-in/check-in-window.fr.webp){: .window .wide}

- **Absent·e**, **Présent·e** et **Forfaits ou byes** comptent les joueur·euses de chaque état ; **Forfaits ou byes** compte celles et ceux qui ont un forfait ou un bye pour la ronde suivante.
- L'interrupteur **Écrans** permet aux joueur·euses du tournoi de se pointer sur les [écrans de pointage](#check-in-screens). Éteint, les écrans affichent la liste des joueur·euses inscrit·es, mais n'acceptent plus les pointages.
- Pour un évènement lié à _Sharly-Chess.com_, la colonne **Sharly-Chess.com** ouvre et ferme le [pointage en ligne]({% link docs/events/check-in.fr.md %}#opening-the-online-check-in) de chaque tournoi.
- Le bouton <i class="bi-arrow-counterclockwise"></i> d'un tournoi réinitialise son pointage : tou·tes les joueur·euses sont marqué·es **Absent·e**, ou tou·tes **Présent·e**. Les forfaits et les byes des joueur·euses ne changent pas.

![Réinitialiser le pointage d'un tournoi](/assets/images/check-in/reset-check-in.fr.webp){: .window}

Ouvrir et fermer le pointage, et pointer les joueur·euses, sont deux actions distinctes dans les [niveaux d'accès]({% link docs/network/access-levels.fr.md %}) : un·e bénévole à l'accueil peut pointer les joueur·euses sans pouvoir ouvrir ou fermer le pointage.

---

## Les écrans de pointage {#check-in-screens}

Un écran de pointage liste les joueur·euses d'un ou plusieurs tournois. Pour que les joueur·euses puissent s'y pointer, créez un écran **Pointage** dans l'onglet **Affichage → Écrans**, avec **Les joueur·euses peuvent se pointer sur cet écran** activé (voir [Écrans]({% link docs/screens/screens.fr.md %}#accepting-input)). Plusieurs colonnes, ou une police plus petite, font tenir une longue liste de joueur·euses sur l'écran.

![Un écran de pointage](/assets/images/check-in/check-in-screen.fr.webp)

Le·la joueur·euse touche son nom, puis **Pointer**. Un·e joueur·euse qui s'est trompé·e de nom peut l'annuler de la même façon, avec **Annuler le pointage**.

![Se pointer sur un écran](/assets/images/check-in/check-in-screen-window.fr.webp){: .window}

L'écran n'accepte les pointages que tant que l'interrupteur **Écrans** du tournoi est allumé dans la [fenêtre de pointage](#the-check-in-window), et si les [niveaux d'accès]({% link docs/network/access-levels.fr.md %}) permettent de se pointer sur les écrans publics.

---

## Apparier la ronde {#pairing-the-round}

Quand la ronde va commencer, il n'y a rien à fermer : appariez la ronde. Si des joueur·euses sont encore absent·es, la fenêtre **Joueur·euses absent·es** demande quoi faire de chacun·e : lui donner un forfait pour la ronde, le·la retirer du tournoi, ou l'apparier quand même (voir [Les joueur·euses absent·es]({% link docs/running-an-event/pairing-a-round.fr.md %}#the-absent-players)).

{: .tip }
> :point_right: Éteignez l'interrupteur **Écrans** une fois la ronde appariée, pour qu'un·e retardataire ne se pointe pas sur un écran en croyant être apparié·e. Un·e joueur·euse qui arrive après l'appariement est géré·e à l'accueil (voir [Les retards]({% link docs/running-an-event/byes-and-late-arrivals.fr.md %}#late-arrivals)).

---

## Pointer à chaque ronde {#checking-in-at-every-round}

Dans certains évènements, les joueur·euses doivent se pointer de nouveau avant chaque ronde, par exemple chaque jour d'un tournoi sur un week-end. Avant le pointage de la ronde, réinitialisez le pointage du tournoi avec **Marquer tou·tes les joueur·euses « Absent·e »** : les joueur·euses se pointent alors comme pour la première ronde, et celles et ceux qui ont demandé un bye le gardent.

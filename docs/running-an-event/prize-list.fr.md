---
layout: page
title: Prix
permalink: /liste-des-prix/
page_id: prize-list
parent: Règles et classements
nav_order: 600
---

# Prix

L'onglet **Prix** contient la dotation de chaque tournoi, et calcule à partir du classement qui gagne quoi, à tout moment du tournoi : avant la dernière ronde, pour voir qui est en course, et après, pour remettre les prix. Les prix concernent les évènements individuels : les évènements par équipes n'en ont pas.

La mise en place des prix d'un tournoi se fait en quatre étapes :

1. [Les groupes non cumulables](#prize-brackets) : un·e joueur·euse gagne au plus un prix par groupe. La plupart des tournois n'en ont besoin que d'un.
2. [Les catégories](#prize-categories) de chaque groupe : la catégorie générale, ouverte à tou·tes, et les catégories réservées à certain·es joueur·euses, comme les moins de 12 ans ou les joueur·euses classé·es sous 1600.
3. [Les critères](#criteria) de chaque catégorie : qui peut gagner ses prix.
4. [Les prix](#prizes-and-their-values) de chaque catégorie, place par place.

Ensuite, [vérifiez qui gagne quoi](#who-wins-what).

---

## L'onglet Prix {#the-prizes-tab}

![L'onglet Prix, la catégorie générale ouverte](/assets/images/prizes/prizes-tab.fr.webp)

Le sélecteur en haut à droite choisit le tournoi. Chaque ligne est une catégorie du groupe courant, avec :

- ses **Critères**, et le nombre de **Joueur·euses** qui les remplissent ;
- son nombre de **Prix**, et leur **Valeur totale** ;
- son **Statut** : <i class="bi-check-circle-fill" style="color: #198754;"></i> quand elle est prête ;
- ses **Actions** : les joueur·euses de la catégorie et leurs prix, modifier, copier, supprimer.

La flèche en début de ligne l'ouvre, pour afficher ses prix et leur partage. La catégorie générale est marquée <i class="bi-star-fill" style="color: #ffc107;"></i>. Les autres catégories peuvent être réordonnées en les faisant glisser par leur poignée : l'ordre départage deux prix de même valeur (voir [plus bas](#how-the-prizes-are-assigned)).

**Détails** affiche le détail de chaque ligne, et les boutons voisins passent de la liste aux cartes. Le total du groupe est indiqué sous la liste.

<i class="bi-gear"></i> **Paramètres des prix** règle la **Monnaie des prix**, celle dans laquelle les prix monétaires sont affichés. C'est par défaut celle de la fédération de l'évènement.

---

## Groupes non cumulables {#prize-brackets}

Un·e joueur·euse ne peut gagner **qu'un prix par groupe**, mais peut gagner un prix dans chaque groupe. Un seul groupe suffit pour la règle habituelle, « les prix ne sont pas cumulables » ; ajoutez un second groupe pour des prix cumulables avec les autres, comme une coupe pour le·la meilleur·e joueur·euse du club organisateur (un critère **Club**), ou un prix de la plus belle partie, donné au·à la joueur·euse que vous choisissez (un critère **Joueur·euses**).

**Gérer les groupes non cumulables** liste les groupes du tournoi.

![La fenêtre Groupes non cumulables](/assets/images/prizes/brackets-window.fr.webp){: .window}

- **Ajouter** crée un groupe.
- Chaque groupe peut être renommé, **dupliqué**, **copié vers d'autres tournois…** avec toutes ses catégories et ses prix, ou supprimé.

---

## Catégories de prix {#prize-categories}

**Créer une catégorie** crée une catégorie dans le groupe courant.

![La fenêtre Créer une catégorie de prix](/assets/images/prizes/category-window.fr.webp){: .window}

- **Nom** : tel qu'il est imprimé sur la liste des prix, comme `Poussins` ou `Meilleure féminine`.
- **Définir comme catégorie générale** : la catégorie générale est ouverte à tou·tes les joueur·euses : elle n'a pas de critère. Un groupe en a au plus une, et en choisir une autre la remplace.
- **Partager les prix** : seulement pour la catégorie générale (voir [Prix partagés](#shared-prizes)).
- **Critère de classement** : comment les joueur·euses de la catégorie sont classé·es avant l'attribution des prix : **Par classement final**, **Par performance moyenne**, ou **Par meilleure performance sur une ronde**, pour un prix de la meilleure performance.
- **Critères simples** : les critères les plus courants, une fourchette d'**Elo**, une fourchette d'**Age** et un **Genre**, donnés d'un coup. Les autres s'ajoutent ensuite (voir [Critères](#criteria)).

Le menu du bouton **Créer une catégorie** propose aussi deux générateurs, qui créent plusieurs catégories d'un coup, chacune avec son critère et des prix par défaut, à ajuster ensuite :

- **Générer des catégories d'âge** : une catégorie par catégorie d'âge cochée, avec son **Nombre de places primées**.
- **Générer des catégories par Elo** : des catégories par tranche d'Elo, entre un **Elo minimum** et un **Elo maximum** (ceux du tournoi sont proposés). Les tranches sont découpées **Par nombre de groupes (effectifs équilibrés)**, pour que chaque tranche compte à peu près autant de joueur·euses, ou **Par pas de Elo**, tous les 200 points par exemple. **Prix par défaut** donne les prix de chaque catégorie.

![La fenêtre Générer des catégories par Elo](/assets/images/prizes/generate-rating-window.fr.webp){: .window}

Le bouton de copie d'une catégorie la copie, avec ses critères et ses prix, dans le même groupe ; son menu permet de **Copier la catégorie** dans un autre groupe.

---

## Critères {#criteria}

Les critères d'une catégorie disent qui peut gagner ses prix : un·e joueur·euse doit les remplir **tous**. Cliquez sur les critères d'une catégorie, dans la colonne **Critères**, pour les lister.

![Les critères d'une catégorie](/assets/images/prizes/criteria-window.fr.webp){: .window}

**Ajouter** crée un critère :

![La fenêtre Créer un critère](/assets/images/prizes/criterion-window.fr.webp){: .window}

| Type | Les joueur·euses qui le remplissent |
|---|---|
| **Age** | Celles et ceux des catégories d'âge choisies, comme U12. En dessous ou au-dessus d'une catégorie, comme U12 ou plus jeunes. |
| **Genre** | Les femmes, ou les hommes. |
| **Elo** | Celles et ceux dont le classement est entre un minimum et un maximum. La fourchette de classement du tournoi est donnée pour repère. |
| **Type de classement** | Celles et ceux dont le classement est _FIDE_ (F), national (N) ou estimé (E) : pour réserver un prix aux non-classé·es, par exemple (voir [Classements]({% link docs/running-an-event/ratings.fr.md %}#lire-un-classement)). |
| **Club**, **Fédération** | Celles et ceux des clubs ou fédérations choisis. |
| **Commentaire** | Celles et ceux dont le commentaire est l'un de ceux choisis : donnez le même commentaire à quelques joueur·euses pour composer une catégorie à vous. |
| **Joueur·euses** | Les joueur·euses que vous choisissez un·e par un·e. |

Les [plug-ins]({% link docs/plugins/index.fr.md %}) peuvent ajouter des critères, comme la **Ligue** avec le [plug-in FFE]({% link docs/plugins/france/ffe.fr.md %}).

---

## Les prix et leurs valeurs {#prizes-and-their-values}

Cliquez sur le nombre de prix d'une catégorie, dans la colonne **Prix**, pour les lister, place par place. **Ajouter** crée des prix :

![La fenêtre Créer un prix](/assets/images/prizes/prize-window.fr.webp){: .window}

- **Type** :
  - **Monétaire** : une somme d'argent, comme 100.
  - **Non monétaire** : un prix donné sous forme de texte, comme `Coupe` ou `Livre d'échecs`, avec une **Valeur**.
  - **Hybride** : une somme d'argent et un **Prix complémentaire**, comme `100 € + Coupe`, avec la **Valeur complémentaire** de la coupe.
- **Valeurs** : un prix est créé pour chaque valeur de la liste, séparées par des espaces : `1000 500 300` crée les trois premiers prix d'un coup.

Chaque prix a une valeur, même une coupe : la valeur dit quel prix est le meilleur, quand un·e joueur·euse pourrait en gagner plusieurs dans le même groupe.

{: .tip }
> :point_right: Un prix monétaire ne passe pas avant un prix non monétaire : un·e joueur·euse gagne une coupe valant 60 plutôt qu'un prix de 50 €, si les deux sont dans le même groupe. Donnez aux coupes la valeur que vous voulez leur donner.

---

## Prix partagés {#shared-prizes}

Dans la catégorie générale, les joueur·euses à égalité de points peuvent se partager les prix de leurs places, au lieu de les voir attribués par les départages. Activez **Partager les prix**, et choisissez le **Partage des prix** :

![La catégorie générale, ses prix partagés selon le système Hort](/assets/images/prizes/sharing-window.fr.webp){: .window}

| Partage des prix | Chaque joueur·euse à égalité reçoit |
|---|---|
| **Aucun** | Le prix de sa place, les départages décidant. |
| **Moyenne** | La même somme : les prix de leurs places, additionnés puis divisés entre elles et eux. |
| **Système Hort** | La moitié du prix de sa place, plus la moitié d'une part égale : les meilleurs départages gardent un petit avantage. |

Le **Seuil de partage** est la plus petite part qui vaille d'être donnée : quand une part serait plus petite, les dernier·es joueur·euses de l'égalité (selon les départages) ne reçoivent rien, pour que les autres l'atteignent. Un avertissement le signale.

Les prix ne peuvent être partagés que s'ils sont tous monétaires.

---

## Qui gagne quoi {#who-wins-what}

Le bouton <i class="bi-people"></i> d'une catégorie liste ses joueur·euses dans l'ordre de la catégorie, avec le prix que gagne chacun·e :

![Les joueur·euses de la catégorie générale, avec leurs prix](/assets/images/prizes/winners-window.fr.webp)

- Les joueur·euses en vert gagnent un prix de cette catégorie.
- Un·e joueur·euse qui gagne un prix d'une autre catégorie du groupe est affiché·e avec ce prix et sa catégorie, comme `70 € (1er Vet Sen+)`.
- Le classement utilisé est le classement actuel : la fenêtre indique après quelle ronde.

Les prix s'impriment aussi avec les [documents]({% link docs/documents/index.fr.md %}) : **Liste des prix** (les prix de chaque catégorie), **Attribution des prix** (qui gagne quoi) et **Reçus financiers des prix** (un reçu par prix monétaire, à faire signer aux gagnant·es).

### Comment les prix sont attribués {#how-the-prizes-are-assigned}

Dans chaque groupe, les prix de la catégorie générale sont attribués en premier, selon le classement. Puis les prix des autres catégories sont attribués du plus précieux au moins précieux : chacun va au·à la joueur·euse le·la mieux classé·e de sa catégorie qui n'a pas encore gagné de prix plus précieux. Un·e joueur·euse qui échange un prix de la catégorie générale contre un prix plus précieux quitte la catégorie générale, dont les prix passent aux joueur·euses suivant·es. Quand deux prix ont la même valeur, le prix de la catégorie placée plus haut dans la liste passe en premier.

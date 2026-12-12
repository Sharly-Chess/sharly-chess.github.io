---
layout: page
title: FFE
parent: Pour la France
permalink: /plugins/france/ffe
page_id: ffe-plugin
nav_order: 400
---

# Le plug-in _FFE_

Le plug-in _FFE_ fournit des fonctionnalités utiles pour organiser des tournois rattachés à la _**F**édération **F**rançaise des **É**checs_.

{: .note }
> :information_source: Le plug-in _FFE_ est automatiquement activé pour les tournois de la fédération « FRA ».

L’activation de ce plugin ajoute plusieurs fonctionnalités à _Sharly Chess_ :

- Possibilité de définir le numéro d’homologation _FFE_ du tournoi et le mot de passe associé.
- Envoi des résultats du tournoi sur le site de la _FFE_, à la demande ou automatiquement.
- Trois imports de tournoi, dans **Importer un tournoi** de l'onglet **Tournois** : **Fichier Papi**, **Fichier JSON (format papi-converter)** et **Tournoi FFE en ligne** (un tournoi publié sur le site de la _FFE_, à partir de son numéro d'homologation), et l'export vers _Papi_.
- Recherche de joueur·euses depuis la base de données en ligne fournie par la _FFE_.
- Téléchargement et recherche locale dans la base de données joueur·euses de la _FFE_.
- Informations supplémentaires sur les joueur·euses : numéro de licence _FFE_, statut de licence, ligue d’appartenance.
- Règles de classement de la _FFE_ : classements _FIDE_ d’abord, séquences par défaut et estimations pour les joueur·euses non classé·es (voir [Classements](#classements)).
- Les catégories d’âge sont mises à jour le 1er septembre (au lieu du 1er janvier). Le calcul reste basé sur l’âge du·de la joueur·euse au 1er janvier de l’année en cours.
- Accès facile aux actions sur le site de la _FFE_ : dépôt du règlement, gestion de la visibilité du tournoi et téléchargement des droits.
- Calculs de départages spécifiques à la _FFE_, pour assurer la compatibilité avec _Papi_ et les départages affichés sur le site fédéral.
- Le **Système accéléré niçois**, utilisé dans de nombreux opens français : les joueur·euses sont réparti·es par numéro d'appariement en trois groupes, A, B et C. Jusqu'à l'antépénultième ronde, le groupe A reçoit le plus de points virtuels ; le groupe B en reçoit moins au départ, et en gagne à mesure qu'il marque des points ; le groupe C part sans point virtuel et en gagne à mesure qu'il marque. Les valeurs exactes sont détaillées dans les règles de l'[accélération]({% link docs/running-an-event/accelerations.fr.md %}) du tournoi.
- Critères de prix supplémentaires pour les ligues.
- Génération des formulaires de la _FFE_ nécessaires à la gestion des tournois en France.
- Jeux de règles pour les compétitions **par équipes** françaises, avec leurs règles de composition et la fiche d'appariement _Loubatière_.

## Classements {#classements}

Avec le plug-in _FFE_, les tournois recherchent les classements _FIDE_ d’abord, puis les nationaux, et la **Récupération du classement** est verrouillée sur la séquence _FFE_ de la cadence :

| **Standard** | Liste _FIDE_ : standard → _FFE_ : _FIDE_ standard › national standard |
| **Rapide** | Liste _FIDE_ : rapide › standard → _FFE_ : _FIDE_ rapide › _FIDE_ standard › national rapide |
| **Blitz** | Liste _FIDE_ : blitz › standard → _FFE_ : _FIDE_ blitz › _FIDE_ standard › national blitz |

Un·e joueur·euse qui ne possède aucun de ces classements reçoit l'estimation que lui donne la liste _FFE_, affichée avec un « E » comme sur le site fédéral. La _FFE_ peut donner à un·e joueur·euse une autre estimation que celle de sa catégorie :

- l'estimation demandée par son club lors de la prise de licence, si la _FFE_ l'a acceptée, qui va de 50 en 50 points (1449, 1499, 1549…) ;
- 1399 dans une cadence où il·elle a perdu un classement _FIDE_, quel que soit son âge.

Sinon, et pour un·e joueur·euse que la liste ne connaît pas encore, par exemple dont la licence n'est pas encore parue, l'estimation est celle que prescrit la _FFE_ pour sa catégorie d'âge :

| **Standard** | 1399 (adultes), 1299 (jeunes) |
| **Rapide et blitz** | 1199, 999 jusqu'à U14, 799 jusqu'à U10 |

Ces estimations suivent la catégorie du·de la joueur·euse : elles changent avec elle. La liste peut encore donner l'estimation d'une catégorie plus jeune à un·e joueur·euse qui a changé de catégorie, par exemple 799 en rapide à un·e U12 : _Sharly Chess_ utilise alors l'estimation de sa catégorie actuelle. Une valeur saisie par l'arbitre l'emporte sur toutes ces estimations.

Les champs **Non classé·es** de l'événement et des tournois sont désactivés ; leur info-bulle rappelle ces règles. La [vérification des classements]({% link docs/running-an-event/ratings.fr.md %}#checking-the-ratings-against-the-lists) propose l'estimation de la liste aux joueur·euses qui ne l'ont pas encore. Voir [Classements]({% link docs/running-an-event/ratings.fr.md %}) pour l'affichage des classements.

## Compétitions par équipes {#team-competitions}

Pour les [événements par équipes]({% link docs/team-tournaments/index.fr.md %}), le plug-in _FFE_ ajoute des jeux de règles pour les compétitions officielles françaises par équipes. En sélectionner un sur un tournoi par équipes applique ses règles de composition et de décompte :

- **Coupe Jean-Claude Loubatière** — une coupe par équipes à 4 échiquiers. Liste limitée à 5 joueur·euses, chacun·e classé·e à **1800 Elo maximum** (signalé par un avertissement), avec un calendrier mixte Suisse / [Molter]({% link docs/team-tournaments/molter-tables.fr.md %}) / toutes‑rondes. Une partie perdue par forfait coûte −1 point de partie, sans que le score d'un match puisse devenir négatif.
- **Championnat féminin (N1F / N2F)** — même format à 4 échiquiers et liste de 5 joueuses, mais sans plafond Elo ; en revanche la liste doit être composée uniquement de joueuses (avertissement sinon).
- **Coupe de la Parité** — chaque match aligne **2 hommes et 2 femmes** ; la liste compte jusqu'à 6 joueur·euses (3 de chaque au maximum), avec un Elo d'équipe plafonné à 8000.

La ligue des joueur·euses peut aussi devenir l'[affiliation de leur équipe]({% link docs/team-tournaments/index.fr.md %}#affiliations), avec **Définir les affiliations** › **Ligue** dans l'onglet **Équipes**. Les jeux de règles retirent aussi des points de partie pour les échiquiers forfaits : voir [Les points fixés par le jeu de règles]({% link docs/running-an-event/bonus-and-penalty-points.fr.md %}#points-set-by-the-rule-set).

### Fiche d'appariement Loubatière {#fiche-dappariement-loubatière}

Lorsqu'un tournoi par équipes utilise le jeu de règles **Coupe Jean-Claude Loubatière**, le plug-in ajoute le document **fiche d'appariement Loubatière** — une page par équipe, présentée comme la _fiche d'appariement_ de la FFE, à remplir par l'arbitre.

### Envoi des compétitions par équipes sur le site de la _FFE_ {#envoi-des-compétitions-par-équipes-sur-le-site-de-la-ffe}

Les tournois par équipes ne sont pas envoyés sur le site de la _FFE_ sous forme de fichier _Papi_, mais par le **module Équipes** du site : _Sharly Chess_ se connecte avec le compte de groupe, inscrit les équipes du tournoi et remplit une **feuille de match** par match et par ronde avec les numéros de licence des joueur·euses, les résultats et les scores ajustés. Les feuilles qui ne correspondent plus à un appariement sont supprimées, le classement est recalculé sur le site et la place de chaque équipe est celle de son classement dans _Sharly Chess_. Les feuilles sont enregistrées visibles.

Pour le configurer, ouvrez les propriétés du tournoi et remplissez la section _FFE_ :

| **Compte** / **Mot de passe** | Le compte du directeur ou de la directrice de groupe sur le site de la _FFE_ (administration des compétitions par équipes). Le mot de passe passe au vert une fois les identifiants acceptés par le site. |
| **Compétition** | La compétition, telle que listée par le site de la _FFE_. Lorsque le tournoi utilise l'un des jeux de règles ci-dessus, la compétition est définie par le jeu de règles et ne peut pas être modifiée. |
| **Division** / **Groupe** | La division et le groupe de la compétition, tels que listés par le site de la _FFE_. Pour les jeux de règles ci-dessus, la division correspondant à la phase du tournoi est présélectionnée. |

Les listes sont récupérées sur le site de la _FFE_ une fois les identifiants acceptés.

Les compétitions par équipes sont mises en ligne **seulement à votre demande**, depuis le menu **Transfert de données** : contrairement aux tournois individuels, elles ne le sont jamais automatiquement, car une mise en ligne réécrit tout le groupe sur le site, en supprimant les feuilles de match et les équipes que le tournoi n'a pas. Les autres actions sur le site de la _FFE_ (règlement, visibilité, droits d'homologation) ne s'appliquent pas aux tournois par équipes. Une fois configuré, la carte du tournoi propose un lien vers la page du groupe sur le site de la _FFE_.

Avant la mise en ligne, _Sharly Chess_ lit le groupe sur le site de la _FFE_, et demande une confirmation quand la mise en ligne le viderait (le tournoi n'a aucun match à envoyer alors que le groupe contient des feuilles de match remplies, ou aucune équipe alors que le groupe en liste), ou quand un groupe vers lequel ce tournoi n'a encore rien envoyé ressemble à une autre compétition (moins de la moitié de ses équipes portent le nom d'une équipe du tournoi). La fenêtre de confirmation nomme la compétition, la division et le groupe, indique ce qui sera supprimé, et ne met en ligne qu'une fois le nom du groupe saisi.

Chaque joueur·euse doit avoir un numéro de licence _FFE_ et chaque équipe doit avoir des joueur·euses : sinon le tournoi est affiché **Incompatible**, et son info-bulle en donne la raison.

{: .note }
> :information_source: Pour les rondes [Molter]({% link docs/team-tournaments/molter-tables.fr.md %}), le site attend une feuille par paire d'équipes : _Sharly Chess_ découpe chaque ronde en conséquence, répartit la pénalité de forfait d'une équipe sur ses feuilles pour qu'aucune ne devienne négative, et n'envoie pas de points de match, la coupe classant les phases Molter aux seuls points de partie.

### Export des tournois par équipes au format _Papi_ {#export-des-tournois-par-équipes-au-format-papi}

Les tournois par équipes peuvent aussi être exportés dans un fichier _Papi_. Le format _Papi_ ne connaissant pas les compétitions par équipes, le fichier décrit un **tournoi individuel au système suisse**, où chaque échiquier est une partie à part entière et où les joueur·euses sont classé·es aux points de parties. Les équipes, les points de match et les bonus / pénalités ne sont pas exportés, et un·e joueur·euse de la liste qui n'a pas été aligné·e à une ronde reçoit un exempt à zéro point.

## Tournois de plus de 30 jours {#tournois-de-plus-de-30-jours}

Cette section décrit le côté _FFE_ des [tournois de plus de 30 jours]({% link docs/running-an-event/rating-periods.fr.md %}), découpés en périodes pour la _FIDE_.

Le menu d'export du tournoi propose aussi un fichier **Papi** par période, sous l'entrée du tournoi entier. Comme pour le TRF, le fichier d'une période est celui du tournoi dont seules les parties de cette période sont remplies.

La _FFE_ attribue **un numéro d'homologation par tranche**, à demander à l'avance comme pour tout autre tournoi.

- La **première** tranche utilise le numéro et le mot de passe du tournoi, saisis comme d'habitude dans le formulaire du tournoi. C'est aussi là que les résultats complets sont publiés pour les joueur·euses.
- **Chaque période suivante** a son propre numéro et son mot de passe, sur sa carte dans la section Calendrier.

L'envoi du tournoi transmet le tournoi entier sous la première homologation, puis la tranche en cours sous la sienne. Dans la fenêtre de transfert des données, chaque tranche indique son propre état — jamais envoyée, envoi en cours, envoyée et quand, ou son propre échec. Une tranche déjà soumise peut être renvoyée seule, par **Envoyer la période N** dans le menu _FFE_ du tournoi : c'est ce qu'il faut pour corriger une tranche déjà homologuée.

Seul le tournoi est rendu visible sur le site de la _FFE_ ; les tranches sont des homologations pour le classement, pas des pages pour les joueur·euses.

Un point à prévoir : la _FFE_ ferme une homologation une fois sa tranche envoyée à la _FIDE_. Demandez à la fédération de rouvrir la première, afin de pouvoir continuer à y publier les résultats complets du tournoi.

## Affichage des tournois sur le site de la _FFE_ {#affichage-des-tournois-sur-le-site-de-la-ffe}

Les affichages des tournois dans _Sharly Chess_ et sur le site de la _FFE_ peuvent différer :
- _Sharly Chess_ enregistre les numéros des échiquiers lors de l'appariement des rondes et les appariements manuels ultérieurs, alors que le site de la _FFE_ calcule les numéros des échiquiers à chaque affichage ; de ce fait, les numéros et l'ordre des échiquiers peuvent être différents.
- _Sharly Chess_ utilise les numéros d'appariement des joueur·euses pour constituer les groupes d'accélération, alors que le site de la _FFE_ utilise des seuils Elo ; de ce fait, les numéros et l'ordre des échiquiers et les points virtuels affichés peuvent être différents.
- _Sharly Chess_ permet l'utilisation de tous les départages autorisés par la _FIDE_ (en plus de ceux de la _FFE_), mais certains de ces départages ne peuvent être affichés sur le site web de la _FFE_.

Dans tous les cas, le classement affiché par _Sharly Chess_ et celui du site web de la _FFE_ sont strictement les mêmes. 

## Foire Aux Questions {#foire-aux-questions}

{% details Pourquoi les classements des joueur·euses ne correspondent-ils pas entre la base _FFE_ en ligne et la base _FFE_ locale ? %}

  Il y a effectivement un différentiel entre les classements (_FIDE_ et nationaux) enregistrés dans les deux bases fédérales, comme on le voit sur les images ci-dessous.

  {: .text-center}
  ![Différences de classements entre la base _FFE_ en ligne et la base _FFE_ locale](/assets/faq/faq-ffe-rankings.fr.jpg)

  Ce problème existe depuis plusieurs années (il a été signalé plusieurs fois à la _FFE_ mais n'a jamais été corrigé). Contrairement à _Papi_, _Sharly Chess_ affiche les différences constatées avant de les appliquer et c'est pour cela que les arbitres ne découvrent ce problème qu'aujourd'hui.

  Pratiquement, **il est conseillé de se référer à la base _FFE_ en ligne et n'utiliser la base _FFE_ locale qu'en secours** (lorsque la base _FFE_ n'est pas accessible ou sans connexion à internet). Recherchez dans la base _FFE_ en ligne, et activez **Essayer avant la copie installée** sur sa ligne des [sources de données]({% link docs/player-databases/index.fr.md %}) : les joueur·euses ajouté·es depuis la liste _FIDE_ et les vérifications de classements lisent alors aussi la base en ligne, la copie installée prenant le relais sans connexion.
{% enddetails %}

{% details Comment met-on en ligne les résultats sur le site _FFE_ ? %}

  Une fois le plug-in activé, la mise en ligne des résultats se fait depuis le menu **Transfert de données** (cartouche de gauche), sous **FFE** :

  {: .text-center}
  ![L'entrée FFE du menu Transfert de données](/assets/faq/faq-ffe-upload-1.fr.jpg)

  {: .text-center}
  ![Mise en ligne des tournois sur le site _FFE_](/assets/faq/faq-ffe-upload-2.fr.jpg)

  La mise en ligne automatique s'active ou se désactive pour chaque tournoi dont on a renseigné les identifiants _FFE_, avec l'interrupteur en début de ligne ; l'interrupteur de l'en-tête du tableau la règle pour tous les tournois à la fois. Les résultats de ces tournois sont alors mis en ligne à intervalles réguliers, sans qu'il soit nécessaire d'ouvrir cette fenêtre.

  La carte du tournoi indique si la mise en ligne automatique est activée :

  {: .text-center}
  ![Mise en ligne automatique activée](/assets/faq/faq-ffe-upload-4.fr.jpg)

{% enddetails %}

<script>
  if (location.hash) {
    document.querySelector(location.hash)?.setAttribute("open", "");
  }
</script>

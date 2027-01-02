---
layout: page
title: Changelog
permalink: /changelog/
page_id: changelog
nav_order: 600
separator: true
---

# Changelog

## Version 5.3.10 - 1er janvier 2027 {#v5.3.10}
- Sur les fenêtres étroites, le menu de l'administration n'affiche plus de barre de défilement inutile
- La catégorie d'âge U6 peut être choisie pour un évènement et dans les filtres des championnats
- Le titre de la section des catégories d'âge du formulaire de l'évènement suit les catégories au fur et à mesure de leur choix
- Dans les fenêtres de mise à jour et d'import des joueur·euses, le cadre rouge d'une cellule en erreur est dessiné en entier
- L'action sélectionnée pour chaque joueur·euse ou équipe absente se distingue des autres dans les fenêtres affichées avant l'appariement
- Une catégorie de prix peut exiger un nombre minimum de points
- Choisir une autre imprimante dans la fenêtre d'impression d'un document n'efface plus l'aperçu ni le document
- Les joueur·euses licencié·es sans date de naissance complète sont mis·es à jour depuis la base de données _FFE_ en ligne, ou depuis la copie installée lorsque la b ase en ligne est injoignable
- La mise à jour des joueur·euses depuis la base de données _FFE_ n'indique plus comme introuvables les joueur·euses d'autres fédérations dont l'identifiant national n'est pas un numéro de licence _FFE_
- La fenêtre de mise à jour des joueur·euses depuis la base de données _FFE_ liste toujours les joueur·euses _FFE_ sans date de naissance complète, avec leur catégorie encadrée en rouge

## Version 5.3.9 - 23 décembre 2026 {#v5.3.9}
- Le bouton « Mettre à jour » de la mise à jour des classements est désactivé lorsque tous les classements sont à jour
- Les pages d'un écran de pointage paginé contiennent le nombre de joueur·euses (ou d'équipes) choisi par page, au lieu du double
- Un canal qui affiche une seule page d'un écran paginé indique l'intervalle de cette page
- Les écrans de pointage affichent les byes de la ronde en cours jusqu'à la fin de celle-ci
- La fenêtre de choix des écrans d'un chronomètre indique les écrans qui permettent une saisie
- Un écran de pointage paginé se limite aux joueur·euses (ou aux équipes) sélectionné·es dans son formulaire
- Une synchronisation avec _Sharly-Chess.com_ ne remplace plus une date de naissance complète par la seule année
- Un tournoi dont des joueur·euses licencié·es n'ont pas de date de naissance complète ne peut plus être exporté vers _Papi_ ni envoyé sur le site de la _FFE_

## Version 5.3.8 - 21 décembre 2026 {#v5.3.8}
- Sous Windows, le fichier de journal continue d'être écrit lorsqu'un autre programme le garde ouvert
- Les fichiers envoyés avec un formulaire sont supprimés avec leur dossier temporaire
- L'application refuse les requêtes que lui envoient les pages web d'autres sites
- Sous Windows, le fichier d'une mise à jour est vérifié avant d'être installé
- La ligne de version et de copyright est écrite plus tôt dans la console
- La page d'erreur d'un évènement ou d'une adresse inconnus est de nouveau affichée au lieu d'une erreur interne du serveur
- L'export d'un évènement ne contient plus aucun mot de passe, et est réservé à celles et ceux qui gèrent les évènements
- Le formulaire de l'évènement peut de nouveau être enregistré par un compte autorisé à modifier l'évènement mais pas à le renommer
- Chaque action et chaque fenêtre demande la permission correspondante du compte, pour le tournoi concerné
- Après trois mots de passe erronés, un ordinateur doit attendre une minute avant de tenter de se connecter à nouveau
- Le mot de passe _ChessEvent_ et la connexion du téléversement personnalisé ne sont affichés qu'à celles et ceux qui peuvent modifier l'évènement
- Un nom ou une note commençant comme une formule est écrit comme du texte dans les exports pour tableurs
- « Supprimer les joueur·euses non apparié·es » liste les joueur·euses et demande une confirmation
- Les joueur·euses exporté·es au format CSV sont lu·es correctement par _Excel_
- Le bouton Apparier apparie et publie la ronde par défaut
- Les erreurs des fenêtres de modification des écrans sont affichées dans la langue de l'utilisateur·ice
- Le menu qui envoie un écran sur un canal indique les écrans qui permettent une saisie et reste dans la fenêtre
- La fenêtre de connexion d'un appareil à un canal a des boutons pour copier les adresses
- Le message qui défile en bas des écrans avance régulièrement
- Un rotatif sans écran affiche une page d'attente au lieu d'une erreur interne du serveur
- L'image d'un écran image peut être changée ou retirée après le téléversement d'une image
- Les chevalets de table peuvent afficher les couleurs des deux joueur·euses
- Les chevalets et les fiches d'appariement d'un match par équipes sont numérotés par table et par échiquier
- Dans l'éditeur de cartes, la couleur de chaque joueur·euse des fiches d'appariement est un « Carré de couleur »
- Importer un fichier _Papi_ dont le nom contient des accents n'écrit plus d'erreur sous Windows
- Un tournoi dont des joueur·euses ont des numéros de licence mal formés peut de nouveau être exporté vers _Papi_ et envoyé sur le site de la _FFE_
- Un évènement lié à _Sharly-Chess.com_ prend son option « Compétition scolaire » des réglages du site
- Les joueur·euses d'un évènement scolaire importé de _Sharly-Chess.com_ ont tout de suite leur établissement scolaire

## Version 5.3.7 - 13 décembre 2026 {#v5.3.7}
- Les pages des championnats, les listes des évènements et des championnats et davantage de fenêtres ont un bouton « Documentation »
- Cliquer sur « Créer un groupe non cumulable » dans l'onglet des prix crée de nouveau le groupe
- Dans la fenêtre Documents, une erreur affichée sous un champ disparaît dès que le champ est modifié ou que le document est généré

## Version 5.3.6 - 12 décembre 2026 {#v5.3.6}
- Davantage de fenêtres et d'onglets de l'administration renvoient à leur page de la documentation
- Dans un tournoi suisse par équipes, une ronde désappariée après l'attribution d'exemptions aux équipes absentes peut de nouveau être appariée
- La fenêtre du profil l'indique lorsqu'aucun compte ne permet de se connecter à un évènement
- Sous Linux avec Flatpak, les modèles de chevalets et de diplômes fournis peuvent de nouveau être exportés
- Choisir la France comme fédération d'un évènement utilisant _Sharly-Chess.com_ active de nouveau le plugin _FFE_
- Un évènement utilisant _Sharly-Chess.com_ sans être lié au site garde ses catégories d'âge et son réglage des joueur·euses multi-tournois modifiables
- Dans les compétitions scolaires françaises, l'établissement scolaire des joueur·euses remplace aussi leur club sur _Chess-Results.com_
- L'établissement scolaire des joueur·euses peut être enregistré dans des évènements qui ne sont pas des compétitions scolaires

## Version 5.3.5 - 4 décembre 2026 {#v5.3.5}
- Les textes des chevalets et des diplômes peuvent s'accorder au genre des joueur·euses, à un nombre et aux classements
- Les équipes envoyées au module équipes du site de la _FFE_ sont enregistrées sous le club de leur affiliation

## Version 5.3.4 - 1er décembre 2026 {#v5.3.4}
- Sous Windows, _Sharly Chess_ démarre à nouveau lorsque le Contrôle intelligent des applications est activé

## Version 5.3.3 - 30 novembre 2026 {#v5.3.3}
- L'onglet Paramètres de la fenêtre de l'application s'ouvre immédiatement, et le passage d'un onglet à l'autre est plus rapide
- _Sharly Chess_ envoie une fois par jour des statistiques d'utilisation anonymes
- Une recherche de joueur liste les noms composés avec les noms par lesquels la recherche commence
- Le badge « Hors mode _FIDE_ » n'est affiché que dans le titre de l'onglet des appariements et dans l'onglet des tournois
- Un écran peut être transformé en écran paginé, et inversement, depuis sa fenêtre de modification

## Version 5.3.2 - 28 novembre 2026 {#v5.3.2}
- Sous Linux, les appariements fonctionnent à nouveau sur les ordinateurs au processeur ancien
- Un résultat saisi sur un écran de saisie choisi dans le menu d'un canal est à nouveau enregistré
- La mise en page d'un écran peut être ajustée en direct, depuis l'écran ou sa fenêtre de modification

## Version 5.3.1 - 27 novembre 2026 {#v5.3.1}
- L'assistant de création d'écrans affiche ce qu'il crée sur le canal choisi
- L'assistant de création d'écrans demande la présentation avant les tournois, avec une page par tournoi aussi pour les écrans de pointage, d'appariements et de classement
- Plusieurs écrans du même type peuvent être modifiés ou supprimés en une fois
- Les départages du championnat de France scolaire commencent par les points

## :point_right: Version 5.3.0 - 25 novembre 2026 {#v5.3.0}
*La version 5.3 repense la configuration des écrans. Lisez [Les écrans repensés dans Sharly Chess 5.3]({% link _posts/2026-11-25-display.fr.md %}) pour une vue d'ensemble.*

### Affichage {#v5.3.0-affichage}

- Un seul onglet [Affichage]({% link docs/screens/index.fr.md %}), avec un guide qui explique comment tout s'articule
- Les pilotes d'afficheur sont renommés [canaux]({% link docs/screens/display-controllers.fr.md %}), et peuvent afficher tout écran, page, écran rotatif ou menu, pilotés depuis l'ordinateur de l'arbitre
- Un [assistant de création]({% link docs/screens/setup-assistant.fr.md %}) qui crée les écrans, les menus et les canaux en une seule fois
- Les écrans et les écrans multiples sont [réunis]({% link docs/screens/screens.fr.md %}#one-page-or-several-pages) : une page avec plusieurs tournois, ou un tournoi sur plusieurs pages
- La [saisie des résultats]({% link docs/screens/screens.fr.md %}#accepting-input) devient une option des écrans d'appariements, y compris par ordre alphabétique, à la place des écrans de saisie
- Des [données fictives]({% link docs/screens/index.fr.md %}#fake-data) pour préparer les écrans avant la première ronde
- Un écran de [grille toutes-rondes]({% link docs/screens/screens.fr.md %}#round-robin-grids)
- Une seule [page Affichage]({% link docs/screens/index.fr.md %}#visitors) pour les visiteur·euses
- Les écrans de classement peuvent [masquer des colonnes]({% link docs/screens/screens.fr.md %}#columns-displayed)
- Des [chronomètres]({% link docs/screens/timers.fr.md %}) plus simples, qui peuvent reprendre le calendrier d'un tournoi
- Les écrans se mettent à jour en temps-réel sans délai, et gardent toujours leurs couleurs claires

### Gestion de l'évènement {#v5.3.0-gestion-de-lévènement}

- Une page Journal consigne ce qui est fait sur un évènement, par qui et d'où
- Les onglets des joueur·euses et des appariements suivent les résultats et pointages saisis ailleurs, sans rechargement
- Tous les tournois d'un évènement peuvent être appariés ou publiés en une fois
- Les résultats peuvent être saisis sur une ronde non publiée, après l'avoir déverrouillée
- Une sauvegarde faite à la main peut recevoir un commentaire

### Toutes-rondes {#v5.3.0-toutes-rondes}

- Un·e joueur·euse qui quitte un toutes-rondes individuel peut être remplacé·e par un·e nouvel·le venu·e
- La classement d'un toutes-rondes joué jusqu'au bout sans publier ses rondes peut être généré

### Documents {#v5.3.0-documents}

- Des diplômes pour les joueur·euses d'une catégorie de prix
- On peut choisir les colonnes à imprimer pour la liste des joueur·euses et la liste de pointage 

### Autres améliorations {#v5.3.0-autres-améliorations}

- Une équipe peut avoir une table fixe
- Chaque tournoi peut recevoir sa propre localisation depuis _Sharly-Chess.com_
- Les compétitions par équipes _FFE_ ne sont téléversées qu'à la demande, avec une confirmation avant de vider un groupe
- Des raccourcis clavier dans l'onglet des joueur·euses et pour les boutons doubles

## Version 5.2.9 - 18 novembre 2026 {#v5.2.9}
- _Sharly Chess_ ne plante plus lors d'un clic sur les boutons Plugins et Logs de la console
- Une ronde par équipes est appariée sur les points de match du classement, et non plus sur les points du résultat obtenu sur l'échiquier, lorsqu'une pénalité ou un bonus en points de partie modifie le résultat d'un match (par exemple, la pénalité pour une partie perdue par forfait en Coupe Jean-Claude Loubatière, qui transforme un match nul en défaite)
- Dans un tournoi Molter, une équipe comptant moins de joueur·euses que d'échiquiers n'empêche plus l'ouverture des appariements des rondes suivantes, et les échiquiers qu'elle laisse vides ne sont pénalisés que dans les rondes déjà appariées
- Dans un tournoi Molter, un échiquier où l'équipe adverse n'a aligné aucun·e joueur·euse peut être enregistré comme F-F lorsque le·la joueur·euse présent·e ne s'est pas présenté·e non plus, comme dans un match par équipes, au lieu de pouvoir seulement être désapparié·e
- Les modèles de chevalets peuvent imprimer les points des joueur·euses, et les chevalets des joueur·euses leur rang au classement, de sorte qu'un modèle peut servir à imprimer des diplômes en fin de tournoi ; les chevalets d'appariement impriment les points de chaque joueur·euse avant la ronde. Les modèles peuvent aussi imprimer le nombre de rondes, le nombre de joueur·euses et le maximum de points du tournoi, pour imprimer un score sous la forme « 6½ / 9 » ou un rang sous la forme « 3e sur 42 »
- L'envoi d'une compétition par équipes au module Équipes du site de la _FFE_ n'enregistre plus que les feuilles de match modifiées, si bien qu'un envoi prend quelques secondes au lieu de plusieurs minutes après plusieurs rondes jouées. Les envois d'un même tournoi ne s'exécutent plus en parallèle, ce qui pouvait inscrire une équipe deux fois ou supprimer les feuilles de match de l'autre envoi, et les résultats saisis pendant un envoi sont transmis par l'envoi suivant au lieu d'être considérés comme déjà envoyés. Un site de la _FFE_ qui ne répond plus ne bloque plus les envois, et un envoi qui échoue est retenté après 1, 5 puis 15 minutes

## Version 5.2.8 - 15 novembre 2026 {#v5.2.8}
- Lorsqu'une page est ré-affichée via le bouton Précédent du navigateur, chaque liste déroulante n'est générée qu'une seule fois ; on évite ainsi l'apparition d'une seconde copie inerte à côté du sélecteur de l'onglet des appariements, ce qui rendait auparavant le sélecteur de tournoi inutilisable
- _Sharly Chess_ ne se fige plus en attendant une réponse d'Internet : les requêtes vers _Sharly-Chess.com_ et d'autres services en ligne — comme les moteurs d'appariement ou la vérification des mises à jour — s'exécutent désormais en arrière-plan. L'interface (écrans, tablettes, etc.) reste donc parfaitement réactive. Sur un réseau dont la résolution de noms n'est pas encore opérationnelle (par exemple, lors de l'établissement d'une connexion via un point d'accès mobile), _Sharly-Chess.com_ est désormais signalé comme inaccessible après 3 secondes, évitant ainsi le blocage complet de l'application pendant environ 30 secondes à chaque tentative
- Lorsqu'un)e joueur·euse trouvé via la fonction de recherche en remplace un·e autre, il·elle conserve les informations associées au·à la joueur·euse remplacé·e (commentaires, mél, téléphone, montants dus ou réglés, numéro d'échiquier fixe et byes), au lieu que ces champs soient effacés
- Un·e joueur·euse retiré·e du tournoi après l'appariement de sa partie (par exemple suite à la saisie d'un forfait) peut être réintégré·e via le bouton Retourner dans le tournoi présent dans son historique, au lieu que l'application ne propose systématiquement que l'option de retrait
- Il est désormais possible de saisir un résultat sur un échiquier où l'équipe adverse n'a aligné aucun·e joueur·euse : le·la joueur·euse présent·e remporte la partie par forfait, ou le résultat est enregistré comme F-F (double forfait) si le·la joueur·euse présent·e est également absent·z ; auparavant, le bouton de saisie du résultat restait désactivé
- Sur l'onglet Appariements, les boutons  Journal et Interdit conservent désormais la même hauteur que les autres boutons d'appariement lorsqu'ils affichent un compteur, évitant ainsi tout décalage visuel
- Sur un écran de saisie géré par un contrôleur d'affichage, sélectionner une partie ouvre bien la fenêtre de résultat correspondante, évitant ainsi une erreur qui pouvait parfois ouvrir la fenêtre d'un autre échiquier (par exemple, afficher l'échiquier 1 alors que l'on a sélectionné l'échiquier 25)
- Les coups illégaux enregistrés sur un écran de saisie ne sont désormais visibles que par le personnel autorisé à les consigner, et non plus par tous les joueurs consultant l'écran

## Version 5.2.7 - 13 novembre 2026 {#v5.2.7}
- Sous macOS, la fenêtre de l'application est redimensionnée une seule fois pour s'adapter à l'onglet affiché, en conservant sa position supérieure fixe ; elle ne se déplace plus inutilement lors de son agrandissement vers l'onglet des paramètres
- Lorsque l'intitulé d'un champ passe au-dessus de sa zone de saisie, les boutons situés à côté du champ (comme ceux relatifs à l'établissement scolaire, à l'affiliation à une équipe, aux étiquettes ou au modèle de fiche de table) s'alignent désormais sur la zone de saisie plutôt que sur l'intitulé ; ce dernier est ainsi clairement dissocié du champ situé au-dessus
- Le bouton Modèles des chevalets permet à nouveau d'accéder à l'éditeur, au lieu de se contenter de fermer la fenêtre des documents
- Lors de l'impression de chevalets pour des appariements, il est désormais possible d'inclure la date et l'heure programmées de la ronde
- L'ajout, le remplacement ou la suppression d'une image dans un écran dédié permet de récupérer l'espace disque précédemment occupé dans le fichier de l'événement ; auparavant, ce fichier conservait une taille importante, correspondant à celle qu'il avait lorsque ses images les plus volumineuses y étaient stockées
- L'ouverture du formulaire d'un tournoi par équipes — pour modification ou duplication — ne génère plus d'exception non interceptée : les listes du plug-in _FFE_ ne sont désormais interrogées qu'une seule fois au lieu de deux, et les requêtes annulées par le navigateur ne sont plus consignées comme des erreurs
- Le bouton Ajouter associé au champ Établissement scolaire est désormais disponible dès l'ouverture du formulaire joueur, que la base de données des établissements scolaires français soit installée ou non ; par ailleurs, ce champ bénéficie désormais du même espacement que les autres éléments du formulaire

## Version 5.2.6 - 13 novembre 2026 {#v5.2.6}
- Sous Windows, un événement importé alors que _Sharly Chess_ était exécuté en tant qu'administrateur peut désormais être ouvert même lorsque le logiciel est lancé en mode utilisateur normal, sans être bloqué par Windows. Les événements déjà bloqués peuvent être rendus accessibles en exécutant la commande `icacls "%LOCALAPPDATA%\Sharly Chess\data" /reset /t` depuis une invite de commande ouverte en mode administrateur ; cette opération doit être effectuée avant la mise à jour pour permettre le transfert de ces événements vers la nouvelle version
- Le navigateur s'ouvre dès le démarrage de _Sharly Chess_, sans attendre indéfiniment le chargement de la page d'accueil ; par ailleurs, les événements qui ne peuvent pas être ouverts ne ralentissent plus l'affichage des autres pages
- Sous Windows, après une mise à jour, _Sharly Chess_ est relancé avec les privilèges de l'utilisateur courant, et non plus en tant qu'administrateur
- Si Windows refuse l'accès à un fichier d'événement ou de championnat, cela n'empêche plus _Sharly Chess_ de démarrer après une mise à jour : le fichier problématique reste dans le dossier de la précédente version, tandis que les autres sont correctement récupérés
- Sous Windows, les commutateurs virtuels Hyper-V (par exemple, un commutateur externe relié à la carte réseau) sont désormais pris en compte parmi les interfaces réseau disponibles, au lieu d'être ignorés. Les commutateurs créés par Windows pour ses réseaux internes (tels que le « Default Switch » ou WSL) restent, quant à eux, exclus
- Lors de l'exportation au format TRF pour un tournoi par équipes, les joueur·euses de chaque équipe sont listés selon leur ordre d'inscription — conformément aux exigences du format — et non plus selon la composition de l'équipe lors de la ronde en cours d'appariement. La composition des équipes pour les rondes jouées est déterminée par les données enregistrées
- Lorsqu'un·e joueur·euse en remplace un autre, ce sont ses propres classements qui sont pris en compte, et non ceux du·de la joueur·euse remplacé
- Lors de la mise à jour des classements, si un classement _FIDE_ ne figure plus dans la liste officielle de la FIDE, le système propose de le remplacer par celui issu de la liste nationale (par exemple, l'estimation de 1399 fournie par la _FFE_ pour un·e joueur·euse n'ayant plus de classement _FIDE_)
- Si la mise à jour des classements ne concerne que certaines sources, la fenêtre l'indique explicitement, au lieu d'afficher un message général affirmant que tout est à jour tout en laissant le bouton « Mettre à jour » actif
- L'importation de joueur·euses ne provoque plus d'erreur lorsqu'un·e joueur·euse présent dans le fichier ne possède un classement que pour une cadence différente de celle des tournois de l'événement : le système effectue alors la comparaison en se basant sur son estimation
- Les colonnes « Commentaire », « Mél », « Téléphone », « Échiquier fixe », « Identifiant _FIDE_ » et « Identifiant national » dans l'onglet Joueur·euses peuvent être affichées même si aucune donnée n'y est renseignée ; par défaut, elles restent masquées
- Lorsqu'un·e joueur·euse quitte une équipe, il n'est plus maintenu dans la composition des équipes pour les rondes suivantes. Auparavant, le système continuait de l'inclure dans l'appariement pour son ancienne équipe, ce qui entraînait l'affichage de l'adversaire à sa place sur la feuille de match ; désormais, l'échiquier correspondant est laissé vide
- Un· joueur·euse ayant déjà disputé une partie pour une équipe — y compris dans le cas d'un bye attribué lors des appariements — ne peut plus quitter cette équipe, que ce soit par un retrait de l'effectif ou par un transfert vers une autre équipe
- Une équipe ayant déjà fait l'objet d'appariements ne peut plus être supprimée (ce qui entraînerait la suppression de ses parties) ; l'option de suppression n'est donc plus proposée
- Si le moteur d'appariement ne répond pas dans un délai de 30 secondes, il est arrêté et un signalement est généré, évitant ainsi que l'application ne reste figée ; le fichier d'entrée est conservé afin que l'arbitre puisse le transmettre à l'équipe de _Sharly Chess_
- Dans les tournois par équipe au système suisse, la modification de la composition d'une équipe n'entraîne plus de changement dans les couleurs (ni, parfois, dans les adversaires) déterminées par les appariements ; par ailleurs, la règle visant à éviter que des équipes d'un même club ne s'affrontent ne conduit plus au rejet d'appariements pourtant valides, ni à l'affichage erroné d'une absence de solution
- Dans les tournois par équipe au système suisse, lorsqu'une ronde implique de nombreuses équipes de haut de classement qui ne peuvent s'affronter entre elles — comme c'est souvent le cas lors de la troisième ronde des coupes de la _FFE_, où plusieurs équipes ont remporté leurs deux premières rencontres — le calcul des appariements s'effectue désormais en une seule fois, évitant ainsi un processus qui ne parvenait jamais à son terme
- La fenêtre des documents, accessible depuis l'onglet Appariements, propose désormais les documents correspondant à la ronde actuellement affichée — y compris juste après le calcul de la ronde suivante — au lieu de rester figée sur la ronde qui était affichée lors de l'ouverture initiale de l'onglet
- Les feuilles de match (jusqu'à huit échiquiers) sont désormais imprimées dans un format plus grand, occupant toute la largeur d'une page en orientation paysage ; les fichiers PDF générés via la fenêtre des documents respectent cette mise en page. De même, les autres documents conçus en format paysage — tels que les tableaux à élimination directe — sont désormais générés en orientation paysage, aussi bien au format PDF qu'au format Word
- Si aucun arbitre n'a été spécifié dans la fenêtre des documents, le champ réservé au nom de l'arbitre sur les feuilles de match reste vide (pour permettre une saisie manuscrite), au lieu d'afficher par défaut le nom de l'arbitre principal du tournoi
- Les documents imprimés bénéficient d'une nouvelle présentation plus lisible : utilisation d'une police, d'en-têtes et de tableaux uniformes, avec un pied de page sur chaque feuillet indiquant le nom de l'événement, la date d'impression et le numéro de page. Les appariements et les résultats sont organisés autour du score, avec les points des joueur·euses indiqués sur les marges ; un espace encadré est également prévu pour permettre l'inscription manuscrite des résultats. Le palmarès, la répartition des prix et le classement par club sont présentés sous forme de tableaux
- En cas de réseau lent, la fenêtre de saisie des résultats n'affiche plus les boutons de la partie précédente pendant le chargement de la partie suivante ; cela évitait qu'un résultat saisi pour la partie précédente ne soit enregistré par erreur à la place de celui choisi pour la partie en cours
- Si le résultat d'une partie est modifié depuis un autre appareil après l'ouverture de la fenêtre de saisie, toute saisie effectuée sur cette fenêtre est refusée et un avertissement s'affiche ; par ailleurs, une action non autorisée, saisie deux fois ou transmise deux fois en raison d'un réseau lent, n'est comptabilisée qu'une seule fois.

## Version 5.2.5 - 10 novembre 2026 {#v5.2.5}
- Sur les chevalets d'équipe standard, le nom du capitaine est désormais imprimé sous le nom de l'équipe plutôt qu'au-dessus du nom de l'événement ; Par ailleurs, dans l'interface d'administration, les aperçus des modèles de fiches d'identification sont présentés avec un contour visible, permettant ainsi de distinguer les bords de chaque fiche (pour le thème clair)
- Un nouveau rapport de norme d'arbitre permet de préremplir le formulaire de norme d'Arbitre _FIDE_ (FA1) ou d'Arbitre International (IA1) pour le·la candidat·e sélectionné·e, en y intégrant les données des tournois choisis ainsi que le nom du·de la signataire (lorsqu'il est renseigné). Chaque champ reste modifiable avant l'impression ou le téléchargement du formulaire au format Word.
- Pour les joueur·euses non classé·es, le système utilise désormais l'estimation fournie par la liste de la _FFE_ (conformément au site fédéral) lorsque celle-ci diffère de l'estimation théorique liée à leur catégorie d'âge. Il peut s'agir, par exemple, d'une estimation spécifique demandée par le club, ou d'un classement de 1399 pour un·e joueur·euse ayant perdu son classement _FIDE_ dans une cadence donnée — remplaçant ainsi l'estimation par défaut basée sur l'âge (comme 799 pour un·e joueur·euse U10 en cadence rapide). De même, si la liste attribue encore à unŸe joueur·euse l'estimation d'une catégorie d'âge inférieure (alors qu'il·elle a depuis changé de catégorie), celle-ci est automatiquement remplacée par l'estimation correspondant à sa catégorie actuelle. Lors de la vérification des classements, ces estimations sont proposées pour les joueur·euses participant aux événements existants ; elles ne sont plus distinguées comme étant des valeurs saisies manuellement par l'arbitre

## Version 5.2.4 - 9 novembre 2026 {#v5.2.4}
- Les listes d'événements sont mises à jour en fonction de l'installation ou de la désinstallation des plugins ; ainsi, un événement nécessitant un module peut être ouvert dès que celui-ci est installé, sans qu'il soit nécessaire d'actualiser la page
- Dans toutes les listes pouvant être réorganisées par glisser-déposer, l'emplacement où l'élément déplacé sera déposé est matérialisé par un espace vide, plutôt que par une seconde copie de l'élément
- Sur les écrans larges, l'onglet Tournois affiche trois cartes par ligne au lieu de deux
- Le bouton « Mettre à jour » de la base de données _FIDE_ locale déclenche désormais une reconstruction de celle-ci ; auparavant, il ne se passait rien si aucune nouvelle liste n'avait été publiée par la _FIDE_ depuis l'installation de la version actuelle
- L'onglet Équipes dispose d'un champ de recherche permettant de trouver des équipes par leur nom, affiliation, fédération, capitaine ou membres de leur effectif ; la recherche est conservée même lorsque l'onglet est réaffiché (par exemple, après le déplacement d'une équipe)
- Lorsqu'une équipe n'a pas de capitaine, un avertissement s'affiche ; tous les avertissements concernant une équipe sont regroupés derrière un symbole unique, dont l'infobulle liste chaque avertissement sur une ligne distincte
- Lors d'un glisser-déposer, l'équipe déplacée apparaît sous la forme d'une carte ou d'une ligne pleine, sans apparition d'infobulles sous le curseur, tandis que l'emplacement de destination est indiqué par un espace vide
- Dans les listes d'équipes présentes sur la fiche joueur ou dans les appariements, le tri par nom ne tient compte ni de la casse (majuscules/minuscules) ni des accents
- Pour les tournois dont les appariements ne sont pas connus à l'avance, le bouton « Apparier » permet d'effectuer l'appariement et la publication d'une ronde en une seule opération ; le navigateur mémorise le choix effectué pour chaque événement
- Dans le document Statistiques exporté au format PDF, le nombre correspondant est affiché à l'extrémité de chaque barre
- Dans le sélecteur d'équipes des documents, les équipes sont classées par nom plutôt que selon l'ordre des appariements

## Version 5.2.3 - 7 novembre 2026 {#v5.2.3}
- La recherche de joueur·euses fonctionne à nouveau lorsque le tournoi est réservé à un club dont le nom contient une apostrophe

## Version 5.2.2 - 6 novembre 2026 {#v5.2.2}
- Dans le formulaire de staff, chaque résultat issu d'une recherche de joueur·euse permet de renseigner le compte — y compris les résultats chargés après les premiers (ceux qui avaient initialement ouvert la fiche du joueur) — et le bouton de filtrage, qui était inopérant, a été supprimé. Lors du remplacement d'un·e joueur·euse, les résultats chargés ultérieurement remplacent également le·la joueur·euse en question, au lieu d'en recréer un·e
- Sur la console, tous les champs ont désormais la même largeur, et les libellés des cases à cocher sont alignés avec ceux des autres champs
- L'onglet Plugg-ins de la console reflète désormais leur état (activé ou désactivé) dès qu'il est modifié ailleurs — par exemple, lors de l'importation d'un événement nécessitant une extension spécifique. De même, les fenêtres du navigateur sur l'ordinateur exécutant _Sharly Chess_ adoptent automatiquement le thème d'administration choisi dans la console, sans qu'il soit nécessaire d'actualiser le navigateur
- La base de données en ligne de la _FFE_ est désormais utilisée par défaut, en priorité sur la copie locale ; cette dernière prend le relais uniquement lorsque la base en ligne est inaccessible. Une option, disponible dans la fenêtre de gestion des bases de données, permet de désactiver ce comportement
- Les joueur·euses ne disposant pas de classement rapide ou blitz ne se voient plus attribuer leur estimation fondée sur l'âge en tant que classement national issu de la base de données locale de la _FFE_ (la base locale _FFE_ identifie à tort ces classements comme nationaux).
- L'en-tête de l'onglet Joueur·euses utilise la même source que la fenêtre de mise à jour des classements ; il ne signale donc plus de modifications qui ne seraient pas visibles dans ladite fenêtre. La base de données en ligne de la _FFE_ n'est interrogée qu'au maximum toutes les six heures, sauf en cas de modification d'une liste ou d'une intervention manuelle de l'arbitre ; par ailleurs, la modification des informations d'un·e joueur·euse ne déclenche pas de nouvelle interrogation
- La base de données des écoles françaises peut désormais être installée dans la version Flatpak pour Linux
- L'installation de la base de données des écoles françaises à partir d'un fichier n'est plus proposée ; en revanche, les autres bases de données peuvent être installées depuis un fichier, quelle que soit sa taille

## Version 5.2.1 - 4 novembre 2026 {#v5.2.1}
- Dans l'interface d'administration avec le thème clair, le compteur de joueurs filtrés ainsi que l'option mise en surbrillance dans les listes déroulantes sont bien lisibles
- Correction de l'absence de certaines bibliothèques dans la distribution Flatpak pour Linux
- Les joueurs sans club ne remportent plus les récompenses liées à des critères de club : la liste des clubs associée à un critère ne propose plus d'entrée « sans nom » pour ces joueurs, et toute entrée de ce type qui aurait été préalablement sélectionnée est désormais ignorée.

## :point_right: Version 5.2.0 - 4 novembre 2026 {#v5.2.0}
*Avec la version 5.2, Sharly Chess est prêt à être soumis aux tests de conformité de la *FIDE* dès que celle-ci ouvrira de nouveau les candidatures. Il maintient les tournois suisses dans le cadre du règlement FIDE, consigne chaque modification sortant des règles ou des recommandations de la *FIDE* et produit les fichiers TRF attendus par la *FIDE*.*

### Conformité _FIDE_ {#v5.2.0-conformité-fide}

- [Mode _FIDE_]({% link docs/running-an-event/fide-mode.fr.md %}) pour les tournois suisses, activé par défaut : les actions interdites par le règlement _FIDE_ sont refusées, sauf si le tournoi quitte le mode _FIDE_ ; une fois la première ronde appariée, un tournoi qui quitte le mode _FIDE_ ne peut plus y revenir
- Un journal de chaque modification sortant des règles ou des recommandations de la _FIDE_, comme un résultat corrigé après l'appariement de la ronde suivante ou des appariements modifiés à la main, et des paramètres modifiés en cours de tournoi, affiché sur la page des appariements et écrit en commentaires dans le TRF
- En mode _FIDE_, chaque correction de la ronde précédente est confirmée et consignée, et les rondes antérieures ne peuvent pas être modifiées ; un résultat erroné d'une ronde antérieure peut toutefois être corrigé dans le rapport de classement, sans modifier les appariements ni le classement
- Les tournois suisses par équipes consignent les corrections des rondes d'après lesquelles les suivantes ont été appariées, et les modifications du nombre de rondes et des départages, chacune ne demandant qu'une confirmation
- Après un import TRF, chaque ronde importée est comparée au moteur d'appariement, et les rondes qui diffèrent sont listées et consignées
- Les appariements manuels avertissent des parties répétées, des appariements interdits, des règles de couleurs et des exemptions attribuées par l'appariement non autorisées
- Les joueur·euses peuvent être marqué·es comme ne pouvant pas recevoir de bye (_FIDE_ C.05:6.7.4) : aucun demi-point joker ne peut alors leur être attribué
- Les départages Buchholz ne peuvent plus être choisis pour les toutes-rondes par équipes, comme pour les toutes-rondes individuels

### Classements et sources de données {#v5.2.0-classements-et-sources-de-données}

- [Listes de classement nationales]({% link docs/player-databases/index.fr.md %}) : en plus de la liste _FIDE_, les listes de quinze fédérations sont téléchargées et converties sur votre machine, pour être consultées sans connexion internet : Afrique du Sud (CHESSA), Allemagne (DSB), Angleterre (ECF), Canada (CFC), Danemark (DSU), Finlande (SELO), Indonésie (Percasi), Italie (FSI), Japon (JCF), Malaisie (MCF), Nouvelle-Zélande (NZCF), Pays-Bas (KNSB), République tchèque (LOK), Russie (CFR) et Ukraine (UCF)
  - Un·e joueur·euse trouvé·e dans une liste nationale avec un identifiant _FIDE_ reçoit ses classements, titres et fédération de la liste _FIDE_
  - Les noms sont recherchés sans tenir compte des accents ni de la casse, et les listes écrites en cyrillique peuvent être consultées depuis un clavier latin
  - Les joueur·euses conservent l'identifiant de leur fédération (numéro de licence _FFE_, numéro KNSB…) à côté de leur identifiant _FIDE_ ; il est affiché sur le formulaire et la fiche du·de la joueur·euse, avec un lien vers le site de la fédération, peut être imprimé sur les chevalets, et est importé et exporté avec les joueur·euses
  - Seules les sources de données que vous utilisez sont affichées : celles d'une fédération sont activées avec son premier évènement, et les autres peuvent être ajoutées depuis la fenêtre Sources de données
  - Une base que l'application ne peut pas télécharger (une connexion est nécessaire) peut être installée depuis un fichier que vous avez téléchargé vous-même
  - La liste _FIDE_ est vérifiée chaque jour, pour rester à un jour près de celle que publie la _FIDE_
- Nouvelle sélection du classement : chaque tournoi classe ses joueur·euses sur le premier classement qu'ils ou elles possèdent dans une séquence de classements essayés, choisie parmi des options prêtes à l'emploi, celles de la _FIDE_ en premier
  - Une séquence peut essayer la liste _FIDE_, le classement _FIDE_ donné par une liste nationale, ou le classement national, à la cadence du tournoi ou à une autre ; deux options retiennent plutôt le plus haut ou le plus bas des classements _FIDE_ et national
  - Chaque classement enregistre la liste et la date dont il provient ; le tournoi indique son type (_FIDE_, national ou estimé), et s'il a été corrigé ou emprunté à une autre cadence
  - L'arbitre peut classer un·e joueur·euse sur tout autre classement qu'il ou elle possède
  - Les joueur·euses qu'aucune liste ne classe sont classé·es sur le classement prescrit par un plug-in (selon l'âge pour la _FFE_), sinon sur la valeur Joueur·euses non classé·es du tournoi ou de l'évènement, 1400 par défaut
  - Mettre à jour › Classements des joueur·euses compare les classements des joueur·euses aux listes et montre ce qui changerait, à appliquer aux joueur·euses de votre choix ; un bandeau de l'onglet des joueur·euses signale les écarts
  - Le TRF indique la source de chaque classement utilisé pour classer les joueur·euses
- Les [tournois de plus de 30 jours]({% link docs/running-an-event/rating-periods.fr.md %}) peuvent être découpés en périodes de 30 jours au plus, chacune homologuée avec les classements en vigueur lorsqu'elle est jouée et déclarée comme un tournoi à part entière

### Publication des rondes {#v5.2.0-publication-des-rondes}

- Les nouveaux appariements peuvent être vérifiés, corrigés et imprimés avant que quiconque ne les voie : ils n'arrivent sur les écrans et les services en ligne que lorsque l'arbitre publie la ronde
  - Jusque-là, les écrans et les services en ligne (_Sharly-Chess.com_, _Chess-Results_, _FFE_, envois personnalisés) restent sur la ronde précédente
  - Une ronde peut être publiée une fois les rondes précédentes terminées, et dépubliée tant qu'elle n'a aucun résultat
  - Dans les toutes-rondes et les tournois à tables fixes (Molter, Scheveningen), les services en ligne reçoivent les appariements de chaque ronde dès qu'ils sont faits ; publier une ronde y fait passer les écrans et rend ses résultats publics. La publication remplace le bouton Terminer la ronde des toutes-rondes
  - Quand le tournoi est affiché sur des écrans ou envoyé à des services en ligne, la page des appariements signale qu'une ronde attend d'être publiée, et les résultats d'une ronde ne peuvent être saisis qu'une fois celle-ci publiée

### Toutes-rondes {#v5.2.0-toutes-rondes}

- Les toutes-rondes, individuels et par équipes, peuvent être appariés selon un calendrier saisi à la main (les nouvelles variantes à calendrier personnalisé) ou modifié après l'appariement à partir des tables de Berger
  - Le calendrier est vérifié selon les règles des toutes-rondes avant d'être enregistré (chaque paire se rencontrant une fois, ou deux, et pas trois parties de suite avec la même couleur)
  - Une fois des résultats saisis, les parties jouées aux mauvais échiquiers peuvent être corrigées, et un calendrier enfreignant les règles enregistré malgré tout, le journal et le TRF indiquant les règles enfreintes tant qu'il les enfreint
- Les doubles toutes-rondes permettent de choisir si les deux dernières rondes du premier cycle sont inversées, comme le recommande la _FIDE_ pour éviter trois parties de suite avec la même couleur
- Les joueur·euses et les équipes qui abandonnent sont supprimées du classement et leurs parties annulées, dès qu'il est impossible de disputer la moitié des rondes (précédemment seulement à la fin du tournoi)

### Résultats et exports {#v5.2.0-résultats-et-exports}

- Les parties peuvent être enregistrées comme ajournées dans les tournois suisses et toutes-rondes : elles comptent comme nulles jusqu'à la saisie de leur résultat, possible à tout moment ; le classement est indiqué comme provisoire, et le TRF donne ces parties comme des résultats inconnus. En mode _FIDE_, et dans les tournois suisses par équipes, un résultat autre que nul saisi après l'appariement de la ronde suivante demande une confirmation et est consigné
- L'export TRF est nommé selon son usage : _TRF26 (ITDX)_ pour un fichier partiel tant que le tournoi n'est pas terminé ou que des parties n'ont pas de résultat, ces parties étant des résultats inconnus ; _TRF26 (final)_ pour le rapport final, seul à contenir les corrections faites pour le rapport de classement
- Un nouvel export _PGN (toutes les rondes)_ donne les parties de toutes les rondes appariées en un seul fichier, et les deux exports PGN contiennent désormais les résultats des parties, forfaits compris, avec les dates des rondes, les identifiants _FIDE_ et les équipes des joueur·euses, et la cadence

### Tournois et prix {#v5.2.0-tournois-et-prix}

- La cadence exacte est résumée sous la cadence du tournoi, dans la notation compacte des rapports _FFE_ (90'+30", 100'x40+30" → 15'+30")
- Les groupes non cumulables peuvent être copiés dans les autres tournois de l'évènement, et les catégories de prix dans n'importe quel groupe non cumulable de l'évènement, la copie d'une catégorie générale devenant une catégorie ordinaire quand le groupe cible en a déjà une ; les critères qui sélectionnent des joueur·euses précis·es restent dans leur tournoi
- Dupliquer un tournoi conserve la base de classement des catégories de prix et la valeur complémentaire des prix
- Les boutons tournoi précédent et tournoi suivant sont de retour à côté du sélecteur de tournoi de l'onglet des appariements

### Joueur·euses {#v5.2.0-joueureuses}

- Un paramètre de format des noms (Nom Prénom / Nom, Prénom / Prénom Nom / Prénom, Nom), avec une option pour afficher les noms en capitales, définit l'affichage des noms des joueur·euses, quelle que soit la langue
- Dans les tournois suisses individuels, les joueur·euses de même classement et de même titre peuvent être départagé·es dans l'ordre de départ par tirage au sort plutôt que par ordre alphabétique

### Départages et documents {#v5.2.0-départages-et-documents}

- Les départages basés sur le classement (ARO, TPR, APRO, PTP, APPO et RTNG) peuvent donner aux joueur·euses sans classement _FIDE_ ni national un classement fixe, 1400 par défaut, au lieu de leur classement estimé
- Les règles des systèmes accélérés peuvent être imprimées, depuis les documents ou depuis les paramètres d'appariement : les règles du système, les groupes, les points virtuels accordés ronde par ronde et les joueur·euses de chaque groupe
- Les chevalets d'appariement ne sont plus générés pour les exemptions attribuées par l'appariement
- Les documents ont des boutons en haut de la page pour les imprimer et les télécharger en PDF ; les documents à remplir, comme les formulaires _FFE_ et le rapport de norme, peuvent aussi être téléchargés au format Word, avec les valeurs saisies dans leurs champs
- Une nouvelle attestation de performance Elo indique le classement _FIDE_ intermédiaire le plus élevé atteint par un·e joueur·euse pendant le tournoi, partie par partie ; elle est certifiée par l'arbitre principal·e du tournoi ou par l'arbitre choisi·e, et l'arbitre peut en modifier le texte avant de l'imprimer ou de la télécharger au format Word
- Correction des PDF enregistrés depuis Firefox, dont le texte ne pouvait pas être copié : le texte des formulaires _FFE_, de la feuille d'appariement _FFE_ et des positions Chess960 peut désormais être copié et collé

### _Sharly-Chess.com_ {#v5.2.0-sharly-chesscom}

- Amélioration de la synchronisation avec _Sharly-Chess.com_ lorsque plusieurs ordinateurs gèrent le même évènement : chacun n'envoie que ses propres modifications, un·e joueur·euse supprimé·e sur le site après avoir joué est conservé·e jusqu'à ce que l'arbitre le·la retire ou le·la garde, un·e joueur·euse déplacé·e dans un tournoi géré sur un autre ordinateur n'est plus supprimé·e, les conflits n'arrêtent plus la synchronisation, les modifications refusées par le site sont signalées, et un évènement copié demande à être reconnecté au lieu de déconnecter l'original
- Les droits d'inscription et les montants payés sur _Sharly-Chess.com_ sont importés avec les joueur·euses, et mis à jour quand ils changent sur le site ; les paiements enregistrés à l'accueil sont conservés jusque-là
- La colonne des paiements de l'onglet des joueur·euses peut être affichée avant même qu'un·e joueur·euse ait des droits d'inscription

### Interface {#v5.2.0-interface}

- Une administration rafraîchie : un aspect plus calme et plus dense, des cartes et des listes qui montrent l'état de chaque élément par une pastille de couleur, les nombres de la barre latérale à côté de ses entrées, les sections repliables des formulaires résumant leur contenu, et les champs non modifiables signalés par un cadenas
- L'administration peut être claire aussi bien que sombre : par défaut, elle suit l'apparence du système, et les réglages de la fenêtre de l'application peuvent la forcer en sombre ou en clair
- Les écrans affichés aux joueur·euses et au public ont un aspect plus net qui garde leur densité : chaque ensemble s'ouvre sur son nom et ce qu'il montre sur une ligne (« Ronde 3 · 5 parties en cours »), le chronomètre est une pastille sur cette ligne, le message d'alerte s'affiche dans un bandeau en bas de l'écran et ne défile que s'il est trop long, et le menu entre les écrans est une rangée d'onglets
- Sur les écrans de saisie des résultats, les parties à saisir affichent un bouton Saisir et les parties saisies passent au second plan, la dernière saisie restant surlignée en vert ; sur un téléphone, chaque partie est une carte
  - Les fenêtres de saisie des résultats et de pointage ont de grands boutons, les forfaits réservés à l'arbitre étant mis à part, et les boutons répondent de manière fiable sur les tablettes
- Les chronomètres et le message d'alerte ont des couleurs fixes : un chronomètre passe du vert à l'orange puis au rouge, et le message s'affiche dans un bandeau jaune
- Chaque onglet du navigateur porte le nom de sa page et de son évènement, pour distinguer plusieurs onglets ouverts

### Application {#v5.2.0-application}

- Les évènements sont sauvegardés automatiquement aux moments clés (avant d'apparier ou de désapparier une ronde, de modifier un résultat, de répartir les joueur·euses ou de mettre à jour l'application), pour que l'arbitre puisse revenir rapidement à un état antérieur si nécessaire ; une sauvegarde peut être restaurée à la place de l'évènement ou à côté, les sauvegardes sont conservées à côté du dossier de données et non à l'intérieur, pour que chaque dossier puisse être déplacé sans l'autre, et vous pouvez choisir votre propre dossier de sauvegarde
- Un seul _Sharly Chess_ fonctionne sur un dossier de données : le relancer ouvre celui qui tourne dans le navigateur au lieu de démarrer un second serveur sur un autre port, qui écrirait dans les mêmes évènements
- Sous Windows, les données sont enregistrées dans les données locales des applications (`%LOCALAPPDATA%\Sharly Chess\data`) au lieu des Documents, que des services cloud comme OneDrive peuvent synchroniser et ainsi bloquer les évènements pendant que _Sharly Chess_ y écrit
  - Les données de l'ancien dossier par défaut sont déplacées au premier démarrage, l'ancien dossier étant supprimé une fois la copie vérifiée
  - Un dossier choisi dans OneDrive, Google Drive, Dropbox ou iCloud Drive est déplacé si l'utilisateur·ice l'accepte
- Les paramètres de mise à jour de la fenêtre principale de l'application sont déplacés dans un nouvel onglet À propos
- Fermer la fenêtre principale de l'application pendant que le serveur fonctionne demande une confirmation, puisque les navigateurs, les écrans et les autres ordinateurs ne peuvent alors plus joindre l'application

### _FFE_ (Fédération française des échecs) {#v5.2.0-ffe-fédération-française-des-échecs}

- Le procès-verbal (T2) _FFE_ commence par les évènements consignés pour les tournois choisis
- Les titres d'arbitre _FFE_ suivent la réforme de 2026 (Arbitre Jeune, Match, Club et Open) ; le titre d'arbitre _FIDE_ (FA ou IA) est renseigné depuis la base _FFE_, et les comptes existants sont convertis selon les règles de transition de la DNA, les ancien·nes arbitres Élite devenant arbitres _FIDE_ ou internationaux·ales
- Recherches plus rapides dans la base _FFE_ en ligne, surtout avec le filtre de fédération, et rapprochement des joueur·euses importé·es beaucoup plus rapide ; les joueur·euses dont la base _FFE_ a tronqué ou abrégé le nom (comme `MERCIER-PIQUEM.` pour Mercier-Piquemal) sont trouvé·es à partir de leur nom complet, par les recherches en ligne et dans la base installée et lors du rapprochement des joueur·euses importé·es

## Version 5.1.8 - 19 octobre 2026 {#v5.1.8}
- Les tournois accélérés peuvent de nouveau être envoyés sur le site web de la _FFE_
- When a penalty such as the forfeit penalty of the _FFE_ cups changes the winner of a team match, the next round is now paired on the corrected result, as the standings already showed
- Lorsqu’une sanction telle que la pénalité pour forfait lors des coupes _FFE_ modifie le vainqueur d’une rencontre par équipes, les appariements du tour suivant sont établis sur la base du résultat rectifié, conformément au classement déjà conforme

## Version 5.1.7 - 18 octobre 2026 {#v5.1.7}
- Mise à jour des paramètres d'accélération des appariements lors des ajouts/suppression/edition des joueur·euses pour garder les groupes d'appariements inchangés
- Conservation de la couleur aléatoire lors de l'édition des paramètres d'appariement sans apparier

## Version 5.1.6 - 14 octobre 2026 {#v5.1.6}
- La sauvegarde des propriétés des tournois ne Saving the tournament properties no longer switches off the protection of players of the same club (or any other prohibited-pairings setting) or resets the order of the teams
- Individual round robins (single and double) can be paired with only two players, as team round robins already could with two teams

## Version 5.1.5 - 12 octobre 2026 {#v5.1.5}
- Sur Linux, la langue, l fédération et le format de date sont conservés lorsque _Sharly Chess_ est mis à jour, et l'application n'ajoute plus de lignes dans `~/.bashrc` à chaque démarrage
- Avec l'accélération de Bakou, le groupe A est maintenant calculé à partir des joueur·euses arrivé·es au moment du premier appariement, même si les paramètres d'appariement ont été sauvegardés avant l'arrivée de nouveaux·elles joueur·euses
- Une exemption, valant un demi-point ou zéro point, compte désormais comme un flotteur descendant, tout en conservant sa valeur pour le calcul du Sonneborn-Berger
- Les numéros de ronde peuvent être placés sur les chevalets, et la date de début du tournoi n'est plus celle de fin
- Les attestations de stage pratique _FFE_ reflètent la réforme des titres d'arbitre : AFMatch, AFClub et AFOpen

## Version 5.1.4 - 7 octobre 2026 {#v5.1.4}
- Importer un tournoi au format TRF ne marque plus les joueur·euses comme ayant abandonné
- Les tournois Keizer peuvent être envoyés sur _Sharly-Chess.com_, avec le score Keiser des joueur·euses sur lmes appariements et les classements
- Les classements envoyés à _Sharly-Chess.com_ montrent show the ranking criteria as in _Sharly Chess_: the points appear once, where they stand among the tie-breaks, the first criterion is in bold, and tied players share a rank
- New soft constraint for prohibited pairings, avoided as much as the pairing rules allow, used by the _FFE_ team cups to keep teams of the same club apart
- Un nouveau document « Appariements par équipe » présente les matchs par équipe en un seul tableau, avec les points de match des équipes et sans les joueur·euses
- Les écrans d'affichage des appariements par échiquier des évènements par équipe peuvent cacher les joueur·euses, pour permettre aux capitaines de trouver leur équipe en un clin d'œil ; les entêtes des matchs affichent le nombre de points de match des équipes et le score des matchs

## Version 5.1.3 - 4 octobre 2026 {#v5.1.3}
- Sur Linux, le serveur démarre à nouveau sans affichage, en mode console
- Les départages de confrontation directe avec résultats manquants suivent désormais l'article 6.3 du HandBook de la _FIDE_, et le départage AOB est affiché avec trois décimales
- Les compétitions scolaires françaises incluent une phase départementale par équipe et couvrent désormais les lycées : une catégorie (écoles, collèges, lycées) est choisie dans les propriétés du tournoi, les lycées jouent sur 4 échiquiers avec des équipes d'au plus 5 membres dont au moins 1 fille et 1 garçon
- La mise à jour des classements des joueur·euses depuis le mémo avant d'apparier la première ronde ne court-circuite plus la fenêtre demandant quoi faire avec les joueur·euses absent·es (qui étaient automatiquement apparié·es)

## Version 5.1.2 - 1er octobre 2026 {#v5.1.2}
- Les byes (demi-point et point entier) et les absences sont maintenant envoyées à _Sharly-Chess.com_, dont les grilles américaines montraient une cellule vide et un nombre incorrect de points
- Le bouton « Toutes absentes » de la fenêtre de pointage des équipes « Toutes présentes »
- Désapparier un échiquier ne renumérote plus les autres tables de la ronde

## Version 5.1.1 - 29 septembre 2026 {#v5.1.1}
- Les tournois peuvent être importés depuis des fichiers TRF06 et TRF16 ; la fenêtre d'importation liste tous les ajustements effectués pour pallier les manques de ces anciens formats
- Les systèmes de score où deux nulles rapportent plus qu'une victoire et une défaite sont refusés, ainsi que les byes qui rapportent plus qu'une victoire ou, dans le système de score standard, une valeur autre que 1, ½ ou 0
- Les noms d'équipe contenant des caractères non pris en charge par le site de la _FFE_ (comme le « œ » de « Sacré Cœur ») ne provoquent plus l'échec du téléversement des compétitions par équipes
- Lors de l'utilisation du jeu de règles du championnat scolaire français, la compétition est automatiquement positionnée pour le téléversement vers le site de la _FFE_, avec la division « finale nationale » présélectionnée pour la phase finale
- Les joueur·euses supprimé·es (suite à la suppression de joueur·euses non apparié·es ou lors d'un import remplaçant les joueur·euses existant·es) sont désormais également supprimé·es sur _Sharly-Chess.com_ et ne sont plus réintégré·es lors de la synchronisation suivante ; les joueur·euses réimporté·es conservent le lien avec leur inscription sur _Sharly-Chess.com_
- La mise à jour des joueur·euses _FFE_ permet désormais de retrouver les joueur·euses dont le numéro de licence est erroné ou inconnu — en utilisant leur identifiant _FIDE_ ou, à défaut, leur nom et leur date (ou année) de naissance — et propose le numéro de licence correct ; la comparaison des noms ne tient pas compte de la casse ni des accents ; les joueur·euses toujours non identifié·es par leur numéro de licence (ou leur identifiant _FIDE_ pour la base de données _FIDE_) sont mis·es en évidence dans la fenêtre de mise à jour
- Les joueurs ne possédant pas d'identifiant _FIDE_ dans la base de données _FFE_, ou ayant un identifiant _FIDE_ égal à 0 dans un fichier importé, ne bloquent plus la synchronisation avec _Sharly-Chess.com_
- Sur les écrans de classement, les noms de clubs trop longs sont tronqués avec des points de suspension au lieu de passer à la ligne
- Les classements des championnats affichent le club des joueur·euses (à l'écran et à l'impression) ainsi que leur année de naissance (à l'écran)
- L'année de naissance des joueur·euses est désormais affichée sur _Chess-Results_

## :point_right: Version 5.1.0 - 24 septembre 2026 {#v5.1.0}
- Système d'appariement coupe (élimination directe), pour les évènements individuels et par équipes
  - Élimination simple et double, avec des matchs en une partie ou aller-retour (couleurs inversées)
  - Match pour la troisième place, belle de grande finale, règles d'attribution des couleurs (alternance, meilleure tête de série avec les Blancs, tirage au sort)
  - Tirage par groupes (club, fédération ou affiliation), avec aperçu en direct du tableau
  - Matchs à égalité décidés par des départages de qualification, ou par l'arbitre après un barrage
  - Classement selon le tour atteint, nouveau document **Tableau de la coupe** (tableau ou programme)
- Les chevalets peuvent désormais être conçus avec un éditeur visuel intégré
  - Bibliothèque de modèles : création, duplication, import et export de modèles, communs à tous les évènements
  - Les modèles sont accessibles depuis la fenêtre Documents
- Les paramètres de langue, de fédération et de format de date passent du navigateur à la fenêtre principale de l'application
- Les plug-ins s'installent et se désinstallent désormais depuis la fenêtre principale de l'application
- L'export d'évènement (au format SCE) est déplacé dans la fenêtre de configuration de l'évènement
- L'interface d'administration s'adapte aux écrans de téléphone
- Les compétitions par équipes peuvent être mises en ligne sur le site de la _FFE_ : les équipes et les feuilles de match sont remplies à partir du tournoi avec le compte de groupe, pour la compétition, la division et le groupe choisis dans les propriétés du tournoi
- Les tournois par équipes peuvent être exportés au format _Papi_, qui les décrit comme des tournois individuels au système suisse
- La recherche de joueur·euses peut être affinée par fédération, genre, catégorie d'âge et club (plus licence et ligue pour les recherches _FFE_), et les filtres peuvent être remplis d'un coup à partir des critères de n'importe quel tournoi de l'évènement
- Les joueur·euses d'un même club sont séparé·es, autant que possible, lors de la répartition sur des tournois équilibrés
- Un rappel de mise à jour des données des joueur·euses est affiché avant la répartition dans les tournois et avant la génération des chevalets
- Exclusion des joueur·euses (ou équipes) n'ayant pas disputé 50 % de leurs parties (ou matchs) dans les toutes-rondes, conformément à l'article 6.6 de la _FIDE_
- Demande de confirmation de fin de ronde lors du passage à la ronde suivante d'un toutes-rondes individuel
- Les résultats saisis sur un écran d'appariement d'administration sont désormais notifiés immédiatement aux autres écrans d'administration
- La différence de classement est désormais envoyée à _Chess-Results_ (le facteur K _FIDE_ est enregistré avec le·la joueur·euse)
- Les tournois par équipes appariés sur tables fixes (Molter) impriment le document d'appariements, avec ses options, à la place des feuilles de match
- Les bonus / pénalités ne peuvent plus être attribués à un·e joueur·euse d'un évènement par équipes : ils s'appliquent aux équipes entières
- La taille maximale des équipes est respectée lors de l'import de joueur·euses depuis un fichier CSV, et les équipes vidées par un import avec écrasement sont supprimées
- Correction : le classement par équipes des tournois sur tables fixes (Molter) affiche les points de partie et les départages, qui étaient tous à zéro


## Version 5.0.4 - 10 septembre 2026 {#v5.0.4}
- Amélioration de la barre de navigation compactée sur la page d'accueil
- Suppression des mentions aux « modales »
- Les points pour les équipes absentes peuvent être définis
- Le classement par équipe compte le nombre de rondes où les équipes ont été absentes dans une nouvelle colonne **F**
- Correction : on ne demande plus les valeurs des points de match pour les tournois Molter (non utilisés)
- Correction : l'éditeur des compositions d'équipe groupe correctement les rondes avec la même composition
- Correction : une ronde qui utilise la même composition que la ronde précédente s'appuie sur la composition effectivement utilisée
- Il est désormais possible de configurer une équipe pour qu'elle n'aligne aucun joueur lors d'une ronde, avant même l'appariement
- Correction : l'option d'avertissement en cas d'alignement non conforme à l'ordre de la liste des joueurs est de nouveau prise en compte
- Correction : la colonne « forfait » manquait sur les écrans de classement
- Correction : le « bye » (exemption) d'une équipe est pris en compte de la même manière pour les départages et pour le classement
- Correction : un match perdu par forfait est considéré comme non joué dans les calculs de départage, pour les deux équipes

## Version 5.0.3 - 4 septembre 2026 {#v5.0.3}
- Correction du statut d'erreur après ré-authentification sur _Sharly-Chess.com_
- Correction de l'export _Papi_ pour ne plus avertir que les départages manqueront sur le site web _FFE_ lorsque les points apparaissent en premier départage
- Une indication claire est donnée dans le cas où un fichier d'évènement est verrouillé par une autre application (antivirus, synchronisation de drive...)
- Affichage d'un message d'erreur plus clair lorsque le moteur d'appariement échoue
- Amélioration de l'affichage des numéros des tables fixes
- Les clients se basent désormais sur l'heure du serveur uniquement pour l'affichage des chronomètres
- Amélioration de l'affichage des chronomètres
- Network clients can now open screens, rotators, and display controllers by clicking anywhere on their card or list row
- Le crayon d'édition sur les colonnes éditables est désormais toujours visibles au lieu de n'apparaître qu'au survol
- Suppression du crash lorsque la base de données _FIDE_ n'a pas encore été mise à jour au format de la version 5
- L'icône d'avertissement sur le système d'appariement sur la liste des tournois montre une explication au survol

## Version 5.0.2 - 28 août 2026 {#v5.0.2}
- Correction de l’accès aux écrans rotatifs et aux pilotes d’écrans depuis le réseau
- Les résultats de la recherche de joueur·euses se ferment désormais lorsque l’on clique en dehors
- Lors de la création de plusieurs joueur·euses à la suite, seuls le tournoi et l’équipe sont désormais conservés pour le joueur suivant
- Correction d’un bug concernant la prise en compte du propre score Keizer du·de la joueur·euse

## Version 5.0.1 - 27 août 2026 {#v5.0.1}
- Correction d’une erreur lors de la récupération des événements depuis la version 4.2.8
- Correction des documents de chevalets

## :point_right: Version 5.0.0 - 26 août 2026 {#v5.0.0}

- Prise en charge des compétitions par équipes (appariements suisse, toutes-rondes, Scheveningen et Molter)
- Gestion des Grands Prix – agrège les résultats de plusieurs tournois indépendants.
- Réorganisation de la console en onglets
- Ajout de vues sous forme de liste aux pages d'administration basées sur des cartes, avec les informations clés en colonnes et des détails extensibles
- Vitesse de l'application considérablement améliorée
- Gestion conforme des titres _FIDE_
  - Distinction entre les titres _FIDE_ mixtes et féminins
  - Affichage intelligent des titres _FIDE_ (les deux sont affichés lorsque cela est pertinent, le titre féminin est masqué lorsque le titre mixte prévaut)
  - Remplissage automatique des titres _FIDE_ à partir de la base de données de la _FIDE_
- Meilleure gestion des appariements et des accélérations
  - Système d’appariement Keizer – idéal pour les tournois internes de club
  - Accélérations personnalisées – accélération définie ronde par ronde
  - Système accéléré à score initial – points virtuels attribués aux joueur·euses individuellement
  - Préparation des paramètres d'appariement avant d'apparier et visualisation à n'importe quel moment
  - Avertissement lorsque les premiers groupes d'accélération comportent un nombre impair de joueur·euses à la ronde n°1
- Meilleure gestion des classements
  - Les points de partie constituent un critère de classement à part entière, à côté des critères de départage
  - Des points de bonus/pénalité peuvent être donnés aux joueur·euses (Enregistrement TRF26 299)
- Amélioration de la gestion des tables fixes
  - Les tables normalement attribuées à des joueur·euses ne restent plus vides
  - Possibilité d'attribuer n'importe quel numéro de table comme table fixe sans créer de doublons
  - Gestion correcte de la modification de l'attribution d'une table fixe en cours de tournoi, tout en conservant les attributions de tables des rondes précédentes
  - Tri par ordre d'appariement ou par numéro d'échiquier de la vue d'administration des appariements, du document d'appariements et des écrans d'appariement pour les utilisateurs
- Fonctionnalités spécifiques à la _FFE_ pour les tables fixes (pour compatibilité avec les appariements affichés sur le site _FFE_)
- Création d’étiquettes personnalisées pouvant être attribuées aux évènements pour faciliter le filtrage
- Création d'évènement autorisée pour le niveau d'accès 
- « Organisation »
- Ajout de la fédération Curaçao (CUR)
- Désignation des membres du staff comme arbitres, en plus des rôles d'arbitre en chef et arbitre adjoint·e, et prise en compte dans les documents des tournois et dans les exports _Chess-Results_
- Amélioration de la gestion des prix
  - Ajout d’un moyen rapide de générer des catégories de prix par catégorie d’âge et tranche Elo
  - Ajout d'une catégorie de prix dupliquée immédiatement après l'originale
  - Duplication des prix lors de la duplication d'un tournoi
- Renommage des familles d'écrans en « écrans multiples »
- Gestion des menus entièrement repensée pour une meilleure expérience
- Amélioration des écrans existants
  - Prise en compte correcte du nombre de colonnes configuré dans les écrans de pointage
  - Affichage de lignes verticales entre les colonnes
- Nouveau plugin Chess960 pour afficher les positions de départ
- Amélioration des rapports de normes
  - Les rapports de normes générés avant la fin du tournoi supposent désormais que les joueurs disputeront les rondes restantes pour l'application des règles 1.5.6a et 1.4.3d
  - Le calcul des normes de titre prend désormais en compte les titres féminins : les adversaires détenant un titre de GMF ou MIF sont correctement comptabilisées pour les exigences des règles 1.4.5 et 1.4.3d, même lorsqu'elles détiennent également un titre mixte
- Ajout d'une option dans le document d'appariements pour inclure une colonne « Fédération »
- Téléversement personnalisé des documents HTML

## Version 4.2.8 - August 11, 2026 {#v4.2.8}
- Correction de l'export _FFE_ du départage Sonneborn-Berger pour les victoires à trois points
- Empêche l’ajout et l’import de joueur·euses avec des classements invalides

## Version 4.2.7 - 1er août 2026 {#v4.2.7}
- Activation des mises à jour en version 5

## Version 4.2.6 - 22 juillet 2026 {#v4.2.6}
- Correction de la création des tournois lorsque le plug-in _FFE_ est désactivé
- Autorisation des départages basés sur le classement pour les tournois toutes-rondes

## Version 4.2.5 - 13 juillet 2026 {#v4.2.5}
- Correction de la récupération des versions précédentes
- Les rapports de norme des détentrices du titre GMF incluent maintenant la norme MI

## Version 4.2.4 - 1er juillet 2026 {#v4.2.4}
- Correction des doubles soumissions de formulaires avec la touche `Entrée`
- Suppression des espaces à la fin des noms des clubs
- Correction de l'absence du bouton `Forfait définitif` sur la modale d'historique des joueur·euses

## Version 4.2.3 - 27 juin 2026 {#v4.2.3}
- Correction de la répartition des joueur·euses par critères
- Échappement des caractères spéciaux dans les textes des chronomètres
- Correction de l'affichage des joueur·euses sur l'affichage des appariements par ordre alphabétique avant appariement

## Version 4.2.2 - 18 juin 2026 {#v4.2.2}
- Correction de l'export des tables fixes pour les tournois non commencés

## Version 4.2.1 - 16 juin 2026 {#v4.2.1}
- Clarification des actions à effectuer sur les joueur·euses absent·es lorsque plus de la moitié sont absent·es
- Correction de la couleur de fond par défaut des écrans
- Correction de la redirection des contrôleurs d'affichage après saisie de résultats ou pointage
- Correction de l'import de tournois d'écoles depuis _Sharly-Chess.com_
- Correction de l'import des départages en TRF26

## :point_right: Version 4.2.0 - 3 juin 2026 {#v4.2.0}
- Ajout d'un nouveau document récapitulant les normes atteintes ou prévoyant les normes atteignables pour la ronde finale
- Ajout d'options au document de norme pour le nombre de rondes et le type d'événement
- Ajout de calculs détaillés au rapport de norme pour faciliter la validation
- Ajout de la suppression automatique de certaines parties jouées afin de réaliser plus de normes
- Correction d'un bug de calcul de norme qui considérait incorrectement les CM et WCM comme détenteur·ices de titre
- Ajout de la prise en charge de l'exemption de norme 1.4.2c (forfaits à la dernière ronde)
- Import/export TRF26
- Ajout de documents de classement par équipe personnalisés
- Amélioration de la détection de la connexion Internet
- Ajout des délais d'expiration manquants à la synchronisation _Sharly-Chess.com_
- Empêche le déplacement de joueurs d'un tournoi synchronisé vers un tournoi non synchronisé sur _Sharly_Chess.com_
- Clarification du téléversement des règlements sur le site _FFE_

## Version 4.1.4 - 13 mai 2026 {#v4.1.4}
- Utilisation d'intervalles de catégories pour les critères d'âge des prix
- Correction de l'erreur 500 avant appariement sur les écrans de saisie des résultats en cas d'échiquiers fixes

## Version 4.1.3 - 9 mai 2026 {#v4.1.3}
- Correction du numéro d'appariement utilisé à la place du classement sur la page de classement de l'Onglet Appariements

## Version 4.1.2 - 8 mai 2026 {#v4.1.2}
- Correction d'un bug sur le départage « Confrontation directe »

## Version 4.1.1 - 8 mai 2026 {#v4.1.1}
- Correction de la redirection après édition des joueur·euses depuis l'onglet Appariements
- Prise en compte du plus haut numéro lorsque les deux joueur·euses ont une table fixe
- Correction du statut de pointage des joueur·euses pour les tournois non démarrés

## :point_right: Version 4.1.0 - 7 mai 2026 {#v4.1.0}
- Système de pointage permanent
- Synchronisation des pointages et des établissements scolaires français avec _Sharly-Chess.com_
- Ouverture/fermeture du pointage en ligne de _Sharly-Chess.com_ depuis la modale de pointage
- Nouveaux départages : STD, TPN et RTNG
- Mise à jour des départages BH, FB et des scores ajustés SB selon l'article C07.16 Handbook de la _FIDE_
- Simplification des critères des tournois, maintenant inclus dans la modale d'édition
- Création simple de critères de prix depuis la modale des catégories de prix

## Version 4.0.6 - 3 mai 2026 {#v4.0.6}
- Correction des raccourcis clavier
- Recherche des nouvelles versions sur _GitHub_ seulement toutes les heures
- Inversion du résultat lors de l'inversion de couleurs d'un échiquier
- Correction du remplacement entre elles des écoles sans UAI

## Version 4.0.5 - 23 avril 2026 {#v4.0.5}
- Correction du calendrier des rondes sur le téléversement _Chess-Results.com_
- Ajout de la colonne _check_in_ dans les exports CSV
- Téléchargement de la base _FIDE_ depuis _GitHub_
- Diminution importante du temps de mise à jour de la base locale _FFE_
- Téléchargement de la base _FRA Schools_ depuis _GitHub_

## Version 4.0.4 - 18 avril 2026 {#v4.0.4}
- Correction d'une erreur sur les changements de date Fixed error when changing the date multiple times on creation
- Correction de la navigation entre les rondes pour les tournois toutes-rondes
- Ajout de champs pour les joueur·euses dans la synchronisation avec _Sharly-Chess.com_ (fédération, ligue _FFE_, licence _FFE_, commentaire)

## Version 4.0.3 - 8 avril 2026 {#v4.0.3}
- Correction du _scrolling_ sur les formulaires longs en cas d'erreur
- Ajout d'options de duplication d'évènement pour inclure les appariements et définir une date de début
- Correction des dates des rondes non sélectionnées par défaut
- Correction du calcul du départage Koya
- Interdiction d'avoir plusieurs critères de prix semblables dans une catégorie de prix
- ordonnancement des grilles Berger par classement par défaut
- Consistence de l'ordre des catégories de prix

## Version 4.0.2 - 6 avril 2026 {#v4.0.2}
- Invalidation des dates de naissance des joueur·euses inférieures à 1900
- Export systématique des années de naissance des joueur·euses dans l'export CSV
- Mailleur affichage des exceptions d'appariement
- Correction de l'assignation des prix dans les cas complexes
- Correction des tournois qui restent téléversables vers _Sharly-Chess.com_ après un téléversement manuel
- Correction d'une contrainte d'unicité des noms des tournois lors de l'import depuis _Sharly-Chess.com_

## Version 4.0.1 - 3 avril 2026 {#v4.0.1}
- Correction des champs désactivés dans la modale d'évènement
- Correction de la mise à jour des joueur·euses
- Correction de la sélection au clavier dans la recherche des joueur·euses

## :point_right: Version 4.0.0 - 2 avril 2026 {#v4.0.0}
- Intégration avec _Sharly-Chess.com_
- Amélioration de la navigation grâce à des raccourcis clavier
- Ajout du calendrier des rondes sur les tournois
- Amélioration des modales de mise en ligne des plug-ins _FFE_ et _Chess-Results_
- Packaging Flatpak pour Linux
- Renommage du menu _Mettre en ligne_ en _Transfert de données_
- Calcul automatique des dates des évènements à partir de celles des tournois
- Ajout d'une option pour autoriser les joueur·euses dans plusieurs tournois
- Ajout des colonnes _rating_ et _rating_type_ dans les exports CSV
- Clarification du nommage des genres
- Affichage des joueur·euses absent·es au-dessus des joueur·euses non apparié·es sur l'onglet Appariements
- Ajout d'un mémo invitant les arbitres à mettre à jour les classements des joueur·euses avant d'apparier pour les tournois se déroulant sur plusieurs périodes _FIDE_
- Ajout des totaux dû/payé sur les listes de pointage
- Ajout d'une option de tri pour l'impression des listes des participant·es
- Déplacement des options de mise en ligne automatique sur les modales de mise en ligne
- déplacement de la mise en ligne des règlements sur un bouton de la modale _FFE_
- Déplacement du bouton de synchronisation _ChessEvent_ dans le menu _Transfert de données_
- Ajout des informations de handicap de cadence sur les cartes des tournois

## Version 3.6.8 - 29 mars 2026 {#v3.6.8}
- Correction du calcul de la confrontation directe pour les tournois double rondes
- Correction des sélecteurs horaires sur les navigateurs Firefox
- Suppression du flash de rafraîchissement sur les navigateurs Firefox
- Correction de l'incohérence de certains formulaires après une erreur

## Version 3.6.7 - 24 mars 2026 {#v3.6.7}
- Correction de l'export ODS des joueur·euses
- Encodage UTF-8 pour les exports CSV
- Retour au tournoi à partir de la première ronde sans appariement
- Correction du document « liste des joueur·euses » lors des joueur·euses n'ont pas de club

## Version 3.6.6 - 15 mars 2026 {#v3.6.6}
- Correction du pointage sur les tournois déjà commencés
- Correction des départages manuels sur la page de classement
- Correction du message d'erreur lorsque l'appariement est impossible

## Version 3.6.5 - 6 mars 2026 {#v3.6.5}
- Minimisation de la taille des drapeaux des fédérations
- Accélération de la mise à jour de la base locale des joueur·euses de la _FFE_

## Version 3.6.4 - 3 mars 2026 {#v3.6.4}
- Correction des lenteurs sur la recherche des joueur·euses
- Correction de la suppression du critère de recherche sur l'onglet Appariements après l'entrée d'un résultat
- Correction de l'accès aux rapports de normes
- Interdiction de l'accès aux bases de données locales avant la fin de leur génération

## Version 3.6.3 - 24 février 2026 {#v3.6.3}
- Correction de la visibilité des écrans rotatifs
- Restriction des documents à ceux qui peuvent être générés
- Correction de la lenteur après génération d'un document
- Ajout des champs manquants sur le formulaire FFE d'indemnisation des arbitres

## Version 3.6.2 - 20 février 2026 {#v3.6.2}
- Correction de l'import de joueur·euses au format CSV avec un seule colonne
- Correction du calcul des normes de joueur·euse
- Ajout d'une note indiquant que le calcul des normes est basé seulement sur les parties jouées
- Correction des normes féminines inaccessibles

## Version 3.6.1 - 19 février 2026 {#v3.6.1}
- Correction de l'accès au modal de téléversement _FFE_
- Correction des titres d'arbitre _FFE_ sur les comptes
- Non prise en compte des joueur·euses sans partie jouée dans le classement par établissement
- Correction du nombre de joueur·euses titré·es sur les rapports de norme

## :point_right: Version 3.6.0 - 18 février 2026 {#v3.6.0}
- Montée de version du moteur _bbpPairings_ en v6.0.0
- Import des évènements depuis des fichiers SCE
- Promotion de l'exportation au format SCE
- Import des joueur·euses au format CSV
- Suppression de tou·tes les joueur·euses on apparié·es en une fois
- Affichage de l'historique des joueur·euses sur le document « grille américaine »
- Répartition des joueur·euses dans les tournois
- Ajout du critère Commentaire
- Amélioration des documents des prix
- Ajout d'un lien manquant sur les cartes des écrans de familles
- Correction des formulaires _FFE_ T2 et indemnisation de l'arbitre

## Version 3.5.2 - 7 février 2026 {#v3.5.2}
- Suppression de la transparence de l'entête des tableaux
- Correction de la tombola en l'absence de joueur·euses
- Correction du bouton _Tous / En jeu_ de l'onglet Appariements

## Version 3.5.1 - 28 janvier 2026 {#v3.5.1}
- Correction du document d'appariement par ordre alphabétique
- Utilisation du score à la place du résultat sur le popup d'historique des joueur·euses

## :point_right: Version 3.5.0 - 26 janvier 2026 {#v3.5.0}
- Renommage du menu « Impression » en « Documents »
- Refonte de l'onglet Joueur·euses
  - Le tri peut s'effectuer sur chaque colonne
  - La recherche par nom et par club est globalisée
  - Gestion dynamique des colonnes pour correspondre à l'usage
  - Le téléchargement s'effectue maintenant sur les résultats de la recherche
- Améliorations du plug-in _FFE_
  - Mise à jour des joueur·euses par numéro de licence _FFE_, ID _FIDE_ (nouveau), puis nom/DdN
  - Ajout des formulaires FFE
- Améliorations du plug-in _Compétitions scolaires françaises_
  - Mise à jour des données des écoles après leur création
  - Ajout des établissements dans les statistiques
  - Ajout d'une option pour ne faire figurer que les équipes complètes dans le classement par établissement
  - Ajout du classement global des établissements sur le classement par établissement
  - Possibilité de cacher les UAI des établissements pour l'export sur le site _FFE_
  - Amélioration de l'interface d'ajout des joueur·euses (établissement conservé)
- Nouveau type de prix _Hybride_
- Amélioration du filtrage des joueur·euses sur l'onglet Joueur·euses
- Suppression des événements archivés
- Ajout d'options aux écrans d'affichage des appariements par ordre alphabétique pour afficher plus de joueur·euses avec les informations minimales
- Amélioration du message d'erreur à l'exécution dans un dossier sans droit d'écriture
- Par défaut, affichage des joueur·euses non apparié·es sur les écrans et les familles d'écrans
- Correction de la création d'ensembles de catégories de joueur·euses
- Correction du problème des classements supprimés non pris en compte lors de la mise à jour des joueur·euses
- Correction du texte des infobulles des normes des joueurs.
- Correction de l'affichage du·de la premier·e/dernier·e joueur·euse sur les cartes des familles

## Version 3.4.7 - 14 janvier 2026 {#v3.4.7}
- Utilisation par défaut de menus sur les familles d'écrans
- Suppression des timeouts lors des mises à jour d'un grand nombre de joueur·euses sans licence _FFE_ depuis la base en ligne

## Version 3.4.6 - 13 janvier 2026 {#v3.4.6}
- Correction de l'affichage des chronomètres des écrans rotatifs depuis les contrôleurs d'affichage
- Activation automatique du plug-in _FFE_ lors du choix de la fédération FRA
- Actualisation de la liste des réseaux sur la console

## Version 3.4.5 - 8 janvier 2026 {#v3.4.5}
- Mise à jour de la console après récupération d'une configuration d'une version précédente
- Modification des dates des chronomètres par lot
- Correction de l'export PGN en cas d'exempt

## Version 3.4.4 - 3 janvier 2026 {#v3.4.4}
- Correction d'une erreur de permission à la connexion/déconnexion
- Permissions du compte anonyme pour les nouveaux comptes
- Ajout d'un avertissement sur le classement pour les joueur·euses n'ayant joué aucune partie sur l'échiquier
- Mise à jour des joueur·euses avec de nouvelles licences _FFE_
- Correction de la mise à jour des rôles des comptes
- Application des permissions par tournoi sur tous les tournois
- Modification de la langue de la session après changement dans la configuration de l'application
- Utilisation des messages d'alerte des écrans rotatifs prioritairement à ceux des écrans
- Ajout des plugins sur les cartes des évènements
- Affichage des cartes des évènements avec des plug-ins désactivés

## Version 3.4.3 - 21 décembre 2025 {#v3.4.3}
- Affichage plus clair des erreurs lors des mises à jour
- Correction de l'impression des statistiques
- Correction de la recherche des joueur·euses sur la base locale _FFE_
- Correction de l'affichage des appariements sur le site FFE pour les tournois accélérés
- Édition des groupes d'appariement pour les systèmes autres que Bakou

## Version 3.4.2 - 17 décembre 2025 {#v3.4.2}
- Correction de l'ordre d'affichage des évènements avec les mêmes dates de début et fin
- Correction du mois de changement de catégorie pour les évènements _FFE_
- Correction de l'affichage de la catégorie `U0` dans les ensembles de catégories par défaut

## Version 3.4.1 - 15 décembre 2025 {#v3.4.1}
- Correction du lancement de l'application
- Correction des paquets Linux

## :point_right: Version 3.4.0 - 15 décembre 2025 {#v3.4.0}
- Catégories d’âge configurables
- Export des évènements pour partage
- Amélioration de l'interface des chronomètres
- Amélioration de l'interface des chronomètres
- Ajout d'une option pour spécifier la date de base pour les catégories d'âge
- Reçus financiers
- Ajout du champs _Chess-Results_ « État » pour certaines fédérations
- L’année de naissance ou la date de naissance complète d’un·e joueur·euse sont désormais acceptées
- Demande aux navigateurs de ne pas traduire automatiquement l’interface
- Correction des forfaits des entrées tardives
- Correction de l'affichage des identifiants _FIDE_ sur la mise à jour des joueur·euses
- Support expérimental de Linux
- Récupération des évènements archivés lors des mises à jour
- Amélioration du processus de mise à jour de l'application

## Version 3.3.6 - 5 décembre 2025 {#v3.3.6}
- Correction de l'export _Papi_ avec des rondes non appariées
- Correction d'une erreur d'autorisation à la déconnexion
- Correction de la recherche des départages
- Suppression de la case `Image de fond` par défaut des écrans
- Correction de la mise à jour des sources de données

## Version 3.3.5 - 1er décembre 2025 {#v3.3.5}
- Correction dans l'utilisation du plug-in `Compétition scolaires françaises`
- Correction du téléversement _FFE_ des tournois toutes-rondes avec un nombre impair de joueur·euses

## Version 3.3.4 - 29 novembre 2025 {#v3.3.4}
- Possibilité de configurer le format des dates
- Augmentation du délai de connexion lors du téléchargement des bases de données
- Suppression du classement manuel des tournois lorsqu'un évènement n'en comprend qu'un seul
- Correction de la navigation vers la ronde en cours dans l'onglet Appariements
- Correction de la non-prise en compte des licences expirées lors de l'importation de fichiers _Papi_
- Correction de l'envoi du départage `REP` vers _Chess_Results.com_

## Version 3.3.3 - 24 novembre 2025 {#v3.3.3}
- Correction de la duplication des membres du staff
- Protection contre le double clic sur la saisie des résultats
- Correction des options `Afficher un bouton de sortie`, `Afficher les joueur·euses non-apparié·es` et `Afficher les adversaires` toujours activées
- Correction de l'option `Afficher les joueur·euses non-apparié·es` qui cachait tou·tes les joueur·euses

## Version 3.3.2 - 21 novembre 2025 {#v3.3.2}
- Correction de l'impression des joueur·euses avec plusieurs tournois
- Correction du rognage des tableaux à l'impression
- Correction de la traduction des chronomètres
- Marquage des tournois avec la cadence (standard, rapide, blitz) sur _Chess-Results.com_

## Version 3.3.1 - 19 novembre 2025 {#v3.3.1}
- Ordonnancement manuel des tournois
- Ajout des lycées dans la liste des établissements scolaires

## :point_right: Version 3.3.0 – 18 novembre 2025 {#v3.3.0}
- Interface utilisateur simplifiée
- Impression de chevalets personnalisables
- Module pour les compétitions scolaires françaises
- Déclaration des arbitres (via l’onglet Staff)
– Les informations sur l’organisateur·ice peuvent être ajoutées aux événements (et envoyées à Chess-Results.com)
– Estimation de la variation Elo _FIDE_ (sur l’historique du·de la joueur·euse)
- Déplacement des fonctionnalités de handicap dans un plug-in
- Ajout d’une option d’impression de QR-code pour accéder à un tournoi sur _Chess-Results.com_

## Version 3.2.6 - 9 novembre 2025 {#v3.2.6}
- Correction de l'export PGN pour les joueur·euses non classé·es _FIDE_

## Version 3.2.5 - 8 novembre 2025 {#v3.2.5}
- Correction de la modification du résultat de l'exempt lors de l'attribution du forfait définitif
- Restauration de la suppression des données de contact des joueur·euses lors du téléversement _FFE_
- Correction du filtre de ligue des joueur·euses

## Version 3.2.4 - 6 novembre 2025 {#v3.2.4}
- Correction de problèmes divers sur les tournois Toutes-Rondes
- Correction de l'affichage du mode non-sécurisé
- Ajout de l'option _Ronde_ pour l'impression des résultats
- Correction de l'impression des grilles _Berger_

## Version 3.2.3 - 1er novembre 2025 {#v3.2.3}
- Correction de l'affichage des appariements par ordre alphabétique
- Utilisation des classement _FIDE_ pour les évènements _FFE_
- Lors de l'ajout de rondes supplémentaires, ajout de forfaits aux joueur·euses ayant quitté le tournoi pour ces nouvelles rondes
- Correction de l'historique des joueur·euses à la dernière ronde

## Version 3.2.2 - 30 octobre 2025 {#v3.2.2}
- Correction du téléversement sur _Chess-Results_

## Version 3.2.1 - 30 octobre 2025 {#v3.2.1}
- Correction de la modale d'historique des joueur·euses avant la ronde 1
- Correction des problèmes d'arrondi dans le calcul des normes
- Correction du téléversement sur _Chess-Results_

## :point_right: Version 3.2.0 - 29 octobre 2025 {#v3.2.0}
- Activation du module _FFE_ uniquement pour les tournois organisés en France (c’est-à-dire lorsque la fédération de l'évènement est « FRA »)
- Activation/désactivation des modules par évènement
- Gestion séparée des classements _FIDE_ et nationaux (les paramètres du tournoi précisent le type de classement à utiliser)
- Disponibilité des tous les départages _FIDE_ standards
- Disponibilité du système d’accélération de Bakou
- Définition des groupes d’accélération à partir des numéros d’appariement plutôt que des seuils de classement
- Publication des résultats vers _Chess-Results.com_ (un grand merci à Heinz Herzog pour avoir rendu cela possible)
- Impression des certificats de norme, avec vérification automatique de tous les critères de norme
- Définition de la valeur des points attribués en cas d’exemption
- Simplification des interface de gestion de l'application et des évènements
- Accès à la fiche du joueur depuis l’onglet Appariements
- Correction de l'affichage du score de la ronde courante sur l'historique des joueur·euses
- Support des départages non-compatibles avec _Papi_ lors de l'export _Papi_ et du téléversement _FFE_
- Correction d’un problème de validation qui permettait d’ajouter deux joueurs avec le même numéro de licence FFE dans un même tournoi
- Possibilité de noter l'abandon/le retour d'un·e joueur·euse depuis la modale d'historique des joueur·eses
- Suppression de l’option d’image de fond des écrans
- Clarification du message d'erreur en cas de fédération inconnue dans _ChessEvent_
- Correction des écrans de saisie avec enregistrement de coups illégaux
- Déplacement des options de log vers la console

## Version 3.1.7 - 20 octobre 2025 {#v3.1.7}
- Correction de la selection des images de fond personnalisées
- Correction de l'affichage numéros des échiquiers sur les cartes des écrans
- Correction de l'affichage des numéros des échiquiers fixes
- Amélioration de l'affichage des noms longs sur les écrans
- Autorisation de la recherche des joueur·euses avec des tabulations

## Version 3.1.6 - 12 octobre 2025 {#v3.1.6}
- Correction de l'export _PAPI_ des joueur·euses sans identifiant _FFE_
- Définition du type de classement des tournois importés depuis le format TRF

## Version 3.1.5 - 8 octobre 2025 {#v3.1.5}
- Correction de l'affichage des joueur·euses sans prénom
- Correction de l'activation du plug-in ChessEvent

## Version 3.1.4 - 6 octobre 2025 {#v3.1.4}
- Correction de l'import d'évènements depuis une version ≤ 2.4.18
- Correction de l'export _PAPI_ des tournois toutes rondes en Berger aller-retour

## Version 3.1.3 - 5 octobre 2025 {#v3.1.3}
- Synchronisation des tournois avec _ChessEvent_

## Version 3.1.2 - 3 octobre 2025 {#v3.1.2}
- Correction du problème de réimportation _ChessEvent_ et TRF
- Amélioration de la recherche des joueur·euses
- Correction de la mise à jour de l'identifiant unique des écrans

## Version 3.1.1 - 1er octobre 2025 {#v3.1.1}
- Correction de la recherche sans tournoi
- Ajout de l’année de naissance aux résultats de recherche
- Correction de l'apparition d'un terminal lors du téléversement _FFE_
- Restauration de la signature de l'application
- Correction de l'import TRF sans partie

## :point_right: Version 3.1.0 - 30 septembre 2025 {#v3.1.0}

- Délégation par niveau d'accès pour les clients connectés au serveur
- Critères sur les joueur·euses pour l'inscription aux tournois
- Fenêtre de console dédiée
- Amélioration de l’interface de recherche des joueurs et des résultats
- Option de remplacer un joueur incorrect par un autre
- Amélioration de la navigation de l'onglet Appariements
- Réorganisation des écrans composant les écrans rotatifs
- Import de tournois au format TRF
- Export des tournois au format TRF
- Vue imprimable des statistiques des joueur·euses
- Vue imprimable des QR codes
- Prise en charge des serveurs avec plusieurs adresses IP
- Sélection de plusieurs tournois pour différents aperçus d’impression : liste des joueur·euses, liste de pointage, liste et attribution des prix et les statistiques
- Import de tournois _ChessEvent_ depuis l'interface web (remplace le script `tools/chessevent.bat`)
- Affichage du statut pointé/non-pointé des joueur·euses sur les listes de pointage

## Version 3.0.11 - 26 septembre 2025 {#v3.0.11}
- Correction des classements estimés dans l'export _Papi_ et pour le téléversement FFE

## Version 3.0.10 - 26 septembre 2025 {#v3.0.10}
- Correction du classement estimé des joueur·euses créé·es manuellement

## Version 3.0.9 - 24 septembre 2025 {#v3.0.9}
- Correction de la renumérotation des objets dupliqués

## Version 3.0.8 - 23 septembre 2025 {#v3.0.8}
- Éviter de télécharger continuellement les bases locales plus valides lorsqu'il n'y a pas de connexion
- Correction du bouton « Tous / En jeu »
- Correction de la récupération de l'état du plugin depuis une version précédente

## Version 3.0.7 - 16 septembre 2025 {#v3.0.7}
- Correction de la tombola
- Augmentation du temps d'attente des recherches _FFE_ en ligne

## Version 3.0.6 - 13 septembre 2025 {#v3.0.6}
- Correction du téléversement des résultats sur le site fédéral

## Version 3.0.5 - 13 septembre 2025 {#v3.0.5}
- Optimisation des requêtes d'écriture dans la base de données
- Correction de l'import du numéro d'homologation depuis _Papi_

## Version 3.0.4 - 9 septembre 2025 {#v3.0.4}
- Correction des données de classement utilisées lors de l'export _Papi_

## Version 3.0.3 - 7 septembre 2025 {#v3.0.3}
- Correction du tri des joueur·euses sans prénom
- Correction de l'affichage des écrans rotatifs lorsqu'aucun écran n'est sélectionné
- Correction de la recherche des joueur·euses avec des prénoms multiples
- Affichage des joueur⋅euses de la table 1 dans l'impression des appariements par ordre alphabétique

## Version 3.0.2 - 5 septembre 2025 {#v3.0.2}
- Correction de la recherche des joueur·euses sur l'onglet Appariements
- Prise en compte des accents dans la recherche dans la base locale _FFE_
- Correction de l'import de tournois _Papi_
- Correction des boutons d'export exportant le mauvais tournoi

## Version 3.0.1 - 2 septembre 2025 {#v3.0.1}
- Correction de la récupération des versions précédentes
- Correction du téléversement _FFE_ après mise à jour _ChessEvent_
- Correction de l'affichage des chronomètres sur les écrans rotatifs et les pilotes d'afficheurs

## :point_right: Version 3.0.0 - 1er septembre 2025 {#v3.0.0}
- Suppression du format de stockage Access de _Papi_
- Création des tournois par import d'un fichier _Papi_
- Export des tournois au format _Papi_
- Support de macOS (Apple Silicon Macs seulement)
- La version Windows est désormais reconnue comme signée par Microsoft Defender
- Suppression de la renumérotation automatique des échiquiers en cas d'appariement manuel
- Permettre le remplacement des classements estimés rapide/blitz par les classements standards
- Affichage des informations d'appariement : groupes, flotteurs, historiques et préférences couleurs
- Ajout d’une vue du classement dans l’onglet Appariements après la dernière ronde du tournoi
- Ajout de la recherche de joueur·euse sur l'onglet Appariements
- Amélioration des temps de réponses de l'interface utilisateur
- Amélioration de l'impression des appariements par ordre alphabétique
- Ajout du numéro dans le cas des échiquiers fixes sur les écrans
- Ajout des départages dans les grilles Berger
- Ajout d’une option de départage manuel
- Ajout de départages non compatibles avec _Papi_ (expérimental)
- Éditeur interactif de cadence de jeu
- Ajout des titres _FIDE_ dans l'impression des attributions de prix
- Restauration des évènements archivés
- Masquage des identifiants uniques
- Saisie des résultats non comptabilisés et des pénalités
- Suppression de la limite à 10 caractères des numéros de téléphone des joueur·euses

## Version 2.8.9 - 17 août 2025 {#v2.8.9}
- Correction de l'importation des joueur·euses avec titres _FIDE_ de candidat·e depuis le serveur _FFE_ en ligne

## Version 2.8.8 - 12 août 2025 {#v2.8.8}
- Correction d'erreurs liées à l'activation du plug-in _ChessEvent_

## Version 2.8.7 - 10 août 2025 {#v2.8.7}
- Correction d'une erreur de duplication d'anciens appariements en cas d'erreurs de BbpPairings

## Version 2.8.6 - 6 août 2025 {#v2.8.6}
- Correction des identifiants _FIDE_ invalides dans les fichiers _Papi_
- Correction de l'affichage des boutons de sortie sur les écrans de saisie
- Correction du nom des écrans par défaut
- Ajout d'un bouton pour créer les évènements depuis la page des archives

## Version 2.8.5 - 2 août 2025 {#v2.8.5}
- Correction d'un bug à la création des évènements

## Version 2.8.4 - 25 juillet 2025 {#v2.8.4}
- Correction de l'affichage des points sur les écrans

## Version 2.8.3 - 20 juillet 2025 {#v2.8.3}
- Correction des titres _FIDE_ des joueur·euses dans les exports PGN
- Correction du formulaire d'édition des tournois
- Compatibilité _Papi_ pour l'utilisation de la performance en départage des tournois toutes-rondes
- Non copie des informations _FFE_/_ChessEvent_ lors de la duplication de tournois
- Amélioration du filtrage sur le nom et le club

## Version 2.8.2 - 9 juillet 2025 {#v2.8.2}
- Correction de l'envoi manuel des résultats vers le site _FFE_
- Correction de la suppression des résultats

## Version 2.8.1 - 8 juillet 2025 {#v2.8.1}
- Correction de la navigation entre les rondes
- Rechargement des ressources statiques après les mises à jour

## :point_right: Version 2.8.0 - 7 juillet 2025 {#v2.8.0}
- Support officiel du moteur interne d'appariements
- Génération d'appariements complémentaires
- Exécution des opérations non-sécurisées lors du passage en mode non-sécurisé
- Ajout de la définition et du calcul des prix
- Amélioration de l'interface utilisateur avec une barre latérale de navigation
- Ajout d'un QR code sur la page d'accueil pour faciliter la connexion des clients
- Simplification de l'usage des sources de données externes
- Ajout d’une option d’impression de la liste de pointage
- Ajout d’une option d’impression pour la performance relative
- Ajout de paramètres de log et mise à jour dynamique de la configuration
- Suppression de l'option `--experimental` et activation des fonctionnalités expérimentales depuis l'interface web
- Ajout du genre sur les impressions des joueur·euses
- Mise à jour des drapeaux des fédérations
- Simplification du premier lancement de l'application
- Récupération des bases de données des joueur·euses lors des mises à jour
- Ajout de boutons « Créer et ajouter à nouveau » pour réduire le nombre de clics lors de la création d'objets
- Calcul de la catégorie des joueur·euses relativement à la date du tournoi
- Ajout de la possibilité de ne pas afficher les adversaires sur les écrans d'appariements par ordre alphabétique

## Version 2.7.10 - 1er juillet 2025 {#v2.7.10}

- Correction de l'ajout de joueur·euses sans identifiant _FFE_

## Version 2.7.9 - 18 juin 2025 {#v2.7.9}
- Correction de la duplication des tie-breaks des tournois
- Correction de l'allocation des points-joker

## Version 2.7.8 - 16 juin 2025 {#v2.7.8}
- Correction des index des bases de données des joueur·euses
- Correction de l'affichage de l'onglet Appariements en l'absence de tournois
- Correction de la numérotation des échiquiers
- Correction du rafraichissement des écrans de résultats
- Restriction des caractères utilisables dans les identifiants des évènements
- Correction de la mise à jour sur le site _FFE_ depuis le script _ChessEvent_

## Version 2.7.7 - 10 juin 2025 {#v2.7.7}
- Correction d'un bug à la création des joueur·euses
- Correction de la recherche _FFE_ en ligne
- Amélioration de la gestion des exceptions
- Correction d'un bug à la création des joueur·euses
- Correction de la recherche _FFE_ en ligne
- Correction de la recherche des joueur·euses _FFE_ par leur identifiant _FIDE_
- Correction de l'ajout de joueur·euses _FIDE_ non présent·es dans la base _FFE_
- Prise en compte du numéro du premier échiquier des tournois

## Version 2.7.6 - 8 juin 2025 {#v2.7.6}
- Amélioration de la gestion des exceptions
- Correction d'un bug sur l'édition des évènements

## Version 2.7.5 - 6 juin 2025 {#v2.7.5}
- Correction de la mise à jour des classements des joueur·euses depuis la base de joueur·euses _FFE_
- Utilisation de la base de données du serveur fédéral lors de la création des joueur·euses à partir de la base _FIDE_
- Correction des couleurs du modal de mise à jour des joueur·euses
- Correction de l'entrée de résultats au clavier sur des échiquiers fixes
- Suppression du modal de configuration de l'appariement lorsque non opportun

## Version 2.7.4 - 3 juin 2025 {#v2.7.4}
- Correction du test des identifiants _FFE_ lors de l'édition des tournois
- Correction du type de classement Estimé/National des joueur·euses importé·es depuis _ChessEvent_

## Version 2.7.3 - 2 juin 2025 {#v2.7.3}
- Correction de l'affichage des joueur·euses non-_FIDE_ lors de la mise à jour depuis les bases de données _FIDE_ et _FFE_
- Correction d'un bug de mise en ligne des résultats sur le site _FFE_

## Version 2.7.2 - 1er juin 2025 {#v2.7.2}
- Suppression d'un avertissement au lancement du programme
- Correction d'un bug à la création des écrans

## Version 2.7.1 - 31 mai 2025 {#v2.7.1}
- Interdiction de l'accès aux pages d'arbitrage pour les clients non autorisés
- Normalisation des noms des joueur·euses _ChessEvent_
- Correction et ajout de champs dans l'export des joueur·euses au format ODS
- Diminution des temps de réaction lors de la saisie des résultats sur l'onglet Appariements
- Correction d'un bug sur les familles d'écran sans joueur·euse

## :point_right: Version 2.7.0 - 28 mai 2025 {#v2.7.0}
- Intégration des opérations sur le site _FFE_ sur l'interface web
- Suppression du script `ffe.bat`
- Ajout de notifications instantanées dans les onglets Joueur·euses et Appariements lors de nouveaux pointages ou résultats
- Optimisation du temps de chargement de la page des évènements
- Ajout de la tombola
- Ajout des exports PGN et TRF 16
- Alignement du calcul de performance avec celui de _Papi_ en cas de joueur·euses avec demi-point joker
- Correction des dates de naissance _ChessEvent_ antérieures au 01/01/1970

## Version 2.6.4 - 25 mai 2025 {#v2.6.4}
- Correction d'un bug sur la mise à jour des tables fixes des joueur·euses
- Ajout d'une traduction manquante sur les cartes des pilotes d'afficheurs

## Version 2.6.3 - 19 mai 2025 {#v2.6.3}
- Correction d'un bug de mise à jour des écrans rotatifs et des écrans de familles
- Amélioration de la gestion des exceptions

## Version 2.6.2 - 17 mai 2025 {#v2.6.2}
- Ajout de l'impression des tables de Berger
- Correction d'un bug de saisie sur le mot de passe _FFE_
- Correction de bugs d'import des tournois depuis _ChessEvent_

## Version 2.6.1 - 14 mai 2025 {#v2.6.1}
- Correction d'un bug d'affichage des familles d'écrans
- Correction d'un bug d'import des tournois depuis _ChessEvent_

## :point_right: Version 2.6.0 - 13 mai 2025 {#v2.6.0}
- Amélioration significative des performances
- Mise à jour de toute la documentation
- Mise en ligne du site web https://sharly-chess.com
- Ajout de l'onglet Appariements
- Ajout de la gestion des appariements manuels
- Ajout de l'appariement toutes rondes par grilles de Berger, simple et aller-retour
- _Ajout de l'appariement suisse classique et accéléré (expérimental)_
- Ajout des pilotes d'afficheurs
- Simplification du menu principal
- Déplacement des utilitaires de `bin/` vers `tools/`
- _Ajout des exports PGN et TRF16 (expérimental)_
- Ajout de liens d'aide de l'application vers le site web
- Amélioration de la mise à jour de l'application
- Amélioration des logs
- Correction d'un bug sur la création des écrans par défaut des tournois
- Correction d'un bug de rafraîchissement des écrans de saisie
- Correction d'un bug de configuration de l'application

## Version 2.5.9 - 9 mai 2025 {#v2.5.9}
- Correction d'un bug sur les titres et les types de classement des joueur·euses importé·es de _ChessEvent_

## Version 2.5.8 - 30 avril 2025 {#v2.5.8}
- Correction d'un bug de récupération des droits d'inscriptions

## Version 2.5.7 - 20 avril 2025 {#v2.5.7}
- Correction d'un bug d'impression

## Version 2.5.6 - 17 avril 2025 {#v2.5.6}
- Correction d'un bug d'affichage des écrans multi-colonnes (#416)

## Version 2.5.5 - 13 avril 2025 {#v2.5.5}
- Correction d'un bug d'affichage des écrans d'appariements (#401)
- Correction d'un bug lors de la suppression d'un résultat

## Version 2.5.4 - 12 avril 2025 {#v2.5.4}
- Correction d'un bug de filtrage des clubs et fédérations dans l'onglet Joueur·euses

## Version 2.5.3 - 11 avril 2025 {#v2.5.3}
- Récupération de la configuration de l'application depuis une version antérieure
- Modification de l'encodage des fichiers de log
- Correction d'un bug d'affichage des rondes sur les écrans d'appariements
- Correction d'un bug d'initialisation des joueur·euses depuis _ChessEvent_

## Version 2.5.2 - 8 avril 2025 {#v2.5.2}
- Correction d'un bug à la récupération des versions antérieures
- Correction d'un bug de connexion au serveur SQL de la _FFE_
- Correction du script `bin/ffe.bat`
- Correction de l'absence de traductions dans les scripts `bin/ffe.bat` et `bin/chessevent.bat`

## Version 2.5.1 - 8 avril 2025 {#v2.5.1}
- Correction d'un bug au lancement de l'application

## :point_right: Version 2.5.0 - 7 avril 2025 {#v2.5.0}
- Passage en multilingue français/anglais
- Refonte complète de l'interface web
- Ajout/suppression/modification des joueur·euses, changements de tournoi
- Import et mise à jour des joueur·euses depuis les bases _FIDE_ et _FFE_
- Gestion des présences/absences et des points joker
- Gestion complète du pointage (ouverture, pointage, fermeture)
- Suppression de l'onglet « _ChessEvent_ » (configuration des connexions désormais au niveau des événements et tournois)
- Ajout d'une fédération sur les événements
- Support de la méthode HEAD pour les afficheurs dynamiques
- Suppression du fichier `papi_web.ini` et configuration de l'application via l'interface web
- Calcul des départages et classement des joueur·euses
- Impression et affichage du classement et de la grille américaine
- Impression des appariements et résultats
- Réduction du temps de démarrage de l'application
- Ajout de la possibilité de modifier la taille des polices sur les écrans d'affichage
- Correction du calcul des points virtuels en Système Accéléré Dégressif
- Correction d'un bug de mise en ligne des tournois sur le site _FFE_
- Correction d'un bug sur la duplication des écrans, familles et tournois
- Correction d'un bug empêchant l'affichage et la modification des écrans lorsque le numéro du premier échiquier est supérieur au nombre d'échiquiers
- Amélioration des logs et archivage sur disque

## Version 2.4.18 - 23 décembre 2024 {#v2.4.18}
- Ajout des écrans par défaut à la création d'un tournoi
- Correction d'un bug dans la gestion des connexions à _ChessEvent_
- Amélioration de l'ergonomie des écrans d'arbitrage

## Version 2.4.17 - 15 décembre 2024 {#v2.4.17}
- Masquage de tous les champs de saisie des mots de passe
- Correction d'un bug dans l'affichage du statut des tournois

## Version 2.4.16 - 5 décembre 2024 {#v2.4.16}
- Ajout de bandeaux d'alerte pour transmettre rapidement des informations sur les écrans publics

## Version 2.4.15 - 1ᵉʳ décembre 2024 {#v2.4.15}
- Correction d'un bug dans la gestion des erreurs
- Correction d'un bug dans la création des bases d'exemples

## Version 2.4.14 - 29 novembre 2024 {#v2.4.14}
- Correction d'un bug de saisie des images de fond des événements

## Version 2.4.13 - 24 novembre 2024 {#v2.4.13}
- Ajout de l'envoi du règlement des tournois sur le site fédéral
- Correction d'un bug d'affichage des menus sur les écrans publics

## Version 2.4.12 - 22 novembre 2024 {#v2.4.12}
- Ajout du règlement des événements et des tournois
- Facilitation de la transmission des fichiers de personnalisation pour intégration dans la distribution
- Correction d'un bug de duplication des familles

## Version 2.4.11 - 18 novembre 2024 {#v2.4.11}
- Correction d'un bug lors de la saisie des résultats
- Ajout de la possibilité de récupérer la configuration d'une version antérieure

## Version 2.4.10 - 17 novembre 2024 {#v2.4.10}
- Correction d'un bug sur l'affichage des tournois privés à venir

## Version 2.4.9 - 17 novembre 2024 {#v2.4.9}
- Correction d'un bug sur le téléchargement des tournois vers le site fédéral

## Version 2.4.8 - 16 novembre 2024 {#v2.4.8}
- Ajout de la possibilité de ne pas utiliser d'image de fond
- Correction d'un bug sur l'affichage des drapeaux de fédérations sur les écrans de pointage des écrans rotatifs
- Correction d'un bug empêchant l'affichage des appariements par ordre alphabétique

## Version 2.4.7 - 15 novembre 2024 {#v2.4.7}
- Affichage des drapeaux de fédérations sur les écrans de pointage des arbitres
- Correction d'un bug sur la récupération des événements des versions précédentes

## Version 2.4.6 - 14 novembre 2024 {#v2.4.6}
- Mise à jour (à la demande) vers la dernière version stable disponible
- Affichage de la licence des joueur·euses sur les écrans de pointage des arbitres (#45)
- Correction d'un bug sur le téléchargement des tournois vers le site fédéral

## Version 2.4.5 - 12 novembre 2024 {#v2.4.5}
- Optimisation des accès aux bases Access (#48)
- Réduction du trafic client/serveur (#49)

## Version 2.4.4 - 11 novembre 2024 {#v2.4.4}
- Ajout d'une fenêtre modale pour le pointage des joueur·euses (#46)
- Ajout de la possibilité de cacher les boutons de sortie des écrans de saisie

## Version 2.4.3 - 6 novembre 2024 {#v2.4.3}
- Correction d'un bug sur la mise à jour des bases de données (#43)

## Version 2.4.2 - 4 novembre 2024 {#v2.4.2}
- Optimisation des temps de rafraîchissement des pages de saisie des résultats
- Ajout de la possibilité d'effacer ou de corriger un résultat mal saisi (#29)
- Ajout d'un paramètre pour limiter l'âge des résultats affichés sur les écrans de résultats (#27)

## Version 2.4.1 - 3 novembre 2024 {#v2.4.1}
- Correction d'un bug sur l'affichage des écrans rotatifs (#41)

## :point_right: Version 2.4.0 - 30 octobre 2024 {#v2.4.0}
- Abandon du format INI, déclaration de tous les objets via l'interface web (#37)
- Ajout de la création automatique de tournois d'exemple
- Fluidification de la navigation (HTMX) (#31)
- Masquage de toutes les URL de l'application
- Ajout de la possibilité (configurable) de supprimer un résultat mal saisi
- Ajout de la possibilité de fixer des tables sur les écrans d'appariements
- Ajout de la possibilité de spécifier les tournois affichés sur les écrans de résultats (#27)
- Affichage du numéro de ronde sur les écrans de résultats
- Simplification de la page d'accueil de l'interface web
- Présentation des événements et des écrans sous forme de tuiles
- Amélioration de l'authentification sur les écrans de saisie
- Ajout de la possibilité de restreindre la visibilité de certains événements, écrans, familles d’écrans et écrans rotatifs
- Ajout de la possibilité d'utiliser plusieurs chronomètres (#26)
- Ajout d'écrans fixes permettant d'insérer des images dans les écrans rotatifs
- Suppression de la personnalisation CSS remplacée par une image et une couleur de fond
- Contournement d'un bug du site fédéral sur l'affichage des classements (suppression des forfaits en l'absence d'appariement) (#14)

## Version 2.3.2 - 15 avril 2024 {#v2.3.2}
- Correction d'un problème d'affichage des appariements par ordre alphabétique

## Version 2.3.1 - 14 avril 2024 {#v2.3.1}
- Correction d'un problème d'encodage des fichiers de configuration

## :point_right: Version 2.3.0 - 8 avril 2024 {#v2.3.0}
- Affichage des joueur·euses par ordre alphabétique avant appariement
- Ajout du pointage sur les écrans de saisie
- Ajout de la [Foire aux Questions]({% link dev/faq.fr.md %})
- Correction d'un problème d'affichage du classement et de la grille américaine sur le site fédéral pour les fichiers _Papi_ générés depuis _ChessEvent_
- Correction d'un problème de couleurs sur les appariements par ordre alphabétique
- Interdiction du caractère `/` dans les identifiants des écrans et des tournois

## Version 2.2.1 - 28 mars 2024 {#v2.2.1}
- Correction d'un bug de configuration

## :point_right: Version 2.2.0 - 27 mars 2024 {#v2.2.0}
- Allègement du moteur web (remplacement de _Django_ par _Litestar_) (#24)
- Affichage du pointage des joueur·euses
- Enregistrement des coups illégaux (option `record_illegal_moves`)
- Mise à jour de l'URL de _ChessEvent_ suite à son déménagement

## Version 2.1.8 - 16 février 2024 {#v2.1.8}
- Suppression du pooling ODBC

## Version 2.1.7 - 13 février 2024 {#v2.1.7}
- Corrections et améliorations de la documentation

## Version 2.1.6 - 4 février 2024 {#v2.1.6}
- Affichage des pilotes ODBC sur la page d'accueil

## Version 2.1.5 - 24 janvier 2024 {#v2.1.5}
- Simplification de la configuration des événements :
  - Pour un modèle : suppression de l'obligation de préciser la rubrique `[template.<template_id>.boards]`/`[template.<template_id>.players]` quand l'événement n'a qu'un seul tournoi
  - Pour une famille : utilisation par défaut du modèle portant le même nom
  - Pour un écran rotatif : utilisation par défaut de la famille portant le même nom

## Version 2.1.4 - 23 janvier 2024 {#v2.1.4}
- Ajout de l'option `show_unpaired` pour limiter l'affichage des appariements par ordre alphabétique aux joueur·euses apparié·es

## Version 2.1.3 - 22 janvier 2024 {#v2.1.3}
- Mise en forfait général des joueur·euses non pointé·es dans _ChessEvent_ dans les fichiers _Papi_

## Version 2.1.2 - 21 janvier 2024 {#v2.1.2}
- Ajout du numéro d'homologation _ChessEvent_ dans les fichiers _Papi_

## Version 2.1.1 - 10 décembre 2023 {#v2.1.1}
- Possibilité de fixer le nombre d'échiquiers ou de joueur·euses par écran
- Possibilité de fonctionner en réseau local sans connexion Internet (intégration des bibliothèques CSS et JavaScript)

## :point_right: Version 2.1.0 - 9 décembre 2023 {#v2.1.0}
- Création des fichiers _Papi_ des tournois depuis la plateforme d'inscription en ligne _ChessEvent_
- Suppression des données personnelles des joueur·euses avant téléchargement sur le site fédéral

## Version 2.0.3 - 19 novembre 2023 {#v2.0.3}
- Réduction minimale des téléchargements de tournois vers le site fédéral
- Amélioration de la détection de l'encodage des fichiers de configuration

## :point_right: Version 2.0.0 - 10 novembre 2023 {#v2.0.0}
- Livraison sous forme d'un exécutable autonome (plus besoin de XAMPP)
- Configuration des événements au format INI (plus simple que PHP)
- Amélioration de la page d'accueil
- Ajout d'une page par événement
- Ajout d'écrans d'appariements par ordre alphabétique
- Ajout des écrans rotatifs
- Simplification de la configuration des écrans grâce aux modèles et familles d'écrans
- Ajout d'une temporisation pour le transfert des fichiers _Papi_ vers le site fédéral
- Publication des sources

## Version 1.19 - 22 janvier 2023 {#v1.19}
- Correction d'un bug de protection des pages de saisie des résultats

## Version 1.18 - 4 février 2020 {#v1.18}
- Correction d'un bug d'affichage des derniers résultats
- Correction d'un bug de transmission sur le site fédéral

## Version 1.17 - 4 octobre 2019 {#v1.17}
- Correction d'un bug d'accès concurrent (saisie des résultats sur plusieurs écrans)
- Correction d'un bug d'affichage des joueurs avant appariement

## Version 1.16 - 31 août 2019 {#v1.16}
- Correction d'un bug d'affichage du chronomètre

## Version 1.15 - 31 août 2019 {#v1.15}
- Compatibilité avec _Papi_ 3.3.6
- Support du système de Haley dégressif
- Support du "bye"
- Ajout du chronomètre
- Amélioration du rafraîchissement des pages
- Renommage de la propriété `no-banner` en `no_banner`

## Version 1.14 - 9 avril 2019 {#v1.14}
- Ajout des écrans d'affichage des résultats
- Ajout des écrans d'affichage des derniers résultats
- Ajout du rafraîchissement automatique des écrans de saisie
- Amélioration des temps de réponse
- Simplification des URL des écrans
- Téléchargement systématique des fichiers avant affichage sur le site _FFE_

## Version 1.13 - 10 novembre 2018 {#v1.13}
- Affichage des numéros d'échiquiers

## Version 1.12 - 30 octobre 2018 {#v1.12}
- Support des tournois à handicap

## Version 1.11 - 27 octobre 2018 {#v1.11}
- Support du Système Accéléré Dégressif (SAD)
- Support de l'accélération de Haley

## Version 1.10 - 26 octobre 2018 {#v1.10}
- Possibilité de tester les codes d'accès au site _FFE_
- Possibilité de rendre les données visibles sur le site _FFE_
- Possibilité de télécharger les factures d'homologation depuis le site _FFE_
- Renommage du script `upload.bat` en `ffe.bat`

## Version 1.9 - 23 octobre 2018 {#v1.9}
- Correction de la mise en ligne sur le site fédéral

## Version 1.8 - 1ᵉʳ septembre 2018 {#v1.8}
- Amélioration des transitions entre les requêtes

## Version 1.7 - 31 août 2018 {#v1.7}
- Recherche automatique des mises à jour

## Version 1.6 - 30 août 2018 {#v1.6}
- Rédaction de la documentation
- Diffusion sous forme d'archive
- Amélioration de l'affichage des participants avant appariements
- Amélioration des styles CSS (normalisation)
- Obfuscation des sources PHP

## Version 1.5 - 3 août 2018 {#v1.5}
- Ajout de la personnalisation CSS
- Amélioration de l'affichage (bandeau supérieur toujours visible)

## Version 1.4 - 28 juillet 2018 {#v1.4}
- Gestion de plusieurs écrans de saisie

# Politique de numérotation des versions (`x.y.z`)

- `x` : numéro majeur (changements majeurs du logiciel)
- `y` : numéro mineur (modifications de configuration et évolutions fonctionnelles)
- `z` : numéro de correctif (modifications du code)

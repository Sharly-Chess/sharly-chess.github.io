---
layout: page
title: Plug-ins (extensions)
permalink: /plugins
page_id: plugins
nav_order: 500
---

# Plug-ins (extensions)

Le cœur de _Sharly Chess_ gère un tournoi _FIDE_ de bout en bout. Les plug-ins ajoutent ce dont seuls certains évènements ont besoin : les connexions à une fédération ou à une plateforme en ligne, des écrans supplémentaires, des règles d'appariement particulières… N'installez que ceux que vous utilisez : chaque évènement n'affiche que les plug-ins qu'il active.

## Les plug-ins {#the-plugins}

| Plug-in | Ce qu'il ajoute | Prérequis |
|---|---|---|
| [Sharly-Chess.com]({% link docs/events/index.fr.md %}) | La plateforme en ligne de _Sharly Chess_ : inscriptions et pointage en ligne, appariements et classements publiés en direct. | Évènements individuels |
| [Chess-Results.com]({% link docs/plugins/chess-results.fr.md %}) | Les tournois mis en ligne sur _Chess-Results.com_, à la demande ou automatiquement. | |
| [Mise en ligne personnalisée]({% link docs/plugins/custom-upload.fr.md %}) | Les documents de l'évènement mis en ligne sur votre propre site web, en FTP, FTPS ou SFTP. | |
| [Chess960]({% link docs/plugins/chess960.fr.md %}) | Un écran affichant la position de départ Chess960 de la ronde, et un document listant les 960 positions. | |
| [Parties à handicap]({% link docs/plugins/handicap-games.fr.md %}) | Des temps de réflexion qui dépendent de l'écart de classement entre les deux joueur·euses. | Évènements individuels |
| [Fédération Française des Échecs]({% link docs/plugins/france/ffe.fr.md %}) | Tout ce qui est propre à la _FFE_ : sa base de joueur·euses, le format Papi, la mise en ligne des résultats, ses départages et variantes d'appariement, les clubs et les ligues. | France |
| [ChessEvent]({% link docs/plugins/france/chessevent.fr.md %}) | Les joueur·euses inscrit·es sur la plateforme _ChessEvent_ importé·es dans un tournoi. | France, évènements individuels ; nécessite le plug-in FFE |
| [Compétitions scolaires françaises]({% link docs/plugins/france/french-schools.fr.md %}) | Les établissements scolaires des joueur·euses, tirés de la base nationale des établissements, comme affiliations et pour séparer les joueur·euses d'un même établissement. | France ; nécessite le plug-in FFE |

---

## Installer des plug-ins {#installing-plugins}

Les plug-ins s'installent depuis l'onglet **Plug-ins** de la [fenêtre de l'application]({% link docs/getting-started/accessing-ui.fr.md %}#plugins).

![L'onglet Plug-ins, sur le plug-in FFE](/assets/images/plugins/plugins-tab.fr.webp)

La liste de gauche affiche tous les plug-ins, avec <i class="bi-check-circle-fill" style="color: #198754;"></i> pour ceux qui sont installés, et la fédération de ceux qui sont destinés à l'une d'elles. **Rechercher un plug-in** la filtre. Cliquez sur un plug-in pour voir ce qu'il ajoute, et :

- l'**Installer** ou le **Désinstaller** ;
- **Prérequis** : la fédération que l'évènement doit avoir, ou le type d'évènement (individuel ou par équipes) avec lequel il fonctionne ;
- **Dépendances** : les autres plug-ins dont il a besoin, installés en même temps que lui ;
- **Activation par défaut** : si les nouveaux évènements activent le plug-in. Les évènements existants ne sont pas modifiés ;
- **Utilisé par** : les évènements qui l'utilisent. Cliquez pour les lister.

Un plug-in ne peut pas être désinstallé tant qu'un évènement l'utilise, ou qu'un autre plug-in installé en a besoin : la raison est indiquée sur le bouton **Désinstaller**. Désactivez-le d'abord dans ces évènements, ou désinstallez l'autre plug-in.

---

## Activer un plug-in dans un évènement {#turning-a-plugin-on-in-an-event}

Un plug-in installé ne fonctionne dans un évènement qu'une fois activé : ouvrez la **Configuration** de l'évènement, et cochez-le dans la section **Plug-ins**. Seuls les plug-ins adaptés à l'évènement sont proposés : un plug-in pour la France, par exemple, seulement dans un évènement dont la fédération est FRA.

Quand vous [importez un évènement]({% link docs/running-an-event/importing-tournaments.fr.md %}#importing-an-event) qui utilise un plug-in, le plug-in est activé automatiquement.

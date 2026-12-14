---
layout: page
title: Chess-Results.com
parent: Plug-ins (extensions)
permalink: /plugins/chess-results
page_id: plugins-chess-results
nav_order: 200
---

Ce plug-in permet de mettre en ligne les tournois sur le site [_Chess-Results.com_](https://chess-results.com/Default.aspx?lan=20&SNode=S3).

Il est possible de le faire manuellement depuis le menu de gauche (`Mettre en ligne` > `Chess-Results.com`).
Une fois qu'un tournoi a été mis en ligne, vous pouvez également activer l'envoi automatique pour que toute modification du tournoi soit mise à jour en temps réel sur _Chess-Results.com_.

---

## Comment _Chess-Results.com_ reconnaît un tournoi

_Chess-Results.com_ connaît chaque tournoi par deux numéros :

- son **numéro**, qui figure dans son adresse (`chess-results.com/tnr1501491.aspx`) ;
- l'**identifiant de créateur·rice** sous lequel il a été créé, affiché sur sa page publique (« Créateur/Dernière mise à jour : Sharly Chess 57311 »).

Chaque mise en ligne envoie les deux, et la page de gestion du tournoi, où on le modifie ou le supprime, s'ouvre avec les deux. Un tournoi garde son identifiant de créateur·rice pour toujours : il ne peut pas être changé.

Chaque personne et chaque organisateur sur _Sharly-Chess.com_ a un identifiant de créateur·rice, attribué avec son premier tournoi. Un tournoi est créé sous l'identifiant de la personne ou de l'organisateur pour qui il est mis en ligne : son ou sa **propriétaire**.

| Quoi | Où c'est gardé |
|---|---|
| Le numéro et l'identifiant de créateur·rice de chaque tournoi | Dans l'évènement, sur l'ordinateur |
| Le ou la propriétaire de l'évènement, et la clé avec laquelle il met en ligne | Dans l'évènement, sur l'ordinateur |
| L'identifiant de créateur·rice de chaque personne et organisateur | Sur _Sharly-Chess.com_ |
| La liste des tournois mis en ligne pour chaque personne et organisateur | Sur _Sharly-Chess.com_ |
| La liste des évènements connectés pour chaque personne et organisateur | Sur _Sharly-Chess.com_ |

## Connecter un évènement à _Sharly-Chess.com_

Pour mettre en ligne un nouveau tournoi, l'évènement doit être connecté à _Sharly-Chess.com_, une fois :

- **Un évènement sur _Sharly-Chess.com_** est connecté tout seul, par son lien avec le site, à l'ouverture de la fenêtre _Chess-Results.com_. Il appartient à son organisateur : ses tournois sont mis en ligne pour l'organisateur, sous son identifiant de créateur·rice, sans rien à choisir.
- **Tout autre évènement** se connecte avec le bouton **Connecter cet évènement à Sharly-Chess.com** de la fenêtre _Chess-Results.com_. Il ouvre le site dans votre navigateur ; une fois connecté·e, vous revenez à l'évènement et choisissez pour qui ses tournois sont mis en ligne : vous-même, ou l'un des organisateurs dont vous êtes arbitre. **Connecter** enregistre ce choix.

L'évènement garde une clé qui lui permet de mettre en ligne pour ce ou cette propriétaire, et rien d'autre : votre connexion n'est pas gardée sur l'ordinateur. Deux évènements d'un même ordinateur peuvent donc être mis en ligne pour des personnes ou des organisateurs différents, et une copie du fichier de l'évènement envoyée à quelqu'un ne lui donne aucun accès à votre compte.

Le ou la propriétaire peut être changé·e avec **Changer** tant qu'aucun tournoi de l'évènement n'est sur _Chess-Results.com_ ; ensuite, il ou elle ne peut plus changer.

Un tournoi déjà sur _Chess-Results.com_ continue d'être mis en ligne sans connexion : tout ce dont ses mises en ligne ont besoin est dans l'évènement.

Pour chaque tournoi, la fenêtre _Chess-Results.com_ affiche son numéro, son identifiant de créateur·rice et à qui il appartient. La carte du tournoi affiche son numéro, et son identifiant de créateur·rice au survol.

## Gérer les tournois sur _Sharly-Chess.com_

Les tournois mis en ligne pour vous sont listés sur _Sharly-Chess.com_ dans **Compte** > **Tournois Chess-Results.com**, et ceux d'un organisateur sur sa page **Chess-Results.com**, avec l'identifiant de créateur·rice en haut. **Gérer** ouvre la page de gestion d'un tournoi sur _Chess-Results.com_, pour le modifier ou le supprimer, depuis n'importe quel ordinateur.

La même page liste les évènements connectés pour mettre en ligne pour vous ou pour l'organisateur, avec qui les a connectés et leur dernière utilisation. Si un ordinateur ou un fichier d'évènement est perdu, **Révoquer** désactive sa clé : ses tournois restent sur _Chess-Results.com_, et l'évènement peut être connecté de nouveau.

## Plusieurs ordinateurs sur le même évènement

Quand plusieurs ordinateurs ont le même évènement _Sharly-Chess.com_, le premier à mettre en ligne un tournoi le crée sur _Chess-Results.com_ et les autres mettent à jour ce même tournoi. Chaque mise en ligne remplace ce qui est en ligne : ce sont les données du dernier ordinateur à l'avoir mis en ligne qui sont affichées.

## Les tournois mis en ligne avant la connexion

Avant que _Sharly-Chess.com_ n'attribue les identifiants de créateur·rice, chaque ordinateur utilisait le sien. Un évènement connecté ajoute ses anciens tournois à la liste de son ou sa propriétaire. Pendant que vous êtes connecté·e pour connecter un évènement, la fenêtre _Chess-Results.com_ liste aussi les autres évènements de cet ordinateur dont les tournois ne sont encore dans aucune liste, et vous laisse connecter chacun pour la personne ou l'organisateur pour qui il a été mis en ligne : son organisateur sur _Sharly-Chess.com_ est proposé en premier, sinon vous-même. Les tournois gardent l'identifiant sous lequel ils ont été créés, et leurs pages sur _Chess-Results.com_ ne changent pas ; les arbitres du ou de la propriétaire choisi·e verront cet identifiant.

L'identifiant de votre ordinateur devient le vôtre sur _Sharly-Chess.com_ si personne ne l'a encore, pour que vos anciens tournois et les nouveaux le partagent. Il ne devient jamais celui d'un organisateur : les organisateurs ont toujours leur propre identifiant.

## Un évènement restauré ou importé

Une sauvegarde restaurée comme une copie séparée, ou un évènement importé de nouveau, ne connaît plus ses tournois sur _Chess-Results.com_, pour ne pas les mettre à jour par erreur. Pour les mettre de nouveau à jour, utilisez **Rattacher un tournoi existant** dans le menu _Chess-Results.com_ de chaque carte : choisissez le tournoi dans la liste des tournois du ou de la propriétaire de l'évènement (l'évènement doit être connecté pour que la liste s'affiche), ou indiquez son numéro. La prochaine mise en ligne met à jour ce tournoi, à la même adresse. Un tournoi déjà rattaché à un autre évènement de cet ordinateur est signalé, pour que vous n'y rattachiez pas deux évènements par erreur.

## Un tournoi supprimé sur _Chess-Results.com_

Si vous supprimez un tournoi sur _Chess-Results.com_, utilisez **Mettre en ligne comme un nouveau tournoi** dans le menu _Chess-Results.com_ de sa carte : la prochaine mise en ligne crée un nouveau tournoi, à une nouvelle adresse.

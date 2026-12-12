---
layout: page
title: Synchronisation
parent: Sharly-Chess.com
permalink: /integration/synchronisation
page_id: integration-synchronisation
nav_order: 200
---

# _Sharly-Chess.com_ — Synchronisation

Un événement créé sur _Sharly-Chess.com_ est importé dans _Sharly Chess_, qui maintient ensuite les deux à l’unisson : les inscriptions faites en ligne arrivent dans _Sharly Chess_, les modifications faites dans _Sharly Chess_ repartent vers le site, et les appariements et résultats y sont publiés au fil des tournois.

---

## Connecter un événement {#connecter-un-événement}

Dans la liste des événements, **Importer depuis Sharly-Chess.com** ouvre le site dans votre navigateur. Connectez-vous, choisissez l’événement et autorisez _Sharly Chess_ : l’événement est créé avec ses tournois et leurs inscriptions.

Tout ce qui concerne le lien se trouve ensuite dans le menu **Transfert de données** de l’événement, sous **Sharly-Chess.com**.

---

## La fenêtre Sharly-Chess.com {#the-sharly-chess-com-window}

**Transfert de données** › **Sharly-Chess.com**, dans le menu latéral de l’événement, ouvre la fenêtre qui suit le lien. Ses deux sections correspondent aux deux sens du lien.

### Inscriptions et paramètres des tournois {#registrations-and-tournament-settings}

Les modifications faites ici ou sur _Sharly-Chess.com_ sont fusionnées dans les deux sens :

- **Les joueur·euses** : inscriptions, données personnelles et pointages. Un·e joueur·euse inscrit·e en ligne apparaît dans _Sharly Chess_ ; un·e joueur·euse ajouté·e, modifié·e ou supprimé·e dans _Sharly Chess_ l’est aussi sur le site.
- **Les tournois** : nom, dates, nombre de rondes, cadence et les autres réglages que le site connaît.

**Synchroniser maintenant** synchronise immédiatement, et **Dernière synchronisation** indique quand elle a eu lieu. Avec **Synchroniser automatiquement**, _Sharly Chess_ synchronise toutes les 3 minutes, et toutes les minutes pendant un pointage ouvert.

Quand la même donnée d’un·e joueur·euse ou d’un tournoi a été modifiée des deux côtés depuis la dernière synchronisation, _Sharly Chess_ ne peut pas choisir entre les deux valeurs : **Résoudre les conflits de joueur·euses** ou **Résoudre les conflits de tournois** les présente côte à côte pour que vous en choisissiez une. Tout le reste continue de se synchroniser en attendant.

**Résoudre les doublons de joueur·euses** liste les joueur·euses qui existent d’un côté et n’ont pas pu être créé·es de l’autre parce qu’il·elles y étaient déjà, pour que l’un·e des deux soit supprimé·e.

**Importer un tournoi Sharly-Chess.com** récupère un tournoi de l’événement que cet ordinateur n’a pas encore, et **Mettre en ligne un tournoi local** crée sur le site un tournoi qui n’existe qu’ici.

### Appariements et résultats {#pairings-and-results}

Les appariements et les résultats sont publiés de cet ordinateur vers _Sharly-Chess.com_ seulement. Chaque tournoi a une ligne, avec la date de sa **Dernière mise en ligne** et son statut :

| Statut | |
|---|---|
| **Non démarré** | Le tournoi n’a pas encore commencé : il n’y a rien à mettre en ligne. |
| **Jamais mis en ligne** | Le tournoi n’a jamais été mis en ligne. |
| **À jour** | Rien n’a changé depuis la dernière mise en ligne. |
| **Modifié** | Des appariements ou des résultats ont changé depuis la dernière mise en ligne. |
| **En attente** | Une mise en ligne est prévue. |
| **En cours** | Le tournoi est en cours d’envoi. |
| **Échec** | La dernière mise en ligne a échoué : survolez le statut pour en lire la raison. |

**Mettre en ligne** envoie un tournoi, et **Mettre en ligne tous les résultats** tous les tournois. Un tournoi est aussi mis en ligne automatiquement dès que ses appariements ou ses résultats changent.

### Quand le lien échoue {#when-the-link-fails}

Un bandeau en haut de la fenêtre indique ce qui bloque le lien : pas de connexion internet, le site momentanément injoignable, l’événement supprimé sur le site, ou une autorisation échouée ou expirée. **Ré-essayer** tente de nouveau ; **Autorisation** connecte de nouveau cet ordinateur à l’événement, en se connectant sur le site.

---

## Ce que le lien règle et verrouille {#what-the-link-sets-and-locks}

L’événement importé depuis _Sharly-Chess.com_ a le plug-in **Sharly-Chess.com** activé : c’est ce qui le lie au site. Certains réglages de l’événement sont alors contrôlés depuis le site, et ne peuvent pas être modifiés dans _Sharly Chess_ : leur champ l’indique. Ce sont :

- les **Catégories d’âge** de l’événement, avec leur date de référence et le mois où elles changent ;
- **Autoriser les joueur·euses multi-tournois**, tant qu’aucun·e joueur·euse ne joue plusieurs tournois.

Modifiez-les sur le site : la synchronisation suivante les rapporte.

Certaines actions sont refusées tant que les tournois sont liés :

- un·e joueur·euse ne peut pas être déplacé·e d’un tournoi synchronisé avec _Sharly-Chess.com_ vers un tournoi qui ne l’est pas ;
- les joueur·euses ne peuvent être réparti·es entre les tournois que si tous sont synchronisés.

Le lien ne fonctionne que pour les événements individuels.

---

## Plusieurs ordinateurs sur un même événement {#plusieurs-ordinateurs-sur-un-même-événement}

Plusieurs ordinateurs peuvent être connectés au même événement en même temps : les organisateur·rices qui gèrent les inscriptions, les arbitres qui dirigent chacun·e leurs tournois. Un ordinateur peut contenir tous les tournois de l’événement, ou seulement certains.

**Connectez chaque ordinateur séparément**, avec **Importer depuis Sharly-Chess.com**, plutôt que de copier le fichier de l’événement de l’un à l’autre (voir [copier un événement](#copying-an-event-to-another-computer) plus bas). Un ordinateur qui ne dirige que certains tournois peut supprimer les autres une fois l’événement importé : leurs joueur·euses restent inscrit·es sur le site. **Importer un tournoi Sharly-Chess.com** permet d’en récupérer un plus tard.

Le site est le point de rencontre : chaque ordinateur envoie ce qu’il a modifié et reçoit ce que les autres ont modifié.

- **Chaque ordinateur n’envoie que les données qu’il a modifiées.** Une personne qui corrige le club d’un·e joueur·euse pendant qu’une autre pointe le·la même joueur·euse n’annule aucune des deux modifications.
- **La même donnée modifiée sur deux ordinateurs** avant leur synchronisation est un conflit, résolu sur l’ordinateur qui synchronise en second.
- **Un seul ordinateur apparie un tournoi et en met les résultats en ligne.** Les résultats mis en ligne depuis deux ordinateurs pour le même tournoi se remplacent l’un l’autre sur le site.

### Un·e joueur·euse retiré·e en ligne après avoir joué {#une-joueureuse-retirée-en-ligne-après-avoir-joué}

Une inscription peut être annulée ou supprimée sur le site — par le·la joueur·euse, ou par un·e organisateur·rice sur un autre ordinateur — alors que le·la joueur·euse a déjà joué. L’ordinateur qui détient les appariements ne le·la retire pas de lui-même : le·la joueur·euse reste dans le tournoi tel·le quel·le, et **Joueur·euses retiré·es sur Sharly-Chess.com** le·la liste dans la fenêtre **Sharly-Chess.com**. Le menu **Transfert de données** affiche un badge d’erreur tant que chaque cas n’est pas traité :

- **Forfait définitif** déclare le·la joueur·euse forfait pour chaque ronde où rien n’est encore enregistré pour lui·elle ; les rondes déjà jouées, et les byes qu’il·elle avait demandés, sont conservés.
- **Conserver** laisse le·la joueur·euse dans le tournoi et l’inscrit de nouveau sur le site à la prochaine synchronisation.

Vérifiez cette liste avant d’apparier la ronde suivante.

### Un·e joueur·euse déplacé·e dans un autre tournoi {#une-joueureuse-déplacée-dans-un-autre-tournoi}

Quand un·e joueur·euse est déplacé·e, en ligne ou sur un autre ordinateur, dans un tournoi que cet ordinateur ne contient pas, il·elle quitte le tournoi de cet ordinateur. Un·e joueur·euse qui a déjà joué reste où il·elle est, et est replacé·e dans son tournoi sur le site.

### Les modifications refusées par le site {#les-modifications-refusées-par-le-site}

Si le site refuse une modification — une valeur qu’il n’accepte pas, ou une erreur passagère de son côté — la dernière synchronisation indique un échec, le menu **Transfert de données** affiche un badge d’erreur, et la modification est renvoyée à la prochaine synchronisation. Les logs indiquent quelle modification a été refusée et pourquoi.

---

## Copier, dupliquer et restaurer {#copying-duplicating-and-restoring}

### Copier un événement sur un autre ordinateur {#copying-an-event-to-another-computer}

La connexion à _Sharly-Chess.com_ appartient à l’ordinateur qui l’a établie. Quand le fichier d’un événement est copié sur un autre ordinateur, la copie n’utilise pas cette connexion : sa première synchronisation s’arrête sur _L’autorisation a échoué ou expiré_, et l’ordinateur d’origine continue comme avant.

Le bouton **Autorisation** de la fenêtre **Sharly-Chess.com** connecte la copie séparément, après quoi les deux ordinateurs se synchronisent. Si l’ordinateur d’origine n’en a plus besoin, le plus simple est de ne plus l’utiliser.

### Dupliquer un événement {#duplicating-an-event}

Un événement **dupliqué** n’est pas lié à _Sharly-Chess.com_ : c’est une copie à consulter, dont rien n’est mis en ligne ni synchronisé. Le plug-in **Sharly-Chess.com** est désactivé dans la copie, ce qui libère les champs que le site contrôlait. L’événement d’origine garde le lien.

### Restaurer une sauvegarde {#restoring-a-backup}

Restaurer une [sauvegarde]({% link docs/running-an-event/backups.fr.md %}) d’un événement lié ramène en arrière les rondes et les résultats, et la mise en ligne suivante les envoie au site. Cela ne ramène pas en arrière les joueur·euses : _Sharly-Chess.com_ détient cette liste, et la synchronisation suivante rapporte les inscriptions, pointages et données des joueur·euses tels qu’ils sont sur le site, y compris celles et ceux ajouté·es, modifié·es ou supprimé·es depuis la sauvegarde. Refaites ces corrections après la restauration, ou faites-les sur le site.


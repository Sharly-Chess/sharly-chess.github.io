---
layout: page
title: ChessEvent
parent: Pour la France
permalink: /plugins/france/chessevent
page_id: chessevent-plugin
nav_order: 500
---

# Le plug-in _ChessEvent_

_ChessEvent_ est la plateforme d'inscription en ligne utilisée par de nombreux tournois organisés en France, gérée par la Ligue de Bretagne des Échecs. Le plug-in **ChessEvent** importe dans vos tournois les joueur·euses qui y sont inscrit·es, avec leur inscription et leur pointage, et les importe de nouveau à tout moment pour récupérer les inscriptions tardives.

Le plug-in nécessite le [plug-in FFE]({% link docs/plugins/france/ffe.fr.md %}), installé avec lui, et fonctionne pour les évènements individuels dont la fédération est FRA. [Installez-le]({% link docs/plugins/index.fr.md %}), puis activez-le dans la section **Plug-ins** de la configuration de l'évènement.

---

## Le compte ChessEvent {#the-chessevent-account}

Quand le plug-in est activé, la configuration de l'évènement demande les identifiants utilisés pour tous ses tournois :

- **Identifiant ChessEvent** et **Mot de passe ChessEvent** : ceux de votre compte sur la plateforme ;
- **Évènement ChessEvent** : l'identifiant de l'évènement sur la plateforme, qui figure dans l'adresse de sa page.

{% figure [caption: "Un évènement sur la plateforme _ChessEvent_"] %}
![Un évènement sur la plateforme _ChessEvent_](/assets/images/chessevent/chessevent-example.jpg)
{% endfigure %}

Ici, l'identifiant de l'évènement est `BRE_35_Bretagnejeunes2025`, et celui de l'un de ses tournois `Tournoi U12`.

---

## Importer un tournoi {#importing-a-tournament}

Dans l'onglet **Tournois**, choisissez **Importer un tournoi** › **ChessEvent**. L'identifiant, le mot de passe et l'évènement sont ceux de l'évènement, indiqués comme _défini dans l'évènement_ : ne les remplissez que pour en utiliser d'autres pour ce tournoi. Donnez le **Tournoi ChessEvent**, le nom du tournoi sur la plateforme, comme `Tournoi U12`.

Un nouveau tournoi est créé avec les joueur·euses inscrit·es sur _ChessEvent_, et leur pointage.

---

## Synchroniser les tournois {#synchronising-the-tournaments}

**Transfert de données** › **ChessEvent**, dans le menu latéral de l'évènement, ouvre **Synchroniser les tournois avec ChessEvent**. Chaque tournoi a une ligne, avec son **Tournoi ChessEvent**, son **Statut** et la date de sa **Dernière synchronisation**.

{: .warning }
> :warning: Synchroniser un tournoi **écrase toutes les données de ses joueur·euses** avec celles de _ChessEvent_ : les joueur·euses sont supprimé·es puis importé·es de nouveau. Les modifications faites aux joueur·euses dans _Sharly Chess_ sont perdues. Cochez **Je confirme avoir pris connaissance de l'avertissement** pour synchroniser.

Le bouton d'une ligne synchronise ce tournoi, et **Synchroniser tous les tournois** tous les tournois. Une fois un tournoi commencé, il ne peut plus être synchronisé : son statut devient **Démarré**.

| Statut | |
|---|---|
| **Jamais synchronisé** | Le tournoi n'a pas encore été synchronisé. |
| **Succès** | La dernière synchronisation a réussi. |
| **Non configuré**, **Erreur de configuration** | L'identifiant, le mot de passe, l'évènement ou le tournoi manque : survolez le statut pour savoir lequel. |
| **Démarré** | Le tournoi a commencé : le plug-in ne le modifie plus. |
| **Connexion échouée**, **Authentification échouée**, **Accès non-autorisé** | _ChessEvent_ n'a pas pu être joint, ou a refusé l'identifiant et le mot de passe. |
| **Évènement introuvable**, **Tournoi introuvable** | L'identifiant de l'évènement ou le nom du tournoi n'est pas celui de la plateforme. |
| **Erreur inattendue** | Autre chose s'est mal passé : les logs disent quoi. |

{: .tip }
> :point_right: Corrigez les données des joueur·euses sur _ChessEvent_ plutôt que dans _Sharly Chess_ jusqu'au début du tournoi : la synchronisation suivante effacerait les corrections faites dans _Sharly Chess_.

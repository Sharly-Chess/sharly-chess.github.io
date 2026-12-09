---
layout: page
title: Journal
permalink: /journal/
page_id: journal
parent: Gérer un événement
nav_order: 160
---

# Journal

Chaque évènement tient un journal de ce qui lui est fait : résultats, appariements, joueur·euses, équipes, tournois et comptes du staff, avec quand cela a été fait, par qui et d'où. Quand un résultat est contesté, ou qu'un·e joueur·euse affirme avoir été pointé·e, le journal dit ce qui s'est passé.

Ouvrez-le avec **Journal** dans le menu latéral de l'évènement.

![La page Journal](/assets/images/journal/journal.fr.webp)

Les entrées les plus récentes viennent en premier, et les plus anciennes sont chargées au fil du défilement. La page suit l'évènement en direct : une entrée écrite depuis un autre appareil, un écran ou un plugin apparaît aussitôt en haut.

---

## Les colonnes {#the-columns}

| Colonne | Contenu |
|---|---|
| **Date** | Quand l'action a été faite, à la minute près. |
| **Tournoi** | Le tournoi concerné, s'il y en a un. |
| **Ronde** | La ronde concernée, s'il y en a une. |
| **Action** | Ce qui a été fait, en une phrase, avec une icône pour sa catégorie. Une [remarque](#adding-a-note) est affichée telle qu'elle a été écrite. |
| **Qui** | **Administrateur·ice**, ou le nom du [compte du staff]({% link docs/network/staff.fr.md %}) depuis lequel l'action a été faite. Un compte supprimé reste nommé, suivi de _(compte supprimé)_. **Personne** est affiché pour ce que _Sharly Chess_ a fait de lui-même. |
| **Où** | **Cet ordinateur** (celui qui fait tourner _Sharly Chess_), **Autre appareil** du [réseau]({% link docs/network/index.fr.md %}), **Écran [nom]** pour un pointage ou un résultat saisi sur un écran, ou le nom d'un plugin, comme _Sharly-Chess.com_ ou _ChessEvent_, pour ce qu'il a importé. Survolez **Autre appareil** ou un écran pour voir l'adresse de l'appareil. |

Les phrases sont composées dans la langue de la personne qui lit le journal, mais les joueur·euses, équipes et tournois sont nommés comme ils l'étaient à ce moment-là : renommer un·e joueur·euse, ou le·la supprimer, ne change pas les entrées qui le·la nomment.

---

## Ce qui est consigné {#what-gets-recorded}

| Catégorie | Actions |
|---|---|
| **Résultats** | Résultats saisis, modifiés ou effacés ; vainqueurs des matchs à élimination directe ; points de bonus et de pénalité ; coups illégaux ; parties [corrigées pour le rapport Elo]({% link docs/running-an-event/fide-mode.fr.md %}#corriger-une-partie-pour-le-rapport-elo) ; le départage manuel. |
| **Appariements** | Rondes appariées, désappariées, publiées et dépubliées ; échiquiers appariés ou désappariés à la main ; appariement manuel ; couleurs permutées ; byes ; paramètres d'appariement ; [appariements interdits]({% link docs/running-an-event/prohibited-pairings.fr.md %}) ; calendriers des tournois toutes rondes. |
| **Joueur·euses** | Joueur·euses ajouté·es, modifié·es, renommé·es, déplacé·es, remplacé·es, supprimé·es, retiré·es ou réintégré·es ; pointage ; imports ; renumérotation ; mises à jour depuis une source de données. |
| **Équipes** | La même chose pour les équipes, leurs compositions et leurs joueur·euses. |
| **Tournois** | Tournois créés, importés, renommés ou supprimés ; le nombre de rondes ; les [départages]({% link docs/running-an-event/tie-breaks.fr.md %}) ; le système d'appariement ; l'ouverture et la fermeture du pointage en ligne ; les paramètres ; la sortie du [mode FIDE]({% link docs/running-an-event/fide-mode.fr.md %}). |
| **Évènement** | L'évènement créé, importé ou restauré depuis une [sauvegarde]({% link docs/running-an-event/backups.fr.md %}) ; ses paramètres ; les comptes du staff et leurs niveaux d'accès. |
| **Notes** | Les [remarques](#adding-a-note) écrites par les arbitres. |

Les écrans, les chronomètres et les prix ne sont pas consignés : ils montrent l'évènement, ou viennent après son arbitrage, et n'en font pas partie.

{: .note }
> :information_source: Le bouton **Écarts** de l'onglet Appariements est autre chose : il ne liste que les atteintes à l'intégrité des appariements et les modifications des paramètres figés d'un tournoi, qui sont aussi inscrites dans son fichier TRF (voir [Mode FIDE]({% link docs/running-an-event/fide-mode.fr.md %}#deviations)).

---

## Filtrer le journal {#filtering-the-journal}

Les quatre listes au-dessus du tableau le restreignent :

- **Tournoi** : un tournoi, ou **Tous les tournois**.
- **Catégorie** : l'une des catégories ci-dessus, ou **Tout**.
- **Qui** : une personne, ou **Tout le monde**.
- **Où** : un endroit, comme un appareil du réseau ou un écran, ou **Partout**.

Les listes ne proposent que ce que contient le journal.

---

## Ajouter une remarque {#adding-a-note}

Les actions ne disent pas tout : une décision, une réclamation, une observation. **Ajouter une remarque** (ou la touche `+`) en écrit une dans le journal.

![La fenêtre Ajouter une remarque au journal](/assets/images/journal/note-window.fr.webp){: .window}

- **Remarque** : le texte de la remarque.
- **Tournoi** : le tournoi concerné, ou **Aucun en particulier**. La remarque reçoit la ronde en cours du tournoi.

Une remarque peut être supprimée avec le bouton <i class="bi-trash"></i> au bout de sa ligne. Les autres entrées ne peuvent être ni modifiées ni supprimées.

---

## Télécharger le journal {#downloading-the-journal}

**Télécharger** enregistre tout le journal, quels que soient les filtres, dans un fichier CSV nommé `<identifiant de l'évènement>-journal.csv`, qui s'ouvre dans n'importe quel tableur. Il a une colonne pour chaque colonne de la page, plus la **Catégorie**, la **Remarque** et l'**Adresse** de l'appareil.

---

## Qui peut voir le journal {#who-can-see-the-journal}

L'administrateur·ice, et les comptes du staff autorisés à **Voir le journal de l'évènement et y écrire des remarques**, ce qui fait partie du niveau d'accès **Arbitrage en chef** (voir [Niveaux d'accès]({% link docs/network/access-levels.fr.md %})).

## Le journal et les copies de l'évènement {#the-journal-and-copies-of-the-event}

- Un [évènement exporté]({% link docs/running-an-event/importing-tournaments.fr.md %}#exporting-an-event) emporte son journal, sauf si **Inclure le journal** est désactivé. Il est aussi laissé de côté avec les joueur·euses, puisqu'il les nomme.
- Un évènement **dupliqué** commence avec un journal vide, dont la première entrée dit de quel évènement il est la copie.

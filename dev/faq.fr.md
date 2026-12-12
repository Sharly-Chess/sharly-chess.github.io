---
layout: page
title: Foire Aux Questions
permalink: /faq/
page_id: faq
nav_order: 800
---

# Foire Aux Questions

## L'application {#lapplication}

{% details Peut-on restreindre l'accès à l'interface d'arbitrage ? %}
  L'interface d'administration, qui permet toutes les opérations sur le serveur, est accessible depuis le serveur seulement, sur l'URL locale (`http://localhost` ou `http://127.0.0.1`).

  Pour accéder depuis le serveur aux pages publiques comme depuis un client (pour le pointage et la saisie des résultats), connectez-vous à l'interface publique (`http://192.168.x.x`) et les pages d'arbitrage ne seront par défaut pas accessibles.

  Vous pouvez enfin déléguer certaines opérations d'arbitrage à des clients dans l'[onglet Staff]({% link docs/network/staff.fr.md %}).
{% enddetails %}

{% details id:standard-rating caption:"Pourquoi les joueur·euses sans classement rapide ou blitz sont-ils·elles rangé·es selon leur classement standard ?"  %}

Les [Règlements du classement _FIDE_ pour les tournois rapides et blitz](https://handbook.fide.com/chapter/B02RBRegulations2024) indiquent, à l’Article 7.2.1 :

<div class="quote">
  Si un·e joueur·euse non classé·e possède un classement standard au début d’un tournoi rapide ou blitz, son classement standard est utilisé pour le calcul du classement. Ce·tte joueur·euse est considéré·e comme classé·e, et les articles 7.2.2 à 7.2.5 ci-dessous ne s’appliquent pas.
</div>

Un·e joueur·euse qui pense que son adversaire est non classé·e peut donc être surpris·e de découvrir que sa partie a influencé son propre classement !

Cette règle concerne **uniquement** le calcul des classements, et non pas les appariements. Cependant, le Manuel de l’arbitre _FIDE_ précise :

<div class="quote">
  Si aucun classement fiable n’est connue pour un·e joueur·euse, les arbitres doivent en faire une estimation aussi précise que possible.
</div>

Ainsi, l’arbitre est libre d’attribuer une estimation valable pour le classement des joueur·euses non classé·es.

Il est donc judicieux d’utiliser le classement standard pour les joueur·euses non classé·es dans les tournois rapides et blitz, car cela permet d’éviter des surprises désagréables. C’est ce que fait la [récupération du classement]({% link docs/running-an-event/creating-a-tournament.fr.md %}#ratings) par défaut d’un tournoi rapide ou blitz : le classement _FIDE_ standard suit le classement _FIDE_ rapide (ou blitz), de sorte qu’un·e joueur·euse sans classement rapide (ou blitz) est rangé·e selon son classement standard. Choisissez une autre **Récupération du classement** dans les paramètres du tournoi pour les ranger autrement.

Nous recommandons d’ajouter cette précision dans vos règlements. Un exemple se trouve dans les [Règlements des Championnats du Monde _FIDE_ de parties rapides et blitz 2025](https://handbook.fide.com/files/handbook/wrbc_regulations_2025_open.pdf), qui le mentionnent explicitement à l’Article 4.2.4.1 :

<div class="quote">
  Si un·e joueur·euse n’a pas de classement rapide, son classement standard sera utilisée pour la liste de départ, les appariements (voir Article 4.2.5) et le calcul des départages.
</div>

Ceci est encore plus important si vous utilisez un départage basé sur les classements, puisque les [Règlements _FIDE_ sur les départages](https://handbook.fide.com/chapter/TieBreakRegulations082024) précisent (section 10) :

<div class="quote">
  Ces départages doivent être retirés de la liste des départages d’un tournoi lorsqu’il y a des joueur·euses non classé·es, sauf si des règles détaillées concernant la gestion de ces joueur·euses sont incluses dans les règlements du tournoi ou établies et publiées par l’arbitre principal avant le début du tournoi.
</div>

{% enddetails %}

{% details id:moving caption:"Comment déplacer mes évènements sur un autre ordinateur ?" %}
  Installez _Sharly Chess_ sur l'autre ordinateur (voir le [guide d'installation]({% link docs/getting-started/installation.fr.md %})), puis pour chaque évènement :

  1. sur le premier ordinateur, cliquez sur <i class="bi-box-arrow-right"></i> **Exporter** sur la ligne de l'évènement, sur la page d'accueil, en gardant les joueur·euses et le journal (voir [Exporter un évènement]({% link docs/running-an-event/creating-an-event.fr.md %}#exporting-an-event)) ;
  2. copiez le fichier `.sce` sur l'autre ordinateur, avec une clé USB ou par mél ;
  3. sur l'autre ordinateur, choisissez **Créer un évènement** › **Importer un fichier SCE**.

  Ne copiez pas à la main les fichiers du dossier des données : un fichier exporté contient tout ce dont l'évènement a besoin, quels que soient la version et le système de l'autre ordinateur, tant que son _Sharly Chess_ n'est pas plus ancien. Un évènement lié à [_Sharly-Chess.com_]({% link docs/events/synchronisation.fr.md %}#copying-an-event-to-another-computer) doit être connecté de nouveau sur l'autre ordinateur.
{% enddetails %}

{% details id:updating caption:"Comment mettre à jour Sharly Chess ?" %}
  - **Windows** et **macOS** : quand une version plus récente sort, **Des mises à jour sont disponibles !** apparaît dans la fenêtre de l'application : cliquez sur **Installer** (voir [Mises à jour]({% link docs/getting-started/installation.fr.md %}#updates)). L'onglet **À propos** cherche les mises à jour à la demande.
  - **Linux** : _Sharly Chess_ est mis à jour avec vos autres applications Flatpak, ou avec `flatpak update --user` (voir le [guide d'installation Linux]({% link docs/getting-started/installation-linux.fr.md %}#mises-à-jour)).

  Vos évènements et vos paramètres sont copiés dans la nouvelle version, et les données de la version précédente sont conservées.
{% enddetails %}

## Problèmes sous Windows {#problèmes-sous-windows}

Pour l'installation elle-même, y compris _Microsoft Defender SmartScreen_ et les antivirus, voir le [guide d'installation]({% link docs/getting-started/installation.fr.md %}).


{% details Blocage du serveur web par le pare-feu du serveur %}
  Par défaut, il est possible que le serveur web ne soit pas autorisé par le pare-feu du serveur, comme par exemple ici avec _Microsoft Defender_ :

  {: .text-center}
  ![Demande d'ouverture du pare-feu _Microsoft Defender_](/assets/faq/faq-system-defender-firewall-1.jpg)

  Selon votre pare-feu, le message pourra être différent et la méthode d'ouverture des ports nécessaires pourra également différer ;
  si nécessaire, contactez votre administrateur réseau pour ouvrir les flux entrants du serveur (par défaut le port `80` en `tcp/udp`, ci-dessous l'autorisation ).

  {: .text-center}
  ![Exemple d'autorisation du pare-feu _Microsoft Defender_ pour _Sharly Chess_](/assets/faq/faq-system-defender-firewall-2.jpg)
{% enddetails %}

{% details Tous les ports candidats [`80`, `81`, `8080`, `8081`] sont déjà utilisés, impossible de démarrer le serveur web %}
  La serveur de _Sharly Chess_ utilise plusieurs ports prédéfinis pour répondre aux requêtes des clients (affichage des écrans, saisie des scores...).

  Si le serveur _Sharly Chess_ vous indique au démarrage que tous les ports sont utilisés, vous devez essayer de trouver les applications qui utilisent les ports sur votre serveur et les arrêter avant de relancer le serveur _Sharly Chess_.

  Pour trouver l'application qui utilise déjà un port sur votre serveur, vous pouvez ouvrir un interpréteur de commande en mode administrateur et lancer la commande `netstat -ab` :

  {: .text-center}
  ![Examen des ports utilisés sur le serveur](/assets/faq/faq-system-netstat.jpg)

  (ici le port `80` est utilisé par un autre serveur web `httpd.exe`)
{% enddetails %}

<script>
  if (location.hash) {
    document.querySelector(location.hash)?.setAttribute("open", "");
  }
</script>

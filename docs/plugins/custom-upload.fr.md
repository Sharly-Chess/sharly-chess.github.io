---
layout: page
title: Mise en ligne personnalisée
parent: Plug-ins (extensions)
permalink: /plugins/custom-upload
page_id: plugins-custom-upload
nav_order: 150
---

# Mise en ligne personnalisée

Le plug-in **Mise en ligne personnalisée** publie les documents d'un évènement sur votre propre site web, comme celui de votre club ou du tournoi : les appariements, le classement, la grille américaine… sont envoyés sous forme de pages web sur votre serveur, en FTP, FTPS ou SFTP, à la demande ou automatiquement au fil du tournoi.

Pour l'utiliser, [installez le plug-in]({% link docs/plugins/index.fr.md %}), activez-le dans la section **Plug-ins** de la configuration de l'évènement, puis ouvrez **Transfert de données** › **Serveur personnel** dans le menu latéral de l'évènement.

---

## La connexion {#the-connection}

La connexion à votre serveur se règle une fois pour l'évènement : cliquez sur <i class="bi-pencil"></i> à côté de **Connexion**, en haut de la fenêtre **Mise en ligne personnalisée**.

![La fenêtre de configuration de la connexion](/assets/images/custom-upload/connection-window.fr.webp){: .window}

| Champ | |
|---|---|
| **Hôte** | L'adresse du serveur, donnée par votre hébergeur, comme `ftp.my-chess-club.org`. **Obligatoire.** |
| **Protocole** | **SFTP**, ou **FTPS**, qui chiffrent le mot de passe et les fichiers, ou **FTP** non sécurisé, seulement si votre serveur ne propose rien d'autre. |
| **Port** | Seulement si votre hébergeur en donne un : 22 est utilisé par défaut en SFTP, 21 en FTP et FTPS. |
| **Identifiant FTP**, **Mot de passe FTP** | Le compte donné par votre hébergeur. L'identifiant est obligatoire. |
| **Dossier sur le serveur par défaut** | Le dossier où vont les documents, comme `/www/open-2026`. Vide, ils vont dans le dossier sur lequel s'ouvre le compte. Chaque document peut être envoyé dans un autre dossier. |

**Tester la connexion** se connecte au serveur avec ces réglages, et indique ce qui ne va pas en cas d'échec.

À la première connexion à un serveur SFTP, _Sharly Chess_ ne le connaît pas encore, et affiche l'**empreinte** de sa clé. Vérifiez auprès de votre hébergeur que c'est la bonne, puis cliquez sur **Faire confiance à ce serveur** : personne ne peut ainsi se faire passer pour le serveur afin de voler votre mot de passe. Si la clé d'un serveur auquel vous avez fait confiance change, _Sharly Chess_ vous avertit en rouge : ne lui faites de nouveau confiance que si votre hébergeur confirme la nouvelle empreinte.

Cliquez sur **Enregistrer**.

{: .note }
> :information_source: Le mot de passe n'est pas copié quand l'évènement est [dupliqué]({% link docs/running-an-event/creating-an-event.fr.md %}), et la connexion est laissée de côté dans un [évènement exporté]({% link docs/running-an-event/importing-tournaments.fr.md %}#exporting-an-event), sauf si vous choisissez de l'inclure.

---

## Les documents à mettre en ligne {#the-documents-to-upload}

**Ajouter un document** ajoute un document à la liste des mises en ligne.

![Ajouter un document à la liste](/assets/images/custom-upload/document-window.fr.webp){: .window}

- **Document** : n'importe lequel des [documents]({% link docs/documents/index.fr.md %}) de l'évènement, avec ses options habituelles (tournoi, ronde, colonnes…). Un document laissé sur la dernière ronde possible suit le tournoi : c'est toujours la ronde la plus récente qui est mise en ligne.
- **Dossier sur le serveur** : le dossier où va le document, quand ce n'est pas celui par défaut.
- **Nom du fichier sur le serveur** : le nom du fichier, comme `appariements-a`. Donnez-en un pour chaque document : sinon, _Sharly Chess_ compose un long nom à partir de l'évènement, du document et de ses options. L'extension `.html` est ajoutée.

**Ajouter à la liste** ajoute le document. Ajoutez-en autant que nécessaire, par exemple les appariements et le classement de chaque tournoi.

---

## Mettre en ligne {#uploading}

![La fenêtre Mise en ligne personnalisée avec deux documents](/assets/images/custom-upload/upload-window.fr.webp){: .window}

Chaque document de la liste affiche sa **Destination**, son statut et la date de sa **Dernière mise en ligne** :

| Statut | |
|---|---|
| **Jamais mis en ligne** | Le document n'a pas encore été mis en ligne. |
| **À jour** | Rien n'a changé depuis la dernière mise en ligne. |
| **Modifié** | Les données ont changé depuis la dernière mise en ligne. |
| **En attente** | Une mise en ligne est prévue. |
| **En cours** | Le document est en cours d'envoi. |
| **Non configuré** | La connexion n'est pas encore réglée. |
| **Échec** | La dernière mise en ligne a échoué. Survolez le statut pour en lire la raison : le serveur n'a pas pu être joint, l'identifiant ou le mot de passe est erroné, ou le dossier n'existe pas sur le serveur. |

- <i class="bi-cloud-arrow-up-fill"></i> met en ligne un document, et **Mettre en ligne tous les documents** toute la liste.
- L'interrupteur en début de ligne met le document en ligne **automatiquement**, dès que les données du tournoi qu'il couvre changent : un résultat saisi, une ronde appariée… Un document est mis en ligne au plus une fois par minute. L'interrupteur de l'en-tête les active ou désactive tous d'un coup.
- <i class="bi-pencil"></i> modifie un document, et <i class="bi-trash"></i> le retire de la liste.

{: .tip }
> :point_right: Créez une fois pour toutes, au début de l'évènement, les liens vers les pages mises en ligne depuis votre site : les fichiers gardent leur nom, et les liens restent donc valides de ronde en ronde.

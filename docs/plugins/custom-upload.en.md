---
layout: page
title: Custom upload
parent: Plugins
permalink: /plugins/custom-upload
page_id: plugins-custom-upload
nav_order: 150
---

# Custom upload

The **Custom upload** plugin publishes the documents of an event on a website of your own, such as the website of your club or of the tournament: the pairings, the standings, the crosstable… are uploaded as web pages to your server, by FTP, FTPS or SFTP, on demand or automatically as the tournament goes on.

To use it, [install the plugin]({% link docs/plugins/index.en.md %}), turn it on in the **Plugins** section of the event's configuration, then open **Data transfer** › **Custom location** in the sidebar of the event.

---

## The connection {#the-connection}

The connection to your server is set once for the event: click <i class="bi-pencil"></i> next to **Connection** at the top of the **Custom upload** window.

![The connection configuration window](/assets/images/custom-upload/connection-window.en.webp){: .window}

| Field | |
|---|---|
| **Host** | The address of the server, given by your hosting provider, such as `ftp.my-chess-club.org`. **Required.** |
| **Protocol** | **SFTP (FTP over SSH)** or **FTPS (FTP with TLS/SSL)**, which encrypt the password and the files, or **FTP (unsecured)**, only if your server offers nothing else. |
| **Port** | Only if your provider gives one: 22 is used by default for SFTP, 21 for FTP and FTPS. |
| **FTP username**, **FTP password** | The account given by your hosting provider. The username is required. |
| **Default server path** | The folder the documents go to, such as `/www/open-2026`. Empty, they go to the folder the account opens on. Each document can be sent to another folder. |

**Connection test** connects to the server with these settings, and says what went wrong if it fails.

The first time you connect to an SFTP server, _Sharly Chess_ does not know it yet, and shows the **fingerprint** of its key. Check with your hosting provider that it is the right one, then click **Trust this server**: this makes sure that nobody impersonates the server to steal your password. If the key of a server you trusted changes, _Sharly Chess_ warns you in red: trust it again only if your provider confirms the new fingerprint.

Click **Save**.

{: .note }
> :information_source: The password is not copied when the event is [duplicated]({% link docs/running-an-event/creating-an-event.en.md %}), and the connection is left out of an [exported event]({% link docs/running-an-event/importing-tournaments.en.md %}#exporting-an-event) unless you choose to include it.

---

## The documents to upload {#the-documents-to-upload}

**Add document** adds a document to the upload list.

![Adding a document to the upload list](/assets/images/custom-upload/document-window.en.webp){: .window}

- **Document**: any of the [documents]({% link docs/documents/index.en.md %}) of the event, with its usual options (tournament, round, columns…). A document left on the last possible round follows the tournament: it is always the latest round that is uploaded.
- **Server path**: the folder the document goes to, when it is not the default one.
- **Filename on server**: the name of the file, such as `pairings-a`. Give one for each document: otherwise _Sharly Chess_ builds a long name from the event, the document and its options. The `.html` extension is added.

**Add to list** adds the document. Add as many as you need, for instance the pairings and the standings of each tournament.

---

## Uploading {#uploading}

![The Custom upload window with two documents](/assets/images/custom-upload/upload-window.en.webp){: .window}

Each document of the list shows its **Destination**, its **Status** and the date of its **Last upload**:

| Status | |
|---|---|
| **Never uploaded** | The document has not been uploaded yet. |
| **Up to date** | Nothing has changed since the last upload. |
| **Modified** | The data has changed since the last upload. |
| **Pending** | An upload is planned. |
| **Ongoing** | The document is being uploaded. |
| **Not configured** | The connection is not set yet. |
| **Failure** | The last upload failed. Hover over the status to read why: the server could not be reached, the username or password is wrong, or the folder does not exist on the server. |

- <i class="bi-cloud-arrow-up-fill"></i> uploads one document, and **Upload all documents** the whole list.
- The switch at the start of a row uploads the document **automatically**, as soon as the data of the tournament it covers changes: a result entered, a round paired… A document is uploaded at most once a minute. The switch in the heading turns all the documents on or off at once.
- <i class="bi-pencil"></i> changes a document, and <i class="bi-trash"></i> removes it from the list.

{: .tip }
> :point_right: Link the uploaded pages from your website once, at the beginning of the event: the files keep their names, so the links keep working round after round.

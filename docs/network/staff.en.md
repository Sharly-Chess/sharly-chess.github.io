---
layout: page
title: Staff Accounts
parent: Network
permalink: /staff/
page_id: staff
nav_order: 371
---

# Staff Accounts

Staff accounts let the other arbiters and the staff of an event use _Sharly Chess_ from their own device, a laptop, a tablet or a phone, with only the rights you give them. They also record who is the chief arbiter, the deputy arbiters and the arbiters of each tournament.

Accounts belong to an **event**: create them in the **Staff** tab of the event. They are copied when the event is [duplicated]({% link docs/running-an-event/creating-an-event.en.md %}), and exported with it.

![The Staff tab](/assets/images/staff/staff-tab.en.webp)

The tab always lists two accounts that cannot be changed:

- **Admin**: the computer running _Sharly Chess_, which can do everything.
- **Anonymous**: every device not logged in to an account. Its permissions are what everybody on the network can do: by default, view the public screens, and check in or enter results on those that accept it.

---

## Creating an account {#creating-an-account}

**Create an account** opens the account form:

![The Create account window](/assets/images/staff/account-window.en.webp)

- **Enable this account**: a disabled account cannot be logged in to, but keeps its settings. Disable the account of someone who has left, rather than deleting it.
- **Password**: only needed for someone who will connect from another device. An account without a password records an arbiter of the event, for the documents, without giving any access.
- **Staff information**: the name of the staff member, their contact details, their _FIDE_ ID and arbiter title. Search the [data sources]({% link docs/player-databases/index.en.md %}) to fill them in, as for a player.
- **Staff member roles**: the tournaments where the staff member is **Chief arbiter**, **Deputy arbiter** or **Arbiter**. The roles are printed on the documents that name the arbiters, and written in the TRF files of the tournaments. They give no rights by themselves.

---

## Giving permissions {#giving-permissions}

What a staff member can do is given by the **permissions** of their account. Click <i class="bi-shield-check"></i> on the account, then **Add**:

![The Create permission window](/assets/images/staff/permission-window.en.webp){: .window}

- **Access level**: what the staff member can do, such as **Pairing** or **Deputy Chief Arbitration** (see [Access levels]({% link docs/network/access-levels.en.md %})).
- **Tournaments**: the tournaments where they can do it, or **All the tournaments**.

An account can have several permissions, for instance **Pairing** in one tournament and **Check-in via public screens** in all of them.

---

## Logging in from another device {#logging-in-from-another-device}

On another device of the [network]({% link docs/network/index.en.md %}), open the address of _Sharly Chess_ and choose the event. **Sign in**, in the sidebar, opens the **Profile** window:

![The Profile window, not logged in](/assets/images/staff/profile-window.en.webp){: .window}

Choose the **Account**, type its **Password**, then **Log in**. The sidebar then shows the name of the account, and the tabs its permissions allow. **Log out**, in the same window, goes back to the anonymous account.

The **Profile** window also sets the **Language** and the **Administration theme** of that device, and lists the permissions of the account.

---

## Access levels {#access-levels}

Access levels let you define the operations that staff can perform on devices connected to the _Sharly Chess_ server via the network.
You can also adjust the permissions of the **Anonymous** account, for example if you wish to disallow access to the public screens.

_Sharly Chess_ access levels are organized hierarchically:

<img class="no-border" src="../../assets/images/access-levels/access-levels-inheritance-en.jpg" alt="Inheritance of access levels">

- 🟢 “Basic” access levels are granted by default to all connected devices (they can be revoked).
- 🟡 To gain higher access levels, devices must be authenticated by logging in with an account.
- 🔴 The application's _Administration_ access level is reserved for the _Sharly Chess_ server.

:point_right: [See the authorized actions of each access level]({% link docs/network/access-levels.en.md %})

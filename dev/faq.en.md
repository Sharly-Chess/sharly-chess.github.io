---
layout: page
title: Frequently Asked Questions
permalink: /faq/
page_id: faq
nav_order: 800
---

# Frequently Asked Questions

## The Tournament Manager {#the-tournament-manager}

{% details Can access to the arbitration interface be restricted? %}
  The administration interface, which allows any operation, is accessible only from the server itself, via the local URL (`http://localhost` or `http://127.0.0.1`).

  To access the public pages from the server as if you were on a client (for check-in and results entry), connect to the public interface (`http://192.168.x.x`).
  The arbitration pages will be inaccessible by default on this interface.

  Finally, you can delegate some arbitration tasks to clients in the [Staff tab]({% link docs/network/staff.en.md %}).

{% enddetails %}

{% details id:standard-rating caption:"Why are players without a rapid or blitz rating ranked on their standard rating?" %}
  The [_FIDE_ Rapide and Blitz Rating Regulations](https://handbook.fide.com/chapter/B02RBRegulations2024) state, in article 7.2.1, that:

  <div class="quote">
    If an unrated player has a standard rating at the beginning of a rapid or blitz tournament, their standard rating is used for rating calculation. Such a player is <b>considered to be rated</b>, and 7.2.2 to 7.2.5 below do not apply.
  </div>

  A player who believes that their opponent is unrated may be surprised when they discover that their game has affected their rating!

  This rule concerns **only** the rating calculation, not the pairings.  However, the [_FIDE_ arbiters manual](https://arbiters.fide.com/wp-content/uploads/Publications/Manual/Arbiters_Manual_2025.pdf) states:

  <div class="quote">
    If no reliable rating is known for a player the arbiters should make an estimation of it as accurately as possible.
  </div>

  Thus, the arbiter has the freedom to assign a valid estimated rating for unrated players.

  It is therefore a sensible choice to use the standard rating for unrated players in rapid and blitz tournaments, since this avoids unpleasant surprises. This is what the default [rating retrieval]({% link docs/running-an-event/creating-a-tournament.en.md %}#ratings) of a rapid or blitz tournament does: the _FIDE_ standard rating follows the _FIDE_ rapid (or blitz) one, so a player without a rapid (or blitz) rating is ranked on their standard rating. Choose another **Rating retrieval** in the tournament settings to rank them otherwise.

  We recommend adding this clarification to your tournament regulations. An example is provided in the [Regulations for the Fide World Rapid & Blitz Championships 2025](https://handbook.fide.com/files/handbook/wrbc_regulations_2025_open.pdf) which specifically mentions this in article 4.2.4.1:

  <div class="quote">
    If a player has no rapid rating, the player's standard rating shall be used for the starting list, pairings (see Article 4.2.5) and tie-break calculation.
  </div>

  This is especially important if you're using a ratings-based tie-break, since the [_FIDE_ Tie-break specifications](https://handbook.fide.com/chapter/TieBreakRegulations082024) state (in section 10):

  <div class="quote">
    These tie-breaks must be dropped from the tournament tie-break list when unrated players are present, unless detailed rules on the handling of unrated players are included in the tournament regulations or established and published by the Chief Arbiter before the start of the tournament.
  </div>

{% enddetails %}

{% details id:moving caption:"How do I move my events to another computer?" %}
  Install _Sharly Chess_ on the other computer (see the [installation guide]({% link docs/getting-started/installation.en.md %})), then for each event:

  1. on the first computer, click <i class="bi-box-arrow-right"></i> **Export** on the line of the event, on the home page, and keep the players and the journal (see [Exporting an event]({% link docs/running-an-event/creating-an-event.en.md %}#exporting-an-event));
  2. copy the `.sce` file to the other computer, with a USB key or by email;
  3. on the other computer, choose **Create an event** › **Import an SCE file**.

  Do not copy the files of the data folder by hand: an exported file holds everything the event needs, whatever the version and the system of the other computer, as long as its _Sharly Chess_ is not older. An event linked to [_Sharly-Chess.com_]({% link docs/events/synchronisation.en.md %}#copying-an-event-to-another-computer) needs to be connected again on the other computer.
{% enddetails %}

{% details id:updating caption:"How do I update Sharly Chess?" %}
  - **Windows** and **macOS**: when a newer version is out, **Updates are available!** appears in the application window: click **Install** (see [Updates]({% link docs/getting-started/installation.en.md %}#updates)). The **About** tab searches for updates on demand.
  - **Linux**: _Sharly Chess_ is updated with your other Flatpak applications, or with `flatpak update --user` (see the [Linux installation guide]({% link docs/getting-started/installation-linux.en.md %}#updates)).

  Your events and settings are copied to the new version, and the data of the previous version is kept.
{% enddetails %}

## Windows issues {#windows-issues}

For the installation itself, including _Microsoft Defender SmartScreen_ and antivirus programs, see the [installation guide]({% link docs/getting-started/installation.en.md %}).

{% details What to do if the web server is blocked by the server firewall? %}

  By default, it is possible that the web server is not allowed through the server's firewall — for example with Microsoft Defender:

  {: .text-center}
  ![_Microsoft Defender Firewall_ permission request](/assets/faq/faq-system-defender-firewall-1.jpg)

  Depending on your firewall, the message may differ, and the method to open necessary ports may vary as well;
  if needed, contact your network administrator to open inbound server traffic (by default, TCP/UDP port 80, shown below).

  {: .text-center}
  ![Example of _Microsoft Defender_ firewall permission for _Sharly Chess_](/assets/faq/faq-system-defender-firewall-2.jpg)
{% enddetails %}

{% details What to do if all candidate ports [`80`, `81`, `8080`, `8081`] are already in use? %}

  _Sharly Chess_'s server uses several predefined ports to respond to client requests (screen display, score entry, etc.).

  If _Sharly Chess_’s server tells you at startup that all ports are in use, you must find the applications already using these ports and stop them before restarting the _Sharly Chess_ server.

  To find which application is using a port, open a command prompt as administrator and run the command `netstat -ab`:

  {: .text-center}
  ![Checking used ports on the server](/assets/faq/faq-system-netstat.jpg)

  (here, port `80` is being used by another web server `httpd.exe`)
{% enddetails %}

<script>
  if (location.hash) {
    document.querySelector(location.hash)?.setAttribute("open", "");
  }
</script>

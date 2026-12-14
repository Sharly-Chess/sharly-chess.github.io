# Screenshots

Scripts that capture the screenshots of the documentation from a running
_Sharly Chess_ instance, in English and French, with the dark admin theme.

Each script works on a fresh copy of an example event:

- `pairings_shots.py` replays a tournament and captures the screenshots of the
  pairings pages (`assets/images/pairings/`);
- `check_in_shots.py` checks players in and captures the screenshots of the
  check-in page (`assets/images/check-in/`);
- `tie_breaks_shots.py` captures the screenshots of the tie-breaks page
  (`assets/images/tie-breaks/`); it also needs an event whose tournament has
  started in FIDE mode, such as one left by `pairings_shots.py`;
- `import_shots.py` imports two sample files and captures the screenshots of
  the players import page (`assets/images/players-import/`);
- `tournament_io_shots.py` exports a tournament under way, imports its TRF
  file and captures the screenshots of the tournament import and export page
  (`assets/images/tournament-io/`); it needs an event left by
  `pairings_shots.py`;
- `journal_shots.py` adds a note to the journal of an event left by
  `pairings_shots.py` and captures the screenshots of the journal page
  (`assets/images/journal/`);
- `custom_upload_shots.py` turns the Custom upload plugin on in an event left by
  `pairings_shots.py`, configures a made-up server and two documents, and
  captures the screenshots of the custom upload page
  (`assets/images/custom-upload/`). The plugin must be installed first;
- `plugins_shots.py` installs the Chess960 plugin, turns it on in an event left
  by `pairings_shots.py`, and captures the window of a new Chess960 screen
  (`assets/images/plugins/`);
- `prizes_shots.py` captures the Prizes tab and its windows from the prizes of
  the demo event, in an event left by `pairings_shots.py`
  (`assets/images/prizes/`). Nothing is saved;
- `team_shots.py` captures the Teams tab, the team form, a round of a team Swiss
  and the Lineups window from the Coupe JCL 35 2027 example event
  (`assets/images/teams/`). Nothing is saved;
- `staff_shots.py` creates a staff account in an event left by
  `pairings_shots.py`, and captures the Staff tab, the account and permission
  windows, and the Profile window opened from the network address of the
  computer (`assets/images/staff/`);
- `events_shots.py` captures the list of the passed events, an event opened
  and the Duplicate window of the demo event (`assets/images/events/`).
  Nothing is saved;
- `tournaments_shots.py` captures the Tournaments tab, the Actions menu of a
  tournament under way and the Random player window, in an event left by
  `pairings_shots.py` (`assets/images/tournaments/`);
- `players_shots.py` captures the Players tab, the menu of a row, the player
  form and the tournament record of a player, in an event left by
  `pairings_shots.py` (`assets/images/players/`). The contact details shown
  are made up; nothing is saved.

## Requirements

- Python with `playwright` (and `playwright install chromium`) and `Pillow`.
- A checkout of the released version being documented (for instance with
  `git worktree add --detach app v5.3.5` in the application repository), with
  its virtual environment.

## Running

1. Start the application on its own data folder, so that your usual data is
   left alone:

   ```
   venv/bin/python src/sharly_chess.py --path /tmp/sc-data --cli \
       --example-events --locale en --federation FRA --theme dark --port 8099
   ```

2. Stop the application, and copy the example event `liffre-2025-norme` to an
   event named `demo` in that data folder. The script duplicates it, with its
   players only, before each run.

   Then replace the people of the data folder with made-up ones, and start the
   application again:

   ```
   python anonymise.py /tmp/sc-data
   ```

   The example events are copies of real tournaments, and the FFE and FIDE
   databases list real players: no real name may appear in the documentation.
   `anonymise.py` gives every player, arbiter and organiser a made-up name,
   FIDE ID, FFE licence and date of birth, and every club a made-up name, the
   same in the events and in the databases; ratings, titles and results are
   kept. Run it once only, on a fresh data folder. The names that the scripts
   look for (such as the absent players of `check_in_shots.py`) are the
   made-up ones.

3. Capture the screenshots, once per language (here for the pairings pages):

   ```
   SC_APP=/path/to/app SC_URL=http://127.0.0.1:8099 python pairings_shots.py en
   SC_APP=/path/to/app SC_URL=http://127.0.0.1:8099 python pairings_shots.py fr
   ```

   `SC_APP` is used to read the French labels of the interface. A run that
   stops can be resumed at a stage with `pairings_shots.py LANG EVENT_UID STAGE`,
   where `STAGE` is `round1`, `finish1`, `round2` or `results2`.

4. Crop, scale and convert the raw shots (in `out/`) to WebP:

   ```
   python export.py out ../../assets/images/pairings
   ```

   Give the names of the shots to export as a third argument, separated by
   commas, when the shots of several pages are in `out/`.

## The application window

The application window is native: its screenshots are taken by hand, in the
light appearance of the system (the window does not use the admin theme), at
1200 points wide.

1. Start the application without `--cli`, on a copy of the data folder and
   another port, once per language (`--locale en`, then `--locale fr`).
2. Open the tab to capture, and select what it should show.
3. Capture the window alone, without its shadow, on macOS:
   `screencapture -x -o -l WINDOW_ID shot.png`, where `WINDOW_ID` is the
   window number given by `CGWindowListCopyWindowInfo`.
4. Scale the shot by 2/3 and save it as WebP, quality 82, as `export.py` does.

`assets/images/plugins/plugins-tab.*.webp` is the Plugins tab, on the FFE
plugin.

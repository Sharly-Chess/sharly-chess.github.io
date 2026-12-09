"""Captures the screenshots of the journal page, from an event whose tournament
has started (one left by pairings_shots.py), so that the journal has entries.
A note is added to it first. See README.md.

Usage: journal_shots.py en|fr STARTED_EVENT_UID"""
import asyncio, os, re, sys
from playwright.async_api import async_playwright

LANG = sys.argv[1]
BASE = os.environ.get('SC_URL', 'http://127.0.0.1:8099')
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'out', LANG)
os.makedirs(OUT, exist_ok=True)
APP = os.environ.get('SC_APP', os.path.join(HERE, 'app'))
PO = os.path.join(APP, 'locale/fr/LC_MESSAGES/messages.po')


def load_po():
    d, msgid = {}, None
    for line in open(PO, encoding='utf-8'):
        if line.startswith('msgid "'):
            msgid = line[7:-2]
        elif line.startswith('msgstr "') and msgid is not None:
            d.setdefault(msgid.replace('\\"', '"'), line[8:-2].replace('\\"', '"'))
            msgid = None
    return d


PO_FR = load_po() if LANG == 'fr' else {}


def L(s):
    return PO_FR.get(s, s) if LANG == 'fr' else s


HIDE = '#messages,#backup-message{display:none!important}'


NOTE = {'en': 'Appeal on board 3: the result is confirmed after hearing both players.', 'fr': "Réclamation à l'échiquier 3 : le résultat est confirmé après avoir entendu les deux joueur·euses."}


async def main():
    started = sys.argv[2]
    async with async_playwright() as p:
        b = await p.chromium.launch(channel='chrome')
        pg = await b.new_page(viewport={'width': 1440, 'height': 900}, device_scale_factor=2, color_scheme='dark')
        pg.set_default_timeout(20000)
        modal = pg.locator('.modal.show')

        async def shot(name, selector='.modal.show .modal-content', clip=None):
            await pg.add_style_tag(content=HIDE)
            await pg.mouse.move(0, 899)
            await pg.wait_for_timeout(700)
            path = os.path.join(OUT, name + '.png')
            if clip:
                await pg.screenshot(path=path, clip=clip)
            else:
                await pg.locator(selector).first.screenshot(path=path)
            print('shot', name)

        async def go(path):
            await pg.goto(BASE + path, wait_until='networkidle')
            await pg.wait_for_timeout(1200)

        await go(f'/?locale={LANG}')
        await go(f'/event/{started}/journal')

        # The notes left by an earlier run go first.
        pg.on('dialog', lambda d: asyncio.ensure_future(d.accept()))
        while await pg.locator('[data-testid=journal-note-delete]').count():
            await pg.locator('[data-testid=journal-note-delete]').first.click()
            await pg.wait_for_timeout(2000)

        # The Add a note window, filled in.
        await pg.get_by_role('button', name=L('Add a note')).click()
        await pg.wait_for_timeout(1500)
        await modal.locator('textarea[name=text]').fill(NOTE[LANG])
        sel = modal.locator('select[name=tournament_id]')
        values = await sel.locator('option').evaluate_all('os => os.map(o => o.value)')
        await sel.select_option(next(v for v in values if v), force=True)
        await sel.dispatch_event('change')
        await pg.wait_for_timeout(500)
        await shot('note-window')
        await modal.get_by_role('button', name=L('Add'), exact=True).click()
        await pg.wait_for_timeout(2500)

        # The journal page, the note on top.
        await go(f'/event/{started}/journal')
        await shot('journal', clip={'x': 0, 'y': 0, 'width': 1440, 'height': 780})

        await b.close()


asyncio.run(main())

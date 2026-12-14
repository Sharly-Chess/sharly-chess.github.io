"""Captures the screenshots of the players page, in an event left by
pairings_shots.py: the Players tab, the menu of a row, the player form and the
tournament record of a player. The contact details of the example players are
replaced by made-up ones on screen; nothing is saved. See README.md.

Usage: players_shots.py en|fr EVENT_UID"""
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




async def main():
    uid = sys.argv[2]
    async with async_playwright() as p:
        b = await p.chromium.launch(channel='chrome')
        pg = await b.new_page(viewport={'width': 1440, 'height': 900}, device_scale_factor=2, color_scheme='dark')
        pg.set_default_timeout(20000)
        modal = pg.locator('.modal.show')

        async def shot(name, selector='.modal.show .modal-content', clip=None):
            await pg.add_style_tag(content=HIDE)
            if not clip:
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
            await pg.wait_for_timeout(1500)

        await go(f'/?locale={LANG}')
        await go(f'/event/{uid}/players')
        await pg.locator('#ratings-check-banner .btn-close').click() if await pg.locator('#ratings-check-banner .btn-close').count() else None
        await pg.wait_for_timeout(500)
        await shot('players-tab', clip={'x': 262, 'y': 0, 'width': 1178, 'height': 560})

        row = pg.locator('#players-table tbody tr[id^="player-"]').first
        await row.locator('button:has(.bi-three-dots)').click()
        await pg.wait_for_timeout(800)
        menu = pg.locator('.dropdown-menu.show').first
        box = await menu.bounding_box()
        await shot('row-menu', clip={'x': box['x'] - 8, 'y': box['y'] - 8, 'width': box['width'] + 16, 'height': box['height'] + 16})
        await pg.keyboard.press('Escape')

        # The player form, with made-up contact details.
        await go(f'/event/{uid}/players')
        row = pg.locator('#players-table tbody tr[id^="player-"]').filter(has_text='DEVAUX Gilles').first
        await row.locator('[data-sc-row-open]').first.click()
        await pg.wait_for_timeout(2000)
        for name, value in (('mail', 'player@my-chess-club.org'), ('phone', '+33 6 12 34 56 78'), ('date_of_birth', '2008-03-14')):
            field = modal.locator(f'[name={name}]')
            if await field.count():
                await field.fill(value)
        await shot('player-window')

        # The tournament record.
        await go(f'/event/{uid}/players')
        row = pg.locator('#players-table tbody tr[id^="player-"]').filter(has_text='DEVAUX Gilles').first
        await row.locator('[hx-get*="/record-modal/"]').last.click()
        await pg.wait_for_timeout(2000)
        await shot('record-window')
        await b.close()


asyncio.run(main())

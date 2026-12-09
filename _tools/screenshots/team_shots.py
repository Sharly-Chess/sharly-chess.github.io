"""Captures the screenshots of the team pages, from the Coupe JCL 35 2027
example event (a team Swiss of three rounds). Nothing is saved. See README.md.

Usage: team_shots.py en|fr [EVENT_UID]"""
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
    uid = sys.argv[2] if len(sys.argv) > 2 else 'coupe_jcl_35_2027'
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
            await pg.wait_for_timeout(1500)

        await go(f'/?locale={LANG}')

        # The teams tab.
        await go(f'/event/{uid}/teams')
        await shot('teams-tab', clip={'x': 262, 'y': 0, 'width': 1178, 'height': 520})

        # The form of a team.
        await pg.locator('button:has(.bi-pencil)').first.click()
        await pg.wait_for_timeout(2000)
        await shot('team-window')

        # The third round, then a line-up and a match.
        await go(f'/event/{uid}/pairings/3/3')
        await shot('team-pairings', clip={'x': 262, 'y': 0, 'width': 1178, 'height': 540})
        await pg.locator('button:has(.bi-list-ol), button:has(.bi-list-ul)').first.click()
        await pg.wait_for_timeout(2000)
        await shot('lineup-window')
        await b.close()


asyncio.run(main())

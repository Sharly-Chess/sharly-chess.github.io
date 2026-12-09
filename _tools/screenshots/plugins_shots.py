"""Captures the screenshot of the plugins pages: the window of a new
Chess960 screen, made in an event (one left by pairings_shots.py). The Chess960
plugin is installed and turned on in the event if it is not yet. See README.md.

Usage: plugins_shots.py en|fr EVENT_UID"""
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
    # The plugin has its own translations, which come first.
    d, msgid = {}, None
    plugin_po = os.path.join(APP, 'src/plugins/chess960/locale/fr/LC_MESSAGES/chess960.po')
    for line in [*open(plugin_po, encoding='utf-8'), *open(PO, encoding='utf-8')]:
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
        pg.on('dialog', lambda d: asyncio.ensure_future(d.accept()))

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

        # Chess960 installed, and turned on in the event.
        await go('/plugins')
        await pg.get_by_text('Chess960', exact=True).first.click()
        await pg.wait_for_timeout(1200)
        install = pg.locator('[data-testid=plugin-install-chess960]')
        if await install.count():
            await install.click()
            await pg.wait_for_timeout(3000)
        await go(f'/event/{uid}/journal')
        await pg.locator('nav').first.get_by_text(L('Configuration')).first.click()
        await pg.wait_for_timeout(2000)
        box = modal.locator('input[name=plugin_chess960]')
        if not await box.is_checked():
            await box.check(force=True)
            await modal.get_by_role('button', name=L('Save'), exact=True).click()
            await pg.wait_for_timeout(3000)

        # The window of a new Chess960 screen, left without creating it.
        await go(f'/event/{uid}/screens')
        await pg.get_by_role('button', name=L('Create a screen')).click()
        await pg.wait_for_timeout(800)
        await pg.locator('.dropdown-menu.show').get_by_text(L('Chess960'), exact=True).click()
        await pg.wait_for_timeout(2000)
        number = modal.locator('[name=chess960_number]')
        await number.fill('518')
        await number.dispatch_event('keyup')
        await pg.wait_for_timeout(2000)
        await shot('chess960-window')
        await b.close()


asyncio.run(main())

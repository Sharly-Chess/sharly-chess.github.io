"""Captures the screenshots of the events page from the example events: the
list of the passed events, an event opened, and the Duplicate window of the demo
event. Nothing is saved. See README.md.

Usage: events_shots.py en|fr"""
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

        # The passed events.
        await go('/passed_events')
        await shot('events-list', clip={'x': 0, 'y': 0, 'width': 1440, 'height': 480})

        # One event opened.
        row = pg.get_by_text('Coupe JCL 35 2027', exact=True).first.locator(
            'xpath=ancestor::*[contains(@class,"collection-list-row")][1]')
        await row.locator('[class*=chevron]').first.click()
        await pg.wait_for_timeout(1500)
        # The example event names a real address: a made-up one is shown.
        await pg.evaluate('''() => document.querySelectorAll('a[href^="mailto:"]').forEach(a => {
            a.textContent = 'contact@my-chess-club.org'; a.href = 'mailto:contact@my-chess-club.org'; })''')
        await shot('event-open', clip={'x': 280, 'y': 84, 'width': 1140, 'height': 330})

        # The Duplicate window of the demo event.
        await go('/passed_events')
        await pg.locator('[hx-get="/passed_events/event-modal/clone/demo"]').first.dispatch_event('click')
        await pg.wait_for_timeout(2000)
        await modal.locator('.modal-title').first.click()
        await pg.wait_for_timeout(500)
        await shot('duplicate-window')

        await b.close()


asyncio.run(main())

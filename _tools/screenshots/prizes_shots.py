"""Captures the screenshots of the prizes page, from the prizes of the demo
event, in an event left by pairings_shots.py (two rounds played, so that the
prizes have winners). Nothing is saved. See README.md.

Usage: prizes_shots.py en|fr EVENT_UID"""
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
            await pg.mouse.move(0, 899)
            await pg.wait_for_timeout(700)
            path = os.path.join(OUT, name + '.png')
            if clip:
                await pg.screenshot(path=path, clip=clip)
            else:
                await pg.locator(selector).first.screenshot(path=path)
            print('shot', name)

        async def tab():
            await pg.goto(f'{BASE}/event/{uid}/prizes', wait_until='networkidle')
            await pg.wait_for_timeout(1200)

        def row(name):
            return pg.get_by_text(name, exact=True).locator(
                'xpath=ancestor::*[contains(@class,"collection-list-row")][1]')

        async def wait():
            await pg.wait_for_timeout(1800)

        async def select(sel, value):
            await sel.select_option(value, force=True)
            await sel.dispatch_event('change')
            await pg.wait_for_timeout(800)

        await pg.goto(f'{BASE}/?locale={LANG}', wait_until='networkidle')

        # The tab, the main category open.
        await tab()
        await row('principal').locator('[class*=chevron]').first.click()
        await wait()
        await shot('prizes-tab', clip={'x': 270, 'y': 0, 'width': 1160, 'height': 700})

        # The players of the main category, with their prizes.
        await row('principal').locator('button:has(.bi-people)').last.click()
        await wait()
        await shot('winners-window')

        # A new category.
        await tab()
        await pg.get_by_role('button', name=L('Create a category')).click()
        await pg.wait_for_timeout(600)
        await pg.locator('.dropdown-menu.show').get_by_text(L('Create a category'), exact=True).click()
        await wait()
        await modal.locator('[name=name]').fill('U12')
        await shot('category-window')

        # The main category, its prizes shared.
        await tab()
        await row('principal').locator('button:has(.bi-pencil)').last.click()
        await wait()
        await modal.locator('[name=share_prizes]').check(force=True)
        await modal.locator('[name=share_prizes]').dispatch_event('change')
        await wait()
        await select(modal.locator('[name=prize_sharing]'), 'HORT_SYSTEM')
        await shot('sharing-window')

        # The criteria of a category, then a new criterion.
        await tab()
        await row('U16 ou moins').locator('.collection-inline-edit-icon').first.click()
        await wait()
        await shot('criteria-window')
        await modal.get_by_role('button', name=L('Add')).first.click()
        await wait()
        await shot('criterion-window')

        # A new prize, a trophy with its value.
        await tab()
        await row('principal').locator('.collection-inline-edit-icon').last.click()
        await wait()
        await modal.get_by_role('button', name=L('Add')).first.click()
        await wait()
        await select(modal.locator('[name=type]'), 'HYBRID')
        await shot('prize-window')

        # The rating categories generator.
        await tab()
        await pg.get_by_role('button', name=L('Create a category')).click()
        await pg.wait_for_timeout(600)
        await pg.locator('.dropdown-menu.show').get_by_text(L('Generate rating categories')).click()
        await wait()
        await shot('generate-rating-window')

        # The prize brackets.
        await tab()
        await pg.get_by_role('button', name=L('Manage the prize brackets')).click()
        await wait()
        await shot('brackets-window')
        await b.close()


asyncio.run(main())

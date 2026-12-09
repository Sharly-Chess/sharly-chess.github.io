"""Captures the screenshots of the staff page, in an event left by
pairings_shots.py: a staff account is created there (once), with an
Arbitration permission, and the Profile window is opened from the network
address of the computer, as another device would. See README.md.

Usage: staff_shots.py en|fr EVENT_UID LAN_URL (such as http://192.168.1.25:8099)"""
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
    uid, lan = sys.argv[2], sys.argv[3]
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

        async def go(path, base=BASE):
            await pg.goto(base + path, wait_until='networkidle')
            await pg.wait_for_timeout(1500)

        await go(f'/?locale={LANG}')
        await go(f'/event/{uid}/accounts')
        if not await pg.get_by_text('DUPONT', exact=False).count():
            await pg.get_by_role('button', name=L('Create an account')).click()
            await pg.wait_for_timeout(2000)
            await modal.locator('[name=last_name]').fill('DUPONT')
            await modal.locator('[name=first_name]').fill('Claire')
            await modal.locator('[name=password]').fill('echecs2026')
            await shot('account-window')
            await modal.locator('button[type=submit]').first.click()
            await pg.wait_for_timeout(2500)
            await go(f'/event/{uid}/accounts')
            row = pg.get_by_text('DUPONT', exact=False).first.locator('xpath=ancestor::*[contains(@class,"collection-list-row")][1]')
            await row.locator('button:has(.bi-shield-check)').first.click()
            await pg.wait_for_timeout(2000)
            await modal.get_by_role('button', name=L('Add')).first.click()
            await pg.wait_for_timeout(2000)
            sel = modal.locator('select[name=access_level]')
            values = await sel.locator('option').evaluate_all('os => os.map(o => o.value + "=" + o.textContent.trim())')
            print(values)
            await sel.select_option(next(v.split('=')[0] for v in values if v.split('=')[0] in ('ARBITRATION', 'DEPUTY_CHIEF_ARBITRATION')), force=True)
            await sel.dispatch_event('change')
            await pg.wait_for_timeout(800)
            await shot('permission-window')
            await modal.locator('button[type=submit]').first.click()
            await pg.wait_for_timeout(2500)

        await go(f'/event/{uid}/accounts')
        await shot('staff-tab', clip={'x': 262, 'y': 0, 'width': 1178, 'height': 330})

        # The Profile window, from another device of the network.
        await go(f'/?locale={LANG}', lan)
        await go(f'/event/{uid}', lan)
        await pg.get_by_text(L('Sign in'), exact=True).first.click()
        await pg.wait_for_timeout(2000)
        await shot('profile-window')
        await b.close()


asyncio.run(main())

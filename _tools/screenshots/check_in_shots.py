"""Captures the screenshots of the check-in page on a fresh copy of the demo
event. See README.md.

Usage: check_in_shots.py en|fr [UID screen]"""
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
# The players of tournament A left absent, given a bye, or checked in.
ABSENT = ['AUVRAY Honorine', 'BAILET Pierre', 'BALAJI Aaravamudhan']
BYE = 'BAILLET Antoine'


async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(channel='chrome')
        pg = await b.new_page(viewport={'width': 1440, 'height': 900}, device_scale_factor=2, color_scheme='dark')
        pg.set_default_timeout(20000)
        modal = pg.locator('.modal.show')

        async def shot(name, selector=None):
            await pg.add_style_tag(content=HIDE)
            await pg.mouse.move(0, 899)
            await pg.wait_for_timeout(700)
            path = os.path.join(OUT, name + '.png')
            if selector:
                await pg.locator(selector).first.screenshot(path=path)
            else:
                await pg.screenshot(path=path)
            print('shot', name)

        async def go(path):
            await pg.goto(BASE + path, wait_until='networkidle')
            await pg.wait_for_timeout(1200)

        async def modal_click(label):
            await modal.get_by_role('button', name=L(label), exact=True).last.click()
            await pg.wait_for_timeout(2500)

        await go(f'/?locale={LANG}')
        # Usage: check_in_shots.py LANG EVENT_UID screen, to only take the
        # screenshots of the check-in screen.
        uid = sys.argv[2] if len(sys.argv) > 2 else None
        if not uid:
            # A fresh copy of the demo event, with its players only.
            await go('/passed_events')
            await pg.locator('[hx-get="/passed_events/event-modal/clone/demo"]').first.dispatch_event('click')
            await pg.wait_for_timeout(2000)
            await modal.locator('input[name=clone_players]').check(force=True)
            await modal.locator('input[name=clone_pairings]').uncheck(force=True)
            await modal.locator('input[name=clone_start_date]').fill('2026-12-09')
            await modal.locator('input[name=name]').fill('Open de Liffré 2026')
            await modal_click('Duplicate')
            uid = re.search(r'/event/([^/]+)/', pg.url).group(1)
            print('event', uid)

            async def check_in_window():
                await go(f'/event/{uid}/players')
                await pg.get_by_role('button', name=L('Check-in'), exact=True).first.click()
                await pg.wait_for_timeout(1500)

            # Everyone in tournament A absent, then all but a few checked in.
            await check_in_window()
            await modal.locator('tbody tr').first.locator('button, a').last.click()
            await pg.wait_for_timeout(1500)
            await shot('reset-check-in', '.modal.show .modal-content')
            await modal.locator('input[value=absent]').check(force=True)
            await modal_click('Reset')
            await go(f'/event/{uid}/players')
            while True:
                rows = pg.locator('tr:has([data-testid=check-in-cell].bi-x-circle-fill)')
                names = await rows.locator('.player-link').all_inner_texts()
                todo = [i for i, n in enumerate(names) if not any(a in n for a in ABSENT)]
                if not todo:
                    break
                await rows.nth(todo[0]).locator('[data-testid=check-in-cell]').click()
                await pg.wait_for_timeout(700)
            await pg.wait_for_timeout(2000)

            # A half-point bye, given on the Pairings tab.
            await go(f'/event/{uid}/pairings/1/1')
            await pg.locator('tr', has_text=BYE).first.locator('td').last.click()
            await pg.wait_for_timeout(1500)
            await modal_click('Half-Point Bye')

            await go(f'/event/{uid}/players')
            # Dismiss the reminder about the rating lists, above the table.
            await pg.locator('#ratings-check-banner .btn-close').click()
            await pg.wait_for_timeout(1000)
            await pg.evaluate('document.querySelectorAll("*").forEach(e => e.scrollTop = 0)')
            await shot('players-check-in')

            await check_in_window()
            await shot('check-in-window', '.modal.show .modal-content')

        # A check-in screen for tournament A.
        await go(f'/event/{uid}/screens')
        await pg.get_by_role('button', name=L('Create a screen')).click()
        await pg.wait_for_timeout(800)
        await pg.locator('.dropdown-menu.show').get_by_text(L('Check-in'), exact=True).first.click()
        await pg.wait_for_timeout(2000)
        for _ in range(2):
            await modal.locator('[name=columns]').locator('xpath=following::button[1]').click()
        await modal_click('Create')
        hrefs = await pg.locator('a[href*="/view/screen/"][href*="check-in"]').evaluate_all('e => e.map(x => x.href)')
        await pg.goto(hrefs[-1], wait_until='networkidle')
        await pg.wait_for_timeout(2000)
        await shot('check-in-screen')
        await pg.get_by_text(ABSENT[0]).first.click()
        await pg.wait_for_timeout(1500)
        await shot('check-in-screen-window', '.modal.show .modal-content')
        await b.close()


asyncio.run(main())

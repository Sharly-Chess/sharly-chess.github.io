"""Captures the screenshots of the tie-breaks page on a fresh copy of the demo
event, and on an event whose tournament has started in FIDE mode (one left by
pairings_shots.py). See README.md.

Usage: tie_breaks_shots.py en|fr STARTED_EVENT_UID"""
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

        async def shot(name, selector='.modal.show .modal-content'):
            await pg.add_style_tag(content=HIDE)
            await pg.mouse.move(0, 899)
            await pg.wait_for_timeout(700)
            await pg.locator(selector).first.screenshot(path=os.path.join(OUT, name + '.png'))
            print('shot', name)

        async def go(path):
            await pg.goto(BASE + path, wait_until='networkidle')
            await pg.wait_for_timeout(1200)

        async def modal_click(label):
            await modal.get_by_role('button', name=L(label), exact=True).last.click()
            await pg.wait_for_timeout(2000)

        async def choose(select, label):
            """Selects the option of *select* whose text starts with *label*."""
            value = await modal.locator(select).evaluate(
                '(s, l) => [...s.options].find(o => o.textContent.trim().startsWith(l)).value', label)
            await modal.locator(select).select_option(value, force=True)
            await modal.locator(select).dispatch_event('change')
            await pg.wait_for_timeout(1500)

        async def open_tie_breaks(uid):
            await go(f'/event/{uid}/tournaments')
            await pg.locator('[hx-get*="tie-breaks-modal"]').first.click()
            await pg.wait_for_timeout(2000)

        await go(f'/?locale={LANG}')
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

        # The recommended set, applied from the quick-apply list.
        await open_tie_breaks(uid)
        await choose('select[name=tie_break_set]', L('Sharly Chess recommendation'))
        await modal_click('Apply')
        await modal.locator('[data-bs-toggle=collapse]').last.click()
        await pg.wait_for_timeout(800)
        await shot('tie-breaks-window')

        # Editing the cut Buchholz.
        await modal.locator('.tie-break-row').filter(has_text='BH/C1').first.locator('[hx-get*="edit"], button:has(.bi-pencil)').first.click()
        await pg.wait_for_timeout(2000)
        await shot('tie-break-form')
        await modal_click('Back')

        # A rating-based tie-break.
        await modal.get_by_role('button', name=L('Add tie-break')).first.click()
        await pg.wait_for_timeout(2000)
        await choose('select[name=type]', 'ARO')
        await shot('rating-tie-break')

        # The lock, once the tournament has started in FIDE mode.
        await open_tie_breaks(sys.argv[2])
        await modal.get_by_role('button', name=L('Change the tie-breaks…')).click()
        await pg.wait_for_timeout(1500)
        await shot('tie-breaks-locked')
        await b.close()


asyncio.run(main())

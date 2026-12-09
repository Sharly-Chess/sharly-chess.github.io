"""Captures the screenshots of the tournament import and export page. The
exports are taken from an event whose tournament has started (one left by
pairings_shots.py), and its TRF file is imported into a copy of the demo event
without its players. See README.md.

Usage: tournament_io_shots.py en|fr STARTED_EVENT_UID"""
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
    started = sys.argv[2]
    trf = os.path.join(OUT, 'tournament.trf')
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
            await pg.wait_for_timeout(1200)

        async def modal_click(label):
            await modal.get_by_role('button', name=L(label), exact=True).last.click()
            await pg.wait_for_timeout(2500)

        async def export_menu():
            await go(f'/event/{started}/tournaments')
            await pg.get_by_role('button', name=L('Actions')).nth(1).click()
            await pg.wait_for_timeout(800)
            await pg.locator('.dropdown-menu.show').get_by_text(L('Export')).first.hover()
            await pg.wait_for_timeout(800)

        async def data_loss_window():
            await export_menu()
            await pg.locator('.dropdown-menu.show .dropdown-menu.show, .dropdown-menu.show').get_by_text('TRF26').first.click()
            await pg.wait_for_timeout(2000)

        await go(f'/?locale={LANG}')

        # The Export menu of a tournament under way.
        await export_menu()
        menus = await pg.locator('.dropdown-menu.show, .dropdown-menu.show .dropdown-menu').all()
        boxes = [b for b in [await m.bounding_box() for m in menus if await m.is_visible()] if b]
        x0, y0 = min(b['x'] for b in boxes) - 8, min(b['y'] for b in boxes) - 8
        x1 = max(b['x'] + b['width'] for b in boxes) + 8
        y1 = max(b['y'] + b['height'] for b in boxes) + 8
        await shot('export-menu', clip={'x': x0, 'y': y0, 'width': x1 - x0, 'height': y1 - y0})

        # The warning before a TRF export, and the TRF file itself.
        await data_loss_window()
        await shot('data-loss-window')
        async with pg.expect_download() as download:
            await modal.locator('button, a').filter(has_text='TRF26').last.click()
        await (await download.value).save_as(trf)

        # The event export window, opened from the same warning.
        await data_loss_window()
        await modal.locator('button, a').filter(has_text='SCE').first.click()
        await pg.wait_for_timeout(2000)
        await shot('event-export-window')

        # A copy of the demo event, without its players, to import the TRF file.
        await go('/passed_events')
        await pg.locator('[hx-get="/passed_events/event-modal/clone/demo"]').first.dispatch_event('click')
        await pg.wait_for_timeout(2000)
        await modal.locator('input[name=clone_players]').uncheck(force=True)
        await modal.locator('input[name=clone_start_date]').fill('2026-12-09')
        await modal.locator('input[name=name]').fill('Open de Liffré 2026')
        await modal_click('Duplicate')
        uid = re.search(r'/event/([^/]+)/', pg.url).group(1)
        print('event', uid)

        await go(f'/event/{uid}/tournaments')
        await pg.get_by_role('button', name=L('Import a tournament')).click()
        await pg.wait_for_timeout(800)
        await pg.locator('.dropdown-menu.show').get_by_text(L('TRF file')).first.click()
        await pg.wait_for_timeout(2000)
        await modal.locator('#file').set_input_files(trf)
        await pg.wait_for_timeout(3000)
        await shot('trf-import-window')
        await modal_click('Import')
        await pg.wait_for_timeout(2000)
        if await modal.count():
            await shot('imported-pairings')
        await b.close()


asyncio.run(main())

"""Captures the screenshots of the players import page on a copy of the demo
event without its players. See README.md.

Usage: import_shots.py en|fr"""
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

# A file of new players, with an unknown column, a wrong federation, a date in
# the wrong format and a row given twice.
PLAIN = '''last_name,first_name,date_of_birth,gender,federation,club,standard_f,mail,notes
MARTEL,Camille,2009-03-14,W,FRA,Echiquier de Liffre,1480,camille.martel@example.org,
DUVAL,Hugo,1987-11-02,M,FRA,Echiquier de Liffre,1735,,arrives Saturday
LEROUX,Ines,2012-06-21,W,FRA,Rennes Paul Bert,,,
NGUYEN,Thomas,1995-09-09,M,XYZ,Cesson Sevigne,1650,,
BERTRAND,Lucie,08/01/1975,W,FRA,Vitre,1590,,
DUVAL,Hugo,1987-11-02,M,FRA,Echiquier de Liffre,1735,,
'''
# A file of FIDE identifiers, with a name that differs from the database and
# an identifier that is not in it.
BY_ID = '''fide_id,last_name,mail
653059891,ADAM,
80473296,ALBESSARD,
653008944,ALBESARD,
672980,ALIAGA PEREZ,
23731311,ALIDIS,myron@example.org
652043681,ANDRE,
999999990,DUPONT,
'''


async def main():
    for name, content in (('plain', PLAIN), ('by-id', BY_ID)):
        with open(os.path.join(OUT, f'{name}.csv'), 'w', encoding='utf-8') as f:
            f.write(content)
    async with async_playwright() as p:
        b = await p.chromium.launch(channel='chrome')
        pg = await b.new_page(viewport={'width': 1440, 'height': 900}, device_scale_factor=2, color_scheme='dark')
        pg.set_default_timeout(20000)
        modal = pg.locator('.modal.show')

        async def shot(name, selector='.modal.show .modal-content'):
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
        # A copy of the demo event, without its players.
        await go('/passed_events')
        await pg.locator('[hx-get="/passed_events/event-modal/clone/demo"]').first.dispatch_event('click')
        await pg.wait_for_timeout(2000)
        await modal.locator('input[name=clone_players]').uncheck(force=True)
        await modal.locator('input[name=clone_start_date]').fill('2026-12-09')
        await modal.locator('input[name=name]').fill('Open de Liffré 2026')
        await modal_click('Duplicate')
        uid = re.search(r'/event/([^/]+)/', pg.url).group(1)
        print('event', uid)

        async def open_import(file, by_id):
            await go(f'/event/{uid}/players')
            await pg.get_by_role('button', name=L('Import'), exact=True).first.click()
            await pg.wait_for_timeout(2000)
            tournament = modal.locator('select[name=tournament_id], select[name*=tournament]')
            if await tournament.count():
                await tournament.first.select_option(label='A', force=True)
                await tournament.first.dispatch_event('change')
                await pg.wait_for_timeout(1000)
            switch = modal.locator('input[type=checkbox]').first
            if by_id != await switch.is_checked():
                await switch.click(force=True)
                await pg.wait_for_timeout(1500)
            if by_id:
                source = modal.locator('select').filter(has=pg.locator('option', has_text=L('FIDE database'))).first
                value = await source.evaluate(
                    '(s, l) => [...s.options].find(o => o.textContent.trim() === l).value', L('FIDE database'))
                await source.select_option(value, force=True)
                await source.dispatch_event('change')
                await pg.wait_for_timeout(1500)
            await modal.locator('input[type=file]').set_input_files(os.path.join(OUT, file))
            await pg.wait_for_timeout(800)

        # A file of players taken as it is.
        await open_import('plain.csv', False)
        await shot('import-window')
        await modal_click('Import')
        await shot('import-preview')
        await modal_click('Import')

        # A file of FIDE identifiers.
        await open_import('by-id.csv', True)
        await shot('import-window-by-id')
        await modal_click('Import')
        await shot('import-preview-by-id')
        await modal_click('Import')

        # The Update menu, to check the players against a data source.
        await go(f'/event/{uid}/players')
        await pg.get_by_role('button', name=L('Update')).first.click()
        await pg.wait_for_timeout(800)
        await shot('update-menu', '.dropdown-menu.show')
        await b.close()


asyncio.run(main())

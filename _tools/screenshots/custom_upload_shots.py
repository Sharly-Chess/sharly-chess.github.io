"""Captures the screenshots of the custom upload page. The Custom upload plugin
must be installed; it is turned on in the event (one left by pairings_shots.py),
a made-up server is configured and two documents are added to the upload list.
Nothing is uploaded. See README.md.

Usage: custom_upload_shots.py en|fr EVENT_UID"""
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
    plugin_po = os.path.join(APP, 'src/plugins/custom_upload/locale/fr/LC_MESSAGES/custom_upload.po')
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

        async def select(sel, value=None, text=None):
            if text is not None:
                value = await sel.locator('option').filter(has_text=text).first.get_attribute('value')
            await sel.select_option(value, force=True)
            await sel.dispatch_event('change')
            await pg.wait_for_timeout(600)

        async def open_upload_window():
            await go(f'/event/{uid}/journal')
            if not await pg.locator('#nav-custom_upload-tab').is_visible():
                await pg.locator('nav, #sidebar').first.get_by_text(L('Data transfer')).first.click()
                await pg.wait_for_timeout(800)
            await pg.locator('#nav-custom_upload-tab').click()
            await pg.wait_for_timeout(2000)

        await go(f'/?locale={LANG}')

        # The plugin turned on in the event.
        await go(f'/event/{uid}/journal')
        await pg.locator('nav, #sidebar').first.get_by_text(L('Configuration')).first.click()
        await pg.wait_for_timeout(2000)
        box = modal.locator('input[name=plugin_custom_upload]')
        if not await box.is_checked():
            await box.check(force=True)
            await modal.get_by_role('button', name=L('Save'), exact=True).click()
            await pg.wait_for_timeout(3000)

        # The Data transfer menu.
        await go(f'/event/{uid}/journal')
        await pg.locator('nav, #sidebar').first.get_by_text(L('Data transfer')).first.click()
        await pg.wait_for_timeout(1000)

        # The connection.
        await open_upload_window()
        await modal.locator('button, a').filter(has=pg.locator('.bi-pencil')).first.click()
        await pg.wait_for_timeout(2000)
        await modal.locator('[name=ftp_host]').fill('ftp.my-chess-club.org')
        await select(modal.locator('[name=transfer_protocol]'), text='SFTP')
        await modal.locator('[name=ftp_username]').fill('club')
        await modal.locator('[name=ftp_password]').fill('my-password')
        await modal.locator('[name=default_server_path]').fill('/www/open-2026')
        await modal.locator('[name=default_server_path]').dispatch_event('keyup')
        await pg.wait_for_timeout(1500)
        await shot('connection-window')
        await modal.get_by_role('button', name=L('Save'), exact=True).click()
        await pg.wait_for_timeout(2500)

        # Two documents, once those of an earlier run are removed.
        await open_upload_window()
        pg.on('dialog', lambda d: asyncio.ensure_future(d.accept()))
        remove = modal.locator('button, a').filter(has=pg.locator('.bi-trash, .bi-x-lg, .bi-dash-circle'))
        while await remove.count():
            await remove.first.click()
            await pg.wait_for_timeout(2000)
        for name in ('Pairings by round', 'Individual ranking'):
            await modal.get_by_role('button', name=L('Add document')).click()
            await pg.wait_for_timeout(2000)
            await select(modal.locator('[name=document]'), text=L(name))
            if name == 'Pairings by round':
                await shot('document-window')
            await modal.get_by_role('button', name=L('Add to list')).click()
            await pg.wait_for_timeout(2500)
        await shot('upload-window')
        await b.close()


asyncio.run(main())

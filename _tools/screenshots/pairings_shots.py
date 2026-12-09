"""Replays the pairings scenario on a fresh copy of the demo event and captures
every screenshot of the pairings pages. See README.md.

Usage: pairings_shots.py en|fr [UID STAGE]"""
import asyncio, os, random, re, sys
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


# Numbered callouts for the overview of the pairings tab.
CALLOUTS = r'''() => {
  const groups = document.querySelectorAll('.round-controls-group');
  const tables = [...document.querySelectorAll('table')];
  const targets = [
    document.querySelector('#search-player'),
    groups[0], groups[1],
    document.querySelector('[hx-get*="all-modal"]'),
    document.querySelector('#pairings-table').closest('.d-flex, .row, div').parentElement.querySelector('button'),
    document.querySelectorAll('.sc-segmented')[0],
    document.querySelector('#overwrite-mode').parentElement,
    tables.find(t => t.id !== 'pairings-table'),
    document.querySelector('#pairings-table thead th:nth-child(2)'),
    document.querySelector('tr.pairing-row button, tr.pairing-row .btn'),
  ];
  targets.forEach((el, i) => {
    if (!el) return;
    const r = el.getBoundingClientRect();
    const b = document.createElement('div');
    b.textContent = i + 1;
    b.style.cssText = 'position:absolute;z-index:99999;width:24px;height:24px;border-radius:50%;'
      + 'background:#e5dbc6;color:#111215;font:700 13px/24px Inter,sans-serif;text-align:center;'
      + 'box-shadow:0 0 0 2px #111215;left:' + (r.left + window.scrollX - (i === 3 ? 30 : 10)) + 'px;top:'
      + (r.top + window.scrollY - 10) + 'px';
    document.body.appendChild(b);
  });
}'''

HIDE = '#messages,#backup-message{display:none!important}'


async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(channel='chrome')
        pg = await b.new_page(viewport={'width': 1440, 'height': 900}, device_scale_factor=2, color_scheme='dark')
        pg.set_default_timeout(20000)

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

        modal = pg.locator('.modal.show')

        async def modal_click(label):
            await modal.get_by_role('button', name=L(label), exact=True).last.click()
            await pg.wait_for_timeout(2500)

        async def expand_rare():
            t = modal.locator('[data-bs-toggle=collapse]').first
            if await t.get_attribute('aria-expanded') != 'true':
                await t.click()
                await pg.wait_for_timeout(800)

        async def btn(label):
            await pg.get_by_role('button', name=L(label), exact=True).first.click()
            await pg.wait_for_timeout(2000)

        # Usage: pairings_shots.py LANG [EVENT_UID STAGE] to resume a run at a stage.
        uid = sys.argv[2] if len(sys.argv) > 2 else None
        stage = sys.argv[3] if len(sys.argv) > 3 else 'round1'
        STAGES = ['round1', 'finish1', 'round2', 'results2']
        run = lambda st: STAGES.index(st) >= STAGES.index(stage)
        await go(f'/?locale={LANG}')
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
        R = lambda r: f'/event/{uid}/pairings/1/{r}'

        if run('round1'):
            # Round 1, before pairing.
            await go(R(1))
            await shot('round-to-pair')
            for i, name in enumerate(['BUSNEL Laurent', 'CASTILLA Thomas', 'BONNET Oscar']):
                await pg.locator('tr', has_text=name).first.locator('td').last.click()
                await pg.wait_for_timeout(1500)
                if i == 0:
                    await shot('unpaired-player', '.modal.show .modal-content')
                await modal.locator('button').first.click()  # Mark as "Absent"
                await pg.wait_for_timeout(1500)
            await pg.locator('.dropdown-toggle-split').first.click()
            await pg.wait_for_timeout(600)
            await shot('pair-menu')
            await pg.keyboard.press('Escape')
            await btn('Pair')
            await shot('ratings-reminder', '.modal.show .modal-content')
            await modal_click('Continue')
            await shot('absents', '.modal.show .modal-content')
            await modal_click('Validate')
            await shot('pairing-settings', '.modal.show .modal-content')
            await modal_click('Pair')
            await pg.wait_for_timeout(3000)
            await go(R(1))
            await shot('unpublished')

            # Publish, then most results from the keyboard.
            await btn('Publish')
            await pg.locator('tr.pairing-row').first.locator('td').first.click()
            random.seed(3)
            for _ in range(32):
                await pg.keyboard.press(random.choice('1111222333'))
                await pg.wait_for_timeout(350)
            await pg.wait_for_timeout(1500)
            await go(R(1))
            await pg.evaluate(CALLOUTS)
            await shot('pairings-tab')

            # The board window, with its rare results.
            await pg.locator('tr.pairing-row').nth(32).locator('button, .btn').first.click()
            await pg.wait_for_timeout(1800)
            await expand_rare()
            await shot('board-window', '.modal.show .modal-content')
            await pg.keyboard.press('Escape')
            await pg.wait_for_timeout(800)

            await pg.get_by_text(L('In play'), exact=True).first.click()
            await pg.wait_for_timeout(2000)
            await shot('in-play')
            await go(R(1))
            await btn('Info')
            await shot('pairing-info', '.modal.show .modal-content')
            await pg.keyboard.press('Escape')
            await pg.wait_for_timeout(800)

            # A late arrival paired against the player waiting with the bye.
            await pg.locator('tr', has_text='BUSNEL Laurent').first.locator('td').last.click()
            await pg.wait_for_timeout(1800)
            await shot('late-arrival', '.modal.show .modal-content')
            await modal.locator('button', has_text=re.compile(re.escape(L('Pair as BLACK')))).first.click()
            await pg.wait_for_timeout(2000)
            await shot('manual-pairing-warning', '.modal.show .modal-content')
            await modal_click('Proceed')
            await go(R(1))
            await shot('manual-pairing')
            await btn('Validate the pairings')
            await pg.wait_for_timeout(2000)
            await shot('validate-pairings', '.modal.show .modal-content')
            await modal_click('Continue')
            await modal_click('Validate anyway')

        if run('finish1'):
            # Finish round 1, the last game adjourned.
            await go(R(1))
            await pg.get_by_text(L('In play'), exact=True).first.click()
            await pg.wait_for_timeout(2000)
            rows = pg.locator('tr.pairing-row')
            n = await rows.count()
            await rows.first.locator('td').first.click()
            for k in '1231231'[: n - 1]:
                await pg.keyboard.press(k)
                await pg.wait_for_timeout(500)
            await pg.wait_for_timeout(1500)
            await go(R(1))
            await pg.get_by_text(L('In play'), exact=True).first.click()
            await pg.wait_for_timeout(2000)
            await pg.locator('tr.pairing-row').first.locator('button, .btn').first.click()
            await pg.wait_for_timeout(1800)
            await expand_rare()
            await modal_click('Adjourned')

        if run('round2'):
            # Round 2: pair and publish, pairing the absent players.
            await go(R(2))
            await pg.locator('.dropdown-toggle-split').first.click()
            await pg.wait_for_timeout(600)
            await pg.get_by_role('button', name=L('Pair and publish'), exact=True).first.click()
            await pg.wait_for_timeout(2500)
            for _ in range(6):
                if not await modal.count():
                    break
                labels = [(await x.inner_text()).strip() for x in await modal.locator('button').all()]
                if L('Validate and pair') in labels:
                    await modal.locator('.btn-group, [role=group]').first.locator('label, button').last.click(force=True)
                    await pg.wait_for_timeout(600)
                    await modal_click('Validate and pair')
                elif L('OK') in labels:
                    await shot('adjourned-info', '.modal.show .modal-content')
                    await modal_click('OK')
                else:
                    for lab in ['Continue', 'Validate', 'Pair and publish', 'Pair']:
                        if L(lab) in labels:
                            await modal_click(lab)
                            break
                    else:
                        break
                await pg.wait_for_timeout(3000)

        if run('results2'):
            # Round 2 results, then a mismatch in Verify mode.
            await go(R(2))
            await shot('unpair-button')
            fresh = await pg.get_by_role('button', name=L('Unpair'), exact=True).count() > 0
            if fresh:
                await btn('Unpair')
                await shot('unpair-warning', '.modal.show .modal-content')
                await modal_click('Cancel')
                await go(R(2))
            await pg.wait_for_timeout(800)
            random.seed(7)
            res = [random.choice('1111222333') for _ in range(40)]
            if fresh:
              await pg.locator('tr.pairing-row').first.locator('td').first.click()
            for k in (res if fresh else []):
                await pg.keyboard.press(k)
                await pg.wait_for_timeout(300)
            await pg.wait_for_timeout(1500)
            await go(R(2))
            await pg.locator('#highlight-mode').click()
            await pg.wait_for_timeout(600)
            await pg.locator('tr.pairing-row').first.locator('td').first.click()
            wrong = list(res)
            wrong[5] = '3' if res[5] != '3' else '1'
            for k in wrong[:7]:
                await pg.keyboard.press(k)
                await pg.wait_for_timeout(400)
            await pg.wait_for_timeout(1200)
            await shot('verify-mismatch')

            # The player's record, the ranking and the All tournaments window.
            await go(R(2))
            await pg.locator('tr.pairing-row').nth(5).locator('.player-link').first.click()
            await pg.wait_for_timeout(2000)
            await shot('player-record', '.modal.show .modal-content')
            await pg.keyboard.press('Escape')
            await go('/event/demo/pairings/1/10')  # only a finished tournament has one
            await shot('ranking')
            await go(R(2))
            await pg.locator('[hx-get*="/pairings/all-modal/"]').first.click()
            await pg.wait_for_timeout(2500)
            await shot('all-tournaments', '.modal.show .modal-content')
        await b.close()


asyncio.run(main())

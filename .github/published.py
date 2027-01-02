"""Check the hosted copies after a main-branch release has propagated."""
from time import monotonic, sleep
from playwright.sync_api import Error

SITE = 'https://justin-daniels-g.github.io/Justin-Daniels-G/'


def verify(browser, docs, revision):
    page = browser.new_page(viewport={'width': 390, 'height': 900})
    errors = []
    page.on('pageerror', lambda exc: errors.append(str(exc)))
    deadline = monotonic() + 160
    pending = {path.name: path for path in docs.glob('*.html')}
    pending.update({f'art/{path.name}': path for path in (docs / 'art').glob('share-*.png')})
    attempt = 0
    while pending and monotonic() < deadline:
        attempt += 1
        for name, path in list(pending.items()):
            try:
                url = SITE + name + f'?v={revision[:12]}-{attempt}'
                if name.startswith('art/'):
                    preview = page.request.get(url, timeout=12000)
                    if preview.status == 200 and preview.body() == path.read_bytes():
                        print('Hosted copy verified', name)
                        del pending[name]
                    continue
                response = page.goto(url,
                                     wait_until='domcontentloaded', timeout=12000)
                if response.status != 200 or response.body() != path.read_bytes():
                    continue
            except Error as exc:
                print(name, str(exc)[:100])
                continue
            page.locator('h1').first.wait_for(state='attached')
            if name == 'headwaters.html':
                page.locator('.tabs a[href="#results"]').click()
                assert '711' in page.locator('#results19').inner_text()
                assert page.locator('.maeRow').count() == 7
                assert '40.22' in page.inner_text('#morningResults')
                assert page.locator('.yr').count() == 10
                page.locator('.tabs a[href="#monitor"]').click()
                assert 'eight alternatives' in page.locator('#trial19').inner_text().lower()
                assert 'primary forecast' in page.locator('#watch18').inner_text().lower()
            if name == 'fulfillment.html':
                page.locator('#cutoff').select_option(index=4)
                assert '2,386' in page.locator('#buckets').inner_text()
                assert page.inner_text('#saved') == '3,725'
                page.select_option('#policy','flex')
                assert page.inner_text('#saved') == '4,018'
            if name == 'relay.html':
                assert '2 of 12' in page.locator('#releaseDecision').inner_text()
            if name == 'mobility.html':
                page.locator('#Morning').click()
                assert '174.8' in page.locator('#monthNote').inner_text()
                assert '508.1' in page.locator('#monthNote').inner_text()
            if name == 'broadband.html':
                page.locator('#est').click()
                page.locator('#variation').select_option('200')
                assert 'ranges from 1 to 3' in page.locator('#envelope').inner_text()
            if name == 'gridshift.html':
                page.locator('[data-view=benchmarks]').click()
                assert '$31.14' in page.locator('#matched').inner_text()
            print('Hosted copy verified', name)
            del pending[name]
        if pending:
            print('Waiting for Pages', sorted(pending))
            sleep(10)
    page.close()
    assert not pending, f'Hosted files differ or unavailable: {sorted(pending)}'
    assert not errors, errors

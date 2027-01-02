"""Smoke-test the published documents in an installed Chromium browser."""
from pathlib import Path
import json
import shutil
from playwright.sync_api import sync_playwright

DOCS = Path(__file__).resolve().parents[1] / 'docs'


def run():
    demos = json.loads(Path(__file__).with_name('demos.json').read_text(encoding='utf-8'))
    featured = [name for name, item in demos.items() if not item.get('legacy')]
    with sync_playwright() as runner:
        executable = shutil.which('google-chrome') or shutil.which('chromium')
        browser = runner.chromium.launch(executable_path=executable, headless=True)
        for width in (390, 1366):
            page = browser.new_page(viewport={'width':width, 'height':900})
            errors = []
            page.on('pageerror', lambda exc: errors.append(str(exc)))
            for filename in ['index', *(Path(name).stem for name in demos)]:
                page.goto((DOCS / (filename + '.html')).as_uri())
                page.locator('h1').wait_for()
                if filename == 'index':
                    links = [a.get_attribute('href') for a in page.locator('a.button').all()]
                    assert sorted(links) == sorted(featured), links
                    assert page.locator('article .preview img').count() == len(featured)
                    assert page.evaluate("Array.from(document.images).every(i => i.complete && i.naturalWidth > 0)")
                    assert page.locator('a.button:visible').count() == len(featured)
                    assert links[:3] == ['controls.html','fulfillment.html','headwaters.html']
                    assert page.locator('a[href^="mailto:"]').first.is_visible()
                    assert page.locator('.role').is_visible()
                    assert page.locator('.actions a[href="#projects"]').is_visible()
                    assert page.inner_text('#when') == 'June 6, 2024'
                    assert page.locator('#date').input_value() == '6'
                    assert '900' in page.inner_text('#statusFlow')
                    assert page.locator('.measurements b').all_text_contents() == ['900', '144', '224']
                    assert page.locator('.measurements button:enabled').count() == 3
                    page.locator('#motion').click()
                    page.locator('#date').press('Home')
                    assert '160' in page.inner_text('#statusFlow')
                    assert page.locator('[data-flow=shared]').is_disabled()
                    page.locator('#date').press('End')
                    assert '928' in page.inner_text('#statusFlow')
                    page.locator('[data-flow=trees]').click()
                    assert '185' in page.inner_text('#statusFlow')
                    page.locator('[data-flow=shared]').click()
                    assert '411' in page.inner_text('#statusFlow')
                    page.locator('#play').click()
                    assert page.locator('#play').get_attribute('aria-label').startswith('Pause')
                    page.locator('#play').click()
                    assert page.locator('#play').get_attribute('aria-label').startswith('Resume')
                    page.locator('#play').click()
                    page.wait_for_function("document.querySelector('#date').value === '10'", timeout=18000)
                    assert '928' in page.inner_text('#statusFlow')
                    page.wait_for_function("document.querySelector('#date').value === '1'", timeout=5000)
                    assert page.locator('#play').get_attribute('aria-label') == 'Play ten-day replay'
                    assert page.inner_text('#when') == 'June 1, 2024'
                    assert '160' in page.inner_text('#statusFlow')
                    assert page.locator('[data-flow=shared]').is_disabled()
                    page.locator('.numbers summary').click()
                    assert page.locator('#riverPlot polyline').count() == 3
                    page.locator('#reveal').press('Enter')
                    assert page.locator('#riverPlot polyline').count() == 4
                    assert '987' in page.inner_text('#finding')
                    page.locator('#reveal').press('Space')
                    assert page.locator('#riverPlot polyline').count() == 3
                    assert page.locator('.numbers tbody tr').count() == 5
                    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth+1')
                    page.locator('.numbers summary').click()
                    page.locator('#more > summary').click()
                    assert page.locator('a.button:visible').count() == 3
                    page.locator('#more > summary').press('Enter')
                    assert '751 rentals at 5 pm' in page.locator('#peak').inner_text()
                    page.locator('#month').press('Home')
                    assert 'January 2012' in page.locator('#period').inner_text()
                    assert '311 rentals at 5 pm' in page.locator('#peak').inner_text()
                    page.locator('#list').click()
                    assert page.locator('.preview').first.is_hidden()
                    assert page.locator('a.button:visible').count() == len(featured)
                    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth+1')
                    page.locator('#grid').click()
                    assert page.locator('.preview').first.is_visible()
                if filename == 'headwaters':
                    assert page.locator('.tabs a').count() == 5
                    page.locator('.tabs a[href="#results"]').click()
                    assert '711' in page.inner_text('#results19')
                    assert 'estimated gain is uncertain' in page.inner_text('#results19')
                    assert page.locator('.maeRow').count() == 7
                    assert '46.15' in page.inner_text('.tree19')
                    assert '40.22' in page.inner_text('#morningResults')
                    assert '5.2% less error' in page.inner_text('[data-result="poudre"]')
                    assert page.locator('.yearBars .yr').count() == 10
                    page.locator('#morningResults summary').click()
                    assert '324 / 359' in page.inner_text('#morningResults')
                    page.locator('#climateNote summary').click()
                    assert '17 of 40' in page.inner_text('#climateNote')
                    page.locator('[data-result="eagle"]').click()
                    assert '683' in page.inner_text('#results19')
                    page.select_option('#year19', '2026')
                    page.select_option('#lead19', '4')
                    assert 'No threshold crossings' in page.inner_text('#results19')
                    assert '36.25' in page.inner_text('#morningResults')
                    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth+1')
                    page.locator('[data-result="poudre"]').click()
                    page.locator('.tabs a[href="#rises"]').click()
                    assert page.inner_text('#rFlow') == '610'
                    page.locator('#rSlider').press('Home')
                    assert page.inner_text('#rFlow') == '185'
                    page.locator('#rSlider').press('End')
                    assert page.inner_text('#rFlow') == '584'
                    for series, hits in [('current',17),('longer',8),('upstream',23),('yesterday',26)]:
                        page.locator(f'[data-rise="{series}"]').click()
                        assert f'{hits} of 109' in page.inner_text('#rPanel')
                        assert page.evaluate('document.documentElement.scrollWidth <= innerWidth+1')
                    page.locator('.tabs a[href="#monitor"]').click()
                    page.locator('#watch18').wait_for()
                    assert page.locator('[data-study]').count() == 4
                    page.locator('[data-study="eagle"]').click()
                    assert 'EAGLE RIVER' in page.inner_text('#watch18').upper()
                    assert page.locator('.strip18 strong').count() == 6
                    assert page.locator('.split18').count() == 0
                    page.locator('#weatherArchive summary').first.click()
                    assert '20 daily targets awaiting' in page.inner_text('.pending19')
                    assert page.locator('#watch18 table tbody tr').count() == 5
                    assert 'eight alternatives' in page.inner_text('#trial19').lower()
                    assert 'primary forecast' in page.inner_text('#trial19')
                    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth+1')
                    page.locator('[data-study="roaring"]').click()
                    page.locator('.tabs a[href="#research"]').click()
                    page.locator('#gauge16').wait_for()
                    assert page.input_value('#gauge16') == 'roaring'
                    assert page.locator('[data-flowday]').count() == 5
                    page.locator('[data-flowday="3"]').click()
                    assert 'DAY 4' in page.inner_text('#read17').upper()
                    page.locator('#jump17').click()
                    assert page.locator('[data-flowday][aria-pressed=true]').get_attribute('data-flowday') == page.locator('#jump17').get_attribute('data-largest')
                    assert page.locator('.mrow17 span').count() == 20
                    page.select_option('#matrixPeriod17','2024')
                    assert page.input_value('#year16') == '2024'
                    page.select_option('#matrixPeriod17','2026')
                    assert 'TimeXer' in page.inner_text('main')
                    assert 'RiverFormer' in page.inner_text('main')
                    assert page.locator('.sides16 table').first.locator('tbody tr').count() == 5
                    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth+1')
                    page.select_option('#gauge16','eagle')
                    page.select_option('#year16','2024')
                    assert '68 issues' in page.inner_text('main')
                    assert '4.52' in page.inner_text('main')
                    page.locator('.tabs a[href="#runoff"]').click()
                    page.locator('#rmap').wait_for()
                    assert page.locator('[data-river=eagle]').get_attribute('aria-pressed') == 'true'
                    assert page.locator('[data-river]').count() == 4
                    page.locator('#rmap g[data-basin="roaring"] circle').click()
                    assert 'Schofield Pass' in page.inner_text('main')
                    page.select_option('#pairedPeriod15','2024')
                    assert '713 matched' in page.inner_text('#trial15')
                    page.select_option('#pairedPeriod15','2026')
                    assert '346 matched' in page.inner_text('#trial15')
                    assert page.locator('.pair15').count() == 5
                    page.select_option('#methodChoice','Blend')
                    page.locator('#rmap g[data-basin="eagle"] circle').click()
                    page.select_option('#methodChoice','Snow-aware')
                    page.select_option('#meltSeason','Spring')
                    assert '60.9%' in page.inner_text('.meltCompare')
                    assert page.locator('[data-lead]').count() == 5
                    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth+1')
                    page.locator('.tabs a[href="#research"]').click()
                    page.select_option('#topic19','watersheds')
                    page.locator('#map g[data-basin="clear"] circle').click()
                    assert 'Golden' in page.inner_text('main')
                    page.locator('[data-day="4"]').click()
                    assert 'Loveland Basin' in page.inner_text('.callout')
                    page.locator('[data-select="poudre"]').click()
                    assert 'Joe Wright' in page.inner_text('.callout')
                    page.locator('a[href="#seasons"]').first.click()
                    page.locator('#siteChoice').select_option('clear')
                    page.locator('#yearChoice').select_option('2024')
                    assert '706 matched issues' in page.inner_text('.summaryBox').lower()
                    assert page.locator('.compare').count() == 4
                    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth+1')
                    page.select_option('#topic19','river')
                    page.locator('#days').wait_for()
                    assert page.locator('#days button').count() == 7
                    page.select_option('#model', 'Ridge')
                    page.locator('#days button').last.click()
                    assert '23.3' in page.inner_text('.number')
                    for tab, title in [('snow', 'Water stored'), ('models', 'Which model'),
                                       ('record', 'Track record'), ('system', 'From station')]:
                        page.select_option('#topic19',tab)
                        page.locator('h2', has_text=title).wait_for()
                        if tab == 'models':
                            assert '723 overlapping' in page.inner_text('main')
                            page.get_by_text('Why did the sample change?').click()
                            assert '357 calibration' in page.inner_text('main')
                            assert page.locator('main a[href$="studies/calendar.md"]').is_visible()
                        assert page.evaluate('document.documentElement.scrollWidth <= innerWidth+1')
                if filename == 'gridshift':
                    page.locator('#scenario').select_option('shift')
                    page.locator('#example').select_option('2')
                    page.locator('#hour').press('End')
                    assert '-$103.20' in page.locator('#decisions').inner_text()
                    page.locator('[data-view=benchmarks]').click()
                    assert '+$14.55' in page.locator('#gain').inner_text()
                    assert '$31.14' in page.locator('#matched').inner_text()
                    page.locator('#advance').select_option('0')
                    assert '0 of 240 pairs' in page.locator('#risk').inner_text()
                    page.locator('#advance').select_option('2')
                    assert '$25.64' in page.locator('#matched').inner_text()
                    assert page.locator('#history tr').count() >= 2
                    page.locator('[data-view=challenge]').click()
                    assert page.locator('[data-action="-1"]').is_disabled()
                    page.locator('[data-action="1"]').click()
                    assert '1/4 slots' in page.locator('#human').inner_text()
                    page.locator('#undo').click()
                    for _ in range(24):
                        page.locator('[data-action="0"]').click()
                    assert 'You closed at $0.00' in page.locator('#outcome').inner_text()
                if filename == 'mobility':
                    assert '806.5' in page.locator('#monthNote').inner_text()
                    assert page.locator('#chart').bounding_box()['y'] < (760 if width < 500 else 625)
                    assert page.locator('#context').is_visible()
                    assert '305.5' in page.locator('#monthNote').inner_text()
                    assert page.locator('#monthRows .month').count() == 9
                    assert 'Boosted trees by 2.1' in page.locator('#omitReadout').inner_text()
                    page.locator('#rival').select_option('median_4w')
                    assert '86 of 86' in page.locator('#pairNote').inner_text()
                    page.locator('#omit').press('Home')
                    assert 'Oct 1 – Oct 7' in page.locator('#omitReadout').inner_text()
                    assert '2,948' in page.locator('#detail').inner_text()
                    page.locator('#Morning').click()
                    assert page.locator('body').get_attribute('data-shift') == 'Morning'
                    assert '174.8' in page.locator('#monthNote').inner_text()
                    assert '66.7%' in page.locator('#metrics').inner_text()
                    page.locator('#worst').click()
                    assert 'Outside' in page.locator('#note').inner_text()
                if filename == 'fulfillment':
                    assert 'Cedar simulation' in page.inner_text('#finding')
                    assert page.locator('#saved').inner_text() == '3,725'
                    assert '1,643 more orders' in page.locator('#increment').inner_text()
                    assert page.locator('#sites').bounding_box()['y'] < (810 if width < 500 else 620)
                    page.locator('#slider').press('End')
                    assert page.locator('#saved').inner_text() == '4,870'
                    assert '719 fewer' in page.locator('#increment').inner_text()
                    page.locator('#curve button').nth(2).click()
                    page.select_option('#policy','flex')
                    assert '3,725' in page.locator('#ready').inner_text()
                    assert '2,535' in page.locator('#buckets').inner_text()
                    assert '16.17% to 23.43%' in page.locator('#bounds').inner_text()
                    page.locator('#cutoff').select_option(index=4)
                    assert '2,386' in page.locator('#buckets').inner_text()
                    assert page.locator('#saved').inner_text() == '4,018'
                    assert '1,839 more orders' in page.locator('#increment').inner_text()
                    page.locator('#curve button').nth(1).click()
                    assert page.locator('#slider').input_value() == '1'
                    assert page.locator('#saved').inner_text() == '2,179'
                    page.locator('#slider').press('End')
                    assert page.locator('#curve [aria-pressed=true]').inner_text() == '8,272'
                    assert page.locator('#saved').inner_text() == '8,272'
                    page.locator('#hubFlint').click()
                    assert page.locator('#station').text_content() == 'FLINT'
                    assert 'Flint' in page.locator('#scenario').inner_text()
                    page.locator('#service').select_option('Express')
                    page.locator('#pieces').select_option('2')
                    assert '881 late orders out of 4,888' in page.locator('#insight').inner_text()
                    page.locator('#slider').press('Home')
                    assert page.locator('#saved').inner_text() == '0'
                if filename == 'controls':
                    assert page.locator('#account option').count() == 89
                    assert page.locator('#trace .total td').all_inner_texts() == ['$24', '+$48', '$72']
                    page.locator('#account').select_option('10037')
                    assert page.locator('#trace .total td').all_inner_texts() == ['$63', '$0', '$63']
                    page.locator('#fix').click()
                    assert '$1,037' in page.locator('#content').inner_text()
                    page.locator('#scenario').select_option('swap')
                    assert page.locator('#terms tbody tr').count() == 2
                    assert page.locator('#terms td.warning').all_inner_texts() == ['-$20', '+$20']
                    assert page.inner_text('#badge') == 'BLOCKED'
                    assert page.locator('#buttons').is_hidden()
                if filename == 'relay':
                    assert 'Would I ship this support bot? Not yet.' == page.inner_text('#verdict')
                    assert '2 of 12' in page.locator('#releaseDecision').inner_text()
                    assert '4 came from low scores' in page.locator('#abstention').inner_text()
                    assert page.locator('#matrix button').count() == 36
                    page.locator('#matrix button').nth(8).click()
                    assert 'T09' in page.locator('#trace').inner_text()
                    assert 'An open dispute' in page.locator('#trace').inner_text()
                    page.locator('#baseCase').select_option('P08')
                    page.locator('#changeText').select_option('declined')
                    assert 'No callback needed.' in page.locator('#pair').inner_text()
                    assert 'got 0 right' in page.locator('#probeResult').inner_text()
                    page.locator('#jump').click()
                    assert 'T34' in page.locator('#trace').inner_text()
                if filename == 'cash-flow':
                    assert '180.00' in page.locator('#change').inner_text()
                    page.locator('#month').select_option('2025-02')
                    assert '$1,835.00' in page.locator('#cards').inner_text()
                    page.get_by_role('button', name='Other', exact=True).click()
                    assert '$260.00' in page.locator('#body').inner_text()
                if filename == 'broadband':
                    assert page.locator('#sample path').count() == 16
                    assert page.locator('#counties path').count() == 48
                    assert page.evaluate('''() => [...document.querySelectorAll('#symbols circle[data-id]')].every(c => {
                        const shape = document.querySelector('#sample [data-id="' + c.dataset.id + '"]');
                        return shape.isPointInFill(new DOMPoint(c.cx.baseVal.value, c.cy.baseVal.value));
                    })''')
                    page.locator('#symbols [data-id="08045"]').click()
                    assert 'Garfield' in page.locator('#bars [aria-pressed=true]').inner_text()
                    page.locator('#est').click()
                    assert '23,815' in page.locator('#detail').inner_text()
                    assert '23,648–23,983' in page.locator('#envelope').inner_text()
                    page.locator('#variation').select_option('200')
                    assert 'ranges from 1 to 3' in page.locator('#envelope').inner_text()
                    page.locator('#swap').click()
                    assert '23,809' in page.locator('#mismatch').inner_text()
                    page.locator('#swap').click()
                    assert page.locator('#mismatch').is_hidden()
                    page.locator('#replay').click()
                    assert '2,182,895' in page.locator('#proof').inner_text()
                    assert '23,815' in page.locator('#detail').inner_text()
                assert page.evaluate('document.documentElement.scrollWidth <= window.innerWidth+1'), (filename,width)
                assert not errors, errors
                print(filename,width,'passed')
            page.close()
        for width in (320, 360, 768, 1024):
            page = browser.new_page(viewport={'width':width, 'height':850})
            page.emulate_media(reduced_motion='reduce')
            page.goto((DOCS / 'index.html').as_uri())
            assert page.locator('#motion').get_attribute('title') == 'Animate river'
            assert page.locator('#current').bounding_box()['height'] > 100
            pixels = "Array.from(document.querySelector('#current').getContext('2d').getImageData(0,0,1020,480).data).filter((v,i)=>i%4===3 && v>180).length"
            initial = page.evaluate(pixels)
            page.locator('#date').press('Home')
            low = page.evaluate(pixels)
            assert initial > low > 0
            page.locator('#date').press('End')
            high = page.evaluate(pixels)
            assert high > low > 0
            page.locator('[data-flow=trees]').click()
            assert high > page.evaluate(pixels) > 0
            page.locator('.numbers summary').click()
            page.locator('#reveal').click()
            page.locator('#more > summary').click()
            assert page.evaluate('document.documentElement.scrollWidth <= innerWidth+1'), width
            page.close()
        import os
        if os.getenv('GITHUB_EVENT_NAME') == 'push' and os.getenv('GITHUB_REF') == 'refs/heads/main':
            from published import verify
            verify(browser, DOCS, os.environ['GITHUB_SHA'])
        browser.close()


if __name__ == '__main__':
    run()

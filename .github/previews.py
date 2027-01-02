"""Render project link previews from the same titles, descriptions and artwork as the site."""
from html import escape
from html.parser import HTMLParser
from pathlib import Path
import shutil

from playwright.sync_api import sync_playwright

DOCS = Path(__file__).resolve().parents[1] / 'docs'
ART = {
    'headwaters': ('headwaters', '#0b303a'),
    'fulfillment': ('dock', '#143c3b'),
    'controls': ('ledger', '#133f80'),
    'mobility': ('ride', '#172c48'),
    'gridshift': ('gridshift', '#192747'),
    'broadband': ('range', '#143e3c'),
    'relay': ('relay', '#302056'),
    'cash-flow': ('cash', '#12373d'),
}


class Metadata(HTMLParser):
    def __init__(self):
        super().__init__()
        self.fields = {}

    def handle_starttag(self, tag, attrs):
        if tag == 'meta':
            data = dict(attrs)
            if 'property' in data:
                self.fields[data['property']] = data['content']


def render(page, slug, chart, color):
    metadata = Metadata()
    metadata.feed((DOCS / (slug + '.html')).read_text(encoding='utf-8'))
    title, label = metadata.fields['og:title'].split(' · ')
    subtitle = metadata.fields['og:description']
    svg = (DOCS / 'art' / (chart + '.svg')).read_text(encoding='utf-8')
    page.set_content(f"""<!doctype html><meta charset="utf-8">
    <style>
    *{{box-sizing:border-box}}
    body{{margin:0;color:#fff;background:{color};font:26px/1.42 Arial,sans-serif}}
    main{{height:630px;display:grid;grid-template-columns:490px 570px;gap:40px;align-items:center;padding:50px}}
    h1{{font:bold 64px/1.04 Georgia,serif;margin:26px 0;letter-spacing:-2px;text-wrap:balance}}
    p{{color:#eef5f9;margin:0;text-wrap:pretty}}
    small{{font:bold 20px/1.2 Arial,sans-serif;text-transform:uppercase;letter-spacing:2px;color:#a8f0dd}}
    svg{{display:block;width:100%;border-radius:14px;outline:1px solid #ffffff42}}
    footer{{margin-top:40px;font-weight:bold;font-size:22px}}
    </style>
    <main><section><small>{escape(label)}</small><h1>{escape(title)}</h1>
    <p>{escape(subtitle)}</p><footer>Justin Gallegos</footer></section>{svg}</main>""")
    assert page.locator('section').bounding_box()['height'] <= 548
    page.screenshot(path=str(DOCS / 'art' / f'share-{slug}.png'))


if __name__ == '__main__':
    with sync_playwright() as runner:
        executable = shutil.which('google-chrome') or shutil.which('chromium')
        browser = runner.chromium.launch(executable_path=executable)
        page = browser.new_page(viewport={'width': 1200, 'height': 630})
        for key, (art, background) in ART.items():
            render(page, key, art, background)
        browser.close()

"""Verify the offline pages and their source links against pinned revisions."""
from argparse import ArgumentParser
from benchmarks import build
from html.parser import HTMLParser
import csv
import hashlib
import json
from pathlib import Path
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
OWNER = "Justin-Daniels-G"
SITE = f"https://{OWNER.lower()}.github.io/{OWNER}/"


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.hrefs = []
        self.metadata = {}

    def handle_starttag(self, tag, attrs):
        if tag == "meta":
            fields = dict(attrs)
            key = fields.get('property') or fields.get('name')
            if key:
                self.metadata[key] = fields.get('content')
        if tag == "a" and "href" in dict(attrs):
            self.hrefs.append(dict(attrs)["href"])


def check(local):
    manifest = json.loads((ROOT / ".github/demos.json").read_text(encoding="utf-8"))
    pages = {p.name for p in DOCS.glob("*.html")} - {"index.html"}
    if not manifest or pages != set(manifest):
        raise ValueError(f"Demo inventory mismatch: {sorted(pages ^ set(manifest))}")
    if build(local) != (ROOT / "BENCHMARKS.md").read_text(encoding="utf-8"):
        raise ValueError("Benchmark guide differs from the pinned evidence")
    links = Links()
    homepage = (DOCS / "index.html").read_text(encoding="utf-8")
    links.feed(homepage)
    # GitHub Pages may serve the previous CSS and JS alongside a fresh HTML file.
    for asset in ("portfolio.css", "portfolio.js", "valley.js", "art/valley.webp"):
        version = hashlib.sha256((DOCS / asset).read_bytes()).hexdigest()[:12]
        ref = f"{asset}?v={version}"
        if ref not in homepage:
            raise ValueError(f"Refresh the homepage asset reference to {ref}")
    profile = (ROOT / "README.md").read_text(encoding="utf-8")
    for label, introduction in (("README", profile.split("## Selected projects")[0]),
                                ("portfolio", homepage.split("</header>")[0])):
        for credential in ("M.S. in Data Science", "B.S. in Applied Mathematics", "minor in Computer Science"):
            if label == "portfolio" and credential.startswith("minor"):
                credential = "Minor in Computer Science"
            if credential not in introduction:
                raise ValueError(f"Missing {credential} in {label} introduction")
    for content in (homepage, profile):
        if 'mailto:' not in content or 'headwaters.html#monitor' not in content:
            raise ValueError("Missing email or weather monitor link")
    lab = manifest['headwaters.html']
    example = 'studies/poudre.json'
    if local:
        data = (local / lab['repo'] / example).read_text(encoding='utf-8')
    else:
        url = f"https://raw.githubusercontent.com/{OWNER}/{lab['repo']}/{lab['revision']}/{example}"
        with urlopen(url, timeout=30) as response:
            data = response.read().decode('utf-8')
    replay = json.loads(homepage.split('<script id="example" type="application/json">')[1].split('</script>')[0])
    if replay != json.loads(data):
        raise ValueError("River replay differs from source")
    # The gauge view includes the two reporting-lag days. They must never
    # be passed to the June 5 simulation as inputs.
    source = 'headwaters/reference/2026.csv'
    if local:
        lines = (local / lab['repo'] / source).read_text().splitlines()
    else:
        url = f"https://raw.githubusercontent.com/{OWNER}/{lab['repo']}/{lab['revision']}/{source}"
        with urlopen(url, timeout=30) as response:
            lines = response.read().decode().splitlines()
    records = {r['date']: r['cfs'] for r in csv.DictReader(lines)}
    june = json.loads(homepage.split('<script id="june" type="application/json">')[1].split('</script>')[0])
    if june != [float(records[f"2024-06-{day:02d}"]) for day in range(1, 11)]:
        raise ValueError("River illustration differs from archived daily means")
    if june[5:] != replay['observed'] or june[:3] != replay['history'][-3:]:
        raise ValueError("River and forecast calendars differ")
    for i, obs in enumerate(replay['observed']):
        t, h = replay['trees']['flow'][i], replay['shared']['flow'][i]
        row = f'<th scope="row">{i+6}</th><td>{t}</td><td>{h}</td><td>{int(obs)}</td>'
        if row not in homepage:
            raise ValueError("Replay table differs from chart")
    for filename, version in manifest.items():
        repo, revision = version["repo"], version["revision"]
        source = f"https://github.com/{OWNER}/{repo}"
        path = version.get("path", "index.html")
        if "/" in path:
            source += "/tree/main/" + path.rsplit("/", 1)[0]
        if not version.get("legacy") and (source not in links.hrefs or source not in profile or filename not in links.hrefs):
            raise ValueError(f"Missing link for {repo}")
        if not version.get("legacy") and f"]({SITE}{filename})" not in profile:
            raise ValueError(f"Missing live demo link for {repo}")
        if local:
            expected = (local / repo / path).read_bytes()
        else:
            url = f"https://raw.githubusercontent.com/{OWNER}/{repo}/{revision}/{path}"
            with urlopen(url, timeout=30) as response:
                expected = response.read()
        if expected != (DOCS / filename).read_bytes():
            raise ValueError(f"{filename} differs from {repo} at {revision}")
        demo = Links()
        demo.feed(expected.decode("utf-8"))
        image = f"art/share-{Path(filename).stem}.png"
        m = demo.metadata
        if SITE not in demo.hrefs or not m.get("description") or not m.get("og:title"):
            raise ValueError(f"Missing return link or project details in {filename}")
        if m.get("og:url") != SITE + filename or m.get("og:image") != SITE + image:
            raise ValueError(f"Incorrect preview links in {filename}")
        png = (DOCS / image).read_bytes()
        if png[:4] != b"\x89PNG" or int.from_bytes(png[16:20]) != 1200 or int.from_bytes(png[20:24]) != 630:
            raise ValueError(f"Incorrect preview dimensions in {image}")
        print(filename, "OK")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--local", type=Path, help="Directory containing the local checkouts")
    check(parser.parse_args().local)

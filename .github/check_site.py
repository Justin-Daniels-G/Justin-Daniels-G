"""Verify the offline pages and their source links against pinned revisions."""
from argparse import ArgumentParser
from benchmarks import build
from html.parser import HTMLParser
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

    def handle_starttag(self, tag, attrs):
        if tag == "a":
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
    profile = (ROOT / "README.md").read_text(encoding="utf-8")
    for label, introduction in (("README", profile.split("## Selected projects")[0]),
                                ("portfolio", homepage.split("</header>")[0])):
        for credential in ("M.S. in Data Science", "B.S. in Applied Mathematics", "minor in Computer Science"):
            if credential not in introduction:
                raise ValueError(f"Missing {credential} in {label} introduction")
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
        print(filename, "OK")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--local", type=Path, help="Directory containing the local checkouts")
    check(parser.parse_args().local)

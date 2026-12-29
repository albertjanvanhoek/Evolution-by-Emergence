"""Check rendered links, heading anchors, search entries and manuscript metadata."""
from functools import lru_cache
from html.parser import HTMLParser
import json
from pathlib import Path
from urllib.parse import urljoin, urlsplit, unquote


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.ids = set()
        self.urls = []
        self.meta = {}
        self.feed(path.read_text(encoding="utf-8"))

    def handle_starttag(self, tag, attrs):
        info = dict(attrs)
        if "id" in info:
            self.ids.add(info["id"])
        if tag == "meta":
            key = info.get("name") or info.get("property")
            if key:
                self.meta[key] = info.get("content")
        if tag in ("a", "img", "script", "link"):
            link = info.get("href") or info.get("src")
            if link:
                self.urls.append(link)


def check(site):
    site = Path(site)
    origin = "https://local.invalid/"
    read = lru_cache(maxsize=None)(Page)
    errors = set()
    pages = 0
    citations = set()
    # Restrict the test to the research pages. Archive pages retain their historical anchors.
    paths = [site / "index.html"]
    for folder in ("research", "alignment", "papers", "book", "verify", "cite"):
        paths.extend((site / folder).rglob("index.html"))
    for path in paths:
        name = path.relative_to(site).as_posix()
        if name.startswith("papers/the-room-learning-constitution/"):
            continue  # historical LaTeX conversions
        page = read(path)
        pages += 1
        for key in ("description", "og:title", "og:image"):
            if not page.meta.get(key):
                errors.add(f"{name} has no {key}")
        if name.startswith("papers/") and name.count("/") == 2:
            title = page.meta.get("citation_title")
            if not title or title in citations:
                errors.add(f"{name} has a missing or duplicate paper title")
            citations.add(title)
        for link in page.urls:
            url = urlsplit(urljoin(origin + name, link))
            if url.netloc != "local.invalid":
                continue
            target = site / unquote(url.path.lstrip("/"))
            if target.is_dir():
                target /= "index.html"
            if not target.is_file():
                errors.add(f"{name} links to missing {link}")
            elif url.fragment and target.suffix == ".html" and unquote(url.fragment) not in read(target).ids:
                errors.add(f"{name} links to missing anchor {link}")
    docs = json.loads((site / "search/search_index.json").read_text(encoding="utf-8"))["docs"]
    for route, phrase in [("alignment/", "AI alignment"), ("alignment/power/", "Power and correction"),
                          ("research/", "Research map"), ("verify/", "Proofs and tests")]:
        if not any(d["location"].split("#")[0] == route and phrase.lower() in d["title"].lower() for d in docs):
            errors.add(f"Missing search result for {phrase} at {route}")
    if not citations or not (site / "images/social.png").is_file():
        errors.add("Missing manuscript metadata or site preview image")
    if errors:
        raise ValueError("\n".join(sorted(errors)))
    print(f"Verified {pages} pages and {len(citations)} manuscript records.")


if __name__ == "__main__":
    check(Path(__file__).resolve().parents[1] / "site")

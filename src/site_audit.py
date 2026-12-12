"""Deterministic offline HTML QA: internal links, fragments, IDs, image alt attributes."""
import argparse
import json
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.ids = Counter()
        self.links = []
        self.images_without_alt = 0
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if a.get("id"):
            self.ids[a["id"]] += 1
        if tag == "a" and a.get("href"):
            self.links.append(a["href"])
        if tag == "img" and "alt" not in a:
            self.images_without_alt += 1

def audit(root):
    root = root.resolve()
    pages = {}
    for file in sorted(root.rglob("*.html")):
        if not file.resolve().is_relative_to(root):
            continue
        parser = Page()
        parser.feed(file.read_text(encoding="utf-8"))
        pages[file.resolve()] = parser
    issues = []
    for file, page in pages.items():
        source = str(file.relative_to(root))
        for key, count in page.ids.items():
            if count > 1:
                issues.append({"page": source, "type": "duplicate_id", "target": key})
        if page.images_without_alt:
            issues.append({"page": source, "type": "missing_alt", "count": page.images_without_alt})
        for href in page.links:
            try:
                u = urlsplit(href)
            except ValueError:
                issues.append({"page": source, "type": "invalid_url", "target": href})
                continue
            if u.scheme or u.netloc:
                continue
            path = unquote(u.path)
            dest = (root / path.lstrip("/") if path.startswith("/") else file.parent / path).resolve() if path else file
            if dest.is_dir():
                dest = dest / "index.html"
            if not dest.is_relative_to(root) or not dest.is_file():
                issues.append({"page": source, "type": "broken_local_link", "target": href})
            elif u.fragment and dest in pages and unquote(u.fragment) not in pages[dest].ids:
                issues.append({"page": source, "type": "missing_fragment", "target": href})
    return {"pages": len(pages), "issues": issues, "passed": bool(pages) and not issues}

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("root", type=Path)
    args = p.parse_args()
    if not args.root.is_dir():
        p.error("root must be a directory")
    result = audit(args.root)
    print(json.dumps(result, indent=2))
    return 0 if result["passed"] else 1

if __name__ == "__main__":
    raise SystemExit(main())

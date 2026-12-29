from pathlib import Path
import argparse
import json
import sys

from html.parser import HTMLParser


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()
        self.issues = []
        self.language = self.in_title = self.title = False

    def handle_starttag(self, tag, attrs):
        attr = dict(attrs)
        line = self.getpos()[0]
        if tag == "html":
            self.language = bool((attr.get("lang") or "").strip())
        if tag == "title":
            self.in_title = True
        if tag == "img" and "alt" not in attr:
            self.issues.append(f"Line {line} - image missing alt")
        if attr.get("id"):
            if attr["id"] in self.ids:
                self.issues.append(f"Line {line} - repeated ID {attr['id']!r}")
            self.ids.add(attr["id"])

    def handle_data(self, data):
        if self.in_title and data.strip():
            self.title = True

    def handle_endtag(self, tag):
        if tag == "title":
            self.in_title = False


def check(path):
    page = Page()
    page.feed(path.read_text(encoding="utf-8-sig"))
    page.close()
    yield from page.issues
    if not page.language:
        yield "Missing html lang"
    if not page.title:
        yield "Missing page title"


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description='Check static HTML for missing page language, empty or missing title, missing image alt attributes and repeated IDs. Empty alt text is allowed for decorative images. This is a partial check and does not run JavaScript.')
    cli.add_argument("file", type=Path)
    cli.add_argument("--json", action="store_true", help="Print a JSON list")
    args = cli.parse_args()
    try:
        findings = list(check(args.file))
    except (OSError, ValueError) as exc:
        cli.error(str(exc))
    if args.json:
        print(json.dumps(findings, ensure_ascii=True))
    else:
        for finding in findings:
            print(finding)
        print(f"{len(findings)} finding(s)")
    sys.exit(int(bool(findings)))

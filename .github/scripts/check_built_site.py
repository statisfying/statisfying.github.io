#!/usr/bin/env python3
"""Check the parts of the built site that html-proofer does not read.

    python3 .github/scripts/check_built_site.py _site

  1. Every link to statisfying.com in llms.txt, llms-full.txt and markdown/*.md
     points at a file in the built site, and at an id in it if it has a #anchor.
  2. Those files, and robots.txt, are published exactly as they are in the
     repository, and no Markdown copy has also been turned into a web page.
  3. Every JSON-LD block parses, and each page describes the things it should.

Other sites' addresses are not checked, for the reason given in site-check.yml.
Needs only Python 3.9 or later, with nothing to install.
"""

import json
import re
import sys
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[2]
HOST = "statisfying.com"
NOT_OURS = ("happysync/", "dataferry-gl/")

# What every page in the sitemap describes, and what some pages add. When a page
# gains an entry in _includes/structured-data.html, add it here.
EVERY_PAGE = ["Organization", "WebSite"]
ALSO = {
    "index.html": ["SoftwareApplication", "SoftwareApplication"],
    "dataferry/functions/index.html": ["TechArticle"],
    "dataferry/trial-balance/index.html": ["TechArticle"],
    "happystats/index.html": ["SoftwareApplication"],
    "about/index.html": ["AboutPage"],
}

errors = []


def error(where, message):
    errors.append(f"::error::{where}: {message}")


class Page(HTMLParser):
    """The ids and JSON-LD blocks of a built page."""

    def __init__(self, path):
        super().__init__(convert_charrefs=True)
        self.ids, self.blocks, self.in_json = set(), [], False
        self.feed(path.read_text(encoding="utf-8"))
        self.close()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        self.ids.add(attrs.get("id"))
        if tag == "script" and (attrs.get("type") or "").strip().lower() == "application/ld+json":
            self.in_json = True
            self.blocks.append("")

    def handle_endtag(self, tag):
        if tag == "script":
            self.in_json = False

    def handle_data(self, data):
        if self.in_json:
            self.blocks[-1] += data


def text_files():
    names = ["llms.txt", "llms-full.txt"]
    copies = sorted(p.relative_to(ROOT).as_posix() for p in ROOT.glob("markdown/*.md"))
    if not copies:
        error("markdown/", "no Markdown copies found")
    return names + copies


def check_published(site, names):
    for name in names:
        built = site / name
        if not built.is_file():
            error(name, "is not in the built site")
        elif built.read_bytes() != (ROOT / name).read_bytes():
            error(name, "was changed by the build, so it is not served as written")
    for page in sorted((site / "markdown").rglob("*.html")):
        name = page.relative_to(site).as_posix()
        error(name, "a Markdown copy became a web page: check optional_front_matter in _config.yml")


def check_links(site, names):
    pages, count = {}, 0
    for name in names:
        if not (site / name).is_file():
            continue
        for number, line in enumerate((site / name).read_text(encoding="utf-8").splitlines(), 1):
            where = f"{name} line {number}"
            # Markdown link targets, then any bare addresses left over.
            targets = re.findall(r"\]\(([^)\s]*)\)", line)
            targets += re.findall(r"https?://[^\s<>()]+", re.sub(r"\]\([^)\s]*\)", "]", line))
            for target in targets:
                url = urlsplit(target)
                if url.scheme == "mailto" or (url.scheme in {"http", "https"} and url.hostname != HOST):
                    continue
                count += 1
                if url.scheme != "https":
                    error(where, f"{target} should be a full https://{HOST}/ address")
                    continue
                path = unquote(url.path).lstrip("/")
                if not path or path.endswith("/"):
                    path += "index.html"
                file = site / path
                if not file.is_file():
                    error(where, f"{target} is not in the built site")
                elif url.fragment:
                    if file.suffix != ".html":
                        error(where, f"{target} has an #anchor, but only web pages have those")
                        continue
                    if file not in pages:
                        pages[file] = Page(file)
                    if unquote(url.fragment) not in pages[file].ids:
                        error(where, f"{target}: nothing on that page has the id {url.fragment!r}")
    if not count:
        error("llms.txt", "no links found, so the link check is not working")
    return count


def types_in(block):
    data = json.loads(block)
    if not isinstance(data, dict) or data.get("@context") != "https://schema.org":
        raise ValueError('"@context" is not https://schema.org')
    found = []
    for item in data.get("@graph", [data]):
        kind = item.get("@type") if isinstance(item, dict) else None
        if not kind:
            raise ValueError('an entry has no "@type"')
        found += kind if isinstance(kind, list) else [kind]
    return found


def check_json_ld(site):
    sitemap = (site / "sitemap.xml").read_text(encoding="utf-8")
    listed = {
        (path + "index.html" if not path or path.endswith("/") else path)
        for path in re.findall(rf"<loc>https://{re.escape(HOST)}/([^<]*)</loc>", sitemap)
    }
    for page in sorted((set(ALSO) | {"index.html"}) - listed):
        error(page, "is not in the sitemap")
    count = 0
    for path in sorted(site.rglob("*.html")):
        name = path.relative_to(site).as_posix()
        if name.startswith(NOT_OURS):
            continue
        found = Counter()
        for block in Page(path).blocks:
            count += 1
            try:
                found.update(types_in(block))
            except ValueError as problem:  # includes JSON that does not parse
                error(name, f"JSON-LD: {problem}")
        if name in listed:
            missing = Counter(EVERY_PAGE + ALSO.get(name, [])) - found
            if missing:
                error(name, f"JSON-LD does not describe: {', '.join(missing.elements())}")
    return count


def main():
    if len(sys.argv) != 2 or not Path(sys.argv[1]).is_dir():
        sys.exit("Usage: check_built_site.py <folder the site was built into>")
    site = Path(sys.argv[1]).resolve()
    names = text_files()
    check_published(site, names + ["robots.txt"])
    links = check_links(site, names)
    blocks = check_json_ld(site)
    if errors:
        sys.exit("\n".join(errors))
    print(f"{links} links in {len(names)} text files and {blocks} JSON-LD blocks are fine.")


if __name__ == "__main__":
    main()

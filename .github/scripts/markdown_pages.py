#!/usr/bin/env python3
"""Write the Markdown copies of the main pages, and llms-full.txt.

The HTML pages are the originals. Never edit markdown/*.md or llms-full.txt by
hand: edit the page, then run this from anywhere in the repository and commit
what it writes:

    python3 .github/scripts/markdown_pages.py

The commit hook in .githooks/ does this for you once it is switched on. The pull
request check runs the same command with --check, which writes nothing and fails
if a copy no longer matches its page.

To add a page:
  1. add a line to PAGES below;
  2. put the matching <link rel="alternate" type="text/markdown" ...> line in
     the page's head (the script says exactly what, if it is missing);
  3. run the script, and link the new file from llms.txt.
A page with last_modified_at in its front matter (so in the sitemap) that is not
in PAGES is an error, so a new page cannot be forgotten.

What is copied: everything inside <main>, plus the company and trademark lines
from the shared footer. Left out: the header, forms, images, scripts, and the
decorative parts listed in SKIP_CLASSES. An HTML tag the script does not know is
an error rather than being dropped quietly.

Needs only Python 3.9 or later, with nothing to install.
"""

import argparse
import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin

ROOT = Path(__file__).resolve().parents[2]
SITE = "https://statisfying.com/"
COMMAND = "python3 .github/scripts/markdown_pages.py"

# (page, Markdown copy), in the order they appear in llms-full.txt.
PAGES = [
    ("index.html", "markdown/home.md"),
    ("happystats/index.html", "markdown/happystats.md"),
    ("about/index.html", "markdown/about.md"),
    ("approach/index.html", "markdown/approach.md"),
    ("privacy/index.html", "markdown/privacy.md"),
]
FULL = "llms-full.txt"

# Generated in other repositories and copied here as they are.
NOT_OURS = ("happysync/", "dataferry-gl/")

# The menu inside the pictured HappyStats screen, and the "fx" formula bar label.
SKIP_CLASSES = {"window-side", "fx"}

VOID = {"br", "hr", "img", "input", "link", "meta"}
SKIP_TAGS = {"script", "style", "img", "svg", "hr"}
HEADINGS = {"h1", "h2", "h3", "h4", "h5"}
CONTAINERS = {"main", "div", "section", "article", "footer"}
INLINE = {"a", "b", "strong", "em", "i", "code", "span", "sup", "sub", "br"}


class PageError(Exception):
    pass


class Node:
    def __init__(self, tag, attrs=()):
        self.tag = tag
        self.attrs = {k: v or "" for k, v in attrs}
        self.classes = set(self.attrs.get("class", "").split())
        self.children = []

    def find_all(self, tag):
        for child in self.children:
            if isinstance(child, Node):
                if child.tag == tag:
                    yield child
                yield from child.find_all(tag)

    def text(self):
        return "".join(c if isinstance(c, str) else c.text() for c in self.children)


class Tree(HTMLParser):
    """The page as a tree. The site's pages close every tag they open."""

    def __init__(self, source):
        super().__init__(convert_charrefs=True)
        self.root = Node("root")
        self.open = [self.root]
        self.feed(source)
        self.close()
        if len(self.open) > 1:
            raise PageError(f"<{self.open[-1].tag}> is never closed")

    def handle_starttag(self, tag, attrs):
        node = Node(tag, attrs)
        self.open[-1].children.append(node)
        if tag not in VOID:
            self.open.append(node)

    def handle_startendtag(self, tag, attrs):
        self.open[-1].children.append(Node(tag, attrs))

    def handle_endtag(self, tag):
        if tag in VOID:
            return
        if self.open[-1].tag != tag:
            line = self.getpos()[0]
            raise PageError(f"</{tag}> near line {line} closes <{self.open[-1].tag}>")
        self.open.pop()

    def handle_data(self, data):
        self.open[-1].children.append(data)


def squash(text):
    return re.sub(r"\s+", " ", text)


def skipped(node):
    return (
        node.tag in SKIP_TAGS
        or node.attrs.get("aria-hidden") == "true"
        or bool(node.classes & SKIP_CLASSES)
    )


class Converter:
    def __init__(self, url):
        self.url = url
        self.blocks = []
        self.eyebrow = None  # the small line above a heading, printed below it
        self.number = None   # a step number, joined to the heading after it
        self.level = 1

    # Text within a line.

    def inline(self, node):
        out = ""
        for child in node.children:
            if isinstance(child, str):
                out += re.sub(r"([\\`*_\[\]<])", r"\\\1", squash(child))
            elif not skipped(child):
                out += self.inline_tag(child)
        return squash(out)

    def inline_tag(self, node):
        if node.tag not in INLINE:
            raise PageError(f"<{node.tag}> inside a line of text: teach the script about it")
        if node.tag == "br":
            return " "
        if node.tag == "code" or node.classes & {"qname", "chip"}:
            code = squash(node.text()).strip()
            if "`" in code:
                raise PageError(f"backtick inside code: {code}")
            return f"`{code}`"
        text = self.inline(node)
        if node.tag == "span" and "sub" in node.classes:
            return f" ({text.strip()})"
        if node.tag in {"b", "strong"}:
            return f"**{text.strip()}**"
        if node.tag in {"em", "i"}:
            return f"*{text.strip()}*"
        if node.tag == "a":
            href = node.attrs.get("href", "")
            # A button that only scrolls down this page is navigation.
            if "btn-secondary" in node.classes and href.startswith("#"):
                return ""
            return f"[{text.strip()}]({urljoin(self.url, href)})"
        return text

    # Blocks.

    def add(self, text):
        text = text.strip()
        if text:
            self.blocks.append(text)

    def heading(self, level, text):
        self.level = level
        if self.number:
            text, self.number = f"{self.number}. {text}", None
        # One level down: the page's title is the only top-level heading.
        self.add("#" * (level + 1) + " " + text)
        if self.eyebrow:
            self.add(self.eyebrow)
            self.eyebrow = None

    def flush(self):
        """An eyebrow or number with no heading after it is ordinary text."""
        for text in (self.number, self.eyebrow):
            self.add(text or "")
        self.number = self.eyebrow = None

    def walk(self, node):
        for child in node.children:
            if isinstance(child, str):
                if child.strip():
                    raise PageError(f"text outside a paragraph: {child.strip()[:60]!r}")
            elif not skipped(child):
                self.block(child)

    def block(self, node):
        tag = node.tag
        if tag in HEADINGS:
            self.heading(int(tag[1]), self.inline(node).strip())
            return
        if tag == "p" and "eyebrow" in node.classes:
            self.flush()
            self.eyebrow = self.inline(node).strip()
            return
        if tag == "p" and "trace-n" in node.classes:
            self.flush()
            self.number = str(int(node.text()))
            return
        if tag in CONTAINERS and "fact" not in node.classes and "window-bar" not in node.classes:
            self.walk(node)
            return

        self.flush()
        if tag == "p" or "window-bar" in node.classes or tag == "a":
            self.add(self.inline_tag(node) if tag == "a" else self.inline(node))
        elif "fact" in node.classes:
            parts = [self.inline_tag(c).strip() for c in node.children if isinstance(c, Node)]
            self.list_item("- ", ": ".join(parts))
        elif tag in {"ul", "ol"}:
            items = [c for c in node.children if isinstance(c, Node)]
            lines = [
                (f"{n}. " if tag == "ol" else "- ") + self.inline(item).strip()
                for n, item in enumerate(items, 1)
            ]
            self.add("\n".join(lines))
        elif tag == "dl":
            self.definitions(node)
        elif tag == "table":
            self.table(node)
        elif tag == "pre":
            self.add("```\n" + node.text().strip("\n") + "\n```")
        elif tag == "form":
            self.add(f"The form itself is on the web page: {self.url}#contact")
        else:
            raise PageError(f"<{tag}> is new to this script: teach it what to write")

    def list_item(self, marker, text):
        """Neighbouring items share one list."""
        if self.blocks and self.blocks[-1].startswith(marker):
            self.blocks[-1] += "\n" + marker + text
        else:
            self.add(marker + text)

    def definitions(self, node):
        """Short values make a list; values with their own paragraphs, headings."""
        level = self.level + 1
        rows = [(r, d) for r in node.children if isinstance(r, Node) for d in r.find_all("dd")]
        for row, value in rows:
            term = next(row.find_all("dt"))
            spans = [self.inline(s).strip() for s in term.find_all("span")]
            name = ": ".join(spans) if spans else self.inline(term).strip()
            if next(value.find_all("p"), None):
                self.heading(level, name)
                self.walk(value)
            else:
                self.list_item("- ", f"**{name}**: {self.inline(value).strip()}")

    def table(self, node):
        for caption in node.find_all("caption"):
            self.add(self.inline(caption))
        rows = [
            [
                self.inline(cell).strip().replace("|", "\\|")
                for cell in row.children
                if isinstance(cell, Node)
            ]
            for row in node.find_all("tr")
        ]
        if len({len(row) for row in rows}) != 1:
            raise PageError(f"table rows differ in length, starting {rows[0]}")
        rows.insert(1, ["---"] * len(rows[0]))
        self.add("\n".join("| " + " | ".join(row) + " |" for row in rows))

    def result(self, node):
        self.walk(node)
        self.flush()
        return "\n\n".join(self.blocks)


def front_matter(source):
    match = re.match(r"---\n(.*?)^---\n", source, re.S | re.M)
    return (match.group(1), source[match.end():]) if match else ("", source)


def convert(page, copy):
    source = (ROOT / page).read_text(encoding="utf-8")
    link = f'<link rel="alternate" type="text/markdown" href="/{copy}">'
    if link not in source:
        raise PageError(f"add this line to its head: {link}")
    return page_text(source, page)


def page_text(source, page):
    """The page's title, its address and its content as Markdown."""
    source = front_matter(source)[1]
    url = urljoin(SITE, re.sub(r"index\.html$", "", page))
    # Jekyll fills in the shared parts later; nothing in <main> may depend on it.
    main = re.search(r"<main\b.*</main>", source, re.S)
    if not main:
        raise PageError("no <main> element")
    if re.search(r"\{%|\{\{", main.group()):
        raise PageError("Liquid tags inside <main>, which this script cannot fill in")
    title = squash(next(Tree(source).root.find_all("title")).text()).strip()
    return title, url, Converter(url).result(Tree(main.group()).root)


def company_lines():
    """The company details and trademark notice, from the shared footer."""
    source = (ROOT / "_includes/footer.html").read_text(encoding="utf-8")
    lines = [
        Converter(SITE).inline(p).strip()
        for p in Tree(re.sub(r"\{%.*?%\}", "", source, flags=re.S)).root.find_all("p")
        if p.classes & {"footer-company", "tm-notice"}
    ]
    if len(lines) != 2:
        raise PageError("expected footer-company and tm-notice paragraphs")
    return "\n\n".join(lines)


def outputs():
    """Every file this script owns, with what it should contain."""
    listed = {page for page, _ in PAGES}
    for path in sorted(ROOT.rglob("*.html")):
        page = path.relative_to(ROOT).as_posix()
        if page.startswith((".", "_", "vendor/", "node_modules/") + NOT_OURS):
            continue
        meta = front_matter(path.read_text(encoding="utf-8"))[0]
        if "last_modified_at:" in meta and page not in listed:
            raise PageError(f"{page} has no Markdown copy: add it to PAGES in {COMMAND.split()[1]}")

    files, sections = {}, []
    try:
        page = "_includes/footer.html"
        company = company_lines()
        for page, copy in PAGES:
            title, url, body = convert(page, copy)
            section = f"# {title}\n\nWeb page: {url}\n\n{body}"
            sections.append(section)
            files[copy] = f"{section}\n\n---\n\n{company}\n"
    except PageError as error:
        raise PageError(f"{page}: {error}") from None
    intro = (
        "# statisfying: the main pages in full\n\n"
        f"The text of the main pages of {SITE} in one file. "
        f"For a short summary with links, see {SITE}llms.txt"
    )
    files[FULL] = "\n\n---\n\n".join([intro, *sections, company]) + "\n"
    return files


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--check", action="store_true", help="write nothing; fail if a copy is out of date")
    check = parser.parse_args().check

    try:
        files = outputs()
    except PageError as error:
        sys.exit(f"::error::{error}" if check else f"Error: {error}")

    stray = {p.relative_to(ROOT).as_posix() for p in ROOT.glob("markdown/*")} - set(files)
    problems = [f"{name}: no page in PAGES produces this file, so delete it" for name in sorted(stray)]
    for name, content in files.items():
        path = ROOT / name
        if path.exists() and path.read_text(encoding="utf-8") == content:
            continue
        if check:
            problems.append(f"{name}: does not match its page. Run {COMMAND} and commit the result")
        else:
            path.parent.mkdir(exist_ok=True)
            path.write_text(content, encoding="utf-8")
            print(f"Wrote {name}")
    if problems:
        prefix = "::error::" if check else "Error: "
        sys.exit("\n".join(prefix + problem for problem in problems))
    print(f"{len(files)} files match their pages.")


if __name__ == "__main__":
    main()

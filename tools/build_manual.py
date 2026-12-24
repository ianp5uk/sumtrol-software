#!/usr/bin/env python3
"""
build_manual.py - turns the Blighter Restrictor user manual into a web page.

Purpose: reads  blighter-restrictor/user-manual/User_Manual.md  and writes
index.html beside it, in the same style as the rest of the site.  The header
and footer are copied from the technical page, so they always match.

Needs one Ubuntu package:   sudo apt install python3-markdown-it
Run from anywhere:          python3 tools/build_manual.py
It lists any picture that is missing from assets/img/.
"""
import html
import re
import sys
from pathlib import Path

from markdown_it import MarkdownIt

ROOT = Path(__file__).resolve().parent.parent
PAGE = ROOT / "blighter-restrictor" / "user-manual"
SHELL = ROOT / "blighter-restrictor" / "technical" / "index.html"
IMG = ROOT / "assets" / "img"
URL = "https://software.sumtrol.uk/blighter-restrictor/user-manual/"
TITLE = "Blighter Restrictor: user manual"
SUMMARY = "How to install and use Blighter Restrictor on Windows and Ubuntu."


def slug(text, used):
    """Heading text -> address of that heading (#add-a-child), as GitHub does it."""
    base = re.sub(r"[^\w\- ]", "", text.lower()).strip().replace(" ", "-") or "section"
    name, n = base, 1
    while name in used:
        name, n = f"{base}-{n}", n + 1
    used.add(name)
    return name


def headings(tokens):
    """Give headings an id and tidy levels (no gaps); return the contents list."""
    toc, stack, used = [], [], set()
    for i, tok in enumerate(tokens):
        if tok.type != "heading_open":
            continue
        level = int(tok.tag[1])
        while stack and stack[-1] >= level:
            stack.pop()
        stack.append(level)
        tag = f"h{min(len(stack) + 1, 6)}"          # h1 is the page title
        text = "".join(c.content for c in tokens[i + 1].children if c.type in ("text", "code_inline"))
        tok.tag = tokens[i + 2].tag = tag
        tok.attrSet("id", slug(text, used))
        if tag in ("h2", "h3"):
            toc.append((tag, tok.attrGet("id"), text.rstrip(":")))
    return toc


def picture(match, missing):
    """An <img> line -> a framed picture taken from assets/img/."""
    def attr(name):
        m = re.search(rf'\b{name}\s*=\s*(?:"([^"]*)"|([^\s">]+))', match[0])
        return (m[1] or m[2] or "") if m else ""
    src = Path(attr("src")).name
    if not (IMG / src).is_file():
        missing.append(src)
    width = f' width="{attr("width")}"' if attr("width") else ""
    return (f'<figure class="shot"><img src="../../assets/img/{src}" '
            f'alt="{attr("alt")}"{width} loading="lazy"></figure>')


def main():
    text = (PAGE / "User_Manual.md").read_text(encoding="utf-8")
    text = re.sub(r"\A\s*<!--.*?-->\s*", "", text, flags=re.S)
    # First heading and the line in *...* under it become the page's title block.
    top = re.match(r"# (.+)\n+(?:\*(.+)\*\n)?", text)
    if not top:
        sys.exit("The manual must start with a '# Title' line.")
    md = MarkdownIt("commonmark", {"html": True}).enable("table")
    tokens = md.parse(text[top.end():])
    toc, missing = headings(tokens), []
    body = md.renderer.render(tokens, md.options, {})
    body = re.sub(r"<img\b[^>]*>", lambda m: picture(m, missing), body)
    # A picture between two numbered steps belongs to the step above it.
    body = re.sub(r"</li>\n</ol>\n(<figure.*?</figure>)\n+<ol start=\"\d+\">", r"\1</li>", body)
    body = body.replace("<table>", '<div class="table-wrap"><table>').replace("</table>", "</table></div>")
    sub = {"h2": "", "h3": ' class="sub"'}
    links = "".join(f'<li{sub[tag]}><a href="#{i}">{html.escape(t)}</a></li>\n' for tag, i, t in toc)

    shell = SHELL.read_text(encoding="utf-8")
    old_title = re.search(r"<title>(.*?)</title>", shell)[1]
    old_summary = re.search(r'name="description" content="(.*?)"', shell)[1]
    head, rest = shell.split('<main id="main">')
    foot = rest.split("</main>")[1]
    head = re.sub(r"<!--.*?-->", "<!--\n  blighter-restrictor/user-manual/index.html - Blighter Restrictor user manual.\n"
                  "  MADE BY tools/build_manual.py from User_Manual.md: edit that file, not this one.\n-->",
                  head, count=1, flags=re.S)
    head = (head.replace(old_title, TITLE).replace(old_summary, SUMMARY)
                .replace("https://software.sumtrol.uk/blighter-restrictor/technical/", URL))
    page = f"""{head}<main id="main">
<div class="wrap">
<p class="crumbs"><a href="../../">Apps</a> / <a href="../">Blighter Restrictor</a> / <a href="../documentation/">Documentation</a> / User manual</p>
<div class="app-hero"><img class="app-icon" src="../../assets/img/blighter-icon.svg" alt="" width="80" height="80">
<div><h1>{html.escape(top[1])}</h1><p class="meta">{html.escape(top[2] or "User manual")}</p></div></div>
<div class="layout">
<nav class="toc" aria-label="On this page"><p>On this page</p><ol>
{links}</ol></nav>
<div class="content manual">
{body}<p class="tech-link"><a href="../documentation/">Back to Documentation</a></p>
</div></div></div>
</main>{foot}"""
    (PAGE / "index.html").write_text(page, encoding="utf-8")
    print("Written:", PAGE / "index.html")
    if missing:
        print("Missing from assets/img/:", ", ".join(dict.fromkeys(missing)))


if __name__ == "__main__":
    main()

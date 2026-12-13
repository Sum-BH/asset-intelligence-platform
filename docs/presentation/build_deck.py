#!/usr/bin/env python3
"""Build the standalone local deck from source/.

    python docs/presentation/build_deck.py

Reads `source/deck.json` (slide order + the ten section descriptions),
`source/deck.css` and `source/slides/<id>.html`, and writes two files beside
them:

  deck.html         one self-contained page, all slides stacked, CSS inlined,
                    scaled to the browser window. No server, no build step for
                    the reader -- they just open it.
  speaker-notes.md  each slide's <aside>, grouped by section. The asides are
                    stripped from deck.html rather than merely hidden, so the
                    visual page carries no note text at all.

Standard library only, deliberately: this has to keep working from a bare
checkout with no environment set up, which is the whole point of a committed
build script. Writes LF endings on every platform so the output does not churn
between Windows and WSL.

Slide fragments are `<section>` elements, not standalone pages -- see
source/slides/. Edit those, never deck.html.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "source"

FONTS = (
    "https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;500;600;700"
    "&family=Inter:wght@400;600&family=JetBrains+Mono:wght@400;700&display=swap"
)

# Chrome for the local stacked view only. The published deck renders one slide
# at a time and supplies its own frame, so none of this belongs in deck.css.
VIEWER_CSS = """/* ---- local standalone viewer chrome (not part of the published deck) ---- */
html{background:#20242B;}
body{margin:0;padding:40px 0 80px;font-family:'Inter',Arial,sans-serif;}
.slot{position:relative;overflow:hidden;margin:0 auto;background:#F7F6F2;box-shadow:0 14px 44px rgba(0,0,0,.45);}
.stage{width:1920px;height:1080px;transform-origin:top left;}
section>aside{display:none;}
section>*{animation:none !important;}
.caption{max-width:1920px;margin:12px auto 44px;text-align:center;font-size:15px;letter-spacing:2px;text-transform:uppercase;color:#79828F;}
.divider{max-width:1920px;margin:36px auto 18px;text-align:center;font-size:17px;color:#AEBBC9;font-weight:600;}
.topbar{text-align:center;color:#AEBBC9;font-size:15px;margin:0 0 36px;line-height:1.7;}
.topbar b{color:#F7F6F2;font-size:19px;}
.topbar a{color:#E07A3F;}"""

# Downscales every slide to the viewport width, keeping the 1920x1080 geometry
# the slides are authored against.
VIEWER_JS = """function fit(){
  var s = Math.min(1, (document.documentElement.clientWidth - 64) / 1920);
  var slots = document.querySelectorAll('.slot');
  for (var i = 0; i < slots.length; i++) {
    slots[i].style.width  = (1920 * s) + 'px';
    slots[i].style.height = (1080 * s) + 'px';
    slots[i].firstElementChild.style.transform = 'scale(' + s + ')';
  }
  var w = (1920 * s) + 'px';
  var caps = document.querySelectorAll('.caption, .divider, .topbar');
  for (var j = 0; j < caps.length; j++) caps[j].style.maxWidth = w;
}
window.addEventListener('resize', fit);
fit();"""

NOTES_PREAMBLE = """# Speaker notes

One entry per slide, in presentation order. These are the `<aside>` notes
embedded in each slide file — what to emphasise, what to concede, and which
figure to lead with. They are not shown on the slide itself.
"""

ASIDE_RE = re.compile(r"[ \t]*<aside>.*?</aside>[ \t]*\n?", re.S)
SECTION_OPEN_RE = re.compile(r"^<section\b[^>]*>", re.M)
HEADING_RE = re.compile(r"<(h1|h2)\b[^>]*>(.*?)</\1>", re.S)
TAG_RE = re.compile(r"<[^>]+>")


def plain(html: str) -> str:
    """Heading markup -> one line of readable text, for the notes file."""
    text = re.sub(r"<br\s*/?>", " ", html)
    text = TAG_RE.sub("", text)
    return re.sub(r"\s+", " ", text).strip()


def slide_title(body: str, slide_id: str) -> str:
    m = HEADING_RE.search(body)
    return plain(m.group(2)) if m else slide_id


def load_slide(slide_id: str) -> str:
    path = SRC / "slides" / f"{slide_id}.html"
    if not path.exists():
        sys.exit(f"missing slide: {path}")
    return path.read_text(encoding="utf-8")


def aside_of(body: str, slide_id: str) -> str:
    m = re.search(r"<aside>(.*?)</aside>", body, re.S)
    if not m:
        return f"_(no speaker note on `{slide_id}`)_"
    return plain(m.group(1))


def build() -> int:
    deck = json.loads((SRC / "deck.json").read_text(encoding="utf-8"))
    title = deck["title"]
    order = deck["order"]
    total = len(order)

    # section start id -> description, so a divider can be emitted in document
    # order rather than by index range (ranges silently rot when slides split).
    divider_at = {s["start"]: s["description"] for s in deck["sections"].values()}
    unknown = sorted(set(divider_at) - set(order))
    if unknown:
        sys.exit(f"deck.json names section starts that are not in order: {unknown}")
    if len(set(order)) != total:
        dupes = sorted({i for i in order if order.count(i) > 1})
        sys.exit(f"duplicate ids in deck.json order: {dupes}")

    css = (SRC / "deck.css").read_text(encoding="utf-8").rstrip("\n")

    out: list[str] = [
        "<!DOCTYPE html>",
        '<html lang="en">',
        "<head>",
        '<meta charset="utf-8">',
        f"<title>{title}</title>",
        '<link rel="preconnect" href="https://fonts.googleapis.com">',
        '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>',
        f'<link href="{FONTS}" rel="stylesheet">',
        "<style>",
        "/* ---- deck.css, verbatim from source/deck.css ---- */",
        css,
        "",
        VIEWER_CSS,
        "</style>",
        "</head>",
        "<body>",
        f'<p class="topbar"><b>{title}</b><br>',
        f"{total} slides · local standalone copy · speaker notes are in "
        "<code>speaker-notes.md</code></p>",
    ]

    notes: list[str] = [NOTES_PREAMBLE]
    current_section: str | None = None

    for n, slide_id in enumerate(order, start=1):
        body = load_slide(slide_id)

        if slide_id in divider_at:
            current_section = divider_at[slide_id]
            out.append(f'<p class="divider">{current_section}</p>')
            notes.append(f"\n## Section — {current_section}\n")

        open_tag = SECTION_OPEN_RE.search(body)
        if not open_tag:
            sys.exit(f"{slide_id}.html does not start with a <section> element")

        # Strip the aside entirely: the visual page should not carry note text,
        # not even hidden, since deck.html is the copy people are handed.
        visual = ASIDE_RE.sub("", body).rstrip("\n")

        # The fragment's own </section> closes the line that the wrapper divs
        # close too, so they share a line exactly as the published deck has it.
        inner = visual[open_tag.end() :].lstrip("\n")
        out.append(
            f'<div class="slot" id="s-{slide_id}"><div class="stage">'
            f"{open_tag.group(0)}"
        )
        out.append(inner + "</div></div>")
        out.append(f'<p class="caption">{n} / {total} &nbsp;·&nbsp; {slide_id}</p>')

        notes.append(f"**{n}. {slide_title(body, slide_id)}** (`{slide_id}`)\n")
        notes.append(f"{aside_of(body, slide_id)}\n")

    out += ["<script>", VIEWER_JS, "</script>", "</body>", "</html>"]

    html_path = HERE / "deck.html"
    notes_path = HERE / "speaker-notes.md"
    html_path.write_text("\n".join(out) + "\n", encoding="utf-8", newline="\n")
    notes_path.write_text("\n".join(notes) + "\n", encoding="utf-8", newline="\n")

    print(f"deck.html        {html_path.stat().st_size / 1024:7.1f} KB  {total} slides")
    print(f"speaker-notes.md {notes_path.stat().st_size / 1024:7.1f} KB")
    return 0


if __name__ == "__main__":
    raise SystemExit(build())

#!/usr/bin/env python3
"""Estimate the rendered height of each slide, to catch content clipped off it.

    python docs/presentation/measure_slides.py              # all slides
    python docs/presentation/measure_slides.py p1-honest    # just these

A slide is 1920x1080 with 128px padding, so the usable box is 1664x824. Anything
past 824px is simply cut off the bottom, and nothing in a browser warns you --
which is how 28 of the first 42 slides came to overflow, 13 of them badly, before
this was written. The check flags anything over **800px**, keeping 24px in hand
for font-metric error.

How it works: parse the fragment, walk the element tree, and for each element
estimate wrapped line count from character count and an average glyph width,
then multiply by the font size and line height that `source/deck.css` actually
sets for that element and class. Flex rows (`.cards`, `.split`, `.statrow`,
`.pills`, `.step`) take their tallest column; everything else sums.

**It is an estimate, not a renderer.** It assumes average glyph width, so a line
of capitals or of digits runs wider than it predicts, and it cannot know about a
font that failed to load. Validated against hand arithmetic on ten slides that
were measured and fixed by hand: estimates landed within a line of the real
height on all ten. Treat a result in the 780-824 band as "look at it", not as a
pass, and treat anything over 824 as definitely broken.

Standard library only, so it runs from a bare checkout.
"""

from __future__ import annotations

import glob
import math
import os
import sys
from html.parser import HTMLParser

# Average glyph width as a fraction of font size, measured from the two
# families deck.css uses. Space Grotesk is the display face (h1/h2/h3, stats),
# Inter is the body face.
GLYPH_GROTESK = 0.55
GLYPH_INTER = 0.51

USABLE_WIDTH = 1664  # 1920 - 2 * 128 padding
USABLE_HEIGHT = 824  # 1080 - 2 * 128 padding
FLAG_OVER = 800  # 824 less a margin for font-metric error

INLINE_TAGS = {"#text", "b", "i", "span", "em", "strong", "code", "a"}
VOID_TAGS = ("br", "hr")


def wrapped_lines(text, width, font_size, glyph=GLYPH_INTER, letter_spacing=0):
    """How many lines this text takes at this width. Minimum 1 if non-empty."""
    text = text.strip()
    if not text:
        return 0
    per_line = max(1, int(width / (font_size * glyph + letter_spacing)))
    return max(1, math.ceil(len(text) / per_line))


class Node:
    def __init__(self, tag, cls="", attrs=None, text=""):
        self.tag = tag
        self.cls = cls
        self.attrs = attrs or {}
        self.kids = []
        self.text = text


class FragmentParser(HTMLParser):
    """Builds a tree from a slide fragment. <br> and <hr> never nest."""

    def __init__(self):
        super().__init__()
        self.root = Node("root")
        self.stack = [self.root]

    def handle_starttag(self, tag, attrs):
        attr_map = dict(attrs)
        node = Node(tag, attr_map.get("class", ""), attr_map)
        self.stack[-1].kids.append(node)
        if tag not in VOID_TAGS:
            self.stack.append(node)

    def handle_endtag(self, tag):
        if tag in VOID_TAGS:
            return
        if len(self.stack) > 1:
            self.stack.pop()

    def handle_data(self, data):
        if data.strip():
            self.stack[-1].kids.append(Node("#text", text=data))


def line_segments(node):
    """Text of a node split at every <br>, since each forces a new line."""
    out = [""]
    for kid in node.kids:
        if kid.tag == "br":
            out.append("")
        elif kid.tag == "#text":
            out[-1] += kid.text
        elif kid.tag in INLINE_TAGS:
            sub = line_segments(kid)
            out[-1] += sub[0]
            out.extend(sub[1:])
    return out


def text_of(node):
    return " ".join(s for s in line_segments(node) if s.strip())


def _table_height(node, width):
    rows = [
        [k for k in tr.kids if k.tag in ("td", "th")] for tr in node.kids if tr.tag == "tr"
    ]
    n_cols = max((len(r) for r in rows), default=1)

    # Honour explicit width="NN%" on the header row; share the rest evenly.
    col_widths = [None] * n_cols
    for row in rows:
        for i, cell in enumerate(row):
            pct = cell.attrs.get("width")
            if pct and col_widths[i] is None:
                col_widths[i] = width * float(pct.strip("%")) / 100
    col_widths = [w if w else width / n_cols for w in col_widths]

    total = 0.0
    for row in rows:
        tallest = 0
        for i, cell in enumerate(row):
            lines = sum(
                wrapped_lines(s, col_widths[i] - 32, 24)
                for s in line_segments(cell)
                if s.strip()
            )
            tallest = max(tallest, lines)
        total += max(1, tallest) * 24 * 1.3 + 18  # 24px/1.3 type + 9px*2 padding
    return total


def height(node, width):  # noqa: PLR0911, PLR0912 -- one branch per deck.css rule
    """Estimated rendered height of a node at a given available width."""
    cls = node.cls or ""

    if node.tag in ("aside", "#text") or "grow" in cls:
        return 0  # asides are speaker notes; .grow is a flex spacer
    if node.tag == "hr":
        return 39

    # --- single-purpose classes, each matching a rule in deck.css ---
    if "footer" in cls:
        return 30 + wrapped_lines(text_of(node), width, 23) * 23 * 1.45
    if "eyebrow" in cls:
        return wrapped_lines(text_of(node), width, 24, GLYPH_INTER, 3) * 24 * 1.2 + 30
    if "bignum" in cls:
        return wrapped_lines(text_of(node), width, 150, GLYPH_GROTESK) * 150 + 20
    if cls == "stat":
        return wrapped_lines(text_of(node), width, 78, GLYPH_GROTESK) * 78 + 12
    if "statlabel" in cls:
        return wrapped_lines(text_of(node), width, 24) * 24 * 1.4
    if "stepnum" in cls:
        return 26 * 1.4
    if "tagline" in cls:
        return wrapped_lines(text_of(node), width, 22, GLYPH_INTER, 2) * 22 * 1.2 + 14
    if "lead" in cls:
        return wrapped_lines(text_of(node), width, 40) * 40 * 1.4 + 28
    if "quote" in cls:
        return wrapped_lines(text_of(node), width, 50, GLYPH_GROTESK) * 50 * 1.28 + 30
    if "pill" in cls:
        return 23 * 1.2 + 18

    # --- headings ---
    if node.tag == "h1":
        return wrapped_lines(text_of(node), width, 120, GLYPH_GROTESK) * 120 * 1.04
    if node.tag == "h2":
        return wrapped_lines(text_of(node), width, 68, GLYPH_GROTESK) * 68 * 1.12 + 36
    if node.tag == "h3":
        context = node.attrs.get("_in")
        font_size, margin = 32, 16
        if context == "step":
            font_size, margin = 30, 8
        elif context == "flag":
            margin = 10
        elif context == "card":
            margin = 14
        lines = wrapped_lines(text_of(node), width, font_size, GLYPH_GROTESK)
        return lines * font_size * 1.25 + margin

    # --- body copy: size and margin depend on the box it sits in ---
    if node.tag == "p":
        context = node.attrs.get("_in")
        small = "small" in cls
        if small:
            font_size = 24
        elif context in ("step", "card"):
            font_size = 25
        elif context == "flag":
            font_size = 26
        else:
            font_size = 28
        line_height = 1.45 if (small or context in ("step", "card", "flag")) else 1.5
        margin = 0 if context in ("step", "card", "flag", "panel") else 22
        sibling_gap = 0
        if node.attrs.get("_sib"):
            sibling_gap = 14 if context == "flag" else 18 if context == "panel" else 0
        return (
            wrapped_lines(text_of(node), width, font_size) * font_size * line_height
            + margin
            + sibling_gap
        )

    if node.tag == "table":
        return _table_height(node, width)

    # --- containers ---
    kids = [k for k in node.kids if k.tag not in ("br", "aside", "#text")]
    is_flex_row = (
        "cards" in cls or "split" in cls or "statrow" in cls or "pills" in cls or cls == "step"
    )
    padding = (
        76
        if ("card" in cls and "cards" not in cls)
        else 84
        if "panel" in cls
        else 68
        if "flag" in cls
        else 0
    )
    context = (
        "flag"
        if "flag" in cls
        else "card"
        if ("card" in cls and "cards" not in cls)
        else "panel"
        if "panel" in cls
        else "step"
        if "stepbody" in cls
        else None
    )

    # Push the box context down one level so <p>/<h3> pick the right type size,
    # and mark consecutive paragraphs so the p + p gap is counted.
    previous = None
    for kid in kids:
        if context and kid.tag in ("p", "h3") and "_in" not in kid.attrs:
            kid.attrs["_in"] = context
            if kid.tag == "p" and previous == "p":
                kid.attrs["_sib"] = "1"
        previous = kid.tag

    if is_flex_row:
        if cls == "step":
            bodies = [k for k in kids if "stepbody" in (k.cls or "")]
            return max([height(x, width - 78) for x in bodies] + [0]) + 24
        gap = 30 if "cards" in cls else 56 if "split" in cls else 36 if "statrow" in cls else 14
        count = max(1, len(kids))
        col_width = (width - gap * (count - 1)) / count
        return max([height(k, col_width) for k in kids] + [0]) + padding

    return sum(height(k, width - padding) for k in kids) + padding


def measure(path):
    parser = FragmentParser()
    with open(path, encoding="utf-8") as fh:
        parser.feed(fh.read())
    sections = [k for k in parser.root.kids if k.tag == "section"]
    if not sections:
        sys.exit(f"{path} contains no <section> element")
    return sum(height(k, USABLE_WIDTH) for k in sections[0].kids if k.tag != "aside")


def main(argv):
    slides_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "source", "slides")
    if argv:
        files = [
            os.path.join(slides_dir, a if a.endswith(".html") else a + ".html") for a in argv
        ]
    else:
        files = sorted(glob.glob(os.path.join(slides_dir, "*.html")))
    if not files:
        sys.exit(f"no slides found in {slides_dir}")

    results = [(measure(f), os.path.basename(f)) for f in files]
    for total, name in sorted(results, reverse=True):
        if total > USABLE_HEIGHT:
            state = f"CLIPPED +{total - USABLE_HEIGHT:.0f}"
        elif total > FLAG_OVER:
            state = "tight"
        else:
            state = "ok"
        print(f"{total:7.0f}  {name:<26} {state}")
    over = [r for r in results if r[0] > FLAG_OVER]
    print(
        f"--- {len(over)} of {len(results)} over {FLAG_OVER}px "
        f"(hard budget {USABLE_HEIGHT}px)"
    )
    return 1 if over else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))

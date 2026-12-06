#!/usr/bin/env python3
"""Generate the SVG graphics for the GitHub profile README.

Style: neubrutalism (thick ink borders, hard offset shadows, flat colour blocks).
Palette: Gruvbox.

Standard library only. Run from the repository root:

    python3 scripts/generate_assets.py

It rewrites every file in assets/. Edit the constants below and re-run;
do not edit the SVG files by hand.
"""
from pathlib import Path
from xml.sax.saxutils import escape

# ---- Content -------------------------------------------------------------
NAME = "Farhan Sayed"
TAGLINE = ["I build small tools that make", "networks and systems easier to see."]

# ---- Gruvbox palette -----------------------------------------------------
INK = "#1D2021"
YELLOW = "#FABD2F"
ORANGE = "#FE8019"
GREEN = "#B8BB26"
BLUE = "#83A598"
GRAY = "#A89984"
CREAM = "#EBDBB2"
LIGHT = "#FBF1C7"

# Fonts must already be on the viewer's device: GitHub shows SVGs as images,
# and images cannot load web fonts.
HEAVY = "'Arial Black', 'Helvetica Neue', Helvetica, Arial, sans-serif"
SANS = "'Helvetica Neue', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, 'Liberation Mono', monospace"

STROKE = 4


def block(x, y, w, h, fill, shadow=8, stroke=STROKE):
    """A flat block with a thick border and a hard offset shadow."""
    return (
        f'<rect x="{x + shadow}" y="{y + shadow}" width="{w}" height="{h}" fill="{INK}"/>'
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" '
        f'stroke="{INK}" stroke-width="{stroke}"/>'
    )


def text(x, y, body, family, size, weight, anchor="start", spacing=0):
    extra = f' letter-spacing="{spacing}"' if spacing else ""
    return (
        f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" '
        f'font-weight="{weight}" fill="{INK}" text-anchor="{anchor}"{extra}>'
        f"{escape(body)}</text>"
    )


def frame(w, h, fill):
    return (f'<rect x="2" y="2" width="{w - 4}" height="{h - 4}" fill="{fill}" '
            f'stroke="{INK}" stroke-width="{STROKE}"/>')


def svg(width, height, title, body):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" role="img" aria-label="{escape(title)}">'
        f"<title>{escape(title)}</title>{body}</svg>\n"
    )


# Bars used as the visual motif: (x offset, width, colour). They read as
# connections starting and ending over time.
MOTIF = [(0, 70, ORANGE), (40, 190, GREEN), (110, 110, BLUE), (150, 96, LIGHT), (20, 150, ORANGE)]


def banner():
    w, h = 840, 232
    out = [frame(w, h, YELLOW)]
    out.append(block(36, 34, 470, 156, LIGHT, shadow=10))
    out.append(text(60, 96, NAME, HEAVY, 42, 900))
    out.append(f'<rect x="60" y="110" width="200" height="6" fill="{ORANGE}" '
               f'stroke="{INK}" stroke-width="2"/>')
    for i, line in enumerate(TAGLINE):
        out.append(text(60, 144 + i * 22, line, SANS, 15, 700))
    for i, (dx, bw, fill) in enumerate(MOTIF):
        out.append(block(556 + dx, 36 + i * 32, bw, 20, fill, shadow=5, stroke=3))
    return svg(w, h, f"{NAME}. {' '.join(TAGLINE)}", "".join(out))


def arrow(x, y):
    """A chunky right-pointing arrow whose tail starts at x and is centred on y."""
    pts = [(x, y - 14), (x + 30, y - 14), (x + 30, y - 30), (x + 60, y),
           (x + 30, y + 30), (x + 30, y + 14), (x, y + 14)]
    flat = " ".join(f"{px},{py}" for px, py in pts)
    return (f'<polygon points="{flat}" fill="{ORANGE}" stroke="{INK}" '
            f'stroke-width="{STROKE}" stroke-linejoin="miter"/>')


def label(body):
    return text(36, 42, body, MONO, 12, 700, spacing=2)


def slide_one():
    """One tool, one job: the library names connections, Flowreel replays them."""
    w, h = 840, 250
    out = [frame(w, h, CREAM), label("01 / 03   ONE TOOL, ONE JOB")]

    out.append(block(36, 62, 330, 150, LIGHT, shadow=6))
    out.append(text(52, 90, "AN OPEN-SOURCE LIBRARY", MONO, 12, 700, spacing=2))
    out.append(text(52, 108, "Names each connection", SANS, 12, 700))
    for i, (name, fill) in enumerate((("DNS", ORANGE), ("TLS", GREEN), ("HTTP", BLUE))):
        y = 124 + i * 26
        out.append(f'<rect x="52" y="{y + 4}" width="150" height="10" fill="{GRAY}"/>')
        out.append(f'<rect x="216" y="{y}" width="60" height="18" fill="{fill}" '
                   f'stroke="{INK}" stroke-width="2.5"/>')
        out.append(text(246, y + 13, name, MONO, 10, 700, anchor="middle"))

    out.append(arrow(384, 137))

    out.append(block(464, 62, 338, 150, LIGHT, shadow=6))
    out.append(text(480, 90, "FLOWREEL", MONO, 12, 700, spacing=2))
    out.append(text(480, 108, "Replays them in order", SANS, 12, 700))
    for i, (x, bw, fill) in enumerate(((480, 70, ORANGE), (518, 170, GREEN), (606, 110, BLUE))):
        out.append(f'<rect x="{x}" y="{124 + i * 24}" width="{bw}" height="14" fill="{fill}" '
                   f'stroke="{INK}" stroke-width="2.5"/>')
    out.append(f'<rect x="480" y="198" width="240" height="3" fill="{INK}"/>')
    out.append(block(742, 124, 40, 40, YELLOW, shadow=4, stroke=3))
    out.append(f'<polygon points="755,134 755,154 772,144" fill="{INK}"/>')

    title = ("Slide 1 of 3. One tool, one job: an open-source library names each "
             "connection, and Flowreel replays them in order.")
    return svg(w, h, title, "".join(out))


# Timeline rows in the "after" panel: (label, start x, width, colour).
FLOWS = [("DNS", 0, 34, ORANGE), ("TLS", 26, 150, GREEN), ("HTTP", 84, 96, BLUE),
         ("TLS", 150, 176, YELLOW), ("DNS", 262, 34, ORANGE)]


def slide_two():
    """Add only what is missing: a flat table becomes a timeline."""
    w, h = 840, 306
    out = [frame(w, h, CREAM), label("02 / 03   ADD ONLY WHAT IS MISSING")]

    out.append(block(36, 62, 250, 206, LIGHT, shadow=6))
    out.append(text(52, 90, "BEFORE", MONO, 12, 700, spacing=2))
    out.append(text(52, 108, "One row per connection", SANS, 12, 700))
    out.append(f'<rect x="52" y="122" width="218" height="10" fill="{INK}"/>')
    for i in range(6):
        y = 142 + i * 19
        for x, bw in ((52, 58), (118, 84), (210, 60)):
            out.append(f'<rect x="{x}" y="{y}" width="{bw}" height="9" fill="{GRAY}"/>')

    out.append(arrow(304, 165))

    out.append(block(382, 62, 420, 206, LIGHT, shadow=6))
    out.append(text(398, 90, "AFTER", MONO, 12, 700, spacing=2))
    out.append(text(398, 108, "Watch it happen, in order", SANS, 12, 700))
    x0 = 452
    for i, (name, dx, bw, fill) in enumerate(FLOWS):
        y = 124 + i * 22
        out.append(text(398, y + 12, name, MONO, 11, 700))
        out.append(f'<rect x="{x0 + dx}" y="{y}" width="{bw}" height="14" fill="{fill}" '
                   f'stroke="{INK}" stroke-width="2.5"/>')
    out.append(f'<rect x="{x0}" y="242" width="330" height="3" fill="{INK}"/>')
    for t in range(0, 331, 55):
        out.append(f'<rect x="{x0 + t}" y="242" width="3" height="9" fill="{INK}"/>')
    px = x0 + 196
    out.append(f'<rect x="{px}" y="118" width="4" height="127" fill="{INK}"/>')
    out.append(f'<polygon points="{px - 8},110 {px + 12},110 {px + 2},124" fill="{INK}"/>')

    title = ("Slide 2 of 3. Add only what is missing: a flat table with one row per "
             "connection becomes a timeline that replays the connections in order.")
    return svg(w, h, title, "".join(out))


def slide_three():
    """Nothing ships untested: change, tests, release."""
    w, h = 840, 250
    out = [frame(w, h, CREAM), label("03 / 03   NOTHING SHIPS UNTESTED")]
    stages = [(36, LIGHT, "A CHANGE", "New code is proposed"),
              (320, GREEN, "TESTS RUN", "Automatically, every time"),
              (604, ORANGE, "RELEASE", "Published to PyPI")]
    for x, fill, head, sub in stages:
        out.append(block(x, 66, 200, 140, fill, shadow=6))
        out.append(text(x + 16, 96, head, MONO, 12, 700, spacing=2))
        out.append(text(x + 16, 114, sub, SANS, 12, 700))
    out.append(arrow(251, 136))
    out.append(arrow(535, 136))

    # Stage 1: lines of code, one of them new.
    for i, (bw, fill) in enumerate(((140, GRAY), (100, GRAY), (160, ORANGE), (84, GRAY))):
        out.append(f'<rect x="52" y="{132 + i * 16}" width="{bw}" height="8" fill="{fill}"/>')
    # Stage 2: three passed checks.
    for i in range(3):
        x = 336 + i * 46
        out.append(f'<rect x="{x}" y="138" width="32" height="32" fill="{LIGHT}" '
                   f'stroke="{INK}" stroke-width="3"/>')
        out.append(f'<polyline points="{x + 7},{155} {x + 14},{162} {x + 25},{147}" fill="none" '
                   f'stroke="{INK}" stroke-width="4"/>')
    # Stage 3: a package.
    out.append(f'<rect x="620" y="138" width="56" height="44" fill="{LIGHT}" '
               f'stroke="{INK}" stroke-width="3"/>')
    out.append(f'<rect x="620" y="150" width="56" height="3" fill="{INK}"/>')
    out.append(f'<rect x="644" y="138" width="8" height="24" fill="{YELLOW}" '
               f'stroke="{INK}" stroke-width="2"/>')

    title = ("Slide 3 of 3. Nothing ships untested: a change is proposed, tests run "
             "automatically every time, and only then is a release published to PyPI.")
    return svg(w, h, title, "".join(out))


def main():
    assets = Path(__file__).resolve().parent.parent / "assets"
    assets.mkdir(exist_ok=True)
    for name, content in {"banner-v2.svg": banner(), "slide-1.svg": slide_one(), "slide-2.svg": slide_two(), "slide-3.svg": slide_three()}.items():
        (assets / name).write_text(content, encoding="utf-8")
        print(f"wrote assets/{name}")


if __name__ == "__main__":
    main()

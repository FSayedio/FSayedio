#!/usr/bin/env python3
"""Generate the SVG graphics for the GitHub profile README.

Style: neubrutalism (thick ink borders, hard offset shadows, flat colour blocks).
Palette: Gruvbox.

Standard library only. Run from the repository root:

    python3 scripts/generate_assets.py

It rewrites every file in assets/. Edit the content constants below and re-run;
do not edit the SVG files by hand.
"""
from pathlib import Path
from xml.sax.saxutils import escape

# ---- Content -------------------------------------------------------------
NAME = "Farhan Sayed"
KICKER = "HELLO. I BUILD TOOLS."
TAGLINE = ["Network analyst who builds tools", "for networks, data and automation."]
FOOTER = "UAE  /  OPEN SOURCE"
AREAS = ["NETWORKS", "AUTOMATION", "PLATFORMS", "AI TOOLING"]
TOOLKIT = [
    ("Networks", ["TCP/IP · DNS · HTTP", "Packets and flows", "Wireshark · tcpdump"]),
    ("Automation", ["Python · Bash", "pytest · ruff", "PyPI packaging"]),
    ("Platforms", ["Docker · Kubernetes", "PostgreSQL · Grafana", "Linux · GitHub CI"]),
    ("AI tooling", ["Claude Code · Codex", "Agent workflows", "Review + CI gates"]),
]
BUTTONS = [("linkedin", "LINKEDIN", 190), ("work", "EXPLORE MY WORK", 250)]

# ---- Gruvbox palette -----------------------------------------------------
INK = "#1D2021"
YELLOW = "#FABD2F"
ORANGE = "#FE8019"
GREEN = "#B8BB26"
BLUE = "#83A598"
CREAM = "#EBDBB2"
LIGHT = "#FBF1C7"
BLOCKS = [ORANGE, GREEN, BLUE, LIGHT]

# Fonts must already be on the viewer's device: GitHub shows SVGs as images,
# and images cannot load web fonts.
HEAVY = "'Arial Black', 'Helvetica Neue', Helvetica, Arial, sans-serif"
SANS = "'Helvetica Neue', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, 'Liberation Mono', monospace"

STROKE = 4


def block(x, y, w, h, fill, shadow=8):
    """A flat block with a thick border and a hard offset shadow."""
    return (
        f'<rect x="{x + shadow}" y="{y + shadow}" width="{w}" height="{h}" fill="{INK}"/>'
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" '
        f'stroke="{INK}" stroke-width="{STROKE}"/>'
    )


def text(x, y, body, family, size, weight, anchor="start", spacing=0):
    extra = f' letter-spacing="{spacing}"' if spacing else ""
    return (
        f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" '
        f'font-weight="{weight}" fill="{INK}" text-anchor="{anchor}"{extra}>'
        f"{escape(body)}</text>"
    )


def svg(width, height, title, body):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" role="img" aria-label="{escape(title)}">'
        f"<title>{escape(title)}</title>{body}</svg>\n"
    )


def banner():
    w, h = 840, 270
    out = [f'<rect x="2" y="2" width="{w - 4}" height="{h - 4}" fill="{YELLOW}" '
           f'stroke="{INK}" stroke-width="{STROKE}"/>']
    out.append(block(36, 34, 480, 176, LIGHT, shadow=10))
    out.append(text(60, 70, KICKER, MONO, 12, 700, spacing=2))
    out.append(text(60, 118, NAME, HEAVY, 42, 900))
    out.append(f'<rect x="60" y="132" width="200" height="6" fill="{ORANGE}" '
               f'stroke="{INK}" stroke-width="2"/>')
    for i, line in enumerate(TAGLINE):
        out.append(text(60, 164 + i * 22, line, SANS, 15, 700))
    for i, area in enumerate(AREAS):
        y = 34 + i * 48
        out.append(block(560, y, 236, 36, BLOCKS[i], shadow=6))
        out.append(text(576, y + 24, area, MONO, 14, 700, spacing=1))
        out.append(f'<rect x="770" y="{y + 12}" width="12" height="12" fill="{INK}"/>')
    out.append(text(38, 248, FOOTER, MONO, 12, 700, spacing=2))
    title = f"{NAME}. {' '.join(TAGLINE)} Areas: {', '.join(a.title() for a in AREAS)}."
    return svg(w, h, title, "".join(out))


def toolkit():
    w, h = 840, 236
    out = [f'<rect x="2" y="2" width="{w - 4}" height="{h - 4}" fill="{CREAM}" '
           f'stroke="{INK}" stroke-width="{STROKE}"/>']
    out.append(text(36, 42, "TOOLKIT  /  04 AREAS", MONO, 12, 700, spacing=2))
    for i, (name, lines) in enumerate(TOOLKIT):
        x = 36 + i * 197
        out.append(block(x, 62, 177, 140, BLOCKS[i], shadow=6))
        out.append(text(x + 14, 96, name, HEAVY, 17, 900))
        out.append(f'<rect x="{x + 14}" y="106" width="40" height="4" fill="{INK}"/>')
        for j, line in enumerate(lines):
            out.append(text(x + 14, 134 + j * 22, line, SANS, 13, 700))
    title = "Toolkit. " + " ".join(f"{n}: {', '.join(ls)}." for n, ls in TOOLKIT)
    return svg(w, h, title, "".join(out))


def button(label, width, fill):
    h = 54
    body = block(2, 2, width - 12, 40, fill, shadow=6)
    body += text((width - 12) / 2 + 2, 28, label, MONO, 14, 700, anchor="middle", spacing=1)
    return svg(width, h, label.title(), body)


def main():
    assets = Path(__file__).resolve().parent.parent / "assets"
    assets.mkdir(exist_ok=True)
    files = {"banner.svg": banner(), "toolkit.svg": toolkit()}
    fills = [BLUE, GREEN]
    for (slug, label, width), fill in zip(BUTTONS, fills):
        files[f"button-{slug}.svg"] = button(label, width, fill)
    for name, content in files.items():
        (assets / name).write_text(content, encoding="utf-8")
        print(f"wrote assets/{name}")


if __name__ == "__main__":
    main()

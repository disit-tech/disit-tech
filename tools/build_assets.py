"""Builds the profile's SVG assets (hero + project cards, light and dark).

Run from the repo root:  python tools/build_assets.py
Colours and type follow disit.tech (ink + coral, Archivo / Inter / IBM Plex Mono).
GitHub serves these through <img>, so web fonts never load: every font stack
falls back to fonts that ship with Windows, macOS and Linux.
"""
import re
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets"
LOGO = Path(r"D:/repo/TheSite/ClientApp/src/assets/logo_v2.svg")

DISPLAY = "Archivo, 'Segoe UI', 'Helvetica Neue', Arial, sans-serif"
BODY = "Inter, 'Segoe UI', 'Helvetica Neue', Arial, sans-serif"
MONO = "'IBM Plex Mono', SFMono-Regular, Consolas, Menlo, monospace"

THEMES = {
    "dark": dict(bg="#131316", card="#1b1b1f", card2="#242429", line="#2d2e34",
                 fg="#f4f4f5", muted="#a1a1aa", faint="#52525b", coral="#fd5f56",
                 wash="rgba(253,95,86,0.10)"),
    "light": dict(bg="#ffffff", card="#fafafa", card2="#f4f4f5", line="#e4e4e7",
                  fg="#131316", muted="#52525b", faint="#a1a1aa", coral="#cd3b1a",
                  wash="rgba(253,95,86,0.08)"),
}

logo_path = re.search(r'<path d="([^"]+)"', LOGO.read_text()).group(1)


def t(x, y, s, size, fill, family=BODY, weight=400, anchor="start", extra=""):
    return (f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" '
            f'font-weight="{weight}" fill="{fill}" text-anchor="{anchor}" {extra}>'
            f'{escape(s)}</text>')


def hero(c):
    W, H = 1200, 400
    edi = [
        ("ST", "*214*0001~"),
        ("B10", "*PRO48213*SHP7781*DISIT~"),
        ("LX", "*1~"),
        ("AT7", "*X6*NS***20261206*1430*CT~"),
        ("MS1", "*CHICAGO*IL*US~"),
        ("SE", "*6*0001~"),
    ]
    rows = []
    for i, (seg, rest) in enumerate(edi):
        y = 150 + i * 30
        rows.append(
            f'<text x="808" y="{y}" font-family="{MONO}" font-size="16">'
            f'<tspan fill="{c["coral"]}" font-weight="600">{seg}</tspan>'
            f'<tspan fill="{c["muted"]}">{escape(rest)}</tspan></text>')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="DIS IT. Software for businesses that have outgrown off-the-shelf.">
<rect width="{W}" height="{H}" rx="16" fill="{c["bg"]}"/>
<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="16" fill="none" stroke="{c["line"]}"/>
<g transform="translate(64 64) scale(1.15)"><path d="{logo_path}" fill="{c["coral"]}"/></g>
{t(64, 172, "Software for businesses", 40, c["fg"], DISPLAY, 800)}
{t(64, 220, "that have outgrown off-the-shelf.", 40, c["fg"], DISPLAY, 800)}
{t(64, 276, ".NET · Angular · freight EDI · lead-generation sites", 20, c["muted"], BODY, 500)}
{t(64, 336, "CHICAGO  ·  WARSAW", 14, c["coral"], MONO, 600, extra='letter-spacing="3"')}
<rect x="776" y="96" width="360" height="232" rx="12" fill="{c["card"]}" stroke="{c["line"]}"/>
<circle cx="800" cy="118" r="5" fill="{c["coral"]}"/><circle cx="818" cy="118" r="5" fill="{c["faint"]}"/><circle cx="836" cy="118" r="5" fill="{c["faint"]}"/>
{t(1116, 123, "214 · shipment status", 12, c["faint"], MONO, 400, "end")}
{"".join(rows)}
{t(1136, 356, "one status change → one valid 214", 13, c["faint"], MONO, 400, "end")}
</svg>'''


CARDS = [
    # slug, index, title, tag, lines, stack
    ("viral-scout", "01", "viral-scout", "MARKETING DATA",
     ["Finds the videos taking off in a niche on Shorts,",
      "Reels and TikTok, and breaks down why they work."],
     "Python · YouTube / Instagram / TikTok · live demo"),
    ("edi-x12-toolkit", "02", "edi-x12-toolkit", "FREIGHT EDI",
     ["Reads ANSI X12 freight EDI the way the standard",
      "defines it, and says why a partner would reject it."],
     "C# · .NET 8 · WebAssembly playground"),
    ("freight-dispatch-board", "03", "freight-dispatch-board", "LOGISTICS",
     ["A 204 load tender becomes a row a dispatcher works;",
      "every status change sends back its own 214."],
     ".NET 8 · Angular · EDI 204 / 214"),
    ("fmcsa-carrier-check", "04", "fmcsa-carrier-check", "LOGISTICS",
     ["Authority, insurance, safety rating and inspections",
      "for any carrier, by USDOT or MC number."],
     "Next.js 15 · FMCSA public API"),
    ("opc-ua-monitor", "05", "opc-ua-monitor", "INDUSTRIAL",
     ["Streams live plant-floor values to a dashboard and",
      "flags them the moment the connection goes stale."],
     ".NET 8 · OPC UA · SignalR · Angular"),
    ("lead-websites", "06", "lead websites + CRM", "LEAD GENERATION",
     ["Fast sites with one call to action, our own CRM",
      "and an instant alert for every new enquiry."],
     "Angular · Next.js · Telegram alerts"),
]


def card(c, idx, title, tag, lines, stack):
    W, H = 580, 210
    body = "".join(t(32, 112 + i * 26, ln, 17, c["muted"]) for i, ln in enumerate(lines))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{escape(title)}: {escape(" ".join(lines))}">
<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="14" fill="{c["card"]}" stroke="{c["line"]}"/>
<clipPath id="r"><rect width="{W}" height="{H}" rx="14"/></clipPath>
<rect x="0" y="0" width="4" height="{H}" fill="{c["coral"]}" clip-path="url(#r)"/>
{t(32, 44, idx, 14, c["coral"], MONO, 600)}
{t(64, 44, tag, 12, c["faint"], MONO, 600, extra='letter-spacing="2"')}
{t(548, 44, "→", 18, c["coral"], BODY, 600, "end")}
{t(32, 80, title, 26, c["fg"], DISPLAY, 800)}
{body}
<line x1="32" y1="160" x2="548" y2="160" stroke="{c["line"]}"/>
{t(32, 186, stack, 13, c["faint"], MONO, 500)}
</svg>'''


def main():
    OUT.mkdir(exist_ok=True)
    for name, c in THEMES.items():
        (OUT / f"hero-{name}.svg").write_text(hero(c), encoding="utf-8")
        for slug, idx, title, tag, lines, stack in CARDS:
            (OUT / f"card-{slug}-{name}.svg").write_text(
                card(c, idx, title, tag, lines, stack), encoding="utf-8")
    print("wrote", len(list(OUT.glob("*.svg"))), "svgs to", OUT)


if __name__ == "__main__":
    main()

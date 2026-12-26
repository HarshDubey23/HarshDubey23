"""Minimal now-playing bar for the profile README.

GitHub strips <audio>, so this draws a monochrome liquid-glass strip and the
README wraps it in a link to TRACK.URL. Swap the song in tools/track.py, then:
    PYTHONUTF8=1 python tools/player.py
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).parent))
import kit  # noqa: E402
from kit import MONO, REG, SEMI, svg, t  # noqa: E402
from track import ARTIST, TITLE  # noqa: E402

kit.OUT = pathlib.Path(__file__).parent.parent / "assets"

THEMES = {
    "dark": {
        "bg": "#0d1117",
        "card": "#161b22",
        "ink": "#f0f6fc",
        "muted": "#8b949e",
        "line": "rgba(240,246,252,0.08)",
        "disc": "#21262d",
        "bar": "#8b949e",
    },
    "light": {
        "bg": "#ffffff",
        "card": "#f6f8fa",
        "ink": "#1f2328",
        "muted": "#656d76",
        "line": "rgba(31,35,40,0.10)",
        "disc": "#eaeef2",
        "bar": "#656d76",
    },
}

MOTION = """<style>
  @keyframes eq { 0%,100% { transform: scaleY(.45); } 50% { transform: scaleY(1); } }
  .bar { transform-box: fill-box; transform-origin: center bottom; animation: eq 1.1s ease-in-out infinite; }
  @media (prefers-reduced-motion: reduce) { .bar { animation: none; transform: scaleY(.7); } }
</style>"""


def display_title():
    return TITLE[:1].upper() + TITLE[1:] if TITLE else TITLE


def disc(cx, cy, th):
    return (
        f'<circle cx="{cx}" cy="{cy}" r="16" fill="{th["disc"]}" stroke="{th["line"]}"/>'
        f'<circle cx="{cx}" cy="{cy}" r="5.5" fill="none" stroke="{th["muted"]}" stroke-width="1.2"/>'
        f'<circle cx="{cx}" cy="{cy}" r="1.6" fill="{th["muted"]}"/>'
    )


def bars(x, baseline, th, n=9):
    out = []
    heights = (10, 16, 8, 18, 12, 15, 9, 17, 11)
    for i in range(n):
        h = heights[i % len(heights)]
        delay = 0.08 * i
        out.append(
            f'<rect class="bar" x="{x + i * 6}" y="{baseline - h}" width="3" height="{h}" '
            f'rx="1" fill="{th["bar"]}" style="animation-delay:{delay:.2f}s"/>'
        )
    return "".join(out)


def card(theme_name, narrow=False):
    th = THEMES[theme_name]
    W, H = (720, 72) if narrow else (1280, 68)
    label = f"{display_title()}  ·  {ARTIST}"
    title = f"Now playing: {display_title()} by {ARTIST}. Listen."
    cy = H / 2
    body = [
        MOTION,
        f'<rect width="{W}" height="{H}" fill="{th["bg"]}"/>',
        f'<rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="12" fill="{th["card"]}" '
        f'stroke="{th["line"]}"/>',
        disc(28, cy, th),
        t(SEMI, label, 15 if not narrow else 14, 56, cy + 5, th["ink"], -0.01),
        bars(W - (168 if not narrow else 148), cy + 10, th, n=8 if narrow else 10),
        t(REG, "Listen ↗", 13, W - 22, cy + 5, th["muted"], 0.0, "end"),
    ]
    return svg(W, H, "".join(body), title)


if __name__ == "__main__":
    for theme in ("dark", "light"):
        kit.save(f"player-{theme}.svg", card(theme, narrow=False))
        kit.save(f"player-{theme}-narrow.svg", card(theme, narrow=True))

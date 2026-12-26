"""Animated Now Playing card for the profile README.

GitHub strips <audio>, so this draws a vinyl + equalizer SVG and the README
wraps it in a link to TRACK.URL. Swap the song in tools/track.py, then run:
    PYTHONUTF8=1 python tools/player.py
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).parent))
import kit  # noqa: E402
from kit import BLACK, MONO, REG, SEMI, svg, t  # noqa: E402
from track import ARTIST, KIND, TITLE  # noqa: E402

kit.OUT = pathlib.Path(__file__).parent.parent / "assets"

THEMES = {
    "dark": {
        "bg": "#09090b",
        "panel": "#111114",
        "ink": "#f6f6f2",
        "muted": "#b7b7c2",
        "line": "#f6f6f2",
        "acid": "#d6ff3f",
        "hot": "#ff4d8d",
        "vinyl": "#1a1a20",
        "groove": "#2a2a33",
        "shadow": "#d6ff3f",
    },
    "light": {
        "bg": "#f3efe4",
        "panel": "#fffaf0",
        "ink": "#111114",
        "muted": "#3f3f48",
        "line": "#111114",
        "acid": "#c6f000",
        "hot": "#ff2d78",
        "vinyl": "#1a1a20",
        "groove": "#2f2f38",
        "shadow": "#111114",
    },
}


def vinyl(cx, cy, r, th):
    grooves = "".join(
        f'<circle cx="{cx}" cy="{cy}" r="{r - 10 - i * 8}" fill="none" '
        f'stroke="{th["groove"]}" stroke-width="1.4"/>'
        for i in range(5)
    )
    return (
        f'<g>'
        f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{th["vinyl"]}" stroke="{th["line"]}" stroke-width="4"/>'
        f"{grooves}"
        f'<circle cx="{cx}" cy="{cy}" r="22" fill="{th["acid"]}" stroke="{th["line"]}" stroke-width="3"/>'
        f'<circle cx="{cx}" cy="{cy}" r="6" fill="{th["panel"]}"/>'
        f'<animateTransform attributeName="transform" type="rotate" '
        f'from="0 {cx} {cy}" to="360 {cx} {cy}" dur="6s" repeatCount="indefinite"/>'
        f"</g>"
    )


def bars(x, y, th, n=18, gap=8, max_h=54):
    out = []
    for i in range(n):
        bx = x + i * gap
        h1 = 12 + (i * 7) % 28
        h2 = 18 + (i * 11) % 36
        h3 = 10 + (i * 5) % 32
        color = th["acid"] if i % 3 else th["hot"]
        out.append(
            f'<rect x="{bx}" y="{y - h1}" width="5" height="{h1}" fill="{color}">'
            f'<animate attributeName="height" values="{h1};{h2};{h3};{h1}" '
            f'dur="{0.7 + (i % 5) * 0.12:.2f}s" repeatCount="indefinite"/>'
            f'<animate attributeName="y" values="{y - h1};{y - h2};{y - h3};{y - h1}" '
            f'dur="{0.7 + (i % 5) * 0.12:.2f}s" repeatCount="indefinite"/>'
            f"</rect>"
        )
    return "".join(out)


def card(theme_name, narrow=False):
    th = THEMES[theme_name]
    W, H = (720, 220) if narrow else (1280, 200)
    title = f"Now playing: {TITLE} by {ARTIST}. Click to open the coding beat."
    vx, vy, vr = (78, 110, 62) if narrow else (92, 100, 68)
    text_x = 168 if narrow else 196
    body = [
        f'<rect width="{W}" height="{H}" fill="{th["bg"]}"/>',
        f'<rect x="16" y="16" width="{W - 24}" height="{H - 24}" fill="{th["shadow"]}"/>',
        f'<rect x="8" y="8" width="{W - 24}" height="{H - 24}" fill="{th["panel"]}" '
        f'stroke="{th["line"]}" stroke-width="4"/>',
        vinyl(vx, vy, vr, th),
        t(MONO, f"NOW PLAYING  ·  {KIND}", 13, text_x, 52 if not narrow else 48, th["hot"], 0.12),
        t(BLACK, TITLE.upper(), 34 if not narrow else 26, text_x - 2, 96 if not narrow else 86, th["ink"], -0.02),
        t(SEMI, ARTIST, 18 if not narrow else 16, text_x, 126 if not narrow else 114, th["muted"]),
        t(REG, "Click to play the coding beat  →", 15, text_x, 158 if not narrow else 144, th["ink"]),
        bars(860 if not narrow else 168, 150 if not narrow else 188, th, n=16 if not narrow else 22),
    ]
    if not narrow:
        body.append(
            f'<rect x="1128" y="72" width="96" height="56" fill="{th["acid"]}" '
            f'stroke="{th["line"]}" stroke-width="4"/>'
        )
        body.append(t(BLACK, "PLAY", 22, 1176, 108, "#111114", 0.04, "middle"))
    return svg(W, H, "".join(body), title)


if __name__ == "__main__":
    for theme in ("dark", "light"):
        kit.save(f"player-{theme}.svg", card(theme, narrow=False))
        kit.save(f"player-{theme}-narrow.svg", card(theme, narrow=True))

"""Bold profile hero banners: dark and light, desktop and narrow.

Type is converted to outlines (Bricolage Grotesque, JetBrains Mono; OFL).
SMIL motion is used so the banner still animates when GitHub serves it as <img>.
Run: PYTHONUTF8=1 python tools/hero.py
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).parent))
import kit  # noqa: E402
from kit import BLACK, MONO, REG, SEMI, svg, t  # noqa: E402

kit.OUT = pathlib.Path(__file__).parent.parent / "assets"

THEMES = {
    "dark": {
        "bg": "#09090b",
        "panel": "#111114",
        "ink": "#f6f6f2",
        "muted": "#b7b7c2",
        "dim": "#7d7d8a",
        "line": "#f6f6f2",
        "acid": "#d6ff3f",
        "hot": "#ff4d8d",
        "chip": "#16161c",
        "shadow": "#d6ff3f",
    },
    "light": {
        "bg": "#f3efe4",
        "panel": "#fffaf0",
        "ink": "#111114",
        "muted": "#3f3f48",
        "dim": "#5c5c68",
        "line": "#111114",
        "acid": "#c6f000",
        "hot": "#ff2d78",
        "chip": "#fffaf0",
        "shadow": "#111114",
    },
}

CHIPS = (
    "AI AGENT SAFETY",
    "MCP TOOLING",
    "55+ UPSTREAM PRS",
    "LLM FAILURE RESEARCH",
)

TITLE = (
    "Harsh Dubey, AI and ML Systems Engineer. "
    "AI agent safety, MCP tooling, 55+ upstream open-source pull requests, "
    "and LLM failure research. Based in Delhi NCR, India."
)


def frame(w, h, th):
    return (
        f'<rect width="{w}" height="{h}" fill="{th["bg"]}"/>'
        f'<rect x="18" y="18" width="{w - 28}" height="{h - 28}" fill="{th["shadow"]}"/>'
        f'<rect x="10" y="10" width="{w - 28}" height="{h - 28}" fill="{th["panel"]}" '
        f'stroke="{th["line"]}" stroke-width="4"/>'
    )


def scanline(w, th):
    return (
        f'<rect x="10" y="10" width="{w - 28}" height="6" fill="{th["acid"]}" opacity="0.9">'
        f'<animate attributeName="y" values="10;{h_scan(w)};10" dur="5.5s" repeatCount="indefinite"/>'
        f"</rect>"
    )


def h_scan(w):
    return 500 if w > 800 else 610


def pulse_bar(x, y, w, th):
    return (
        f'<rect x="{x}" y="{y}" width="{w}" height="10" fill="{th["hot"]}">'
        f'<animate attributeName="opacity" values="1;0.35;1" dur="1.6s" repeatCount="indefinite"/>'
        f"</rect>"
    )


def live_dot(x, y, th):
    return (
        f'<circle cx="{x}" cy="{y}" r="6" fill="{th["hot"]}">'
        f'<animate attributeName="r" values="5;8;5" dur="1.2s" repeatCount="indefinite"/>'
        f"</circle>"
    )


def chips(th, x, y, labels, size=13, height=34, gap=10, pad=14):
    parts, cx = [], x
    for i, label in enumerate(labels):
        tw = MONO.width(label, size, 0.08)
        cw = tw + pad * 2
        fill = th["acid"] if i == 0 else th["chip"]
        ink = "#111114" if i == 0 else th["ink"]
        parts.append(
            f'<rect x="{cx:.1f}" y="{y}" width="{cw:.1f}" height="{height}" '
            f'fill="{fill}" stroke="{th["line"]}" stroke-width="3"/>'
        )
        parts.append(t(MONO, label, size, cx + pad, y + height * 0.68, ink, 0.08))
        cx += cw + gap
    return "".join(parts)


def desktop(theme_name):
    th = THEMES[theme_name]
    W, H = 1280, 530
    body = [
        frame(W, H, th),
        scanline(W, th),
        live_dot(48, 52, th),
        t(MONO, "LIVE  ·  AI & ML SYSTEMS ENGINEER", 15, 64, 58, th["ink"], 0.12),
        t(MONO, "DELHI NCR  ·  OPEN TO REMOTE", 14, 1228, 58, th["dim"], 0.1, "end"),
        t(BLACK, "HARSH", 118, 40, 188, th["ink"], -0.04),
        t(BLACK, "DUBEY", 118, 40, 300, th["acid"] if theme_name == "dark" else th["ink"], -0.04),
        pulse_bar(48, 322, 220, th),
        t(SEMI, "Agents don't get a wallet.", 28, 48, 368, th["ink"], -0.015),
        t(SEMI, "They get a gate.", 28, 48, 404, th["hot"], -0.015),
        t(REG, "I build the safety layer, then measure where the model actually broke.", 16, 48, 438, th["muted"]),
        chips(th, 48, 468, CHIPS, size=12, height=32, gap=10, pad=12),
        # right rail
        f'<rect x="860" y="92" width="360" height="300" fill="{th["bg"]}" stroke="{th["line"]}" stroke-width="4"/>',
        t(MONO, "RUNTIME CHECK", 13, 884, 124, th["hot"], 0.14),
        t(BLACK, "55+", 92, 880, 230, th["ink"], -0.03),
        t(MONO, "MERGED UPSTREAM PRS", 14, 884, 262, th["muted"], 0.1),
        t(BLACK, "10", 72, 884, 350, th["acid"] if theme_name == "dark" else th["ink"], -0.03),
        t(MONO, "EXTERNAL PROJECTS", 14, 884, 380, th["muted"], 0.1),
    ]
    return svg(W, H, "".join(body), TITLE)


def narrow(theme_name):
    th = THEMES[theme_name]
    W, H = 720, 640
    body = [
        frame(W, H, th),
        scanline(W, th),
        live_dot(40, 50, th),
        t(MONO, "AI & ML SYSTEMS ENGINEER", 14, 56, 56, th["ink"], 0.1),
        t(BLACK, "HARSH", 86, 32, 160, th["ink"], -0.04),
        t(BLACK, "DUBEY", 86, 32, 246, th["acid"] if theme_name == "dark" else th["ink"], -0.04),
        pulse_bar(40, 268, 180, th),
        t(SEMI, "Agents don't get a wallet.", 26, 40, 316, th["ink"], -0.015),
        t(SEMI, "They get a gate.", 26, 40, 350, th["hot"], -0.015),
        t(REG, "Delhi NCR  ·  open to remote roles", 16, 40, 386, th["muted"]),
        chips(th, 40, 412, CHIPS[:2], size=13, height=34, gap=10, pad=12),
        chips(th, 40, 458, CHIPS[2:], size=13, height=34, gap=10, pad=12),
        f'<rect x="40" y="516" width="632" height="84" fill="{th["bg"]}" stroke="{th["line"]}" stroke-width="4"/>',
        t(BLACK, "55+", 42, 60, 572, th["ink"], -0.03),
        t(MONO, "UPSTREAM PRS", 13, 168, 568, th["muted"], 0.1),
        t(BLACK, "10", 42, 400, 572, th["acid"] if theme_name == "dark" else th["ink"], -0.03),
        t(MONO, "PROJECTS", 13, 470, 568, th["muted"], 0.1),
    ]
    return svg(W, H, "".join(body), TITLE)


if __name__ == "__main__":
    for theme in ("dark", "light"):
        kit.save(f"hero-{theme}.svg", desktop(theme))
        kit.save(f"hero-{theme}-narrow.svg", narrow(theme))

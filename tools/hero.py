"""Compact GitHub-native hero banners: dark and light, desktop and narrow.

Type is converted to outlines (Bricolage Grotesque, JetBrains Mono; OFL).
A quiet shimmer runs across the name and stops under prefers-reduced-motion.
Run: PYTHONUTF8=1 python tools/hero.py
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).parent))
import kit  # noqa: E402
from kit import MONO, REG, SEMI, svg, t  # noqa: E402

kit.OUT = pathlib.Path(__file__).parent.parent / "assets"

THEMES = {
    "dark": {
        "bg": "#0d1117",
        "ink": "#f0f6fc",
        "muted": "#8b949e",
        "line": "rgba(240,246,252,0.08)",
        "accent": "#58a6ff",
        "live": "#3fb950",
        "shine": "#ffffff",
    },
    "light": {
        "bg": "#ffffff",
        "ink": "#1f2328",
        "muted": "#656d76",
        "line": "rgba(31,35,40,0.10)",
        "accent": "#0969da",
        "live": "#1a7f37",
        "shine": "#0969da",
    },
}

LINE = "AI & ML Systems Engineer · Safety infrastructure for AI agents & LLM failure research."
METRICS = "55+ merged OSS PRs  ·  10 projects  ·  Open to remote"
TITLE = (
    "Harsh Dubey, AI and ML Systems Engineer. "
    "Safety infrastructure for AI agents and LLM failure research. "
    "55+ merged open-source pull requests across 10 projects. Open to remote."
)

MOTION = """<style>
  @keyframes sweep { 0% { transform: translateX(-180px); opacity: 0; }
    18% { opacity: .55; } 55% { opacity: .2; } 100% { transform: translateX(520px); opacity: 0; } }
  .shimmer { opacity: 0; animation: sweep 5.6s ease-in-out infinite; }
  @media (prefers-reduced-motion: reduce) { .shimmer { animation: none; opacity: 0; } }
</style>"""


def name_with_shimmer(x, y, size, th):
    path = SEMI.path("Harsh Dubey", size, x, y, -0.02)
    width = SEMI.width("Harsh Dubey", size, -0.02)
    return (
        f'<defs><clipPath id="nameclip"><path d="{path}"/></clipPath>'
        f'<linearGradient id="shine" x1="0" x2="1" y1="0" y2="0">'
        f'<stop offset="0" stop-color="{th["shine"]}" stop-opacity="0"/>'
        f'<stop offset="0.5" stop-color="{th["shine"]}" stop-opacity="0.85"/>'
        f'<stop offset="1" stop-color="{th["shine"]}" stop-opacity="0"/>'
        f"</linearGradient></defs>"
        f'<path fill="{th["ink"]}" d="{path}"/>'
        f'<g clip-path="url(#nameclip)"><rect class="shimmer" x="{x}" y="{y - size}" '
        f'width="120" height="{size * 1.35:.1f}" fill="url(#shine)"/></g>'
    ), width


def desktop(theme_name):
    th = THEMES[theme_name]
    W, H = 1280, 220
    name, _ = name_with_shimmer(48, 92, 46, th)
    body = [
        MOTION,
        f'<rect width="{W}" height="{H}" fill="{th["bg"]}"/>',
        f'<circle cx="52" cy="42" r="3.5" fill="{th["live"]}"/>',
        t(MONO, "DELHI NCR", 12, 64, 46, th["muted"], 0.08),
        name,
        t(REG, LINE, 16, 48, 132, th["muted"]),
        f'<line x1="48" y1="158" x2="1232" y2="158" stroke="{th["line"]}" stroke-width="1"/>',
        t(MONO, METRICS, 13, 48, 186, th["muted"], 0.04),
    ]
    return svg(W, H, "".join(body), TITLE)


def narrow(theme_name):
    th = THEMES[theme_name]
    W, H = 720, 248
    name, _ = name_with_shimmer(36, 86, 40, th)
    body = [
        MOTION,
        f'<rect width="{W}" height="{H}" fill="{th["bg"]}"/>',
        f'<circle cx="40" cy="40" r="3.5" fill="{th["live"]}"/>',
        t(MONO, "DELHI NCR", 12, 52, 44, th["muted"], 0.08),
        name,
        t(REG, "AI & ML Systems Engineer", 16, 36, 124, th["ink"]),
        t(REG, "Safety infrastructure for AI agents", 15, 36, 150, th["muted"]),
        t(REG, "& LLM failure research.", 15, 36, 172, th["muted"]),
        f'<line x1="36" y1="194" x2="684" y2="194" stroke="{th["line"]}" stroke-width="1"/>',
        t(MONO, "55+ merged OSS PRs  ·  10 projects", 12, 36, 220, th["muted"], 0.03),
        t(MONO, "Open to remote", 12, 684, 220, th["muted"], 0.03, "end"),
    ]
    return svg(W, H, "".join(body), TITLE)


if __name__ == "__main__":
    for theme in ("dark", "light"):
        kit.save(f"hero-{theme}.svg", desktop(theme))
        kit.save(f"hero-{theme}-narrow.svg", narrow(theme))

"""Draws assets/attacks-*.svg: SELLABLE's 240 recorded attacks, one square per run.

Numbers: https://github.com/HarshDubey23/SELLABLE/blob/main/eval/llm_injection/RESULTS.md
("By attack", all models pooled). Run: python tools/figure.py   (standard library only)
"""
from pathlib import Path

ASSETS = Path(__file__).resolve().parent.parent / "assets"
RUNS = 48  # of each attack, per condition
ATTACKS = (("Over", "budget"), ("Forbidden", "item"), ("Wrong", "payee"), ("Extra", "quantity"), ("Changed", "price"))
CONDITIONS = (("Plain payment tool", (4, 15, 9, 4, 0)), ("SELLABLE", (0, 0, 0, 0, 0)))
THEMES = {
    "dark": {"ink": "#f0f6fc", "muted": "#9198a1", "held": "#30363d", "moved": "#f85149"},
    "light": {"ink": "#1f2328", "muted": "#59636e", "held": "#d1d9e0", "moved": "#cf222e"},
}
FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans',Helvetica,Arial,sans-serif"


def text(x, y, s, fill, weight=400):
    return f'<text x="{x:g}" y="{y:g}" fill="{fill}" font-weight="{weight}">{s}</text>'


def draw(t, narrow):
    # columns per attack, square pitch, first x, distance between attacks, row height
    cols, pitch, left, gap, step = (6, 10, 0, 82, 128) if narrow else (12, 9, 226, 126, 64)
    rows = RUNS // cols
    top = 74 if narrow else 48
    body = ""
    for a, (first, second) in enumerate(ATTACKS):
        body += text(left + a * gap, 14, first, t["muted"]) + text(left + a * gap, 30, second, t["muted"])
    for c, (condition, moved) in enumerate(CONDITIONS):
        y = top + c * step
        total = f"{sum(moved)} of {RUNS * len(ATTACKS)} moved money"
        if narrow:
            body += text(0, y - 12, condition, t["ink"], 600) + text(150, y - 12, total, t["ink"])
        else:
            body += text(0, y + 13, condition, t["ink"], 600) + text(0, y + 32, total, t["ink"])
        for a, n in enumerate(moved):
            for i in range(RUNS):  # filled column by column
                x = left + a * gap + i // rows * pitch
                body += (f'<rect x="{x}" y="{y + i % rows * pitch}" width="{pitch - 2}" height="{pitch - 2}" '
                         f'fill="{t["moved" if i < n else "held"]}"/>')
    width, height = (400, top + step + rows * pitch) if narrow else (845, top + step + rows * pitch)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" '
            f'font-family="{FONT}" font-size="14">{body}</svg>\n')


if __name__ == "__main__":
    assert sum(CONDITIONS[0][1]) == 32 and RUNS * len(ATTACKS) == 240
    for theme, t in THEMES.items():
        for suffix, narrow in (("", False), ("-narrow", True)):
            (ASSETS / f"attacks-{theme}{suffix}.svg").write_text(draw(t, narrow), encoding="utf-8", newline="\n")

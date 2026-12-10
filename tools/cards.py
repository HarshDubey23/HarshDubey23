"""Front-page GIF cards: each project's real recording printed into a two-ink riso card.

Run: python tools/cards.py   (needs ffmpeg and pip install cairosvg fonttools)
Sources are screen recordings of the running apps; CLIPS names each one and how it is trimmed.
"""
import pathlib
import subprocess
import tempfile

import cairosvg

from kit import BLACK, REG, SEMI, t
from sheets import ACC

HERE = pathlib.Path(__file__).parent
OUT = HERE.parent / "assets" / "cards"
SRC = HERE.parent / "assets"
OUT.mkdir(parents=True, exist_ok=True)
INK, PAPER, PAGE = "#1f1b16", "#f3ecdc", "#ffffff"
W, H, M = 690, 560, 36  # canvas, margin left for the tilt
VX, VY, VW, VH = M + 22, M + 44, 572, 322  # video window

# name, title, result line, tag, source file, ffmpeg input/trim args, filter speed, tilt (degrees)
CLIPS = [
    ("sellable", "SELLABLE", "8 of 8 attacks blocked, 0 money API calls", "LIVE RUN", "clips/sellable-gauntlet.webm", ["-ss", "3.6", "-t", "13"], 1.6, -1.2),
    ("strataiq", "STRATAIQ", "75 real rival gyms, 10,000 simulated customers", "LIVE APP", "fieldnotes/strataiq-live.gif", [], 1.0, 1.0),
    ("proctoriq", "PROCTORIQ", "Exam integrity computed in the browser", "LOCAL RUN", "clips/proctoriq-hero.webm", ["-t", "5"], 1.0, -0.9),
    ("abhed", "ABHED", "A reviewer cancels a simulated refund", "RECORDED", "fieldnotes/abhed-demo.gif", ["-stream_loop", "1"], 1.0, 1.1),
    ("repotale", "REPOTALE", "Architecture drawn from real imports", "LIVE DEMO", "fieldnotes/repotale-demo.gif", ["-stream_loop", "1"], 1.0, -1.0),
    ("saakh", "SAAKH", "A 256-byte Groth16 proof, made in the browser", "LIVE DEMO", "fieldnotes/saakh-demo.gif", ["-stream_loop", "1"], 1.0, 0.9),
]


def tape(x, y, r, colour):
    return f'<rect x="{x - 52}" y="{y - 15}" width="104" height="30" fill="{colour}" opacity=".82" transform="rotate({r} {x} {y})"/>'


def card_art(name, title, line, tag):
    a, b = ACC[name]
    x0, y0, x1, y1 = M, M, W - M - 14, H - M - 14
    bg = (f'<rect width="{W}" height="{H}" fill="{PAGE}"/>'
          f'<rect x="{x0 + 14}" y="{y0 + 14}" width="{x1 - x0}" height="{y1 - y0}" rx="8" fill="{b}" stroke="{INK}" stroke-width="3.4"/>'
          f'<rect x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}" rx="8" fill="{PAPER}" stroke="{INK}" stroke-width="3.4"/>'
          f'<rect x="{VX - 4}" y="{VY - 26}" width="{VW + 8}" height="{VH + 30}" rx="5" fill="{INK}"/>'
          + "".join(f'<circle cx="{VX + 10 + i * 16}" cy="{VY - 13}" r="4.5" fill="{c}"/>' for i, c in enumerate((a, b, PAPER)))
          + t(SEMI, tag, 11, VX + VW, VY - 9, PAPER, 0.12, "end")
          + t(BLACK, title, 38, VX + 4, VY + VH + 62, b, 0.02)  # off-register second ink
          + t(BLACK, title, 38, VX, VY + VH + 58, a, 0.02)
          + t(REG, line, 17, VX, VY + VH + 90, INK))
    fg = tape(x0 + 34, y0 + 10, -30, b) + tape(x1 - 30, y0 + 8, 22, a)
    return bg, fg


def svg(body, opaque=True):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{body}</svg>'


def build(name, title, line, tag, src, trim, speed, tilt):
    bg, fg = card_art(name, title, line, tag)
    with tempfile.TemporaryDirectory() as tmp:
        tmp = pathlib.Path(tmp)
        for part, body in (("bg", bg), ("fg", fg)):
            cairosvg.svg2png(bytestring=svg(body).encode(), write_to=str(tmp / f"{part}.png"))
        out = OUT / f"{name}.gif"
        f = (f"[1:v]setpts=PTS/{speed},fps=12,scale={VW}:{VH}:force_original_aspect_ratio=increase,crop={VW}:{VH}[v];"
             f"[0:v][v]overlay={VX}:{VY}:shortest=1[c];[c][2:v]overlay=0:0:shortest=1,"
             f"rotate={tilt}*PI/180:c={PAGE},scale=600:-1:flags=lanczos,split[p][q];"
             "[p]palettegen=max_colors=192:stats_mode=diff[pal];[q][pal]paletteuse=dither=sierra2_4a")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-i", tmp / "bg.png", *trim, "-i", SRC / src,
                        "-loop", "1", "-i", tmp / "fg.png", "-filter_complex", f, "-loop", "0", out], check=True)
        print(f"{out.name:16s} {out.stat().st_size // 1024:6d} KB")


if __name__ == "__main__":
    for c in CLIPS:
        build(*c)

"""Front-page GIF cards: each project's real recording printed into a two-ink riso card.

Run: python tools/cards.py   (needs ffmpeg and pip install cairosvg fonttools)
Sources are screen recordings of the running apps; CLIPS names each one and how it is trimmed.
"""
import math
import pathlib
import subprocess
import tempfile

import cairosvg

from kit import BLACK, REG, SEMI, t
from sheets import ACC, mix

HERE = pathlib.Path(__file__).parent
OUT = HERE.parent / "assets" / "cards"
SRC = HERE.parent / "assets"
OUT.mkdir(parents=True, exist_ok=True)
INK, PAPER, PAGE = "#1f1b16", "#f3ecdc", "#ffffff"
W, H, M, D = 690, 580, 30, 22  # canvas, margin for the lean, depth of the extruded block
VX, VY, VW, VH = M + 20, M + 42, 560, 315  # video window

# name, title, result line, tag, sticker (two lines), source, ffmpeg input/trim args, speed, lean (degrees; sign = side)
CLIPS = [
    ("sellable", "SELLABLE", "8 of 8 attacks blocked, 0 money API calls", "LIVE RUN", ("8/8", "BLOCKED"), "clips/sellable-gauntlet.webm", ["-ss", "3.6", "-t", "13"], 1.6, -1.2),
    ("strataiq", "STRATAIQ", "75 real rival gyms, 10,000 simulated customers", "LIVE APP", ("75", "RIVALS"), "fieldnotes/strataiq-live.gif", [], 1.0, 1.0),
    ("proctoriq", "PROCTORIQ", "Exam integrity computed in the browser", "LOCAL RUN", ("27 KB", "MODEL"), "clips/proctoriq-hero.webm", ["-t", "5"], 1.0, -0.9),
    ("chokebench", "CHOKEBENCH", "Verifiers find 73% of first errors, 45% of choke points", "FROM THE PAPER", ("73%", "FOUND"), "clips/chokebench-figures.mp4", [], 1.0, 1.1),
    ("reporeel", "REPOREEL", "One command: a narrated film of any repository", "ITS OWN FILM", ("npm", "0.3.0"), "clips/reporeel-film.mp4", ["-t", "40"], 4.0, -1.0),
    ("abhed", "ABHED", "A reviewer cancels a simulated refund", "RECORDED", ("68", "TESTS"), "fieldnotes/abhed-demo.gif", ["-stream_loop", "1"], 1.0, 0.9),
    ("repotale", "REPOTALE", "Architecture drawn from real imports", "LIVE DEMO", ("0", "WRONG"), "fieldnotes/repotale-demo.gif", ["-stream_loop", "1"], 1.0, -1.1),
    ("saakh", "SAAKH", "A 256-byte Groth16 proof, made in the browser", "LIVE DEMO", ("256", "BYTES"), "fieldnotes/saakh-demo.gif", ["-stream_loop", "1"], 1.0, 1.0),
]


def tape(x, y, r, colour):
    return f'<rect x="{x - 52}" y="{y - 15}" width="104" height="30" fill="{colour}" opacity=".82" transform="rotate({r} {x} {y})"/>'


def burst(cx, cy, r, colour, words):
    """A starburst sticker with the card's headline number."""
    pts = " ".join(f"{cx + (r if k % 2 == 0 else r * .78) * math.cos(k * math.pi / 14):.1f},"
                   f"{cy + (r if k % 2 == 0 else r * .78) * math.sin(k * math.pi / 14):.1f}" for k in range(28))
    big, small = words
    size = 30 if len(big) <= 3 else 22
    return (f'<g transform="rotate(-12 {cx} {cy})"><polygon points="{pts}" fill="{INK}" transform="translate(4 5)"/>'
            f'<polygon points="{pts}" fill="{colour}" stroke="{INK}" stroke-width="3"/>'
            + t(BLACK, big, size, cx, cy + size * .28, INK, 0.0, "middle")
            + t(SEMI, small, 10, cx, cy + size * .28 + 15, INK, 0.12, "middle") + "</g>")


def card_art(name, title, line, tag, sticker):
    a, b = ACC[name]
    paper = mix(a, PAPER, 0.14)  # each card printed on its own pastel stock
    x0, y0, x1, y1 = M, M, W - M - D, H - M - D
    walls = (f'<polygon points="{x1},{y0 + 8} {x1 + D},{y0 + D + 8} {x1 + D},{y1 + D} {x1},{y1}" fill="{b}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
             f'<polygon points="{x0 + 8},{y1} {x1},{y1} {x1 + D},{y1 + D} {x0 + D + 8},{y1 + D}" fill="{mix(b, INK, .72)}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>')
    bg = (f'<rect width="{W}" height="{H}" fill="{PAGE}"/>' + walls
          + f'<rect x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}" rx="8" fill="{paper}" stroke="{INK}" stroke-width="3.4"/>'
          f'<rect x="{VX - 4}" y="{VY - 26}" width="{VW + 8}" height="{VH + 30}" rx="5" fill="{INK}"/>'
          + "".join(f'<circle cx="{VX + 10 + i * 16}" cy="{VY - 13}" r="4.5" fill="{c}"/>' for i, c in enumerate((a, b, PAPER)))
          + t(SEMI, tag, 11, VX + VW, VY - 9, PAPER, 0.12, "end")
          + t(BLACK, title, 38, VX + 4, VY + VH + 60, b, 0.02)  # off-register second ink
          + t(BLACK, title, 38, VX, VY + VH + 56, a, 0.02)
          + t(REG, line, 16.5, VX, VY + VH + 88, INK))
    fg = tape(x0 + 34, y0 + 8, -30, b) + tape(x1 - 30, y0 + 6, 22, a) + burst(x1 - 58, VY + VH - 6, 50, b, sticker)
    return bg, fg


def svg(body, opaque=True):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{body}</svg>'


def lean(tilt, k=16):
    """Perspective: the edge on the tilt side recedes, so each card reads as turned in space."""
    l, r = (k, 0) if tilt < 0 else (0, k)
    return f"perspective={0}:{l}:{W}:{r}:{0}:{H - l}:{W}:{H - r}:sense=destination:interpolation=cubic"


def build(name, title, line, tag, sticker, src, trim, speed, tilt):
    bg, fg = card_art(name, title, line, tag, sticker)
    with tempfile.TemporaryDirectory() as tmp:
        tmp = pathlib.Path(tmp)
        for part, body in (("bg", bg), ("fg", fg)):
            cairosvg.svg2png(bytestring=svg(body).encode(), write_to=str(tmp / f"{part}.png"))
        out = OUT / f"{name}.gif"
        f = (f"[1:v]setpts=PTS/{speed},fps=12,scale={VW}:{VH}:force_original_aspect_ratio=increase,crop={VW}:{VH}[v];"
             f"[0:v][v]overlay={VX}:{VY}:shortest=1[c];[c][2:v]overlay=0:0:shortest=1,"
             f"rotate={tilt}*PI/180:c={PAGE},{lean(tilt)},scale=600:-1:flags=lanczos,split[p][q];"
             "[p]palettegen=max_colors=192:stats_mode=diff[pal];[q][pal]paletteuse=dither=sierra2_4a")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-i", tmp / "bg.png", *trim, "-i", SRC / src,
                        "-loop", "1", "-i", tmp / "fg.png", "-filter_complex", f, "-loop", "0", out], check=True)
        print(f"{out.name:16s} {out.stat().st_size // 1024:6d} KB")


if __name__ == "__main__":
    for c in CLIPS:
        build(*c)

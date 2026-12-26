"""Draws assets/showcase/*.svg: one dark banner per project, name on the left, a small moving picture
of what the project does on the right. The panels are dark in both GitHub themes, like posters.
Run: python tools/showcase.py
"""
from pathlib import Path

from kit import MED, MONO, SEMI, svg, t

CARDS = Path(__file__).resolve().parent.parent / "assets" / "showcase"
BG, LINE, INK, MUT = "#0c100d", "#2b342d", "#eef3e8", "#8f998e"
LIME, RED, AMB = "#c6f432", "#ff6a5c", "#f4b93e"
W, H, X = 1000, 250, 56
# under reduced motion the moving parts give way to a still frame
STYLE = ("<style>.still{display:none}"
         "@media (prefers-reduced-motion:reduce){.still{display:inline}.live{display:none}}</style>")


def panel(w, h):
    return (f'<defs><pattern id="g" width="16" height="16" patternUnits="userSpaceOnUse">'
            f'<circle cx="2" cy="2" r="1" fill="#1a221c"/></pattern></defs>'
            f'<rect width="{w}" height="{h}" rx="16" fill="{BG}"/><rect width="{w}" height="{h}" rx="16" fill="url(#g)"/>')


def label(text, x, y):
    return f'<rect x="{x}" y="{y - 6}" width="28" height="3" fill="{LIME}"/>' + t(MONO, text, 13, x + 40, y, MUT, track=0.08)


def loop(attr, values, times, dur, begin=0.0):
    return (f'<animate attributeName="{attr}" values="{values}" keyTimes="{times}" dur="{dur}s" '
            f'begin="{begin:.2f}s" repeatCount="indefinite"/>')


def sellable():
    gx, wx, wy = 760, 820, 92
    s = (f'<rect x="{gx - 3}" y="60" width="6" height="140" rx="3" fill="{LIME}"/>'
         + t(MONO, "gateway", 13, gx, 48, LIME, anchor="middle")
         + f'<rect x="{wx}" y="{wy}" width="130" height="88" rx="14" fill="#151b16" stroke="{LINE}" stroke-width="2"/>'
         + f'<path d="M{wx} {wy + 30}h130" stroke="{LINE}" stroke-width="2"/>'
         + f'<rect x="{wx + 92}" y="{wy + 40}" width="38" height="26" rx="8" fill="{LIME}"/>'
         + f'<circle cx="{wx + 111}" cy="{wy + 53}" r="4" fill="{BG}"/>'
         + t(MONO, "0 got through", 13, wx + 65, 212, LIME, anchor="middle")
         + t(MONO, "240 attacks", 13, 556, 212, MUT))
    live = still = ""
    for i in range(12):
        y, begin = 66 + (i * 37) % 120, i * 0.2
        live += (f'<circle cx="556" cy="{y}" r="5" fill="{RED}" opacity="0">'
                 + loop("cx", f"556;{gx - 9};{gx - 34}", "0;.75;1", 2.4, begin)
                 + loop("cy", f"{y};{y};{y + 24}", "0;.75;1", 2.4, begin)
                 + loop("opacity", "0;1;1;0", "0;.1;.75;1", 2.4, begin) + "</circle>")
        still += f'<circle cx="{gx - 14 - (i % 4) * 46}" cy="{y}" r="5" fill="{RED}"/>'
    return s + f'<g class="live">{live}</g><g class="still">{still}</g>'


def abhed():
    gx, stop, end = 760, 712, 848
    s = t(MONO, "one gate", 13, gx, 46, MUT, anchor="middle")
    live = still = ""
    for y, color, word, xs, times, fade in (
            (84, LIME, "allow", f"556;{end}", "0;1", ("0;1;1;0", "0;.08;.9;1")),
            (130, RED, "block", f"556;{stop};{stop}", "0;.5;1", ("0;1;1;0;0", "0;.08;.6;.72;1")),
            (176, AMB, "ask", f"556;{stop};{stop};{end}", "0;.4;.72;1", ("0;1;1;1;0", "0;.08;.4;.9;1"))):
        s += (f'<path d="M556 {y}H{end + 30}" stroke="{LINE}" stroke-width="2" stroke-dasharray="2 9" stroke-linecap="round"/>'
              + t(MONO, word, 15, 900, y + 5, color))
        token = f'<rect x="-20" y="{y - 10}" width="40" height="20" rx="6" fill="{color}"'
        live += (token + ' opacity="0">'
                 + f'<animateTransform attributeName="transform" type="translate" values="{xs.replace(";", " 0;")} 0" '
                   f'keyTimes="{times}" dur="3.6s" repeatCount="indefinite"/>'
                 + loop("opacity", *fade, 3.6) + "</rect>")
        still += token + f' transform="translate({end if word == "allow" else stop} 0)"/>'
    s += f'<rect x="{gx - 4}" y="58" width="8" height="146" rx="4" fill="{INK}"/>'
    return s + f'<g class="live">{live}</g><g class="still">{still}</g>'


def chokebench():
    xs, y = [556 + i * 54 for i in range(8)], 118
    s = (t(MONO, "reasoning steps", 13, xs[0] - 10, 74, MUT)
         + f'<path d="M{xs[0]} {y}H{xs[-1]}" stroke="{LINE}" stroke-width="2"/>')
    for i, x in enumerate(xs):
        fill, ring = ((LIME, LIME) if i < 3 else (RED, RED) if i == 3 else (BG, AMB) if i == 6 else (BG, LINE))
        s += f'<circle cx="{x}" cy="{y}" r="9" fill="{fill}" stroke="{ring}" stroke-width="2.5"/>'
    for i, color, word, share in ((3, RED, "first mistake", "73% found"), (6, AMB, "no return", "45% found")):
        s += (f'<path d="M{xs[i]} {y + 16}V{y + 34}" stroke="{color}" stroke-width="2"/>'
              + t(MONO, word, 13, xs[i] - 8, y + 56, color) + t(MONO, share, 13, xs[i] - 8, y + 76, INK))
    pulse = (f'<circle cx="{xs[0]}" cy="{y}" r="15" fill="none" stroke-width="2" stroke="{LIME}">'
             + loop("cx", f"{xs[0]};{xs[3]};{xs[3]}", "0;.6;1", 3.2)
             + loop("stroke", f"{LIME};{LIME};{RED};{RED}", "0;.58;.6;1", 3.2)
             + loop("r", "15;15;15;26", "0;.6;.62;1", 3.2)
             + loop("opacity", "0;1;1;0", "0;.08;.62;1", 3.2) + "</circle>")
    return s + f'<g class="live">{pulse}</g>'


def repotale():
    boxes = {"Source": (556, 52), "Types": (730, 52), "Core": (860, 112), "Errors": (556, 170), "Utils": (730, 170)}
    bw, bh = 100, 34
    mid = {k: (x + bw / 2, y + bh / 2) for k, (x, y) in boxes.items()}
    edges = (("Source", "Types"), ("Source", "Errors"), ("Types", "Core"), ("Types", "Utils"),
             ("Errors", "Utils"), ("Core", "Utils"))
    lines = live = ""
    for i, (a, b) in enumerate(edges):
        (x0, y0), (x1, y1) = mid[a], mid[b]
        lines += f'<path d="M{x0} {y0}L{x1} {y1}" stroke="{LINE}" stroke-width="2"/>'
        live += (f'<circle r="3.5" fill="{LIME}"><animateMotion path="M{x0} {y0}L{x1} {y1}" dur="2.4s" '
                 f'begin="{i * 0.4:.1f}s" repeatCount="indefinite"/></circle>')
    s = lines + f'<g class="live">{live}</g>'
    for name, (x, y) in boxes.items():
        stroke = LIME if name == "Core" else LINE
        s += (f'<rect x="{x}" y="{y}" width="{bw}" height="{bh}" rx="8" fill="#151b16" stroke="{stroke}" stroke-width="2"/>'
              + t(MONO, name, 14, x + bw / 2, y + 22, INK, anchor="middle"))
    return s


def card(tag, name, line, art):
    for face, text, size in ((SEMI, name, 76), (MED, line, 22)):
        assert X + face.width(text, size) <= 528, f"{text!r} runs into the picture"
    body = (STYLE + panel(W, H) + label(tag, X, 66) + t(SEMI, name, 76, X - 4, 150, INK, track=-0.015)
            + t(MED, line, 22, X, 192, MUT) + art())
    return svg(W, H, body, f"{name}: {line}")


SITES = (("Shakeout", "shakeout", "harshdubey23.github.io/shakeout"),
         ("Download More SSD", "ssd", "harshdubey23.github.io/download-more-ssd"),
         ("Keyfall", "keyfall", "harshdubey23.github.io/keyfall"),
         ("RepoTale", "repotale", "harshdubey23.github.io/RepoTale"),
         ("SELLABLE", "sellable", "sellable-mcp.vercel.app"))
HOLD, FADE = 3.0, 0.5  # seconds each site stays, seconds of crossfade


def level(i, t):
    """How visible site i is at second t of the loop: fade in, hold, fade out as the next fades in."""
    d = (t - HOLD * i) % (HOLD * len(SITES))
    return d / FADE if d < FADE else 1 if d < HOLD else max(0.0, 1 - (d - HOLD) / FADE)


def shown(i):
    cycle, start = HOLD * len(SITES), HOLD * i
    marks = sorted({0.0, cycle} | {(start + o) % cycle for o in (0, FADE, HOLD, HOLD + FADE)})
    return (f'opacity="{level(i, 0):g}"><animate attributeName="opacity" values="{";".join(f"{level(i, m):g}" for m in marks)}" '
            f'keyTimes="{";".join(f"{m / cycle:.4f}" for m in marks)}" dur="{cycle:g}s" repeatCount="indefinite"/>')


def frontend():
    """The sites I designed, one at a time in a browser frame, their names listed on the left."""
    import base64
    h, fx, fy, fw = 400, 436, 26, 508
    ih = round(fw * 476 / 762)
    sites = Path(__file__).resolve().parent.parent / "assets" / "sites"
    body = (STYLE + panel(W, h) + label("FRONTEND DESIGN", X, 66) + t(SEMI, "Frontend", 76, X - 4, 150, INK, track=-0.015)
            + t(MED, "Sites I design and build.", 22, X, 192, MUT)
            + f'<rect x="{fx}" y="{fy}" width="{fw}" height="{ih + 30}" rx="10" fill="#1a211b" stroke="{LINE}" stroke-width="2"/>'
            + "".join(f'<circle cx="{fx + 16 + k * 14}" cy="{fy + 15}" r="4" fill="{LINE}"/>' for k in range(3))
            + f'<rect x="{fx + 66}" y="{fy + 6}" width="{fw - 82}" height="18" rx="9" fill="{BG}"/>'
            + f'<clipPath id="c"><rect x="{fx}" y="{fy + 30}" width="{fw}" height="{ih}" rx="2"/></clipPath>')
    pics = urls = names = ""
    for i, (name, file, url) in enumerate(SITES):
        data = base64.b64encode((sites / f"{file}.jpg").read_bytes()).decode()
        pics += (f'<image id="s{i}" x="{fx}" y="{fy + 30}" width="{fw}" height="{ih}" '
                 f'href="data:image/jpeg;base64,{data}" ' + shown(i) + '</image>')
        urls += f'<g {shown(i)}{t(MONO, url, 11, fx + 80, fy + 19, MUT)}</g>'
        y = 236 + i * 27
        names += (t(MONO, name, 15, X + 18, y, MUT)
                  + f'<g {shown(i)}<circle cx="{X + 4}" cy="{y - 5}" r="4" fill="{LIME}"/>{t(MONO, name, 15, X + 18, y, LIME)}</g>')
    still = f'<g class="still"><use href="#s0"/>{t(MONO, SITES[0][2], 11, fx + 80, fy + 19, MUT)}</g>'
    body += f'<g clip-path="url(#c)"><g class="live">{pics}</g>{still}</g><g class="live">{urls}{names}</g>'
    return svg(W, h, body, "Frontend: sites I design and build, " + ", ".join(s[0] for s in SITES))


PROJECTS = (
    ("sellable", "AGENT PAYMENTS", "SELLABLE", "A wallet your agent can't open.", sellable),
    ("abhed", "AGENT GATEWAY", "Abhed", "Allow, block or ask a person.", abhed),
    ("chokebench", "LLM RESEARCH", "ChokeBench", "Where a wrong answer is lost.", chokebench),
    ("repotale", "DEV TOOLS", "RepoTale", "Architecture from real imports.", repotale),
)

if __name__ == "__main__":
    CARDS.mkdir(exist_ok=True)
    for file, *spec in PROJECTS:
        out = CARDS / f"{file}.svg"
        out.write_text(card(*spec), encoding="utf-8", newline="\n")
        print(out.name, out.stat().st_size, "bytes")
    # the frame is never empty and never shows two sites at full strength
    assert all(abs(sum(level(i, k / 8) for i in range(len(SITES))) - 1) < 1e-9 for k in range(int(HOLD * len(SITES) * 8)))
    out = CARDS / "frontend.svg"
    out.write_text(frontend(), encoding="utf-8", newline="\n")
    print(out.name, out.stat().st_size, "bytes")

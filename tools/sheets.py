"""Profile README drawing sheets: each project drawn as a patent-style figure.

Grammar: ink plus one accent colour per sheet; a solid line is checked, a dashed line is not yet, dash-dot is a projection line.
Every number here is copied from the artifact named in that sheet's Source line.
Each sheet ships wide (desktop) and narrow (phone) in light and dark:
assets/sheets/<name>[-narrow][-dark].svg. Run: python tools/sheets.py
"""
import math
import pathlib
import random

from kit import MED, REG, SEMI, svg, wrap
from kit import t as _t

OUT = pathlib.Path(__file__).parent.parent / "assets" / "sheets"
OUT.mkdir(parents=True, exist_ok=True)
THEMES = {"": ("#f3ecdc", "#1f1b16")}  # cream stock / warm black, like a riso zine. Light only, by choice.
DASH, CHAIN = 'stroke-dasharray="7 6"', 'stroke-dasharray="14 4 2 4"'
TOTAL = 13
# two risograph inks per sheet (main, second). The second prints a little off-register, as on a real riso.
PINK, BLUE, ORANGE, GREEN, YELLOW, TEAL, PURPLE, MINT, RED, BURG, CORAL = (
    "#ff48b0", "#0078bf", "#ff6c2f", "#00a95c", "#ffe800", "#00838a", "#765ba7", "#82d8d5", "#f15060", "#914e72", "#ff7477")
ACC = {"header": (PINK, BLUE), "sellable": (GREEN, YELLOW), "strataiq": (ORANGE, BLUE), "proctoriq": (PURPLE, MINT),
       "chokebench": (RED, YELLOW), "repotale": (TEAL, PINK), "abhed": (BURG, ORANGE), "saakh": (BLUE, CORAL),
       "fraud": (RED, TEAL), "outreach": (PINK, YELLOW), "reporeel": (GREEN, PINK), "upstream": (BLUE, YELLOW),
       "parts": (ORANGE, TEAL)}
DARK = False


def A(name):
    return ACC[name]


def mix(a, b, t):
    """t of colour a over colour b."""
    ca, cb = (int(a[i:i + 2], 16) for i in (1, 3, 5)), (int(b[i:i + 2], 16) for i in (1, 3, 5))
    return "#" + "".join(f"{round(x * t + y * (1 - t)):02x}" for x, y in zip(ca, cb))


DRAW_CSS = ("<style>.d{stroke-dasharray:1;animation:d 1.4s cubic-bezier(.16,1,.3,1) both}"
            "@keyframes d{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}"
            "@media (prefers-reduced-motion:reduce){.d{animation:none}}</style>")


class Sheet:
    def __init__(self, w, h, ink, paper, acc=(PINK, BLUE)):
        self.w, self.h, self.ink, self.paper, self.b = w, h, ink, paper, []
        self.acc, self.acc2 = acc
        self.top, self.tf = [], ""  # moving parts sit above the wobble filter so it is not re-run every frame
        self.g = self.acc  # flat ink, no gradients
        # side faces: a flat tint; top faces: halftone dots of the second ink, so solids read as printed 3D
        self.tint, self.tint2 = mix(self.acc, paper, 0.30), "url(#ht)"

    def add(self, s):
        self.b.append(s)

    def text(self, face, s, size, x, y, anchor="start", track=0.0, op=1.0, color=None):
        self.add(_t(face, s, size, x, y, color or self.ink, track, anchor, f' opacity="{op}"' if op < 1 else ""))

    def caps(self, s, x, y, size=12, anchor="start", op=1.0, color=None):
        self.text(SEMI, s.upper(), size, x, y, anchor, 0.08, op, color)

    def para(self, face, s, size, x, y, maxw, lh=1.36, op=1.0):
        lines = wrap(face, s, size, maxw)
        for i, line in enumerate(lines):
            self.text(face, line, size, x, y + i * size * lh, op=op)
        return y + (len(lines) - 1) * size * lh

    def path(self, d, w=2.0, dash=False, fill="none", draw=None, chain=False, color=None):
        extra = DASH if dash else CHAIN if chain else ""
        if draw is not None:  # CSS draw-on; without CSS, or with reduced motion, the line simply shows
            extra = f'class="d" pathLength="1" style="animation-delay:{draw:.2f}s"'
        self.add(f'<path d="{d}" fill="{fill}" stroke="{color or self.ink}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {extra}/>')

    def line(self, x1, y1, x2, y2, w=2.0, dash=False, chain=False, draw=None, color=None):
        self.path(f"M{x1:.1f} {y1:.1f}L{x2:.1f} {y2:.1f}", w, dash, chain=chain, draw=draw, color=color)

    def poly(self, pts, w=2.0, fill=None, draw=None):
        self.path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + "Z", w, fill=fill or self.paper, draw=draw)

    def rect(self, x, y, w, h, sw=2.0, dash=False, fill="none", rx=0, color=None):
        self.path(f"M{x + rx} {y}H{x + w - rx}Q{x + w} {y} {x + w} {y + rx}V{y + h - rx}Q{x + w} {y + h} {x + w - rx} {y + h}"
                  f"H{x + rx}Q{x} {y + h} {x} {y + h - rx}V{y + rx}Q{x} {y} {x + rx} {y}Z", sw, dash, fill, color=color)

    def circle(self, cx, cy, r, sw=2.0, dash=False, fill="none"):
        self.add(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="{fill}" stroke="{self.ink}" stroke-width="{sw}" {DASH if dash else ""}/>')

    def hatch(self, pts, gap=6):
        """Diagonal hatching clipped to a polygon (or an x, y, w, h box)."""
        if len(pts) == 4 and not isinstance(pts[0], tuple):
            x, y, w, h = pts
            pts = [(x, y), (x + w, y), (x + w, y + h), (x, y + h)]
        xs, ys = [p[0] for p in pts], [p[1] for p in pts]
        x0, y0, w, h = min(xs), min(ys), max(xs) - min(xs), max(ys) - min(ys)
        cid = f"c{len(self.b)}"
        poly = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
        lines = "".join(f'<line x1="{x0 + i:.1f}" y1="{y0 + h:.1f}" x2="{x0 + i + h:.1f}" y2="{y0:.1f}"/>' for i in range(-int(h), int(w) + 1, gap))
        self.add(f'<clipPath id="{cid}"><polygon points="{poly}"/></clipPath><g clip-path="url(#{cid})" stroke="{self.g}" stroke-width="1.3">{lines}</g>')

    def arrow(self, x1, y1, x2, y2, w=2.0, dash=False):
        self.line(x1, y1, x2, y2, w, dash)
        self.head(x2, y2, math.atan2(y2 - y1, x2 - x1), w)

    def head(self, x, y, a, w=2.0):
        p = [(x - 12 * math.cos(a - s * 0.42), y - 12 * math.sin(a - s * 0.42)) for s in (1, -1)]
        self.path(f"M{p[0][0]:.1f} {p[0][1]:.1f}L{x:.1f} {y:.1f}L{p[1][0]:.1f} {p[1][1]:.1f}", w)

    def num(self, n, x, y, tx, ty, label=None):
        """Reference numeral at (x, y) with a curved leader to (tx, ty), as on a patent drawing."""
        self.text(SEMI, str(n), 15, x, y, "middle", color=self.g)
        if label:
            self.caps(label, x + 14, y, 11)
        sx, sy = x, y + (6 if ty > y else -16)
        mx, my = (sx + tx) / 2 + (ty - sy) * 0.25, (sy + ty) / 2 - (tx - sx) * 0.25
        self.path(f"M{sx:.1f} {sy:.1f}Q{mx:.1f} {my:.1f} {tx:.1f} {ty:.1f}", 1.2, color=self.g)
        self.add(f'<circle cx="{tx:.1f}" cy="{ty:.1f}" r="3.2" fill="{self.g}" stroke="{self.paper}" stroke-width="1.5"/>')

    def legend(self, x, y, size=11):
        self.line(x, y - 4, x + 34, y - 4, 2.6, color=self.acc)
        self.caps("checked", x + 44, y, size)
        x2 = x + 64 + SEMI.width("CHECKED", size) + 30
        self.line(x2, y - 4, x2 + 34, y - 4, 2.6, dash=True, color=self.acc)
        self.caps("not yet", x2 + 44, y, size)

    def evidence(self, x, y, maxw, checked, not_yet, size, capsz):
        self.line(x, y - capsz * 0.4, x + 34, y - capsz * 0.4, 3, color=self.acc)
        self.caps("checked", x + 44, y, capsz, color=self.acc)
        y = self.para(REG, checked, size, x, y + size * 1.7, maxw) + size * 2.1
        self.line(x, y - capsz * 0.4, x + 34, y - capsz * 0.4, 3, dash=True, color=self.acc)
        self.caps("not yet", x + 44, y, capsz, color=self.acc)
        return self.para(REG, not_yet, size, x, y + size * 1.7, maxw)

    def frame(self, sheet_no, fig, capsz=11):
        w, h = self.w, self.h
        o, i = 10, 28
        tape = lambda x, y, r: (f'<rect x="{x - 46}" y="{y - 13}" width="92" height="26" fill="{self.acc2}" opacity=".72" '
                                f'transform="rotate({r} {x} {y})"{"" if self.paper == "#1a1815" else ' style="mix-blend-mode:multiply"'}/>')
        self.b[0:0] = [
            f'<rect width="{w}" height="{h}" fill="{self.paper}"/>',
            # hard offset shadow in the second ink: a printed plate lifted off the page
            # extruded block: a lit right wall and a shaded bottom wall in the second ink
            f'<polygon points="{w - o - 14},{o + 8} {w - o},{o + 22} {w - o},{h - o} {w - o - 14},{h - o - 14}" fill="{self.acc2}" stroke="{self.ink}" stroke-width="3" stroke-linejoin="round"/>'
            f'<polygon points="{o + 8},{h - o - 14} {w - o - 14},{h - o - 14} {w - o},{h - o} {o + 22},{h - o}" fill="{mix(self.acc2, self.ink, .72)}" stroke="{self.ink}" stroke-width="3" stroke-linejoin="round"/>',
            f'<rect x="{o}" y="{o}" width="{w - 2 * o - 14}" height="{h - 2 * o - 14}" rx="6" fill="{self.paper}" stroke="{self.ink}" stroke-width="3.4"/>']
        w, h = w - 14, h - 14
        self.rect(i, i, w - 2 * i, h - 2 * i, 1.0)
        nx, ny = max(2, round((w - 2 * i) / 160)), max(2, round((h - 2 * i) / 160))
        for k in range(nx):
            x0, x1 = i + (w - 2 * i) * k / nx, i + (w - 2 * i) * (k + 1) / nx
            for yb in (o, h - i):
                if k:
                    self.line(x0, yb, x0, yb + i - o, 1.0)
                self.text(SEMI, str(k + 1), 10, (x0 + x1) / 2, yb + 13, "middle", op=0.55)
        for k in range(ny):
            y0, y1 = i + (h - 2 * i) * k / ny, i + (h - 2 * i) * (k + 1) / ny
            for xb in (o, w - i):
                if k:
                    self.line(xb, y0, xb + i - o, y0, 1.0)
                self.text(SEMI, "ABCDEFGHJK"[k], 10, xb + (i - o) / 2, (y0 + y1) / 2 + 4, "middle", op=0.55)
        self.add(tape(o + 30, o + 14, -32) + tape(w - o - 34, o + 12, 24))  # washi tape on two corners
        self.caps(f"Sheet {sheet_no} of {TOTAL}", w / 2, 52, capsz, "middle", 0.75)
        if fig:
            self.text(SEMI, fig, 18 * capsz / 11, 52, h - 48, track=0.08, color=self.acc)

    def group(self, tx, ty, k, fn):
        self.tf = f"translate({tx:.1f} {ty:.1f}) scale({k:.3f})"
        self.add(f'<g transform="{self.tf}">')
        fn(self)
        self.add("</g>")
        self.tf = ""

    def defs(self):
        dark = self.paper != "#f3ecdc"
        return (f'<defs><pattern id="ht" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(30)">'
                f'<rect width="6" height="6" fill="{mix(self.acc2, self.paper, .22)}"/><circle cx="3" cy="3" r="1.5" fill="{self.acc2}"/></pattern>'
                # hand-inked wobble on every line, and paper grain on top
                '<filter id="wob" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".02" numOctaves="1" seed="7"/>'
                '<feDisplacementMap in="SourceGraphic" scale="1.1"/></filter>'
                '<filter id="grain"><feTurbulence type="fractalNoise" baseFrequency=".85" numOctaves="2" stitchTiles="stitch"/>'
                f'<feColorMatrix values="0 0 0 0 {1 if dark else 0} 0 0 0 0 {1 if dark else 0} 0 0 0 0 {1 if dark else 0} 0 0 0 {".07" if dark else ".11"} 0"/></filter></defs>')

    def save(self, name, title, css=False):
        body = ((DRAW_CSS if css else "") + self.defs() + f'<g filter="url(#wob)">{"".join(self.b)}</g>' + "".join(self.top)
                + f'<rect width="{self.w}" height="{self.h}" filter="url(#grain)"/>')
        (OUT / f"{name}.svg").write_text(svg(self.w, self.h, body, title), encoding="utf8")


# ---------- isometric helpers for the exploded FIG. 1 ----------
X0, Y0 = 610, 168


def iso(X, Y, Z):
    return X0 + (X - Y) * 0.866, Y0 + (X + Y) * 0.5 - Z


def iso_box(s, X, Y, Z, w, d, h, hatch_side=False, sw=2.2, draw=None):
    top = [iso(X, Y, Z + h), iso(X + w, Y, Z + h), iso(X + w, Y + d, Z + h), iso(X, Y + d, Z + h)]
    front = [iso(X, Y + d, Z), iso(X + w, Y + d, Z), iso(X + w, Y + d, Z + h), iso(X, Y + d, Z + h)]
    side = [iso(X + w, Y, Z), iso(X + w, Y + d, Z), iso(X + w, Y + d, Z + h), iso(X + w, Y, Z + h)]
    for face, fill in ((front, s.paper), (side, s.tint), (top, s.tint2)):
        s.poly(face, sw, fill=fill, draw=draw)
    if hatch_side:
        s.hatch(side, 6)
    return top, front, side


# ---------- sheet drawings (wide coordinates) ----------
def fig1(s):
    d = 0.15
    iso_box(s, 0, 0, 0, 110, 80, 56, draw=d)                                       # model
    for i in range(3):
        a, b = iso(18, 16 + i * 18, 56), iso(92 - i * 16, 16 + i * 18, 56)
        s.line(*a, *b, 1.1)
    for i in range(5):                                                             # rule plates, exploded
        iso_box(s, 196 + i * 30, -6, -6, 10, 96, 84, hatch_side=(i == 4), sw=1.8, draw=d + 0.3 + i * 0.08)
    iso_box(s, 450, 6, 0, 92, 70, 56, draw=d + 0.8)                                # tool
    for i in range(4):                                                             # ledger slabs, exploded downward
        iso_box(s, 236, 4, -110 - i * 34, 110, 76, 12, hatch_side=(i == 0), sw=1.8, draw=d + 1.0 + i * 0.1)
    s.line(*iso(110, 40, 28), *iso(196, 40, 28), 0.9, chain=True)                  # projection lines
    s.line(*iso(336, 40, 28), *iso(450, 40, 28), 0.9, chain=True)
    s.line(*iso(270, 40, -6), *iso(270, 40, -98), 0.9, chain=True)
    s.caps("model", *iso(56, 90, -20), 12, "middle")
    s.caps("tool", *iso(500, 86, -22), 12, "middle")
    lx, ly = iso(236, 80, -212)
    s.caps("signed ledger", lx - 16, ly + 4, 12, "end")
    gx, gy = iso(262, -40, 118)
    s.caps("gate", gx - 52, gy, 12, "middle")  # left of leader 20
    s.caps("allow", 892, 408, 11, "middle")  # below the projection line, clear of leader 22
    # review branches up to a person; block ends at a bar above the last plate
    hx, hy = 1170, 236
    rx, ry = iso(346, -6, 40)
    s.path(f"M{rx:.1f} {ry:.1f}C{rx + 90:.1f} {ry:.1f} {hx - 110} {hy + 10} {hx - 38} {hy + 4}", 2.0)
    s.head(hx - 38, hy + 4, math.atan2(-6, 72), 2.0)
    s.caps("review", hx - 150, hy - 10, 11)
    s.circle(hx, hy, 30, 2.0)
    s.circle(hx, hy - 8, 9, 1.6)
    s.path(f"M{hx - 18} {hy + 20}Q{hx} {hy + 4} {hx + 18} {hy + 20}", 1.6)
    s.caps("human", hx, hy + 56, 12, "middle")
    bx, by = iso(336, -6, 90)
    s.line(bx, by, bx + 30, by - 44, 2.0)
    s.line(bx + 16, by - 50, bx + 44, by - 38, 3.0)
    s.caps("block", bx + 54, by - 42, 11)
    s.num(10, X0 - 20, Y0 - 86, *iso(30, 0, 56))
    s.num(20, *iso(250, -60, 160), *iso(256, -6, 78))
    s.num(22, 992, 332, *iso(346, -6, 26))  # sits between the review arrow and the ALLOW label
    s.num(30, *iso(580, -10, 100), *iso(542, 6, 50))
    s.num(40, hx - 6, hy - 68, hx + 14, hy - 26)  # above the figure, inside narrow frames too
    s.num(50, *iso(410, 40, -150), *iso(346, 40, -116))
    packets(s, hx, hy, bx, by)


def cube(top, side, s):
    """A small isometric block: one tool call in flight."""
    return (f'<path d="M0 -15L13 -7.5L0 0L-13 -7.5Z" fill="{top}"/><path d="M-13 -7.5L0 0L0 13L-13 5.5Z" fill="{side}"/>'
            f'<path d="M13 -7.5L0 0L0 13L13 5.5Z" fill="{s.paper}"/>'
            f'<path d="M0 -15L13 -7.5V5.5L0 13L-13 5.5V-7.5ZM-13 -7.5L0 0L13 -7.5M0 0V13" fill="none" stroke="{s.ink}" stroke-width="1.8" stroke-linejoin="round"/>')


def packets(s, hx, hy, bx, by):
    """FIG. 1 runs: every 3 s a tool call leaves the model, crosses the five plates and is allowed, sent to a
    human, or blocked; each decision then drops onto the signed ledger. SMIL, so it plays inside an <img>."""
    (ax, ay), (gx, gy), (tx, ty) = iso(110, 40, 28), iso(346, 40, 28), iso(468, 40, 28)
    rx, ry = iso(346, -6, 40)
    routes = [  # colour, path, start
        (GREEN, f"M{ax:.1f} {ay:.1f}L{gx:.1f} {gy:.1f}L{tx:.1f} {ty:.1f}", 0),
        (BLUE, f"M{ax:.1f} {ay:.1f}L{gx:.1f} {gy:.1f}L{rx:.1f} {ry:.1f}C{rx + 90:.1f} {ry:.1f} {hx - 110} {hy + 10} {hx - 44} {hy + 4}", 3),
        (RED, f"M{ax:.1f} {ay:.1f}L{gx:.1f} {gy:.1f}L{bx + 22:.1f} {by - 30:.1f}", 6),
    ]
    out = []
    for colour, path, t0 in routes:
        out.append(f'<g opacity="0">{cube(colour, mix(colour, s.ink, .7), s)}'
                   f'<animateMotion path="{path}" dur="9s" begin="{t0}s" repeatCount="indefinite" calcMode="spline" '
                   'keyPoints="0;1;1" keyTimes="0;.28;1" keySplines=".45 0 .25 1;0 0 1 1"/>'
                   f'<animate attributeName="opacity" values="0;1;1;0;0" keyTimes="0;.03;.3;.34;1" dur="9s" begin="{t0}s" repeatCount="indefinite"/></g>')
    (lx, ly), (mx, my) = iso(270, 40, -6), iso(270, 40, -100)
    out.append(f'<g opacity="0">{cube(s.acc, mix(s.acc, s.ink, .7), s)}'  # each decision is written to the ledger
               f'<animateMotion path="M{lx:.1f} {ly:.1f}L{mx:.1f} {my:.1f}" dur="3s" repeatCount="indefinite" calcMode="spline" '
               'keyPoints="0;0;1;1" keyTimes="0;.3;.55;1" keySplines="0 0 1 1;.6 0 .9 .6;0 0 1 1"/>'
               '<animate attributeName="opacity" values="0;0;1;1;0;0" keyTimes="0;.3;.33;.55;.6;1" dur="3s" repeatCount="indefinite"/></g>')
    s.top.append(f'<g transform="{s.tf}">{"".join(out)}</g>' if s.tf else "".join(out))


def fig_sellable(s):
    s.rect(60, 250, 120, 90, 2.4, fill=s.tint)
    for i in range(3):
        s.line(76, 274 + i * 20, 164 - i * 22, 274 + i * 20, 1.1)
    s.caps("agent", 120, 368, 12, "middle")
    s.num(10, 96, 226, 110, 250)
    s.path("M180 295C236 295 236 120 290 120H716", 1.8)
    for k, (label, bad, kind) in enumerate([("direct access", 32, None), ("prompt filter", 36, "sieve"), ("gateway", 0, "gate")]):
        gx, gy = 300 + k * 172, 214
        cxg = gx + 72
        s.arrow(cxg, 120, cxg, gy - 30, 1.8)
        if kind == "sieve":
            s.rect(cxg - 14, 134, 28, 28, 1.6, fill=s.paper)
            s.hatch((cxg - 14, 134, 28, 28), 5)
        if kind == "gate":
            s.line(cxg - 16, 144, cxg + 16, 144, 3)
            s.line(cxg - 16, 153, cxg + 16, 153, 3)
        s.caps(label, gx, gy - 10, 12)
        cells = []
        for n in range(240):
            r, c = divmod(n, 16)
            x, y = gx + c * 9, gy + r * 9
            cells.append(f'<rect x="{x}" y="{y}" width="7" height="7" fill="{s.acc}"/>' if n < bad else
                         f'<rect x="{x + .5}" y="{y + .5}" width="6" height="6"/>')
        s.add(f'<g fill="none" stroke="{s.ink}" stroke-width=".8" stroke-opacity=".45">{"".join(cells)}</g>')
        s.text(SEMI, f"{bad} / 240", 28, gx, gy + 182, color=s.acc if bad == 0 else None)
    s.num(12, 262, 400, 298, 352)
    s.num(14, 598, 100, 558, 140)
    s.num(16, 774, 104, 732, 148)
    s.caps("one square = one episode; filled = money moved", 300, 456, 11, op=0.8)


def fig_strataiq(s):
    cx, cy = 400, 320
    for r, lab in [(70, "0.5 mi"), (150, "1 mi"), (240, "2 mi")]:
        s.circle(cx, cy, r, 1.2)
        s.caps(lab, cx + r * 0.71 + 6, cy - r * 0.71, 10, op=0.8)
    rnd = random.Random(23)
    dots = []
    for _ in range(380):                                    # simulated customers: schematic
        a, r = rnd.uniform(0, 6.283), 240 * math.sqrt(rnd.random())
        dots.append(f'<circle cx="{cx + r * math.cos(a):.1f}" cy="{cy + r * math.sin(a):.1f}" r="1.6"/>')
    s.add(f'<g fill="{s.ink}" opacity=".5">{"".join(dots)}</g>')
    for _ in range(75):                                     # rivals: the count is live data, positions schematic
        a, r = rnd.uniform(0, 6.283), rnd.uniform(26, 230)
        x, y = cx + r * math.cos(a), cy + r * math.sin(a)
        s.add(f'<rect x="{x - 4:.1f}" y="{y - 4:.1f}" width="8" height="8" fill="{s.tint}" stroke="{s.acc}" stroke-width="1.4"/>')
    s.rect(cx - 13, cy - 13, 26, 26, 2.4, fill=s.tint2)
    s.hatch((cx - 13, cy - 13, 26, 26), 4)
    s.num(10, 60, 100, cx - 12, cy - 14, "1402 S. Lamar, gym")
    s.num(12, 660, 110, 560, 190, "75 rivals, live")
    s.num(14, 600, 560, 520, 420, "simulated customers")
    s.caps("positions schematic", 74, 124, 10, op=0.7)


def fig_proctoriq(s):
    s.rect(50, 90, 580, 450, 2.4, rx=14)
    s.line(50, 124, 630, 124, 1.2)
    for i in range(3):
        s.circle(72 + i * 18, 107, 5, 1.2)
    s.caps("browser", 340, 112, 11, "middle", 0.8)
    s.circle(110, 230, 34, 2.2)
    s.circle(110, 230, 16, 1.6)
    s.hatch((98, 218, 24, 24), 4)
    s.add(f'<ellipse cx="250" cy="230" rx="56" ry="74" fill="none" stroke="{s.ink}" stroke-width="1.8"/>')
    rnd = random.Random(7)
    pts = [(250 + 46 * math.cos(a) * rnd.uniform(.55, 1), 230 + 64 * math.sin(a) * rnd.uniform(.55, 1)) for a in [i * 0.42 for i in range(15)]]
    pts += [(228, 210), (272, 210), (250, 238), (236, 268), (264, 268), (250, 272)]
    for i, (x, y) in enumerate(pts):
        s.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2.6" fill="{s.acc}"/>')
        j = pts[(i + 3) % len(pts)]
        s.line(x, y, j[0], j[1], 0.6)
    s.arrow(146, 230, 188, 230, 1.8)
    s.arrow(310, 230, 372, 230, 1.8)
    s.rect(372, 150, 220, 330, 2.2)
    s.caps("web worker", 482, 176, 11, "middle")
    s.rect(392, 196, 180, 70, 2.0, fill=s.tint)
    s.caps("rules", 482, 238, 13, "middle")
    s.rect(392, 290, 180, 70, 2.0, dash=True)
    s.caps("27 KB ONNX model", 482, 332, 12, "middle")
    for i, lab in enumerate(["absent", "distracted", "drowsy", "focused"]):
        s.caps(lab, 400 + (i % 2) * 96, 402 + (i // 2) * 30, 11)
    s.arrow(592, 420, 760, 420, 2.2)
    s.caps("events only", 676, 408, 11, "middle")
    s.rect(660, 470, 120, 64, 2.2)
    s.caps("server", 720, 508, 12, "middle")
    s.path("M760 420H720V470", 2.2)
    s.path("M110 264V500H620", 1.6)
    s.line(612, 488, 622, 512, 2.4)
    s.line(622, 488, 632, 512, 2.4)
    s.caps("video stops here", 420, 526, 11, op=0.85)
    s.num(10, 110, 164, 110, 196)
    s.num(12, 250, 136, 252, 158)
    s.num(14, 680, 300, 572, 326)
    s.num(16, 680, 230, 572, 232)


def fig_chokebench(s):
    xs = [80 + i * 74 for i in range(10)]
    y = 230
    for i, x in enumerate(xs):
        if i:
            s.line(xs[i - 1] + 14, y, x - 14, y, 1.8)
        s.circle(x, y, 14, 2.0, fill=s.tint if i >= 4 else s.paper)
        if i >= 4:
            s.hatch((x - 10, y - 10, 20, 20), 4)
    s.path(f"M{xs[3] - 10} {y + 44}L{xs[3]} {y + 26}L{xs[3] + 10} {y + 44}Z", 1.8)
    s.caps("first error, human-marked", xs[3] - 40, y + 70, 11)
    s.path(f"M{xs[6] - 14} {y - 60}L{xs[6] + 14} {y - 60}L{xs[6] + 3} {y - 38}L{xs[6] + 14} {y - 22}L{xs[6] - 14} {y - 22}L{xs[6] - 3} {y - 38}Z", 1.8)
    s.caps("choke point", xs[6] + 22, y - 40, 11)
    s.caps("step", xs[0] - 14, y - 30, 10, op=0.8)
    s.caps("failed answer", xs[9] - 40, y + 40, 10, op=0.8)
    for k, (lab, v) in enumerate([("first errors found", 73), ("choke points found", 45)]):
        by = 400 + k * 80
        x0, x1 = 80, 740
        s.line(x0, by - 12, x0, by + 12, 1.2)
        s.line(x1, by - 12, x1, by + 12, 1.2)
        xm = x0 + (x1 - x0) * v / 100
        s.add(f'<rect x="{x0}" y="{by - 7}" width="{xm - x0:.1f}" height="14" fill="{s.tint2}"/>')
        s.line(x0, by, xm, by, 3.2, color=s.acc)
        s.line(xm, by, x1, by, 1.4, dash=True)
        s.line(xm, by - 12, xm, by + 12, 1.8)
        s.caps(lab, x0, by - 20, 11)
        s.text(SEMI, f"{v}%", 24, xm + 10, by - 12, color=s.acc)
    s.caps("n = 230 failed traces; 100% = every human mark", 80, 522, 10.5, op=0.8)
    s.num(10, xs[1], y - 44, xs[1], y - 16)


def fig_repotale(s):
    pos = [(110, 120), (250, 100), (390, 130), (530, 110), (180, 210), (330, 220), (470, 210)]
    for a, b, dash in [(0, 4, 0), (1, 4, 0), (1, 5, 0), (2, 5, 0), (2, 6, 1), (3, 6, 0), (4, 5, 0), (5, 6, 1)]:
        s.line(*pos[a], *pos[b], 1.6, dash=bool(dash))
    for x, y in pos:
        s.rect(x - 26, y - 18, 52, 36, 2.2, fill=s.tint)
        s.line(x - 14, y - 4, x + 14, y - 4, 1)
        s.line(x - 14, y + 6, x + 6, y + 6, 1)
    s.caps("files; edges are imports", 84, 258, 10, op=0.8)


def fig_abhed(s):
    for i, lab in enumerate(["allow", "review", "block"]):
        s.arrow(60, 110 + i * 40, 170, 110 + i * 40, 1.8)
        s.caps(lab, 60, 102 + i * 40, 10)
    for i in range(4):
        x = 200 + i * 104
        s.rect(x, 100, 78, 90, 2.2)
        s.hatch((x, 100, 78, 22), 5)
        s.line(x + 12, 140, x + 64, 140, 1)
        s.line(x + 12, 158, x + 50, 158, 1)
        if i:
            s.path(f"M{x - 24} 145a5 5 0 1 1 10 0a5 5 0 1 1 -10 0M{x - 16} 145a5 5 0 1 1 10 0", 1.3)
    s.caps("hash-chained, signed blocks", 200, 220, 10, op=0.85)


def fig_saakh(s):
    s.path("M60 90H122L142 110V200H60Z", 2.2)
    s.path("M122 90V110H142", 1.2)
    for i in range(4):
        s.line(74, 124 + i * 14, 128 - (i % 2) * 18, 124 + i * 14, 1)
    s.path("M76 186q8 -12 16 0t16 0t16 -4", 1.4)
    s.arrow(150, 145, 200, 145, 1.8)
    s.rect(206, 105, 100, 80, 2.2)
    for i in range(5):
        s.line(220 + i * 18, 95, 220 + i * 18, 105, 1.6)
        s.line(220 + i * 18, 185, 220 + i * 18, 195, 1.6)
    s.hatch((226, 125, 60, 40), 5)
    s.arrow(312, 145, 362, 145, 1.8)
    s.path("M368 115H448V175H368ZM368 115L408 148L448 115", 2.2, fill=s.tint)
    s.caps("256 B", 408, 200, 11, "middle")
    s.arrow(454, 145, 500, 145, 1.8)
    s.path("M506 120L556 96L606 120ZM512 126V184M532 126V184M556 126V184M580 126V184M600 126V184M504 190H608", 2.2)
    for i, lab in enumerate(["statement", "circuit", "proof", "pool"]):
        s.caps(lab, [101, 256, 408, 556][i], 230, 10, "middle", 0.8)


def fig_fraud(s):
    s.arrow(50, 170, 600, 170, 2.0)
    rnd = random.Random(3)
    for i in range(70):
        x = 60 + i * 7.6
        s.line(x, 170, x, 170 - (rnd.choice([10, 12, 14, 30]) if i % 9 else 34), 1.1)
    s.line(380, 80, 380, 200, 2.4)
    s.hatch((384, 84, 210, 20), 5)
    s.caps("train", 60, 100, 11)
    s.caps("later, unseen", 392, 124, 11)
    s.caps("time", 560, 196, 10, op=0.8)
    s.caps("transactions; heights schematic", 60, 230, 10, op=0.8)


def fig_outreach(s):
    for i, lab in enumerate(["discover", "classify niche", "enrich", "outreach"]):
        x0, x1, y = 60 + i * 34, 580 - i * 34, 70 + i * 34
        s.path(f"M{x0} {y}H{x1}L{x1 - 34} {y + 30}H{x0 + 34}Z", 2.0, fill=mix(s.acc, s.paper, 0.1 + 0.1 * i))
        s.caps(lab, 320, y + 20, 11, "middle")
    s.caps("8 briefs in, 2,629 channels out", 320, 232, 11, "middle")


def fig_reporeel(s):
    s.path("M60 110H110L122 124H180V200H60Z", 2.2)
    s.arrow(190, 155, 236, 155, 1.8)
    s.rect(244, 112, 300, 86, 2.2)
    for i in range(10):
        s.add(f'<rect x="{252 + i * 29}" y="118" width="14" height="9" fill="{s.acc}"/><rect x="{252 + i * 29}" y="183" width="14" height="9" fill="{s.acc}"/>')
    for i in range(4):
        s.rect(252 + i * 72, 134, 62, 42, 1.2)
    s.path("M268 146L284 155L268 164Z", 1.2, fill=s.acc, color=s.acc)
    s.arrow(550, 155, 590, 155, 1.8)
    s.caps("repository", 120, 230, 10, "middle", 0.8)
    s.caps("narrated video", 394, 230, 10, "middle", 0.8)


# ---------- projects: drawing + words ----------
BIG, SMALL = (40, 60, 800, 600), (40, 60, 620, 260)
P = [
    dict(name="sellable", title="SELLABLE", no=2, fig="FIG. 2", draw=fig_sellable, box=BIG,
         desc="A gateway between an AI agent and a payment tool. The model proposes a basket; twelve fail-closed rules in code decide what is paid.",
         checked="0 of 240 injected episodes moved money through the gateway; 48 of 48 authorized purchases still went through.",
         notyet="Simulated episodes, not real payments. The hosted sandbox is offline.",
         credit="My repo: 183 of 187 commits; four contributors added one each.", source="eval/llm_injection/RESULTS.md",
         alt="240 prompt-injected episodes per arm, one square each, filled when money moved: direct tool access 32 of 240, prompt filter 36 of 240, deterministic gateway 0 of 240."),
    dict(name="strataiq", title="StrataIQ", no=3, fig="FIG. 3", draw=fig_strataiq, box=BIG,
         desc="Test a shop location before you sign the lease: real rivals and census data, 10,000 simulated customers per scenario. "
              "For a gym at 1402 South Lamar, Austin, it reported 680 members to break even at $8,000 a month rent.",
         checked="Live on Azure; the recording on this page is from it.", notyet="The customers are synthetic agents, not observed sales.",
         source="live app, recorded 10 Dec 2026",
         alt="Plan view with rings at half a mile, one mile and two miles around the site; 75 rival gyms, a live count with schematic positions; dots for simulated customers."),
    dict(name="proctoriq", title="ProctorIQ", no=4, fig="FIG. 4", draw=fig_proctoriq, box=BIG,
         desc="Exam-integrity signals computed on the device. Only structured events reach the server.",
         checked="The attention classifier is 27,473 bytes; video never leaves the browser.",
         notyet="The live site runs the rule path only; the ONNX model does not load there yet.",
         source="frontend/public/models/attention_model.onnx",
         alt="Inside the browser, a camera feeds face landmarks to a Web Worker that scores absent, distracted, drowsy or focused. Only events cross to the server; the video path stops at the browser wall. The ONNX path is dashed."),
    dict(name="chokebench", title="ChokeBench", no=5, fig="FIG. 5", draw=fig_chokebench, box=BIG,
         desc="Where does an LLM's reasoning actually go wrong? Human-marked first errors and choke points on failed traces.",
         checked="73% of first errors and 45% of choke points found; the dataset is public.", notyet="Exploratory analysis with a single verifier.",
         source="huggingface.co/datasets/Harsharhs/ChokeBench",
         alt="A failed reasoning trace as a chain of steps with the human-marked first error and the choke point; dimension lines show 73 percent of first errors and 45 percent of choke points found across 230 failed traces."),
    dict(name="repotale", title="RepoTale", no=6, fig="FIG. 6", draw=fig_repotale, box=SMALL,
         desc="Architecture from real imports; every claim links to a file and line.",
         checked="No wrong import reported on four hand-labelled repositories.", notyet="Recall drops to 33% on one of the four.",
         source="bench/ACCURACY.md", alt="Files joined by import edges; two dashed edges stand for imports not found."),
    dict(name="abhed", title="abhed", no=7, fig="FIG. 7", draw=fig_abhed, box=SMALL,
         desc="Agent governance gateway with human approval.",
         checked="68 tests; a recorded demo shows a reviewer cancelling a simulated refund.",
         notyet="Tamper-evident, not tamper-proof: the server holds the signing key. Hosted demo offline.",
         credit="Team build at CodeX 3.0 (Best Innovation); I worked on backend safeguards.", source="README, npm test",
         alt="Allow, review and block decisions feed a chain of hash-linked, signed blocks."),
    dict(name="saakh", title="Saakh", no=8, fig="FIG. 8", draw=fig_saakh, box=SMALL,
         desc="Zero-knowledge credit: a bank-signed statement, a Circom circuit, a browser proof, an on-chain check.",
         checked="The sample demo makes a 256-byte Groth16 proof in the browser.", notyet="Sample bank statement; not a lending decision.",
         source="harshdubey23.github.io/saakh", alt="Statement, circuit, 256-byte proof envelope and a Solidity lending pool, left to right."),
    dict(name="fraud", title="Fraud scoring", no=9, fig="FIG. 9", draw=fig_fraud, box=SMALL,
         desc="Leakage-safe temporal split: the model is scored only on later transactions.",
         checked="PR-AUC 0.793 on unseen, later windows.", notyet="The hosted scoring API is offline.",
         source="Credit-Card-Fraud-Detection README", alt="Transactions on a time axis, split into a training window and later unseen windows."),
    dict(name="outreach", title="Creator Outreach", no=10, fig="FIG. 10", draw=fig_outreach, box=SMALL,
         desc="Micro-influencer discovery on real YouTube data, from brief to personalised outreach.",
         checked="2,629 distinct channels found; contact details masked in public results.", notyet="Seven of the eight briefs are demos.",
         source="edxso-influencer-outreach", alt="A funnel: discover, classify niche, enrich, outreach; eight briefs in, 2,629 channels out."),
    dict(name="reporeel", title="RepoReel", no=11, fig="FIG. 11", draw=fig_reporeel, box=SMALL,
         desc="One command: a narrated video, an architecture diagram and a README that shows them.",
         checked="Published on npm, version 0.3.0.", notyet="Needs Chrome and ffmpeg on the machine.",
         source="npmjs.com/package/@theharshdubey/reporeel", alt="A repository folder becomes a film strip of narrated scenes."),
]


def words(s, p, x, y, maxw, k, capsz):
    s.text(SEMI, p["title"].upper(), 34 * k, x + 3, y + 3, track=0.04, color=s.acc2)  # off-register second ink
    s.text(SEMI, p["title"].upper(), 34 * k, x, y, track=0.04, color=s.acc)
    y = s.para(REG, p["desc"], 18 * k, x, y + 40 * k, maxw)
    y = s.evidence(x, y + 44 * k, maxw, p["checked"], p["notyet"], 17 * k, capsz)
    if p.get("credit"):
        y = s.para(REG, p["credit"], 14 * k, x, y + 32 * k, maxw, op=0.8)
    return s.para(REG, "Source: " + p["source"], 13 * k, x, y + 34 * k, maxw, op=0.8)


def alt(p):
    return f'{p["fig"]}, {p["title"]}. {p["alt"]} {p["desc"]} Checked: {p["checked"]} Not yet: {p["notyet"]} Source: {p["source"]}.'


def project(p, ink, paper, narrow):
    bx0, by0, bx1, by1 = p["box"]
    if not narrow:
        k = 1.0 if p["box"] == BIG else 1.25
        s = Sheet(1280, 0, ink, paper, A(p["name"]))
        s.group(40 - bx0 * k, 70 - by0 * k + (0 if k == 1 else 20), k, p["draw"])
        end = words(s, p, 842, 120, 380, 1.0, 12)
        s.h = int(max(70 + (by1 - by0) * k + (30 if k == 1 else 60), end + 70))
        s.frame(p["no"], p["fig"])
    else:
        k = min(1.0, 592 / (bx1 - bx0))
        s = Sheet(640, 0, ink, paper, A(p["name"]))
        s.group(24 - bx0 * k, 70 - by0 * k, k, p["draw"])
        end = words(s, p, 36, 70 + (by1 - by0) * k + 70, 568, 1.4, 20)
        s.h = int(end + 90)
        s.frame(p["no"], p["fig"], 18)
    return s


# ---------- header, upstream, parts ----------
CLAIM = "I build AI systems that can be checked: deterministic gates around agents, models that run on the device, and evaluations that state their limits."
HEADER_ALT = ("Harsh Dubey. " + CLAIM + " B.Tech CSE (AI and ML), KIET, class of 2028. AWS Certified Cloud Practitioner. "
              "FIG. 1, exploded view: a model proposes a tool call; five rule plates of a deterministic gate allow it, send it to a human, or block it; "
              "every decision is written to signed ledger blocks. Animated: every three seconds a tool call crosses the gate and is allowed to the tool, sent to the human or blocked, then drops onto the ledger. Solid lines are checked, dashed lines are not yet.")


def header(ink, paper, narrow):
    if not narrow:
        s = Sheet(1280, 660, ink, paper, A("header"))
        s.text(SEMI, "HARSH DUBEY", 64, 56, 154, track=0.03, color=s.acc2)  # off-register second ink
        s.text(SEMI, "HARSH DUBEY", 64, 52, 150, track=0.03, color=s.ink)
        y = s.para(REG, CLAIM, 21, 56, 200, 470)
        s.caps("B.Tech CSE (AI & ML), KIET  /  Class of 2028", 56, y + 60, 12, op=0.8)
        s.caps("AWS Certified Cloud Practitioner", 56, y + 82, 12, op=0.8)
        s.legend(56, y + 138)
        fig1(s)
        s.frame(1, "FIG. 1")
    else:
        s = Sheet(640, 0, ink, paper, A("header"))
        s.text(SEMI, "HARSH DUBEY", 54, 40, 134, track=0.03, color=s.acc2)
        s.text(SEMI, "HARSH DUBEY", 54, 36, 130, track=0.03, color=s.ink)
        y = s.para(REG, CLAIM, 26, 36, 186, 568)
        s.caps("B.Tech CSE (AI & ML), KIET", 36, y + 56, 19, op=0.8)
        s.caps("Class of 2028  /  AWS Certified", 36, y + 84, 19, op=0.8)
        s.legend(36, y + 136, 19)
        k = 592 / 680
        s.group(24 - 540 * k, y + 170 - 70 * k, k, fig1)
        s.h = int(y + 170 + 560 * k + 60)
        s.frame(1, "FIG. 1", 18)
    return s


PRS = [("BerriAI/litellm", "#48368", "Forward provider-specific params in the Responses API."),
       ("ethz-spylab/agentdojo", "#232", "Fix --max-workers > 1 passing wrong arguments.")]
UP_ALT = ("FIG. 12, upstream work as of 10 Dec 2026: two pull requests in review, drawn dashed until merged. "
          + " ".join(f"{r} {n}: {w}" for r, n, w in PRS))


def upstream(ink, paper, narrow):
    if not narrow:
        s = Sheet(1280, 380, ink, paper, A("upstream"))
        s.text(SEMI, "UPSTREAM", 34, 52, 116, track=0.04)
        s.para(REG, "Pull requests to other people's projects. Dashed until a maintainer merges them.", 18, 54, 158, 360)
        s.circle(520, 200, 40, 2.2)
        s.text(SEMI, "HD", 22, 520, 208, "middle")
        for k, (repo, pr, what) in enumerate(PRS):
            y = 110 + k * 150
            s.path(f"M560 200C640 200 640 {y + 42} 720 {y + 42}", 2.0, dash=True)
            s.rect(720, y, 500, 84, 2.2)
            s.hatch((720, y, 16, 84), 5)
            s.text(SEMI, f"{repo} {pr}", 21, 752, y + 36, color=s.acc)
            s.text(REG, what, 15, 752, y + 62, op=0.85)
        s.caps("as of 10 Dec 2026; the live list follows below", 54, 290, 10.5, op=0.8)
        s.frame(12, "FIG. 12")
    else:
        s = Sheet(640, 0, ink, paper, A("upstream"))
        s.text(SEMI, "UPSTREAM", 44, 36, 120, track=0.04)
        y = s.para(REG, "Pull requests to other people's projects. Dashed until a maintainer merges them.", 24, 36, 170, 568)
        s.circle(70, y + 80, 34, 2.2)
        s.text(SEMI, "HD", 20, 70, y + 87, "middle")
        for k, (repo, pr, what) in enumerate(PRS):
            by = y + 150 + k * 170
            s.path(f"M70 {y + 114}V{by + 50}H110", 2.0, dash=True)
            s.rect(110, by, 500, 120, 2.2)
            s.text(SEMI, f"{repo} {pr}", 24, 132, by + 44, color=s.acc)
            s.para(REG, what, 21, 132, by + 80, 460, op=0.85)
        s.para(REG, "As of 10 Dec 2026; the live list follows below.", 19, 36, y + 510, 568, op=0.8)
        s.h = int(y + 600)
        s.frame(12, "FIG. 12", 18)
    return s


PARTS = [("TypeScript", "RepoTale, ProctorIQ, abhed, Saakh, RepoReel"), ("Python", "SELLABLE, StrataIQ, ChokeBench, fraud, outreach"),
         ("FastAPI", "SELLABLE, StrataIQ, ProctorIQ, fraud"), ("Next.js", "StrataIQ, abhed"), ("PostGIS", "StrataIQ"),
         ("PyTorch", "ChokeBench, nlp_labs"), ("ONNX, WebAssembly", "ProctorIQ"), ("Circom, Solidity", "Saakh"),
         ("MCP", "SELLABLE, RepoTale, abhed-mcp"), ("Docker, Azure", "StrataIQ")]
PARTS_ALT = "Parts list: " + "; ".join(f"{a}: {b}" for a, b in PARTS) + "."


def parts(ink, paper, narrow):
    if not narrow:
        s = Sheet(1280, 110 + len(PARTS) * 38 + 60, ink, paper, A("parts"))
        s.text(SEMI, "PARTS LIST", 20, 52, 80, track=0.08)
        for i, (part, used) in enumerate(PARTS):
            y = 124 + i * 38
            s.text(SEMI, f"{100 + i * 2}", 14, 52, y, color=s.acc)
            s.text(SEMI, part, 18, 110, y)
            s.text(REG, used, 17, 420, y, op=0.85)
            s.line(52, y + 14, 1228, y + 14, 0.6)
        s.frame(13, None)
    else:
        s = Sheet(640, 110 + len(PARTS) * 74 + 50, ink, paper, A("parts"))
        s.text(SEMI, "PARTS LIST", 26, 36, 90, track=0.08)
        for i, (part, used) in enumerate(PARTS):
            y = 140 + i * 74
            s.text(SEMI, part, 24, 36, y)
            s.text(REG, used, 20, 36, y + 30, op=0.85)
            s.line(36, y + 44, 604, y + 44, 0.6)
        s.frame(13, None, 18)
    return s


def key(label, n, ink, paper):
    w = round(SEMI.width(label.upper(), 15) + 1.2 * (len(label) - 1) + 96)  # caps() tracks 0.08em
    k = Sheet(w, 56, ink, paper, A("header"))
    k.add(f'<rect width="{w}" height="56" fill="{paper}"/>')
    k.rect(2, 8, w - 4, 40, 2.2, color=k.acc)
    k.circle(26, 28, 9, 1.6)
    k.add(f'<circle cx="26" cy="28" r="3.4" fill="{k.acc}"/>')  # terminal point
    k.caps(label, 46, 33, 15)
    k.text(SEMI, str(n), 12, w - 12, 24, "end", color=k.acc)
    return k


KEYS = [("portfolio", "Portfolio", 60), ("linkedin", "LinkedIn", 62), ("email", "Email", 64), ("projects", "All projects", 66)]
ALTS = {"header": HEADER_ALT, "upstream": UP_ALT, "parts": PARTS_ALT, **{p["name"]: alt(p) for p in P}}


if __name__ == "__main__":
    for suffix, (paper, ink) in THEMES.items():
        DARK = suffix == "-dark"
        for narrow in (False, True):
            n = "-narrow" if narrow else ""
            header(ink, paper, narrow).save(f"header{n}{suffix}", HEADER_ALT, css=True)
            upstream(ink, paper, narrow).save(f"upstream{n}{suffix}", UP_ALT)
            parts(ink, paper, narrow).save(f"parts{n}{suffix}", PARTS_ALT)
            for p in P:
                project(p, ink, paper, narrow).save(f'{p["name"]}{n}{suffix}', alt(p))
        for slug, label, num in KEYS:
            key(label, num, ink, paper).save(f"key-{slug}{suffix}", label)
    print(len(list(OUT.glob("*.svg"))), "files", sum(f.stat().st_size for f in OUT.glob("*.svg")) // 1024, "KB")

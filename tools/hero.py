"""Draws assets/hero*.svg: agents in a Mesa model walk into place and become the name.

Every agent follows one rule: walk to the nearest free spot of the name that it can see,
otherwise wander. It sees one cell further each step. The SVG replays the recorded walks,
then the dots give way to the same letters as solid type, on the same dark panel as the
project banners in showcase.py. The role line under it is static.
Run: python tools/hero.py   (needs Mesa 4, Pillow and fontTools)
"""
import random
from pathlib import Path

import mesa
from kit import FONTS, MED, SEMI, t
from mesa.discrete_space import CellAgent, OrthogonalMooreGrid
from PIL import Image, ImageDraw, ImageFont
from showcase import INK, LIME, MUT, STYLE, label, panel, svg

ASSETS = Path(__file__).resolve().parent.parent / "assets"
SEED, SCATTER, PITCH, DOT, STEP_SECONDS, TRACK = 23, 18, 4, 1.55, 0.09, -0.015
NAME = "Harsh Dubey"
ROLE = ("AI & ML Engineer", "Frontend design", "AI agent safety", "LLM failure research")
DOT_GAP = "  ·  "


def name_cells(size, x, baseline, cols, rows):
    """Grid cells that are more than half covered by the letters."""
    zoom = 4
    image = Image.new("L", (cols * PITCH * zoom, rows * PITCH * zoom))
    pen, font = ImageDraw.Draw(image), ImageFont.truetype(str(FONTS / "BG-Semi.ttf"), size * zoom)
    for i, letter in enumerate(NAME):
        left = x + SEMI.width(NAME[:i + 1], size, TRACK) - SEMI.width(letter, size)
        pen.text((left * zoom, baseline * zoom), letter, fill=255, font=font, anchor="ls")
    small = image.resize((cols, rows), Image.Resampling.BOX)
    return {(c, r) for c in range(cols) for r in range(rows) if small.getpixel((c, r)) > 127}


class Walker(CellAgent):
    def __init__(self, model, cell):
        super().__init__(model)
        self.cell, self.home = cell, None
        self.trail = [cell.coordinate]

    def step(self):
        if self.home:
            return
        (x, y), free = self.cell.coordinate, self.model.free
        if (x, y) in free:
            free.discard((x, y))
            self.home = (x, y)
            return

        def distance(spot):
            dx, dy = abs(spot[0] - x), abs(spot[1] - y)
            return max(dx, dy), dx + dy

        goal = min(free, key=distance)
        if distance(goal)[0] <= self.model.time:
            self.cell = self.model.grid[x + (goal[0] > x) - (goal[0] < x), y + (goal[1] > y) - (goal[1] < y)]
        else:
            self.cell = self.cell.neighborhood.select_random_cell()
        self.trail.append(self.cell.coordinate)


class NameModel(mesa.Model):
    def __init__(self, cols, rows, name):
        super().__init__(rng=SEED)
        self.free = set(name)
        self.grid = OrthogonalMooreGrid((cols, rows), torus=False, random=random.Random(SEED))
        taken = set()
        for x, y in sorted(name):  # start scattered around the name, one agent per cell
            while True:
                spot = (x + self.random.randint(-SCATTER, SCATTER), y + self.random.randint(-SCATTER, SCATTER))
                if spot not in taken and 0 <= spot[0] < cols and 0 <= spot[1] < rows:
                    break
            taken.add(spot)
            Walker(self, self.grid[spot])

    def step(self):
        self.agents.shuffle_do("step")


def walk(points):
    """Relative path through the points, merging steps that keep their direction."""
    legs = []
    for (x0, y0), (x1, y1) in zip(points, points[1:]):
        d = (x1 - x0, y1 - y0)
        if legs and legs[-1][0] == d:
            legs[-1][1] += 1
        else:
            legs.append([d, 1])
    return "".join(f"l{dx * n * PITCH} {dy * n * PITCH}" for (dx, dy), n in legs)


def draw(model, type_path):
    dots = ""
    for a in model.agents:
        (hx, hy), (sx, sy) = a.home, a.trail[0]
        motion = ""
        if len(a.trail) > 1:
            motion = (f'<animateMotion dur="{(len(a.trail) - 1) * STEP_SECONDS:.2f}s" fill="freeze" '
                      f'path="m{(sx - hx) * PITCH} {(sy - hy) * PITCH}{walk(a.trail)}"/>')
        dots += f'<circle cx="{(hx + .5) * PITCH}" cy="{(hy + .5) * PITCH}" r="{DOT}">{motion}</circle>'
    # the type sets when 95% are home; the last few finish their walk while the dots fade
    done = sorted(len(a.trail) for a in model.agents)[int(len(model.agents) * .95)] * STEP_SECONDS

    def fade(start, end):
        return f'<animate attributeName="opacity" begin="{done:.2f}s" dur=".7s" from="{start}" to="{end}" fill="freeze"/>'
    return (f'<path class="still" fill="{INK}" d="{type_path}"/><g class="live"><g fill="{LIME}">{fade(1, 0)}{dots}</g>'
            f'<path fill="{INK}" opacity="0" d="{type_path}">{fade(0, 1)}</path></g>')


if __name__ == "__main__":
    lsb = SEMI.gs["H"].lsb / SEMI.upm  # the H starts exactly on the margin
    # suffix, width, margin, top of the name, role size
    for suffix, width, pad, top, role in (("", 1000, 56, 92, 24), ("-narrow", 400, 24, 66, 16)):
        size = int((width - 2 * pad) / (SEMI.width(NAME, 1, TRACK) - lsb))
        left, baseline, area = -lsb * size, round(size * .93), round(size * 1.22)
        cols, rows = int(left + SEMI.width(NAME, size, TRACK)) // PITCH + 8, area // PITCH
        name = name_cells(size, left, baseline, cols, rows)
        model = NameModel(cols, rows, name)
        while model.free:
            model.step()
            assert model.time < 400, "agents never finished the name"
        assert {a.home for a in model.agents} == name
        lines = [ROLE[0]]  # whole phrases per line, never a phrase cut in two
        for phrase in ROLE[1:]:
            joined = lines[-1] + DOT_GAP + phrase
            if MED.width(joined, role) <= width - 2 * pad:
                lines[-1] = joined
            else:
                lines.append(phrase)
        height = top + area + round(role * 1.5 * len(lines)) + pad - 12
        caption = "".join(t(MED, line, role, pad, top + area + role * (1.1 + 1.5 * i), MUT)
                          for i, line in enumerate(lines))
        body = (STYLE + panel(width, height) + label(f"MESA MODEL · {len(name):,} AGENTS", pad, top - 34) + caption
                + f'<g transform="translate({pad} {top})">{draw(model, SEMI.path(NAME, size, left, baseline, TRACK))}</g>')
        file = ASSETS / f"hero{suffix}.svg"
        file.write_text(svg(width, height, body, f"{NAME}, {', '.join(ROLE)}") + "\n", encoding="utf-8", newline="\n")
        print(file.name, file.stat().st_size, "bytes,", len(name), "agents, name", size, "px,", len(lines), "role lines")

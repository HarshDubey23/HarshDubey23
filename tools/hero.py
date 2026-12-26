"""Draws assets/hero-*.svg: agents in a Mesa model walk into place and become the name.

Every agent follows one rule: walk to the nearest free spot of the name that it can see,
otherwise wander. It sees one cell further each step. The SVG replays the recorded walks,
then the dots give way to the same letters as solid type. The role line under it is static.
Run: python tools/hero.py   (needs Mesa 4, Pillow and fontTools)
"""
import random
from pathlib import Path

import mesa
from kit import FONTS, MED, SEMI, t
from mesa.discrete_space import CellAgent, OrthogonalMooreGrid
from PIL import Image, ImageDraw, ImageFont

ASSETS = Path(__file__).resolve().parent.parent / "assets"
SEED, SCATTER, PITCH, DOT, STEP_SECONDS, TRACK = 23, 18, 4, 1.55, 0.09, -0.015
INK = {"dark": ("#f0f6fc", "#9198a1"), "light": ("#1f2328", "#59636e")}
NAME = "Harsh Dubey"
ROLE = ("AI & ML Engineer", "Safety layers for AI agents", "LLM failure research")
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


def draw(model, width, height, type_path, ink, caption):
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
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" fill="{ink}" role="img">'
            f"<title>{NAME}</title><style>.still{{display:none}}"
            "@media (prefers-reduced-motion:reduce){.still{display:inline}.live{display:none}}</style>"
            f'{caption}<path class="still" d="{type_path}"/><g class="live"><g>{fade(1, 0)}{dots}</g>'
            f'<path opacity="0" d="{type_path}">{fade(0, 1)}</path></g></svg>\n')


if __name__ == "__main__":
    # suffix, width, name size, name baseline, height of the name area, role size
    for suffix, width, size, baseline, area, role in (("", 845, 112, 104, 136, 24), ("-narrow", 400, 64, 60, 80, 17)):
        left = -SEMI.gs["H"].lsb * size / SEMI.upm  # the H starts exactly on the margin
        assert left + SEMI.width(NAME, size, TRACK) <= width, "the name is wider than the picture"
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
            if MED.width(joined, role) <= width:
                lines[-1] = joined
            else:
                lines.append(phrase)
        height = area + round(role * 1.5 * len(lines)) + 6
        type_path = SEMI.path(NAME, size, left, baseline, TRACK)
        for theme, (ink, muted) in INK.items():
            caption = "".join(t(MED, line, role, 0, area + role * (1.1 + 1.5 * i), muted)
                              for i, line in enumerate(lines))
            file = ASSETS / f"hero-{theme}{suffix}.svg"
            file.write_text(draw(model, width, height, type_path, ink, caption), encoding="utf-8", newline="\n")
        print(file.name, file.stat().st_size, "bytes,", len(name), "agents,", len(lines), "role lines")

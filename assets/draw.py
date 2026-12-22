"""Draws the README sketches as SVG. Standard library only: python assets/draw.py"""
import math
import random
import xml.etree.ElementTree as ET
from html import escape
from pathlib import Path

PAPER, INK, RED, TEAL, SUN, WHITE = "#FBF6EA", "#2B2D36", "#C4512D", "#23696B", "#F6D87A", "#FFFEFA"
FONT = "'Segoe Print','Bradley Hand','Chalkboard SE','Comic Neue','Comic Sans MS',cursive"


class Sketch:
    def __init__(self, name, w, h, title, desc):
        self.name, self.rnd = name, random.Random(name)  # seeded, so output is stable
        self.head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img">'
                     f"<title>{escape(title)}</title><desc>{escape(desc)}</desc>"
                     f'<rect width="{w}" height="{h}" rx="14" fill="{PAPER}"/>')
        self.out = []

    def j(self, v, a=1.6):
        return v + self.rnd.uniform(-a, a)

    def line(self, x1, y1, x2, y2, color=INK, w=2.2, passes=2):
        for _ in range(passes):  # two loose strokes read as pencil
            mx, my = self.j((x1 + x2) / 2, 2.6), self.j((y1 + y2) / 2, 2.6)
            self.out.append(f'<path d="M{self.j(x1):.1f} {self.j(y1):.1f}Q{mx:.1f} {my:.1f} {self.j(x2):.1f} {self.j(y2):.1f}" '
                            f'fill="none" stroke="{color}" stroke-width="{w}" stroke-linecap="round"/>')

    def poly(self, pts, fill=None, color=INK, w=2.2, close=True):
        if fill:
            self.out.append(f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="{fill}"/>')
        for a, b in zip(pts, pts[1:] + (pts[:1] if close else [])):
            self.line(*a, *b, color, w)

    def box(self, x, y, w, h, fill=WHITE, color=INK):
        self.poly([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], fill, color)

    def hatch(self, x, y, w, h, color, gap=9):
        d = gap
        while d < w + h:
            self.line(x + max(0, d - h), y + min(d, h), x + min(d, w), y + max(0, d - w), color, 1.2, 1)
            d += gap

    def circle(self, cx, cy, r, color=INK, w=2.2, fill="none"):
        for k in range(2):
            pts = [(cx + self.j(r, 1.2) * math.cos(t / 12 * math.tau), cy + self.j(r, 1.2) * math.sin(t / 12 * math.tau)) for t in range(12)]
            mid = [((a[0] + b[0]) / 2, (a[1] + b[1]) / 2) for a, b in zip(pts, pts[1:] + pts[:1])]
            d = f"M{mid[-1][0]:.1f} {mid[-1][1]:.1f}" + "".join(f"Q{p[0]:.1f} {p[1]:.1f} {m[0]:.1f} {m[1]:.1f}" for p, m in zip(pts, mid))
            self.out.append(f'<path d="{d}" fill="{fill if k == 0 else "none"}" stroke="{color}" stroke-width="{w}"/>')

    def arrow(self, x1, y1, x2, y2, color=RED):
        self.line(x1, y1, x2, y2, color, 2.8)
        a = math.atan2(y2 - y1, x2 - x1)
        for s in (2.6, -2.6):
            self.line(x2, y2, x2 + 15 * math.cos(a + s), y2 + 15 * math.sin(a + s), color, 2.8)

    def text(self, x, y, s, size=20, color=INK, anchor="start", bold=False):
        self.out.append(f'<text x="{x}" y="{y}" font-family="{FONT}" font-size="{size}" fill="{color}" text-anchor="{anchor}"'
                        f'{" font-weight=\"700\"" if bold else ""}>{escape(s)}</text>')

    def save(self):
        svg = self.head + "\n".join(self.out) + "</svg>\n"
        ET.fromstring(svg)  # fail here, not on GitHub
        (Path(__file__).parent / f"{self.name}.svg").write_text(svg, encoding="utf-8", newline="\n")


def hero():
    s = Sketch("hero", 960, 380, "A rough prompt becomes a clear one",
               "A sticky note reading 'make my landing page better' passes through /upgrade-prompt and becomes a page listing the goal, steps, limits and check.")
    s.poly([(50, 118), (300, 100), (312, 268), (62, 286)], SUN)
    s.out.append('<g transform="rotate(-4 180 190)">')
    s.text(182, 180, "make my landing", 23, anchor="middle")
    s.text(182, 214, "page better", 23, anchor="middle")
    s.out.append("</g>")
    s.text(182, 330, "what you type", 19, RED, "middle")
    s.text(424, 160, "/upgrade-prompt", 20, TEAL, "middle", True)
    s.arrow(335, 190, 512, 190)
    s.poly([(545, 38), (872, 38), (908, 74), (908, 318), (545, 318)], WHITE)
    s.poly([(872, 38), (872, 74), (908, 74)], PAPER, close=False)
    rows = [("Goal", "more visitors sign up"), ("Steps", "find 3 problems, fix"), ("Limits", "keep brand and facts"), ("Check", "mobile and desktop")]
    for i, (k, v) in enumerate(rows):
        y = 104 + i * 58
        s.line(566, y - 8, 573, y, TEAL, 3)
        s.line(573, y, 588, y - 20, TEAL, 3)
        s.text(604, y, k, 20, TEAL, bold=True)
        s.text(684, y, v, 18)
        if i < 3:
            s.line(604, y + 21, 884, y + 21, "#CFC8B6", 1.2, 1)
    s.text(727, 354, "what you paste", 19, RED, "middle")
    s.save()


def gaps():
    s = Sketch("gaps", 960, 330, "The five gaps the skill looks for",
               "Five cards: Goal, what is it for; Context, what must it know; Result, what does done look like; Limits, what must not change; Check, how is it verified.")
    s.text(480, 46, "What would the AI have to guess?", 25, anchor="middle", bold=True)
    cards = [("Goal", "what is", "it for?"), ("Context", "what must", "it know?"), ("Result", "what does", "done mean?"),
             ("Limits", "what must", "not change?"), ("Check", "how is it", "verified?")]
    for i, (k, a, b) in enumerate(cards):
        x = 30 + i * 183
        c = x + 84
        s.box(x, 78, 168, 222)
        if k == "Goal":
            for r in (34, 21, 8):
                s.circle(c, 136, r, RED if r == 8 else INK)
            s.arrow(c + 48, 100, c + 5, 133)
        elif k == "Context":
            s.poly([(c - 42, 112), (c - 14, 112), (c - 6, 122), (c + 42, 122), (c + 42, 168), (c - 42, 168)], SUN)
            s.line(c - 42, 132, c + 42, 132)
        elif k == "Result":
            s.box(c - 28, 100, 56, 72)
            for y in (116, 130):
                s.line(c - 17, y, c + 17, y, INK, 1.6, 1)
            s.line(c - 13, 152, c - 4, 162, TEAL, 3.2)
            s.line(c - 4, 162, c + 17, 140, TEAL, 3.2)
        elif k == "Limits":
            for dx in (-40, -13, 14):
                s.poly([(c + dx, 170), (c + dx, 116), (c + dx + 13, 102), (c + dx + 26, 116), (c + dx + 26, 170)], WHITE)
            s.line(c - 50, 134, c + 50, 134, RED, 3)
            s.line(c - 50, 154, c + 50, 154, RED, 3)
        else:
            s.circle(c - 8, 130, 28)
            s.line(c + 13, 151, c + 38, 174, INK, 5)
            s.line(c - 20, 130, c - 10, 141, TEAL, 3.2)
            s.line(c - 10, 141, c + 6, 119, TEAL, 3.2)
        s.text(c, 215, k, 22, TEAL, "middle", True)
        s.text(c, 249, a, 18, anchor="middle")
        s.text(c, 276, b, 18, anchor="middle")
    s.save()


def routing():
    s = Sketch("routing", 960, 440, "Which rules apply to which prompt",
               "Every prompt gets the core rules. Image and video prompts add visual detail. App and agent prompts open app-prompts.md. Claude Opus 5.6 prompts can add four model-specific fixes.")
    s.box(34, 160, 206, 118, SUN)
    s.text(137, 212, "Your prompt", 23, anchor="middle", bold=True)
    s.text(137, 246, "what is it for?", 19, anchor="middle")
    rows = [("Any AI", "core rules: fill the gaps, invent nothing", TEAL),
            ("Image or video", "subject, setting, light, style, camera", TEAL),
            ("App or agent", "opens app-prompts.md", TEAL),
            ("Claude Opus 5.6", "up to four fixes for that model", RED)]
    for i, (k, v, color) in enumerate(rows):
        y = 26 + i * 100
        s.arrow(250, 219, 372, y + 42, color)
        s.box(386, y, 540, 84)
        s.hatch(386, y, 20, 84, color)
        s.text(424, y + 36, k, 21, color, bold=True)
        s.text(424, y + 66, v, 18)
    s.save()


hero(), gaps(), routing()

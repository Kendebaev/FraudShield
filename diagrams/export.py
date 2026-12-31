"""Typeset the three source graphs for the report with fixed print layouts.

Only the declarations and connectors used here are supported. Every source
node and edge must be consumed, so topology changes require a layout update.
"""
from pathlib import Path
import re

from reportlab.pdfgen.canvas import Canvas

ROOT = Path(__file__).resolve().parent


class Figure:
    def __init__(self, name, height):
        self.path = ROOT / name
        self.labels, self.edges = {}, {}
        for line in self.path.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if line in {"flowchart LR", "end", "@startuml", "@enduml",
                        "left to right direction", "}"}:
                continue
            node = re.fullmatch(r'(?:subgraph )?(\w+)\[\(?"(.+)"\)?\]', line)
            actor = re.fullmatch(r'(?:actor|usecase) "(.+)" as (\w+)', line)
            box = re.fullmatch(r'rectangle "(.+)" \{', line)
            edge = re.fullmatch(r'(\w+) (<?-->|--\|>|--)(?:\|(.+)\|)? (\w+)', line)
            if node:
                self.labels[node[1]] = node[2]
            elif actor:
                self.labels[actor[2]] = actor[1]
            elif box:
                self.labels["boundary"] = box[1]
            elif edge:
                self.edges[edge[1], edge[4]] = edge[2], edge[3]
            else:
                raise ValueError(f"Unsupported line in {name}: {line}")
        self.c = Canvas(str(self.path.with_suffix(".pdf")), pagesize=(780, height),
                        invariant=1)
        self.c.setTitle("FraudShield / " + self.path.stem)
        self.c.setAuthor("FraudShield")
        self.c.setLineWidth(1.4)

    def text(self, x, y, text, width, bold=False, size=15):
        font = "Helvetica-Bold" if bold else "Helvetica"
        if self.c.stringWidth(text, font, size) > width:
            raise ValueError(f"Text exceeds layout width: {text}")
        self.c.setFont(font, size)
        self.c.drawCentredString(x, y - size * .34, text)

    def node(self, key, x, y, w, h, database=False):
        lines = self.labels.pop(key).split("<br/>")
        if database:
            self.c.ellipse(x, y+h-16, x+w, y+h)
            self.c.line(x, y+8, x, y+h-8)
            self.c.line(x+w, y+8, x+w, y+h-8)
            self.c.arc(x, y, x+w, y+16, 180, 180)
        else:
            self.c.rect(x, y, w, h)
        for i, line in enumerate(lines):
            baseline = y+h/2 + (len(lines)-1-2*i)*11 - (6 if database else 0)
            self.text(x+w/2, baseline, line, w-10, i == 0)

    def connect(self, start, end, x, y, a, b):
        kind, caption = self.edges.pop((start, end))
        self.c.line(x, y, a, b)
        if kind == "--":
            return
        if caption:
            if x == a:
                self.text(x+66, (y+b)/2, caption, 124, size=14)
            else:
                self.text((x+a)/2, y+13, caption, abs(a-x)-6, size=14)
        for u, v, r, s in [(x,y,a,b), (a,b,x,y)]:
            length = ((r-u)**2+(s-v)**2)**.5
            dx, dy = (r-u)/length, (s-v)/length
            p = self.c.beginPath()
            p.moveTo(r, s)
            for sign in (1, -1):
                p.lineTo(r-11*dx+sign*5*dy, s-11*dy-sign*5*dx)
            p.close()
            self.c.saveState()
            if kind == "--|>":
                self.c.setFillGray(1)
            self.c.drawPath(p, fill=1)
            self.c.restoreState()
            if kind != "<-->":
                break

    def finish(self):
        if self.labels or self.edges:
            raise ValueError(f"Unused elements: {self.labels}, {self.edges}")
        self.c.save()


def context():
    f = Figure("context.mmd", 290)
    f.node("U", 12, 176, 169, 98)
    f.node("H", 12, 16, 169, 98)
    f.node("S", 330, 16, 182, 258)
    f.node("T", 636, 176, 132, 98)
    f.node("I", 636, 16, 132, 98)
    f.connect("S", "I", 512, 65, 636, 65)
    f.connect("U", "S", 181, 241, 330, 241)
    f.connect("S", "U", 330, 197, 181, 197)
    f.connect("H", "S", 181, 81, 330, 81)
    f.connect("S", "H", 330, 37, 181, 37)
    f.connect("T", "S", 636, 225, 512, 225)
    f.finish()


def components():
    f = Figure("components.mmd", 354)
    f.c.rect(286, 12, 482, 330)
    f.text(527, 318, f.labels.pop("P"), 450, True, 17)
    f.node("W", 12, 191, 149, 94)
    f.node("A", 304, 191, 145, 94)
    f.node("M", 564, 191, 186, 94)
    f.node("G", 304, 34, 218, 104)
    f.node("D", 12, 34, 149, 104, True)
    f.node("X", 608, 34, 142, 104)
    f.connect("X", "G", 608, 86, 522, 86)
    f.connect("W", "A", 161, 238, 304, 238)
    f.connect("A", "M", 449, 238, 564, 238)
    f.connect("A", "G", 376, 191, 376, 138)
    f.connect("G", "D", 304, 86, 161, 86)
    f.finish()


def usecase():
    f = Figure("usecase.puml", 414)
    f.c.rect(224, 12, 544, 390)
    f.text(496, 379, f.labels.pop("boundary"), 500, True, 17)
    for key, y in (("U", 299), ("O", 126)):
        f.c.circle(97, y+28, 10)
        f.c.line(97, y+18, 97, y-8)
        f.c.line(74, y+9, 120, y+9)
        for x in (80, 114):
            f.c.line(97, y-8, x, y-29)
        f.text(97, y-47, f.labels.pop(key), 180, True)
    f.connect("O", "U", 97, 164, 97, 235)
    for i, key in enumerate("CESHF"):
        y = 330-i*68
        f.c.ellipse(249, y-26, 743, y+26)
        f.text(496, y, f.labels.pop(key), 458, size=16)
        f.connect("U" if i < 2 else "O", key, 120, 308 if i < 2 else 135, 249, y)
    f.finish()


if __name__ == "__main__":
    context()
    components()
    usecase()

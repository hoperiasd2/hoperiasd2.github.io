# -*- coding: utf-8 -*-
"""C01-L01 강의록의 판서 그림. 실행하면 lessons/C01-L01/assets/ 에 SVG 를 만든다.
펜은 k(검정) r(빨강) g(초록) b(파랑) 네 가지뿐이다."""
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(ROOT / "tools"))
from board import Board

OUT = ROOT / "lessons" / "C01-L01" / "assets"
OUT.mkdir(parents=True, exist_ok=True)


def save(name, b):
    (OUT / f"{name}.svg").write_text(b.svg(), encoding="utf-8")


# 01 생명의 조직 수준 ---------------------------------------------------------
b = Board("01")
b.title("Levels of biological organization", "each level has emergent properties absent from the level below")
names = [("Atom", "k"), ("Molecule", "k"), ("Organelle", "b"), ("Cell", "b"), ("Tissue", "g"),
         ("Organ", "g"), ("Organ system", "g")]
for i, (t, c) in enumerate(names):
    x = 28 + i * 124
    b.box(x, 108, 108, 44, t, c, 15)
    if i < len(names) - 1:
        b.arrow(x + 109, 130, x + 123, 130, "k", 2, 7)
b.text(28, 182, "inside one organism", 14, "k", "start", 500, True)
b.line(28, 190, 872, 190, "k", 1.4, "6 6")
upper = [("Organism", "r"), ("Population", "r"), ("Community", "r"), ("Ecosystem", "b"), ("Biosphere", "b")]
for i, (t, c) in enumerate(upper):
    x = 28 + i * 172
    b.box(x, 232, 150, 44, t, c, 16)
    if i < 4:
        b.arrow(x + 151, 254, x + 171, 254, "k", 2.2, 8)
b.text(28, 214, "organism and above", 14, "k", "start", 500, True)
rows = [(0, "Examples of emergent properties", "k"),
        (1, "Molecule: a protein folds and catalyzes; its amino acids alone do not", "b"),
        (1, "Cell: self-replication and metabolism arise only in an intact cell", "b"),
        (1, "Organ: the heart pumps blood; isolated cardiomyocytes only contract", "g"),
        (1, "Ecosystem: nutrient cycling and energy flow among species", "r")]
b.tree(28, 330, rows, 30, 17)
b.text(28, 520, "Reductionism explains parts; systems thinking explains how parts combine.", 16, "r", "start", 600)
save("fig-levels", b)

# 02 생명의 특성 ---------------------------------------------------------------
b = Board("02")
b.title("Seven properties of living systems")
rows = [("Order", "Organized from molecules to organisms", "Bacterial cell wall, cell membrane", "b"),
        ("Energy processing", "Takes up and transforms energy", "Photosynthesis; respiration", "g"),
        ("Regulation", "Keeps internal conditions within a range", "Body temperature, blood pH", "r"),
        ("Response", "Senses and reacts to stimuli", "Bacterial chemotaxis; reflex", "b"),
        ("Growth and development", "Programmed by inherited information", "Zygote to adult", "g"),
        ("Reproduction", "Genetic information is copied and passed on", "Cell division; gametes", "r"),
        ("Evolution", "Selection acts on heritable variation", "Antibiotic resistance", "k")]
b.text(40, 100, "Property", 15, "k", "start", 700); b.text(290, 100, "Meaning", 15, "k", "start", 700)
b.text(650, 100, "Example", 15, "k", "start", 700)
b.line(28, 108, 872, 108, "k", 2)
for i, (p, m, e, c) in enumerate(rows):
    y = 142 + i * 56
    b.circle(44, y - 6, 12, c, 2.6, c)
    b.text(44, y - 1, str(i + 1), 13, c, "middle", 700)
    b.text(68, y, p, 17, c, "start", 700)
    b.text(290, y, m, 15, "k", "start", 500)
    b.text(650, y, e, 15, "k", "start", 500)
    b.line(28, y + 22, 872, y + 22, "k", 1, "2 5")
b.text(28, 540, "No single property defines life; a system showing all of them together is alive.", 15, "b", "start", 600)
save("fig-properties", b)

# 03 과학적 탐구 ----------------------------------------------------------------
b = Board("03")
b.title("The scientific method")
steps = [("Observation", "b"), ("Question", "b"), ("Hypothesis", "g"), ("Prediction", "g"), ("Experiment", "r"), ("Analysis", "r")]
cx, cy, rx, ry = 270, 290, 190, 150
pos = [(cx + rx * math.cos(math.radians(-90 + 60 * i)), cy + ry * math.sin(math.radians(-90 + 60 * i))) for i in range(6)]
for i in range(6):
    x1, y1 = pos[i]; x2, y2 = pos[(i + 1) % 6]
    a = math.atan2(y2 - y1, x2 - x1)
    b.arrow(x1 + 56 * math.cos(a), y1 + 24 * math.sin(a) * 1.1, x2 - 56 * math.cos(a), y2 - 24 * math.sin(a) * 1.1, "k", 2.2, 10)
for (x, y), (t, c) in zip(pos, steps):
    b.box(x - 62, y - 22, 124, 44, t, c, 16, c)
b.text(cx, cy - 4, "Conclusion", 19, "k", "middle", 700)
b.text(cx, cy + 20, "supports / rejects", 14, "k", "middle", 500, True)
rows = [(0, "A good hypothesis", "b"), (1, "testable by experiment", "k"), (1, "falsifiable: a result could refute it", "k"),
        (1, "gives a prediction: if H, then result X", "k"),
        (0, "Experimental design", "g"), (1, "independent variable: what is changed", "k"),
        (1, "dependent variable: what is measured", "k"), (1, "control group: only the variable differs", "k"),
        (1, "replicates and statistics", "k"),
        (0, "Hypothesis vs. theory", "r"), (1, "broad, tested repeatedly, explains many facts", "k"),
        (1, "e.g. cell theory, evolution", "k")]
b.tree(520, 124, rows, 30, 15)
save("fig-method", b)

# 04 생체를 이루는 원소 -----------------------------------------------------------
b = Board("04")
b.title("Elements of the human body", "percent of body mass (approximate)")
data = [("O", 65.0, "b"), ("C", 18.5, "k"), ("H", 9.5, "g"), ("N", 3.3, "r"), ("Ca", 1.5, "k"), ("P", 1.0, "k"),
        ("K", 0.4, "k"), ("S", 0.3, "k"), ("Na", 0.2, "k"), ("Cl", 0.2, "k"), ("Mg", 0.1, "k")]
y0 = 112
for i, (el, v, c) in enumerate(data):
    y = y0 + i * 36
    b.text(60, y + 17, el, 17, c if c != "k" else "k", "end", 700)
    w = max(v / 65 * 420, 3)
    b.rect(72, y, w, 24, c if c != "k" else "k", 2, 3, c)
    b.text(72 + w + 10, y + 18, f"{v:g}", 15, "k", "start", 600)
b.rect(20, 104, 52, 142, "r", 2, 6, None, "4 4")
b.text(560, 120, "CHON  ≈ 96% of mass", 20, "r", "start", 700)
rows = [(0, "O  water and every organic molecule", "b"), (0, "C  backbone of all organic molecules", "k"),
        (0, "H  water, organic molecules; pH", "g"), (0, "N  amino acids, nucleotides", "r"),
        (0, "P  nucleic acids, ATP, phospholipids", "k"), (0, "S  Cys and Met residues", "k"),
        (0, "Ca  bone, signaling, contraction", "k"), (0, "Na, K, Cl  membrane potential", "k"),
        (0, "Mg  ATP complex, enzyme cofactor", "k"), (0, "Trace: Fe, Zn, I, Se, Cu", "k")]
b.tree(560, 160, rows, 32, 15)
b.text(28, 540, "Of the ~92 natural elements, about 25 are essential to life.", 15, "b", "start", 600)
save("fig-elements", b)

# 05 탄소 원자 -------------------------------------------------------------------
b = Board("05")
b.title("Carbon: atomic structure and valence")
ax, ay = 220, 300
b.circle(ax, ay, 40, "k", 2.5, "k"); 
b.text(ax, ay - 4, "6 p", 16, "r", "middle", 700); b.text(ax, ay + 16, "6 n", 16, "b", "middle", 700)
b.circle(ax, ay, 90, "k", 1.6, None, "4 6"); b.circle(ax, ay, 150, "k", 1.6, None, "4 6")
for a in (30, 210):
    b.dot(ax + 90 * math.cos(math.radians(a)), ay + 90 * math.sin(math.radians(a)), 7, "g")
for a in (20, 110, 200, 290):
    b.dot(ax + 150 * math.cos(math.radians(a)), ay + 150 * math.sin(math.radians(a)), 7, "g")
b.text(ax, ay + 190, "4 valence electrons in the outer shell", 15, "g", "middle", 700)
b.text(ax - 100, ay + 114, "K shell (max 2)", 13, "k", "middle", 500, True)
b.text(ax - 110, ay - 160, "L shell (max 8)", 13, "k", "middle", 500, True)
rows = [(0, "Electron configuration  1s² 2s² 2p²", "k"), (0, "Atomic number Z = number of protons = 6", "r"),
        (0, "Mass number A = protons + neutrons", "b"), (0, "Outer shell needs 4 more electrons", "g"),
        (1, "forms 4 covalent bonds", "k"), (1, "chains, branches, rings", "k"), (1, "single, double, triple bonds", "k")]
b.tree(470, 130, rows, 32, 16)
b.rect(470, 380, 400, 110, "k", 2, 8)
b.text(490, 408, "Typical valence of main elements", 15, "k", "start", 700)
for i, (el, v, c) in enumerate([("H", 1, "g"), ("O", 2, "b"), ("N", 3, "r"), ("C", 4, "k")]):
    b.text(510 + i * 90, 452, el, 26, c, "middle", 700); b.text(510 + i * 90, 474, f"{v} bond{'s' if v > 1 else ''}", 13, "k", "middle", 500)
save("fig-carbon", b)

# 06 동위원소 ----------------------------------------------------------------------
b = Board("06")
b.title("Isotopes of carbon", "same atomic number, different number of neutrons")
for i, (n, name, c) in enumerate([(6, "C-12", "b"), (7, "C-13", "g"), (8, "C-14", "r")]):
    x = 150 + i * 280
    b.circle(x, 220, 80, c, 2.5)
    b.circle(x, 220, 36, "k", 2.2)
    b.text(x, 215, "6 p", 15, "r", "middle", 700); b.text(x, 234, f"{n} n", 15, "b", "middle", 700)
    b.text(x, 340, name, 24, c, "middle", 700)
    b.text(x, 370, f"A = {6 + n}", 15, "k", "middle", 500)
info = [("98.9 % of natural carbon", "stable"), ("1.1 %  ·  stable", "NMR tracer"), ("trace  ·  radioactive", "t½ ≈ 5,730 y")]
for i, (a, bb) in enumerate(info):
    x = 150 + i * 280
    b.text(x, 400, a, 15, "k", "middle", 500); b.text(x, 424, bb, 15, "k", "middle", 600)
b.line(28, 440, 872, 440, "k", 1.4, "6 6")
rows = [(0, "Uses in biology", "k"),
        (1, "Radiocarbon dating (C-14 decays by β⁻ emission to N-14)", "r"),
        (1, "Metabolic tracing: ¹³C-glucose follows carbon through pathways", "g"),
        (1, "Medical imaging: ¹⁸F-FDG PET (positron emitter, t½ ≈ 110 min)", "b")]
b.tree(40, 468, rows, 24, 15)
save("fig-isotopes", b)

# 07 화학 결합 ---------------------------------------------------------------------
b = Board("07")
b.title("Chemical bonds in biology", "approximate energy per bond, kJ/mol")
b.text(28, 100, "strong", 14, "k", "start", 600, True); b.text(872, 100, "weak", 14, "k", "end", 600, True)
b.arrow(80, 96, 820, 96, "k", 1.8, 9)
cols = [("Covalent", "k", "≈ 350"), ("Ionic (in water)", "r", "≈ 12"), ("Hydrogen bond", "b", "≈ 4"), ("van der Waals", "g", "≈ 0.4")]
for i, (t, c, e) in enumerate(cols):
    x = 28 + i * 213
    b.rect(x, 116, 203, 330, c, 2.5, 8)
    b.text(x + 101, 146, t, 18, c, "middle", 700)
    b.text(x + 101, 174, e, 22, "k", "middle", 700)
# covalent: shared pair
b.circle(80, 262, 24, "k", 2.2); b.circle(124, 262, 24, "k", 2.2)
b.text(80, 268, "C", 17, "k", "middle", 700); b.text(124, 268, "C", 17, "k", "middle", 700)
b.dot(102, 262, 4, "k")
b.text(114, 322, "shared electron pair", 14, "k", "middle", 500)
# ionic
b.circle(300, 262, 24, "r", 2.4, "r"); b.circle(354, 262, 24, "r", 2.4, "b")
b.text(300, 268, "+", 22, "r", "middle", 700); b.text(354, 268, "–", 22, "b", "middle", 700)
b.text(326, 322, "opposite charges attract", 14, "k", "middle", 500)
# hydrogen
b.circle(493, 262, 22, "r", 2.4, "r"); b.text(493, 268, "O", 16, "r", "middle", 700)
b.circle(530, 262, 12, "k", 2); b.line(515, 262, 520, 262, "k", 2)
b.line(542, 262, 580, 262, "b", 2.6, "5 4")
b.circle(600, 262, 22, "r", 2.4, "r"); b.text(600, 268, "O", 16, "r", "middle", 700)
b.text(540, 322, "H between O or N atoms", 14, "k", "middle", 500)
# vdW
for j, (dx, dy) in enumerate([(0, 0), (34, 0)]):
    b.circle(718 + dx, 262, 18, "g", 2.4, "g")
b.text(745, 322, "induced dipoles of", 14, "k", "middle", 500); b.text(745, 340, "any nearby atoms", 14, "k", "middle", 500)
notes = [["breaks only by chemical reaction", "backbone of all biomolecules", "polar if ΔEN > 0.4 (O–H, N–H)"],
         ["weakened strongly by water", "Na⁺ / Cl⁻ in crystal; salt bridge", "ion–ion bond in proteins"],
         ["donor–acceptor pair", "base pairing, protein folding", "water-water network"],
         ["act only at close range", "many together = strong", "membrane lipid packing"]]
for i, col in enumerate(notes):
    x = 28 + i * 213
    for j, t in enumerate(col):
        b.text(x + 101, 372 + j * 22, t, 12.5, "k", "middle", 500)
b.text(28, 500, "Life depends on covalent bonds for structure and on weak bonds for reversible shape and recognition.", 15, "b", "start", 600)
b.text(28, 524, "Weak bonds: any one is easily broken, but many together give stable specificity.", 15, "k", "start", 500)
save("fig-bonds", b)

# 08 물 분자의 극성 -------------------------------------------------------------------
b = Board("08")
b.title("The water molecule is polar")
b.water(200, 230, 90, 2.7, True)
b.text(200, 178, "δ–", 26, "r", "middle", 700)
b.text(110, 340, "δ+", 24, "b", "middle", 700); b.text(290, 340, "δ+", 24, "b", "middle", 700)
b.text(200, 380, "H–O–H ≈ 104.5°  (bent)", 16, "k", "middle", 600)
b.arrow(350, 330, 350, 250, "g", 3, 12); b.text(364, 296, "net dipole", 14, "g", "start", 600)
b.text(100, 470, "O pulls bonding electrons toward itself", 15, "k", "start", 500)
rows = [(0, "Electronegativity (Pauling)", "k"), (1, "O  3.44", "r"), (1, "H  2.20", "b"), (1, "ΔEN = 1.24  →  polar covalent bond", "k"),
        (0, "Consequences", "g"), (1, "bent shape: dipoles do not cancel", "k"), (1, "partial charges: δ– on O, δ+ on H", "k"),
        (1, "attracts ions and other polar molecules", "k"), (1, "H of one molecule bonds to O of another", "k"),
        (0, "Compare CO₂", "r"), (1, "linear: two dipoles cancel, nonpolar", "k")]
b.tree(520, 120, rows, 34, 17)
save("fig-water-polar", b)

# 09 수소결합 그물 --------------------------------------------------------------------
b = Board("09")
b.title("Hydrogen bonds link water molecules")
cx, cy = 260, 290
b.water(cx, cy, 90, 1.7, True)
neigh = [(120, 140, 20), (400, 140, 160), (110, 440, -20), (410, 440, 200)]
for x, y, a in neigh:
    b.water(x, y, a, 1.7, True)
for x, y, a in neigh:
    b.line(cx + (x - cx) * 0.34, cy + (y - cy) * 0.34, cx + (x - cx) * 0.66, cy + (y - cy) * 0.66, "b", 3, "7 6")
b.text(260, 110, "hydrogen bond", 16, "b", "middle", 700)
rows = [(0, "Each water can form up to 4 H-bonds", "b"), (1, "2 as donor (its two H atoms)", "k"), (1, "2 as acceptor (lone pairs on O)", "k"),
        (0, "Liquid water", "g"), (1, "average ≈ 3.4 H-bonds per molecule", "k"), (1, "bonds break and re-form in ~ps", "k"),
        (1, "short-lived, cooperative network", "k"),
        (0, "Why the high boiling point", "r"), (1, "H₂S (no H-bonds): bp –60 °C", "k"), (1, "H₂O: bp +100 °C", "k"),
        (1, "energy is needed to break H-bonds", "k")]
b.tree(540, 150, rows, 34, 17)
b.text(540, 120, "Distance O···O ≈ 0.28 nm", 15, "k", "start", 600, True)
save("fig-hbond", b)

# 10 얼음과 액체 ------------------------------------------------------------------------
b = Board("10")
b.title("Ice is less dense than liquid water")
b.text(220, 100, "Liquid water  (0–100 °C)", 18, "b", "middle", 700)
pts = [(90, 160, 30), (210, 150, 170), (330, 170, 100), (110, 270, 250), (230, 285, 320), (350, 280, 200),
       (100, 390, 60), (225, 400, 140), (340, 395, 280)]
for x, y, a in pts:
    b.water(x, y, a, 0.9)
for i, j in [(0, 1), (1, 2), (0, 3), (1, 4), (2, 5), (3, 4), (4, 5), (3, 6), (4, 7), (5, 8)]:
    x1, y1, _ = pts[i]; x2, y2, _ = pts[j]
    b.line(x1 + (x2 - x1) * .3, y1 + (y2 - y1) * .3, x1 + (x2 - x1) * .7, y1 + (y2 - y1) * .7, "b", 2, "5 5")
b.text(220, 452, "bonds break and re-form; molecules pack closer", 14, "k", "middle", 500, True)
b.line(450, 90, 450, 470, "k", 1.4, "6 6")
b.text(670, 100, "Ice  (below 0 °C)", 18, "b", "middle", 700)
r = 52
for hx, hy in [(600, 215), (716, 215), (658, 315)]:
    vs = [(hx + r * math.cos(math.radians(30 + 60 * k)), hy + r * math.sin(math.radians(30 + 60 * k))) for k in range(6)]
    for k in range(6):
        b.line(*vs[k], *vs[(k + 1) % 6], "b", 2.4, "5 5")
    for x, y in vs:
        b.circle(x, y, 8, "r", 2.2, "r")
rows = [(0, "ρ ice  0.917 g/cm³", "r"), (0, "ρ liquid 1.000 g/cm³ (max at 4 °C)", "b"),
        (0, "fixed hexagonal lattice, 4 H-bonds each", "k")]
b.tree(470, 440, rows, 26, 15)
b.text(670, 524, "Lakes freeze from the top; the ice insulates the water below.", 14, "g", "middle", 600)
save("fig-ice", b)

# 11 물의 성질 ---------------------------------------------------------------------------
b = Board("11")
b.title("Properties of water that follow from H-bonding")
b.rect(28, 88, 424, 210, "b", 2.2, 8); b.rect(448, 88, 424, 210, "g", 2.2, 8)
b.rect(28, 298, 424, 236, "r", 2.2, 8); b.rect(448, 298, 424, 236, "k", 2.2, 8)
b.text(44, 116, "Cohesion · surface tension", 17, "b", "start", 700)
b.path("M60 170 Q240 150 420 170", "b", 3)
for k in range(8):
    x = 70 + k * 46
    b.circle(x, 190, 8, "r", 2, "r"); b.circle(x, 222, 8, "r", 2, "r"); b.line(x, 198, x, 214, "b", 2, "3 3")
    if k < 7:
        b.line(x + 8, 190, x + 38, 190, "b", 2, "3 3")
b.text(240, 262, "water–water attraction", 14, "k", "middle", 500)
b.text(240, 282, "pond skater; droplets; meniscus", 14, "k", "middle", 500, True)
b.text(464, 116, "Adhesion · capillary action", 17, "g", "start", 700)
b.line(520, 150, 520, 262, "k", 3); b.line(596, 150, 596, 262, "k", 3)
b.path("M522 190 Q558 214 594 190", "g", 3)
b.arrow(558, 252, 558, 168, "r", 2.4, 9)
b.text(640, 190, "water climbs", 14, "k", "start", 600); b.text(640, 210, "a narrow tube", 14, "k", "start", 600)
b.text(640, 240, "water–wall attraction", 14, "k", "start", 500, True)
b.text(660, 280, "xylem transport in plants", 14, "g", "middle", 600)
b.text(44, 326, "High specific heat", 17, "r", "start", 700)
b.text(44, 362, "4.18 J / (g·°C)", 24, "k", "start", 700)
rows = [(0, "absorbs heat with a small ΔT", "k"), (0, "stabilizes body and climate temperature", "k"),
        (0, "heat is spent breaking H-bonds", "k")]
b.tree(44, 396, rows, 26, 15)
b.rect(380, 340, 60, 130, "k", 2.4, 4); b.rect(384, 400, 52, 66, "b", 1.6, 2, "b")
b.arrow(410, 336, 410, 312, "r", 2.4, 8)
b.text(410, 492, "water", 13, "b", "middle", 600)
b.text(464, 326, "High heat of vaporization", 17, "k", "start", 700)
b.text(464, 362, "2,260 J / g  (40.7 kJ/mol)", 22, "r", "start", 700)
rows = [(0, "fastest molecules leave the surface", "k"), (0, "remaining liquid cools: sweating", "k"),
        (0, "evaporative cooling of leaves and skin", "k")]
b.tree(464, 396, rows, 26, 15)
for k, (x, y) in enumerate([(790, 470), (820, 440), (845, 478)]):
    b.circle(x, y, 7, "r", 2.2, "r"); b.arrow(x, y - 10, x + 4, y - 36, "k", 1.8, 7)
b.path("M780 505 H860", "b", 3)
save("fig-water-properties", b)

# 12 용매로서의 물 -------------------------------------------------------------------------
b = Board("12")
b.title("Water as a solvent")
b.text(28, 100, "Hydration shells", 18, "b", "start", 700)
b.circle(150, 230, 26, "r", 2.6, "r"); b.text(150, 237, "Na⁺", 16, "r", "middle", 700)
b.circle(340, 230, 30, "b", 2.6, "b"); b.text(340, 237, "Cl⁻", 16, "b", "middle", 700)
for k in range(6):
    a = math.radians(k * 60 + 15)
    b.water(150 + 78 * math.cos(a), 230 + 78 * math.sin(a), math.degrees(a), 0.75)
for k in range(6):
    a = math.radians(k * 60 + 45)
    b.water(340 + 84 * math.cos(a), 230 + 84 * math.sin(a), math.degrees(a) + 180, 0.75)
b.text(150, 352, "O (δ–) faces the cation", 14, "k", "middle", 600); b.text(340, 358, "H (δ+) faces the anion", 14, "k", "middle", 600)
b.line(28, 384, 450, 384, "k", 1.4, "6 6")
b.text(28, 414, "Polar and ionic substances dissolve: ions and sugars", 15, "k", "start", 600)
b.text(28, 440, "NaCl(s) → Na⁺(aq) + Cl⁻(aq)", 16, "g", "start", 600)
b.text(28, 468, "Glucose: five –OH groups form H-bonds with water", 15, "k", "start", 500)
b.line(470, 90, 470, 520, "k", 1.4, "6 6")
b.text(490, 100, "Hydrophilic vs. hydrophobic", 18, "r", "start", 700)
b.circle(620, 230, 54, "g", 2.6, "g")
b.text(620, 226, "oil", 18, "g", "middle", 700); b.text(620, 248, "(nonpolar)", 13, "g", "middle", 600)
for k in range(10):
    a = math.radians(k * 36)
    b.water(620 + 112 * math.cos(a), 230 + 96 * math.sin(a), math.degrees(a) + 180, 0.65)
b.text(620, 352, "water excludes nonpolar molecules", 14, "k", "middle", 600)
rows = [(0, "hydrophilic: ions, sugars, alcohols, amino acids", "b"), (0, "hydrophobic: hydrocarbons, fats", "g"),
        (0, "amphipathic: both: phospholipids, detergents", "r")]
b.tree(490, 400, rows, 30, 15)
b.text(490, 510, "Hydrophobic effect: membranes, protein folding", 14, "r", "start", 600)
save("fig-solvent", b)

# 13 pH 척도 ----------------------------------------------------------------------------------
b = Board("13")
b.title("pH scale", "pH = –log₁₀ [H⁺]   ·   each unit = 10-fold change in [H⁺]")
x0, x1, y = 60, 840, 150
seg = 14
cols = ["r", "r", "r", "r", "r", "k", "k", "k", "k", "b", "b", "b", "b", "b"]
for k in range(14):
    xa = x0 + (x1 - x0) * k / 14
    b.rect(xa, y, (x1 - x0) / 14, 40, cols[k], 1.2, 0, cols[k], 0.16)
    b.text(xa + (x1 - x0) / 28, y + 27, str(k), 17, cols[k], "middle", 700)
b.rect(x0, y, x1 - x0, 40, "k", 2.4, 0)
b.text(x0, y - 14, "acidic: [H⁺] > [OH⁻]", 15, "r", "start", 700)
b.text(x1, y - 14, "basic: [H⁺] < [OH⁻]", 15, "b", "end", 700)
b.text((x0 + x1) / 2, y - 14, "neutral", 15, "k", "middle", 700)
ex = [(1.5, "gastric acid", 1), (2.5, "lemon juice", 2), (5.0, "black coffee", 1), (6.5, "milk", 2),
      (7.4, "blood", 1), (8.3, "seawater", 2), (11.5, "ammonia", 1), (13, "NaOH 0.1 M", 2)]
for v, t, lvl in ex:
    xx = x0 + (x1 - x0) * (v + 0.5) / 14
    yy = y + 40 + 26 * lvl
    b.line(xx, y + 40, xx, yy, "k", 1.6)
    b.text(xx, yy + 16, t, 14, "k", "middle", 600)
rows = [(0, "Water self-ionization", "k"), (1, "H₂O ⇌ H⁺ + OH⁻", "b"), (1, "Kw = [H⁺][OH⁻] = 10⁻¹⁴ at 25 °C", "k"),
        (1, "pure water: [H⁺] = 10⁻⁷ M, pH 7", "k"),
        (0, "Physiological pH", "g"), (1, "blood 7.35–7.45; below 7.35 acidosis, above 7.45 alkalosis", "k"),
        (1, "cytosol ≈ 7.2; lysosome ≈ 4.5–5", "k"), (1, "stomach 1.5–2", "k")        ]
b.tree(40, 330, rows, 28, 16)
save("fig-ph", b)

# 14 완충계 --------------------------------------------------------------------------------------
b = Board("14")
b.title("Buffers resist pH change", "blood bicarbonate buffer: CO₂ + H₂O ⇌ H₂CO₃ ⇌ H⁺ + HCO₃⁻")
b.box(40, 130, 130, 56, "CO₂ (lung)", "k", 17)
b.eq_arrow(176, 232, 158, "k"); b.box(238, 130, 130, 56, "H₂CO₃", "b", 17, "b")
b.eq_arrow(374, 430, 158, "k"); b.box(436, 130, 150, 56, "H⁺ + HCO₃⁻", "r", 17, "r")
b.text(204, 206, "carbonic anhydrase", 13, "k", "middle", 500, True)
b.text(40, 236, "If acid is added (H⁺ rises)", 17, "r", "start", 700)
b.text(40, 262, "HCO₃⁻ + H⁺ → H₂CO₃ → CO₂ + H₂O  (CO₂ is exhaled)", 15, "k", "start", 600)
b.text(40, 300, "If base is added (H⁺ falls)", 17, "b", "start", 700)
b.text(40, 326, "H₂CO₃ → H⁺ + HCO₃⁻  (CO₂ is retained, kidney regenerates HCO₃⁻)", 15, "k", "start", 600)
rows = [(0, "Buffer = weak acid + its conjugate base", "g"), (1, "works best within ±1 unit of its pKa", "k"),
        (1, "Henderson–Hasselbalch: pH = pKa + log([A⁻]/[HA])", "k"),
        (0, "Other biological buffers", "g"), (1, "phosphate (pKa 6.8): intracellular", "k"),
        (1, "proteins, e.g. hemoglobin (His residues)", "k")]
b.tree(40, 380, rows, 27, 16)
b.rect(606, 124, 266, 68, "k", 2, 6, None, "5 4")
b.text(739, 152, "pKa (H₂CO₃/HCO₃⁻) ≈ 6.1", 14, "k", "middle", 600)
b.text(739, 176, "open system: CO₂ exhaled", 13, "k", "middle", 500)
b.text(760, 350, "pH 7.4", 40, "b", "middle", 700)
b.text(760, 380, "[HCO₃⁻] : [CO₂] ≈ 20 : 1", 15, "k", "middle", 600)
save("fig-buffer", b)

# 15 작용기 ---------------------------------------------------------------------------------------
b = Board("15")
b.title("Functional groups of biomolecules")
grp = [("Hydroxyl", "–OH", "polar; alcohols, sugars; H-bonds", "b"),
       ("Carbonyl", "C=O", "aldehyde (end) or ketone (inside); polar", "b"),
       ("Carboxyl", "–COOH", "acid; donates H⁺ → –COO⁻; amino acids, fatty acids", "r"),
       ("Amino", "–NH₂", "base; accepts H⁺ → –NH₃⁺; amino acids", "r"),
       ("Sulfhydryl", "–SH", "forms disulfide bonds (S–S); Cys", "g"),
       ("Phosphate", "–OPO₃²⁻", "charged; ATP, nucleic acids, signaling", "g"),
       ("Methyl", "–CH₃", "nonpolar; DNA methylation; hydrophobic", "k")]
b.text(36, 100, "Group", 15, "k", "start", 700); b.text(190, 100, "Formula", 15, "k", "start", 700)
b.text(340, 100, "Property and where it occurs", 15, "k", "start", 700)
b.line(28, 108, 872, 108, "k", 2)
for i, (n, f, t, c) in enumerate(grp):
    y = 148 + i * 52
    b.text(36, y, n, 18, c, "start", 700)
    b.box(180, y - 28, 130, 40, f, c, 18, c, 700, "k")
    b.text(340, y, t, 16, "k", "start", 500)
    b.line(28, y + 14, 872, y + 14, "k", 1, "2 5")
b.text(28, 534, "Functional groups, not the carbon skeleton, decide a molecule's reactivity and polarity.", 15, "b", "start", 600)
save("fig-groups", b)

# 16 거대분자 ---------------------------------------------------------------------------------------
b = Board("16")
b.title("Building and breaking polymers")
b.text(40, 100, "Dehydration synthesis", 18, "g", "start", 700)
b.box(40, 126, 90, 44, "A–OH", "b", 17); b.text(142, 154, "+", 22, "k", "middle", 700)
b.box(160, 126, 90, 44, "H–B", "b", 17)
b.arrow(266, 148, 346, 148, "g", 3, 12); b.box(356, 126, 110, 44, "A–B", "g", 17, "g")
b.text(496, 154, "+  H₂O", 20, "r", "start", 700)
b.text(40, 200, "Hydrolysis", 18, "r", "start", 700)
b.box(40, 226, 110, 44, "A–B", "g", 17, "g"); b.text(162, 254, "+  H₂O", 20, "r", "start", 700)
b.arrow(268, 248, 348, 248, "r", 3, 12)
b.box(358, 226, 90, 44, "A–OH", "b", 17); b.text(460, 254, "+", 22, "k", "middle", 700); b.box(480, 226, 90, 44, "H–B", "b", 17)
b.text(620, 130, "Condensation costs energy;", 15, "k", "start", 600)
b.text(620, 152, "hydrolysis releases it", 15, "k", "start", 600)
b.text(620, 176, "(digestion; enzyme-catalyzed)", 15, "k", "start", 500, True)
b.line(28, 300, 872, 300, "k", 1.4, "6 6")
b.text(36, 330, "Class", 15, "k", "start", 700); b.text(190, 330, "Monomer", 15, "k", "start", 700)
b.text(370, 330, "Bond formed", 15, "k", "start", 700); b.text(580, 330, "Polymer", 15, "k", "start", 700)
b.line(28, 338, 872, 338, "k", 2)
cls = [("Carbohydrate", "monosaccharide", "glycosidic", "starch, glycogen, cellulose", "g"),
       ("Protein", "amino acid", "peptide (amide)", "polypeptide", "b"),
       ("Nucleic acid", "nucleotide", "phosphodiester", "DNA, RNA", "r"),
       ("Lipid", "glycerol + fatty acids", "ester", "triglyceride (not a true polymer)", "k")]
for i, (a, m, bd, p, c) in enumerate(cls):
    y = 372 + i * 44
    b.text(36, y, a, 17, c, "start", 700); b.text(190, y, m, 15, "k", "start", 500)
    b.text(370, y, bd, 15, "k", "start", 500); b.text(580, y, p, 15, "k", "start", 500)
    b.line(28, y + 16, 872, y + 16, "k", 1, "2 5")
b.text(28, 546, "Same logic for all classes: remove H₂O to join, add H₂O to cut.", 15, "b", "start", 600)
save("fig-polymers", b)
print("그림 생성:", len(list(OUT.glob("*.svg"))))

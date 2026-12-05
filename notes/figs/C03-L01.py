# -*- coding: utf-8 -*-
"""C03-L01 (Lippincott 1–3장: 아미노산과 pH, 단백질의 구조, 공모양 단백질) 판서 그림."""
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(ROOT / "tools"))
from board import Board

OUT = ROOT / "lessons" / "C03-L01" / "assets"
OUT.mkdir(parents=True, exist_ok=True)


def save(name, b):
    (OUT / f"{name}.svg").write_text(b.svg(), encoding="utf-8")


def pts(points):
    return "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in points)


# 01 아미노산의 구조 -------------------------------------------------------------
b = Board("01")
b.title("Amino acid: structure and ionization")
# 일반 구조
b.text(60, 110, "General structure (α-amino acid)", 17, "b", "start", 700)
cx, cy = 190, 230
b.text(cx, cy + 6, "Cα", 22, "k", "middle", 700)
b.line(cx, cy - 18, cx, cy - 62, "k", 2.6); b.text(cx, cy - 72, "R", 22, "g", "middle", 700)
b.text(cx, cy - 98, "side chain", 13, "g", "middle", 500, True)
b.line(cx - 22, cy + 2, cx - 60, cy + 2, "k", 2.6); b.text(cx - 64, cy + 8, "H₃N⁺", 20, "b", "end", 700)
b.line(cx + 22, cy + 2, cx + 60, cy + 2, "k", 2.6); b.text(cx + 64, cy + 8, "COO⁻", 20, "r", "start", 700)
b.line(cx, cy + 18, cx, cy + 56, "k", 2.6); b.text(cx, cy + 82, "H", 20, "k", "middle", 700)
b.text(cx - 64, cy + 36, "amino group", 13, "b", "end", 500, True)
b.text(cx + 64, cy + 36, "carboxyl group", 13, "r", "start", 500, True)
b.text(60, 380, "Zwitterion: net charge 0 at neutral pH", 15, "k", "start", 600)
rows = [(0, "20 standard amino acids, L-configuration", "g"), (1, "only the side chain R differs", "k"),
        (1, "glycine: R = H, the only achiral one", "k"), (0, "pKa values (free amino acid)", "b"),
        (1, "α-COOH  ≈ 2", "r"), (1, "α-NH₃⁺  ≈ 9–10", "b")]
b.tree(60, 420, rows, 25, 15)
# 이온화 상태
b.text(520, 110, "Ionization states of glycine", 17, "b", "start", 700)
states = [("low pH (< 2)", "H₃N⁺–CH₂–COOH", "net +1", "r"), ("pH ≈ 6 (pI)", "H₃N⁺–CH₂–COO⁻", "net 0", "k"), ("high pH (> 10)", "H₂N–CH₂–COO⁻", "net –1", "b")]
for i, (ph, f, ch, c) in enumerate(states):
    y = 160 + i * 96
    b.rect(520, y, 340, 74, c, 2.4, 8)
    b.text(536, y + 26, ph, 14, c, "start", 700)
    b.text(536, y + 54, f, 18, "k", "start", 600)
    b.text(846, y + 54, ch, 16, c, "end", 700)
    if i < 2:
        b.arrow(690, y + 76, 690, y + 94, "k", 2.4, 8)
b.text(704, 251, "+ OH⁻", 13, "k", "start", 600, True); b.text(704, 347, "+ OH⁻", 13, "k", "start", 600, True)
b.text(520, 480, "pI = (pKa₁ + pKa₂) / 2 for a neutral side chain", 15, "g", "start", 600)
save("fig-aa-structure", b)

# 02 20가지 아미노산 분류 ------------------------------------------------------------------
b = Board("02")
b.title("The 20 amino acids by side-chain property")
groups = [("Nonpolar, aliphatic", "k", "Gly  Ala  Val  Leu  Ile  Met  Pro", "hydrophobic core of globular proteins"),
          ("Aromatic", "k", "Phe  Trp  Tyr", "Trp and Tyr absorb UV at 280 nm"),
          ("Polar, uncharged", "b", "Ser  Thr  Cys  Asn  Gln", "H-bonds; Ser/Thr –OH phosphorylated; Cys –SH → S–S"),
          ("Acidic (negative)", "r", "Asp  Glu", "carboxylate, side-chain pKa ≈ 4"),
          ("Basic (positive)", "g", "Lys  Arg  His", "Lys, Arg pKa > 10; His pKa ≈ 6")]
for i, (n, c, aas, note) in enumerate(groups):
    y = 92 + i * 66
    b.rect(28, y, 844, 58, c, 2.4, 8)
    b.text(44, y + 25, n, 17, c, "start", 700)
    b.text(44, y + 49, aas, 17, "k", "start", 700)
    b.text(420, y + 36, note, 15, "k", "start", 500)
b.text(44, 462, "Essential in humans", 16, "r", "start", 700)
b.text(44, 488, "Phe, Val, Thr, Trp, Ile, Met, His, Leu, Lys", 14, "k", "start", 500)
b.text(44, 512, "Arg: conditionally essential", 14, "k", "start", 500)
rows = [(0, "Special cases", "k"), (1, "Pro: cyclic, breaks α-helices", "k"), (1, "His: only side chain that buffers near pH 7", "k"),
        (1, "Tyr: aromatic but polar (–OH)", "k")]
b.tree(420, 462, rows, 24, 14)
save("fig-aa-classes", b)

# 03 글리신 적정곡선 -------------------------------------------------------------------------------
b = Board("03")
b.title("Titration curve of glycine", "pKa₁ = 2.34 (α-COOH), pKa₂ = 9.60 (α-NH₃⁺), pI = 5.97")
x0, y0, W, Hh = 90, 480, 380, 360   # equivalent 0..2 -> x ; pH 0..12 -> y
def X(e): return x0 + W * e / 2
def Y(ph): return y0 - Hh * ph / 12
b.line(x0, y0, x0 + W, y0, "k", 2.4); b.line(x0, y0, x0, y0 - Hh - 6, "k", 2.4)
for e in (0, 0.5, 1, 1.5, 2):
    b.line(X(e), y0, X(e), y0 + 6, "k", 2); b.text(X(e), y0 + 24, f"{e:g}", 14, "k", "middle", 600)
for ph in (0, 2, 4, 6, 8, 10, 12):
    b.line(x0 - 6, Y(ph), x0, Y(ph), "k", 2); b.text(x0 - 12, Y(ph) + 5, str(ph), 14, "k", "end", 600)
b.text(x0 + W / 2, y0 + 50, "equivalents of OH⁻ added", 14, "k", "middle", 500, True)
b.text(30, 300, "pH", 15, "k", "middle", 700)
curve = []
for i in range(1, 100):
    e = i * 0.02
    if abs(e - 1) < 0.015:
        continue
    ph = 2.34 + math.log10(e / (1 - e)) if e < 1 else 9.60 + math.log10((e - 1) / (2 - e))
    if 0.6 < ph < 11.6:
        curve.append((X(e), Y(ph)))
b.path(pts(curve), "b", 3.2)
for e, ph, lab, c in [(0.5, 2.34, "pKa₁", "r"), (1.5, 9.60, "pKa₂", "g")]:
    b.dot(X(e), Y(ph), 6, c); b.line(x0, Y(ph), X(e), Y(ph), c, 1.6, "5 4")
    b.text(X(e) + (14 if e < 1 else -14), Y(ph) + (22 if e < 1 else -12), lab, 15, c, "start" if e < 1 else "end", 700)
b.dot(X(1), Y(5.97), 6, "k"); b.text(X(1) + 12, Y(5.97) + 5, "pI 5.97", 15, "k", "start", 700)
rows = [(0, "Buffering region", "b"), (1, "pH = pKa ± 1", "k"), (1, "midpoint: [HA] = [A⁻], pH = pKa", "k"),
        (0, "Henderson–Hasselbalch", "g"), (1, "pH = pKa + log([A⁻]/[HA])", "k"),
        (0, "At the pI", "k"), (1, "net charge zero, lowest solubility", "k"),
        (1, "no migration in an electric field", "k"),
        (0, "Below pI: net positive, moves to cathode", "r"), (0, "Above pI: net negative, moves to anode", "b")]
b.tree(520, 130, rows, 32, 16)
b.text(520, 470, "Each unit of pH = 10-fold change in [H⁺]", 14, "k", "start", 500, True)
save("fig-titration", b)

# 04 펩타이드 결합 ---------------------------------------------------------------------------------
b = Board("04")
b.title("The peptide bond")
b.text(40, 100, "Condensation of two amino acids", 17, "b", "start", 700)
b.box(40, 126, 150, 52, "H₃N⁺–CH(R₁)–COO⁻", "b", 13); b.text(206, 160, "+", 24, "k", "middle", 700)
b.box(222, 126, 150, 52, "H₃N⁺–CH(R₂)–COO⁻", "g", 13)
b.arrow(388, 152, 450, 152, "k", 2.8, 11); b.text(419, 140, "– H₂O", 14, "r", "middle", 700)
b.text(466, 158, "Dipeptide  R₁–CO–NH–R₂", 16, "k", "start", 700)
b.text(40, 230, "Planar, rigid unit", 17, "b", "start", 700)
dy = 30
Cx = [(110, 350 + dy), (200, 310 + dy), (310, 350 + dy), (400, 310 + dy)]
labels = ["Cα", "C", "N", "Cα"]
for (x, y), l in zip(Cx, labels):
    b.circle(x, y, 22, "k", 2.4, "k" if l == "Cα" else None)
    b.text(x, y + 6, l, 15, "k", "middle", 700)
for i in range(3):
    sg = 1 if i % 2 == 0 else -1
    b.line(Cx[i][0] + 20, Cx[i][1] - 8 * sg, Cx[i + 1][0] - 20, Cx[i + 1][1] + 8 * sg, "k", 2.6)
b.line(200, 288 + dy, 200, 262 + dy, "r", 2.6); b.text(200, 252 + dy, "O", 17, "r", "middle", 700)
b.line(310, 374 + dy, 310, 402 + dy, "b", 2.6); b.text(310, 420 + dy, "H", 17, "b", "middle", 700)
b.rect(170, 270 + dy, 160, 170, "g", 2, 10, None, "6 5")
rows = [(0, "C–N has partial double-bond character", "g"), (1, "0.132 nm (single C–N: 0.147 nm)", "k"),
        (1, "no free rotation around C–N", "k"), (1, "usually trans; cis mainly before Pro", "k"),
        (0, "Rotation only about Cα–N (φ), Cα–C (ψ)", "b"), (0, "Chain has polarity", "r"),
        (1, "N-terminus (α-NH₃⁺) → C-terminus (COO⁻)", "k"), (0, "Stable: cleaved by proteases or strong acid", "k")]
b.tree(450, 280, rows, 30, 14)
save("fig-peptide", b)

# 05 단백질 구조의 네 수준 --------------------------------------------------------------------------------
b = Board("05")
b.title("Four levels of protein structure")
lv = [("Primary", "amino acid sequence", "peptide (covalent)", "k", "Ala–Gly–Ser–Leu–…"),
      ("Secondary", "local backbone folding", "backbone H-bonds", "b", "α-helix, β-sheet, turns"),
      ("Tertiary", "complete 3-D fold of one chain", "R-group interactions, S–S", "g", "domains, motifs"),
      ("Quaternary", "assembly of subunits", "non-covalent (S–S possible)", "r", "e.g. Hb α₂β₂")]
for i, (n, d, bd, c, ex) in enumerate(lv):
    y = 100 + i * 108
    b.box(28, y, 150, 86, n, c, 19, c)
    b.text(196, y + 24, d, 17, c, "start", 700)
    b.text(196, y + 52, "stabilized by: " + bd, 15, "k", "start", 500)
    b.text(196, y + 76, ex, 15, "k", "start", 500, True)
    if i < 3:
        b.arrow(103, y + 88, 103, y + 106, "k", 2.4, 8)
# 모식
y = 100
b.path(pts([(600, y + 20), (630, y + 60), (660, y + 20), (690, y + 60), (720, y + 20), (750, y + 60), (780, y + 20)]), "k", 2.4)
for k in range(7):
    b.circle(600 + 30 * k, y + (20 if k % 2 == 0 else 60), 6, "k", 2, "k")
y = 208
for k in range(30):
    t = k / 30 * 6 * math.pi
    b.circle(600 + 5.2 * k + 0, y + 40 + 16 * math.sin(t), 2.2, "b", 2, "b")
b.path(pts([(600 + 5.2 * k, y + 40 + 16 * math.sin(k / 30 * 6 * math.pi)) for k in range(31)]), "b", 2.6)
y = 316
b.path("M600 " + str(y + 70) + " C 630 " + str(y) + ", 670 " + str(y + 90) + ", 700 " + str(y + 30) + " S 770 " + str(y + 60) + ", 790 " + str(y + 20), "g", 3)
b.path("M690 " + str(y + 20) + " Q 710 " + str(y + 60) + ", 735 " + str(y + 50), "g", 2, dash="4 4")
for (x_, y_, t_, c_) in [(630, 408, "α", "g"), (700, 408, "β", "r"), (630, 466, "β", "r"), (700, 466, "α", "g")]:
    b.circle(x_, y_, 24, c_, 2.6, c_); b.text(x_, y_ + 6, t_, 17, c_, "middle", 700)
b.text(28, 540, "Function depends on the folded 3-D structure, which is encoded by the primary sequence.", 15, "b", "start", 600)
save("fig-levels", b)

# 06 2차 구조 -----------------------------------------------------------------------------------------------
b = Board("06")
b.title("Secondary structure: α-helix and β-sheet")
b.text(40, 100, "α-helix", 20, "b", "start", 700)
hx = []
for k in range(0, 121):
    t = k / 120 * 3.6 * 2 * math.pi * 1.1
    hx.append((130 + 40 * math.sin(t), 130 + k * 3.0))
b.path(pts(hx), "b", 3.4)
rows = [(0, "right-handed", "b"), (0, "3.6 residues per turn", "k"), (0, "rise 0.15 nm per residue", "k"), (0, "pitch 0.54 nm", "k"),
        (0, "H-bond: C=O (i) to N–H (i + 4)", "r"), (0, "R groups point outward", "g"), (0, "Pro and Gly disrupt it", "k")]
b.tree(215, 150, rows, 36, 14)
b.line(470, 90, 470, 510, "k", 1.4, "6 6")
b.text(500, 100, "β-sheet", 20, "g", "start", 700)
for r in range(4):
    y = 140 + r * 40
    if r % 2 == 0:
        b.arrow(520, y, 700, y, "g", 6, 18)
    else:
        b.arrow(700, y, 520, y, "g", 6, 18)
for r in range(3):
    y = 140 + r * 40
    for k in range(5):
        b.line(535 + k * 34, y + 8, 535 + k * 34, y + 32, "r", 1.6, "3 3")
b.text(730, 144, "N → C", 14, "k", "start", 600); b.text(730, 184, "C → N", 14, "k", "start", 600)
b.text(500, 324, "antiparallel shown: neighbors run opposite", 14, "k", "start", 500, True)
rows = [(0, "H-bonds between strands (C=O···H–N)", "r"), (0, "extended, pleated; R groups alternate", "k"),
        (0, "parallel or antiparallel", "g"), (0, "β-bend (turn) reverses direction; Pro, Gly", "b")]
b.tree(500, 372, rows, 32, 14)
save("fig-secondary", b)

# 07 3차 구조 안정화 힘 -------------------------------------------------------------------------------------------
b = Board("07")
b.title("Forces that stabilize tertiary structure")
b.path("M80 330 C 90 200, 210 150, 290 210 S 420 380, 330 440 S 110 470, 80 330 Z", "k", 3, "b")
b.text(205, 330, "folded chain", 16, "k", "middle", 600)
marks = [(150, 255, "Hydrophobic", "k"), (320, 300, "Ionic bond", "r"), (125, 395, "H-bond", "b"), (255, 425, "Disulfide S–S", "g")]
for x, y, t, c in marks:
    b.circle(x, y, 11, c, 2.6, c)
b.text(150, 235, "Hydrophobic", 13, "k", "middle", 600) if False else None
legend = [("Hydrophobic interactions", "k", "nonpolar R groups cluster inside; main driving force"),
          ("Hydrogen bonds", "b", "polar R groups and backbone"),
          ("Ionic (salt bridges)", "r", "Asp/Glu(–) with Lys/Arg(+)"),
          ("Disulfide bonds", "g", "Cys–S–S–Cys, covalent; mostly in secreted proteins")]
for i, (n, c, t) in enumerate(legend):
    y = 130 + i * 74
    b.circle(486, y - 5, 10, c, 2.6, c)
    b.text(506, y, n, 18, c, "start", 700); b.text(506, y + 26, t, 14, "k", "start", 500)
rows = [(0, "Domain: independently folding unit", "k"), (0, "Motif: recurring α/β arrangement", "k"),
        (0, "Chaperones (Hsp70, chaperonins) assist folding", "b"), (0, "Protein disulfide isomerase: correct S–S in ER", "g")]
b.tree(40, 468, rows, 24, 14)
b.text(486, 460, "Interior: hydrophobic · Surface: polar", 15, "b", "start", 700)
b.text(486, 486, "Denaturation: heat, extreme pH, urea, detergent", 14, "r", "start", 600)
b.text(486, 508, "disrupts non-covalent bonds, not peptide bonds", 14, "k", "start", 500)
save("fig-tertiary", b)

# 08 단백질 접힘 이상 --------------------------------------------------------------------------------------------------
b = Board("08")
b.title("Protein misfolding diseases")
b.box(40, 110, 140, 52, "Unfolded chain", "k", 15)
b.arrow(184, 136, 250, 136, "g", 3, 11); b.text(217, 124, "folding", 13, "g", "middle", 700)
b.box(256, 110, 120, 52, "Native", "g", 17, "g")
b.arrow(380, 136, 446, 136, "r", 3, 11); b.text(413, 124, "misfolding", 13, "r", "middle", 700)
b.box(452, 110, 140, 52, "Misfolded", "r", 17, "r")
b.arrow(596, 136, 662, 136, "r", 3, 11)
b.box(668, 110, 190, 52, "Aggregate · amyloid", "r", 15)
b.text(217, 190, "chaperones help", 13, "b", "middle", 600)
b.curve(300, 168, 250, 220, 190, 170, "b", 2, 9)
rows = [(0, "Amyloidoses: insoluble β-sheet-rich fibrils", "r"), (1, "Alzheimer disease: amyloid-β (Aβ) from APP, plaques", "k"),
        (1, "Parkinson disease: α-synuclein aggregates", "k"), (1, "Type 2 diabetes: islet amyloid polypeptide", "k"),
        (0, "Prion disease (Creutzfeldt–Jakob)", "r"), (1, "PrPᶜ (mostly α-helix) → PrPˢᶜ (β-sheet-rich)", "k"),
        (1, "PrPˢᶜ is protease-resistant and templates conversion", "k"), (1, "infectious without nucleic acid", "k"),
        (0, "Cystic fibrosis: ΔF508 CFTR misfolds, degraded", "b")]
b.tree(60, 250, rows, 30, 16)
save("fig-misfolding", b)

# 09 미오글로빈과 헤모글로빈 -------------------------------------------------------------------------------------------------
b = Board("09")
b.title("Myoglobin and hemoglobin")
b.text(40, 100, "Myoglobin", 20, "b", "start", 700)
b.ellipse(150, 230, 90, 80, "b", 3, "b")
b.rect(120, 205, 60, 50, "r", 2.6, 6, "r"); b.text(150, 236, "heme", 15, "r", "middle", 700)
rows = [(0, "monomer, 153 residues", "k"), (0, "8 α-helices (A–H), no β-sheet", "k"), (0, "stores O₂ in muscle", "b"),
        (0, "hyperbolic O₂ binding", "k")]
b.tree(40, 350, rows, 28, 15)
b.line(400, 90, 400, 462, "k", 1.4, "6 6")
b.text(430, 100, "Hemoglobin A (α₂β₂)", 20, "g", "start", 700)
for (x, y, t, c) in [(520, 200, "α", "g"), (620, 200, "β", "r"), (520, 290, "β", "r"), (620, 290, "α", "g")]:
    b.circle(x, y, 40, c, 3, c); b.text(x, y - 10, t, 20, c, "middle", 700)
    b.rect(x - 12, y + 2, 24, 22, "r", 2, 3, "r")
b.text(740, 210, "heme in each", 14, "k", "start", 500); b.text(740, 230, "subunit", 14, "k", "start", 500)
rows = [(0, "tetramer: 2 α (141) + 2 β (146 residues)", "k"), (0, "4 hemes bind 4 O₂", "k"), (0, "transports O₂ in blood", "g"),
        (0, "cooperative binding, sigmoidal curve", "g")]
b.tree(430, 350, rows, 28, 15)
b.text(40, 492, "Heme: protoporphyrin IX + Fe²⁺ (4 N of porphyrin, proximal His F8; O₂ binds the 6th site)", 15, "r", "start", 600)
b.text(40, 520, "Fe³⁺ (methemoglobin) cannot bind O₂ ·  CO binds heme with ≈ 200-fold higher affinity than O₂", 14, "k", "start", 500)
save("fig-mb-hb", b)

# 10 산소 해리 곡선 ------------------------------------------------------------------------------------------------------------------
b = Board("10")
b.title("Oxygen-binding curves")
x0, y0, W, Hh = 80, 470, 420, 330
def X(p): return x0 + W * p / 100
def Y(s): return y0 - Hh * s
b.line(x0, y0, x0 + W + 10, y0, "k", 2.4); b.line(x0, y0, x0, y0 - Hh - 10, "k", 2.4)
for p in (0, 20, 40, 60, 80, 100):
    b.line(X(p), y0, X(p), y0 + 6, "k", 2); b.text(X(p), y0 + 24, str(p), 14, "k", "middle", 600)
for s in (0, 0.5, 1.0):
    b.line(x0 - 6, Y(s), x0, Y(s), "k", 2); b.text(x0 - 10, Y(s) + 5, f"{int(s*100)}", 14, "k", "end", 600)
b.text(x0 + W / 2, y0 + 50, "pO₂ (mmHg)", 14, "k", "middle", 500, True)
b.text(x0, y0 - Hh - 22, "O₂ saturation (%)", 14, "k", "start", 600)
mb = [(X(p), Y(p / (p + 1))) for p in [0.1, 0.3, 0.6, 1, 1.5, 2.5, 4, 6, 10, 16, 30, 50, 80, 100]]
hb = [(X(p), Y(p ** 2.8 / (p ** 2.8 + 26 ** 2.8))) for p in range(0, 101, 4)]
b.path(pts(mb), "b", 3.4); b.path(pts(hb), "r", 3.4)
b.text(X(52), Y(0.99) - 10, "Mb", 17, "b", "start", 700)
b.text(X(66), Y(0.80) + 22, "Hb", 17, "r", "start", 700)
for p, c in [(26, "r")]:
    b.line(x0, Y(0.5), X(p), Y(0.5), c, 1.6, "5 4"); b.line(X(p), Y(0.5), X(p), y0, c, 1.6, "5 4")
b.text(X(26) + 8, y0 - 8, "P50 Hb ≈ 26", 14, "r", "start", 700)
b.text(x0 + 6, Y(0.5) - 8, "P50 Mb ≈ 1", 14, "b", "start", 700)
b.text(X(40), y0 - 8, "tissue", 14, "k", "end", 600) if False else None
rows = [(0, "Lungs (pO₂ ≈ 100): Hb ≈ 98 % saturated", "k"), (0, "Resting tissue (pO₂ ≈ 40): Hb ≈ 75 %", "k"),
        (0, "Hb releases about 25 % of its O₂ at rest", "g"), (0, "Mb holds O₂ until pO₂ is very low (muscle store)", "b"),
        (0, "Sigmoid shape = cooperativity", "r"), (1, "binding of one O₂ raises affinity of the others", "k"),
        (1, "T (tense) state → R (relaxed) state", "k")]
b.tree(540, 150, rows, 34, 14.5)
save("fig-o2-curves", b)

# 11 알로스테릭 효과 -------------------------------------------------------------------------------------------------------------------
b = Board("11")
b.title("Allosteric regulation of hemoglobin", "curves are schematic")
x0, y0, W, Hh = 80, 460, 380, 300
def X(p): return x0 + W * p / 100
def Y(s): return y0 - Hh * s
b.line(x0, y0, x0 + W + 10, y0, "k", 2.4); b.line(x0, y0, x0, y0 - Hh - 10, "k", 2.4)
for p in (0, 25, 50, 75, 100):
    b.line(X(p), y0, X(p), y0 + 6, "k", 2); b.text(X(p), y0 + 24, str(p), 14, "k", "middle", 600)
b.text(x0 + W / 2, y0 + 48, "pO₂ (mmHg)", 14, "k", "middle", 500, True)
def curve(p50): return [(X(p), Y(p ** 2.8 / (p ** 2.8 + p50 ** 2.8))) for p in range(0, 101, 4)]
b.path(pts(curve(19)), "g", 3.2); b.path(pts(curve(26)), "k", 3.2); b.path(pts(curve(38)), "r", 3.2)
b.text(X(14), Y(0.9), "left", 15, "g", "end", 700); b.text(X(78), Y(0.62), "right", 15, "r", "start", 700)
b.text(X(52), Y(0.74), "normal", 15, "k", "start", 700)
b.arrow(X(38), Y(0.30), X(48), Y(0.30), "r", 2.6, 9)
rows = [(0, "Right shift: lower O₂ affinity, more O₂ unloaded", "r"), (1, "↑ H⁺ (↓ pH): Bohr effect", "k"), (1, "↑ CO₂ in tissues", "k"),
        (1, "↑ 2,3-bisphosphoglycerate (2,3-BPG)", "k"), (1, "↑ temperature", "k"),
        (0, "Left shift: higher affinity", "g"), (1, "fetal Hb (α₂γ₂): binds 2,3-BPG weakly", "k"), (1, "↓ H⁺, ↓ 2,3-BPG, CO poisoning", "k")]
b.tree(500, 130, rows, 31, 14.5)
b.text(500, 410, "2,3-BPG: made from glycolysis intermediate 1,3-BPG;", 14, "k", "start", 500)
b.text(500, 432, "binds a pocket between the β chains and stabilizes T state;", 14, "k", "start", 500)
b.text(500, 454, "rises at altitude and in chronic hypoxia", 14, "k", "start", 500)
save("fig-allosteric", b)

# 12 헤모글로빈 질환 ----------------------------------------------------------------------------------------------------------------------------
b = Board("12")
b.title("Hemoglobinopathies")
cols = [("HbS: sickle cell disease", "r", [
            "β chain residue 6: Glu → Val (point mutation)",
            "HbS polymerizes when deoxygenated",
            "red cells sickle: occlusion, hemolysis",
            "homozygous: disease; carriers resist malaria",
            "hydroxyurea raises HbF, reduces sickling"]),
        ("HbC disease", "b", ["β chain residue 6: Glu → Lys", "mild hemolytic anemia", "HbC crystals in red cells"]),
        ("Thalassemias", "g", ["reduced synthesis of α or β globin chains",
                               "unpaired chains precipitate, hemolysis", "α-thal: gene deletions (4 α genes)",
                               "β-thal: mostly point mutations (2 β genes)", "HbA₂ (α₂δ₂) and HbF increase in β-thal"]),
        ("HbA1c (glycation)", "k", ["non-enzymatic glucose attachment to Hb β chain", "reflects mean glucose over 2–3 months",
                                    "monitoring marker in diabetes"])]
b.rect(28, 90, 420, 230, "r", 2.4, 8); b.rect(452, 90, 420, 230, "b", 2.4, 8)
b.rect(28, 330, 420, 210, "g", 2.4, 8); b.rect(452, 330, 420, 210, "k", 2.4, 8)
pos = [(28, 90), (452, 90), (28, 330), (452, 330)]
order = [cols[0], cols[1], cols[2], cols[3]]
for (x, y), (n, c, rows) in zip(pos, order):
    b.text(x + 16, y + 30, n, 18, c, "start", 700)
    for i, r in enumerate(rows):
        b.arrow(x + 18, y + 55 + i * 32 - 5, x + 30, y + 55 + i * 32 - 5, c, 1.8, 7)
        b.text(x + 38, y + 55 + i * 32, r, 13.5, "k", "start", 500)
save("fig-hemoglobinopathy", b)

# 13 대형 도표: 20가지 아미노산 전체 ------------------------------------------------------------------------------
b = Board("13", 900, 960)
b.title("The 20 standard amino acids", "name · symbols · side chain · class · remarks (side-chain pKa where relevant)")
cols = [(30, "Amino acid"), (190, "3 / 1"), (270, "Side chain (R)"), (520, "Class"), (650, "Remarks")]
for x, t in cols:
    b.text(x, 108, t, 15, "k", "start", 700)
b.line(24, 118, 876, 118, "k", 2.4)
AA = [("Glycine", "Gly G", "–H", "nonpolar", "k", "achiral; flexible; collagen"),
      ("Alanine", "Ala A", "–CH₃", "nonpolar", "k", "helix former"),
      ("Valine", "Val V", "–CH(CH₃)₂", "nonpolar", "k", "essential; branched-chain"),
      ("Leucine", "Leu L", "–CH₂–CH(CH₃)₂", "nonpolar", "k", "essential; branched-chain"),
      ("Isoleucine", "Ile I", "–CH(CH₃)–CH₂–CH₃", "nonpolar", "k", "essential; branched-chain"),
      ("Methionine", "Met M", "–CH₂–CH₂–S–CH₃", "nonpolar", "k", "essential; start residue"),
      ("Proline", "Pro P", "cyclic: Cα–N ring", "nonpolar", "k", "breaks helix; imino acid"),
      ("Phenylalanine", "Phe F", "–CH₂–C₆H₅", "aromatic", "k", "essential; precursor of Tyr"),
      ("Tryptophan", "Trp W", "–CH₂–indole", "aromatic", "k", "essential; A280"),
      ("Tyrosine", "Tyr Y", "–CH₂–C₆H₄–OH", "aromatic, polar", "b", "pKa ≈ 10.1; phosphorylated"),
      ("Serine", "Ser S", "–CH₂–OH", "polar", "b", "phosphorylated; O-glycosylation"),
      ("Threonine", "Thr T", "–CH(OH)–CH₃", "polar", "b", "essential; phosphorylated"),
      ("Cysteine", "Cys C", "–CH₂–SH", "polar", "b", "pKa ≈ 8.2; forms S–S"),
      ("Asparagine", "Asn N", "–CH₂–CO–NH₂", "polar", "b", "N-glycosylation site"),
      ("Glutamine", "Gln Q", "–CH₂–CH₂–CO–NH₂", "polar", "b", "major N carrier in blood"),
      ("Aspartate", "Asp D", "–CH₂–COO⁻", "acidic", "r", "pKa ≈ 3.7"),
      ("Glutamate", "Glu E", "–CH₂–CH₂–COO⁻", "acidic", "r", "pKa ≈ 4.3"),
      ("Lysine", "Lys K", "–(CH₂)₄–NH₃⁺", "basic", "g", "essential; pKa ≈ 10.5"),
      ("Arginine", "Arg R", "–(CH₂)₃–NH–C(=NH₂⁺)–NH₂", "basic", "g", "pKa ≈ 12.5; guanidinium"),
      ("Histidine", "His H", "–CH₂–imidazole", "basic", "g", "pKa ≈ 6.0; buffers near pH 7")]
for i, (n, sy, r, cl, c, nt) in enumerate(AA):
    y = 148 + i * 39
    if i % 2 == 0:
        b.rect(24, y - 24, 852, 36, c, 0, 0, c, 0.07)
    b.text(30, y, n, 16, c, "start", 700); b.text(190, y, sy, 16, "k", "start", 600)
    b.text(270, y, r, 15, "k", "start", 500); b.text(520, y, cl, 15, c, "start", 600)
    b.text(650, y, nt, 13.5, "k", "start", 500)
b.line(24, 148 + 19 * 39 + 14, 876, 148 + 19 * 39 + 14, "k", 2)
b.text(30, 926, "Essential: Phe, Val, Thr, Trp, Ile, Met, His, Leu, Lys (Arg conditionally).  Nonpolar → buried; charged and polar → surface.", 13.5, "b", "start", 600)
save("fig-aa-table", b)
print("그림 생성:", len(list(OUT.glob("*.svg"))))

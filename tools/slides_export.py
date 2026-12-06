#!/usr/bin/env python3
"""slides/<id>.pptx → lessons/<id>/slides/NN.jpg + lessons/<id>/<id>-slides.pdf (강의 페이지의 슬라이드 갤러리용)."""
import shutil, subprocess, sys, tempfile
from pathlib import Path
from PIL import Image
ROOT = Path(__file__).resolve().parent.parent
for lid in sys.argv[1:]:
    t = Path(tempfile.mkdtemp())
    subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", str(t), str(ROOT / "slides" / f"{lid}.pptx")], check=True, capture_output=True)
    subprocess.run(["pdftoppm", "-r", "80", "-png", str(t / f"{lid}.pdf"), str(t / "p")], check=True)
    out = ROOT / "lessons" / lid / "slides"
    out.mkdir(parents=True, exist_ok=True)
    for old in out.glob("*.jpg"):
        old.unlink()
    for k, f in enumerate(sorted(t.glob("p-*.png")), 1):
        Image.open(f).convert("RGB").save(out / f"{k:02d}.jpg", quality=78, optimize=True)
    shutil.copy(t / f"{lid}.pdf", ROOT / "lessons" / lid / f"{lid}-slides.pdf")
    print(lid, k, "장")

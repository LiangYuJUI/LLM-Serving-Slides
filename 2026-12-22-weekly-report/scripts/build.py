#!/usr/bin/env python3
"""Compile the December 22 weekly report and render page previews."""
from pathlib import Path
import re
import shutil
import subprocess

import pymupdf as fitz
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
SOURCE = "2026-12-22-Weekly-Research-Report.tex"
BUILD = ROOT / "output" / "build"
PDF_OUT = ROOT / "output" / "pdf" / "2026-12-22-Weekly-Research-Report.pdf"
QA = ROOT / "output" / "qa"


def compile_twice():
    BUILD.mkdir(parents=True, exist_ok=True)
    log = ""
    for _ in range(2):
        run = subprocess.run(
            ["pdflatex", "-interaction=nonstopmode", "-halt-on-error",
             f"-output-directory={BUILD}", SOURCE],
            cwd=ROOT, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
        )
        log = run.stdout
        if run.returncode:
            raise SystemExit(log[-6000:])
    problems = re.findall(
        r"^.*(?:Overfull \\hbox|Overfull \\vbox|Underfull \\vbox|Undefined control).*$",
        (BUILD / "2026-12-22-Weekly-Research-Report.log").read_text(errors="replace"),
        re.M,
    )
    if problems:
        raise SystemExit("LaTeX layout warnings:\n" + "\n".join(problems))
    return BUILD / "2026-12-22-Weekly-Research-Report.pdf"


def render(pdf):
    doc = fitz.open(pdf)
    if len(doc) != 33:
        raise SystemExit(f"expected 33 pages, found {len(doc)}")
    page_dir = QA / "pages"
    page_dir.mkdir(parents=True, exist_ok=True)
    for stale in page_dir.glob("slide-*.png"):
        stale.unlink()
    thumbs = []
    for index, page in enumerate(doc, 1):
        ratio = page.rect.width / page.rect.height
        if abs(ratio - 16 / 9) > 0.002:
            raise SystemExit(f"page {index} is not 16:9 ({ratio:.4f})")
        pix = page.get_pixmap(matrix=fitz.Matrix(2.5, 2.5), alpha=False)
        image = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
        image.save(page_dir / f"slide-{index:02}.png")
        thumb = image.copy()
        thumb.thumbnail((460, 260))
        thumbs.append(thumb)
    columns, cell_w, cell_h = 3, 460, 280
    rows = (len(thumbs) + columns - 1) // columns
    montage = Image.new("RGB", (columns * cell_w, rows * cell_h), "#e6edf2")
    draw = ImageDraw.Draw(montage)
    for index, thumb in enumerate(thumbs):
        x, y = (index % columns) * cell_w, (index // columns) * cell_h
        montage.paste(thumb, (x, y))
        draw.text((x + 8, y + 258), str(index + 1), fill="#243748")
    montage.save(QA / "montage.png")
    doc.close()


def main():
    pdf = compile_twice()
    PDF_OUT.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(pdf, PDF_OUT)
    render(PDF_OUT)
    print(f"PASS: 33 pages, no overfull boxes, PDF {PDF_OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()

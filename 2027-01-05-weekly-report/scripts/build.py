#!/usr/bin/env python3
"""Compile the January 5 weekly report, figures, and page previews."""
from pathlib import Path
import json
import re
import shutil
import subprocess

import pymupdf as fitz
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
SOURCE = "2027-01-05-Weekly-Research-Report.tex"
BUILD = ROOT / "output" / "build"
PDF_OUT = ROOT / "output" / "pdf" / "2027-01-05-Weekly-Research-Report.pdf"
QA = ROOT / "output" / "qa"
ASSET_FIG = ROOT / "assets" / "interconnect-validation" / "figures"
FIGURES = [
    "rack-interconnect",
    "kv-pd-setup",
    "kv-overlap-timeline",
]
REQUIRED = [
    SOURCE,
    "frames-interconnect.tex",
    "frames-tokencake.tex",
    "frames-tokencake-appendix.tex",
    "frames-helium.tex",
    "frames-helium-appendix.tex",
    "frames-kvcomm.tex",
    "frames-kvcomm-appendix.tex",
    "frames-comparison.tex",
    "evidence/helium-source-mapping.md",
    "evidence/kvcomm-source-mapping.md",
    "README.md",
    "deck_manifest.json",
    "evidence/source-mapping.md",
    "evidence/numerical-validation.md",
    "evidence/visual-qa.md",
    "scripts/validate.py",
    "assets/interconnect-validation/SOURCE_MANIFEST.md",
    "assets/kv-transfer-timing-validation/SOURCE_MANIFEST.md",
    *[f"figures/{name}.tex" for name in FIGURES],
]
MANIFEST = json.loads((ROOT / "deck_manifest.json").read_text())
CFG = next(iter(MANIFEST.values()))
EXPECTED_PAGES = CFG["main_slides"] + CFG["backup_slides"]
RASTER_FIGURES = CFG.get("raster_figures", [])


def require_sources():
    missing = [path for path in [*REQUIRED, *RASTER_FIGURES] if not (ROOT / path).is_file()]
    if missing:
        raise SystemExit("missing required sources:\n" + "\n".join(missing))


def compile_figures():
    fig_dir = ROOT / "figures"
    build_fig = BUILD / "figures"
    build_fig.mkdir(parents=True, exist_ok=True)
    ASSET_FIG.mkdir(parents=True, exist_ok=True)
    for name in FIGURES:
        run = subprocess.run(
            ["pdflatex", "-interaction=nonstopmode", "-halt-on-error",
             f"-output-directory={build_fig}", f"{name}.tex"],
            cwd=fig_dir, text=True, errors="replace", stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
        )
        if run.returncode:
            raise SystemExit(run.stdout[-6000:])
        produced = build_fig / f"{name}.pdf"
        if not produced.is_file() or produced.stat().st_size < 1000:
            raise SystemExit(f"figure PDF missing or empty: {produced}")
        shutil.copy2(produced, fig_dir / f"{name}.pdf")
        shutil.copy2(produced, ASSET_FIG / f"{name}.pdf")


def compile_twice():
    BUILD.mkdir(parents=True, exist_ok=True)
    log = ""
    for _ in range(2):
        run = subprocess.run(
            ["pdflatex", "-interaction=nonstopmode", "-halt-on-error",
             f"-output-directory={BUILD}", SOURCE],
            cwd=ROOT, text=True, errors="replace", stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
        )
        log = run.stdout
        if run.returncode:
            raise SystemExit(log[-6000:])
    problems = re.findall(
        r"^.*(?:Overfull \\hbox|Overfull \\vbox|Underfull \\vbox|Undefined control|"
        r"undefined references|Reference .* undefined|not found).*$",
        (BUILD / "2027-01-05-Weekly-Research-Report.log").read_text(errors="replace"),
        re.M,
    )
    if problems:
        raise SystemExit("LaTeX layout warnings:\n" + "\n".join(problems))
    return BUILD / "2027-01-05-Weekly-Research-Report.pdf"


def render(pdf):
    doc = fitz.open(pdf)
    if len(doc) != EXPECTED_PAGES:
        raise SystemExit(f"expected {EXPECTED_PAGES} pages, found {len(doc)}")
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


def write_summary(pdf):
    summary = {
        "status": "PASS",
        "pages": EXPECTED_PAGES,
        "main_slides": CFG["main_slides"],
        "backup_slides": CFG["backup_slides"],
        "pdf": str(PDF_OUT.relative_to(ROOT)),
        "figures": [f"figures/{name}.pdf" for name in FIGURES],
        "raster_figures": RASTER_FIGURES,
        "reference_figures": CFG.get("reference_figures", []),
        "qa_pages": "output/qa/pages",
        "montage": "output/qa/montage.png",
    }
    (QA / "build-summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(f"PASS: {EXPECTED_PAGES} pages, no overfull boxes, PDF {PDF_OUT.relative_to(ROOT)}")


def main():
    require_sources()
    BUILD.mkdir(parents=True, exist_ok=True)
    QA.mkdir(parents=True, exist_ok=True)
    compile_figures()
    pdf = compile_twice()
    PDF_OUT.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(pdf, PDF_OUT)
    render(PDF_OUT)
    write_summary(PDF_OUT)


if __name__ == "__main__":
    main()

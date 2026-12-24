#!/usr/bin/env python3
"""Compile the Phase B.5 model-switching slides and page previews."""
from pathlib import Path
import json
import re
import shutil
import subprocess

import pymupdf as fitz
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
SOURCE = "2026-12-29-Phase-B5-Model-Switching.tex"
BUILD = ROOT / "output" / "build" / "phase-b5"
PDF_OUT = ROOT / "output" / "pdf" / "2026-12-29-Phase-B5-Model-Switching.pdf"
QA = ROOT / "output" / "qa" / "phase-b5"
FIGURES = [
    "session_turn_model_diversity.pdf",
    "model_switching_by_boundary.pdf",
    "turn_boundary_switch_position.pdf",
    "tool_model_filtering_effect.pdf",
]
INSPECTED_FIGURES = FIGURES
REQUIRED = [
    SOURCE,
    "frames-model-switching.tex",
    "evidence/phase-b5-source-mapping.md",
    *[f"figures/{name}" for name in INSPECTED_FIGURES],
]
EXPECTED_PAGES = 3


def require_sources():
    missing = [path for path in REQUIRED if not (ROOT / path).is_file()]
    if missing:
        raise SystemExit("missing required sources:\n" + "\n".join(missing))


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
        r"^.*(?:Overfull \\hbox|Overfull \\vbox|Underfull \\vbox|Undefined control|"
        r"undefined references|Reference .* undefined|not found).*$",
        (BUILD / "2026-12-29-Phase-B5-Model-Switching.log").read_text(errors="replace"),
        re.M,
    )
    if problems:
        raise SystemExit("LaTeX layout warnings:\n" + "\n".join(problems))
    return BUILD / "2026-12-29-Phase-B5-Model-Switching.pdf"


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
    montage = Image.new("RGB", (columns * cell_w, cell_h), "#e6edf2")
    draw = ImageDraw.Draw(montage)
    for index, thumb in enumerate(thumbs):
        x, y = (index % columns) * cell_w, (index // columns) * cell_h
        montage.paste(thumb, (x, y))
        draw.text((x + 8, y + 258), str(index + 1), fill="#243748")
    montage.save(QA / "montage.png")
    doc.close()


def write_summary():
    summary = {
        "status": "PASS",
        "pages": EXPECTED_PAGES,
        "pdf": str(PDF_OUT.relative_to(ROOT)),
        "figures": [f"figures/{name}" for name in FIGURES],
        "qa_pages": "output/qa/phase-b5/pages",
        "montage": "output/qa/phase-b5/montage.png",
        "research_commit": "2bc1a6a61e128844f730f59b2f3643d9a47ed032",
    }
    QA.mkdir(parents=True, exist_ok=True)
    (QA / "build-summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(
        f"PASS: {EXPECTED_PAGES} pages, no overfull boxes, PDF {PDF_OUT.relative_to(ROOT)}"
    )


def main():
    require_sources()
    BUILD.mkdir(parents=True, exist_ok=True)
    QA.mkdir(parents=True, exist_ok=True)
    pdf = compile_twice()
    PDF_OUT.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(pdf, PDF_OUT)
    render(PDF_OUT)
    write_summary()


if __name__ == "__main__":
    main()

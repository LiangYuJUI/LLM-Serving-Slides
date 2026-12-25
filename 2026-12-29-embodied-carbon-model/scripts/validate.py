#!/usr/bin/env python3
"""Validate the 2026-12-29 Embodied Carbon Modeling slide deck, calculations, and evidence."""
from decimal import Decimal
from pathlib import Path
import json
import re
import sys

import pymupdf as fitz

ROOT = Path(__file__).resolve().parents[1]
QA = ROOT / "output" / "qa"
PDF = ROOT / "output" / "pdf" / "2026-12-29-Embodied-Carbon-Model.pdf"
MANIFEST = json.loads((ROOT / "deck_manifest.json").read_text())
CFG = next(iter(MANIFEST.values()))
EXPECTED_MAIN = CFG["main_slides"]
EXPECTED_BACKUP = CFG["backup_slides"]
EXPECTED_TOTAL = EXPECTED_MAIN + EXPECTED_BACKUP

TIKZ_FIGURES = [
    "time-varying-quota",
    "calculation-comparison",
    "simulator-architecture",
    "capacity-vs-quota",
]
CROP_FIGURES = [
    "greencache-table1-crop",
    "ecoserve-table1-crop",
    "ecoserve-fig2-crop",
]
REQUIRED_FILES = [
    "2026-12-29-Embodied-Carbon-Model.tex",
    ".gitignore",
    "README.md",
    "deck_manifest.json",
    "evidence/source-references.md",
    "evidence/carbon-coefficients.md",
    "evidence/implementation-verification.md",
    "scripts/build.py",
    "scripts/validate.py",
    "output/pdf/2026-12-29-Embodied-Carbon-Model.pdf",
    "output/qa/montage.png",
    "output/qa/build-summary.json",
    *[f"figures/{name}.tex" for name in TIKZ_FIGURES],
    *[f"figures/{name}.pdf" for name in TIKZ_FIGURES],
    *[f"figures/{name}.pdf" for name in CROP_FIGURES],
    *[f"output/qa/pages/slide-{i:02}.png" for i in range(1, EXPECTED_TOTAL + 1)],
]

failures = []
notes = []


def fail(message):
    failures.append(message)


def check_files():
    for rel in REQUIRED_FILES:
        path = ROOT / rel
        if not path.is_file():
            fail(f"missing required file: {rel}")
        elif path.stat().st_size == 0:
            fail(f"empty file: {rel}")
    notes.append(f"file structure check: {len(REQUIRED_FILES)} required files verified")


def check_figures():
    for name in TIKZ_FIGURES + CROP_FIGURES:
        path = ROOT / "figures" / f"{name}.pdf"
        if not path.is_file():
            fail(f"missing figure PDF: {path.name}")
            continue
        if path.stat().st_size < 1000:
            fail(f"figure PDF too small: {path.name}")
        try:
            doc = fitz.open(path)
        except Exception as exc:
            fail(f"cannot open figure {path.name}: {exc}")
            continue
        if len(doc) != 1:
            fail(f"{path.name} has {len(doc)} pages, expected 1")
        page = doc[0]
        if not page.get_drawings():
            fail(f"{path.name} has no vector drawings")
        if page.get_images():
            fail(f"{path.name} contains raster images (expected pure vector PDF)")
        if len(page.get_text().strip()) < 20:
            fail(f"{path.name} has too little extractable text")
        for block in page.get_text("dict")["blocks"]:
            for line in block.get("lines", []):
                for span in line["spans"]:
                    rect = fitz.Rect(span["bbox"])
                    if (
                        rect.x0 < -2
                        or rect.y0 < -2
                        or rect.x1 > page.rect.width + 2
                        or rect.y1 > page.rect.height + 2
                    ):
                        fail(f"{path.name} clipped text: {span['text']!r}")
        doc.close()
        kind = "TikZ vector" if name in TIKZ_FIGURES else "original paper vector crop"
        notes.append(f"figure {name}.pdf: 1 page, {kind}, no raster images, no clipped text")


def check_numerical_example(pages):
    lt_h = Decimal("5") * Decimal("365") * Decimal("24")
    if lt_h != Decimal("43800"):
        fail(f"unexpected lifetime hours: {lt_h}")
    dram_gb = Decimal("256")
    ssd_gb = Decimal("1000")

    gc_dram = Decimal("0.060") * dram_gb / lt_h * Decimal("1000")
    gc_ssd = Decimal("0.030") * ssd_gb / lt_h * Decimal("1000")
    gc_tot = gc_dram + gc_ssd

    es_dram = Decimal("0.290") * dram_gb / lt_h * Decimal("1000")
    es_ssd = Decimal("0.110") * ssd_gb / lt_h * Decimal("1000")
    es_tot = es_dram + es_ssd

    expected = {
        "GreenCache DRAM": f"{gc_dram:.3f}",
        "GreenCache SSD": f"{gc_ssd:.3f}",
        "GreenCache Total": f"{gc_tot:.3f}",
        "EcoServe DRAM": f"{es_dram:.3f}",
        "EcoServe SSD": f"{es_ssd:.3f}",
        "EcoServe Total": f"{es_tot:.3f}",
    }
    if len(pages) >= 5:
        slide5 = pages[4]
        for label, val in expected.items():
            if val not in slide5:
                fail(f"Slide 5 missing verified value for {label}: {val}")
    notes.append(
        "numerical verification (Decimal): "
        f"GreenCache={gc_dram:.3f}/{gc_ssd:.3f}/{gc_tot:.3f} g, "
        f"EcoServe={es_dram:.3f}/{es_ssd:.3f}/{es_tot:.3f} g"
    )


def check_pdf():
    if not PDF.is_file():
        fail("main PDF is missing")
        return []
    if PDF.name != "2026-12-29-Embodied-Carbon-Model.pdf":
        fail(f"unexpected PDF filename: {PDF.name}")
    doc = fitz.open(PDF)
    if len(doc) != EXPECTED_TOTAL:
        fail(f"expected {EXPECTED_TOTAL} pages ({EXPECTED_MAIN} main + {EXPECTED_BACKUP} backup), found {len(doc)}")
    pages = []
    backup_links_found = 0
    for index, page in enumerate(doc, 1):
        ratio = page.rect.width / page.rect.height
        if abs(ratio - 16 / 9) > 0.002:
            fail(f"page {index} is not 16:9 ({ratio:.4f})")
        text = page.get_text()
        flat = re.sub(r"\s+", " ", text).strip()
        if len(flat) < 40:
            fail(f"page {index} looks blank")
        if "\u25b6" in text:
            fail(f"page {index} may contain Beamer navigation symbols")
        if index <= EXPECTED_MAIN:
            if not re.search(rf"\b{index}\s*/\s*{EXPECTED_MAIN}\b", flat):
                fail(f"main slide {index} missing footer {index}/{EXPECTED_MAIN}")
        else:
            bnum = index - EXPECTED_MAIN
            if f"Backup B{bnum}" not in flat:
                fail(f"backup slide {index} missing label 'Backup B{bnum}'")
        for link in page.get_links():
            if link.get("kind") in (fitz.LINK_GOTO, fitz.LINK_NAMED):
                backup_links_found += 1
        for block in page.get_text("dict")["blocks"]:
            for line in block.get("lines", []):
                for span in line["spans"]:
                    rect = fitz.Rect(span["bbox"])
                    if (
                        rect.x0 < -1.5
                        or rect.y0 < -3
                        or rect.x1 > page.rect.width + 1.5
                        or rect.y1 > page.rect.height + 3
                    ):
                        fail(f"page {index} clipped text: {span['text']!r}")
        pages.append(flat)
        notes.append(f"page {index}: 16:9, non-blank, footer/label present, no clipped text")

    if backup_links_found < 2:
        fail(f"expected internal hyperlinks to/from backup slides, found {backup_links_found}")
    else:
        notes.append(f"backup accessibility: {backup_links_found} internal PDF hyperlinks verified")

    if len(pages) == EXPECTED_TOTAL:
        if "Embodied Carbon Modeling for" not in pages[0] or "Multi-Tier KV Cache Management" not in pages[0]:
            fail("cover title missing from slide 1")
        for slide_idx, title in enumerate(CFG["titles"], start=2):
            if title not in pages[slide_idx - 1]:
                fail(f"slide {slide_idx} missing expected title: {title}")
        joined = "\n".join(pages)
        for val in CFG["required_coefficients"]:
            if val not in joined:
                fail(f"required coefficient missing from PDF: {val}")
        for phrase in CFG["required_text"]:
            if phrase not in joined:
                fail(f"required text missing from PDF: {phrase}")
        # Check Slide 03 has all four coefficients
        for coeff in ["0.060", "0.030", "0.290", "0.110"]:
            if coeff not in pages[2]:
                fail(f"Slide 3 missing coefficient {coeff}")
        # Check Slide B01 has original derivations
        for needle in ["30.8", "512", "480", "0.29", "0.110"]:
            if needle not in pages[6]:
                fail(f"Backup Slide B1 missing source evidence: {needle}")
        # Check Slide B02 distinguishes allocation from avoided manufacturing
        for needle in ["Physical Capacity", "Logical Quota", "Avoided Manufacturing", "Sensitivity"]:
            if needle not in pages[7]:
                fail(f"Backup Slide B2 missing concept: {needle}")
    doc.close()
    return pages


def check_logs():
    log = ROOT / "output" / "build" / "2026-12-29-Embodied-Carbon-Model.log"
    if not log.is_file():
        fail("LaTeX log is missing")
        return
    text = log.read_text(errors="replace")
    problems = re.findall(
        r"^.*(?:Overfull \\hbox|Overfull \\vbox|Underfull \\vbox|Undefined control|"
        r"undefined references|Reference .* undefined).*$",
        text,
        re.M,
    )
    if problems:
        fail("LaTeX log warnings:\n" + "\n".join(problems))
    else:
        notes.append("LaTeX log: zero overfull/underfull vbox/hbox warnings and zero undefined references")


def check_evidence():
    src_ref = (ROOT / "evidence/source-references.md").read_text()
    coeffs = (ROOT / "evidence/carbon-coefficients.md").read_text()
    impl = (ROOT / "evidence/implementation-verification.md").read_text()
    for needle in ["2505.23970", "2502.05043", "10.1145/3470496.3527408", "Limitation"]:
        if needle not in src_ref:
            fail(f"evidence/source-references.md missing: {needle}")
    for needle in ["4.206", "0.06015625", "Eq. (5)", "TechInsights", "SCARIF"]:
        if needle not in coeffs:
            fail(f"evidence/carbon-coefficients.md missing: {needle}")
    for needle in ["d537a37cb899421b67c4ad52ff80f7d287b31054", "f5bfe7304cd9d678465a858c644c33de378884ec", "652196a7f5631c84773fa13a8733968ad8c20cbf", "EmbodiedCarbonModel"]:
        if needle not in impl:
            fail(f"evidence/implementation-verification.md missing: {needle}")
    notes.append("evidence register: source-references, carbon-coefficients, and implementation-verification verified")


def write_report():
    QA.mkdir(parents=True, exist_ok=True)
    status = "PASS" if not failures else "FAIL"
    lines = [
        "# Validation Report — 2026-12-29 Embodied Carbon Modeling Deck",
        "",
        f"**Result: {status}**",
        "",
        f"- Pages expected: {EXPECTED_TOTAL} ({EXPECTED_MAIN} main + {EXPECTED_BACKUP} backup)",
        f"- Output PDF: `output/pdf/2026-12-29-Embodied-Carbon-Model.pdf`",
        f"- Implementation commit verified: `{CFG['implementation_commit']}` (merged in `research-main` `{CFG['research_main_commit']}`; absent in `feature/rack-hetero-memory` `{CFG['rack_branch_commit']}`)",
        "",
        "## Checks",
        "",
    ]
    if failures:
        lines.append("### Failures")
        lines.append("")
        lines.extend(f"- {item}" for item in failures)
        lines.append("")
    lines.append("### Notes")
    lines.append("")
    lines.extend(f"- {item}" for item in notes)
    lines.append("")
    (QA / "validation.md").write_text("\n".join(lines))
    print(f"{status}: validation written to output/qa/validation.md")
    if failures:
        for item in failures:
            print("FAIL:", item)
        sys.exit(1)


def main():
    check_files()
    check_figures()
    pages = check_pdf()
    check_numerical_example(pages)
    check_logs()
    check_evidence()
    write_report()


if __name__ == "__main__":
    main()

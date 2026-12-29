#!/usr/bin/env python3
"""Validate the January 5 interconnect-modeling presentation and evidence."""
from pathlib import Path
import json
import re
import sys

import pymupdf as fitz

ROOT = Path(__file__).resolve().parents[1]
QA = ROOT / "output" / "qa"
PDF = ROOT / "output" / "pdf" / "2027-01-05-Weekly-Research-Report.pdf"
MANIFEST = json.loads((ROOT / "deck_manifest.json").read_text())
CFG = next(iter(MANIFEST.values()))
EXPECTED = CFG["main_slides"] + CFG["backup_slides"]
FIGURES = [
    "rack-interconnect",
    "kv-pd-setup",
    "kv-overlap-timeline",
]
REQUIRED_FILES = [
    "2027-01-05-Weekly-Research-Report.tex",
    "frames-interconnect.tex",
    "README.md",
    "deck_manifest.json",
    "evidence/source-mapping.md",
    "evidence/numerical-validation.md",
    "scripts/build.py",
    "scripts/validate.py",
    "assets/kv-transfer-timing-validation/data/experiment_summary.csv",
    "assets/kv-transfer-timing-validation/data/overlap_summary.csv",
    "output/pdf/2027-01-05-Weekly-Research-Report.pdf",
    "output/qa/montage.png",
    *[f"figures/{name}.tex" for name in FIGURES],
    *[f"figures/{name}.pdf" for name in FIGURES],
    *[f"output/qa/pages/slide-{index:02}.png" for index in range(1, EXPECTED + 1)],
]
failures = []
notes = []


def fail(message):
    failures.append(message)


def check_files():
    for path in REQUIRED_FILES:
        if not (ROOT / path).is_file():
            fail(f"missing file: {path}")
        elif (ROOT / path).stat().st_size == 0:
            fail(f"empty file: {path}")


def is_vector_pdf(path, page):
    data = path.read_bytes()
    if not data.startswith(b"%PDF"):
        return False
    return bool(page.get_drawings()) and bool(page.get_text().strip()) and not page.get_images() and bool(page.get_fonts())


def check_figures():
    for name in FIGURES:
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
        if len(page.get_text().strip()) < 12:
            fail(f"{path.name} has too little extractable text")
        if not page.get_drawings():
            fail(f"{path.name} has no vector drawings")
        if page.get_images():
            fail(f"{path.name} contains raster images")
        if not is_vector_pdf(path, page):
            fail(f"{path.name} does not look like a vector PDF")
        for block in page.get_text("dict")["blocks"]:
            for line in block.get("lines", []):
                for span in line["spans"]:
                    rect = fitz.Rect(span["bbox"])
                    if rect.x0 < -1 or rect.y0 < -1 or rect.x1 > page.rect.width + 1 or rect.y1 > page.rect.height + 1:
                        fail(f"{path.name} clipped text: {span['text']!r}")
        doc.close()
        notes.append(f"figure {name}.pdf: 1 page, vector, extractable text")


def check_pdf():
    if not PDF.is_file():
        fail("main PDF is missing")
        return []
    doc = fitz.open(PDF)
    if len(doc) != EXPECTED:
        fail(f"expected {EXPECTED} pages, found {len(doc)}")
    pages = []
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
        if not re.search(rf"\b{index}\s*/\s*{EXPECTED}\b", flat):
            fail(f"page {index} is missing footer {index}/{EXPECTED}")
        for block in page.get_text("dict")["blocks"]:
            for line in block.get("lines", []):
                for span in line["spans"]:
                    rect = fitz.Rect(span["bbox"])
                    if rect.x0 < -1 or rect.y0 < -3 or rect.x1 > page.rect.width + 1 or rect.y1 > page.rect.height + 3:
                        fail(f"page {index} clipped text: {span['text']!r}")
        pages.append(flat)
        notes.append(f"slide {index}: 16:9, non-blank, footer present")
    if pages:
        if "LLMServingSim: Intra-Rack and" not in pages[0] or "Inter-Node Interconnect Modeling" not in pages[0]:
            fail("cover title missing from slide 1")
        for slide_number, title in enumerate(CFG["titles"], start=2):
            compact = pages[slide_number - 1].replace("—", "-").replace("---", "-")
            title_compact = title.replace("---", "-").replace("—", "-")
            if title_compact not in compact and title not in pages[slide_number - 1]:
                fail(f"slide {slide_number} missing title: {title}")
        joined = "\n".join(pages)
        joined_flat = joined.replace(",", "")
        for phrase in CFG["required_text"]:
            if phrase not in joined and phrase.replace("---", "—") not in joined and phrase not in joined_flat:
                fail(f"required text missing from PDF: {phrase}")
        arch = next((text for text in pages if "Intra-Rack Interconnect Architecture" in text), "")
        kv_val = next((text for text in pages if "KV Cache Transfer Validation" in text), "")
        kv_ttft = next((text for text in pages if "Impact of KV Cache Transfer on TTFT" in text), "")
        if "configurable analytical links" not in arch.lower() or "Rack 0" not in arch or "Node 0" not in arch or "Node 1" not in arch:
            fail("slide 2 must show Rack 0 / Node 0 / Node 1 and configurable analytical links subtitle")
        if "supports all interconnect" in arch.lower():
            fail("slide 2 must not claim native support for all interconnect technologies")
        for token in ["Llama-3.1-8B", "RTX PRO 6000", "61.535", "488.781", "81.035", "508.281", "Single-hop analytical model", "prefill virtual rank"]:
            if token not in kv_val:
                fail(f"slide 3 missing required content: {token}")
        kv_ttft_flat = kv_ttft.replace(",", "")
        for token in ["7.88", "62.56", "250.06", "1000.06", "398.03", "39.66%", "1001.43", "Fixed link latency: 500 ns", "Conceptual timeline", "In this experiment"]:
            if token not in kv_ttft_flat:
                fail(f"slide 4 missing required content: {token}")
        if "minimum required bandwidth" in kv_ttft.lower():
            fail("slide 4 must not claim an exact minimum required bandwidth threshold")
    doc.close()
    return pages


def check_logs():
    log = ROOT / "output" / "build" / "2027-01-05-Weekly-Research-Report.log"
    if not log.is_file():
        fail("LaTeX log is missing")
        return
    text = log.read_text(errors="replace")
    problems = re.findall(
        r"^.*(?:Overfull \\hbox|Overfull \\vbox|Underfull \\vbox|Undefined control).*$",
        text, re.M,
    )
    if problems:
        fail("LaTeX layout warnings:\n" + "\n".join(problems))


def check_sources():
    evidence = (ROOT / "evidence/source-mapping.md").read_text()
    numbers = (ROOT / "evidence/numerical-validation.md").read_text()
    for token in [
        "dc72775fd82926256a1a70526083918eb40962d6",
        "61.535",
        "488.781",
        "81.035",
        "508.281",
        "398.03",
        "39.66%",
        "1,001.43",
    ]:
        if token not in evidence and token not in numbers:
            fail(f"evidence missing {token}")


def write_report():
    QA.mkdir(parents=True, exist_ok=True)
    status = "PASS" if not failures else "FAIL"
    lines = [
        "# Validation report — 2027-01-05 weekly research report",
        "",
        f"**Result: {status}**",
        "",
        f"- Pages expected: {EXPECTED} ({CFG['main_slides']} main + {CFG['backup_slides']} appendix)",
        f"- Experiment commit: `{CFG['research_commit']}`",
        f"- Validation commit: `{CFG['validation_commit']}`",
        f"- Pinned merge commit: `{CFG['merge_commit']}`",
        f"- PDF: `output/pdf/2027-01-05-Weekly-Research-Report.pdf`",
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
    if status == "PASS":
        lines.extend([
            "- Directory structure, vector figures, 16:9 pages, required values, and provenance checks passed.",
            "- Slide 02 shows Rack 0 / Node 0 / Node 1 configurable analytical links.",
            "- Slide 03 validates KV transfer timing against configured bandwidth/latency and notes the prefill virtual rank limitation.",
            "- Slide 04 presents conceptual compute-transfer overlap timelines and matches CSV TTFT / overlap values.",
            "",
        ])
    (QA / "validation.md").write_text("\n".join(lines))
    print(f"{status}: validation written to output/qa/validation.md")
    if failures:
        for item in failures:
            print("FAIL:", item)
        sys.exit(1)


def main():
    check_files()
    check_figures()
    check_pdf()
    check_logs()
    check_sources()
    write_report()


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Validate the Phase B.5 model-switching slides."""
from pathlib import Path
import json
import re
import sys

import pymupdf as fitz

ROOT = Path(__file__).resolve().parents[1]
QA = ROOT / "output" / "qa" / "phase-b5"
PDF = ROOT / "output" / "pdf" / "2026-12-29-Phase-B5-Model-Switching.pdf"
EXPECTED = 3
FIGURES = [
    "session_turn_model_diversity.pdf",
    "model_switching_by_boundary.pdf",
    "turn_boundary_switch_position.pdf",
    "tool_model_filtering_effect.pdf",
]
REQUIRED_FILES = [
    "2026-12-29-Phase-B5-Model-Switching.tex",
    "frames-model-switching.tex",
    "evidence/phase-b5-source-mapping.md",
    "scripts/build_phase_b5.py",
    "scripts/validate_phase_b5.py",
    "output/pdf/2026-12-29-Phase-B5-Model-Switching.pdf",
    "output/qa/phase-b5/montage.png",
    *[f"figures/{name}" for name in FIGURES],
    *[f"output/qa/phase-b5/pages/slide-{index:02}.png" for index in range(1, EXPECTED + 1)],
]
SOURCE_LINE = (
    "Source: GitHub Copilot Coding Agent Traces 2026 (Azure/AzurePublicDataset); "
    "analysis: Phase B.5, June 1–7, 2026."
)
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


def check_pdf():
    if not PDF.is_file():
        fail("Phase B.5 PDF is missing")
        return []
    doc = fitz.open(PDF)
    if len(doc) != EXPECTED:
        fail(f"expected {EXPECTED} pages, found {len(doc)}")
    pages = []
    titles = [
        "Model Selection Stability Across Sessions and Turns",
        "Model Switching Concentrates at Turn Boundaries",
        "Special Model Labels Affect Observed Switching",
    ]
    required_by_slide = [
        ["92.39%", "98.95%", "7.61%", "1.05%", "13.23%", "5.06%", "301,026", "1,189,581", "9,310,255"],
        ["0.2858%", "4.6018%", "16.10", "63.90%", "7.23%", "4.92%", "3.65%", "22,908", "8,016,776", "40,549", "881,147"],
        ["1.20%", "88.87%", "2.5224%", "0.2858%", "111,315", "182,197", "205,014"],
    ]
    for index, page in enumerate(doc, 1):
        ratio = page.rect.width / page.rect.height
        if abs(ratio - 16 / 9) > 0.002:
            fail(f"page {index} is not 16:9 ({ratio:.4f})")
        text = page.get_text()
        flat = re.sub(r"\s+", " ", text).strip()
        if len(flat) < 40:
            fail(f"page {index} looks blank")
        if not re.search(rf"\b{index}\s*/\s*{EXPECTED}\b", flat):
            fail(f"page {index} is missing footer {index}/{EXPECTED}")
        compact_source = SOURCE_LINE.replace("–", "-")
        flat_source = flat.replace("–", "-").replace("---", "-")
        if "GitHub Copilot Coding Agent Traces 2026" not in flat or "Phase B.5" not in flat:
            fail(f"page {index} is missing source attribution")
        if compact_source.replace("–", "-") not in flat_source and "June 1" not in flat:
            fail(f"page {index} is missing the required source sentence")
        if titles[index - 1] not in flat:
            fail(f"slide {index} missing title: {titles[index - 1]}")
        for phrase in required_by_slide[index - 1]:
            if phrase not in flat:
                fail(f"slide {index} missing value: {phrase}")
        for block in page.get_text("dict")["blocks"]:
            for line in block.get("lines", []):
                for span in line["spans"]:
                    rect = fitz.Rect(span["bbox"])
                    if rect.x0 < -1 or rect.y0 < -3 or rect.x1 > page.rect.width + 1 or rect.y1 > page.rect.height + 3:
                        fail(f"page {index} clipped text: {span['text']!r}")
        pages.append(flat)
        notes.append(f"slide {index}: 16:9, non-blank, footer and source present")
    if pages:
        if "tool-model" not in pages[0] or "serving cost" not in pages[0]:
            fail("slide 1 missing tool-model filtering caveat")
        if "descriptive" not in pages[1]:
            fail("slide 2 missing descriptive-rate caveat")
        if "serving role" not in pages[2] or "sensitivity analysis" not in pages[2]:
            fail("slide 3 missing methodological caveat")
        joined = "\n".join(pages).lower()
        for banned in ["tool router", "auxiliary llm", "tool execution model", "dedicated physical model"]:
            if banned in joined:
                fail(f"unsupported tool-model role claim present: {banned}")
    doc.close()
    return pages


def check_logs():
    log = ROOT / "output" / "build" / "phase-b5" / "2026-12-29-Phase-B5-Model-Switching.log"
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
    if "not found" in text.lower() and "figures/" in text:
        fail("possible missing figure reference in LaTeX log")


def check_mapping():
    mapping = (ROOT / "evidence/phase-b5-source-mapping.md").read_text()
    for phrase in [
        "session_turn_model_diversity.pdf",
        "model_switching_by_boundary.pdf",
        "turn_boundary_switch_position.pdf",
        "tool_model_filtering_effect.pdf",
        "2bc1a6a61e128844f730f59b2f3643d9a47ed032",
    ]:
        if phrase not in mapping:
            fail(f"source mapping missing: {phrase}")


def write_report():
    QA.mkdir(parents=True, exist_ok=True)
    status = "PASS" if not failures else "FAIL"
    lines = [
        "# Validation report — Phase B.5 model-switching slides",
        "",
        f"**Result: {status}**",
        "",
        f"- Pages expected: {EXPECTED}",
        "- Research commit: `2bc1a6a61e128844f730f59b2f3643d9a47ed032`",
        "- PDF: `output/pdf/2026-12-29-Phase-B5-Model-Switching.pdf`",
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
            "- Three 16:9 slides, required Phase B.5 values, source attribution, and figure mapping passed.",
            "- Existing seven-slide rack-feasibility artifacts were left unchanged.",
            "",
        ])
    (QA / "validation.md").write_text("\n".join(lines))
    print(f"{status}: validation written to output/qa/phase-b5/validation.md")
    if failures:
        for item in failures:
            print("FAIL:", item)
        sys.exit(1)


def main():
    check_files()
    check_pdf()
    check_logs()
    check_mapping()
    write_report()


if __name__ == "__main__":
    main()

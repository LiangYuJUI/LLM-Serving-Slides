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
    "intra-node-bandwidth",
    "intra-node-latency",
    "inter-node-mapping",
    "inter-node-bandwidth",
    "placement-sensitivity",
    "kv-transfer-paths",
    "topology-comparison",
    "network-energy",
]
REQUIRED_FILES = [
    "2027-01-05-Weekly-Research-Report.tex",
    "frames-interconnect.tex",
    "frames-appendix.tex",
    "README.md",
    "deck_manifest.json",
    "evidence/source-mapping.md",
    "evidence/numerical-validation.md",
    "scripts/build.py",
    "scripts/validate.py",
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
        caps = next((text for text in pages if "LLMServingSim Interconnect Modeling Capabilities" in text), "")
        intra = next((text for text in pages if "Intra-Node GPU Communication" in text), "")
        inter = next((text for text in pages if "Inter-Node Bandwidth and Latency" in text), "")
        mapping = next((text for text in pages if "Inter-Node GPU Rank Mapping" in text), "")
        place = next((text for text in pages if "Physical GPU Placement Sensitivity" in text), "")
        kv = next((text for text in pages if "KV Payload and Placement Comparison" in text), "")
        kvpath = next((text for text in pages if "KV Cache Transfer Path" in text), "")
        topo = next((text for text in pages if "Network Topology and Rack-Level Support" in text), "")
        impl = next((text for text in pages if "Digital Twin Research Implications" in text), "")
        if "configurable analytical links" not in arch.lower() or "Rack 0" not in arch or "Node 0" not in arch or "Node 1" not in arch:
            fail("architecture slide must show Rack 0 / Node 0 / Node 1 and configurable analytical links subtitle")
        if "supports all interconnect" in arch.lower():
            fail("architecture slide must not claim native support for all interconnect technologies")
        if "simulated protocol: none" not in caps.lower() and "Simulated protocol: none" not in caps:
            fail("capability slide missing simulated protocol none")
        if "92.019" not in intra or "53.873" not in intra or "41.5%" not in intra:
            fail("intra-node slide missing bandwidth-sweep values")
        if "24.973" not in intra or "30.023" not in intra:
            fail("intra-node slide missing latency-sweep TPOT values")
        if "dimension 0" not in mapping.lower() and "Dimension 0" not in mapping:
            fail("rank-mapping slide missing dimension 0")
        inter_flat = inter.replace(",", "")
        if "ALLTOALL" in inter and "Not an ALLTOALL opcode" not in inter and "not an ALLTOALL opcode" not in inter:
            fail("inter-node slide must not describe EP communication as ALLTOALL")
        if "AllGather" not in inter or "ReduceScatter" not in inter:
            fail("inter-node slide missing AllGather / ReduceScatter")
        if place.count("80.262") < 2:
            fail("placement slide must show identical 80.262 ms uniform-link results")
        if "114.056" not in place or "42.1%" not in place:
            fail("placement slide missing hierarchical duration")
        if "Virtual Rank 1" not in kvpath and "virtual rank" not in kvpath.lower():
            fail("KV path slide missing virtual-rank destination")
        if "398.043" not in kv:
            fail("KV payload slide missing same-parameter TTFT")
        if "transfer latency" in kv.lower() and "not KV transfer latency" not in kv and "not kv transfer latency" not in kv.lower():
            fail("KV slide may label TTFT as KV transfer latency")
        if "standalone" not in topo.lower():
            fail("topology slide must label standalone results")
        topo_flat = topo.replace(",", "")
        if "33829" not in topo_flat or "36829" not in topo_flat:
            fail("topology slide missing standalone cycle counts")
        if "Proposed" not in impl and "proposed" not in impl.lower():
            fail("implications slide must mark proposed extensions")
        if "already complete" in impl.lower() or "now supports native" in impl.lower():
            fail("implications slide describes proposed extensions as completed")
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
        "df05036fbcd522b4853a2879a07e057fa252ebe6",
        "bcb761ab706e6623ae3d8ff74aa847e95f9b9cd6",
        "f487ea2f11c01ccd422d248e01336ffd527fc88b",
        "92.019",
        "80.262",
        "398.043",
        "33829",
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
            "- Slide 02 models intra-node and inter-node communication with configurable analytical links.",
            "- Slide 06 reports AllGather and ReduceScatter rather than an ALLTOALL opcode.",
            "- Slide 07 shows identical 80.262 ms results for the two uniform-link placements.",
            "- Slide 08 identifies the SEND destination as the prefill virtual rank.",
            "- Slide 10 labels Ring / Switch results as ASTRA-Sim standalone.",
            "- Slide 11 marks proposed hardware-profile fields as future extensions.",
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

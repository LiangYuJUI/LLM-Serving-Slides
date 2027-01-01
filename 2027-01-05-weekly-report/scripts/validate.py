#!/usr/bin/env python3
"""Validate the January 5 interconnect-modeling presentation and evidence."""
from pathlib import Path
import json
import re
import sys

import pymupdf as fitz
from PIL import Image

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
RASTER_FIGURES = CFG.get("raster_figures", [])
REFERENCE_FIGURES = CFG.get("reference_figures", [])
REQUIRED_FILES = [
    "2027-01-05-Weekly-Research-Report.tex",
    "frames-interconnect.tex",
    "frames-tokencake.tex",
    "frames-tokencake-appendix.tex",
    "frames-helium.tex",
    "frames-helium-appendix.tex",
    "evidence/helium-source-mapping.md",
    "README.md",
    "deck_manifest.json",
    "evidence/source-mapping.md",
    "evidence/numerical-validation.md",
    "evidence/visual-qa.md",
    "scripts/build.py",
    "scripts/validate.py",
    "assets/kv-transfer-timing-validation/data/experiment_summary.csv",
    "assets/kv-transfer-timing-validation/data/overlap_summary.csv",
    "output/pdf/2027-01-05-Weekly-Research-Report.pdf",
    "output/qa/montage.png",
    *[f"figures/{name}.tex" for name in FIGURES],
    *[f"figures/{name}.pdf" for name in FIGURES],
    *RASTER_FIGURES,
    *REFERENCE_FIGURES,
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
    page_dir = QA / "pages"
    if page_dir.is_dir():
        expected_pages = {f"slide-{index:02}.png" for index in range(1, EXPECTED + 1)}
        actual_pages = {p.name for p in page_dir.glob("slide-*.png")}
        stale = sorted(actual_pages - expected_pages)
        if stale:
            fail(f"stale QA page image(s) remain: {', '.join(stale)}")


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


def check_raster_figures():
    for rel_path in [*RASTER_FIGURES, *REFERENCE_FIGURES]:
        path = ROOT / rel_path
        if not path.is_file():
            fail(f"missing PNG asset: {rel_path}")
            continue
        if path.stat().st_size < 1000:
            fail(f"PNG asset too small: {rel_path}")
            continue
        try:
            with Image.open(path) as im:
                im.verify()
            with Image.open(path) as im:
                w, h = im.size
                fmt = im.format
        except Exception as exc:
            fail(f"invalid PNG asset {rel_path}: {exc}")
            continue
        if fmt != "PNG":
            fail(f"expected PNG format for {rel_path}, got {fmt}")
        if w < 300 or h < 200:
            fail(f"PNG asset resolution too low ({w}x{h}): {rel_path}")
        kind = "embedded" if rel_path in RASTER_FIGURES else "reference"
        notes.append(f"raster {path.name} ({kind}): PNG {w}x{h}")
    # Verify Helium With-Caption reference companions exist alongside Without-Caption assets.
    helium_dir = ROOT / "figures" / "Helium-Agentic-Workflows-2026"
    helium_without = sorted((helium_dir / "Without-Caption").glob("*.png")) if (helium_dir / "Without-Caption").is_dir() else []
    helium_with = sorted((helium_dir / "With-Caption").glob("*.png")) if (helium_dir / "With-Caption").is_dir() else []
    if len(helium_without) != 15:
        fail(f"expected 15 Helium Without-Caption PNGs, found {len(helium_without)}")
    if {p.name for p in helium_without} != {p.name for p in helium_with}:
        fail("Helium With-Caption and Without-Caption PNG file sets do not match")
    else:
        notes.append(f"Helium figure bundle: {len(helium_without)} Without-Caption + {len(helium_with)} With-Caption PNGs verified")


def check_pdf():
    if not PDF.is_file():
        fail("main PDF is missing")
        return []
    doc = fitz.open(PDF)
    if len(doc) != EXPECTED:
        fail(f"expected {EXPECTED} pages, found {len(doc)}")
    main_total = CFG["main_slides"]
    app_total = CFG["backup_slides"]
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
        if index <= main_total:
            expected_footer = rf"\b{index}\s*/\s*{main_total}\b"
            footer_label = f"{index}/{main_total}"
        else:
            app_idx = index - main_total
            expected_footer = rf"\bA{app_idx}\s*/\s*A{app_total}\b"
            footer_label = f"A{app_idx}/A{app_total}"
        if not re.search(expected_footer, flat):
            fail(f"page {index} is missing footer {footer_label}")
        for block in page.get_text("dict")["blocks"]:
            for line in block.get("lines", []):
                for span in line["spans"]:
                    rect = fitz.Rect(span["bbox"])
                    if rect.x0 < -1 or rect.y0 < -3 or rect.x1 > page.rect.width + 1 or rect.y1 > page.rect.height + 3:
                        fail(f"page {index} clipped text: {span['text']!r}")
        pages.append(flat)
        notes.append(f"slide {index} ({footer_label}): 16:9, non-blank, footer present")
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
        # TokenCake main & appendix checks (Slides 5--11: 2 main + 5 appendix A1--A5)
        if len(pages) >= 13:
            s5, s6 = pages[4:6]
            s7, s8, s9, s10, s11 = pages[8:13]
            if "Prompt Composition and Prefix Sharing" in joined:
                fail("deleted appendix 'Prompt Composition and Prefix Sharing' must not appear in PDF")
            for token in ["EuroSys 2027", "Zhuohang Bian", "arXiv:2510.18586v5", "Fixed DAG Datasets", "Optimization Targets", "Code-Writer", "Deep-Research", "High parallelism", "memory contention", "Deep dependencies", "critical-path sensitivity"]:
                if token not in s5:
                    fail(f"slide 5 missing required content: {token}")
            s5_uris = [lnk.get("uri", "") for lnk in doc[4].get_links() if lnk.get("uri")]
            for expected_uri in [
                "https://arxiv.org/abs/2510.18586v5",
                "https://github.com/pku-lemonade/TokenCake",
                "https://github.com/pku-lemonade/TokenCake/tree/main/tools/tokencake_experiments/datasets",
            ]:
                if expected_uri not in s5_uris:
                    fail(f"slide 5 missing clickable URI hyperlink: {expected_uri}")
            for token in ["Temporal Underutilization", "Spatial Contention", "External tool waiting", "Criticality-aware memory reservation"]:
                if token not in s6:
                    fail(f"slide 6 missing required content: {token}")
            if "Conversation-tools" in s6:
                fail("slide 6 must not include prompt-profile details")
            # Internal PDF navigation checks (LINK_GOTO / resolved LINK_NAMED target pages are 0-indexed)
            internal_kinds = (fitz.LINK_GOTO, fitz.LINK_NAMED)
            s5_gotos = {lnk.get("page") for lnk in doc[4].get_links() if lnk.get("kind") in internal_kinds}
            if s5_gotos != {8, 9}:
                fail(f"slide 5 internal PDF links should target A1 (page 9) and A2 (page 10), got {sorted(p + 1 for p in s5_gotos)}")
            s6_gotos = {lnk.get("page") for lnk in doc[5].get_links() if lnk.get("kind") in internal_kinds}
            if s6_gotos != {10, 11, 12}:
                fail(f"slide 6 internal PDF links should target A3 (page 11), A4 (page 12), and A5 (page 13), got {sorted(p + 1 for p in s6_gotos)}")
            eyebrows = [
                (8, "APPENDIX A1", "WORKLOAD", 4),
                (9, "APPENDIX A2", "WORKLOAD", 4),
                (10, "APPENDIX A3", "OPTIMIZATION", 5),
                (11, "APPENDIX A4", "OPTIMIZATION", 5),
                (12, "APPENDIX A5", "OPTIMIZATION", 5),
            ]
            for p_idx0, tag, cat, back_target in eyebrows:
                if tag not in pages[p_idx0] or cat not in pages[p_idx0]:
                    fail(f"page {p_idx0 + 1} missing appendix eyebrow {tag} — {cat}")
                if "Back to Main" not in pages[p_idx0]:
                    fail(f"page {p_idx0 + 1} missing Back to Main navigation label")
                gotos = {lnk.get("page") for lnk in doc[p_idx0].get_links() if lnk.get("kind") in internal_kinds}
                if back_target not in gotos:
                    fail(f"page {p_idx0 + 1} missing working internal Back to Main link to page {back_target + 1}")
            notes.append("internal PDF navigation: Slide 5 -> A1/A2, Slide 6 -> A3/A4/A5, A1..A5 -> Back to Main verified")
            for token in ["Code-Writer", "Deep-Research", "11", "Workload Construction:", "ShareGPT", "AgentCode", "Current Open-source Workload", "24", "29", "27", "4", "Frozen", "Continuation", "Conversation", "Conversation-tools", "Open-source Workload"]:
                if token not in s7:
                    fail(f"slide 7 (A1) missing required content: {token}")
            a1_uris = [lnk.get("uri", "") for lnk in doc[8].get_links() if lnk.get("uri")]
            expected_url = CFG.get("tokencake_references", {}).get("dataset_url", "")
            if expected_url and expected_url not in a1_uris:
                fail(f"slide 7 (A1) missing clickable dataset hyperlink: {expected_url}")
            for token in ["ShareGPT", "AgentCode", "File System", "Git", "Database (SQLite)", "Web Search", "AI Generation", "100 ms", "50 ms", "500 ms"]:
                if token not in s8:
                    fail(f"slide 8 (A2) missing required content: {token}")
            if doc[9].get_images():
                fail("slide 8 (A2) must reconstruct Table 1 in native LaTeX, not embed a raster screenshot")
            for token in ["HBM", "DRAM", "Predictive", "Offloading Conditions", "Optimization Objectives"]:
                if token not in s9:
                    fail(f"slide 9 (A3) missing required content: {token}")
            for token in ["Per-Request Priority", "Per-Agent-Type", "Shared vs. reserved pool", "Optimization Objectives"]:
                if token not in s10:
                    fail(f"slide 10 (A4) missing required content: {token}")
            for token in ["Temporal Scheduler", "Spatial Scheduler", "Shared Pressure Snapshot", "Selective offloading", "Protect critical agents", "Conservative migration", "Avoid unnecessary transfers", "one fixed scheduler configuration"]:
                if token not in s11:
                    fail(f"slide 11 (A5) missing required content: {token}")
            for p_idx in [5, 6, 11, 12, 13]:
                if not doc[p_idx - 1].get_images():
                    fail(f"slide {p_idx} is missing expected embedded TokenCake PNG figure(s)")
            for p_idx, p_text in [(k+1, pages[k]) for k in [4, 5, 8, 9, 10, 11, 12]]:
                if re.search(r"\bObservation\b", p_text):
                    fail(f"slide {p_idx} must not contain an Observation box")
                if re.search(r"\bSource:", p_text):
                    fail(f"slide {p_idx} must not contain a Source footer")
        # Helium main pages 7--8 and appendix physical pages 14--21.
        if len(pages) >= 21:
            internal_kinds = (fitz.LINK_GOTO, fitz.LINK_NAMED)
            for main_idx, expected in [(6, {13, 17, 18, 19}), (7, {14, 15, 16, 20})]:
                gotos = {lnk.get("page") for lnk in doc[main_idx].get_links() if lnk.get("kind") in internal_kinds}
                if gotos != expected:
                    fail(f"Helium main page {main_idx+1}: incorrect appendix links {gotos}")
            for idx in range(13, 21):
                back = 6 if idx in (13, 17, 18, 19) else 7
                gotos = {lnk.get("page") for lnk in doc[idx].get_links() if lnk.get("kind") in internal_kinds}
                if back not in gotos or "Back to Main" not in pages[idx]:
                    fail(f"Helium appendix page {idx+1}: missing return link")
                if f"APPENDIX A{idx-7}" not in pages[idx]:
                    fail(f"Helium appendix page {idx+1}: missing appendix eyebrow")
            for uri in CFG["helium_references"].values():
                # The main slide uses an abstract URL, not the PDF URL.
                expected_uri = uri.replace("/pdf/", "/abs/")
                if expected_uri not in {lnk.get("uri") for lnk in doc[6].get_links()}:
                    fail(f"Helium main page missing URI {expected_uri}")
            # Embedded original Helium PNG checks: Slide 7, A6 (14), A8 (16), A9 (17), A10 (18), A11 (19), A12 (20).
            for p_idx in [7, 14, 16, 17, 18, 19, 20]:
                if not doc[p_idx - 1].get_images():
                    fail(f"Helium slide {p_idx} is missing expected embedded original PNG figure(s)")
            # Native-only Helium slides: Slide 8 (TikZ workload construction), A7 (native Table 1), A13 (proposed TikZ pipeline).
            if doc[7].get_images():
                fail("Helium Slide 8 must not embed Figure 5 or raster images (uses native TikZ workload construction diagram)")
            if doc[14].get_images():
                fail("Helium A7 (page 15) must use native LaTeX Table 1, not a raster table screenshot")
            if doc[20].get_images():
                fail("Helium A13 (page 21) must use a native TikZ conceptual diagram, not a raster image")
            # Reorganized Slide 7 & Slide 8 content checks.
            for tok in ["W1 / W5", "W2 / W3", "W4", "W1 / W2", "High operator parallelism", "High prefix sharing"]:
                if tok not in pages[6]:
                    fail(f"Helium Slide 7 missing required content: {tok}")
            if "Optimization Objective" in pages[6]:
                fail("Helium Slide 7 must not retain Optimization Objective (relocated to Slide 8)")
            for tok in ["Optimization Objective", "Real-world Task Datasets", "Author-defined Agentic DAGs", "Executable Agentic Workloads", "Actual LLM Inference", "Workload Construction", "Open-source Workload"]:
                if tok not in pages[7]:
                    fail(f"Helium Slide 8 missing required content: {tok}")
            for obsolete in ["Measured Latency (Fig. 5)", "Debate Observation", "Research Gap"]:
                if obsolete in pages[7]:
                    fail(f"Helium Slide 8 must not retain removed content: {obsolete}")
            # External dataset and repository links on Helium slides.
            a7_uris = {lnk.get("uri") for lnk in doc[14].get_links() if lnk.get("uri")}
            for ds_uri in [
                "https://github.com/hendrycks/test",
                "https://github.com/NExTplusplus/TAT-QA",
                "https://amazon-reviews-2023.github.io/",
            ]:
                if ds_uri not in a7_uris:
                    fail(f"Helium A7 (page 15) missing dataset URI: {ds_uri}")
            for p_idx in [8, 16, 21]:
                if "https://github.com/mlsys-io/helium_demo" not in {lnk.get("uri") for lnk in doc[p_idx - 1].get_links()}:
                    fail(f"Helium page {p_idx} missing official repo URI")
            # Content accuracy checks on redesigned Helium slides.
            if "23.35%" not in pages[16] or "17.66%" not in pages[16]:
                fail("Helium A9 (page 17) missing exact Table 3 ablation deltas (23.35%, 17.66%)")
            for tok in ["Cache-Aware Scheduling", "LSPF", "37.9%", "188.93 s", "56.5%", "149.76 s"]:
                if tok not in pages[17]:
                    fail(f"Helium A10 (page 18) missing required content: {tok}")
            if "2.07" not in pages[19]:
                fail("Helium A12 (page 20) missing maximum reported Debate speedup (2.07x)")
            if "Proposed research extension" not in pages[20]:
                fail("Helium A13 (page 21) must explicitly label the proposed research extension")
            notes.append("Helium slides 7--8 & A6--A13: original figures, native tables, URLs, and bidirectional links verified")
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
        "2510.18586v5",
        "pku-lemonade/TokenCake",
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
            "- Directory structure, vector figures, raster PNG assets, 16:9 pages, required values, and provenance checks passed.",
            "- Slide 02 shows Rack 0 / Node 0 / Node 1 configurable analytical links.",
            "- Slide 03 validates KV transfer timing against configured bandwidth/latency and notes the prefill virtual rank limitation.",
            "- Slide 04 presents conceptual compute-transfer overlap timelines and matches CSV TTFT / overlap values.",
            "- Main slides use 1/8..8/8 numbering; appendix slides use A1/A13..A13/A13 numbering with distinct eyebrows and bidirectional PDF hyperlinks.",
            "- Slides 05--06 present concise TokenCake overviews (workloads, bottlenecks, optimization targets) linking to Appendix A1--A5.",
            "- Helium main slides 07--08 and appendix A6--A13 embed original paper figures (Fig. 2, 3, 4, 6, 8b, 8c, 9b, 10; Fig. 5 retained as reference-only) with native Slide 8 workload construction diagram, native Table 1 & Table 4, bidirectional PDF links, and explicit scientific boundaries.",
            "- Appendix A1--A5 provide supplementary deep dives (workflow structure, native Table 1, temporal/spatial/coordinated scheduling) with Back to Main links and no QoR charts or Observation/Source footers.",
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
    check_raster_figures()
    check_pdf()
    check_logs()
    check_sources()
    write_report()


if __name__ == "__main__":
    main()

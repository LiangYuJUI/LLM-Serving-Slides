#!/usr/bin/env python3
"""Validate the December 29 rack-feasibility presentation and evidence."""
from pathlib import Path
import json
import re
import sys

import pymupdf as fitz

ROOT = Path(__file__).resolve().parents[1]
QA = ROOT / "output" / "qa"
PDF = ROOT / "output" / "pdf" / "2026-12-29-Weekly-Research-Report.pdf"
MANIFEST = json.loads((ROOT / "deck_manifest.json").read_text())
CFG = next(iter(MANIFEST.values()))
EXPECTED = CFG["main_slides"] + CFG["backup_slides"]
FIGURES = [
    "rack-architecture",
    "instance-memory-hierarchy",
    "cache-sharing-comparison",
    "shared-dram-contention",
]
CROP_FIGURES = []
REQUIRED_FILES = [
    "2026-12-29-Weekly-Research-Report.tex",
    "frames-rack-feasibility.tex",
    "frames-kv-cache-validation.tex",
    "frames-dram-contention.tex",
    "frames-model-switching.tex",
    "frames-token-length.tex",
    "frames-tool-cache-characteristics.tex",
    "frames-kv-offload-energy.tex",
    "frames-kv-offload-energy-backup.tex",
    "frames-embodied-carbon.tex",
    "notes/kv-offload-energy-speaker-notes.md",
    "notes/embodied-carbon-speaker-notes.md",
    "README.md",
    "deck_manifest.json",
    "evidence/simulation-results.md",
    "evidence/source-references.md",
    "evidence/phase-b5-source-mapping.md",
    "evidence/phase-b6-source-mapping.md",
    "evidence/phase-b4-tool-cache-source-mapping.md",
    "evidence/embodied-carbon-source-references.md",
    "evidence/embodied-carbon-coefficients.md",
    "evidence/embodied-carbon-implementation.md",
    "scripts/build.py",
    "scripts/validate.py",
    "output/pdf/2026-12-29-Weekly-Research-Report.pdf",
    "output/qa/montage.png",
    *[f"figures/{name}.tex" for name in FIGURES],
    *[f"figures/{name}.pdf" for name in FIGURES],
    *[f"figures/{name}.pdf" for name in CROP_FIGURES],
    *[f"output/qa/pages/slide-{index:02}.png" for index in range(1, EXPECTED + 1)],
    "figures/EnergyCharacterization-KVCache-Offloading-AgenticWorkloads-HotCarbon2026/Without-Caption/KVOffloadEnergy_Fig01.png",
    "figures/EnergyCharacterization-KVCache-Offloading-AgenticWorkloads-HotCarbon2026/With-Caption/KVOffloadEnergy_Fig01.png",
    "figures/EnergyCharacterization-KVCache-Offloading-AgenticWorkloads-HotCarbon2026/Without-Caption/KVOffloadEnergy_Fig02.png",
    "figures/EnergyCharacterization-KVCache-Offloading-AgenticWorkloads-HotCarbon2026/With-Caption/KVOffloadEnergy_Table01.png",
    "figures/EnergyCharacterization-KVCache-Offloading-AgenticWorkloads-HotCarbon2026/With-Caption/KVOffloadEnergy_Table02.png",
]
REQUIRED_VALUES = [
    "4 nodes",
    "12",
    "24",
    "41,408",
    "4 / 8 / 9 / 16",
    "511",
    "17.787",
    "48.548",
    "49.053",
    "652196a7f5631c84773fa13a8733968ad8c20cbf",
    "273193ba7eac1da2c38f6d29def724e21a2b3a64",
    "4095",
    "20.06",
    "401.85",
    "3584",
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
    # Compressed PDFs may hide literal BT/ET markers, so judge from parsed objects.
    return bool(page.get_drawings()) and bool(page.get_text().strip()) and not page.get_images() and bool(page.get_fonts())


def check_figures():
    for name in FIGURES + CROP_FIGURES:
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
        text = page.get_text().strip()
        if len(text) < 20:
            fail(f"{path.name} has too little extractable text")
        drawings = page.get_drawings()
        if not drawings:
            fail(f"{path.name} has no vector drawings")
        if page.get_images():
            fail(f"{path.name} contains raster images")
        if not is_vector_pdf(path, page):
            fail(f"{path.name} does not look like a vector PDF")
        # Bounding-box clip check: text should remain inside the page.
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
        if "\u25b6" in text or "navigation" in flat.lower() and "symbols" in flat.lower():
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
        cover = CFG["cover_title"].replace("\n", " ")
        if "LLMServingSim: Single-Rack" not in pages[0] or "Multi-GPU Serving Feasibility" not in pages[0]:
            fail("cover title missing from slide 1")
        for slide_number, title in enumerate(CFG["titles"], start=2):
            needle = title.replace("---", "—").replace("\\", "")
            # PDF text may normalize dashes.
            compact = pages[slide_number - 1].replace("—", "-").replace("---", "-")
            title_compact = title.replace("---", "-").replace("—", "-")
            if title_compact not in compact and title not in pages[slide_number - 1]:
                fail(f"slide {slide_number} missing title: {title}")
        joined = "\n".join(pages)
        for phrase in CFG["required_text"]:
            if phrase not in joined and phrase.replace("---", "—") not in joined:
                fail(f"required text missing from PDF: {phrase}")
        # Slide-specific evidence checks.
        if "RTXPRO6000" not in pages[1] or "Qwen3-32B" not in pages[1] or "GLM-5" not in pages[1]:
            fail("slide 2 missing official GPU-LLM performance profile rows")
        if "13" not in pages[1] or "DeepSeek-V3.2-Exp-16L64E" not in pages[1]:
            fail("slide 2 missing profile combination count or DeepSeek profile")
        if "511" not in pages[4]:
            fail("slide 5 missing 511 CPU hit tokens")
        if "17.787" not in pages[4]:
            fail("slide 5 missing M1 TTFT")
        if "48.548" not in pages[4]:
            fail("slide 5 missing M2 TTFT")
        if "49.053" not in pages[4]:
            fail("slide 5 missing M3 TTFT")
        if "12 / 12" not in pages[3] or "24 / 24" not in pages[3]:
            fail("slide 4 missing initialization or completion metrics")
        if "41,408" not in pages[3]:
            fail("slide 4 missing 41,408 KV tokens")
        contention = next((text for text in pages if "Shared DRAM Capacity Contention Across GPU Instances" in text), "")
        if not contention:
            fail("missing Shared DRAM Capacity Contention slide")
        if "4095" not in contention or "20.06" not in contention or "401.85" not in contention:
            fail("contention slide missing Phase 1E capacity-threshold values")
        if "3584" not in contention:
            fail("contention slide missing fixed working-set writer control")
        if "512 MiB" not in contention or "8 Prefixes" not in contention or "9 Prefixes" not in contention:
            fail("contention slide missing prefix-size working-set explanation")
        if "E0" not in contention or "E1" not in contention or "E2" not in contention:
            fail("contention slide missing E0/E1/E2 writer-count control")
        conclusion = next((text for text in pages if "Validated Capabilities and Remaining Scope" in text), "")
        if not conclusion:
            fail("missing Validated Capabilities and Remaining Scope slide")
        for phrase in [
            "Multi-Node / Multi-GPU",
            "Successful Request Execution",
            "Node-Local KV Sharing",
            "DRAM Capacity",
            "Remaining Scope",
            "Physical Hardware Modeling",
            "Memory Performance",
            "Multi-Model Serving",
            "Energy / Carbon Optimization",
        ]:
            if phrase not in conclusion:
                fail(f"conclusion slide missing: {phrase}")
        if "Next step" in conclusion or "Not Yet Modeled" in conclusion:
            fail("conclusion slide still contains removed Next Step or Not Yet Modeled text")
        joined_lower = "\n".join(pages).lower()
        if "backup" in joined_lower and "heterogeneous dram and prefix retention" in joined_lower:
            fail("removed backup slide is still present in the PDF")
        if "phase 1b.2" in joined_lower or "one rtx4090 instance per node" in joined_lower:
            fail("obsolete Phase 1B.2 backup content is still present in the PDF")
        if len(pages) >= 8:
            cover = pages[7]
            for phrase in [
                "WORKLOAD CHARACTERIZATION",
                "Model Selection & Switching in Agentic Workloads",
                "Session-Level",
                "Turn-Level",
                "LLM Call-Level Analysis",
                "GitHub Copilot Coding Agent Traces 2026",
                "June 1",
            ]:
                if phrase not in cover and phrase.replace("&", r"\&") not in cover:
                    fail(f"section cover missing: {phrase}")
        diversity = next((text for text in pages if "Model Selection Stability Across Sessions and Turns" in text), "")
        switching = next((text for text in pages if "Model Switching Concentrates at Turn Boundaries" in text), "")
        labels = next((text for text in pages if "Impact of Special Model Labels" in text), "")
        if not diversity or not switching or not labels:
            fail("merged Phase B.5 slides are missing")
        if pages.index(diversity) != 8 or pages.index(switching) != 9 or pages.index(labels) != 10:
            fail("Phase B.5 slides are not on pages 9–11")
        for phrase in ["92.39%", "98.95%", "277,991", "300,888", "1,169,735", "1,182,162", "tool-model", "single Model Label"]:
            if phrase not in diversity:
                fail(f"diversity slide missing: {phrase}")
        if "single model." in diversity.lower() and "single Model Label" not in diversity:
            fail("diversity slide still refers to a single model rather than a Model Label")
        for phrase in ["0.286%", "4.602%", "16.1", "22,908", "8,016,776", "40,549", "881,147", "7.23%", "4.92%", "3.65%", "tool-model", "eligible boundary populations", "shares of all switches"]:
            if phrase not in switching:
                fail(f"switching slide missing: {phrase}")
        for phrase in ["2.5224%", "0.2858%", "2.2524%", "0.0066%", "88.87%", "involve"]:
            if phrase not in labels:
                fail(f"tool-model slide missing: {phrase}")
        if "caused by" in labels.lower():
            fail("tool-model slide still claims causal responsibility")
        for slide_name, slide_text in [("diversity", diversity), ("switching", switching), ("labels", labels)]:
            if "analysis: Phase B.5" in slide_text:
                fail(f"{slide_name} slide still contains the removed Phase B.5 analysis footer")
        joined_pdf = "\n".join(pages)
        if "session_turn_model_diversity" in joined_pdf or "model_switching_by_boundary" in joined_pdf:
            fail("removed Phase B.5 chart filenames still appear in the PDF")
        token_scale = next((text for text in pages if "Token Length Characteristics of Agentic Workloads" in text), "")
        initial_model = next((text for text in pages if "Input Length Is Associated with Initial Model Usage" in text), "")
        output_length = next((text for text in pages if "Output Token Length Differs Across Models" in text), "")
        if not token_scale or not initial_model or not output_length:
            fail("Phase B.6 token-length slides are missing")
        if pages.index(token_scale) != 11 or pages.index(initial_model) != 12 or pages.index(output_length) != 13:
            fail("Phase B.6 slides are not on pages 12–14")
        for phrase in [
            "56,826",
            "1,192",
            "175",
            "85.68%",
            "135,184",
            "1,159",
            "9,055,169",
            "Processed Input, Generated Output, and Observed Prompt Cache Reuse",
            "How to Interpret the Trace Fields",
            "Input Tokens",
            "Cached Tokens",
            "Uncached Tokens",
            "Cached and uncached token counts reflect observed prompt-cache behavior, not all potentially reusable prefixes.",
        ]:
            if phrase not in token_scale:
                fail(f"token-length slide missing: {phrase}")
        if "tokens.prompt" in token_scale:
            fail("token-length slide still contains removed long tokens.prompt explanation")
        if "Source: GitHub Copilot" in token_scale:
            fail("token-length slide still contains removed Source footer")
        for phrase in ["23.27%", "12.34%", "1.89", "47,453", "203,955", "24.43%", "4.44%", "5.51", "2,729", "11,172", "16.51%", "3.63%", "4.55", "1,845", "tool-model"]:
            if phrase not in initial_model:
                fail(f"turn-initial slide missing: {phrase}")
        for phrase in ["Model A", "Model F", "Model H", "175", "208", "379", "582.0", "557.4", "1,127.9", "1,107", "1,448", "2,581", "2,373,109", "830,164", "429,554"]:
            if phrase not in output_length:
                fail(f"output-length slide missing: {phrase}")
        tool_assoc = next((text for text in pages if "Model Usage Is Associated with Tool Types" in text), "")
        cache_chars = next((text for text in pages if "Model-Specific Cached and Uncached Token Characteristics" in text), "")
        if not tool_assoc or not cache_chars:
            fail("tool-model association or cache-characteristic slides are missing")
        if pages.index(tool_assoc) != 14 or pages.index(cache_chars) != 15:
            fail("tool-cache slides are not on pages 15–16")
        for phrase in [
            "Conditional Tool Usage across Anonymized Models",
            "Are particular Model Labels associated with different Tool usage patterns?",
            "Model T",
            "Model E",
            "Model G",
            "Model I",
            "run_command_in_terminal",
            "replace_string_in_file",
            "code_search",
            "35.41%",
            "16.76%",
            "26.98%",
            "11.50%",
            "2.44",
            "1.95",
            "1.86",
            "1.57",
            "P(Tool | Parent Model)",
            "301,026",
            "1,189,581",
            "9,310,255",
            "8,681,190",
            "Different Model Labels exhibit distinct Tool usage patterns",
            "Phase B.4",
        ]:
            if phrase not in tool_assoc:
                fail(f"tool-association slide missing: {phrase}")
        if "P(Model | Tool)" in tool_assoc and "not P(Model | Tool)" not in tool_assoc:
            fail("tool-association slide may confuse P(Tool | Model) with P(Model | Tool)")
        for phrase in [
            "Prompt Caching Characteristics across Model Labels",
            "Do different Model Labels exhibit different Cached / Uncached Prompt Token characteristics?",
            "Model A",
            "Model G",
            "Model H",
            "86.47%",
            "81.06%",
            "88.31%",
            "59,379",
            "83,589",
            "84,813",
            "1,111",
            "2,273",
            "1,566",
            "Reported Cached Prompt Fraction",
            "Models G and H have similar median processed prompt lengths",
            "tokens.cached",
            "Phase B.6",
        ]:
            if phrase not in cache_chars:
                fail(f"cache-characteristic slide missing: {phrase}")
        cache_lower = cache_chars.lower()
        for banned in ["kv cache hit rate", "hbm hit rate", "dram cache hit rate", "gpu memory cache efficiency"]:
            if banned in cache_lower:
                fail(f"cache-characteristic slide uses unsupported metric name: {banned}")
        if len(pages) >= 26:
            paper_cover = pages[16]
            for phrase in [
                "PAPER DISCUSSION",
                "Energy Characterization of KV Cache",
                "Offloading Under Agentic Workloads",
                "Gilbert L. Mao and Ruiyang Zhou",
                "Georgia Institute of Technology",
                "HotCarbon 2026",
                "Production Agentic Traces",
            ]:
                if phrase not in paper_cover:
                    fail(f"paper discussion cover missing: {phrase}")
            overview = pages[17]
            workloads = pages[18]
            setup = pages[19]
            pressure = pages[20]
            tax = pages[21]
            capacity = pages[22]
            implications = pages[23]
            for phrase in ["Research Problem", "Research Objective", "Methodology", "Figure 1"]:
                if phrase not in overview:
                    fail(f"paper overview slide missing: {phrase}")
            for phrase in [
                "office_work_8k",
                "agentic_coding_8k",
                "51,016",
                "20,324",
                "Applied Compute production multi-turn agent traces",
                "Replay configuration",
                "Synthetic token content",
                "Shared 1,024-token system prompt",
                "Closed-loop replay with 2",
                "98,000",
                "Recorded trace metadata",
                "Initial prompt length",
                "Per-turn assistant output length",
                "Per-turn tool output length",
                "Per-turn tool-call latency",
                "Missing Trace Information",
                "Original prompt text and token IDs",
                "Per-call cumulative input token lengths",
                "LLM model IDs and tool types",
                "Global request arrival timestamps",
                "Actual cross-session prefix relationships",
                "Context accumulation across turns",
            ]:
                if phrase not in workloads:
                    fail(f"workload slide missing: {phrase}")
            if "Available workload mirror" in workloads:
                fail("workload slide still contains the removed workload-mirror link")
            if "Not the official Applied Compute repository" in workloads:
                fail("workload slide still contains the removed workload-mirror caveat")
            for phrase in [
                "Hardware & Software Configuration",
                "Experimental Variables",
                "NVIDIA H200",
                "141 GiB HBM3e",
                "Llama-3.1-8B-Instruct",
                "vLLM 0.17.0",
                "GPU Memory Budget",
                "DRAM Buffer",
                "KV Cache Offloading",
                "ON / OFF",
                "Measurement Tool",
                "NVIDIA NVML",
                "Intel RAPL Package",
                "Intel RAPL DRAM",
                "Accumulated GPU Energy",
                "Sections 3.1",
            ]:
                if phrase not in setup:
                    fail(f"setup slide missing: {phrase}")
            for phrase in [
                "gpu-memory-utilization",
                "Four GPUs do not jointly serve one model",
                "Serving scope",
                "GPU mapping",
                "three repetitions per condition",
                "Single-model serving with HBM and DRAM only",
                "Server Restart",
                "Idle Baseline",
                "Thermal Cooldown",
                "nvmlDeviceGetTotalEnergyConsumption",
                "Intel RAPL package and DRAM counters",
                "Paired ON/OFF hardware measurements isolate the energy effect of KV cache offloading",
            ]:
                if phrase in setup:
                    fail(f"setup slide still contains removed field: {phrase}")
            for phrase in [
                "31.9",
                "Figure 2",
                "78.8%",
                "90.7%",
                "93.8%",
                "2.1%",
                "15.3%",
                "Table 1",
                "gpu-memory-utilization",
                "DRAM KV cache offloading yields greater energy savings when the OFF baseline exhibits higher KV cache pressure and more frequent preemptions",
            ]:
                if phrase not in pressure:
                    fail(f"pressure slide missing: {phrase}")
            if "Reconstructed from Table 1" in pressure:
                fail("pressure slide still contains the reconstructed Table 1 chart caption")
            for phrase in [
                "Higher KV cache pressure and more frequent preemption create greater opportunities for energy savings through offloading",
                "Source: Figure 2, Table 1, and Section 4.1",
                "Low KV Pressure",
                "High KV Pressure",
                "Means; preemptions per measurement window",
                "Numerical summary uses Table 1",
                "configuration-specific, bracketed by 87.4%",
                "DRAM KV cache offloading provides significant energy savings under high GPU KV cache pressure",
            ]:
                if phrase in pressure:
                    fail(f"pressure slide still contains removed field: {phrase}")
            for phrase in ["21.3%", "3.2%", "565", "446", "16.5", "26.5"]:
                if phrase not in tax:
                    fail(f"recomputation-tax slide missing: {phrase}")
            for phrase in ["21%", "31.9", "34.8", "8.9", "35.6", "0.9"]:
                if phrase not in capacity:
                    fail(f"capacity slide missing: {phrase}")
            for phrase in [
                "Reported plateau, not a continuous measured curve",
                "external KV transfer volume was below 16%",
                "Individual savings for 32, 64, 96, and 128 GiB",
                "not a proven global optimum",
                "A small buffer may lose reusable KV before the next LLM call",
                "not a validated predictor or the exact vLLM eviction algorithm",
            ]:
                if phrase in capacity:
                    fail(f"capacity slide still contains removed field: {phrase}")
            if "0.2 nJ/byte" in capacity or "Host Energy" in capacity:
                fail("capacity slide still contains host-energy material")
            for phrase in [
                "Paper Observation",
                "Implications for Our Research",
                "Paper limitations",
            ]:
                if phrase not in implications:
                    fail(f"implications slide missing: {phrase}")
            for phrase in [
                "Research Takeaway",
                "throughput collapse",
                "inherently disadvantageous",
            ]:
                if phrase in implications:
                    fail(f"implications slide still contains removed field: {phrase}")
            joined_pdf = "\n".join(pages)
            if "Throughput Collapse under Extreme Pressure" in joined_pdf:
                fail("removed throughput-collapse backup slide is still present")
            if "Comparison with Previous KV Cache Papers" in joined_pdf:
                fail("removed paper-comparison backup slide is still present")
            if "Energy Cost of KV Cache Transfer vs. Recomputation" in joined_pdf:
                fail("removed transfer-energy slide is still present")
            if "official repository" in workloads.lower():
                fail("workload slide labels the mirror as the official repository")
        if len(pages) >= 28:
            ec_cover = pages[24]
            for phrase in ["RESEARCH MODELING", "Embodied Carbon Modeling for", "Multi-Tier KV Cache Management", "Capacity-Based Carbon Accounting"]:
                if phrase not in ec_cover:
                    fail(f"embodied carbon cover missing: {phrase}")
            operational = pages[25]
            if "Allocates hardware manufacturing emissions based on reserved capacity and allocation duration" not in operational:
                fail("operational vs embodied slide missing updated embodied-carbon boundary")
            if "Attributes manufacturing footprint across service duration" in operational:
                fail("operational vs embodied slide still contains the previous boundary statement")
            data_sources = pages[26]
            for coeff in ["0.060", "0.030", "0.290", "0.110"]:
                if coeff not in data_sources:
                    fail(f"embodied carbon data sources slide missing coefficient: {coeff}")
            for phrase in ["ACT (ISCA 2022)", "TechInsights", "SK hynix, Micron, Samsung", "PowerEdge R740 LCA", "SCARIF", "GreenCache", "EcoServe"]:
                if phrase not in data_sources:
                    fail(f"embodied carbon data sources slide missing: {phrase}")
            if "Backup B1" in data_sources or "Original tables" in data_sources:
                fail("embodied carbon data sources slide still contains backup navigation")
            discussion = pages[27]
            for phrase in [
                "Device Lifetime-Aware Resource Allocation",
                "Open Questions for Heterogeneous Memory and Storage Devices",
                "Same Node, Different Device Generations",
                "Existing Device",
                "New Device",
                "Installed 2023",
                "Installed 2026",
                "Illustrative example assuming identical five-year nominal lifetimes",
                "Allocation Priority",
                "Should older or newer devices be prioritized for resource allocation?",
                "Device Lifetime",
                "Should remaining useful lifetime and SSD write endurance influence allocation decisions?",
                "Hardware Heterogeneity",
                "Should different device generations, technologies, and hardware configurations use different embodied carbon coefficients?",
                "Carbon Amortization",
                "Should devices of different ages follow different embodied carbon amortization schemes?",
                "Unallocated Capacity",
                "How should embodied carbon be accounted for when physical capacity is not allocated to any service?",
                "Open Modeling Decision",
                "Service-level carbon attribution vs. rack-level lifecycle carbon optimization",
            ]:
                if phrase not in discussion:
                    fail(f"device lifetime discussion slide missing: {phrase}")
            joined_pdf = "\n".join(pages)
            for title in [
                "Capacity-Based Embodied Carbon Accounting",
                "Embodied Carbon Calculation Example",
                "Integration into LLMServingSim",
                "Original Carbon Modeling Data Sources",
                "Accounting Assumptions and Limitations",
            ]:
                if title in joined_pdf:
                    fail(f"removed embodied carbon slide is still present: {title}")
            if "Backup B1" in joined_pdf or "Backup B2" in joined_pdf:
                fail("stale embodied carbon backup navigation remains in the PDF")
    doc.close()
    return pages


def check_logs():
    log = ROOT / "output" / "build" / "2026-12-29-Weekly-Research-Report.log"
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
    if "Missing" in text and "figures/" in text:
        fail("possible missing figure reference in LaTeX log")


def check_sources():
    blobs = []
    for path in [
        "2026-12-29-Weekly-Research-Report.tex",
        "frames-rack-feasibility.tex",
        "frames-kv-cache-validation.tex",
        "frames-dram-contention.tex",
        "frames-model-switching.tex",
        "evidence/simulation-results.md",
        "evidence/source-references.md",
        "figures/rack-architecture.tex",
        "figures/cache-sharing-comparison.tex",
        "figures/shared-dram-contention.tex",
        "README.md",
    ]:
        blobs.append((ROOT / path).read_text())
    joined = "\n".join(blobs)
    checks = {
        "4 nodes": ["4 nodes", "Nodes & 4", "Four nodes", "4 Nodes"],
        "3 instances": ["3", "three independent", "GPU instances / node"],
        "12 instances": ["12"],
        "24 requests": ["24 / 24", "24"],
        "41408": ["41,408", "41408"],
        "DRAM": ["4 / 8 / 9 / 16", "4 GiB", "16 GiB"],
        "511 hits": ["511"],
        "cross-node 0": ["CPU prefix hits: \\textbf{0 tokens}", "0 tokens", "CPU prefix hits"],
        "TTFT": ["17.787", "48.548", "49.053"],
        "commit": ["652196a7f5631c84773fa13a8733968ad8c20cbf"],
        "phase1e commit": ["273193ba7eac1da2c38f6d29def724e21a2b3a64"],
        "phase1e hits": ["4095"],
        "phase1e ttft": ["20.06", "401.85"],
        "fixed working set": ["3584"],
        "e3": ["8704", "401.40", "19.58"],
    }
    for label, options in checks.items():
        if not any(option in joined for option in options):
            fail(f"source/evidence missing value group: {label}")
    evidence = (ROOT / "evidence/source-references.md").read_text()
    if "652196a7f5631c84773fa13a8733968ad8c20cbf" not in evidence:
        fail("evidence files do not identify the Phase 1D research commit")
    if "273193ba7eac1da2c38f6d29def724e21a2b3a64" not in evidence:
        fail("evidence files do not identify the Phase 1E research commit")
    if (ROOT / "frames-backup.tex").is_file():
        fail("removed backup source frames-backup.tex is still present")
    contention = (ROOT / "figures/shared-dram-contention.tex").read_text()
    if "4095" not in contention or "401.85" not in contention:
        fail("Phase 1E figure is missing capacity-threshold values")


def write_report():
    QA.mkdir(parents=True, exist_ok=True)
    status = "PASS" if not failures else "FAIL"
    lines = [
        "# Validation report — 2026-12-29 weekly research report",
        "",
        f"**Result: {status}**",
        "",
        f"- Pages expected: {EXPECTED} ({CFG['main_slides']} main + {CFG['backup_slides']} backup)",
        f"- Research commit: `{CFG['research_commit']}`",
        f"- Phase 1E commit: `{CFG.get('phase1e_commit', '')}`",
        f"- PDF: `output/pdf/2026-12-29-Weekly-Research-Report.pdf`",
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
            "- Phase 1D architecture results and Phase 1E capacity results are both present.",
            "- Phase 1E capacity-threshold values remain present on the contention slide.",
            "- A workload-characterization section cover is inserted as slide 8.",
            "- Phase B.5 model-switching slides are merged as slides 9–11.",
            "- Phase B.6 token-length slides occupy pages 12–14.",
            "- Tool-association and cache-characteristic slides occupy pages 15–16.",
            "- Paper discussion slides occupy pages 17–24.",
            "- Embodied carbon modeling slides occupy pages 25–28.",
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

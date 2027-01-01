# 2027-01-05 Weekly Research Report

21-slide English Beamer presentation (8 main slides `1 / 8`–`8 / 8` + 13 appendix slides `A1 / A13`–`A13 / A13`) covering LLMServingSim analytical GPU interconnect modeling / KV cache transfer timing validation and structured paper discussions of **TokenCake** (EuroSys 2027) and **Helium** (`arXiv:2603.16104v1`).

## Research objectives

1. **Interconnect & KV transfer validation (Slides 1–4):**
   - Show how LLMServingSim models intra-node and inter-node GPU communication using configurable analytical links.
   - Verify whether configured bandwidth and latency directly govern simulated KV cache transfer time.
   - Illustrate how compute–communication overlap determines when KV cache transfer cost impacts TTFT.
2. **TokenCake paper & workload discussion (Main Slides 5–6, Appendix A1–A5):**
   - Contrast TokenCake's original EuroSys '27 workloads (`Code-Writer`, `Deep-Research`) with the current public static coding-oriented DAG workload.
   - Explain why tool-induced idle periods and agent dependencies impact GPU KV cache management.
   - Summarize TokenCake's temporal offloading/reloading, spatial priority/partitioning, and coordinated pressure-aware scheduling framework without conflating paper workloads and open-source dataset artifacts.
3. **Helium paper & workload discussion (Main Slides 7–8, Appendix A6–A13):**
   - Present Helium's five primitive agentic workflow patterns (Fig. 2) and author-reported serving characteristics (Slide 7).
   - Explain Helium's optimization objective, executable workload construction pipeline, and open-source benchmark availability (Slide 8).
   - Retain detailed datasets, Trading workflow, optimization methods, scheduling, scalability, cache sensitivity, and proposed LLMServingSim replay extension in Appendix A6–A13.

## Slides

### Main slides (`1 / 8` – `8 / 8`)

1. Cover — LLMServingSim: Intra-Rack and Inter-Node Interconnect Modeling
2. Intra-Rack Interconnect Architecture
3. KV Cache Transfer Validation
4. Impact of KV Cache Transfer on TTFT
5. TokenCake: A KV-Cache-centric Serving Framework for LLM-based Multi-Agent Applications (links to A1–A2)
6. Workload Characteristics and KV Cache Implications (links to A3–A5)
7. Helium: Efficient LLM Serving for Agentic Workflows: A Data Systems Perspective (links to A6, A10–A12)
8. Optimization Objective and Workload Availability (links to A7–A9, A13)

### Appendix slides (`A1 / A13` – `A13 / A13`, physical pages 9–21)

- **A1 (WORKLOAD):** Agentic Workflow Structure
- **A2 (WORKLOAD):** Workload Generation and Tool Characteristics
- **A3 (OPTIMIZATION):** Temporal KV Cache Management
- **A4 (OPTIMIZATION):** Spatial KV Cache Management
- **A5 (OPTIMIZATION):** Coordinated Optimization
- **A6 (HELIUM WORKLOAD):** Primitive Agentic Workflow Architectures
- **A7 (HELIUM WORKLOAD):** Dataset Sources and Workload Construction
- **A8 (HELIUM WORKLOAD):** Trading: Composite Agentic Workflow
- **A9 (HELIUM METHODS):** Helium Optimization Methods
- **A10 (HELIUM METHODS):** Cache-Aware Scheduling
- **A11 (HELIUM EVIDENCE):** Impact of Parallelism and Dependency Depth
- **A12 (HELIUM EVIDENCE):** Prefix Sharing and KV Cache Capacity
- **A13 (HELIUM REPLAY):** Workload Availability and Simulator Integration

## LaTeX module structure

- `2027-01-05-Weekly-Research-Report.tex` — Preamble, design system, Cover slide (Slide 1), and `\input` orchestration.
- `frames-interconnect.tex` — Slides 2–4 (preserved interconnect & KV transfer timing validation).
- `frames-tokencake.tex` — Slides 5–6 (TokenCake main discussion).
- `frames-helium.tex` — Slides 7–8 (Helium main discussion: Fig. 2 + workload characteristics table on Slide 7; optimization objective + conceptual workload construction diagram + open-source availability on Slide 8).
- `frames-tokencake-appendix.tex` — Physical pages 9–13 (TokenCake appendix A1–A5).
- `frames-helium-appendix.tex` — Physical pages 14–21 (Helium appendix A6–A13 with original Figs. 2, 3, 4, 6, 8b, 8c, 9b, 10 and native Tables 1 & 4).

## Provenance

### Interconnect & KV transfer validation (Slides 1–4)

- Research repository: https://github.com/LiangYuJUI/llmservingsim-research.git (`research-main`)
- Pinned KV transfer timing validation commit: `dc72775fd82926256a1a70526083918eb40962d6`
- Experiment directory: `experiments/kv_transfer_timing_validation/`
- Recorded simulator base commit: `df05036fbcd522b4853a2879a07e057fa252ebe6`
- ASTRA-Sim: `df1bdba4d4a09deb3f1dd6738d17a9ab86ae9ba6`
- Analytical backend: `5dc02322f04ac42fcfbb5304d5f7f2fa20d25e3e`
- Third-party KV timing assets: `../third_party/llmservingsim-kv-transfer-timing-validation/`
- Third-party interconnect audit assets (archived): `../third_party/llmservingsim-interconnect-validation/`

### TokenCake paper & open-source workload (Slides 5–6, A1–A5)

- Paper: **TokenCake: A KV-Cache-centric Serving Framework for LLM-based Multi-Agent Applications**, EuroSys 2027 — https://arxiv.org/pdf/2510.18586v5
- Official implementation: https://github.com/pku-lemonade/TokenCake
- Open-source workload directory: https://github.com/pku-lemonade/TokenCake/tree/main/tools/tokencake_experiments/datasets
- Dataset documentation: https://github.com/pku-lemonade/TokenCake/blob/main/tools/tokencake_experiments/datasets/README.md
- Local figure assets: `figures/TokenCake-KVCacheCentric-MultiAgent-Serving-EuroSys2027/Without-Caption/`
- Source mapping: `evidence/source-mapping.md`
- Numerical checks: `evidence/numerical-validation.md`

### Helium paper & open-source benchmark (Slides 7–8, A6–A13)

- Paper: **Efficient LLM Serving for Agentic Workflows: A Data Systems Perspective (Extended)**, Noppanat Wadlom, Junyi Shen, Yao Lu (NUS, March 2026) — https://arxiv.org/pdf/2603.16104v1
- Official implementation: https://github.com/mlsys-io/helium_demo
- Local figure assets: `figures/Helium-Agentic-Workflows-2026/Without-Caption/` (embedded in slides) and `With-Caption/` (reference captions)
- Source mapping: `evidence/helium-source-mapping.md`

## Build

From the repository root, with the existing virtualenv (PyMuPDF and Pillow):

```sh
.venv/bin/python 2027-01-05-weekly-report/scripts/build.py
.venv/bin/python 2027-01-05-weekly-report/scripts/validate.py
```

The build script compiles the vector figures, checks required PNG assets, runs `pdflatex` twice, rejects overfull boxes, writes the PDF to `output/pdf/`, and refreshes `output/qa/pages/` and `output/qa/montage.png`.

## Outputs

- PDF: `output/pdf/2027-01-05-Weekly-Research-Report.pdf`
- QA pages: `output/qa/pages/slide-01.png` … `slide-21.png`
- Montage: `output/qa/montage.png`
- Validation: `output/qa/validation.md`
- Visual QA: `evidence/visual-qa.md`

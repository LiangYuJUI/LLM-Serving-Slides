# 2027-01-05 Weekly Research Report

12-slide English Beamer deck (6 main slides + 6 appendix slides) covering LLMServingSim analytical GPU interconnect modeling / KV cache transfer timing validation and a structured paper discussion of **TokenCake** (EuroSys 2027).

## Research objectives

1. **Interconnect & KV transfer validation (Slides 1–4):**
   - Show how LLMServingSim models intra-node and inter-node GPU communication using configurable analytical links.
   - Verify whether configured bandwidth and latency directly govern simulated KV cache transfer time.
   - Illustrate how compute–communication overlap determines when KV cache transfer cost impacts TTFT.
2. **TokenCake paper & workload discussion (Slides 5–12):**
   - Contrast TokenCake's original EuroSys '27 workloads (`Code-Writer`, `Deep-Research`) with the current public static coding-oriented DAG workload.
   - Explain why tool-induced idle periods, agent dependencies, and prompt-composition structure impact GPU KV cache management.
   - Summarize TokenCake's temporal offloading/reloading, spatial priority/partitioning, and coordinated pressure-aware scheduling framework without conflating paper workloads and open-source dataset artifacts.

## Slides

### Main slides (`1 / 6` – `6 / 6`)

1. Cover — LLMServingSim: Intra-Rack and Inter-Node Interconnect Modeling
2. Intra-Rack Interconnect Architecture
3. KV Cache Transfer Validation
4. Impact of KV Cache Transfer on TTFT
5. TokenCake: A KV-Cache-centric Serving Framework for LLM-based Multi-Agent Applications (links to A1–A3)
6. Workload Characteristics and KV Cache Implications (links to A4–A6)

### Appendix slides (`A1 / A6` – `A6 / A6`, physical pages 7–12)

- **A1 (WORKLOAD):** Agentic Workflow Structure
- **A2 (WORKLOAD):** Prompt Composition and Prefix Sharing
- **A3 (WORKLOAD):** Workload Generation and Tool Characteristics
- **A4 (OPTIMIZATION):** Temporal KV Cache Management
- **A5 (OPTIMIZATION):** Spatial KV Cache Management
- **A6 (OPTIMIZATION):** Coordinated Optimization

## LaTeX module structure

- `2027-01-05-Weekly-Research-Report.tex` — Preamble, design system, Cover slide (Slide 1), and `\input` orchestration.
- `frames-interconnect.tex` — Slides 2–4 (preserved interconnect & KV transfer timing validation).
- `frames-tokencake.tex` — Slides 5–6 (TokenCake main discussion).
- `frames-tokencake-appendix.tex` — Slides 7–12 (TokenCake appendix deep dives).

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

### TokenCake paper & open-source workload (Slides 5–12)

- Paper: **TokenCake: A KV-Cache-centric Serving Framework for LLM-based Multi-Agent Applications**, EuroSys 2027 — https://arxiv.org/pdf/2510.18586v5
- Official implementation: https://github.com/pku-lemonade/TokenCake
- Open-source workload directory: https://github.com/pku-lemonade/TokenCake/tree/main/tools/tokencake_experiments/datasets
- Dataset documentation: https://github.com/pku-lemonade/TokenCake/blob/main/tools/tokencake_experiments/datasets/README.md
- Local figure assets: `figures/TokenCake-KVCacheCentric-MultiAgent-Serving-EuroSys2027/Without-Caption/`
- Source mapping: `evidence/source-mapping.md`
- Numerical checks: `evidence/numerical-validation.md`

## Build

From the repository root, with the existing virtualenv (PyMuPDF and Pillow):

```sh
.venv/bin/python 2027-01-05-weekly-report/scripts/build.py
.venv/bin/python 2027-01-05-weekly-report/scripts/validate.py
```

The build script compiles the vector figures, checks required PNG assets, runs `pdflatex` twice, rejects overfull boxes, writes the PDF to `output/pdf/`, and refreshes `output/qa/pages/` and `output/qa/montage.png`.

## Outputs

- PDF: `output/pdf/2027-01-05-Weekly-Research-Report.pdf`
- QA pages: `output/qa/pages/slide-01.png` … `slide-12.png`
- Montage: `output/qa/montage.png`
- Validation: `output/qa/validation.md`
- Visual QA: `evidence/visual-qa.md`

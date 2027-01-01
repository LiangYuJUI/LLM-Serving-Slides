# Visual QA — 2027-01-05 weekly research report

PDF: `output/pdf/2027-01-05-Weekly-Research-Report.pdf`  
Rendered pages: `output/qa/pages/slide-01.png` … `slide-21.png`  
Montage: `output/qa/montage.png`  
Build: `scripts/build.py` PASS, 21 physical pages (8 main `1/8`–`8/8` + 13 appendix `A1/A13`–`A13/A13`), zero overfull/underfull boxes  
Validation: `scripts/validate.py` PASS (vector PDFs, all 16 embedded + 6 reference-only `Without-Caption` PNGs + 15 Helium `With-Caption` companions, separate footer numbering, stale-page absence, external URIs, and bidirectional internal PDF hyperlinks)  
Pinned KV research commit: `dc72775fd82926256a1a70526083918eb40962d6`  
TokenCake paper verified: `arXiv:2510.18586v5` (EuroSys 2027) & `pku-lemonade/TokenCake` `datasets/` JSONs + `README.md`  
Helium paper verified: `arXiv:2603.16104v1` (Wadlom, Shen, Lu, NUS, March 2026) & `mlsys-io/helium_demo`

## Preservation check (Non-Helium slides)

Pixel-by-pixel comparison (`PIL.ImageChops.difference`) against pre-edit renders confirms all 11 non-Helium pages (**Slides 1–6** and **Appendix A1–A5 / Pages 9–13**) are **100% identical** with zero unintended modifications.

## Hierarchy & navigation verification

- **Main slides (`1 / 8` – `8 / 8`):** Standard `Paper` header background and `N / 8` footline; Main Slides 5–8 place unobtrusive appendix links in the bottom-left footline while keeping Slides 1–4's footline untouched.
- **Appendix slides (`A1 / A13` – `A13 / A13`, physical pages 9–21):** Distinct `SoftLilac!45` header band, `ReasonPurple` eyebrow, subtle bottom accent rule, and `← Back to Main` in the bottom-left footline.
- **PDF links verified via PyMuPDF (`page.get_links()`):**
  - Page 5 → Paper (`arXiv:2510.18586v5`), Source Code (`GitHub — TokenCake`), Open-source Workload (`Fixed DAG Datasets`) + internal `app-a1` (p. 9), `app-a2` (p. 10).
  - Page 6 → internal `app-a3` (p. 11), `app-a4` (p. 12), `app-a5` (p. 13).
  - Page 7 → Paper (`https://arxiv.org/abs/2603.16104v1`), Official Code (`https://github.com/mlsys-io/helium_demo`) + internal `helium-a6` (p. 14), `helium-a7` (p. 15), `helium-a8` (p. 16), `helium-a13` (p. 21).
  - Page 8 → internal `helium-a9` (p. 17), `helium-a10` (p. 18), `helium-a11` (p. 19), `helium-a12` (p. 20).
  - Pages 9–10 (A1–A2) → Back to Main p. 5; Pages 11–13 (A3–A5) → Back to Main p. 6.
  - Pages 14–16, 21 (A6–A8, A13) → Back to Main p. 7; Pages 17–20 (A9–A12) → Back to Main p. 8.
  - Page 15 (A7) → clickable dataset links (`MMLU`, `TAT-QA`, `Amazon Reviews 2023`); Pages 16 (A8) & 21 (A13) → clickable `helium_demo` repo link.

## Page-by-page inspection (Full resolution)

| Page | Display # | Section | Title | Embedded Assets & QA Result |
|---:|---|---|---|---|
| 1 | `1 / 8` | Main | Cover | Pixel-identical to baseline. |
| 2 | `2 / 8` | Main | Intra-Rack Interconnect Architecture | Pixel-identical to baseline (`rack-interconnect.pdf`). |
| 3 | `3 / 8` | Main | KV Cache Transfer Validation | Pixel-identical to baseline (`kv-pd-setup.pdf`). |
| 4 | `4 / 8` | Main | Impact of KV Cache Transfer on TTFT | Pixel-identical to baseline (`kv-overlap-timeline.pdf`). |
| 5 | `5 / 8` | Main | TokenCake: A KV-Cache-centric Serving Framework for LLM-based Multi-Agent Applications | Pixel-identical to baseline (`TokenCake_Fig01a/b.png`). |
| 6 | `6 / 8` | Main | Workload Characteristics and KV Cache Implications | Pixel-identical to baseline (`TokenCake_Fig02a/03a.png`). |
| 7 | `7 / 8` | Main | Helium: Efficient LLM Serving for Agentic Workflows | **Redesigned:** Dominant full-width `Helium_Fig02.png`, paper metadata & clickable arXiv/GitHub links, optimization objective, and two balanced summary cards (`Primitive Workloads` & `Composite Trading Workflow`); zero crowding or overlap. |
| 8 | `8 / 8` | Main | Workload-Dependent Serving Characteristics | **Redesigned:** Dominant full-width `Helium_Fig05.png` with explicit per-workload normalized-latency caveat, concise 4-row native `booktabs` causal explanation table, and matched bottom cards (`Debate Observation (Sec. 2)` & `Research Gap`). |
| 9 | `A1 / A13` | Appendix — WORKLOAD | Agentic Workflow Structure | Pixel-identical to baseline. |
| 10 | `A2 / A13` | Appendix — WORKLOAD | Workload Generation and Tool Characteristics | Pixel-identical to baseline. |
| 11 | `A3 / A13` | Appendix — OPTIMIZATION | Temporal KV Cache Management | Pixel-identical to baseline (`TokenCake_Fig07.png`). |
| 12 | `A4 / A13` | Appendix — OPTIMIZATION | Spatial KV Cache Management | Pixel-identical to baseline (`TokenCake_Fig08.png`). |
| 13 | `A5 / A13` | Appendix — OPTIMIZATION | Coordinated Optimization | Pixel-identical to baseline (`TokenCake_Fig06.png`). |
| 14 | `A6 / A13` | Appendix — HELIUM WORKLOAD | Primitive Agentic Workflow Architectures | **Redesigned:** Original `Helium_Fig02.png` cleanly split at the W3–W4 pure-white gap into two enlarged identical-scale rows (`W1–W3`, `W4–W5`), aligned pattern descriptions, and `Key Structural Distinctions` card; zero clipped labels or arrows. |
| 15 | `A7 / A13` | Appendix — HELIUM WORKLOAD | Dataset Sources and Workload Construction | **Polished:** Native `booktabs` Table 1 (7 configs verified against `Helium_Table01.png`, zero raster screenshot), clickable MMLU/TAT-QA/Amazon Reviews links, and explicit construction/scope boundaries. |
| 16 | `A8 / A13` | Appendix — HELIUM WORKLOAD | Trading: Composite Agentic Workflow | **Redesigned:** Dominant full-width `Helium_Fig06.png` preserving original Prompt Cache vs. KV Cache legend, four workflow stages, `Benchmark Configuration (Sec. 7.2)`, and `Cross-Batch Reuse` note (no 24h wait claim). |
| 17 | `A9 / A13` | Appendix — HELIUM METHODS | Helium Optimization Methods | **Redesigned:** Large `Helium_Fig03.png` architecture diagram alongside 4 optimization mechanisms, `Scheduling Method (Sec. 5–6)` (analytical cost model, greedy heuristic, offline profiling, MILP reference only), and exact Table 3 ablation deltas (`23.35%`, `17.66%`). |
| 18 | `A10 / A13` | Appendix — HELIUM METHODS | Cache-Aware Scheduling | **Redesigned:** Retitled from `Workload-Dependent Scheduling Performance`; large `Helium_Fig04.png` (Workflow DAG & TRT), TRT & ordering example (`Op1→Op2→Op3` vs. `Op2→Op1→Op3`), and native `booktabs` Table 4 (`LSPF 37.9% / 188.93 s` vs. `Helium CAS 56.5% / 149.76 s`, disabling proactive KV & prompt caching only). |
| 19 | `A11 / A13` | Appendix — HELIUM EVIDENCE | Impact of Parallelism and Dependency Depth | **Redesigned:** Side-by-side original `Helium_Fig08b.png` (Parallel Branches) and `Helium_Fig08c.png` (Debate Rounds) at readable scale with crisp axes/legends and explicit separation between measured latency and proposed KV characterization. |
| 20 | `A12 / A13` | Appendix — HELIUM EVIDENCE | Prefix Sharing and KV Cache Capacity | **Redesigned:** Aspect-matched `Helium_Fig09b.png` (KV Capacity) and `Helium_Fig10.png` (MapReduce & Debate across P1–P6, legible definitions, `2.07×` max Debate speedup) plus compact separate Trading Table 7 note (`59.2%` Qwen3-8B vs. `42.9%` Qwen3-14B). |
| 21 | `A13 / A13` | Appendix — HELIUM REPLAY | Workload Availability and Simulator Integration | **Polished:** Native 5-stage TikZ pipeline explicitly labeled as a proposed research extension (not yet implemented), three evenly spaced equal-height columns (`Available Today` + repo link, `Requires Collection`, `Proposed Research Metrics`), and explicit scope boundary. |

## Changes in this revision

- Embedded 9 original Helium paper figures (`Without-Caption/Helium_Fig02, 03, 04, 05, 06, 08b, 08c, 09b, 10.png`) across Main Slides 7–8 and Appendix A6, A8–A12; archived 6 reference-only `Without-Caption` assets and all 15 `With-Caption` companion screenshots.
- Replaced reconstructed TikZ diagrams on A6, A8, and A11 with original paper figures, retitled A10 to `Cache-Aware Scheduling` with `Helium_Fig04.png` + native `booktabs` Table 4, and kept A7 (Table 1) and A13 (proposed replay pipeline) native.
- Polished rounded-box horizontal gutters on Slides 7, 8, A7, A11, A12, and A13 after full-resolution inspection to eliminate touching card borders and balance vertical whitespace.

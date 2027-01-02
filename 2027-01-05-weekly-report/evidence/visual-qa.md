# Visual QA — 2027-01-05 weekly research report

PDF: `output/pdf/2027-01-05-Weekly-Research-Report.pdf`  
Rendered pages: `output/qa/pages/slide-01.png` … `slide-18.png`  
Montage: `output/qa/montage.png`  
Build: `scripts/build.py` PASS, 18 physical pages (8 main `1/8`–`8/8` + 10 appendix `A1/A10`–`A10/A10`), zero overfull/underfull boxes  
Validation: `scripts/validate.py` PASS (vector PDFs, all 13 embedded + 9 reference-only `Without-Caption` PNGs + 15 Helium `With-Caption` companions, separate footer numbering, stale-page absence, external URIs, and bidirectional internal PDF hyperlinks)  
Pinned KV research commit: `dc72775fd82926256a1a70526083918eb40962d6`  
TokenCake paper verified: `arXiv:2510.18586v5` (EuroSys 2027) & `pku-lemonade/TokenCake` `datasets/` JSONs + `README.md`  
Helium paper verified: `arXiv:2603.16104v1` (Wadlom, Shen, Lu, NUS, March 2026) & `mlsys-io/helium_demo`

## Hierarchy & navigation verification

- **Main slides (`1 / 8` – `8 / 8`):** Standard `Paper` header background and `N / 8` footline; Main Slides 5–8 place unobtrusive appendix links in the bottom-left footline while keeping Slides 1–4's footline untouched.
- **Appendix slides (`A1 / A10` – `A10 / A10`, physical pages 9–18):** Distinct `SoftLilac!45` header band, `ReasonPurple` eyebrow, subtle bottom accent rule, and `← Back to Main` in the bottom-left footline.
- **PDF links verified via PyMuPDF (`page.get_links()`):**
  - Page 5 → Paper (`arXiv:2510.18586v5`), Source Code (`GitHub — TokenCake`), Open-source Workload (`Fixed DAG Datasets`) + internal `app-a1` (p. 9), `app-a2` (p. 10).
  - Page 6 → internal `app-a3` (p. 11), `app-a4` (p. 12), `app-a5` (p. 13).
  - Page 7 → Paper (`https://arxiv.org/abs/2603.16104v1`), Official Code (`https://github.com/mlsys-io/helium_demo`) + internal `helium-a9` (p. 17), `helium-a10` (p. 18).
  - Page 8 → Official Code (`https://github.com/mlsys-io/helium_demo`) + internal `helium-a6` (p. 14), `helium-a7` (p. 15), `helium-a8` (p. 16).
  - Pages 9–10 (A1–A2) → Back to Main p. 5; Pages 11–13 (A3–A5) → Back to Main p. 6.
  - Pages 17–18 (A9–A10) → Back to Main p. 7; Pages 14–16 (A6–A8) → Back to Main p. 8.
  - Page 14 (A6) → clickable dataset links (`MMLU`, `TAT-QA`, `Amazon Reviews 2023`); Page 15 (A7) → clickable `helium_demo` repo link.

## Page-by-page inspection

| Page | Display # | Section | Title | QA Result |
|---:|---|---|---|---|
| 1 | `1 / 8` | Main | Cover | Intact and unchanged. |
| 2 | `2 / 8` | Main | Intra-Rack Interconnect Architecture | Intact (`rack-interconnect.pdf`). |
| 3 | `3 / 8` | Main | KV Cache Transfer Validation | Intact (`kv-pd-setup.pdf`). |
| 4 | `4 / 8` | Main | Impact of KV Cache Transfer on TTFT | Intact (`kv-overlap-timeline.pdf`). |
| 5 | `5 / 8` | Main | TokenCake: A KV-Cache-centric Serving Framework for LLM-based Multi-Agent Applications | Intact (`TokenCake_Fig01a/b.png`). |
| 6 | `6 / 8` | Main | Workload Characteristics and KV Cache Implications | Intact (`TokenCake_Fig02a/03a.png`). |
| 7 | `7 / 8` | Main | Helium: Efficient LLM Serving for Agentic Workflows: A Data Systems Perspective | Full paper title & metadata, full-width `Helium_Fig02.png`, native 4-row `booktabs` Workflow Characteristics table (`W1–W5`), compact Sec. 7.1 scope note, and A9/A10 footline links. |
| 8 | `8 / 8` | Main | Optimization Objective and Workload Availability | Optimization Objective box, native TikZ conceptual Workload Construction pipeline, balanced `Workload Construction` & `Open-source Workload` cards (with `helium_demo` link), and A6/A7/A8 footline links. |
| 9 | `A1 / A10` | Appendix — WORKLOAD | Agentic Workflow Structure | Intact (footer updated to `A1 / A10`). |
| 10 | `A2 / A10` | Appendix — WORKLOAD | Workload Generation and Tool Characteristics | Intact (footer updated to `A2 / A10`). |
| 11 | `A3 / A10` | Appendix — OPTIMIZATION | Temporal KV Cache Management | Intact (`TokenCake_Fig07.png`, `A3 / A10`). |
| 12 | `A4 / A10` | Appendix — OPTIMIZATION | Spatial KV Cache Management | Intact (`TokenCake_Fig08.png`, `A4 / A10`). |
| 13 | `A5 / A10` | Appendix — OPTIMIZATION | Coordinated Optimization | Intact (`TokenCake_Fig06.png`, `A5 / A10`). |
| 14 | `A6 / A10` | Appendix — HELIUM WORKLOAD | Dataset Sources and Workload Construction | Native 4-column `booktabs` Table 1 (with `Source Dataset`), enlarged bottom cards (`Public Task Dataset Sources` + 2-bullet `Construction & Scope Boundaries`). |
| 15 | `A7 / A10` | Appendix — HELIUM WORKLOAD | Trading: Composite Agentic Workflow | Dominant full-width `Helium_Fig06.png` + 4 stages + config + cross-batch reuse note. |
| 16 | `A8 / A10` | Appendix — HELIUM METHODS | Helium Optimization Methods | `Helium_Fig03.png` + 4 mechanisms + scheduling design + Table 3 ablation deltas. |
| 17 | `A9 / A10` | Appendix — HELIUM METHODS | Cache-Aware Scheduling | `Helium_Fig04.png` + TRT example + native `booktabs` Table 4. |
| 18 | `A10 / A10` | Appendix — HELIUM EVIDENCE | Impact of Parallelism and Dependency Depth | Side-by-side `Helium_Fig08b.png` & `Helium_Fig08c.png` + measured vs. proposed boundary. |

## Changes in this revision

- Removed Appendix A11 (`Prefix Sharing and KV Cache Capacity`) and Appendix A12 (`Workload Availability and Simulator Integration`), bringing the report to 18 physical pages (`1/8`–`8/8` + `A1/A10`–`A10/A10`).
- Updated Slide 7–8 footline links (`Slide 7 ↔ A9–A10`, `Slide 8 ↔ A6–A8`), reclassified `Helium_Fig09b.png` and `Helium_Fig10.png` as reference-only assets (preserving PNGs on disk), removed stale `slide-19.png` / `slide-20.png`, and refreshed PDF, QA renders, and montage.

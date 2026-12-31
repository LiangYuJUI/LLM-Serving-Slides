# Visual QA — 2027-01-05 weekly research report

PDF: `output/pdf/2027-01-05-Weekly-Research-Report.pdf`  
Rendered pages: `output/qa/pages/slide-01.png` … `slide-12.png`  
Montage: `output/qa/montage.png`  
Build: `scripts/build.py` PASS, 12 physical pages (6 main `1/6`–`6/6` + 6 appendix `A1/A6`–`A6/A6`), zero overfull/underfull boxes  
Validation: `scripts/validate.py` PASS (including separate footer numbering and bidirectional internal PDF hyperlinks)  
Pinned KV research commit: `dc72775fd82926256a1a70526083918eb40962d6`  
TokenCake paper verified: `arXiv:2510.18586v5` (EuroSys 2027) & `pku-lemonade/TokenCake` `datasets/` JSONs + `README.md`

## Preservation check (Pages 1–4)

Pixel-level diff of `slide-01.png` through `slide-04.png` against `8d1a4a8` confirmed all four pages are pixel-identical except for the automatic page-number denominator (`1 / 12` … `4 / 12` → `1 / 6` … `4 / 6`, diff bounding box `x ∈ [1063, 1100], y ∈ [613, 629]` on `1134×638` renders).

## Hierarchy & navigation verification

- **Main slides (`1 / 6` – `6 / 6`):** Standard `Paper` header background and `N / 6` footline; Main Slides 5 and 6 place unobtrusive appendix links in the bottom-left footline (across from `5 / 6` and `6 / 6`) while keeping Slides 1–4's footline untouched.
- **Appendix slides (`A1 / A6` – `A6 / A6`, physical pages 7–12):** Distinct `SoftLilac!45` header band, `ReasonPurple` eyebrow (`APPENDIX A1 — WORKLOAD` … `APPENDIX A6 — OPTIMIZATION`), subtle bottom accent rule, and `← Back to Main` in the bottom-left footline across from `A1 / A6`–`A6 / A6`.
- **PDF links verified via PyMuPDF (`page.get_links()`):**
  - Page 5 → external Paper (`arXiv:2510.18586v5`), Source Code (`GitHub — TokenCake`), and Open-source Workload (`Fixed DAG Datasets`) links + internal `app-a1` (page 7), `app-a2` (page 8), `app-a3` (page 9).
  - Page 6 → internal `app-a4` (page 10), `app-a5` (page 11), `app-a6` (page 12).
  - Page 7 (A1) → external dataset URL + internal `main-workloads` (page 5).
  - Pages 8–9 (A2–A3) → internal `main-workloads` (page 5).
  - Pages 10–12 (A4–A6) → internal `main-implications` (page 6).

## Page-by-page inspection (Full resolution)

| Page | Display # | Section | Title | Result |
|---:|---|---|---|---|
| 1 | `1 / 6` | Main | Cover | Unchanged except `1 / 6` footer. |
| 2 | `2 / 6` | Main | Intra-Rack Interconnect Architecture | Unchanged except `2 / 6` footer. |
| 3 | `3 / 6` | Main | KV Cache Transfer Validation | Unchanged except `3 / 6` footer. |
| 4 | `4 / 6` | Main | Impact of KV Cache Transfer on TTFT | Unchanged except `4 / 6` footer. |
| 5 | `5 / 6` | Main | TokenCake: A KV-Cache-centric Serving Framework for LLM-based Multi-Agent Applications | Full paper title, compact 2-line metadata subtitle (Conference, Authors, clickable Paper / Source Code / Open-source Workload links with no raw URLs), `Optimization Targets` strip directly below the subtitle, large `TokenCake_Fig01a/b.png` (`4.32 cm` tall) with horizontal single-line captions below each figure, and A1–A3 links in the bottom-left footline. |
| 6 | `6 / 6` | Main | Workload Characteristics and KV Cache Implications | Prompt diagram moved to A2 and `Optimization Targets` moved to Slide 5; two prominent columns with `Spatial Contention` (`TokenCake_Fig03a.png`, left) and `Temporal Underutilization` (`TokenCake_Fig02a.png`, right, enlarged to `4.18 cm` tall), crisp 3-line Workload/Problem/Method breakdowns, and A4–A6 links in the bottom-left footline. |
| 7 | `A1 / A6` | Appendix — WORKLOAD | Agentic Workflow Structure | Upper `Original Paper Workloads — Structural Comparison` `booktabs` table with `Workload Construction` annotation (ShareGPT & AgentCode synthetic requests via author-designed agent DAGs) inside the original-paper card, separated by a rule from the `Current Open-source Workload` section (`24 Applications`, `29 DAG Nodes`, `27 LLM Calls per DAG`, `4 Prompt Profiles`, profile names, clickable `Open-source Workload` link, and schema summary). |
| 8 | `A2 / A6` | Appendix — WORKLOAD | Prompt Composition and Prefix Sharing | Dominant 4-profile aligned TikZ token-block diagrams with explicit legend distinguishing `Solid = prompt input` vs. `Dashed = newly generated`, native `booktabs` output-budget table (`11,300` / `6,464`), and schema-verified note (`29` DAG nodes = `27` model-call nodes + `2` local nodes; `18` model calls attach simulated tool-call events across all 4 profiles). |
| 9 | `A3 / A6` | Appendix — WORKLOAD | Workload Generation and Tool Characteristics | Native 4-stage TikZ pipeline, left-aligned two-phase replay summary, native `booktabs` Table 1 (zero embedded raster), and tightened 3-bullet `Serving Implications`. |
| 10 | `A4 / A6` | Appendix — OPTIMIZATION | Temporal KV Cache Management | Crisp `TokenCake_Fig07.png`, streamlined Event-Driven Lifecycle, Essential Offloading Conditions, and Optimization Objectives; zero equations or QoR numbers. |
| 11 | `A5 / A6` | Appendix — OPTIMIZATION | Spatial KV Cache Management | Crisp `TokenCake_Fig08.png` and explicit distinction between Per-Request Priority (scheduling order) and Dynamic Memory Partitioning (per-agent-type reservation). |
| 12 | `A6 / A6` | Appendix — OPTIMIZATION | Coordinated Optimization | `TokenCake_Fig06.png` serves as the primary architecture diagram (redundant TikZ removed), paired with Coordination Roles & Shared State, 4-row `booktabs` Runtime Coordination Policy table, Optimization Targets, and Fixed Configuration Across Workloads note. |

## Corrections made during QA

- Moved `\makeatletter` outside `\newcommand{\startappendix}` so `@auxout` writes `\mainframenumbertotal` cleanly during the two-pass build.
- Replaced an inner `\vbox` inside the appendix `frametitle` template with direct `beamercolorbox` paragraphs plus a dedicated `apprule` colorbox, eliminating `31.3 pt` / `27.3 pt` header `\hbox` warnings across A1–A6.
- Moved Main Slide 5's `Appendix: A1 · A2 · A3` links onto a quiet right-aligned row below the `Profiles:` bar to match Main Slide 6's navigation bar cleanly.
- Repositioned `aligned prefix` on A2 closer to the dotted prefix box (`x=5.32`) and added `\raggedright` to A3's `Two-Phase Replay:` caption below its centered TikZ pipeline.

# Visual QA — 2027-01-05 weekly research report

PDF: `output/pdf/2027-01-05-Weekly-Research-Report.pdf`  
Rendered pages: `output/qa/pages/slide-01.png` … `slide-12.png`  
Montage: `output/qa/montage.png`  
Build: `scripts/build.py` PASS, 12 pages (6 main + 6 appendix), zero overfull/underfull boxes  
Validation: `scripts/validate.py` PASS  
Pinned KV research commit: `dc72775fd82926256a1a70526083918eb40962d6`  
TokenCake paper verified: `arXiv:2510.18586v5` (EuroSys 2027) & `pku-lemonade/TokenCake` `datasets/README.md`

## Preservation check (Pages 1–4)

Pixel-level diff of `slide-01.png` through `slide-04.png` against the prior 4-page build (`5bb909c`) confirmed all four pages are pixel-identical except for the automatic total-page footer (`1 / 4` … `4 / 4` → `1 / 12` … `4 / 12`, diff bounding box `x ∈ [1063, 1100], y ∈ [613, 629]` on `1134×638` renders).

## Page-by-page inspection (Full resolution)

| Page | Section | Title | Result |
|---|---|---|---|
| 1 | Main | Cover | Title, author, advisor, date, and `1 / 12` footer are intact and unchanged. |
| 2 | Main | Intra-Rack Interconnect Architecture | Rack 0 / Node 0–1 / GPU 0–3 diagram, bandwidth/latency labels, Note box, and `2 / 12` footer are intact and unchanged. |
| 3 | Main | KV Cache Transfer Validation | Single-node P/D diagram, config strip, 4-row results table, formula card, virtual-rank Note, Observation box, and `3 / 12` footer are intact and unchanged. |
| 4 | Main | Impact of KV Cache Transfer on TTFT | Dual conceptual timelines, 4-row table with highlighted `1 GiB/s` row, Observation box, and `4 / 12` footer are intact and unchanged. |
| 5 | Main | TokenCake: Structured Agentic Workloads | Side-by-side `TokenCake_Fig01a.png` (Code-Writer) and `TokenCake_Fig01b.png` (Deep-Research) cleanly separated by a horizontal divider from the Current Open-source Workload section (`24`, `27`, `36`, `4` rounded metric tiles, clickable `Open-source Workload` link inside content area, static DAG description). Zero overlap or clipping. |
| 6 | Main | Workload Characteristics and KV Cache Implications | Upper panels pair `TokenCake_Fig02a.png` (Tool-induced Idle Periods) and `TokenCake_Fig03a.png` (Agent Dependency and Contention) with concise paper-observation bullets; lower panel renders a clean 4-profile native TikZ token-segment diagram clearly distinguished as an open-source DAG dataset characteristic with no comparative benchmark claim. |
| 7 | Appendix | Agentic Workflow Structure | Enlarged `TokenCake_Fig01a.png` and `TokenCake_Fig01b.png` (`4.15 cm` tall) paired with detailed workflow bullets and a full-width native LaTeX `booktabs` comparison table. Clean spacing and alignment. |
| 8 | Appendix | Prompt Composition and Prefix Sharing | Consistent 5-color legend above a 4-profile multi-request native TikZ diagram (including Conversation join semantics) paired with concise profile behavior bullets and a native `booktabs` Output Token Budget table (`11,300` / `11,300` / `11,300` / `6,464`) clarifying `max_tokens` caps, 18 simulated tool nodes across all 4 profiles, and unmeasured prefix-sharing rankings. |
| 9 | Appendix | Workload Generation and Tool Characteristics | Native 4-stage TikZ generation pipeline (`ShareGPT / AgentCode` → `Synthetic User Requests` → `Application DAG + Poisson Arrivals` → `LLM Inference + Recorded Tool Replay`) above a native LaTeX `booktabs` reconstruction of Table 1 (verified cell-by-cell against `TokenCake_Table01.png`, zero embedded raster image) and serving-implications panel. |
| 10 | Appendix | Temporal KV Cache Management | Crisp `TokenCake_Fig07.png` alongside Proactive Offload & Predictive Reload lifecycle, Main Offloading Conditions, and Optimization Objectives. Zero equations or QoR numbers. |
| 11 | Appendix | Spatial KV Cache Management | Crisp `TokenCake_Fig08.png` paired with Agent Priority (5 static/dynamic signals), Dynamic Memory Partitioning (shared vs. reserved pools under high/low pressure), and Optimization Objectives. Zero priority formulas or numerical thresholds. |
| 12 | Appendix | Coordinated Optimization | Crisp `TokenCake_Fig06.png` paired with a 4-tier native TikZ Coordinated Architecture flow, a 4-row native `booktabs` Runtime Coordination Policy table, Target Metrics, and Unified Framework Across Workloads explanation. No quantitative QoR results. |

## Corrections made during QA

- Resolved Beamer macro-parameter handling inside TikZ styles on Slides 9 and 12 by applying box colors directly on nodes instead of parameterized `#1` style keys.
- Eliminated initial overfull `\vbox` warnings on Slides 5, 6, 7, 8, 9, 10, and 12 and a `16.2 pt` overfull `\hbox` on Slide 12's architecture diagram so the final build reports zero warnings.
- Added an explicit `\par` after Slide 6's TikZ diagram so the concluding disclaimer sits cleanly on its own left-aligned line instead of wrapping beside the last profile note.
- Widened column gutters on Slide 5 (`.232\textwidth` metric cards and `.488\textwidth` upper cards), Slide 6, and Slide 12 (`.485\textwidth` upper cards) so adjacent rounded panels have crisp visual separation.
- Adjusted Slide 8's left TikZ vertical scaling (`y=0.74cm`) and dashed prefix framing coordinates so the left and right panels balance cleanly and dashed boxes frame token segments with even margins.
- Adjusted Slide 12's TikZ vertical tier coordinates (`y=0.83cm`) so inter-layer arrows are clearly visible between all four architecture layers.

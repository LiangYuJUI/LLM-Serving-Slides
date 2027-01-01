# Visual QA — 2027-01-05 weekly research report

PDF: `output/pdf/2027-01-05-Weekly-Research-Report.pdf`  
Rendered pages: `output/qa/pages/slide-01.png` … `slide-11.png`  
Montage: `output/qa/montage.png`  
Build: `scripts/build.py` PASS, 11 physical pages (6 main `1/6`–`6/6` + 5 appendix `A1/A5`–`A5/A5`), zero overfull/underfull boxes  
Validation: `scripts/validate.py` PASS (including separate footer numbering, stale-page absence, and bidirectional internal PDF hyperlinks)  
Pinned KV research commit: `dc72775fd82926256a1a70526083918eb40962d6`  
TokenCake paper verified: `arXiv:2510.18586v5` (EuroSys 2027) & `pku-lemonade/TokenCake` `datasets/` JSONs + `README.md`

## Preservation check (Pages 1–4)

Slides 1–4 remain unchanged (`1 / 6`–`4 / 6` footer, zero layout changes).

## Hierarchy & navigation verification

- **Main slides (`1 / 6` – `6 / 6`):** Standard `Paper` header background and `N / 6` footline; Main Slides 5 and 6 place unobtrusive appendix links in the bottom-left footline (across from `5 / 6` and `6 / 6`) while keeping Slides 1–4's footline untouched.
- **Appendix slides (`A1 / A5` – `A5 / A5`, physical pages 7–11):** Distinct `SoftLilac!45` header band, `ReasonPurple` eyebrow (`APPENDIX A1 — WORKLOAD` … `APPENDIX A5 — OPTIMIZATION`), subtle bottom accent rule, and `← Back to Main` in the bottom-left footline across from `A1 / A5`–`A5 / A5`.
- **PDF links verified via PyMuPDF (`page.get_links()`):**
  - Page 5 → external Paper (`arXiv:2510.18586v5`), Source Code (`GitHub — TokenCake`), and Open-source Workload (`Fixed DAG Datasets`) links + internal `app-a1` (page 7) and `app-a2` (page 8).
  - Page 6 → internal `app-a3` (page 9), `app-a4` (page 10), and `app-a5` (page 11).
  - Page 7 (A1) → external dataset URL + internal `main-workloads` (page 5).
  - Page 8 (A2) → internal `main-workloads` (page 5).
  - Pages 9–11 (A3–A5) → internal `main-implications` (page 6).

## Page-by-page inspection (Full resolution)

| Page | Display # | Section | Title | Result |
|---:|---|---|---|---|
| 1 | `1 / 6` | Main | Cover | Intact and unchanged. |
| 2 | `2 / 6` | Main | Intra-Rack Interconnect Architecture | Intact and unchanged. |
| 3 | `3 / 6` | Main | KV Cache Transfer Validation | Intact and unchanged. |
| 4 | `4 / 6` | Main | Impact of KV Cache Transfer on TTFT | Intact and unchanged. |
| 5 | `5 / 6` | Main | TokenCake: A KV-Cache-centric Serving Framework for LLM-based Multi-Agent Applications | Full paper title, compact 2-line metadata subtitle with clickable Paper / Source Code / Open-source Workload links, `Optimization Targets` strip, large `TokenCake_Fig01a/b.png` (`4.32 cm` tall) with horizontal captions, and A1–A2 links in bottom-left footline. |
| 6 | `6 / 6` | Main | Workload Characteristics and KV Cache Implications | Two prominent columns (`Spatial Contention` left, `Temporal Underutilization` right, `4.18 cm` tall figures), crisp 3-line Workload/Problem/Method breakdowns, and A3–A5 links in bottom-left footline. |
| 7 | `A1 / A5` | Appendix — WORKLOAD | Agentic Workflow Structure | Upper `Original Paper Workloads — Structural Comparison` `booktabs` table + `Workload Construction` note inside original-paper card, separated by a divider from `Current Open-source Workload` (`24 Applications`, `29 DAG Nodes`, `27 LLM Calls per DAG`, `4 Prompt Profiles`, clickable `Open-source Workload` link, and brief 1-line `Profiles: Frozen / Continuation / Conversation / Conversation-tools` metadata). |
| 8 | `A2 / A5` | Appendix — WORKLOAD | Workload Generation and Tool Characteristics | Native 4-stage TikZ pipeline, left-aligned two-phase replay summary, native `booktabs` Table 1 (zero embedded raster), and 3-bullet `Serving Implications`. |
| 9 | `A3 / A5` | Appendix — OPTIMIZATION | Temporal KV Cache Management | Crisp `TokenCake_Fig07.png`, Event-Driven Lifecycle, Essential Offloading Conditions, and Optimization Objectives; zero equations or QoR numbers. |
| 10 | `A4 / A5` | Appendix — OPTIMIZATION | Spatial KV Cache Management | Crisp `TokenCake_Fig08.png`, Per-Request Priority (Scheduling Order), Dynamic Memory Partitioning (Per-Agent-Type), and Optimization Objectives. |
| 11 | `A5 / A5` | Appendix — OPTIMIZATION | Coordinated Optimization | `TokenCake_Fig06.png` primary architecture diagram, Coordination Roles & Shared State, 4-row `booktabs` Runtime Coordination Policy table, Optimization Targets, and Fixed Configuration Across Workloads note. |

## Changes in this revision

- Removed obsolete `Prompt Composition and Prefix Sharing` appendix slide and cleaned up unused prompt-block colors (`TcUserFill`, `TcRoleFill`, `TcOutFill`, `TcToolFill`, `TcResFill`, `TcResBorder`) and unused `\tcmetric` macro from the main preamble.
- Retained the four profile names (`Frozen / Continuation / Conversation / Conversation-tools`) as brief dataset metadata on Appendix A1 without prefix-sharing claims.
- Renumbered remaining appendix slides to `A1 / A5`–`A5 / A5`, updated Main Slides 5–6 footer links, refreshed `montage.png` and `output/qa/pages/slide-01.png`–`slide-11.png` (confirming stale `slide-12.png` removed).

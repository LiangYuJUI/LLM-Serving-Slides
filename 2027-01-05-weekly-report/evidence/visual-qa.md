# Visual QA — 2027-01-05 weekly research report

PDF: `output/pdf/2027-01-05-Weekly-Research-Report.pdf`  
Rendered pages: `output/qa/pages/slide-01.png` … `slide-26.png`  
Montage: `output/qa/montage.png`  
Build: `scripts/build.py` PASS, 26 physical pages (10 main `1/10`–`10/10` + 16 appendix `A1/A16`–`A16/A16`), zero overfull/underfull boxes  
Validation: `scripts/validate.py` PASS (vector PDFs, all 16 embedded + 13 reference-only `Without-Caption` PNGs + 15 Helium & 7 KVCOMM `With-Caption` companions, separate footer numbering, stale-page absence, external URIs, QoR exclusion on KVCOMM slides, and bidirectional internal PDF hyperlinks)  
Pinned KV research commit: `dc72775fd82926256a1a70526083918eb40962d6`  
TokenCake verified: `arXiv:2510.18586v5` (EuroSys 2027) & `pku-lemonade/TokenCake`  
Helium verified: `arXiv:2603.16104v1` (March 2026) & `mlsys-io/helium_demo`  
KVCOMM verified: NeurIPS 2025 & `FastMAS/KVCOMM`

## Hierarchy & navigation verification

- **Main slides (`1 / 10` – `10 / 10`):** Standard `Paper` header background and `N / 10` footline; Main Slides 5–10 place unobtrusive appendix links in the bottom-left footline while keeping Slides 1–4's footline untouched.
- **Appendix slides (`A1 / A16` – `A16 / A16`, physical pages 11–26):** Distinct `SoftLilac!45` header band, `ReasonPurple` eyebrow, subtle bottom accent rule, and `← Back to Main` in the bottom-left footline.
- **PDF links verified via PyMuPDF (`page.get_links()`):**
  - Page 5 → TokenCake Paper/Code/Datasets + internal A1–A2 (pp. 11–12); Page 6 → internal A3–A5 (pp. 13–15).
  - Page 7 → Helium Paper/Code + internal A9–A10 (pp. 19–20); Page 8 → Helium Code + internal A6–A8 (pp. 16–18).
  - Page 9 → KVCOMM NeurIPS 2025 PDF & `github.com/FastMAS/KVCOMM` + internal A11–A13 (pp. 21–23).
  - Page 10 → internal A14–A16 (pp. 24–26).
  - Page 21 (A11) → clickable `FastMAS/KVCOMM`, `hendrycks/test`, `openai/grade-school-math`, `openai/human-eval`.
  - All 16 appendix pages return to their corresponding main slide (`A1–A2 → p.5`, `A3–A5 → p.6`, `A6–A8 → p.8`, `A9–A10 → p.7`, `A11–A13 → p.9`, `A14–A16 → p.10`).

## KVCOMM Full-Resolution Page Inspection (Pages 9–10, 21–26)

| Page | Display # | Section | Title | QA Result |
|---:|---|---|---|---|
| 9 | `9 / 10` | Main | KVCOMM: Structured Multi-Agent Workloads | Uniform 4-box horizontal Workload Construction pipeline, native `booktabs` W1–W3 configuration table, Experimental Configuration card, and crisp 4-agent 6-edge DAG; clickable Paper PDF & GitHub links; zero overflow. |
| 10 | `10 / 10` | Main | Workload Characteristics and KV Cache Implications | Crisp 2-row Cross-context Redundancy TikZ diagram, Optimization Objective & Method cards, and 6-row native `booktabs` Serving Impact table with explicit MATH500 (`\dag`) and 4K-token MMLU (`\ddag`) scope footnotes; zero QoR/speedup numbers. |
| 21 | `A11 / A16` | Appendix — KVCOMM WORKLOAD | Workload Sources and Reproducibility | Balanced Workload Components & Public Resources (clickable) tables plus explicitly labeled proposed LLMServingSim trace instrumentation card. |
| 22 | `A12 / A16` | Appendix — KVCOMM WORKLOAD | Multi-Agent Application Structures | Three crisp horizontal TikZ workflow diagrams (W1 MMLU + Wikipedia Retrieval, W2 GSM8K + Python Execution, W3 HumanEval + internal test feedback) with 2–5 agent note and omitted-edges disclaimer. |
| 23 | `A13 / A16` | Appendix — KVCOMM WORKLOAD | Prompt Structure and Context Dependencies | Color-coded illustrative Agents 1–4 prompt composition blocks with legend, 5-row Placeholder Categories table, $E = M(M-1)/2$ Dependency Structure card, and exact vs. cross-context sharing distinction. |
| 24 | `A14 / A16` | Appendix — KVCOMM METHODS | Anchor-based KV Cache Reuse | Complete original `KVCOMM_Fig02.png` with preserved aspect ratio, simplified equation + RoPE alignment box, 6-row workflow table, compact TikZ runtime decision flowchart, and Method Classification card. |
| 25 | `A15 / A16` | Appendix — KVCOMM EVIDENCE | Workload-specific Anchor Reuse Characteristics | Enlarged `KVCOMM_FigA03.png` (all 3 subfigures & legends readable), 4-bullet GSM8K observations, HumanEval / MATH500 table, and prominent anchor-activation vs. KV-block reuse distinction. |
| 26 | `A16 / A16` | Appendix — KVCOMM EVIDENCE | Memory and Data Movement Overhead | Enlarged `KVCOMM_FigA01.png` (all 4 subfigures & legends readable), partial native Table A.6 (Softmax, Offloading, Memory Cost only; Accuracy & Reuse Rate excluded), Author Observation, clearly labeled Our Research Implication, and Not Evaluated scope card. |

## Existing Slide Preservation (Pages 1–8, 11–20)

All 18 pre-existing Interconnect, TokenCake, and Helium slides remain intact with zero content or layout modifications (only automatic footer denominators updated to `/ 10` and `/ A16`).

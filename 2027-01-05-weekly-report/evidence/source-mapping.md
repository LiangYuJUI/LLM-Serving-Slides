# Slide source mapping — 2027-01-05

| Slide | Section | Research focus | Primary source | Figure / visual |
|---|---|---|---|---|
| 1 | Main | Cover | — | — |
| 2 | Main | How does LLMServingSim model intra-node and inter-node GPU communication analytically? | `INTERCONNECT_CAPABILITY_AUDIT.md` (`bcb761a`) | `figures/rack-interconnect.pdf` |
| 3 | Main | Do configured bandwidth and latency directly govern simulated KV cache transfer time? | `experiment_summary.csv`, `transfer_events.csv`, `KV_TRANSFER_SOURCE_AUDIT.md` (`dc72775`) | `figures/kv-pd-setup.pdf` |
| 4 | Main | How does compute–communication overlap affect the impact of KV transfer bandwidth on TTFT? | `experiment_summary.csv`, `overlap_summary.csv`, `EXPERIMENT_RESULTS.md` (`dc72775`) | `figures/kv-overlap-timeline.pdf` |
| 5 (`5/6`) | Main | TokenCake: A KV-Cache-centric Serving Framework for LLM-based Multi-Agent Applications (paper metadata & enlarged Code-Writer / Deep-Research DAGs) | TokenCake arXiv `2510.18586v5` (§1, §7.1, Fig. 1) | `Without-Caption/TokenCake_Fig01a.png`, `TokenCake_Fig01b.png` |
| 6 (`6/6`) | Main | Workload Characteristics and KV Cache Implications (Temporal Underutilization & Spatial Contention) | TokenCake arXiv `2510.18586v5` (§2, Figs. 2a & 3a) | `Without-Caption/TokenCake_Fig02a.png`, `TokenCake_Fig03a.png` |
| 7 (`A1/A6`) | Appendix (WORKLOAD) | Agentic Workflow Structure (paper structural comparison vs. current open-source static DAG dataset) | TokenCake arXiv `2510.18586v5` (§1, §2, §7.1, Fig. 1); `pku-lemonade/TokenCake` `datasets/README.md` & JSONs | Native LaTeX comparison table & open-source dataset metrics |
| 8 (`A2/A6`) | Appendix (WORKLOAD) | Prompt Composition and Prefix Sharing (4 open-source DAG profiles & token budgets) | `pku-lemonade/TokenCake` `datasets/README.md`, `frozen.json`, `continuation.json`, `conversation.json`, `conversation-tools.json` | Native TikZ token-block diagrams & native LaTeX table |
| 9 (`A3/A6`) | Appendix (WORKLOAD) | Workload Generation and Tool Characteristics (two-phase replay & MCP Table 1) | TokenCake arXiv `2510.18586v5` (§2.3 Table 1, §7.1); verified against `TokenCake_Table01.png` | Native TikZ pipeline & native LaTeX `booktabs` Table 1 |
| 10 (`A4/A6`) | Appendix (OPTIMIZATION) | Temporal KV Cache Management (event-driven offload & predictive reload) | TokenCake arXiv `2510.18586v5` (§4, Fig. 7) | `Without-Caption/TokenCake_Fig07.png` |
| 11 (`A5/A6`) | Appendix (OPTIMIZATION) | Spatial KV Cache Management (per-request priority & per-agent-type dynamic partitioning) | TokenCake arXiv `2510.18586v5` (§5, Fig. 8) | `Without-Caption/TokenCake_Fig08.png` |
| 12 (`A6/A6`) | Appendix (OPTIMIZATION) | Coordinated Optimization (shared pressure snapshot, runtime policy & fixed configuration) | TokenCake arXiv `2510.18586v5` (§3.2, Fig. 6, Table 4) | `Without-Caption/TokenCake_Fig06.png`, native LaTeX table |

## Full provenance

### Interconnect & KV transfer validation (Slides 1–4)

- Repository: https://github.com/LiangYuJUI/llmservingsim-research.git
- Branch: `research-main`
- Pinned KV transfer timing validation commit: `dc72775fd82926256a1a70526083918eb40962d6`
- Experiment directory: `experiments/kv_transfer_timing_validation/`
- Recorded simulator base commit: `df05036fbcd522b4853a2879a07e057fa252ebe6`
- Prior interconnect architecture audit commit: `bcb761ab706e6623ae3d8ff74aa847e95f9b9cd6`
- ASTRA-Sim: `df1bdba4d4a09deb3f1dd6738d17a9ab86ae9ba6`
- Analytical backend: `5dc02322f04ac42fcfbb5304d5f7f2fa20d25e3e`
- Third-party copies:
  - `third_party/llmservingsim-kv-transfer-timing-validation/`
  - `third_party/llmservingsim-interconnect-validation/`
- Vector figure scripts: `2027-01-05-weekly-report/figures/rack-interconnect.tex`, `kv-pd-setup.tex`, `kv-overlap-timeline.tex`

### TokenCake paper & open-source dataset (Slides 5–12)

- Paper: Zhuohang Bian, Feiyang Wu, Zhuoran Li, Teng Ma, and Youwei Zhuo, *TokenCake: A KV-Cache-centric Serving Framework for LLM-based Multi-Agent Applications*, EuroSys 2027.
- Preprint version verified: https://arxiv.org/pdf/2510.18586v5
- Official implementation: https://github.com/pku-lemonade/TokenCake
- Open-source workload directory: https://github.com/pku-lemonade/TokenCake/tree/main/tools/tokencake_experiments/datasets
- Dataset README: https://github.com/pku-lemonade/TokenCake/blob/main/tools/tokencake_experiments/datasets/README.md
- Local figure directory: `2027-01-05-weekly-report/figures/TokenCake-KVCacheCentric-MultiAgent-Serving-EuroSys2027/Without-Caption/`
  - Embedded in slides: `TokenCake_Fig01a.png`, `TokenCake_Fig01b.png`, `TokenCake_Fig02a.png`, `TokenCake_Fig03a.png`, `TokenCake_Fig06.png`, `TokenCake_Fig07.png`, `TokenCake_Fig08.png`.
  - Local reference only (not embedded as raster): `TokenCake_Table01.png` (reconstructed as native LaTeX `booktabs` on Slide 9) and `TokenCake_Fig04.png` (system overview; Slide 12 uses `TokenCake_Fig06.png` plus a native TikZ coordination diagram).

### Verified workload distinctions & dataset statistics

- **Original paper vs. public dataset:** The EuroSys '27 paper evaluates two applications (`Code-Writer` with 11 agent types, and `Deep-Research`). The current public repository provides a separate static coding-oriented DAG in four prompt-composition JSON profiles (`frozen.json`, `continuation.json`, `conversation.json`, `conversation-tools.json`).
- **Verified JSON counts across all four profiles:** `24` applications, `29` executable DAG nodes (`27` DAG model-call nodes with `max_tokens > 0` + `2` local nodes with `max_tokens == 0` and `tool == null`), and `36` dependency edges. Across all four profiles, `18` of the `27` model-call nodes attach a simulated `tool` event (`kind`, `duration_s`, `result`, `preserve_generation`).
- **Configured output token budgets (`sum(max_tokens)` per DAG):** `11,300` (`frozen`, `continuation`, `conversation`) and `6,464` (`conversation-tools`, which shortens tool-instruction calls to 128-token budgets). These are aggregate configured generation caps rather than measured output lengths.

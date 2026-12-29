# Slide source mapping — 2027-01-05

| Slide | Research question | Source CSV / report | Figure |
|---|---|---|---|
| 1 | Cover | — | — |
| 2 | How does LLMServingSim model intra-node and inter-node GPU communication analytically? | `INTERCONNECT_CAPABILITY_AUDIT.md` (`bcb761a`) | `figures/rack-interconnect.pdf` |
| 3 | Do configured bandwidth and latency directly govern simulated KV cache transfer time? | `experiment_summary.csv`, `transfer_events.csv`, `KV_TRANSFER_SOURCE_AUDIT.md` (`dc72775`) | `figures/kv-pd-setup.pdf` |
| 4 | How does compute–communication overlap affect the impact of KV transfer bandwidth on TTFT? | `experiment_summary.csv`, `overlap_summary.csv`, `EXPERIMENT_RESULTS.md` (`dc72775`) | `figures/kv-overlap-timeline.pdf` |

## Full provenance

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
- Figure scripts: `2027-01-05-weekly-report/figures/rack-interconnect.tex`, `kv-pd-setup.tex`, `kv-overlap-timeline.tex`

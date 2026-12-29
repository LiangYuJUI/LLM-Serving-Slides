# Slide source mapping — 2027-01-05

| Slide | Research question | Source CSV / report | Figure |
|---|---|---|---|
| 1 | Cover | — | — |
| 2 | What is the scope of this report? | `WEEKLY_REPORT_2027-01-05.md` | — |
| 3 | Which physical interconnect paths matter inside and across a rack? | `INTERCONNECT_CAPABILITY_AUDIT.md` | `figures/rack-interconnect.pdf` |
| 4 | Which interconnects does LLMServingSim actually support? | `interconnect_capability_matrix.csv`, `interconnect_profiles.csv`, `iv_E02-BW-016_network.yml` | capability table and generated config |
| 5 | How sensitive is intra-node TP2 serving to analytical bandwidth and latency? | `experiment_01_summary.csv` | `figures/intra-node-bandwidth.pdf` |
| 6 | How are ranks and logical dimensions mapped across two nodes? | `rank_node_rack_mapping.csv`, `experiment_02_summary.csv` | `figures/inter-node-mapping.pdf` |
| 7 | Can inter-node bandwidth and latency change serving cost independently? | `experiment_02_summary.csv` | `figures/inter-node-bandwidth.pdf` |
| 8 | Does physical node placement automatically change communication cost? | `experiment_03_summary.csv` | `figures/placement-sensitivity.pdf` |
| 9 | Where does the P/D KV SEND actually go? | `kv_transfer_summary.csv` | `figures/kv-transfer-paths.pdf` |
| 10 | Does changing decode placement create a measured cross-node KV transfer? | `experiment_04_summary.csv`, `kv_transfer_summary.csv` | payload table and placement TTFT |
| 11 | Which topologies are frontend features versus standalone backend models? | `standalone_astra.csv`, `experiment_06_summary.csv` | `figures/topology-comparison.pdf` |
| 12 | What is usable now for a serving digital twin? | `INTERCONNECT_EXPERIMENT_RESULTS.md`, `INTERCONNECT_CAPABILITY_AUDIT.md` | proposed hardware-profile outline |
| 13 | What does the current network energy model report? | `network_energy_summary.csv` | `figures/network-energy.pdf` |
| 14 | How complete was the validation campaign? | `analysis_stamp.json`, `experiment_manifest.csv`, `baseline_validation_summary.csv`, `standalone_astra.csv`, `congestion_standalone.csv` | — |
| 15 | Which cases remain unsupported? | `failed_or_unsupported_cases.csv` | — |

The inter-node and KV research questions are split so rank mapping, numerical sweeps, and the observed SEND path remain readable.

## Full provenance

- Repository: https://github.com/LiangYuJUI/llmservingsim-research.git
- Branch: `research-main`
- Pinned merge commit: `df05036fbcd522b4853a2879a07e057fa252ebe6`
- Original interconnect validation commit: `bcb761ab706e6623ae3d8ff74aa847e95f9b9cd6`
- Original experiment base commit: `f487ea2f11c01ccd422d248e01336ffd527fc88b`
- ASTRA-Sim: `df1bdba4d4a09deb3f1dd6738d17a9ab86ae9ba6`
- Analytical backend: `5dc02322f04ac42fcfbb5304d5f7f2fa20d25e3e`
- Third-party copy: `third_party/llmservingsim-interconnect-validation/`
- Figure scripts: `2027-01-05-weekly-report/figures/*.tex`
- Reports: `INTERCONNECT_CAPABILITY_AUDIT.md`, `INTERCONNECT_EXPERIMENT_METHODOLOGY.md`, `INTERCONNECT_EXPERIMENT_RESULTS.md`, `WEEKLY_REPORT_2027-01-05.md`

Experiments were executed on commit `f487ea2`. The later merge commit packages the reports and summaries. The analysis stamp was not modified.

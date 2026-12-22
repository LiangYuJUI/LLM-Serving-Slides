# Source references — 2026-12-29 weekly report

This register identifies every repository, commit, and file used to support the December 29 feasibility presentation. The slides repository does not contain raw simulator logs.

## Repositories

| Role | Location |
| --- | --- |
| Official LLMServingSim | https://github.com/casys-kaist/llmservingsim |
| Official simulator baseline | `e0a738e91b40b81637f2af7058fc5181f45e9a15` |
| Research repository | https://github.com/LiangYuJUI/llmservingsim-research |
| Research branch | `feature/rack-hetero-memory` |
| Presentation repository | https://github.com/LiangYuJUI/LLM-Serving-Slides.git |

The research repository was inspected read-only from a temporary clone of `feature/rack-hetero-memory`. No research files were modified. LLMServingSim was not rerun for this presentation.

## Validated commits

| Phase | Commit | Role in this deck |
| --- | --- | --- |
| Official baseline | `e0a738e91b40b81637f2af7058fc5181f45e9a15` | Unmodified simulator source |
| Phase 1A | `442afb0f13c159d7c87acdee4dd01e5812176cd6` | Four-node heterogeneous DRAM baseline |
| Phase 1B.1 | `89fb900366d66096104ba03b4219f240b3c99be8` | RTX4090 CPU prefix recall |
| Phase 1B.2 | `ad30e8001271f6ccb05f869fef2eabfc296107ad` | DRAM capacity sensitivity; Backup B1 |
| Phase 1C | `079dfaff920bb982889af1a9b06283f97c19aa12` | Heterogeneous DRAM rack, one GPU per node |
| Phase 1D | `652196a7f5631c84773fa13a8733968ad8c20cbf` | Primary evidence: 4 nodes × 3 RTX4090 instances |

At inspection time, `feature/rack-hetero-memory` pointed at the Phase 1D commit `652196a7f5631c84773fa13a8733968ad8c20cbf`. No Phase 1E report or result directory was present.

## Phase 1D files

All paths below are relative to the research repository at commit `652196a7f5631c84773fa13a8733968ad8c20cbf`.

| Path | Use |
| --- | --- |
| `docs/experiments/rack-hetero-memory/phase1d-multi-instance-feasibility.md` | Code-inspection findings: 3 instances per node, private GPU KV pools, shared node CPU prefix pools |
| `docs/experiments/rack-hetero-memory/phase1d-multi-instance-validation.md` | Functional validation report for M0–M3 |
| `configs/cluster/rack_4node_3gpu_rtx4090_hetero_dram.json` | Cluster topology: 4 nodes, 3 RTX4090 TP1 instances, DRAM 4 / 8 / 9 / 16 GiB |
| `experiments/rack_hetero_memory/phase1d/results_summary.md` | Exit status, request counts, hit tokens |
| `experiments/rack_hetero_memory/phase1d/results_summary.csv` | Same summary in CSV form |
| `experiments/rack_hetero_memory/phase1d/cache_sharing_summary.csv` | M1/M2/M3 source, target, GPU hits, CPU hits |
| `experiments/rack_hetero_memory/phase1d/routing_summary.csv` | Round-robin mapping of request IDs to instances and nodes |
| `experiments/rack_hetero_memory/phase1d/kv_init_summary.csv` | 12 independent GPU KV caches, 41,408 tokens / 2,588 blocks / 5,176 MB |
| `experiments/rack_hetero_memory/phase1d/analysis.json` | Per-request TTFT, node CPU occupancy, routing |
| `experiments/rack_hetero_memory/phase1d/workloads/multi_instance_smoke.jsonl` | M0 workload |
| `experiments/rack_hetero_memory/phase1d/workloads/same_node_prefix_reuse.jsonl` | M1 workload |
| `experiments/rack_hetero_memory/phase1d/workloads/cross_node_prefix_isolation.jsonl` | M2 workload |
| `experiments/rack_hetero_memory/phase1d/workloads/same_node_gpu_only.jsonl` | M3 workload |
| `experiments/rack_hetero_memory/phase1d/run_phase1d.sh` | Sequential CPU-only run script |
| `profiler/perf/RTX4090/hardware.yaml` | Official RTX4090 profile: 24 GiB, 1008 GB/s |

GitHub links for the primary files:

- https://github.com/LiangYuJUI/llmservingsim-research/blob/652196a7f5631c84773fa13a8733968ad8c20cbf/docs/experiments/rack-hetero-memory/phase1d-multi-instance-feasibility.md
- https://github.com/LiangYuJUI/llmservingsim-research/blob/652196a7f5631c84773fa13a8733968ad8c20cbf/docs/experiments/rack-hetero-memory/phase1d-multi-instance-validation.md
- https://github.com/LiangYuJUI/llmservingsim-research/blob/652196a7f5631c84773fa13a8733968ad8c20cbf/configs/cluster/rack_4node_3gpu_rtx4090_hetero_dram.json
- https://github.com/LiangYuJUI/llmservingsim-research/blob/652196a7f5631c84773fa13a8733968ad8c20cbf/experiments/rack_hetero_memory/phase1d/results_summary.md
- https://github.com/LiangYuJUI/llmservingsim-research/blob/652196a7f5631c84773fa13a8733968ad8c20cbf/experiments/rack_hetero_memory/phase1d/cache_sharing_summary.csv
- https://github.com/LiangYuJUI/llmservingsim-research/blob/652196a7f5631c84773fa13a8733968ad8c20cbf/experiments/rack_hetero_memory/phase1d/kv_init_summary.csv
- https://github.com/LiangYuJUI/llmservingsim-research/blob/652196a7f5631c84773fa13a8733968ad8c20cbf/experiments/rack_hetero_memory/phase1d/analysis.json

## Phase 1B.2 files for Backup B1

All paths below are relative to the research repository. The capacity numbers were re-read from the Phase 1D branch tip, which still contains the Phase 1B.2 summaries. The Phase 1B.2 commit is `ad30e8001271f6ccb05f869fef2eabfc296107ad`.

| Path | Use |
| --- | --- |
| `docs/experiments/rack-hetero-memory/phase1b2-dram-capacity-sensitivity.md` | One-GPU-per-node DRAM sweep; 9 GiB threshold |
| `experiments/rack_hetero_memory/phase1b2/results_summary.csv` | CPU prefix hit tokens by DRAM capacity |
| `experiments/rack_hetero_memory/phase1b2/results_summary.md` | Same summary in Markdown |

- https://github.com/LiangYuJUI/llmservingsim-research/blob/ad30e8001271f6ccb05f869fef2eabfc296107ad/docs/experiments/rack-hetero-memory/phase1b2-dram-capacity-sensitivity.md
- https://github.com/LiangYuJUI/llmservingsim-research/blob/652196a7f5631c84773fa13a8733968ad8c20cbf/experiments/rack_hetero_memory/phase1b2/results_summary.csv

## Host and hardware notes

| Item | Source |
| --- | --- |
| Oak host, 2× Tesla P40 unused, CPU-only simulation | `docs/experiments/rack-hetero-memory/phase1d-multi-instance-validation.md`; `docs/experiments/rack-hetero-memory/environment.md` |
| RTX4090 memory 24 GiB, bandwidth 1008 GB/s | cluster JSON `npu_mem`; `profiler/perf/RTX4090/hardware.yaml` |
| GDDR6X label | NVIDIA GeForce RTX 4090 vendor memory type. The cluster JSON records `mem_size: 24` and does not name the DRAM standard. The slides use GPU VRAM / GDDR6X and do not label this memory as HBM. |

## Evidence gaps

- Per-request GPU/CPU hit tokens are not written to the request CSV. Sharing results use aggregate and per-node log counters, as documented in the Phase 1D validation report.
- Raw logs under `experiments/rack_hetero_memory/phase1d/results/` are gitignored in the research repository and were not copied here.
- Phase 1E shared-DRAM contention results were not available. Backup B2 is labeled as a planned experiment.

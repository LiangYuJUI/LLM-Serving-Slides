# Simulation results — 2026-12-29 weekly report

All Phase 1D numbers below were read from the research repository at commit `652196a7f5631c84773fa13a8733968ad8c20cbf`. They are simulator observations or code-inspection findings, not real RTX4090 measurements. Phase 1B.2 numbers used on Backup B1 come from the earlier one-GPU-per-node sweep.

## Topology and configuration

| Claim | Value | Experiment / source | Status | Limitation |
| --- | --- | --- | --- | --- |
| Nodes | 4 | `configs/cluster/rack_4node_3gpu_rtx4090_hetero_dram.json` | VERIFIED | Logical rack, not a physical ToR topology |
| GPU instances per node | 3 | same JSON, `num_instances: 3` | VERIFIED | Independent TP1 instances, not TP3 |
| Total GPU instances | 12 | 4 × 3; instance IDs 0–11 | VERIFIED | Not one model tensor-parallelized over 12 GPUs |
| GPU | RTX4090 | JSON `hardware`; official profile | VERIFIED | Simulated from official profiles |
| GPU memory | 24 GiB | JSON `npu_mem.mem_size` | VERIFIED | Config value; GDDR6X is the RTX4090 vendor memory type |
| Model | Llama-3.1-8B | JSON `model_name` | VERIFIED | Same model on every instance |
| Tensor parallelism | 1 | JSON `tp_size: 1`, `num_npus: 1` | VERIFIED | No cross-GPU TP group |
| CPU DRAM per node | 4 / 8 / 9 / 16 GiB | JSON `cpu_mem.mem_size` | VERIFIED | Capacity only; bandwidth/latency are cluster-wide |
| Routing | Global round robin | Phase 1D validation report; `routing_summary.csv` | VERIFIED | Unoptimized RR, request `k` → instance `k % 12` |
| Simulator source | unchanged official baseline `e0a738e…` | Phase 1D reports | VERIFIED | Research repo adds configs, workloads, and docs only |

## GPU KV initialization

| Claim | Value | Source | Status | Limitation |
| --- | --- | --- | --- | --- |
| Independent GPU KV caches | 12 | `kv_init_summary.csv`; 12 MemoryModel startup lines | VERIFIED | Private NPU pools also confirmed by code inspection |
| GPU KV tokens per instance | 41,408 | `kv_init_summary.csv` | VERIFIED | Same capacity on every instance |
| GPU KV blocks per instance | 2,588 | `kv_init_summary.csv` | VERIFIED | Block size 16 |
| Effective GPU KV cache | 5,176 MB ≈ 5.05 GiB | `kv_init_summary.csv`; validation report | VERIFIED | Reported as 5.05 GiB/rank at util 0.83 |

## Memory hierarchy

| Claim | Value | Source | Status | Limitation |
| --- | --- | --- | --- | --- |
| Private GPU KV BlockPool per instance | Yes | Phase 1D feasibility audit, `serving/core/memory_model.py` | CODE INSPECTION | Dynamic confirmation: 0 GPU prefix hits on cross-instance reuse |
| One shared CPU Prefix Pool per node | Yes, with prefix sharing and CPU storage | Phase 1D feasibility audit, `serving/__main__.py` | CODE INSPECTION + M0 occupancy | Requires `--enable-prefix-sharing` |
| CPU pool capacity counted once per node | Yes | M0 occupancy 192 MB and 4.688 / 2.344 / 2.083 / 1.172% | DERIVED from logs | Three instances did not triple the pool |
| Same-node instances access the shared pool | Yes | M1: 511 CPU hit tokens | OBSERVED | Controlled two-request functional test |
| CPU pools isolated across nodes | Yes | M2: 0 CPU hit tokens | OBSERVED | Controlled four-request functional test |
| Sharing requires compatible model / KV layout / block size | Yes | Phase 1D feasibility audit | CODE INSPECTION | Phase 1D uses Llama-3.1-8B on every instance |
| Inclusive write-through to CPU | Yes | Phase 1D feasibility audit, `kv_cache_manager.py` | CODE INSPECTION | CPU storage is not described as eviction-only |

## M0 — routing smoke test

| Claim | Value | Source | Status | Limitation |
| --- | --- | --- | --- | --- |
| Workload | 24 synthetic requests, 2 per instance | `multi_instance_smoke.jsonl`; validation report | VERIFIED | Topology test, not a throughput benchmark |
| Completed requests | 24 / 24 | `results_summary.csv` | OBSERVED | Exit code 0 |
| GPU prefix hits | 0 | `results_summary.csv` | OBSERVED | Unique prefixes |
| CPU prefix hits | 0 | `results_summary.csv` | OBSERVED | Unique prefixes |
| Simulated latency | 6.305 s | `results_summary.csv` | OBSERVED | Not used as a performance claim on the slides |
| Physical Tesla P40 GPUs | unused | validation report | VERIFIED | CPU-only simulation on Oak |

## M1 — same-node cross-instance reuse

| Claim | Value | Source | Status | Limitation |
| --- | --- | --- | --- | --- |
| Request 0 → Instance 0, Node 0 | Yes | `routing_summary.csv` | OBSERVED | RR placement |
| Request 1 → Instance 1, Node 0 | Yes | `routing_summary.csv` | OBSERVED | Different GPU instance, same node |
| GPU prefix hits | 0 | `cache_sharing_summary.csv` | OBSERVED | Private GPU caches |
| CPU prefix hits | 511 tokens | `cache_sharing_summary.csv`; `analysis.json` | OBSERVED | 512-token prompt; last-token recompute on a full-prompt hit |
| Recall TTFT | 17.787 ms | `analysis.json` request 1 TTFT 17,786,797 ns | OBSERVED | Simulator TTFT, not a physical DRAM I/O measurement |
| Cold request TTFT | 48.306 ms | `analysis.json` request 0 TTFT 48,305,533 ns | OBSERVED | Context only; not a headline speedup |

## M2 — different-node isolation

| Claim | Value | Source | Status | Limitation |
| --- | --- | --- | --- | --- |
| Original prefix stored by Instance 0, Node 0 | Yes | routing + node 0 CPU occupancy 192 MB after fillers | OBSERVED | Fillers occupy instances 1 and 2 |
| Reuse request routed to Instance 3, Node 1 | Yes | `routing_summary.csv` request 3 | OBSERVED | Different node |
| GPU prefix hits | 0 | `cache_sharing_summary.csv` | OBSERVED | |
| CPU prefix hits | 0 | `cache_sharing_summary.csv` | OBSERVED | Node 1 recomputed and stored its own copy |
| Recall TTFT | 48.548 ms | `analysis.json` request 3 TTFT 48,547,778 ns | OBSERVED | Matches a cold prefill; not a scheduler comparison |

## M3 — GPU-only control

| Claim | Value | Source | Status | Limitation |
| --- | --- | --- | --- | --- |
| Same-node different-instance reuse attempt | Yes | `same_node_gpu_only.jsonl`; routing | OBSERVED | CPU prefix storage disabled |
| GPU prefix hits | 0 | `cache_sharing_summary.csv` | OBSERVED | CPU hits recorded as n/a in the sharing CSV |
| Recall TTFT | 49.053 ms | `analysis.json` request 1 TTFT 49,052,948 ns | OBSERVED | Control for M1; not an optimized baseline |
| Sharing + `--prefix-storage None` | Official summary crash after completion | `m3_sharing_none_crash.txt` | VERIFIED | Successful M3 used GPU prefix caching without sharing |

## Phase 1B.2 — Backup B1 only

| DRAM per node | CPU prefix hit tokens | Source | Status | Limitation |
| --- | ---: | --- | --- | --- |
| 1–8 GiB | 0 | `phase1b2/results_summary.csv` | OBSERVED | One RTX4090 instance per node |
| 9–64 GiB | 16,380 | same CSV | OBSERVED | 72-request workload, 4 cluster RPS, 4,096 input / 128 output tokens |

The 9 GiB threshold must not be generalized to the Phase 1D three-GPU-per-node architecture.

## Phase 1E

No Phase 1E results were present on `feature/rack-hetero-memory` at inspection. Backup B2 is a planned experiment and contains no numerical results.

## Modeling limitations carried into the slides

- CPU-only simulation using official RTX4090 profiles; no real GPU execution.
- Oak’s physical Tesla P40 devices were unused.
- Synthetic token IDs, not a production tokenizer trace.
- Same model on all twelve instances.
- RR is unoptimized global round-robin.
- Analytical interconnect, not a physical rack or ToR switch.
- CPU write-through latency is recorded for accounting and treated as overlapped; this is not a full CPU I/O stack.
- No SSD, CXL, energy, or carbon model in the Phase 1D runs.
- M1/M2/M3 are controlled functional comparisons, not routing-optimization benchmarks.

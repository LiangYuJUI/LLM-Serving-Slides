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

## Phase 1E — shared DRAM capacity contention

Provenance: the Phase 1E commit `273193ba7eac1da2c38f6d29def724e21a2b3a64` was not available on GitHub, and the local research repository was not accessible on this machine. The values below are the supplied validated Phase 1E results. They were not re-read from primary CSVs during this update. They remain simulator observations, not real RTX4090 measurements.

### Architecture

Same Phase 1D topology: 4 nodes, 3 independent RTX4090 TP1 instances per node, 12 GPU serving instances, Llama-3.1-8B, private GPU KV caches, one shared CPU Prefix Pool per node, DRAM 4 / 8 / 9 / 16 GiB, unmodified official LLMServingSim.

### Node 0 capacity threshold

Node 0 has 4 GiB CPU DRAM. Target prefix: 4096 input tokens, 128 output tokens, 512 MiB. CPU chunk: 256 tokens. Recall is routed to another GPU instance on the same node.

In this controlled Llama-3.1-8B TP1 BF16 setup, KV memory is 128 KiB per token, so one unique 4,096-token prefix occupies 512 MiB. Then 8 unique prefixes × 512 MiB = 4,096 MiB and 9 unique prefixes × 512 MiB = 4,608 MiB. These counts are unique cached KV prefixes in the Node 0 pool shared by three GPU instances, not eight or nine physical GPUs. A 4 GiB pool can retain eight such copies in this experiment if no other data is stored. The 512 MiB prefix size must not be generalized to all workloads. A later miss does not mean the CPU pool is physically empty. CPU Hits = 4095 means the subsequent recall matched the target prefix, not that the whole pool stores only 4095 tokens.

| Condition | Unique working set | CPU hit tokens | Recall TTFT | Outcome | Status |
| --- | ---: | ---: | ---: | --- | --- |
| P0 | 512 MiB | 4095 | 19.93 ms | HIT | SUPPLIED VALIDATED |
| P1 | 3584 MiB | 4095 | 19.33 ms | HIT | SUPPLIED VALIDATED |
| W8 | 4096 MiB | 4095 | 20.06 ms | HIT | SUPPLIED VALIDATED |
| P2 | 4608 MiB | 0 | 401.85 ms | MISS | SUPPLIED VALIDATED |

At or below 4 GiB in this controlled sequence, the target prefix remained reusable. At 4608 MiB of unique CPU-written KV data, the later recall missed. Target eviction is **INFERRED** from capacity saturation and the subsequent miss. Direct CPU eviction events are **NOT OBSERVABLE**.

### Fixed aggregate working set

Same seven unique prefixes, same ordering, total 3584 MiB. Writer count is the number of GPU instances contributing unique prefixes to the same CPU pool. The working set is not the sum of the GPUs' maximum KV cache capacities.

| Condition | Writers | CPU hit tokens | Recall TTFT | Status |
| --- | ---: | ---: | ---: | --- |
| E0 | 1 | 4095 | 19.33 ms | SUPPLIED VALIDATED |
| E1 | 2 | 4095 | 19.37 ms | SUPPLIED VALIDATED |
| E2 | 3 | 4095 | 19.89 ms | SUPPLIED VALIDATED |

Writer count alone did not alter retention when aggregate working set and write order were held constant.

### Growing aggregate working set

Each writer contributes three unique prefixes.

| Condition | Writers | Working set | CPU hit tokens | Recall TTFT | Status |
| --- | ---: | ---: | ---: | ---: | --- |
| E0G | 1 | 1536 MiB | 4095 | 19.40 ms | SUPPLIED VALIDATED |
| E1G | 2 | 3072 MiB | 4095 | 20.12 ms | SUPPLIED VALIDATED |
| E2G | 3 | 4608 MiB | 0 | 401.95 ms | SUPPLIED VALIDATED |

The miss occurred after the aggregate working set exceeded the shared pool capacity. This is shared CPU cache capacity contention, not physical DRAM bandwidth contention.

### E3 heterogeneous DRAM capacity

Each node receives an equivalent 8704 MiB unique working set.

| Node | DRAM | CPU hit tokens | Recall TTFT | Outcome | Status |
| --- | ---: | ---: | ---: | --- | --- |
| 0 | 4 GiB | 0 | 401.40 ms | MISS | SUPPLIED VALIDATED |
| 1 | 8 GiB | 0 | 402.02 ms | MISS | SUPPLIED VALIDATED |
| 2 | 9 GiB | 4095 | 19.58 ms | HIT | SUPPLIED VALIDATED |
| 3 | 16 GiB | 4095 | 19.78 ms | HIT | SUPPLIED VALIDATED |

This is a deterministic synthetic workload, not a universal recommended DRAM threshold. It is distinct from the Phase 1B.2 one-GPU-per-node sweep.

### Verification classes

| Class | Items |
| --- | --- |
| VERIFIED in the supplied Phase 1E report | CPU hit counters, recall TTFT, CPU pool occupancy, workload mapping, capacity configurations |
| INFERRED | Target prefix eviction from capacity saturation and subsequent miss |
| NOT OBSERVABLE | Direct CPU eviction events, physical bandwidth contention, true PCIe congestion, per-request hit counters |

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
- Phase 1E eviction is inferred; the simulator does not expose direct CPU eviction event logs.
- Phase 1E does not model physical DRAM bandwidth contention.
- Phase 1E primary artifacts could not be re-opened on this machine; see the provenance note above.

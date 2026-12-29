# Interconnect Experiment Methodology

## Objective

Validate what LLMServingSim can simulate for GPU, node, and rack communication. This is a capability study, not a scheduler proposal.

## Environment

- Worktree branch: `feature/intra-rack-interconnect-validation`
- CPU-only analytical simulation, `CUDA_VISIBLE_DEVICES` empty
- Hardware compute profiles already in `profiler/perf/`
- No GPU profiling and no submodule update

## Controlled variables

Each sweep changes one network factor. Model, TP/DP/EP, workload file, deterministic token IDs, and scheduler defaults stay fixed.

If a network change also changes batching, that result is kept and treated as an indirect serving effect. The isolated 1-request workloads are the primary communication probes.

## Workloads

| ID | File | Use |
|---|---|---|
| Workload A | `wl_a_*_isl512_osl16.jsonl` | Isolated communication |
| Workload B | `wl_b_*_n16_isl512_osl32.jsonl` | 16 requests, 5 ms stagger |
| KV sweep | `wl_kv_llama_isl{512,2048,8192,16384}_osl32.jsonl` | P/D transfer size |
| Prefix | `wl_prefix_llama_n8.jsonl` | 8 requests, 256-token shared prefix |

All requests are deterministic. Token IDs are generated, not sampled.

## Hardware and interconnect profiles

Compute profile and interconnect profile are separate facts.

- RTX PRO 6000 compute tables are used throughout E01-E04.
- Measured 2-GPU link on this machine: 28.106743 GiB/s, 6600 ns, from `profiler/perf/RTXPRO6000/hardware.yaml`.
- RTX PRO 6000 does not provide NVLink. NVLink/NVSwitch cases are counterfactual.
- PCIe Gen5 x16 theoretical unidirectional payload after 128b/130b is 63.015 GB/s = 58.6877 GiB/s.
- Vendor line rates are converted from GB/s or Gb/s to GiB/s before use.
- Synthetic sweeps are labeled `CUSTOM_SYNTHETIC`.

Profiles: `configs/interconnect_profiles/` and `results/summaries/interconnect_profiles.csv`.

## Experimental matrix

- Baseline: official configs, 10 requests from `workloads/example_trace.jsonl`
- E01: Qwen3-32B TP2, BW 16-512 GiB/s at 500 ns; latency 500-20000 ns at 128 GiB/s; PCIe/NVLink/NVSwitch equivalents; two independent TP1 negative controls
- E02: Qwen3-30B-A3B TP2/DP2/EP4 dual node; inter-node BW/latency; intra-node isolation; PCIe+Ethernet, NVLink+IB, NVLink+RoCE equivalents
- E03: 1x4 vs 2x2 with identical links, then hierarchical links; cross-node TP attempt
- E04: Llama-3.1-8B P/D same-node vs two-node; KV size; BW; same-parameter placement; dual-node prefix CPU sharing
- E05: frontend topology audit plus ASTRA-Sim standalone FullyConnected/Ring/Switch and congestion
- E06: rack audit plus standalone 3-D candidate
- E07: existing power model, synthetic coefficients

## Metrics

Serving metrics come from the per-request CSV and simulator stdout. TTFT/TPOT are stored in ns and reported in ms.

Throughput is reported as requests/s, output tokens/s, and total tokens/s.

Communication bytes are logical trace `comm_size` sums. Physical hop traffic is unavailable.

Exposed communication is the max over ranks of the sum of per-iteration exposed-communication cycles. That sum can exceed simulation duration and is not a runtime percentage.

P95 on 1-request workloads is descriptive only.

P/D transfer latency is not logged separately. TTFT is used as a proxy and labeled as such.

## Reproducibility

Each run records git SHA, ASTRA-Sim SHA, analytical backend SHA, workload hash, generated network/system files, and wall-clock time. E01-REPEAT-BW128 matched E01-BW-128 exactly: 433154821 ns.

## Failure handling

Timeouts: 180 s baseline, 240 s default, 300 s KV. Failures are stored under `results/failed_cases/`. No silent retries.

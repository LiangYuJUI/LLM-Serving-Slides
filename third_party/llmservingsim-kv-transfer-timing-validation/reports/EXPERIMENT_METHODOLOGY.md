# Experiment Methodology

## Scope

This study measures simulated KV-cache SEND timing, prefill/compute overlap, and
TTFT under controlled analytical link settings. It does not change the scheduler,
KV policy, network protocol, or P/D rank mapping.

## Fixed configuration

| Item | Value |
|---|---|
| Model | Llama-3.1-8B |
| GPU compute profile | RTX PRO 6000 |
| Physical GPUs | 2 |
| Prefill / decode instances | 1 / 1 |
| Prefill TP / decode TP | 1 / 1 |
| Input / output length | 8192 / 32 |
| Requests | 1 |
| Workload | `workloads/wl_kv_llama_isl8192_osl32.jsonl` |
| Workload SHA-256 | `15f9a1bb767d46dbb4fdcf2d0944d9cbdb64ec199bd5a0b309df45e9b0c5bc83` |
| Default chunk size | 2048 tokens, 4 prefill chunks |
| Network backend | congestion-unaware analytical |
| Placement for A-F | same node |

The workload is the E04 deterministic request: arrival at 0 ns, token IDs
`1..8192`, output IDs `100000..100031`. Serving defaults were left unchanged,
including `--max-num-batched-tokens=2048` and chunked prefill.

All link settings are synthetic analytical values, not measured PCIe, NVLink, or
InfiniBand results.

## Matrix

| Case | Bandwidth (GiB/s) | Link latency (ns) | Placement | Role |
|---|---:|---:|---|---|
| A | 128 | 500 | same node | baseline |
| B | 16 | 500 | same node | bandwidth sensitivity |
| C | 128 | 20000 | same node | latency sensitivity |
| D | 16 | 20000 | same node | combined slower link |
| E | 4 | 500 | same node | stress, run because A-D TTFT stayed near 398 ms |
| F | 1 | 500 | same node | stress |
| P1 | 128 | 500 | same node | placement control |
| P2 | 128 | 500 | two nodes | placement control |
| A_REGRESSION_OFF | 128 | 500 | same node | instrumentation off |
| A_REPEAT | 128 | 500 | same node | deterministic repeat |

Generated `network.yml` was checked after every run. For this P/D layout the
backend topology is `[1, 3]` on every case, including P2. Scalar `link_bw` and
`link_latency` are copied onto both dimensions.

## Instrumentation

`--kv-transfer-timing` sets ASTRA-Sim `trace-enabled=1` and harvests the existing
node issue/callback log. Timestamps are simulation ticks in nanoseconds.

KV SEND duration is `callback tick - issue tick` of
`COMM_SEND_NODE_kv_proj_NONE_<src>_<dst>`. RECV completion is paired by matching
end tick. Message size comes from the prefill text trace `qkv_proj` `comm_size`.

The extra P/D message after each chunk is `COMM_SEND_NODE_sampler_*`. It is
recorded separately and is not counted as a KV transfer event.

Scheduler handoff time is the frontend simulation clock at
`router.transfer_prefill_request()`. TTFT comes from the request CSV.

Instrumentation does not insert communication delay. Case A with the flag off
and on produced identical clocks, TTFT, TPOT, and completion time.

## Timing definitions

Per-event analytical reference:

```text
serialization_delay_ns = message_size_bytes / (bandwidth_gib_s * 2^30) * 1e9
fixed_link_delay_ns    = hop_count * link_latency_ns
theoretical_transfer_duration_ns = serialization_delay_ns + fixed_link_delay_ns
```

The backend value used for the error check is that expression truncated toward
zero to an integer nanosecond.

```text
C = union of prefill COMP intervals
K = union of KV SEND intervals
overlap ratio = |C ∩ K| / |K|
transfer tail = last KV SEND end - last prefill COMP end
```

`transfer_active_time` is `|K|`. `transfer_makespan` is last KV end minus first
KV start. Effective bandwidths:

- per-event: message bytes / SEND duration
- aggregate transfer-active: total KV bytes / `|K|`
- end-to-end: total KV bytes / makespan

The congestion-unaware backend does not share one physical-link budget across
concurrent messages. In these runs the 128 KV SENDs did not overlap each other,
so `|K|` equals the sum of event durations.

Transfer outside compute and transfer tail are not labeled critical-path
communication unless the timestamps show that TTFT waited for them.

## Commands

```bash
.venv/bin/python -m serving \
  --cluster-config experiments/kv_transfer_timing_validation/configs/A.json \
  --dataset experiments/kv_transfer_timing_validation/workloads/wl_kv_llama_isl8192_osl32.jsonl \
  --num-reqs 0 \
  --output <raw>/requests.csv \
  --run-id kv_A \
  --keep-inputs --save-trace-text --log-level WARNING \
  --kv-transfer-timing --kv-transfer-timing-dir <raw>/timing
```

`CUDA_VISIBLE_DEVICES` was empty. Each run isolated `astra-sim/log` before an
instrumented simulation so rotated logs could not mix cases.

## Recorded SHAs

| Component | SHA |
|---|---|
| Repository | `df05036fbcd522b4853a2879a07e057fa252ebe6` |
| ASTRA-Sim | `df1bdba4d4a09deb3f1dd6738d17a9ab86ae9ba6` |
| Analytical backend | `5dc02322f04ac42fcfbb5304d5f7f2fa20d25e3e` |

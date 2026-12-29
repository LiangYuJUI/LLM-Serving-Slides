# Limitations

## Rank mapping

The current P/D implementation sends KV cache to a virtual rank associated with
the prefill instance rather than directly to the physical decode GPU rank.

Observed path on every case, including cross-node P2:

```text
prefill compute rank 0 → prefill virtual rank 1
```

Decode rank 2 does not receive the KV SEND. Bandwidth and latency sensitivity
in this study is therefore sensitivity of that virtual-rank path. It is not a
validation of physical cross-node KV routing.

## What the timestamps can and cannot prove

- SEND duration is the ASTRA-Sim issue-to-callback interval.
- RECV issue occurs when the virtual-rank graph starts, so RECV duration
  includes wait time. SEND duration is the transfer interval used here.
- Transfer outside compute and transfer tail are interval measurements. On F,
  TTFT equals last KV SEND end plus the extra sampler message, which is
  timestamp evidence that the virtual-rank wait entered TTFT. A redesigned
  counterfactual path to the decode GPU was not executed.
- Overlap is measured against prefill COMP intervals on rank 0. It does not
  include host time.

## Backend model

The default serving backend is congestion-unaware FullyConnected analytical
communication. Concurrent messages do not share a bandwidth budget. Link
contention, NICs, switches, and native PCIe/NVLink/InfiniBand protocols are not
modeled. In these single-request runs the 128 KV SENDs did not overlap each
other.

Hop count is 1. Scalar cluster `link_bw` / `link_latency` were applied to both
topology dimensions. P2 kept `npus_count: [1, 3]`, so the second physical node
did not create a distinct KV network dimension.

## Instrumentation

- Default serving leaves `trace-enabled` unset. Timing requires
  `--kv-transfer-timing`.
- Node tracing writes a large ASTRA log and can rotate at 10 MiB. The runner
  therefore starts each instrumented case from an empty `astra-sim/log`.
- `request_id` is 0 because the workload has one request.
- Raw traces and harvested logs stay under the gitignored `results/raw/`
  directory. Committed summaries are sufficient to redraw the figures.

## Workload and hardware

The study uses one deterministic 8192/32 request, Llama-3.1-8B, and the
RTX PRO 6000 compute profile. It is a CPU analytical simulation. It does not
measure a real GPU transfer.

Stress cases E and F were added only after A-D TTFT remained near 398 ms.
They are not a full bandwidth sweep.

## Out of scope

Rank mapping was not redesigned. No scheduler, congestion model, or physical
cross-node P/D path was added.

# Experiment Results

All numbers come from simulator request CSVs and ASTRA-Sim node issue/callback
ticks. Theoretical values are sanity checks only.

## Trace validation

Every instrumented run produced:

- logical KV bytes: `1073741824` (1 GiB)
- KV SEND events: 128
- message size: 8388608 bytes (8 MiB) on every event
- 4 prefill chunks × 32 layers
- SEND rank 0 → rank 1, destination is the prefill virtual rank
- selected network dimension: 1
- hop count: 1

Decode rank 2 issued no KV RECV.

## Instrumentation regression

| Metric | A, instrumentation off | A, instrumentation on |
|---|---:|---:|
| Simulation duration (ns) | 773241304 | 773241304 |
| TTFT (ms) | 398.025401 | 398.025401 |
| TPOT (ms) | 12.103738 | 12.103738 |
| End-to-end latency (ms) | 773.241304 | 773.241304 |
| Completed requests | 1 | 1 |
| Logical KV bytes | 1073741824 | 1073741824 |

`A_REPEAT` matched A exactly, including every KV SEND start and end tick.

## Per-event transfer time

Measured SEND duration matched the backend formula on every event
(`max_abs_duration_error_ns = 0`). The analytical floating-point reference is
0.15625 ns above the truncated backend value, except E and F where the float
value itself is already integral or 1 ns above.

| Case | BW | Latency | Serialization (μs) | Fixed latency (μs) | Analytical (μs) | Simulated (μs) |
|---|---:|---:|---:|---:|---:|---:|
| A | 128 | 500 | 61.035 | 0.500 | 61.535 | 61.535 |
| B | 16 | 500 | 488.281 | 0.500 | 488.781 | 488.781 |
| C | 128 | 20000 | 61.035 | 20.000 | 81.035 | 81.035 |
| D | 16 | 20000 | 488.281 | 20.000 | 508.281 | 508.281 |
| E | 4 | 500 | 1953.125 | 0.500 | 1953.625 | 1953.624 |
| F | 1 | 500 | 7812.500 | 0.500 | 7813.000 | 7812.999 |

Bandwidth changed SEND duration. Latency changed SEND duration. Figure
`figures/kv_transfer_time.*` shows A-D.

## Summary table

Times are nanoseconds unless noted. Transfer tail is last KV SEND end minus
prefill compute end.

| Case | BW | Lat | KV bytes | Events | Mean event | Transfer active | Overlap % | Tail | TTFT ms | TPOT ms |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| A | 128 | 500 | 1073741824 | 128 | 61535 | 7876480 | 100.0 | -3809976 | 398.025401 | 12.103738 |
| B | 16 | 500 | 1073741824 | 128 | 488781 | 62563968 | 100.0 | -3382730 | 398.025401 | 12.103738 |
| C | 128 | 20000 | 1073741824 | 128 | 81035 | 10372480 | 100.0 | -3790476 | 398.103401 | 12.103738 |
| D | 16 | 20000 | 1073741824 | 128 | 508281 | 65059968 | 100.0 | -3363230 | 398.103401 | 12.103738 |
| E | 4 | 500 | 1073741824 | 128 | 1953624 | 250063872 | 100.0 | -1917887 | 398.025401 | 12.103738 |
| F | 1 | 500 | 1073741824 | 128 | 7812999 | 1000063872 | 39.66 | 139169006 | 1001.429149 | 12.103738 |
| P1 | 128 | 500 | 1073741824 | 128 | 61535 | 7876480 | 100.0 | -3809976 | 398.025401 | 12.103738 |
| P2 | 128 | 500 | 1073741824 | 128 | 61535 | 7876480 | 100.0 | -3809976 | 398.025401 | 12.103738 |

Additional fields are in `results/summaries/experiment_summary.csv`.

## Overlap and TTFT

On A-E, every KV SEND interval sat inside the prefill COMP union. Overlap ratio
was 100%. The last KV SEND finished 1.9-3.8 ms before prefill compute ended.
TTFT was stamped 500 ns or 20000 ns after that last prefill COMP, equal to the
configured link latency.

A vs B: transfer-active time rose from 7.876 ms to 62.564 ms. TTFT did not
change.

A vs C: each KV SEND grew by 19.5 μs. TTFT rose by 0.078 ms. That 78000 ns
equals four extra P/D sampler messages, one per prefill chunk, each lasting the
new 20000 ns latency instead of 500 ns. The last sampler SEND ended at the TTFT
timestamp. KV transfer itself still finished before prefill compute ended.

C vs D: bandwidth again changed transfer-active time and left TTFT at
398.103401 ms.

E at 4 GiB/s still hid the longer sends: last KV end 396.107014 ms, prefill
compute end 398.024901 ms, TTFT 398.025401 ms.

F at 1 GiB/s broke that hiding. Each 8 MiB SEND took 7812999 ns. The next KV
SEND started when the previous SEND ended. Chunk 1 prefill compute started only
after chunk 0's virtual-rank wait completed. Last KV SEND ended at
1001428646 ns. TTFT was 1001429149 ns, 503 ns later, matching the extra sampler
message at 1 GiB/s. Transfer outside compute was 603.404 ms. Transfer tail was
139.169 ms. Overlap ratio fell to 39.66%.

Figure `figures/compute_transfer_timeline.*` shows A and D on one time scale,
with a last-20 ms zoom. Figure `figures/transfer_time_vs_ttft.*` shows that
A-D transfer-active time can grow while TTFT stays nearly flat. The TTFT panel
uses a zoomed axis so the 0.078 ms latency step is visible.

## Effective bandwidth

On A, per-event and transfer-active bandwidth were both 126.960 GiB/s. Makespan
throughput was 2.539 GiB/s because the 128 sends are spread across the prefill
window. These are different denominators. Makespan throughput is not the link
rate.

## Placement negative control

P1 same-node and P2 cross-node both generated:

```text
topology: [FullyConnected, FullyConnected]
npus_count: [1, 3]
bandwidth: [128.0, 128.0]
latency: [500.0, 500.0]
```

Both used SEND 0 → 1 on dimension 1, identical transfer ticks, and TTFT
398.025401 ms. Physical node placement did not change the current P/D KV path.

The current P/D implementation sends KV cache to a virtual rank associated with
the prefill instance rather than directly to the physical decode GPU rank.

## Answers

1. Bandwidth changes KV SEND duration. It changed TTFT only after the stress
   case made serialized sends longer than the remaining prefill work.
2. Latency changes KV SEND duration. On A-D the TTFT change tracked the extra
   per-chunk sampler message, not the hidden KV sends.
3. On A-E, 100% of KV SEND time overlapped prefill COMP. That overlap kept the
   extra transfer time out of TTFT.
4. TTFT stayed near 398 ms while transfers remained inside prefill compute.
   TTFT rose at 1 GiB/s when later chunks waited for the virtual rank.
5. This implementation cannot validate physical cross-node P/D KV routing.
   P2 still sent rank 0 to virtual rank 1.

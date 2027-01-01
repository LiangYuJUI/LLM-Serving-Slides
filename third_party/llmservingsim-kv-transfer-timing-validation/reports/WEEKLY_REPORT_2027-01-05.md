# Weekly Report 2027-01-05

KV cache transfer bandwidth, latency, and compute-overlap validation.

Slide 2 of the existing interconnect deck remains **Intra-Rack Interconnect Architecture**. The notes below cover the next one or two slides.

## Proposed Slide 3 — KV Cache Transfer: Bandwidth and Latency Sensitivity

**Setup.** Two GPUs, one prefill instance and one decode instance, TP1/TP1. Llama-3.1-8B on the RTX PRO 6000 compute profile. One deterministic 8192/32 request. Same-node analytical links. The text traces contain 1 GiB of logical KV cache in 128 layer sends of 8 MiB.

| Case | Bandwidth | Link latency | Simulated SEND time | TTFT |
|---|---:|---:|---:|---:|
| A | 128 GiB/s | 500 ns | 61.535 μs | 398.025 ms |
| B | 16 GiB/s | 500 ns | 488.781 μs | 398.025 ms |
| C | 128 GiB/s | 20000 ns | 81.035 μs | 398.103 ms |
| D | 16 GiB/s | 20000 ns | 508.281 μs | 398.103 ms |

Figure: `figures/kv_transfer_time.pdf`

**Observation.** Measured KV SEND duration tracked the analytical bandwidth and latency settings on every event. TTFT did not follow the SEND-time change on this matrix.

## Proposed Slide 4 — Overlapping KV Cache Transfer with Prefill Computation

Figure: `figures/compute_transfer_timeline.pdf`

On cases A-D, 100% of KV SEND time overlapped prefill compute, and the last KV SEND finished 3.4-3.8 ms before prefill compute ended. Transfer-active time rose from 7.876 ms on A to 62.564 ms on B, while TTFT stayed 398.025 ms.

The 0.078 ms TTFT increase on C and D matches four extra P/D sampler messages, one per prefill chunk, each taking the 20000 ns link latency. Those messages, not the hidden KV sends, moved TTFT.

A 1 GiB/s stress run made each SEND 7.813 ms. Later chunks waited for the virtual rank, overlap fell to 39.66%, and TTFT rose to 1001.429 ms.

Figure: `figures/transfer_time_vs_ttft.pdf`

**Observation.** Extra KV transfer time appears in TTFT only after it is no longer covered by remaining prefill compute and the virtual-rank wait.

## Mandatory limitation

The current P/D implementation sends KV cache to a virtual rank associated with the prefill instance rather than directly to the physical decode GPU rank.

Same-node and cross-node placement both used SEND rank 0 → virtual rank 1 and produced the same TTFT. This bandwidth study does not validate physical cross-node KV cache routing.

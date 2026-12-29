# Numerical validation — 2027-01-05

All values below were re-read from `third_party/llmservingsim-interconnect-validation/summaries/` after checkout of `df05036fbcd522b4853a2879a07e057fa252ebe6`. Experiment rows record git SHA `f487ea2f11c01ccd422d248e01336ffd527fc88b`.

## E01 intra-node TP2, isolated 512 / 16, latency 500 ns

| Bandwidth (GiB/s) | TTFT (ms) | TPOT (ms) | Clocks (ns) |
|---:|---:|---:|---:|
| 16 | 92.019 | 25.048 | 468735311 |
| 32 | 72.331 | 25.005 | 448404077 |
| 64 | 62.486 | 24.983 | 438236525 |
| 128 | 57.565 | 24.973 | 433154821 |
| 256 | 55.103 | 24.967 | 430611897 |
| 512 | 53.873 | 24.965 | 429342507 |

- TTFT reduction: `(92.019073 - 53.873073) / 92.019073 = 41.46%`, reported as 41.5%.
- Duration reduction: `(468735311 - 429342507) / 468735311 = 8.40%`, reported as 8.4%.
- Latency 500 → 20,000 ns at 128 GiB/s: TPOT 24.973 → 30.023 ms.
- Negative control clocks: 785011246 at 16 / 128 / 512 GiB/s; AllReduce bytes = 0.

## E02 dual-node TP2 / DP2 / EP4

- Inter-node BW 8 / 16 / 128 GiB/s: TTFT 29.234 / 25.198 / 21.666 ms.
- TTFT reduction 8 → 128: 25.89%, reported as 25.9%.
- Inter-node latency 500 → 50,000 ns at 16 GiB/s: TPOT 3.985 → 8.737 ms.
- Logical bytes on isolated E02: AllReduce 108982272, AllGather 136566784, ReduceScatter 292552704.
- Serving traces use AllGather + ReduceScatter, not an ALLTOALL opcode.

## E03 placement

- E03-A and E03-B clocks: 80261788 ns = 80.262 ms, identical TTFT 19.794 ms.
- E03-D hierarchical clocks: 114055756 ns = 114.056 ms.
- Duration increase: `(114.056 - 80.262) / 80.262 = 42.10%`, reported as 42.1%.

## E04 KV transfer

- Logical KV payload: 512 → 64 MiB, 2048 → 256 MiB, 8192 → 1 GiB, 16384 → 2 GiB.
- 8192-token case: 1073741824 bytes, 128 events.
- Same-parameter placement, 64 GiB/s / 5000 ns: TTFT 398.043 ms on both placements.
- `kv_transfer_latency_ns` is `unavailable`. TTFT is not used as KV transfer latency.
- Observed destination: prefill virtual sender rank. Decode rank 2 has no KV RECV.

## E05 / E06 standalone

- FullyConnected / Ring / Switch 1 MiB AllReduce, congestion-unaware: 33829 / 33829 / 36829 cycles.
- Rank 0→1 / 0→2 / 0→4 / 0→7: 8129 / 35517 / 142070 / 8129 cycles.

## E07 energy

- TP2 default: link 2.19 J, NIC 8.66 J, duration 0.433155 s.
- energy_per_bit 16: link 2.26 J, NIC 8.66 J.
- Higher idle: link 8.69 J, NIC 17.33 J.
- Coefficients are synthetic.

## Campaign counts

- Serving runs: 77; passed 76; failed 1 (`BASE-rtx4090_tp2`).
- Successful official baseline matches: 6.
- Standalone topology records: 53.
- Congestion microbenchmark records: 4.
- These populations are not added together.

# Numerical validation — 2027-01-05

All Slide 3 and Slide 4 values below were verified directly against `third_party/llmservingsim-kv-transfer-timing-validation/summaries/experiment_summary.csv`, `overlap_summary.csv`, `placement_negative_control.csv`, and `validation_summary.json` checked out from `https://github.com/LiangYuJUI/llmservingsim-research.git` (`research-main`) at pinned commit `dc72775fd82926256a1a70526083918eb40962d6`.

## Experimental setup (Slide 3)

- Model: Llama-3.1-8B (`EXPERIMENT_METHODOLOGY.md`, `WEEKLY_REPORT_2027-01-05.md`)
- GPU Profile: RTX PRO 6000
- Input / Output Tokens: 8,192 / 32
- Logical KV bytes: `1073741824` bytes (1 GiB)
- KV SEND events: `128` events × `8388608` bytes (`8 MiB`) per event (4 prefill chunks × 32 layers)
- Network topology: `FullyConnected`, selected dimension `1`, hop count `1`
- SEND path: `source_rank = 0` → `destination_rank = 1` (`destination_is_virtual_rank = True`); decode rank 2 receives no direct KV SEND (`placement_negative_control.csv`)
- Upstream automated checks: `106` passed, `0` failed (`validation_summary.json`)

## Slide 3 — Per-event KV transfer time (Cases A–D)

| Case | Bandwidth (GiB/s) | Link Latency (ns) | `mean_event_duration_ns` | Reported on Slide 3 | `max_abs_duration_error_ns` |
|---|---:|---:|---:|---:|---:|
| A | 128 | 500 | 61,535.0 | 61.535 μs | 0 |
| B | 16 | 500 | 488,781.0 | 488.781 μs | 0 |
| C | 128 | 20,000 | 81,035.0 | 81.035 μs | 0 |
| D | 16 | 20,000 | 508,281.0 | 508.281 μs | 0 |

All 128 events per run have identical `min_event_duration_ns == mean_event_duration_ns == max_event_duration_ns` and match the single-hop analytical backend formula (`Data Size / Bandwidth + Link Latency`, truncated to integer ns).

## Slide 4 — Transfer active time, overlap, and TTFT (Cases A, B, E, F; fixed latency 500 ns)

| Case | Bandwidth | `transfer_active_time_ns` | Reported Active Time | `overlap_ratio_pct` | Reported Overlap | `ttft_ms` | Reported TTFT |
|---|---:|---:|---:|---:|---:|---:|---:|
| A | 128 GiB/s | 7,876,480 | 7.88 ms | 100.0 | 100% | 398.025401 | 398.03 ms |
| B | 16 GiB/s | 62,563,968 | 62.56 ms | 100.0 | 100% | 398.025401 | 398.03 ms |
| E | 4 GiB/s | 250,063,872 | 250.06 ms | 100.0 | 100% | 398.025401 | 398.03 ms |
| F | 1 GiB/s | 1,000,063,872 | 1,000.06 ms | 39.663480 | 39.66% | 1,001.429149 | 1,001.43 ms |

- In Case F (`1 GiB/s`), `transfer_outside_compute_ns = 603,403,736` ns (`603.40 ms`) and `transfer_tail_ns = 139,169,006` ns (`139.17 ms`).
- Exact bandwidth threshold between `4 GiB/s` and `1 GiB/s` was not swept; no minimum required bandwidth claim is made.
- `P1` (`same_node`) and `P2` (`cross_node`) produce identical transfer ticks (`61,535 ns`) and TTFT (`398.025401 ms`), confirming this study validates analytical KV transfer cost modeling rather than physical cross-node routing.

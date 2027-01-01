# KV Transfer Source Audit

Commit: `df05036fbcd522b4853a2879a07e057fa252ebe6`  
ASTRA-Sim: `df1bdba4d4a09deb3f1dd6738d17a9ab86ae9ba6`  
Analytical backend: `5dc02322f04ac42fcfbb5304d5f7f2fa20d25e3e`

This audit follows the P/D KV path from cluster configuration through Chakra conversion and the congestion-unaware analytical backend. Trace presence is not treated as proof of overlap. Runtime conclusions in the later reports use simulator event timestamps.

## Execution path

1. `serving/__main__.py` loads the cluster config and calls `build_cluster_config()`.
2. `serving/core/config_builder.py` allocates ASTRA ranks, writes `network.yml` / `system.json`, and records `start_npu_ids` / `end_npu_ids`.
3. For each scheduled batch, `serving/core/scheduler.py` builds a `Batch` and, on a prefill instance, sets `pd_kv_send_tokens`.
4. `serving/core/trace_generator.py` writes a `PREFILL` text trace. On `qkv_proj`, `comm_size` is the per-layer KV byte count.
5. `serving/core/graph_generator.py` converts that trace with Chakra `LLMConverter.convert_prefill()`.
6. ASTRA-Sim executes the resulting `.et` graphs. The frontend waits for iteration completion, then `scheduler.add_done()` may hand the request to decode.

Default serving backend:

`astra-sim/build/astra_analytical/build/AnalyticalAstra/bin/AnalyticalAstra`

which is the congestion-unaware analytical binary.

## A. KV cache generation and transfer

### When KV is produced

A prefill chunk computes K and V in `qkv_proj`. The frontend does not wait for attention or the MLP before attaching the transfer size. In `trace_generator._emit_resolved_sequence()`:

```text
elif layer_name == 'qkv_proj' and ctx.pd_type == 'prefill':
    comm_size = _pd_kv_send_bytes(ctx, bctx)
```

`_pd_kv_send_bytes()` is:

```text
2 * kv_head * head_dim * pd_kv_send_tokens * kv_fp / tp_size
```

`pd_kv_send_tokens` counts newly computed tokens in this step and, on a request's first step, prefix-cache hits. For Llama-3.1-8B TP1 BF16 this is 4096 bytes per token per layer.

### When SEND starts

Chakra `convert_prefill()` emits a SEND after a compute node whose layer name contains the substring `v_proj`. Llama traces name the fused projection `qkv_proj_*`, which matches that substring. The SEND parent is that compute node:

```text
send_kv_node parent = qkv_proj COMP
```

No later compute node lists the SEND as a parent. Subsequent attention, `o_proj`, MLP, `lm_head`, and sampler nodes therefore do not wait for the KV SEND.

The matching RECV is written to a second graph on rank `npu_id + num_npus`. That RECV has no parents, so the virtual rank can issue every RECV as soon as its graph starts.

### Transfer granularity

| Question | Source answer |
|---|---|
| After which operation? | After that layer's `qkv_proj` compute |
| Per layer? | Yes. One SEND/RECV pair per layer per prefill chunk |
| Per prefill chunk? | Yes. Each scheduler iteration is one chunk; default `--max-num-batched-tokens=2048` splits 8192 tokens into 4 chunks |
| Other fragmentation? | Backend sends the whole Chakra `comm_size` as one chunk. No extra frontend fragmentation |
| Extra P/D message? | After the last layer, `convert_prefill()` also SENDs the last layer `output_memory_size` to the same virtual rank. That message is not KV |
| SEND concurrent with later GPU compute? | The Chakra graph allows it. Actual overlap must be measured from event timestamps |
| Must decode wait for every KV transfer? | Decode's own graph has no KV RECV. The prefill scheduler waits for the virtual rank, then `router.transfer_prefill_request()` admits the request on decode |

### Scheduler handoff versus SEND/RECV completion

On a prefill instance, `Scheduler.add_done()` does not complete a batch until both the start NPU and the virtual tail NPU have finished:

```text
last_npu = num_npus * 2 - 1
wait until start_npu and start_npu + last_npu are in batch.end
```

TTFT is stamped at that batch completion when the prompt is fully computed. The first output token is produced on the prefill instance. The request is then handed to decode if more tokens remain.

Decode admission (`Scheduler.add_decode`) claims KV blocks and does not charge a second transfer. The comment that the send goes "to the paired decode NPU" does not match the rank written by the converter.

Three structures must stay distinct:

- **Theoretical layer-wise transfer.** After each layer's KV is ready, send it while later layers compute.
- **Trace dependency structure.** SEND depends on `qkv_proj`. Later compute does not depend on SEND. Virtual-rank RECVs have no local parents. Prefill batch completion depends on the virtual rank.
- **Actual simulated execution.** Overlap, tails, and TTFT effects are properties of ASTRA-Sim timestamps, not of the presence of a SEND node.

## B. Rank mapping

Ranks are assigned in node order, then instance order. A prefill instance consumes `2 * num_npus` ranks: compute ranks, then virtual sender ranks. Virtual ranks are not physical GPUs.

For the same-node TP1 P/D layout used here:

| Role | Rank | Physical GPU |
|---|---:|---|
| Prefill compute | 0 | yes, instance 0 |
| Prefill virtual sender | 1 | no |
| Decode compute | 2 | yes, instance 1 |

Chakra writes:

```text
COMM_SEND_NODE_kv_proj_NONE_0_1 on rank 0
COMM_RECV_NODE_kv_proj_NONE_0_1 on rank 1
```

Decode rank 2 uses `convert_common()` / `DECODE` and has no KV RECV.

Network dimensions for independent P/D instances are `[1, 3]`. Address translation is outermost-dimension first, dim 0 innermost. Rank 0 is `[0, 0]`; rank 1 is `[0, 1]`. They differ first on dimension 1. FullyConnected hop count is 1. The SEND therefore uses dimension-1 bandwidth and latency.

The converter comment says the destination is "the paired npu in decode". The written destination is the prefill virtual rank. This limitation is recorded here and is not redesigned in this study.

Cross-node placement still allocates prefill ranks first. Decode on node 1 remains rank 2. The KV SEND remains 0 → 1.

## C. Analytical communication model

Congestion-unaware `BasicTopology::compute_communication_delay()`:

```text
serialization_delay = chunk_size / bandwidth_Bpns
link_delay = hops_count * latency
comms_delay = link_delay + serialization_delay
return static_cast<EventTime>(comms_delay)   # uint64 truncation toward zero
```

`bw_GBps_to_Bpns()` converts the YAML bandwidth as:

```text
bandwidth_Bpns = bandwidth * 2^30 / 1e9
```

The YAML comment says GB/s; the multiplier is `2^30`, so the configured unit is GiB/s. Latency is nanoseconds per hop. `EventTime` is `uint64_t` nanoseconds. ASTRA `CLOCK_PERIOD` is 1 ns.

| Item | Behavior |
|---|---|
| Bandwidth unit | GiB/s (`2^30` bytes) |
| Latency unit | ns per hop |
| Hop count | FullyConnected: always 1 |
| Message chunking | One analytical chunk equal to Chakra `comm_size` |
| Time resolution | 1 ns after truncating the floating delay |
| Rounding | `static_cast<uint64_t>` of hops*latency + size/BW |
| Send completion | Chunk arrival at `now + delay`. SEND callback can fire even if RECV is not yet posted |
| Recv completion | When both SEND and RECV are posted and the chunk has arrived. If the chunk already arrived, RECV completes immediately |
| Overlap of transfers | Congestion-unaware: each send schedules an independent arrival. Concurrent transfers do not share a bandwidth budget |
| Link contention | Not modeled in the default serving backend |
| Dimension selection | First differing multi-dimensional address coordinate |
| Rendezvous | CLI default false; serving does not enable it |

The task formula `Message Size / Bandwidth + Hop Count × Link Latency` matches the backend expression, with GiB/s conversion and uint64 truncation. That formula is a per-message analytical delay, not the end-to-end KV makespan and not a TTFT term.

Scalar `link_bw` / `link_latency` are copied onto every topology dimension. For this P/D layout the used dimension is 1, so a scalar change does reach the KV SEND. Generated `network.yml` still has to be checked on every run.

## Existing debug interface

ASTRA-Sim already records per-node issue and callback ticks when `system.json` contains `"trace-enabled": 1`:

```text
issue,sys->id={}, tick={}, node->id={}, node->name={}, node->type={}
callback,sys->id={}, tick={}, node->id={}, node->name={}, node->type={}
```

`tick` is `Sys::boostedTick()`, nanoseconds when `boost-mode` is 0. Logs go to `astra-sim/log/` because serving changes into the `astra-sim` directory. Default serving leaves `trace-enabled` unset, so these lines are not emitted.

This study enables that existing interface behind an explicit flag. It does not modify the pinned ASTRA-Sim or analytical-backend submodules.

## Implications for the experiment

- Bandwidth and latency can change KV SEND duration even if TTFT stays flat.
- TTFT includes prefill compute and the wait for the virtual rank. A transfer that finishes before later prefill compute can be hidden from TTFT.
- `Last KV Transfer End - Prefill Compute End` is a transfer tail, not automatically a critical-path proof.
- Same-node versus cross-node placement is not expected to change the KV SEND path while the destination remains the prefill virtual rank.
- Physical cross-node P/D routing is not what this implementation currently simulates.

# Interconnect Capability Audit

Commit: `f487ea2f11c01ccd422d248e01336ffd527fc88b`  
ASTRA-Sim: `df1bdba4d4a09deb3f1dd6738d17a9ab86ae9ba6`  
Analytical backend: `5dc02322f04ac42fcfbb5304d5f7f2fa20d25e3e`

This audit is based on source inspection and the runtime cases in `results/summaries/`. Equivalent bandwidth/latency is not native protocol support.

## Source architecture

LLMServingSim builds ASTRA-Sim inputs in `serving/core/config_builder.py`, emits Chakra traces from `serving/core/trace_generator.py`, converts them in `llm_converter.py`, and launches the analytical backend from `serving/__main__.py`.

Default serving binary:

`astra-sim/build/astra_analytical/build/AnalyticalAstra/bin/AnalyticalAstra`

That path is a symlink to `AstraSim_Analytical_Congestion_Unaware`. The CLI accepts `--network-backend analytical` or `ns3`. Congestion-aware is compiled but not selectable.

## Network configuration

| Parameter | Role |
|---|---|
| `num_nodes` | Physical node count; CPU memory and optional power/prefix pools are per node |
| `num_instances` | Instances inside one node |
| `num_npus` / `tp_size` / `pp_size` / `ep_size` / `dp_group` | Parallelism layout used to derive ASTRA ranks and topology dimensions |
| `link_bw` | Analytical link bandwidth in GiB/s (`2^30` bytes). Backend comment says GB/s but multiplies by `1 << 30` |
| `link_latency` | Per-hop latency in ns |
| `collective_links` | Optional per-operation BW/latency for AllReduce, AllGather, ReduceScatter |
| `--network-backend` | `analytical` (default) or `ns3` (WIP) |

Answers from code:

- Bandwidth is unidirectional analytical link BW, stored as GiB/s.
- Latency is per hop, not per collective.
- A scalar applies to every topology dimension; a list must match `npus_count`.
- Different GPU pairs cannot be given different parameters.
- There is no GPU adjacency matrix, NIC object, or switch object in the cluster config.
- There is no `rack_id`.
- Network dimensions come from TP/PP/DP layout, not from physical node count.

Key functions:

- `_resolve_parallelism()` `serving/core/config_builder.py:56`
- `_resolve_dp_groups()` `:137`
- `_compute_network_dims()` `:228`
- `_normalize_network_dim_values()` `:279`
- `_sync_system_collective_dims()` `:304`
- `_create_network_config()` `:749` always writes `FullyConnected` for every dimension

Observed generated topologies:

- Dual-node MoE TP2/DP2/EP4: `npus_count: [2, 2]`, ranks 0-1 on node 0 and 2-3 on node 1
- Dual-node independent TP1: `[1, 4]`
- Single-node P/D: `[1, 3]` because prefill allocates a virtual sender rank
- Single-node TP2: `[2]`

Physical node placement is recorded in `inst2node_mapping`, but `_compute_network_dims()` never reads `num_nodes`.

Address translation in ASTRA-Sim is outermost-dimension first, with dim 0 innermost. A send uses only the first differing dimension (`get_dim_to_transfer`).

## Rank mapping

Ranks are allocated in node order, then instance order. A prefill instance consumes `2 * num_npus` ranks: compute ranks followed by virtual sender ranks. Those virtual ranks are not physical GPUs.

P/D Chakra conversion writes SEND on the prefill compute rank and RECV on `npu_id + num_npus`. For the TP1 P/D configs used here, the observed edge is rank 0 -> rank 1. Rank 1 is the virtual sender colocated with the prefill instance. The decode graph on rank 2 contains no KV RECV. Scheduler handoff moves the request to decode after the prefill batch completes.

## Backends

| Backend | Source | Built | Serving CLI | Notes |
|---|---|---|---|---|
| Congestion-unaware analytical | yes | yes | yes | Default. Delay = hops * latency + chunk / bandwidth |
| Congestion-aware analytical | yes | yes | no | Standalone only in this study |
| ns-3 | yes | no | yes, WIP | Smoke test failed: binary missing. Integration hardcodes `logical_8nodes_1D.json` |

FullyConnected hops = 1. Ring hops = shortest path. Switch hops = 2.

## Communication operations

| Operation | Frontend trace | Backend executes | Status |
|---|---|---|---|
| AllReduce | TP after `o_proj`/`down_proj` and vocab endpoints | yes | Passed |
| AllGather / ReduceScatter | MoE DP+EP dispatch/combine | yes | Passed |
| AllToAll opcode | not emitted by serving traces | standalone yes | Backend only for serving |
| Send/Receive | P/D KV and pipeline paths | yes | Passed |
| P/D KV transfer | yes, to virtual sender rank | yes | Passed; not the same as prefix migration |
| Cross-node prefix sharing | per-node CPU pool, logical hit | no GPU-fabric event | Passed as logical/CPU sharing |
| CXL | memory expansion / cluster pool | memory backend | Not tested in this campaign |
| Cross-node TP | not expressible | n/a | Blocked |

P/D transfer is a SEND/RECV of newly computed KV to the prefill virtual sender rank. Prefix sharing is a cache lookup against a node-local CPU pool or a cluster CXL pool. Prefix traces in E04 contained no AllReduce/Send events.

## Energy model

`serving/core/power_model.py`:

- Link dynamic energy = bytes * 8 * `energy_per_bit` pJ
- Link idle = `idle_power * num_links * duration`
- NIC energy is idle only: `idle_power * num_nics * duration`
- No NIC dynamic energy, no switch power, no intra/inter split

Collective energy uses `total_ring_data()`. That is an analytical byte estimate, not a packet trace. Printed link/NIC energy is per node.

## Limitations

- No native PCIe, NVLink, NVSwitch, InfiniBand, Ethernet, RoCE, or RDMA protocol.
- Frontend topology is FullyConnected only.
- Physical node count does not by itself change the network graph.
- Cross-node TP is unsupported: an instance lives inside one node and `num_npus` must cover `tp_size`.
- Cross-node P/D placement does not create a cross-node KV SEND; the destination is the prefill virtual rank.
- Rack modeling is logical annotation only.
- Default serving backend is congestion-unaware.
- ns-3 is not runnable in this checkout.

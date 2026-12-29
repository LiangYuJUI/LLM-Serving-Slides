# Interconnect Experiment Results

All numbers below come from `results/summaries/`. Equivalent interconnect names are analytical BW/latency labels, not native protocol models.

## Baseline

| Case | Observed clocks (ns) | Baseline | Match |
|---|---:|---:|---|
| single | 1677097640 | 1677097640 | yes |
| dual_node_multi | 1679062212 | 1679062212 | yes |
| dual_prefix_cpu_pool | 1679062212 | 1679062212 | yes |
| dual_node_moe_dp_ep | 1475884259 | 1475884259 | yes |
| pd | 1662365757 | 1662365757 | yes |
| moe_dp_ep | 2034182393 | 2034182393 | yes |
| rtx4090_tp2 | failed | n/a | no TP2 profile in this checkout |

Official dual-node and P/D configs start, generate topology, complete all requests, and match recorded clocks.

## Experiment 01 — Intra-node TP2

Question: does intra-node BW/latency change Qwen3-32B TP2 serving?

Hardware: one node, two RTX PRO 6000 compute profiles, TP2. The links are analytical equivalents, not native NVLink.

Isolated 512/16, latency fixed at 500 ns:

| BW GiB/s | TTFT ms | TPOT ms | Clocks ns |
|---:|---:|---:|---:|
| 16 | 92.019 | 25.048 | 468735311 |
| 32 | 72.331 | 25.005 | 448404077 |
| 64 | 62.486 | 24.983 | 438236525 |
| 128 | 57.565 | 24.973 | 433154821 |
| 256 | 55.103 | 24.967 | 430611897 |
| 512 | 53.873 | 24.965 | 429342507 |

Raising BW from 16 to 512 GiB/s reduced TTFT by 41.5% and total clocks by 8.4%. TPOT barely moved. AllReduce logical bytes stayed 696145920. The change is timing, not traffic volume.

Latency sweep at 128 GiB/s:

| Latency ns | TTFT ms | TPOT ms | Clocks ns |
|---:|---:|---:|---:|
| 500 | 57.565 | 24.973 | 433154821 |
| 20000 | 62.615 | 30.023 | 513962821 |

Decode is more latency-sensitive than the isolated prefill TTFT: TPOT rose from 24.973 to 30.023 ms.

Representative profiles, all analytical equivalents:

- Measured PCIe-like 28.11 GiB/s / 6600 ns: TTFT 76.638 ms
- PCIe Gen5 x16 theoretical 58.6877 GiB/s / 500 ns: TTFT 63.378 ms
- NVLink-equivalent counterfactual: TTFT 53.394 ms
- NVSwitch-equivalent with synthetic +200 ns: TTFT 53.446 ms

Negative control: two independent TP1 instances produced identical clocks 785011246 at 16, 128, and 512 GiB/s, with zero AllReduce bytes. Network BW did not leak into a no-collective deployment.

Repeat of BW128 matched exactly.

Workload B, 16 requests: BW 16 vs 128 changed mean TTFT from 128.928 to 83.881 ms, request throughput from 15.55 to 16.54 req/s.

Why: TP AllReduce is on the critical path of every layer. Higher BW shortens serialization; higher latency is paid on every hop. Isolated decode has little compute to hide that hop cost.

## Experiment 02 — Dual-node TP2/DP2/EP4

Generated topology: `FullyConnected, FullyConnected`, `npus_count [2, 2]`, baseline `[128, 16]` GiB/s and `[500, 20000]` ns. Rank 0-1 are node 0; rank 2-3 are node 1.

Inter-node BW sweep, intra-node fixed at 128 GiB/s / 500 ns, inter-node latency 20000 ns:

| Inter BW | TTFT ms | TPOT ms | Clocks ns |
|---:|---:|---:|---:|
| 8 | 29.234 | 5.881 | 118445500 |
| 16 | 25.198 | 5.857 | 114055756 |
| 128 | 21.666 | 5.837 | 110213788 |

Inter-node latency sweep at 16 GiB/s:

| Inter latency ns | TTFT ms | TPOT ms | Clocks ns |
|---:|---:|---:|---:|
| 500 | 23.326 | 3.985 | 84103756 |
| 20000 | 25.198 | 5.857 | 114055756 |
| 50000 | 28.078 | 8.737 | 160135756 |

Intra-node isolation, inter-node fixed at 16 GiB/s / 20000 ns:

| Intra BW | TTFT ms | Clocks ns |
|---:|---:|---:|
| 16 | 40.066 | 129964214 |
| 128 | 25.198 | 114055756 |
| 256 | 24.136 | 112919660 |

Both dimensions affect the run. Trace logical bytes: AllReduce 108982272, AllGather 136566784, ReduceScatter 292552704. Serving traces use AllGather+ReduceScatter for EP, not an ALLTOALL opcode.

Equivalent profiles:

- PCIe+Ethernet-equivalent: clocks 113857948, TTFT 25.057 ms
- NVLink+IB-equivalent: clocks 81601604
- NVLink+RoCE-equivalent: clocks 86209604

These are counterfactual labels on analytical links. Intra-node and inter-node paths in the registry use the matching equivalent profile, with `simulated_protocol: none`.

## Experiment 03 — Placement

E03-A 1 node x 4 GPU and E03-B 2 nodes x 2 GPU, both `[128, 128]` GiB/s and `[500, 500]` ns, produced identical clocks 80261788, identical TTFT 19.794 ms, and identical generated `network.yml`. Physical node count alone did not change the result. CPU memory was 512 GiB on every node, and power modeling was off.

E03-D hierarchical 2-node links `[128, 16]` / `[500, 20000]` increased clocks to 114055756 and TTFT to 25.198 ms.

Cross-node TP attempt failed at config resolution: `num_npus (1) not divisible by tp_size (2)`. An instance cannot span nodes.

## Experiment 04 — KV transfer

Llama-3.1-8B P/D. Trace KV bytes matched `2 * 32 * 8 * 128 * 2 * tokens`:

| Input tokens | Trace KV bytes | Events | Same-node placement TTFT ms | Cross-node placement TTFT ms |
|---:|---:|---:|---:|---:|
| 512 | 67108864 | 32 | 24.879 | 24.899 |
| 2048 | 268435456 | 32 | 87.795 | 87.815 |
| 8192 | 1073741824 | 128 | 398.025 | 398.103 |
| 16384 | 2147483648 | 256 | 921.133 | 921.289 |

The ISL "cross-node" cases used 16 GiB/s and 20000 ns; same-node used 128 GiB/s and 500 ns. TTFT deltas equal one extra 19500 ns hop per prefill chunk: 19.5 us at 512/2048, 78 us at 8192, 156 us at 16384.

Same-parameter placement, 64 GiB/s / 5000 ns: same-node and cross-node both TTFT 398.043 ms.

Chakra evidence: prefill `llm.0.et` sends KV from rank 0 to rank 1; `llm.1.et` receives it. Rank 1 is the virtual sender colocated with prefill. Decode `llm.2.et` has no KV RECV. Generated topology is `[1, 3]`, so rank 0 and rank 1 differ on dimension 1. Placing decode on node 1 does not move that SEND onto an inter-node path.

BW sweep 16-128 GiB/s at 500 ns left TTFT unchanged at 398.025 ms. Per-layer KV sends are 8 MiB for a 2048-token chunk and overlap later prefill compute. Latency remains visible; bandwidth is hidden in this workload.

Prefix dual-node CPU sharing: 8 requests, NPU hit 40%, CPU hit 20%, mean TTFT 23.194 ms versus 29.203 ms without prefix. Prefix traces had no collective or send events. Sharing is a per-node CPU pool plus local NPU cache, not a cross-node KV fabric transfer.

## Experiment 05 — Topology

LLMServingSim always emits FullyConnected. Ring collective algorithm is not Ring topology.

Standalone 4-NPU, 50 GiB/s, 500 ns, 1 MiB AllReduce, congestion-unaware:

- FullyConnected: 33829 cycles
- Ring: 33829 cycles
- Switch: 36829 cycles

Standalone P2P confirmed the delay formula. Switch P2P always took 2 hops.

Congestion-aware Switch 1 MiB P2P took 40062 cycles versus 20531 unaware. Concurrent 64 MiB Switch flows completed in one-flow time on both backends; sequential flows took 2x. Aware changes absolute time, but this two-flow case did not add extra contention delay beyond one flow.

ns-3 smoke test failed: `ns3.42-AstraSimNetwork-default` is missing.

## Experiment 06 — Rack

No `rack_id` exists. `rack_modeling: logical_annotation_only`.

Standalone 3-D candidate `npus_count [2,2,2]`, BW `[128,32,8]`, latency `[500,5000,20000]`:

- P2P rank 0->1: 8129 cycles, matches dim-0 formula
- P2P rank 0->2: 35517 cycles, matches dim-1 formula
- P2P rank 0->4: 142070 cycles, matches dim-2 formula
- P2P rank 0->7: 8129 cycles, equal to dim 0

A transfer that differs in every dimension uses only the first differing dimension. Three dimensions are not a rack fabric.

## Experiment 07 — Energy

Synthetic coefficients. TP2 duration 0.433 s:

- Default link energy 2.19 J, NIC 8.66 J
- `energy_per_bit` 4 -> 16 raised link energy to 2.26 J; NIC unchanged
- Higher idle powers: link 8.69 J, NIC 17.33 J

Idle terms dominate. Dual-node MoE, summed across both nodes: link 1.15 J, NIC 4.56 J. Raising `energy_per_bit` to 16 raised link energy to 1.20 J. The model still cannot split NVLink-equivalent and NIC-equivalent energy.

## Unexpected results

- P/D bandwidth sweep did not move TTFT.
- Placement-only 1-node vs 2-node was bit-identical.
- Cross-node P/D placement did not change the KV SEND destination.
- 3-D rank 0->7 used the intra-dimension delay.
- Exposed-communication sums can exceed simulation duration; they are reported as sums, not percentages.

## Digital-twin implications

A future hardware profile needs interconnect identity, protocol, topology, provenance, and fidelity, not only a bandwidth number.

| Decision | Currently usable | Missing |
|---|---|---|
| Multi-model deployment | instance placement inside nodes | interconnect-aware placement cost |
| GPU / TP placement | TP group must stay inside one instance/node | cross-node TP, arbitrary adjacency |
| EP placement | DP/EP across nodes with per-dimension BW/latency | native NIC/IB/RoCE, congestion in serving |
| KV placement / P/D | analytical SEND to virtual rank | true decode-rank or cross-node KV path |
| Prefix sharing | per-node CPU pool or cluster CXL | fabric transfer of remote prefix |
| Interconnect-aware scheduling | BW/latency sensitivity is measurable | congestion, routing, rack hierarchy |
| Communication energy | aggregated link + NIC idle | per-link, NIC dynamic, switch energy |
| Carbon-aware provisioning | existing GPU/energy models remain separate | calibrated interconnect energy by hardware type |

Fields already supported: per-dimension `link_bw`/`link_latency`, optional `collective_links`, topology dimensions inferred from parallelism. Fields that remain future recommendations: `physical_interconnect`, `transport_protocol`, `directionality`, `shared_bandwidth_group`, `congestion_model`, per-edge `energy_per_bit`, `parameter_provenance`, `modeling_fidelity`.

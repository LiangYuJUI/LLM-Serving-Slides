# Weekly Report 2027-01-05

LLMServingSim intra-rack and inter-node interconnect capability validation.

## Slide 01 — Research Motivation

A serving digital twin needs to know how GPUs exchange activations, expert tokens, and KV cache. The question is not whether a fast number can be typed into a config, but which hardware and protocols are actually modeled.

## Slide 02 — LLMServingSim Network Architecture

`python -m serving` -> trace generator -> Chakra graph -> ASTRA-Sim analytical backend.

Default backend: congestion-unaware FullyConnected analytical links.  
`link_bw` is GiB/s. `link_latency` is ns per hop.  
Delay = hops * latency + bytes / bandwidth.

## Slide 03 — Supported Interconnect Hardware and Protocols

| Intended hardware | Native support | What we can do |
|---|---|---|
| PCIe | no | equivalent BW/latency |
| NVLink | no | equivalent BW/latency, counterfactual on RTX PRO 6000 |
| NVSwitch | no | equivalent only; Switch topology is backend-standalone |
| InfiniBand / RDMA | no | equivalent BW/latency, `simulated_protocol: none` |
| Ethernet / RoCE | no | equivalent BW/latency, `simulated_protocol: none` |

## Slide 04 — Intra-Node Communication

Qwen3-32B TP2, isolated 512/16, 500 ns.

- 16 GiB/s: TTFT 92.019 ms, clocks 468.7 ms
- 128 GiB/s: TTFT 57.565 ms, clocks 433.2 ms
- 512 GiB/s: TTFT 53.873 ms, clocks 429.3 ms
- Latency 500 -> 20000 ns: TPOT 24.973 -> 30.023 ms
- Two TP1 instances: clocks unchanged across 16/128/512 GiB/s

Intra-node AllReduce is real in the simulator and sensitive to analytical BW/latency.

## Slide 05 — Inter-Node Communication

Qwen3-30B-A3B, TP2/DP2/EP4, topology `[2, 2]`.

- Inter-node BW 8 -> 128 GiB/s: TTFT 29.234 -> 21.666 ms
- Inter-node latency 500 -> 50000 ns: TPOT 3.985 -> 8.737 ms
- Intra-node BW still matters while inter-node is slow

EP traffic is AllGather + ReduceScatter, 136.6 MB + 292.6 MB logical bytes on the isolated run.

## Slide 06 — Physical Placement Sensitivity

1 node x 4 GPU versus 2 nodes x 2 GPU, identical `[128,128]` / `[500,500]`: clocks both 80261788 ns.

Hierarchical 2-node links: clocks 114055756 ns.

Physical node count alone does not change the network. Cross-node TP is not configurable.

## Slide 07 — Cross-Node KV Cache Transfer

P/D KV bytes matched the Llama GQA formula. 8192-token transfer: 1 GiB, 128 events.

Observed Chakra path: rank 0 -> virtual rank 1, colocated with prefill. Decode rank 2 does not receive the KV SEND.

Same-parameter same-node vs cross-node placement: identical TTFT 398.043 ms.

Bandwidth 16-128 GiB/s did not change TTFT because per-layer sends overlapped compute.

Prefix CPU sharing reduced TTFT, with no network send events. It is not KV migration.

## Slide 08 — Topology and Rack Support

Frontend: FullyConnected only.  
Standalone: Ring and Switch run; Switch AllReduce 36829 vs FullyConnected 33829 cycles.  
No rack hierarchy. A 3-D standalone network is not multi-rack serving. Rank 0->7 used only dim 0.

## Slide 09 — Limitations and Digital Twin Implications

Validated: single-node TP, multi-node DP/EP, per-dimension BW/latency, P/D SEND/RECV to the virtual sender rank, analytical energy aggregates.

Missing: native protocols, NICs/switches, congestion in serving, cross-node TP, rack routing, true cross-node P/D KV SEND, per-link energy.

Future hardware profiles need interconnect identity, protocol, topology, provenance, and fidelity, not only a bandwidth number.

## Acceptance snapshot

| Criterion | Status |
|---|---|
| Commit and submodule SHAs recorded | PASS |
| Network backend audit | PASS |
| Network dimension mapping | PASS |
| Multi-node baseline reproduction | PASS |
| Intra-node BW/latency sweep | PASS |
| Inter-node BW/latency sweep | PASS |
| Physical placement test | PASS |
| Cross-node TP legality | PASS, unsupported |
| Same-node KV transfer | PASS |
| Cross-node KV transfer | PARTIAL: placement runs, but SEND stays on the prefill virtual rank |
| Cross-node prefix sharing | PASS, logical/CPU only |
| Extra topology support | PARTIAL, standalone only |
| Rack-level modeling | PASS, logical annotation only |
| Network energy model | PASS |
| Paths labeled with hardware/protocol/fidelity | PASS |
| Summary CSVs, figures, reports | PASS |
| No fabricated data, no GPU use, no submodule update, no push | PASS |

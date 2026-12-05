# Research Motivation Evidence Register

Checked on December 4, 2026 for the three-page December 8 overview. Slide text states motivations and names related systems. It does not claim measured savings, model accuracy, or novelty. Version records below come from the arXiv API on that date. Boundaries for CrossPool, MuxServe, HeteroPanacea, How Far, JointServe, WarmServe, FlexGen, and OpenDT come from the abstract and selected HTML passages read the same day. They are not a finished section-by-section audit. Kareto, Carbon–SLO, GreenCache, EcoServe, and LLMServingSim notes also rely on the December 2 evidence register; that register was not edited.

No project experiment, figure number, or quantitative result is reported here.

## Primary sources

| Short name | Work and known version | Link | Role on the slides |
|---|---|---|---|
| CrossPool | CrossPool: Efficient Multi-LLM Serving for Cold MoE Models through KV-Cache and Weight Disaggregation. arXiv:2606.24506v2, posted 2026-06-23, updated 2026-06-26 | https://arxiv.org/abs/2606.24506v2 | M1, M3 |
| MuxServe | MuxServe: Flexible Spatial-Temporal Multiplexing for Multiple LLM Serving. arXiv:2404.02015v2, updated 2024-06-13. ICML 2024, PMLR 235 | https://arxiv.org/abs/2404.02015v2 | M1, M4 |
| Kareto | Adaptive Multi-Objective Tiered Storage Configuration for KV Cache in LLM Service. arXiv:2603.08739v1, posted 2026-02-25. Project name: Kareto | https://arxiv.org/abs/2603.08739v1 | M1, M4 |
| HeteroPanacea | When Does Disaggregation Pay? Simulating Prefill–Decode–Attention–FFN Specialization for Agentic LLM Inference. The simulator is named HeteroPanacea. arXiv:2608.03741v1, posted 2026-08-04 | https://arxiv.org/abs/2608.03741v1 | M2 |
| How Far | How Far Can Disaggregation Go? A Design-Space Exploration of Attention-FFN Disaggregation for Efficient MoE LLM Serving. arXiv:2605.28302v1, posted 2026-05-27 | https://arxiv.org/abs/2605.28302v1 | M2 |
| Carbon–SLO | Dissecting the Carbon-SLO Tension in Geo-Distributed LLM Serving. arXiv:2610.14571v1, posted 2026-10-10 | https://arxiv.org/abs/2610.14571v1 | M2, M5 |
| JointServe | JointServe: Serving Multi-Model Agents on Memory-Constrained GPUs. arXiv:2610.19822v1, posted 2026-10-14 | https://arxiv.org/abs/2610.19822v1 | M3 |
| WarmServe | WarmServe: Enabling One-for-Many GPU Prewarming for Multi-LLM Serving. arXiv:2512.09472v2, updated 2026-05-21. The arXiv comment says it was accepted at ICML 2026 | https://arxiv.org/abs/2512.09472v2 | M3 |
| FlexGen | FlexGen: High-Throughput Generative Inference of Large Language Models with a Single GPU. arXiv:2303.06865v2, updated 2023-06-12. ICML 2023 | https://arxiv.org/abs/2303.06865v2 | M3 |
| GreenCache | Cache Your Prompt When It's Green: Carbon-Aware Caching for Large Language Model Serving. arXiv:2505.23970v3, updated 2026-04-11 | https://arxiv.org/abs/2505.23970v3 | M4, M5 |
| EcoServe | EcoServe: Designing Carbon-Aware AI Inference Systems. arXiv:2502.05043v2, updated 2025-03-15 | https://arxiv.org/abs/2502.05043v2 | M5 |
| OpenDT | OpenDT: Exploring Datacenter Performance and Sustainability with a Self-Calibrating Digital Twin — Technical Report. arXiv:2604.11445v2, updated 2026-06-12. Companion technical report for ICPE 2026 | https://arxiv.org/abs/2604.11445v2 | M6 |
| LLMServingSim 2.0 | LLMServingSim 2.0: A Unified Simulator for Heterogeneous and Disaggregated LLM Serving Infrastructure. arXiv:2602.23036v2, updated 2026-03-23. Code: https://github.com/casys-kaist/LLMServingSim | https://arxiv.org/abs/2602.23036v2 | M6 |

## What each motivation can take from the literature

### M1 — Diverse and dynamic demand

CrossPool colocates multiple cold MoE models and treats request demand as time-varying: weights are stable, while KV cache follows active requests. MuxServe serves multiple LLMs whose popularity and arrival rates differ, and it multiplexes memory and prefill/decode computation. Kareto, in the December 2 review, compares distinct traces rather than one concurrent mix of models. Those traces differ in reuse concentration, request density, and the usefulness of DRAM and SSD capacity.

The slide therefore uses CrossPool and MuxServe as concurrent multi-model evidence and Kareto as evidence that workload shape changes resource demand. It does not say that Kareto mixes models and workloads in one serving run.

### M2 — Fine-grained performance and energy modeling

HeteroPanacea decomposes inference into prefill attention, prefill FFN, decode attention, and decode FFN, and combines a roofline latency estimate with a power estimate anchored to device specifications. How Far treats attention as more memory- and KV-bound and expert FFNs as more compute-bound, and it compares aggregated serving, prefill/decode disaggregation, and attention/FFN disaggregation. Carbon–SLO, as recorded in the December 2 register, calibrates prefill and decode latency, power, and energy.

These sources support the narrower claim on the slide: the four operation classes do not have the same resource demand, so finer performance and energy models are worth evaluating. They do not show that a four-class model is already more accurate for this rack. HeteroPanacea's retrieved roofline description omits queuing, kernel-launch, and occupancy effects, and its component checks are not end-to-end serving validation. How Far studies when physical disaggregation pays off for MoE throughput and latency; that design space does not make physical disaggregation part of this project. Carbon–SLO's phase model also does not by itself validate attention-versus-FFN energy.

### M3 — Weights and KV cache compete

JointServe treats weight shards and KV blocks as residency objects under one memory budget and can change the weight/KV carve-out as agent demand changes. CrossPool separates FFN weights and KV cache because static weights and dynamic KV interfere in one GPU memory pool. WarmServe stores prewarmed weights in unused KV space and evicts those weights when KV demand grows. FlexGen places weights and the attention cache across GPU, CPU, and disk when GPU memory is limited.

Joint management is therefore existing work. The open question is how to allocate logical weight and KV quotas on a single rack with homogeneous GPUs and fixed DRAM/SSD capacities. The slide motivates that question and does not call the joint problem new.

### M4 — Workload-aware dynamic allocation

Kareto searches tiered capacity and group TTL from workload traces, with performance and economic-cost objectives in the reviewed paper. GreenCache reconfigures carbon-aware KV cache plans as load changes and keeps SLO constraints. MuxServe places and schedules colocated LLMs according to popularity and prefill/decode load.

None of those results answers whether periodic per-node weight and KV quotas improve efficiency for this rack. The slide asks that question.

### M5 — Movement, energy, carbon, and SLOs

GreenCache studies the carbon tradeoff of KV reuse against storage, under latency constraints. EcoServe accounts for operational and embodied carbon and allocates resources periodically; its embodied savings include hardware provisioning and rightsizing, which are different from a logical quota on hardware that stays installed. Carbon–SLO connects phase energy, operational carbon, and SLO constraints in geo-distributed routing.

The relevant hypothesis is that data movement, caching, and recomputation should be compared under energy, carbon, and SLO constraints. Changing a logical quota on fixed hardware does not directly avoid the manufacturing carbon of that hardware. A provisioning scenario would require devices actually powered down, removed, or not purchased.

### M6 — State feedback, calibration, and what-if decisions

OpenDT is a datacenter digital twin built around telemetry, discrete-event simulation, self-calibration, and human-approved what-if analysis for performance, energy, and carbon. The passages reviewed describe OpenDC and supercomputing traces. They do not describe LLM request serving, and automated steering is left as later work. LLMServingSim 2.0 is a candidate serving simulator for heterogeneous and disaggregated infrastructure. It has not been selected, and a storage idle-power field does not establish SSD KV restore or contention support.

The slide evaluates whether state feedback, calibration, and what-if simulation can improve allocation decisions. It does not say that a digital twin is already better than a simulator.

## Literature observations and project hypotheses

| Slide claim | Supported observation | Hypothesis still open |
|---|---|---|
| M1 | Concurrent multi-model systems and separate workload traces both show that demand is not uniform | The demand mix on this single rack is not yet characterized |
| M2 | Prefill/decode and attention/FFN place different pressure on compute, memory, and bandwidth | A four-class energy model may or may not improve predictions or decisions here |
| M3 | Weights and KV cache already compete for memory in several systems | Logical joint quotas may or may not be a better rack policy |
| M4 | Prior systems adapt placement, cache size, or multiplexing to the workload | Periodic per-node weight and KV quotas may or may not raise efficiency |
| M5 | Caching, movement, recomputation, energy, carbon, and SLOs can trade off | The efficient point for this fixed hardware is unmeasured; logical quotas are not manufacturing-carbon savings |
| M6 | Datacenter twins use state, calibration, and what-if analysis; serving simulators also exist | Those mechanisms may or may not improve these allocation decisions |

## Checks still open

- Section-level reread of the newly retrieved papers against homogeneous GPUs, fixed DRAM/SSD, and periodic logical quotas.
- Confirmation from the Kareto PDF that no experiment colocates multiple models. The current boundary follows the December 2 trace-by-trace review and the project brief.
- A pinned LLMServingSim commit, with an explicit test of multi-model weight residency, KV capacity, and SSD timing.
- A full-text check that OpenDT does not already include an LLM-serving model outside the sections read here.
- Choice of traces, GPU count, DRAM/SSD sizes, carbon-intensity series, PUE, and SLO definitions.
- Calibration data, overlap accounting, and whether finer energy models change configuration rankings by more than measurement error.
- Reconfiguration interval, migration traffic, and how a logical quota is enforced.
- An embodied-carbon rule that keeps fixed-hardware operation separate from physical provisioning.

## Status labels

- **Retrieved from primary source:** arXiv version, title, and the qualitative support summarized above.
- **Carried from the December 2 register:** Kareto trace separation and performance/economic-cost scope; Carbon–SLO phase energy; GreenCache carbon-aware KV reconfiguration; EcoServe as a carbon-accounting reference; LLMServingSim not yet selected.
- **Hypothesis to validate:** every "whether" or "evaluate" statement on pages 2 and 3.
- **Needs further verification:** the open checks in the previous section.

## Slides 4–6 — workload benchmark selection

Added December 6, 2026. These pages select workloads for M1. They do not report power, energy, bandwidth, latency, or SLO results from this project. Future runs may measure system power and energy, GPU/CPU/DRAM/SSD use, KV capacity and bandwidth, and latency and per-model SLO attainment. GPU type, model choice, cache capacity, and SLO thresholds remain unselected.

### Slide 4 — characterization

Application labels are not treated as a sufficient description of resource or energy demand. The four cards are the characterization axes for later measurement, not a claim that those energy relationships have already been measured here.

| Reference | What it contributes | Boundary |
|---|---|---|
| [CrossPool v2](https://arxiv.org/abs/2606.24506v2) | Concurrent models differ in weight size and active KV demand | Cold MoE colocation; not this rack's measured energy |
| [MuxServe v2](https://arxiv.org/abs/2404.02015v2) | Concurrent LLMs differ in popularity, arrival rate, and prefill/decode load | Throughput and SLO multiplexing, not an energy trace for this project |
| [DynamoLLM](https://arxiv.org/abs/2408.00741) | Production conversation and coding traffic vary in time, context length, and generated length; the paper studies cluster performance and energy | HPCA 2025. Its cluster results are not results of this rack |

### Slide 5 — controlled and application workloads

The controlled lengths are **proposed initial profiling settings**:

| Workload | Input tokens | Output tokens |
|---|---:|---:|
| Short Request | 256 | 128 |
| Prefill-heavy | 8,192 | 128 |
| Decode-heavy | 256 | 2,048 |
| Long-context Generation | 8,192 | 2,048 |

DynamoLLM is the reference for separating request shape and load when characterizing inference. It is not the source of these four combinations. The [vLLM benchmark CLI](https://docs.vllm.ai/en/latest/benchmarking/cli/) is a candidate way to replay fixed input and output lengths. Arrival rate and prefix reuse are additional controlled variables, not columns in the table.

[ML.ENERGY](https://arxiv.org/abs/2505.06371), with the [benchmark repository](https://github.com/ml-energy/benchmark), is the reference for application-level energy comparison. The datasets named on the slide are:

- [ShareGPT](https://huggingface.co/datasets/anon8231489123/ShareGPT_Vicuna_unfiltered) for conversational prompts
- [HumanEval+](https://github.com/evalplus/evalplus) for code generation
- [GPQA](https://huggingface.co/datasets/Idavidrein/gpqa) for reasoning prompts. Access can require authentication and acceptance of the dataset terms. The slide says "potentially long generation" because output length depends on the model and decoding setup
- [GovReport](https://huggingface.co/datasets/ccdv/govreport-summarization) is an additional long-input summarization set chosen for this project. It is not claimed to be part of the original ML.ENERGY suite

No coding or reasoning workload is described as always long-output.

### Slide 6 — production traces

| Source | Checked location | What the slide uses | What it does not provide |
|---|---|---|---|
| Azure LLM Inference Dataset 2024 | [Dataset note](https://github.com/Azure/AzurePublicDataset/blob/master/AzureLLMInferenceDataset2024.md), read December 6, 2026 | Code and conversation traces with `TIMESTAMP`, `ContextTokens`, and `GeneratedTokens`. The note identifies the trace as the data in DynamoLLM, HPCA 2025 | Original prompts or prefix hashes. Azure states that prompts are unavailable and that replay uses the recorded token counts |
| ServeGen | [NSDI 2026 presentation](https://www.usenix.org/conference/nsdi26/presentation/xiang-servegen); [repository](https://github.com/alibaba/ServeGen) | Production-informed generation of model-dependent, bursty, and reasoning workloads | A claim that its outputs are the original per-request production logs. This pass did not re-audit the paper section by section |
| Mooncake FAST 2025 | [FAST25-release README](https://github.com/kvcache-ai/Mooncake/tree/main/FAST25-release), read December 6, 2026. The same counts appear in the paper's workload table | Conversation: 12,031 requests, average input 12,035, average output 343. Tool and agent: 23,608 requests, average input 8,596, average output 182. Both use timestamps. Records include remapped prefix block hashes | Raw prompts. Replay on an engine requires reconstructed prompts or equivalent token sequences. The synthetic Mooncake trace is not on the slide |

[LMCache benchmarking](https://docs.lmcache.ai/getting_started/benchmarking.html) is recorded as a possible later tool for cache replay. It was not used, and no LMCache result is shown.

These traces do not measure this system's power, energy, or SLO attainment. The Mooncake numbers are published trace statistics, not measurements from our hardware. No dataset was downloaded for this update.

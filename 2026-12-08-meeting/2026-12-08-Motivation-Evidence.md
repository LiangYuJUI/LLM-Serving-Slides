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

## Slides 7–20 — initial experimental design

Added December 6, 2026. These pages specify the first experiments that follow workload selection. Slides 9–10 additionally present published DynamoLLM evidence. They do not report a completed benchmark from our project. No GPU job was run, and no workload was downloaded, for this slide update.

### Hypothetical results

Every numerical power, energy, throughput, KV-cache, and SLO value on slides 11, 14, 16, 17, and 19 is an example drawn for the figure. Slide 11 is labeled “Illustrative Example — Not Measured Data”; the other four use “Illustrative Results — Not Measured Data.” The deck does not say that a result was achieved or that a resource configuration has been validated.

The following are proposed initial settings, not confirmed hardware capabilities:

- The four input/output lengths on slide 12: 256/128, 8,192/128, 256/2,048, and 8,192/2,048.
- The request-rate sweep 0.5, 1, 2, 4, and 8 req/s. The range is to be calibrated to the actual serving capacity. Slides 16 and 17 place these five tested rates at equal spacing so the labels stay readable; the axis is labeled as tested rates.
- The 99% joint TTFT and TPOT target.
- DRAM / SSD quotas C0–C6. C0 is a GPU-only cache baseline and does not disable HBM KV caching. A smaller logical quota does not power a device off.
- The 72-run matrix: 2 models × 4 controlled workloads × 3 request rates × 3 repeats, on one fixed reference configuration. Application workloads and the E4 cache sweep are outside those 72 runs.

Chart checks recorded with the deck:

- Slide 14 Model A is a standalone hypothetical series: 90, 175, 125, 160 J/request and 4, 20, 12, 28 GB peak KV cache. It has no equality constraint with E1.
- Slide 16 energy per completed request equals slide 16 average power divided by slide 17 completed throughput, within rounding. Reasoning at 8 req/s is 450 / 3.5 = 128.6 J.
- Slide 17’s highest tested SLO-feasible rates are the highest plotted points still at or above 99%: Chat 8, Coding 4, Reasoning 2.
- Slide 19 greens are the minimum numeric cell in each row: Chat C3 = 65, Document QA C4 = 105, Mooncake Conversation C5 = 125, Mooncake Tool & Agent C6 = 175. In the illustration every numeric cell is treated as SLO-feasible. An interior optimum is not guaranteed.
- \(2 \times 4 \times 3 \times 3 = 72\).

### Energy accounting

System energy is the integral of system power over the measurement window:

\[
E_{\mathrm{system}}=\int_{t_0}^{t_1}P_{\mathrm{system}}(t)\,dt
\]

\[
E_{\mathrm{request}}=\frac{E_{\mathrm{system}}}{N_{\mathrm{completed}}}
\]

\[
E_{\mathrm{good\ request}}=\frac{E_{\mathrm{system}}}{N_{\mathrm{SLO\text{-}qualified}}}
\]

\[
\mathrm{Goodput}=\frac{N_{\mathrm{SLO\text{-}qualified}}}{\Delta t}
\]

When average power and completed throughput cover the same window, \(E_{\mathrm{request}}=P_{\mathrm{avg}}/T_{\mathrm{completed}}\). System energy is not the sum of per-request latencies multiplied by average GPU power, because continuous batching shares execution time and energy. The formal protocol should account for warmup, steady state, idle intervals, queue drainage, rejected requests, unfinished requests, and cache-reconfiguration overhead. Comparisons should use the same offered trace and the same measurement window.

GPU-board energy generally includes HBM, so HBM should not be added again. Component measurements from NVML, Zeus, or RAPL are attribution where the hardware supports them. SSD energy may need an external meter or a calibrated model. Logical cache quota, physical device capacity, and device power state are different.

Operational carbon is derived from IT energy, PUE, and carbon intensity. Embodied carbon needs a hardware inventory, a lifetime, and an allocation rule. Reducing a logical cache quota does not by itself reduce physical embodied carbon.

### Methodology references

These references are not printed in the slide footers.

| Reference | Link | Use on these slides |
|---|---|---|
| DynamoLLM | https://arxiv.org/html/2408.00741 | Controlled workload characterization, request-rate sensitivity, configuration profiling, and SLO-constrained energy optimization |
| ML.ENERGY Benchmark | https://arxiv.org/html/2505.06371 and https://github.com/ml-energy/benchmark | Application-level inference energy, saturated request supply, batch-size sweep, and steady-state energy accounting |
| Zeus | https://github.com/ml-energy/zeus | GPU energy measurement |
| Kareto | https://arxiv.org/abs/2603.08739v1 | DRAM / SSD tiered storage search. Its objective includes economic cost, which is not the same as measured energy |
| GreenCache | https://arxiv.org/abs/2505.23970v3 | KV-cache sizing, recomputation, operational carbon, and allocated embodied carbon |
| Mooncake FAST25-release | https://github.com/kvcache-ai/Mooncake/tree/main/FAST25-release | Production-derived cache-aware traces named on slide 18 |
| LMCache benchmarking | https://docs.lmcache.ai/getting_started/benchmarking.html | Controlled prefix reuse and tiered KV-cache experiments |

Input length is not treated as a prefill-only effect. It also changes attention and KV-cache access during decode. A difference between Model A and Model B does not isolate one architectural factor when the models differ in several ways. Concurrent multi-model serving and dynamic allocation are marked as later work.

## Slides 9–12 — DynamoLLM evidence and proposed E1 extension

Primary reference: Jovan Stojkovic, Chaojie Zhang, Íñigo Goiri, Josep Torrellas, and Esha Choukse. **DynamoLLM: Designing LLM Inference Clusters for Performance and Energy Efficiency.** IEEE HPCA 2025. [Published PDF](https://iacoma.cs.uiuc.edu/iacoma-papers/hpca25_2.pdf); [arXiv record](https://arxiv.org/abs/2408.00741). The published version governs section/table numbers and settings. Verified December 6, 2026.

| Published location | PDF page | Relevance |
|---|---:|---|
| Section III-A / Table I | 3 (index 2) | Request-length-dependent GPU energy and feasible configurations |
| Section III-A / Table II | 3 | Input-token load sensitivity; methodological link to E3 |
| Section III-A / Table III | 3 | Model heterogeneity; methodological link to E2 |
| Table IV | 3 | Request categories and TTFT/TBT thresholds |
| Section III-C / Figure 3 | 5 (index 4) | Power proportionality and explicit GPU-only energy boundary |

Section III-A starts on PDF page 2 and continues on page 3. Table I uses Llama2-70B, DGX H100, vLLM, medium input-token load of 2,000 tokens/s, TP2/4/8, and frequencies 0.8/1.2/1.6/2.0 GHz. Runs last 30 seconds, repeated five times, with averages reported. These are published GPU Wh, not our hypothetical system joules. Fixed input-token load does not imply equal requests/s or equal completed request counts across length categories. Interpret configuration preferences within a workload, not cross-row absolute energy as equal work.

### Visual table verification and asset

Rendered the published PDF page 3 at 2× and visually checked all requested values against the TP/frequency headers and empty gray cells. Text extraction alone was not used to infer alignment. Stored a vector-only crop of the full Table I grid in `figures/dynamollm-table-i-energy-request-length.pdf`; crop rectangle is (100, 46, 512, 167) PDF points. It retains all nine request categories, all twelve configurations, headers and infeasible cells. The paper caption is replaced by slide setup and interpretation text, not included as footer text.

| Input–Output | TP2 1.2 GHz | TP4 1.2 GHz | TP8 1.2 GHz | TP8 1.6 GHz |
|---|---:|---:|---:|---:|
| Short–Short | 0.77 | 0.79 | 1.19 | 1.29 |
| Short–Long | — | 4.17 | 5.62 | 5.59 |
| Long–Short | — | 1.51 | 2.53 | 2.83 |
| Long–Long | — | — | 12.99 | 11.89 |

Units are Wh; dashes mean SLO-infeasible. Long–Long TP8 at 2.0 GHz is 13.21 Wh. Full-table minima are Short–Short TP2/1.2 GHz at 0.77 Wh and Long–Long TP8/1.6 GHz at 11.89 Wh. The authors attribute the non-optimal energy of the lowest-power feasible Long–Long setting to longer execution time.

Table IV thresholds as printed: Short input <256 and output <100; Medium input <1024 and output <350; Long input ≤8192 and output ≥350. Categories are ordered buckets, not overlapping sampling ranges. TTFT SLOs are respectively 250, 400, 2000 ms; TBT is 100 ms throughout. Thresholds derive from Conversation-trace percentiles. Our W1–W4 are proposed fixed token counts, not these buckets; no direct equality of SLO thresholds is implied.

### Two extensions relative to DynamoLLM

1. Energy measurement: GPU-only → whole-server energy, with component attribution where possible. Section III-C explicitly excludes non-GPU server components. GPU-side KV computation and HBM operations are already inside GPU energy, not ignored by DynamoLLM.
2. Resource configuration: GPU frequency / TP / instance count → GPU placement and logical DRAM/SSD KV-cache quotas. E1 holds resources fixed; E4 later sweeps quotas.

This comparison is specific to DynamoLLM. It does not establish a literature-wide gap. GreenCache and Kareto already address relevant memory/storage configurations and carbon/cost trade-offs, as documented above.

### Slide 11 illustrative provenance

All numbers were manually constructed for explanation, not measured or predicted hardware behavior. Both hypothetical configurations complete the same workload and meet the same SLOs.

| Configuration | GPU/HBM | CPU | Host DRAM | SSD | Other | System total |
|---|---:|---:|---:|---:|---:|---:|
| A: GPU recomputation | 800 | 80 | 40 | 10 | 50 | 980 |
| B: Tiered KV cache reuse | 600 | 100 | 100 | 180 | 50 | 1,030 |

All values in J. GPU change = (600−800)/800 = −25%. System change = (1030−980)/980 = +5.102…%, rounded to +5.1%. This demonstrates a possible ranking reversal, not that tiered reuse necessarily raises system energy. The actual outcome remains to be measured.

### E1 controls and runtime checks

Candidate: Qwen2.5-7B-Instruct, one A100, BF16, TP1. Hardware availability, memory capacity and vLLM/tiered-backend compatibility remain unverified. LMCache is a candidate, not an installed or validated backend. [Official model configuration](https://huggingface.co/Qwen/Qwen2.5-7B-Instruct/blob/main/config.json) checked December 6, 2026 reports `max_position_embeddings=32768`. The longest proposed sequence is 8192+2048=10240 tokens, below that configured limit. Before running, pin model/runtime revisions, set an adequate runtime context limit, account for chat-template/special tokens, and record actual input/output counts and early termination. No runtime or tokenizer benchmark was executed here.

Fix frequency/power limit, cache quotas, maximum batch size, offered request rate and prefix reuse. Calibrate one common sustainable rate across W1–W4, not an assumed 2 req/s. Start with artificial prefix sharing disabled and identical initial cache states. E4 later adds controlled reuse. Fix hardware and serving settings, repeat runs, record actual completed throughput, latency, joint SLO attainment and actual token counts. Report overload, rejected and incomplete requests rather than silently discarding them; do not assume every candidate workload meets SLOs. Input length affects both prefill and decode attention/KV access.

### Energy accounting and attribution

Whole-server energy remains primary:

\[
E_{system}=\int_{t_0}^{t_1}P_{system}(t)\,dt,\qquad
E_{request}=E_{system}/N_{completed}.
\]

For non-overlapping measurement boundaries only:

\[
E_{system}=E_{GPU}+E_{CPU}+E_{DRAM}+E_{SSD}+E_{other}.
\]

Synchronize all measurement windows. GPU board energy generally includes HBM; do not add an independent HBM estimate again. Data movement appears in the consuming components and must not be added again to measured whole-server energy. If component meters are unavailable, explicitly label estimates and retain other/unattributed energy instead of fabricating an exact decomposition. Record sensor scope, sampling interval, calibration/error and any residual. Do not sum overlapping CPU-package and DRAM counters without verifying their boundaries. Logical DRAM/SSD cache quotas differ from physical capacity and device power state; reducing a quota does not automatically lower background power.

### Planned figure — schematic only: Energy Breakdown across Workloads

This is an output specification for future E1 measurements, not a result. No numeric placeholder bars are provided.

| Figure element | Design |
|---|---|
| X-axis | W1, W2, W3, W4 |
| Y-axis | System Energy per Request (J) |
| Marks | Stacked bars, only after measured values are available |
| Stack / legend order | GPU / HBM, CPU, host DRAM, SSD, other / unattributed |
| Normalization | Each synchronized component energy divided by the same completed-request count |
| Unavailable meters | Mark estimates explicitly; use unattributed residual, never invented component values |
| Context | Fixed configuration and offered rate; repeats, variability, actual counts, completed throughput and SLO attainment |

Use consistent component colors across workloads (the slide 11 legend is the design reference). Whole-server totals are authoritative. E1's fixed configuration establishes profiles before E4 quota optimization. The initial 72-run matrix remains 2 models × 4 workloads × 3 calibrated rates × 3 repeats; E1's first comparison is one fixed-rate slice of this larger E1–E3 matrix.

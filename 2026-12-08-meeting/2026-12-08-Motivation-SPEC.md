# Research Motivation — December 8, 2026

**Status: 20-page deck.** Pages 1–3 implement the motivation draft below. Pages 4–6 add the M1 workload-benchmark selection. Pages 7–20 add the initial experimental design and illustrative figures. No earlier meeting files are changed. The reference is the December 2 Research Discussion deck at commit `9e2df673d3fb987c2be80a194a0e604205858287`.

## Presentation contract

Three English pages: one cover and two content slides. Retain the previous 16:9 Madrid/Beamer visual language (Paper #FBFCFE, Ink #243748, Muted #667B8B, Accent #347E74, AccentBlue #507DAD, SoftMint #E6F4EE, SoftLilac #F1EEF8). Use a compact title, generous whitespace, simple text rows, source-paper labels and numeric footers. No backup slides, algorithms, quantitative plots or implementation details in this first draft.

Research setting: single rack, multiple nodes and LLMs, homogeneous GPUs, heterogeneous fixed host DRAM/SSD capacities, periodic logical Weight/KV capacity limits and runtime data management. HBM quota management and cross-node policy remain open.

## Slide 1 — Cover

RESEARCH DISCUSSION

**Research Motivations for**  
**Carbon-Aware Multi-Model LLM Serving**

*Digital Twin-Driven Multi-Tier Resource Management*

Single-rack, multi-node serving with workload-aware memory and storage allocation

December 8, 2026

## Slide 2 — Research Motivations (M1–M3)

Resource demand, modeling granularity, and shared memory

| ID | Motivation | Key question / rationale | Candidate related work |
| --- | --- | --- | --- |
| M1 | Diverse and Dynamic Workload Demands | Models and workloads differ in demand, context length and KV reuse; resource needs vary over time. | CrossPool, MuxServe, Kareto |
| M2 | Fine-Grained Performance and Energy Modeling | Prefill/decode attention and FFN have different resource demands; assess the value of separate models. | HeteroPanacea, How Far, Carbon–SLO |
| M3 | Competition Between Model Weights and KV Cache | Weights and KV cache compete for shared memory capacity; investigate their joint allocation across tiers. | JointServe, CrossPool, WarmServe, FlexGen |

Highlight M1 as **This week's focus**, because the professor requested workload characterization first. The remaining rows are neutral. Footer takeaway: *Characterize resource demands before designing allocation policies.*

## Slide 3 — Research Motivations (M4–M6)

Allocation, sustainability, and decision-making

| ID | Motivation | Key question / rationale | Candidate related work |
| --- | --- | --- | --- |
| M4 | Workload-Aware Dynamic Resource Allocation | Test whether periodic per-node Weight/KV quotas can outperform static allocation under changing demand. | Kareto, GreenCache, MuxServe |
| M5 | Data Movement, Energy, Carbon and SLO Trade-offs | Evaluate reload, recomputation and transfer costs; minimize operational carbon while satisfying SLOs. | GreenCache, EcoServe, Carbon–SLO |
| M6 | Digital Twin and State-Aware Decision Making | Use system state and model calibration for what-if evaluation; validate their additional decision value. | OpenDT, LLMServingSim 2.0 |

Footer takeaway: *Evaluate dynamic allocation under energy, carbon and service constraints.*

## Evidence boundaries

- M1: CrossPool and MuxServe support concurrent multi-model serving; Kareto evaluates different trace scenarios separately, not a mixed multi-model/multi-application workload. No claim that all three cover the proposed full HBM/DRAM/SSD rack scenario.
- M2: resource-demand differences motivate evaluating separate models, not an already demonstrated improvement in prediction accuracy.
- M3–M4: joint management and dynamic policies are existing research topics; novelty and the optimal quota strategy are not established.
- M5: fixed hardware's manufacturing emissions do not directly decrease when logical quotas change. Separate operational carbon from lifecycle comparisons across physical hardware scenarios.
- M6: use of a digital twin is a candidate method, not a proven advantage.
- All paper labels are candidate references; no quantitative results or unverified figure claims are included.

## Source links

- [CrossPool v2](https://arxiv.org/abs/2606.24506v2)
- [MuxServe](https://proceedings.mlr.press/v235/duan24a.html)
- [Kareto v1](https://arxiv.org/abs/2603.08739v1)
- [HeteroPanacea](https://arxiv.org/abs/2608.03741v1)
- [How Far](https://arxiv.org/abs/2605.28302v1)
- [Carbon–SLO](https://arxiv.org/abs/2610.14571)
- [JointServe](https://arxiv.org/abs/2610.19822v1)
- [WarmServe](https://proceedings.mlr.press/v306/lou26f.html)
- [FlexGen](https://proceedings.mlr.press/v202/sheng23a.html)
- [GreenCache](https://doi.org/10.1145/3788087)
- [EcoServe](https://arxiv.org/abs/2502.05043)
- [OpenDT](https://arxiv.org/abs/2604.11445)
- [LLMServingSim 2.0](https://arxiv.org/abs/2602.23036)

## Implementation

The deck is `2026-12-08-Motivation.tex` plus `experiment-frames.tex`, with the PDF, Overleaf ZIP, evidence register, and QA renders under `output/`. Footers use the takeaway and `n / 20` page number. They do not add source or citation lines. The cover title is 22.5 pt so `Carbon-Aware Multi-Model LLM Serving` remains one line. Paper versions and the limits above are recorded in `2026-12-08-Motivation-Evidence.md`.

## Slides 4–6 — M1 workload benchmarks

These pages explain how M1 will be characterized. They do not add algorithms, a digital-twin design, measurements, or new motivations.

| Page | Title | Content |
|---|---|---|
| 4 | Workload Characterization for Multi-LLM Serving | Request, temporal, KV-cache, and model characteristics, then the resource and energy dimensions they motivate |
| 5 | Controlled and Application-Level Workloads | Proposed token-length settings, plus chat, coding, reasoning, and summarization datasets |
| 6 | Production Traces for Dynamic and Cache-Aware Serving | Azure LLM Trace, ServeGen, and Mooncake |

The four token-length rows on page 5 are proposed profiling settings. They are not DynamoLLM's published experiment values. Mooncake's request counts and average token lengths are the published FAST 2025 trace statistics. ServeGen is described as production-informed generation, not as a raw per-request production log. No GPU, model, cache capacity, or SLO threshold is selected here.

## Slides 7–20 — experimental design

Preserve slides 1–8 and the substantive E2–E4 content. Replace only the former E1 pair with four slides. No benchmarks are implemented or run.

| Page | Title |
|---|---|
| 7 | Initial Experimental Roadmap |
| 8 | Measurement Setup and Idle Power Baseline |
| 9 | DynamoLLM: Workload-aware Energy Optimization |
| 10 | DynamoLLM: Heterogeneous Energy–Performance Profiles |
| 11 | From GPU Energy to System-level Energy |
| 12 | E1: System-level Workload Characterization |
| 13 | E2: Model Heterogeneity |
| 14 | E2: Illustrative Model Comparison |
| 15 | E3: Request Rate Sensitivity |
| 16 | E3: Power and Energy under Different Loads |
| 17 | E3: SLO-feasible Serving Capacity |
| 18 | E4: KV Cache Configuration Sensitivity |
| 19 | E4: SLO-constrained Energy Optimization |
| 20 | Initial Experiment Matrix and Evaluation Metrics |

Slides 9–10 are Published Evidence: DynamoLLM methodology, Tables I–III mapped to E1/E3/E2, and a full vector Table I crop. Keep headers, frequency columns, workload labels and gray infeasible cells. Include setup, within-row interpretation, and power-versus-energy observations.

Slide 11 separates GPU accounting from the proposed whole-server boundary and GPU configuration from tiered KV quota exploration. Its stacked bars are labeled “Illustrative Example — Not Measured Data”; A totals 980 J and B totals 1,030 J, GPU energy falls 25%, system energy rises 5.1%. This is not a claim about actual cache reuse.

Slide 12 is Proposed Experiment: four controlled workloads, Qwen2.5-7B-Instruct and one A100 candidate, BF16/TP1, fixed cache quotas and serving settings, calibrated common sustainable rate, consistent initial cache state, no artificial prefix sharing. Backend compatibility and actual token counts must be verified before execution. E4 performs the later quota sweep.

Pages 14, 16, 17, 19 retain hypothetical results and their existing illustrative labels. E2 Model A is independent of the removed E1 charts. Page 16 energy is consistent with page 17 completed throughput. Page 19 preserves C0–C6 and row minima; page 20 preserves 72 runs. Chat is AccentBlue, Coding Accent, Reasoning muted purple. No source URLs or citation lines in footers.

Build local and Overleaf sources twice; require 20 pages, no layout warnings, correct titles/numbering, package pixel/text parity, and all-page visual inspection. Preserve original page content above the numbering footer. Full provenance and the planned energy-breakdown figure specification belong in the evidence register.

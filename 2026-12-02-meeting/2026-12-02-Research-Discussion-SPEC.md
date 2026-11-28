# Research Discussion Specification — December 2, 2026

## Direction and presentation contract

**Carbon- and Power-Aware Multi-Tier KV Cache Management for Heterogeneous GPU LLM Serving** is one unified candidate research direction. The presentation has seven English pages: one cover followed by six content slides, with no backup pages. The content targets approximately five minutes. A cover was added at the user’s subsequent request. Source, PDF and standalone Overleaf ZIP retain their existing filenames. Madrid, 16:9, the existing palette and numeric footer style are retained. Each content page’s takeaway occupies the footer instead of the Research Discussion label. The completed Kareto Paper Review is outside the edit scope.

The central question is whether GPU energy efficiency and workload-dependent KV reuse jointly change the optimal cache capacity and group-specific disk TTL under carbon, power and service constraints. Novelty, implementation feasibility, simulator selection and the final algorithm remain open.

| Slide | Title | Purpose | Approximate time |
|---|---|---|---|
| 1 | Research Discussion | Research topic and meeting date | Brief introduction |
| 2 | Proposed Research Direction | Single-server architecture, objective and cache decisions | 45 s |
| 3 | Prior Work and Potential Research Gaps | Complementary foundations and testable hypotheses | 50 s |
| 4 | Fine-Grained Performance and Power Modeling | Four GPU categories and system accounting scope | 55 s |
| 5 | Carbon- and Power-Aware Cache Configuration | Iterative simulation-driven planning and constraints | 65 s |
| 6 | Workload- and Hardware-Dependent Trade-offs | Candidate workloads and hardware-dependent tests | 45 s |
| 7 | Research Roadmap | Validation before optimization policy design | 40 s |

## Initial scope

Single-server inference using available GPUs and HBM–host DRAM–SSD. Begin with single-GPU calibration and comparable experiments across GPU types. Separate experiments on two GPU types are hardware characterization, not evidence of heterogeneous multi-GPU serving. Only later test feasible mixed-GPU configurations within one server. Hold model placement, parallelism, model and precision fixed where feasible; report any unavoidable differences.

GPU A/B on Slide 2 is a conceptual eventual same-server architecture. It neither establishes hardware availability nor authorizes arbitrary KV sharing. Reuse requires compatible weights/model state, tokenizer/prefix identity, positional state, precision, KV layout and valid data; define compatibility checks for the chosen engine. Restore comparisons require an existing valid KV copy. Cache misses must recompute. Active decode KV and reusable prefix KV have distinct residency requirements.

Agentic workloads are an evaluation category. Rack routing, cross-data-center scheduling, WAN, HBF, heterogeneous layer placement, attention/expert disaggregation and new model-parallel placement optimization are outside the initial problem. Start with dense Attention and FFN; MoE expert behavior is a possible later extension.

## Motivations, hypotheses and related work

The hypothesis set is: (H1) performance- and economic-cost-optimal settings may not minimize carbon; (H2) hardware and reuse patterns may change optimal capacities and TTLs; (H3) more cache hits may not reduce system energy; (H4) finer energy models may improve configuration decisions. Null outcomes, including unchanged rankings, are valid results.

- [Kareto v1](https://arxiv.org/abs/2603.08739v1), §§3–5: performance/economic-cost objectives, multi-tier discrete-event simulation, profiled Attention/FFN latency, adaptive capacity search and group-specific disk TTL. Its scope is not identical to the proposed local SSD system.
- [Carbon–SLO v1](https://arxiv.org/abs/2610.14571v1), §III: calibrated phase/batch latency, power and energy. Reuse its modeling ideas without importing its geo-distributed routing problem.
- [GreenCache v3](https://arxiv.org/abs/2505.23970v3), §§3, 5–6: carbon-aware cache sizing and replacement under SLOs. §5.2 measures CPU/GPU power and uses typical DRAM/SSD specification values. Do not claim absence of a power model or carbon optimizer.
- [EcoServe](https://arxiv.org/abs/2502.05043) remains a supporting operational/embodied accounting reference; its detailed allocation method must be checked before adopting it.

Combining these features does not establish novelty. Survey adjacent energy-aware KV retention, serving and power models; identify each work's objective, tier scope, reuse policy, calibration, baseline and available implementation. Reproduce an existing baseline where possible, then identify a validated observation, model improvement or decision improvement beyond prior work. Do not claim exact Kareto/GreenCache reproduction without verified code and matching conditions.

## GPU, storage and transfer models

Develop hardware-specific latency, power and energy parameters for four modeling categories: Prefill Attention, Prefill FFN, Decode Attention and Decode FFN. These are operation categories, not four physical workers. Calibrate across input/context lengths, batch composition and density; use held-out configurations and workloads. Energy is integrated measured power, not a free parameter inconsistent with latency/power. Carbon is derived later, never an operation-level measured quantity.

Model HBM access, host DRAM idle/read/write, SSD idle/read/write, PCIe/interconnect transfers and CPU/remaining host baseline. Record device states, transfer sizes, bandwidth, queue depth, read/write contention and overlap where supported. Measure end-to-end energy as well as isolated components. Profile warm-up, idle, steady state and transition costs, synchronize timestamps and report sensor sampling limitations and uncertainty.

These components define accounting coverage, not independent additive terms. GPU-board measurements may already include HBM. Host baseline may already include DRAM/peripherals. Do not add these again. Count shared batch energy once, including mixed prefill/decode batches. Overlapping GPU and I/O work requires a consistent time/state model, not summing isolated runtimes. Validate whole-server estimates against measurement and explain unmodeled residuals. Finer detail may add error or profiling cost; accuracy and decision usefulness must both be tested.

The system-level discrete-event simulator should represent batching, queueing, cache reuse, prefetch readiness, transfers and I/O contention, producing TTFT/TPOT, goodput, power, energy and derived carbon.

## Configuration planning and accounting

Candidate variables are

\[
\mathbf{x}=(S_{\mathrm{DRAM}},S_{\mathrm{SSD}},t_1,\ldots,t_G).
\]

Capacities are configurable cache budgets/quotas; each TTL applies to a KV block group on disk. Define grouping, eviction behavior, quota enforcement and admission policy before evaluation. SSD occupancy depends on both retention and reuse; capacity and TTL are coupled. Track realized occupancy and writes, not just nominal quota.

Inputs are workload demand/reuse traces, hardware profiles, grid carbon intensity (CI), power usage effectiveness (PUE) and lifecycle data. The planner submits candidate configurations and receives simulator evaluations. It selects an SLO-feasible configuration. Adaptation occurs across workload windows; interval, forecasting, cache warm-up and transition overhead are open design choices. This is proposed planning, not an implemented autonomous online controller.

Validate energy trade-offs first. A candidate long-term objective is

\[
\min_{\mathbf{x}} C_{\mathrm{op}}(\mathbf{x})+C_{\mathrm{emb,alloc}}(\mathbf{x}),
\]

subject to declared TTFT/TPOT SLOs, required goodput, power budgets and memory/storage limits. Define SLO percentiles, violation allowance and goodput (requests meeting the declared joint SLO per unit time) before experiments. State whether the power limit is instantaneous, interval-average or a measured peak constraint, and distinguish it from energy minimization.

\[
E_{\mathrm{IT}}=\int P_{\mathrm{IT}}(t)\,dt,\qquad
C_{\mathrm{op}}=\sum_t E_{\mathrm{IT},t}^{\mathrm{kWh}}\,\mathrm{PUE}_t\,\mathrm{CI}_t,
\qquad C_{\mathrm{total}}=C_{\mathrm{op}}+C_{\mathrm{emb,alloc}}.
\]

Power is watts; integrating watts over seconds yields joules; divide by 3.6 million for kWh. CI in gCO2e/kWh yields gCO2e. Apply PUE once to IT energy; do not apply it again if using facility energy. Lower power does not necessarily mean lower energy. Report both average/peak power and integrated energy. At fixed positive CI and PUE, energy and operational-carbon rankings are identical; zero CI produces tied operational-carbon values. Time-varying factors require time-aligned energy accounting.

Distinguish logical allocation from physical provisioning. Smaller quotas on powered fixed hardware do not automatically reduce idle power. Lower occupancy does not avoid manufacturing emissions. Declare a lifecycle allocation rule, hardware lifetime, embodied inventory, observation duration and resource share; account for uncertainty and report operational and allocated embodied terms separately. If fixed hardware and unchanged allocation make the embodied term constant, state that explicitly. Allocation-based changes are not newly avoided manufacturing. A separate physical-provisioning scenario requires evidence of devices actually removed, powered down or not purchased; it is not implied by cache resizing. Include SSD endurance/replacement effects only with a supported lifecycle model.

## Workloads and evaluation protocol

| Candidate workload | Expected characteristic to check | Main trade-off |
|---|---|---|
| Interactive chatbot | Multi-turn, diverse reuse intervals | Group TTL |
| Shared-prompt API | Concentrated prefix reuse | Capacity and retention |
| Long-input requests | High prefill demand | Valid restore versus recomputation |
| Long-output requests | High decode demand and active KV growth | Active KV versus prefix cache |
| Agentic workloads | Repeated context and variable reuse | Capacity/TTL across workload windows |

These are candidate categories, not measured findings. Use multiple trace datasets where feasible and controlled synthetic scenarios. Vary input/output lengths, prefix reuse rate, reuse intervals, arrival rate and batch density. Record trace provenance, preprocessing, privacy/availability constraints, warm-up and reuse semantics. For agentic traces distinguish inference energy from whole-task/tool energy and hold completion/quality requirements consistent.

Compare configurations using the same workload, model, precision, completed work, observation horizon and SLOs. Account for unfinished/failed requests and drain periods; do not reward lower energy from completing less work. Keep placement and engine policy fixed initially. Report TTFT/TPOT distributions, SLO attainment, goodput, average/peak watts, total joules/kWh, normalized energy and separately reported carbon terms. Use repeat runs/seeds and uncertainty intervals. Measure prediction error and configuration-selection regret/rank agreement against hardware where feasible.

Candidate baselines:

1. Fixed capacity and TTL.
2. Performance-aware configuration.
3. Economic-cost-aware configuration.
4. Carbon-aware configuration with a simpler energy model.
5. Proposed fine-grained modeling and adaptive configuration.

Use the same configuration space, optimizer/search budget and objective for coarse-versus-fine energy comparisons to isolate model granularity. Ablate phase-only versus four-category GPU models, specification-based versus activity-aware storage, transfer/overlap modeling, fixed versus group TTL, fixed versus window-adaptive capacity, and operational-only versus declared embodied allocation. Do not change all model and policy factors together and attribute gains to granularity. Test whether rankings change outside model/sensor uncertainty and whether chosen settings actually improve measured outcomes.

## Simulator selection and roadmap

[LLMServingSim 2.0](https://arxiv.org/abs/2602.23036) is a candidate, not selected. Audit the [repository](https://github.com/casys-kaist/LLMServingSim) and [power documentation](https://llmservingsim.ai/docs/simulator/specialized/power-model), pin a commit and document license, reproducibility and supported engine/model versions. Storage idle-power fields do **not** establish SSD KV migration, restore timing or I/O contention support. Verify each capability in pinned code and a runnable microbenchmark; implement missing behavior only after evaluating reusable alternatives.

Selection criteria: reproducible baseline; GPU calibration hooks; batching/mixed-phase scheduling; prefix compatibility and reuse; HBM/DRAM/SSD capacity enforcement; disk TTL; transfer readiness and contention; power boundary clarity; heterogeneous hardware profiles; trace replay; runtime/scalability; maintenance and extensibility. Prioritize existing simulators and reusable power models before building a simulator from scratch.

1. Literature survey and gap validation: build a primary-source comparison and check novelty.
2. Simulator/power-model evaluation: audit candidates and reproduce one baseline.
3. Model development/validation: single GPU first, then comparable GPU types; calibrate compute, I/O and transfer models.
4. Trade-off analysis: vary workloads, GPUs, capacities and TTLs; determine whether model fidelity changes feasible rankings.
5. Optimization policy design: choose an adaptive policy only after validated trade-offs justify it.

## Outstanding technical questions

Which GPUs, power sensors and same-server combinations are available? Which reusable simulator covers SSD timing and contention? How identifiable are operation-level energy terms under overlap and sensor resolution? What KV compatibility restrictions apply across GPU types? Which public traces contain valid prefix identity and reuse timing? How should block groups, quota/TTL coupling and reconfiguration windows be defined? What lifecycle data/allocation method is defensible? Does added modeling fidelity change decisions enough to justify calibration cost? What validated result distinguishes this direction from existing work?

## Presentation note placement

Per the subsequent user request, the small source/disclaimer line below each slide’s takeaway is omitted from the presentation. Supporting citations and research limitations remain in this specification and the Evidence Register. Takeaways are placed in the footer beside page numbering; the repeated Research Discussion footer label is removed.

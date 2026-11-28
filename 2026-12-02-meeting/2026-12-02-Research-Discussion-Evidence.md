# Research Discussion Evidence Register

Updated for the six-content-slide replacement and subsequent cover addition, 2026-11-28. The deck has seven pages; page 1 is the cover. Slide numbers refer only to the new Research Discussion. Primary-source HTML was checked for Kareto §3.2, Carbon–SLO §III-B and GreenCache §5.2 in this rebuild; useful prior Paper Review evidence is retained by reference without modifying it. No new experimental results are claimed.

## Primary sources

- **K**: [Kareto v1](https://arxiv.org/abs/2603.08739v1), [versioned HTML](https://arxiv.org/html/2603.08739v1), §§3–5.
- **C**: [Carbon–SLO v1](https://arxiv.org/abs/2610.14571v1), [versioned HTML](https://arxiv.org/html/2610.14571v1), §III.
- **G**: [GreenCache v3](https://arxiv.org/abs/2505.23970v3), [versioned HTML](https://arxiv.org/html/2505.23970v3), §§3, 5–6.
- **E**: [EcoServe](https://arxiv.org/abs/2502.05043), supporting carbon-accounting reference; detailed method adoption remains to be verified.
- **L**: [LLMServingSim 2.0](https://arxiv.org/abs/2602.23036), [repository](https://github.com/casys-kaist/LLMServingSim), [power model documentation](https://llmservingsim.ai/docs/simulator/specialized/power-model). Candidate references, not a selected or audited implementation.

The cover repeats the proposed research topic and December 2, 2026 meeting date; it introduces no new scientific claims.

## Slide-to-claim mapping

| Slide | Claim / element | Evidence and location | Boundary / interpretation | Status |
|---|---|---|---|---|
| 2 | Unified carbon/power-aware multi-tier KV direction and energy/carbon objective under SLO/power constraints | User's approved rebuild brief; SPEC | Candidate research direction, no established novelty or savings | Proposed research direction |
| 2 | Single server, GPU A/B with HBM, host DRAM and SSD | Native TikZ architecture | Conceptual topology, no hardware deployment claim; compatible valid KV required | Conceptual illustration |
| 2, 5 | DRAM quota, SSD quota and group-specific disk TTL as decisions | Proposed formulation informed by K §§3–4 | Logical quotas are not physical provisioning; occupancy/TTL coupled | Proposed research direction |
| 2, 6 | GPU characteristics and reuse may change optimal configurations | H2 in SPEC | Separate GPU experiments do not prove mixed-GPU serving | Hypothesis to validate |
| 3 | Kareto has multi-tier simulation, adaptive configuration and group TTL; objectives are performance and economic cost | K §§3.1–3.2, 4.1–4.3, 5; existing Paper Review evidence | Not an energy/carbon result; its remote-storage setting differs from initial local SSD scope | Verified from primary source |
| 3, 4 | Carbon–SLO models phase/batch latency, power and energy | C §III-B, Figures 1–2 and prefill/decode energy equations | Calibrated per setup; shared batch energy counted once; no import of geo-routing scope | Verified from primary source |
| 3 | GreenCache already optimizes carbon-aware cache sizing/replacement with SLO constraints | G §§3, 5.4–5.5, 6; existing Paper Review evidence | Research opportunity is not absence of prior carbon-aware optimization | Verified from primary source |
| 3 | GreenCache measures CPU/GPU power and uses typical specifications for DRAM/SSD | G §5.2: RAPL, pyNVML and specification inputs | Describes evaluated profiler, not every implementation; no claim of zero storage power modeling | Verified from primary source |
| 3 | Performance/cost optima may differ from carbon optima; GPU/workload dependence; more hits may not lower energy | SPEC H1–H3 | Hypotheses, not paper findings or measured outcomes of this project | Hypothesis to validate |
| 3 | Energy-aware search, combined phase/operation models and activity-aware storage are possible opportunities | Synthesis of K/C/G scope; SPEC gap protocol | Combining features alone does not establish novelty | Proposed research direction |
| 4 | Kareto separately profiles Attention and FFN execution latency | K §3.2, kernel profiling paragraph | Latency evidence does not validate operation-level energy prediction | Verified from primary source |
| 4 | Four-category matrix: Prefill Attention / FFN and Decode Attention / FFN | Proposed synthesis of K §3.2 and C §III-B | Dense model first; hardware-specific calibration required; categories are not physical workers | Proposed research direction |
| 4 | HBM, DRAM, SSD, transfers and host baseline define energy-accounting coverage | SPEC model composition | Not automatically additive; board/HBM, host/memory, batch and overlap double counting must be prevented | Proposed research direction |
| 4 | Simulator integration and performance/power/energy/carbon outputs | Proposed native diagram informed by K/C | Required capabilities, not verified features of a selected simulator; carbon derived from energy/accounting inputs | Conceptual illustration |
| 4, 7 | Fine-grained models require hardware validation; more detail may not improve decisions | SPEC held-out validation and ablation protocol | No model accuracy or usefulness result yet | Needs further verification |
| 5 | Planner sends candidates; simulator returns evaluations; select feasible configuration | K §§4.1–4.2 inspiration; new proposed workflow | No implemented online autonomy; feedback arrows depict iterative simulation search | Conceptual illustration |
| 5 | Candidate total-carbon objective with allocated embodied carbon, SLO/goodput/power/resource constraints | SPEC equations and declared boundaries; G accounting inspiration | Allocation is not avoided manufacturing; policy and lifecycle rule remain open | Proposed research direction |
| 5 | Fixed-hardware cache quotas differ from physical resource provisioning | SPEC accounting boundary | Quota reduction does not automatically lower idle power or manufacturing emissions | Proposed research direction |
| 5, 7 | Energy validation first, then full carbon accounting and window-based adaptation | User research plan; SPEC | Reconfiguration interval and transition costs still open | Proposed research direction |
| 6 | Five workload categories with expected reuse/compute characteristics | User brief; SPEC workload protocol | Candidate categories; validate with multiple traces and controlled synthetic scenarios | Proposed research direction |
| 6 | GPU A higher recomputation energy may favor retention; GPU B lower energy may favor recomputation | Qualitative illustration only | No named models, measured values, savings percentages or experimental curves; restore requires valid data | Conceptual illustration |
| 6 | GPU efficiency/reuse may change optimal capacity and TTL under equal service requirements | SPEC H2 and controlled evaluation | No ranking reversal assumed; account for completed work, horizon and uncertainty | Hypothesis to validate |
| 7 | Five-stage roadmap: survey, simulator evaluation, calibration, trade-offs, policy | User brief; SPEC roadmap | Algorithm, novelty and simulator selection remain open | Proposed research direction |
| 7 | LLMServingSim 2.0 is a candidate to evaluate against alternatives | L references | Pin and inspect code before claiming capabilities or selecting it | Needs further verification |

## Supporting specification evidence and safeguards

These details support Slides 4–5 but are intentionally kept out of the main-slide text:

- C §III-A/B relates energy to power over time and applies PUE to IT consumption; G §5.2 derives carbon from energy and lifecycle inputs. The SPEC uses joules/kWh explicitly, applies PUE once, and separates operational from allocated embodied emissions. **Verified from primary source** for the accounting foundations; the project's chosen lifecycle allocation remains **Needs further verification**.
- Fixed positive CI/PUE make operational carbon a positive constant times IT energy, so rankings coincide. This is an algebraic implication of the stated equation, not an experimental finding; zero CI yields ties.
- A storage idle-power field does **not** prove SSD KV migration, restore timing, prefetch readiness or read/write contention support. These remain **Needs further verification** in a pinned LLMServingSim or other selected version. The previous evidence-register implication has been removed.
- Cache quota, occupancy and physical device count are different quantities. Claims of avoided manufacturing require an actual provisioning counterfactual, not an allocation change. Keep allocation assumptions visible in results.
- E is retained as a supporting literature pointer, not as proof that a particular lifecycle allocation method is already validated for this proposal.

## Verification still required

Audit simulator code and storage behavior; inventory available GPUs/sensors; select trace datasets; reproduce baseline conditions; validate operation/system energy and overlap; choose lifecycle allocation; survey adjacent work for novelty. Exact reproduction of Kareto or GreenCache is not claimed. See the SPEC for controlled baselines, ablations and outstanding technical questions.

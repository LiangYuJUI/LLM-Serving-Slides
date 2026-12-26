# 2026-12-29 Weekly Research Report

English Beamer deck on LLMServingSim feasibility for one logical rack, four nodes, three independent RTX4090 instances per node, and heterogeneous node-local CPU DRAM, followed by a workload-characterization section on Phase B.5 model-switching, Phase B.6 token-length model usage, Phase B.4 Model–Tool associations, and Phase B.6 cached-token characteristics in GitHub Copilot Coding Agent Traces 2026, a paper discussion of HotCarbon 2026 KV-cache offloading energy measurements, and an embodied-carbon modeling section. Historical meeting decks are unchanged.

The scientific conclusion is that the unmodified official simulator supports the target logical rack topology and reproduces node-local shared-cache capacity behavior. Phase 1D establishes architecture feasibility. Phase 1E adds controlled evidence that prefix retention depends on aggregate cached KV volume in the shared node-local CPU pool.

## Research objective

Demonstrate that unmodified LLMServingSim can simulate:

- one logical rack
- multiple nodes
- multiple independent GPUs per node
- heterogeneous node-local CPU DRAM capacities

Phase 1D showed that the configuration executed and that same-node instances can reuse prefixes through a shared CPU prefix pool. Phase 1E then applied controlled capacity pressure to that shared pool.

## Slides

1. Cover — LLMServingSim: Single-Rack Multi-GPU Serving Feasibility
2. Available GPU × LLM Performance Profiles
3. Single-Rack Multi-Node GPU Architecture
4. LLMServingSim Configuration and Execution
5. Node-Local KV Cache Sharing and Isolation
6. Shared DRAM Capacity Contention Across GPU Instances
7. Validated Capabilities and Remaining Scope
8. Section cover — Model Selection & Switching in Agentic Workloads
9. Model Selection Stability Across Sessions and Turns
10. Model Switching Concentrates at Turn Boundaries
11. Impact of Special Model Labels
12. Token Length Characteristics of Agentic Workloads
13. Input Length Is Associated with Initial Model Usage
14. Output Token Length Differs Across Models
15. Model Usage Is Associated with Tool Types
16. Model-Specific Cached and Uncached Token Characteristics
17. Paper Discussion cover — Energy Characterization of KV Cache Offloading Under Agentic Workloads
18. Paper Overview & Research Questions — Figure 1
19. Production Agentic Workloads — Applied Compute traces and conceptual context accumulation
20. Experimental Setup & Energy Measurement — H200 hardware, Equation 1
21. KV Cache Pressure and Energy Savings — published Figure 2 and Table 1 results
22. Understanding the Recomputation Tax — stacked bars reconstructed from Table 2
23. DRAM Capacity and Cache Residency — Section 4.2
24. Key Observations and Research Implications — paper findings versus proposed research extensions
25. Embodied Carbon Modeling cover
26. Operational Carbon vs. Embodied Carbon
27. Embodied Carbon Data Sources
28. Device Lifetime-Aware Resource Allocation — open questions on heterogeneous device ages and configurations

## Figures

| File | Role |
| --- | --- |
| `figures/rack-architecture.pdf` | Conceptual diagram of the validated 4-node, 12-instance logical rack |
| `figures/instance-memory-hierarchy.pdf` | Conceptual diagram of private GPU KV caches and one shared node-local CPU prefix pool |
| `figures/cache-sharing-comparison.pdf` | Observed Phase 1D M1/M2/M3 comparison |
| `figures/shared-dram-contention.pdf` | Observed Phase 1E capacity-threshold and writer-count control |

Each rack figure has an editable TikZ source and compiles as a standalone vector PDF. Slides 9–11 use metric blocks rather than copied Phase B.5 bar charts. Slides 12–14 use metric blocks and one compact comparison table rather than copied Phase B.6 heatmaps. Slides 15–16 use one compact comparison table and three metric blocks rather than copied Phase B.4/B.6 heatmaps.

## Paper discussion

Original paper: https://hotcarbon.org/assets/2026/paper-20.pdf

Authors: Gilbert L. Mao and Ruiyang Zhou, Georgia Institute of Technology, HotCarbon 2026.

The discussion occupies slides 17–24. Speaking time is approximately 12 minutes, with 3 minutes reserved for questions. Speaker notes: `notes/kv-offload-energy-speaker-notes.md`.

| Asset | Usage |
| --- | --- |
| `Without-Caption/KVOffloadEnergy_Fig01.png` | Slide 16, published Figure 1 |
| `With-Caption/KVOffloadEnergy_Fig01.png` | Caption verification only |
| `Without-Caption/KVOffloadEnergy_Fig02.png` | Slide 19, published Figure 2 |
| `With-Caption/KVOffloadEnergy_Fig02.png` | Caption verification only |
| `With-Caption/KVOffloadEnergy_Fig03.png` | Optional supplementary reference; not placed on a main slide |
| `With-Caption/KVOffloadEnergy_Table01.png` | Authoritative stable-condition energy and throughput values |
| `With-Caption/KVOffloadEnergy_Table02.png` | Authoritative token-source decomposition |

Workload mirror: https://github.com/crmsndu/trie/tree/main/workloads

The original Applied Compute repository previously returned HTTP 404. The GitHub path above is labeled as an available workload mirror, not as the official repository. Files matching the paper names are present, but byte-for-byte equivalence with the experimental artifact has not been established. Original production token IDs, prompt text, model IDs, and true cross-session prefix relationships are not available.

### Presentation timing

| Slide | Duration |
| --- | --- |
| 17 | 0:30 |
| 18 | 1:00 |
| 19 | 2:00 |
| 20 | 2:00 |
| 21 | 2:00 |
| 22 | 1:30 |
| 23 | 2:00 |
| 24 | 1:00 |
| Total speaking time | 12:00 |
| Questions | 3:00 |

### Scientific qualifications

- This is an empirical energy characterization paper. It does not propose a new KV cache eviction algorithm, does not use a simulator, and evaluates single-model HBM+DRAM serving without SSD.
- The evaluated mechanism is existing vLLM immediate offloading.
- Table 1 is the numerical source of truth for stable experimental conditions. Figure 2 and Figure 3 are not more precise than Table 1.
- The approximate 90% p95 KV-utilization threshold is specific to the evaluated configuration.
- The 32 GiB buffer plateau is workload- and configuration-specific.
- Energy savings refer to marginal GPU energy per output token, not necessarily total server energy.
- GPU power, total energy, energy per token, and carbon emissions are distinct metrics.
- The 0.2 nJ/byte and 100 nJ/byte values are order-of-magnitude estimates, not universal calibrated coefficients.
- Production trace metadata and synthetic replay content are distinct.
- The throughput-collapse mechanism is a hypothesis, not a fully verified root cause.
- Multi-model serving, SSD, carbon accounting, and digital-twin optimization are our proposed extensions, not findings of this paper.

## Evidence

- Research repository: https://github.com/LiangYuJUI/llmservingsim-research
- Branch: `feature/rack-hetero-memory`
- Validated Phase 1D commit: `652196a7f5631c84773fa13a8733968ad8c20cbf`
- Reported Phase 1E commit: `273193ba7eac1da2c38f6d29def724e21a2b3a64`
- Official simulator baseline: `e0a738e91b40b81637f2af7058fc5181f45e9a15`
- Result register: `evidence/simulation-results.md`
- Source register: `evidence/source-references.md`

Phase 1D artifacts were re-read from the research repository. At the time of this update, the Phase 1E commit was not present on GitHub and the local research repository was not accessible on this machine. Phase 1E numbers therefore come from the supplied validated Phase 1E report and are labeled with that provenance.

## Modeling limitations

- CPU-only simulation with official RTX4090 profiles; no real GPU execution.
- Oak Tesla P40 devices were unused. The logical rack does not mean Oak physically contains twelve RTX4090 GPUs.
- RTX4090 memory is GPU VRAM / GDDR6X, not HBM.
- Twelve independent TP1 serving instances, not one tensor-parallel model.
- Synthetic token IDs, same model on every instance, unoptimized round-robin routing.
- Analytical interconnect, not a physical rack or ToR topology.
- CPU recall timing is a simulator model, not a full physical DRAM I/O measurement.
- M1/M2 TTFT values are functional observations, not a scheduler speedup.
- The Phase 1B.2 9 GiB threshold applies only to the earlier one-GPU-per-node workload.
- Phase 1E target eviction is inferred from capacity saturation and a later recall miss. Direct CPU eviction events were not logged.
- Phase 1E measures shared CPU cache capacity contention, not physical DRAM bandwidth contention.
- The Phase 1E 9 GiB E3 hit is specific to that synthetic workload and is not a universal hardware requirement.

## Build

From the repository root, with the existing virtualenv (PyMuPDF and Pillow):

```sh
.venv/bin/python 2026-12-29-weekly-report/scripts/build.py
.venv/bin/python 2026-12-29-weekly-report/scripts/validate.py
```

The build script compiles the four vector figures, runs `pdflatex` twice, rejects overfull boxes, writes the PDF to `output/pdf/`, and refreshes `output/qa/pages/` and `output/qa/montage.png`.

Manual compile, from this directory:

```sh
pdflatex -interaction=nonstopmode -halt-on-error figures/rack-architecture.tex
pdflatex -interaction=nonstopmode -halt-on-error figures/instance-memory-hierarchy.tex
pdflatex -interaction=nonstopmode -halt-on-error figures/cache-sharing-comparison.tex
pdflatex -interaction=nonstopmode -halt-on-error figures/shared-dram-contention.tex
pdflatex -interaction=nonstopmode -halt-on-error -output-directory=output/build 2026-12-29-Weekly-Research-Report.tex
pdflatex -interaction=nonstopmode -halt-on-error -output-directory=output/build 2026-12-29-Weekly-Research-Report.tex
```

Move the figure PDFs into `figures/` if they were compiled in place. Image paths in the deck are relative to this directory. No shell escape is required.

## Outputs

- PDF: `output/pdf/2026-12-29-Weekly-Research-Report.pdf`
- QA pages: `output/qa/pages/slide-01.png` … `slide-28.png`
- Backup of the previous 7-page deck: `output/backup/2026-12-29-Weekly-Research-Report-7p.pdf`
- Montage: `output/qa/montage.png`
- Validation: `output/qa/validation.md`

Local preview after building (from repository root):

```sh
open 2026-12-29-weekly-report/output/pdf/2026-12-29-Weekly-Research-Report.pdf
```

## Phase B.5 model-switching slides

Slide 8 introduces the workload-characterization section. Slides 9–11 report GitHub Copilot Coding Agent Traces 2026, June 1–7. Source mapping: `evidence/phase-b5-source-mapping.md`. A standalone three-slide export remains available from `2026-12-29-Phase-B5-Model-Switching.tex`.

## Phase B.6 token-length slides

Slides 12–14 continue the workload-characterization section with Phase B.6 token-length results for the same June 1–7 traces. Source mapping: `evidence/phase-b6-source-mapping.md`. Research commit: `cfefbf012e68965fead9c3bf921cee8cecd03732`.

## Phase B.4 / B.6 tool-cache slides

Slides 15–16 continue the workload-characterization section with Phase B.4 Model–Tool request-rate associations and Phase B.6 model-specific cached / uncached prompt-token characteristics. Source mapping: `evidence/phase-b4-tool-cache-source-mapping.md`. Research commits: `12398693d42ee9e5c2f1565d63d25ee60eddeb98` and `cfefbf012e68965fead9c3bf921cee8cecd03732`.

## Embodied carbon slides

Slides 25–28 cover embodied-carbon definition, GreenCache/EcoServe coefficient sources, and open questions on device lifetime-aware resource allocation. Speaker notes: `notes/embodied-carbon-speaker-notes.md`. Evidence registers remain in `evidence/embodied-carbon-*.md`.

# 2026-12-29 Weekly Research Report

Eleven-slide English Beamer deck on LLMServingSim feasibility for one logical rack, four nodes, three independent RTX4090 instances per node, and heterogeneous node-local CPU DRAM, followed by a workload-characterization section on Phase B.5 model-switching in GitHub Copilot Coding Agent Traces 2026. Historical meeting decks are unchanged.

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

## Figures

| File | Role |
| --- | --- |
| `figures/rack-architecture.pdf` | Conceptual diagram of the validated 4-node, 12-instance logical rack |
| `figures/instance-memory-hierarchy.pdf` | Conceptual diagram of private GPU KV caches and one shared node-local CPU prefix pool |
| `figures/cache-sharing-comparison.pdf` | Observed Phase 1D M1/M2/M3 comparison |
| `figures/shared-dram-contention.pdf` | Observed Phase 1E capacity-threshold and writer-count control |

Each rack figure has an editable TikZ source and compiles as a standalone vector PDF. Slides 9–11 use metric blocks rather than copied Phase B.5 bar charts.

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
- QA pages: `output/qa/pages/slide-01.png` … `slide-11.png`
- Backup of the previous 7-page deck: `output/backup/2026-12-29-Weekly-Research-Report-7p.pdf`
- Montage: `output/qa/montage.png`
- Validation: `output/qa/validation.md`

Local preview after building (from repository root):

```sh
open 2026-12-29-weekly-report/output/pdf/2026-12-29-Weekly-Research-Report.pdf
```

## Phase B.5 model-switching slides

Slide 8 introduces the workload-characterization section. Slides 9–11 report GitHub Copilot Coding Agent Traces 2026, June 1–7. Source mapping: `evidence/phase-b5-source-mapping.md`. A standalone three-slide export remains available from `2026-12-29-Phase-B5-Model-Switching.tex`.

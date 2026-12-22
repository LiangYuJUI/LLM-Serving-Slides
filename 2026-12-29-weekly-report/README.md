# 2026-12-29 Weekly Research Report

Seven-slide English Beamer deck on LLMServingSim feasibility for one logical rack, four nodes, three independent RTX4090 instances per node, and heterogeneous node-local CPU DRAM. Five slides form the main presentation. Two backup slides follow. Historical meeting decks are unchanged.

The scientific conclusion is that the official simulator can represent and execute the requested logical single-rack, multi-node, multi-GPU serving architecture. Same-node instances can reuse prefixes through a shared CPU prefix pool. CPU prefix pools remain isolated across nodes. These are controlled functional results, not a routing-optimization or energy study.

## Research objective

Demonstrate that unmodified LLMServingSim can simulate:

- one logical rack
- multiple nodes
- multiple independent GPUs per node
- heterogeneous node-local CPU DRAM capacities

The configuration was not only accepted by a parser. Phase 1D simulations completed, and the expected node-local KV cache behavior was observed.

## Slides

1. Cover — LLMServingSim: Single-Rack Multi-GPU Serving Feasibility
2. Single-Rack Multi-Node GPU Architecture
3. LLMServingSim Configuration and Execution
4. Node-Local KV Cache Sharing and Isolation
5. Validated Capabilities and Remaining Scope
6. Backup — DRAM Capacity and Prefix Retention
7. Backup — Shared DRAM Contention: Next Validation

## Figures

| File | Role |
| --- | --- |
| `figures/rack-architecture.pdf` | Conceptual diagram of the validated 4-node, 12-instance logical rack |
| `figures/instance-memory-hierarchy.pdf` | Conceptual diagram of private GPU KV caches and one shared node-local CPU prefix pool |
| `figures/cache-sharing-comparison.pdf` | Observed Phase 1D M1/M2/M3 comparison |

Each figure has an editable TikZ source and compiles as a standalone vector PDF.

## Evidence

- Research repository: https://github.com/LiangYuJUI/llmservingsim-research
- Branch: `feature/rack-hetero-memory`
- Validated Phase 1D commit: `652196a7f5631c84773fa13a8733968ad8c20cbf`
- Official simulator baseline: `e0a738e91b40b81637f2af7058fc5181f45e9a15`
- Result register: `evidence/simulation-results.md`
- Source register: `evidence/source-references.md`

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
- Phase 1E shared-DRAM contention is planned and was not measured for this deck.

## Build

From the repository root, with the existing virtualenv (PyMuPDF and Pillow):

```sh
.venv/bin/python 2026-12-29-weekly-report/scripts/build.py
.venv/bin/python 2026-12-29-weekly-report/scripts/validate.py
```

The build script compiles the three vector figures, runs `pdflatex` twice, rejects overfull boxes, writes the PDF to `output/pdf/`, and refreshes `output/qa/pages/` and `output/qa/montage.png`.

Manual compile, from this directory:

```sh
pdflatex -interaction=nonstopmode -halt-on-error figures/rack-architecture.tex
pdflatex -interaction=nonstopmode -halt-on-error figures/instance-memory-hierarchy.tex
pdflatex -interaction=nonstopmode -halt-on-error figures/cache-sharing-comparison.tex
pdflatex -interaction=nonstopmode -halt-on-error -output-directory=output/build 2026-12-29-Weekly-Research-Report.tex
pdflatex -interaction=nonstopmode -halt-on-error -output-directory=output/build 2026-12-29-Weekly-Research-Report.tex
```

Move the figure PDFs into `figures/` if they were compiled in place. Image paths in the deck are relative to this directory. No shell escape is required.

## Outputs

- PDF: `output/pdf/2026-12-29-Weekly-Research-Report.pdf`
- QA pages: `output/qa/pages/slide-01.png` … `slide-07.png`
- Montage: `output/qa/montage.png`
- Validation: `output/qa/validation.md`

Local preview after building (from repository root):

```sh
open 2026-12-29-weekly-report/output/pdf/2026-12-29-Weekly-Research-Report.pdf
```

# 2026-12-02 LLM Serving Research Meeting

## Paper Review — Kareto

The Paper Review is a 16-slide English main presentation followed by 17 backup slides. The main section reviews Kareto v1 and presents a clearly labeled, proposed energy / carbon research direction. Backup slides hold source figures, implementation detail, ablations, and proposed analysis. Main slides use semantic PDF links to relevant appendix pages; every backup page has return navigation.

### Main slides

1. Cover — Adaptive Multi-Objective Tiered Storage Configuration for KV Cache in LLM Service
2. Motivation & Key Observations
3. Workload-Dependent KV Cache Reuse
4. Cache Capacity Saturation and Diminishing Returns
5. Workload Density Changes the Value of SSD Prefetching
6. Density Changes Reuse, Throughput, and TTFT
7. Kareto Optimizes Throughput, Latency, and Economic Cost
8. Kareto Uses an End-to-End Discrete-Event Simulator
9. Adaptive Pareto Search for Storage Configuration
10. Group-Specific TTL Optimization under a Shared Storage Budget
11. Evaluation Uses Three Trace Types and Two Cluster Scales
12. Simulator Validation and Optimization Results
13. Kareto and GreenCache: Complementary Approaches
14. Potential Research Directions and Research Gaps
15. Phase- and Operation-Aware GPU Energy Modeling
16. System-Level Energy and Carbon Modeling

### Backup slides

1. KV Cache Lifetime and Storage Requirements
2. DRAM Bandwidth Sensitivity
3. Disk Bandwidth and Capacity Are Coupled
4. Workload Density and Storage Capacity
5. Full Tier Reuse Results
6. Planner, Simulator, and Selector
7. Kareto Simulator Architecture
8. Adaptive Pareto Search Ablation
9. Prefix-Tree Reuse Concentration
10. Group Reuse-Interval Distributions
11. ROI-Aware Group TTL Allocation
12. Group TTL Reuse Ablation
13. Group TTL Reuse-Interval Ablation
14. Group TTL Performance and Cost
15. Real-System Simulator Validation
16. KV Reuse Energy Break-Even Model (proposed)
17. Energy and Carbon Accounting Boundaries (proposed)

### Outputs

- [Final PDF](output/pdf/2026-12-02-Kareto.pdf)
- [Standalone Overleaf ZIP](output/overleaf/Paper-Review.zip), with `main.tex` entry point and only required figure assets
- [Evidence Register](2026-12-02-Paper-Review-Evidence.md)
- [Research specification](2026-12-02-Research-Discussion-SPEC.md)
- [QA validation report](output/qa/validation.md)
- [QA montage](output/qa/paper-review-montage.png)
- [Main Slide 08 before / after render comparison](output/qa/paper-review-slide08-before-after.png)
- [Main Slide 09 before / after render comparison](output/qa/paper-review-slide09-before-after.png)
- [Main Slide 10 before / after render comparison](output/qa/paper-review-slide10-before-after.png)
- [Main Slide 11 before / after render comparison](output/qa/paper-review-slide11-before-after.png)

### Figure inventory and source mapping

All source figures are user-supplied extractions from Kareto arXiv v1. Main slides use selected `Without-Caption` originals; Main 3 uses a slide-authored horizontal summary of the Figure 2 values. Appendix pages use `With-Caption` versions where they improve source readability.

| Source item | Slide use | Notes |
|---|---|---|
| Figure 1 | B1 | Cumulative vs active block count; oracle TTL reference |
| Figure 2 | Main 3 | Horizontal bars summarize the KV-block share accounting for 90% of reuse hits; values from source Figure 2 |
| Figure 3 | Main 4 | Reuse ratio rises with capacity at a slowing rate |
| Figure 4 | Main 8, B7 | Original simulator architecture on Main 8 with a right-side component guide; B7 keeps the larger appendix figure |
| Figure 5 | Main 6, B4 | Main 6 compares reported effects in a table; B4 contains the full source figure |
| Figure 6 | B5 | DRAM / disk reuse under Trace A and instance scales |
| Figure 7 | B3 | Disk bandwidth and reuse ratio by capacity |
| Figure 8 | Main 7 | Text summary of pure DRAM, pure disk, and hybrid configurations |
| Figure 9 | Main 9, B6 | Original Kareto workflow reused on Main 9 with a concise component guide; B6 retains the overview appendix |
| Figures 10–11 | B9–B11 | Reuse group ranking, intervals, and group TTL method |
| Figure 12 | Main 12 (values only) | Objective-specific maxima are summarized as text; original figure omitted |
| Figure 13 | B8 | Adaptive vs grid search points and hypervolume |
| Figure 14 | B12 | Group TTL vs fixed TTL reuse comparison |
| Figure 15 | B13 | Group TTL ablation study panels |
| Figure 16 | B14 | Group TTL performance and cost |
| Figure 17 | Main 12 (values only), B15 | Real-system validation; original figure remains in B15; HTML version currently labels it Figure 19 |
| Table 1 | B2 | DRAM bandwidth sensitivity and TTFT |

Conceptual TikZ diagrams: tiered HBM–DRAM–SSD hierarchy (Main 2); low-/high-density prefetch timelines (Main 5); prefill/decode × Attention/FFN matrix (Main 15); retain-vs-recompute break-even comparison (B16). Main 8 reuses original Kareto Figure 4 with a component guide; Main 9 and B6 reuse original Figure 9 with concise component explanations. Main 10 presents the group-specific and globally constrained TTL objectives. Main 12 summarizes validation and optimization results without figures. Conceptual diagrams are labeled as such and are not experimental curves.

## Research Topic Discussion

The independent seven-page Research Discussion (one cover and six content slides) presents one unified candidate direction: **Carbon- and Power-Aware Multi-Tier KV Cache Management for Heterogeneous GPU LLM Serving**. It targets approximately five minutes, opens with a research-topic cover and has no backup slides. Initial scope is single-server HBM–DRAM–SSD serving. Novelty, simulator selection and optimization policy remain open.

1. Research Discussion — cover
2. Proposed Research Direction
3. Prior Work and Potential Research Gaps
4. Fine-Grained Performance and Power Modeling
5. Carbon- and Power-Aware Cache Configuration
6. Workload- and Hardware-Dependent Trade-offs
7. Implementation Strategy: Reusable Simulators and Models

- [PDF](output/pdf/2026-12-02-Research-Discussion.pdf)
- [LaTeX source](2026-12-02-Research-Discussion.tex)
- [Overleaf ZIP](output/overleaf/Research-Discussion.zip)

## Paper Review — EcoServe

EcoServe has 8 main slides including the cover and 29 supplementary slides, for 37 pages total. It follows the Kareto Madrid style and reviews arXiv:2502.05043v2 (15 March 2025). The main presentation focuses on motivation, carbon accounting, architecture, 4R strategies and system operation. Hardware comparison and experimental results are in the supplementary section.

### Main slides

1. Cover — EcoServe: Designing Carbon-Aware AI Inference Systems
2. Motivation & Key Observations
3. Modeling Operational and Embodied Carbon
4. EcoServe: System Architecture and Resource Allocation
5. EcoServe: 4R Optimization Strategies
6. EcoServe: Periodic ILP-Based Resource Allocation
7. EcoServe: Runtime Resource Management
8. Implementation and Simulation Infrastructure

The previous slides 4–6 and 12–14 are now supplementary pages B24–B29. End-to-end evaluation and sensitivity results are not part of the main presentation.

### ILP and runtime backup detail

- Full ILP formulation: B21
- Workload slicing and phase-load estimation: B22
- Runtime scheduling inputs: B23
- System architecture: B12

The paper specifies periodic ILP updates but not their exact interval; Main 07 states this explicitly. Each page has at most one navigation link, placed compactly above its page number.

### 4R backup detail

- Reuse: B06–B08, B16, B20
- Rightsize: B09–B10, B17
- Reduce: B18
- Recycle: B11, B19

### Outputs

- [LaTeX source](2026-12-02-EcoServe.tex)
- [PDF](output/pdf/2026-12-02-EcoServe.pdf)
- [Standalone Overleaf ZIP](output/overleaf/EcoServe.zip)
- [Evidence Register](2026-12-02-EcoServe-Evidence.md)
- [Specification](2026-12-02-EcoServe-SPEC.md)
- [QA montage](output/qa/ecoserve-montage.png)

Build only EcoServe without rebuilding Kareto or Research Discussion:

```sh
.venv/bin/python 2026-12-02-meeting/scripts/build.py --only 2026-12-02-EcoServe
```

## Build and QA

Requires `pdflatex` plus Python packages `pymupdf` and `pillow`. From the repository root:

```sh
python3 -m venv .venv
.venv/bin/pip install pymupdf pillow
.venv/bin/python 2026-12-02-meeting/scripts/build.py
.venv/bin/python 2026-12-02-meeting/scripts/validate.py
```

Expected page counts are declared in `deck_manifest.json` (Kareto: 16 + 17; EcoServe: 14 + 23; Research Discussion: 7 + 0). The builder compiles each selected local and extracted ZIP deck twice, checks warnings and page bounds, verifies internal PDF links, exports only declared figure dependencies, compares local and packaged text / rendered pixels, refreshes that deck’s PNG renders, and updates `output/qa/validation.json` and `validation.md`. Use `build.py --only <manifest-key>` to build one deck.

Use `build.py --preserve-paper-review` when rebuilding only the discussion: it snapshots the existing review PDF/ZIP in a temporary directory and requires text, rendered-pixel, link and ZIP-payload equivalence. The option is task-specific; ordinary builds still permit future authorized Paper Review edits. Equivalent PDF/ZIP outputs retain their original bytes.

## QA status

Build and visual QA are recorded in [validation.md](output/qa/validation.md). Full-size page renders are in `output/qa/pages/`; montage files are for fast review, while individual renders were inspected for title fit, diagram clipping, figure readability, and footer numbering. The EcoServe 37-page deck was inspected at full render resolution; its montage is available for quick review. The small source/disclaimer lines below the content-page takeaways were subsequently removed at the user’s request; supporting evidence remains in the SPEC and Evidence Register. The 33-page Paper Review is checked against its pre-change PDF for identical text, rendered pixels and internal links; its source, evidence, manifest entry, figures, PDF and ZIP are preserved.

## Known limits and unresolved checks

- Kareto is described as an arXiv preprint; no conference venue is claimed.
- Supplied validation art is named Figure 17, while current arXiv HTML calls the corresponding validation result Figure 19; the v1 PDF page needs a final cross-check.
- Exact GPU model/count and tensor / pipeline parallel configuration for the emulated evaluation are not inferred from the cloud instance name.
- Kareto validates performance metrics on selected GPU-only, GPU+DRAM, and GPU+disk configurations; the reported maxima are not energy, power, carbon, or TPOT validation.
- GreenCache already includes carbon-aware sizing and Least Carbon Savings replacement; its paper uses typical DRAM/SSD specification power rather than activity-aware storage energy measurements.
- LLMServingSim 2.0 is a candidate serving simulator; its selection remains open. A storage idle-power field does not establish SSD KV restore timing, migration, or read/write contention support.
- Phase-specific GPU energy, storage-transfer calibration, restore-vs-recompute break-even points, and the proposed research novelty all require measurement and literature validation.
- The current proposal focuses on one server and HBM–DRAM–SSD. HBF is outside scope.

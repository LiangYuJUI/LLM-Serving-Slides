# 2026-12-08 LLM Serving Research Meeting

Twenty-page English overview of research motivations for carbon-aware, multi-model, single-rack LLM serving, the M1 workload-benchmark selection, and the initial experimental design. Slides 11, 14, 16, 17, and 19 use hypothetical numbers and are labeled as illustrative, not measured. The deck has no backup slides. Only M1 is marked `This Week's Focus`.

The current setting is multi-node serving on one rack, with homogeneous GPUs, fixed but non-uniform DRAM/SSD capacities, and periodic logical allocation of model weights and KV cache. It replaces the December 2 single-node heterogeneous-GPU scope. December 2 files are not modified.

## Slides

1. Cover — Research Motivations for Carbon-Aware Multi-Model LLM Serving
2. Research Motivations — resource demand, modeling granularity, and shared memory (M1–M3)
3. Research Motivations — resource allocation, sustainability, and decision-making (M4–M6)
4. Workload Characterization for Multi-LLM Serving
5. Controlled and Application-Level Workloads
6. Production Traces for Dynamic and Cache-Aware Serving
7. Initial Experimental Roadmap
8. Measurement Setup and Idle Power Baseline
9. DynamoLLM: Workload-aware Energy Optimization
10. DynamoLLM: Heterogeneous Energy–Performance Profiles
11. From GPU Energy to System-level Energy
12. E1: System-level Workload Characterization
13. E2: Model Heterogeneity
14. E2: Illustrative Model Comparison
15. E3: Request Rate Sensitivity
16. E3: Power and Energy under Different Loads
17. E3: SLO-feasible Serving Capacity
18. E4: KV Cache Configuration Sensitivity
19. E4: SLO-constrained Energy Optimization
20. Initial Experiment Matrix and Evaluation Metrics

## Outputs

- [PDF](output/pdf/2026-12-08-Motivation.pdf)
- [LaTeX source](2026-12-08-Motivation.tex) and [experiment frames](experiment-frames.tex)
- [Overleaf ZIP](output/overleaf/Motivation.zip), entry point `main.tex`
- [Specification](2026-12-08-Motivation-SPEC.md)
- [Evidence register](2026-12-08-Motivation-Evidence.md)
- [QA report](output/qa/validation.md)
- [Contact sheet](output/qa/motivation-montage.png)

Full-page renders are in `output/qa/pages/`. Citations stay in the evidence register. Slide footers contain the takeaway and page number only.

## Build

From the repository root:

```sh
.venv/bin/python 2026-12-08-meeting/scripts/build.py
.venv/bin/python 2026-12-08-meeting/scripts/validate.py
```

Requires `pdflatex`, `pymupdf`, and `pillow`. The builder compiles the local source and the extracted ZIP twice, checks that the PDF has exactly 20 16:9 pages, and refreshes the renders.

Slides 9–10 use published DynamoLLM evidence; slide 11 uses a labeled hypothetical energy-accounting example. Slide 12 proposes fixed-resource system-level profiling. The original Table I vector crop is packaged under `figures/`. E1 uses a calibrated common sustainable rate, not a confirmed 2 req/s.

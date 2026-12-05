# 2026-12-08 LLM Serving Research Meeting

Six-page English overview of research motivations for carbon-aware, multi-model, single-rack LLM serving, followed by the M1 workload-benchmark selection. The deck has no backup slides, algorithms, measurements, or system diagram. Only M1 is marked `This Week's Focus`.

The current setting is multi-node serving on one rack, with homogeneous GPUs, fixed but non-uniform DRAM/SSD capacities, and periodic logical allocation of model weights and KV cache. It replaces the December 2 single-node heterogeneous-GPU scope. December 2 files are not modified.

## Slides

1. Cover — Research Motivations for Carbon-Aware Multi-Model LLM Serving
2. Research Motivations — resource demand, modeling granularity, and shared memory (M1–M3)
3. Research Motivations — resource allocation, sustainability, and decision-making (M4–M6)
4. Workload Characterization for Multi-LLM Serving
5. Controlled and Application-Level Workloads
6. Production Traces for Dynamic and Cache-Aware Serving

## Outputs

- [PDF](output/pdf/2026-12-08-Motivation.pdf)
- [LaTeX source](2026-12-08-Motivation.tex)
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

Requires `pdflatex`, `pymupdf`, and `pillow`. The builder compiles the local source and the extracted ZIP twice, checks that the PDF has exactly six 16:9 pages, and refreshes the renders.

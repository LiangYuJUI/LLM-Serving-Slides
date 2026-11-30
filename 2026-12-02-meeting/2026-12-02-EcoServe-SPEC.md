# EcoServe Paper Review — Deck Specification

**Meeting:** 2 December 2026
**Paper:** Yueying Li et al., *EcoServe: Designing Carbon-Aware AI Inference Systems*, arXiv:2502.05043v2, 15 March 2025.
**Source PDF:** <https://arxiv.org/pdf/2502.05043v2>

## Audience and purpose

An English 16:9 Beamer review for a research advisor. The deck has 8 main slides (including the cover) and 29 supplementary slides (37 pages total). Main 05 consolidates the four EcoServe strategies; the detailed evidence stays in strategy-specific appendix pages.

## Main 05: EcoServe: 4R Optimization Strategies

Subtitle: “Reduce total carbon through workload-aware resource allocation and hardware provisioning.” A consistent 2 × 2 grid presents Reuse / Rightsize / Reduce / Recycle. Each block identifies its optimization layer, method, carbon benefit and relevant caveat. Reuse shows eligible offline CPU decoding; Rightsize gives the Gemma-27B low-request-rate example; Reduce shows a conceptual physical-capacity reduction without invented capacity values; Recycle shows the modeled host/GPU lifetime scenario. Main 05 retains one direct link to the Reuse detail on B20; other strategy evidence remains in the backup section. The takeaway states that the four strategies optimize carbon across system layers and timescales.

## Main slide order

1. Cover and source identity
2. Motivation and key observations
3. Operational and embodied carbon model
4. EcoServe system architecture and resource allocation
5. EcoServe 4R optimization strategies
6. Periodic ILP-based resource allocation
7. Runtime resource management
8. Implementation and simulator

The former slides 4–6 (GPU/host footprint, grid-carbon scenarios and offline CPU demand) are supplementary B24–B26. The former slides 12–14 (end-to-end evaluation, sensitivity results and research-gap interpretation) are supplementary B27–B29. Experimental results stay out of the main presentation.

## Strategy backup map

| Strategy | Backup slides | Evidence retained |
|---|---|---|
| Reuse | B06–B08, B16, B20 | Roofline, CPU tiling, offline demand, performance/carbon trade-offs, GPU-prefill/KV-transfer/CPU-decode path and maximum batch setup |
| Rightsize | B09–B10, B17 | Figure 12 heatmaps, tensor parallelism, Figure 20 results and workload conditions |
| Reduce | B18 | DRAM/SSD equations and minima, prefix reuse-distance profiling, the 36% configuration-specific embodied share, ~2.8 W/TB SSD idle estimate, and physical provisioning versus runtime KV allocation |
| Recycle | B11, B19 | Figures 13–14 reliability context, Figure 21, lifetime assumptions, modeled ten-year result and embodied/operational trade-offs |

All strategy backups return to Main 05. Architecture backup B12 returns to Main 04. Main 06 retains one direct link to the full ILP formulation on B21. B22 contains workload slicing and phase-load estimation, and B23 contains runtime scheduling inputs. The supplemental pages B24–B29 return to the closest related main slide. Navigation buttons are limited to one per slide, placed just above the page number; backup returns use semantic anchors.

## Scientific boundaries

Energy, power, economic cost, operational carbon and allocated embodied carbon are distinct. The Reuse block refers only to eligible offline workloads; CPU decoding may be less energy-efficient and can be beneficial through avoided GPU provisioning. The Rightsize allocations are a Gemma-27B low-request-rate example, not fixed assignment rules. Reduce is physical host-capacity planning, not runtime KV-quota adjustment; its diagram is conceptual and contains no invented quantities. Recycle lifetimes are a modeled scenario, not universal replacement intervals. The 16% result is modeled over ten years, not field deployment.

## Design and navigation

Keep the current Madrid theme, palette, type, margins, footer, takeaway and button language. Main numbering is Main 01 / 08 through Main 08 / 08; supplementary numbering is B01–B29. Figure assets retain their proportions. The Overleaf ZIP is standalone and contains only manifest-declared assets.

## Outputs

- `2026-12-02-EcoServe.tex`
- `2026-12-02-EcoServe-Evidence.md`
- `output/pdf/2026-12-02-EcoServe.pdf`
- `output/overleaf/EcoServe.zip`
- `output/qa/ecoserve-montage.png` and all 37 full-page renders

Build with `.venv/bin/python 2026-12-02-meeting/scripts/build.py --only 2026-12-02-EcoServe`; validate with `.venv/bin/python 2026-12-02-meeting/scripts/validate.py`.

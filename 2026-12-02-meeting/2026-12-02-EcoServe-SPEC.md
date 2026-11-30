# EcoServe Paper Review — Deck Specification

**Meeting:** 2 December 2026
**Paper:** Yueying Li et al., *EcoServe: Designing Carbon-Aware AI Inference Systems*, arXiv:2502.05043v2, 15 March 2025.
**Source PDF:** <https://arxiv.org/pdf/2502.05043v2>

## Audience and purpose

An English 16:9 Beamer review for a research advisor. The 16 main slides (including the cover) explain the motivation, component carbon model, four EcoServe strategies, implementation, evaluation, and a carefully qualified connection to a proposed dynamic KV cache research direction. Seventeen appendix slides preserve source figures and configuration details.

## Design and navigation

Follow the 2 December Kareto deck: Madrid, the same ink/muted/teal palette, typography, margins, footer and takeaways. Main slide numbers are Main 01 / 16 through Main 16 / 16; appendix pages are B01–B17. Main slides link to relevant backup details, and every backup returns to its related main slide. Paper figures retain their aspect ratio. Main pages use caption-free assets; backups use captioned assets.

## Content map

| Main | Topic | Supporting backups |
|---:|---|---|
| 01 | Cover and source identity | — |
| 02 | Motivation and observations | — |
| 03 | Operational and embodied carbon model | B01–B02 |
| 04 | GPU and host footprints | B03–B04 |
| 05 | Grid carbon intensity | B05 |
| 06 | CPU utilization and offline demand | B08 |
| 07 | Four EcoServe strategies | B12 |
| 08 | CPU reuse | B06–B08, B16 |
| 09 | Heterogeneous GPU rightsizing | B09–B10, B17 |
| 10 | Physical DRAM / SSD provisioning | B01, B12 |
| 11 | Asymmetric replacement schedules | B11 |
| 12 | ILP and runtime allocation | B12 |
| 13 | Implementation and simulator | B13 |
| 14 | End-to-end evaluation | B14 |
| 15 | Carbon intensity, workload and scale | B15 |
| 16 | Qualified research gap | — |

## Scientific boundaries

Energy, power, economic cost, operational carbon and allocated embodied carbon are distinct quantities. Figure 1's TDP comparison is a proxy under a stated utilization and grid-intensity assumption, not measured operational emissions. Reduce primarily changes physical hardware capacity; EcoServe as a whole also performs runtime scheduling and resource allocation. The paper's memory allocation variable should not be described as a per-GPU KV cache quota. Iso-power evaluation does not demonstrate an explicit runtime node-level power cap. Fixed-hardware cache resizing does not undo manufacturing emissions already incurred. The proposed research gap is a hypothesis for related-work validation, not an established novelty claim.

## Outputs

- `2026-12-02-EcoServe.tex`
- `2026-12-02-EcoServe-Evidence.md`
- `output/pdf/2026-12-02-EcoServe.pdf`
- `output/overleaf/EcoServe.zip` (standalone `main.tex` entry point)
- `output/qa/ecoserve-montage.png` and `output/qa/pages/ecoserve-01.png` through `ecoserve-33.png`

Build only this deck with `.venv/bin/python 2026-12-02-meeting/scripts/build.py --only 2026-12-02-EcoServe`; run manifest validation with `.venv/bin/python 2026-12-02-meeting/scripts/validate.py`.

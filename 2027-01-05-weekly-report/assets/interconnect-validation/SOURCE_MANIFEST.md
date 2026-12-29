# Slide asset source manifest

These files support rebuilding the 2027-01-05 weekly report.

## Provenance

- Third-party originals: `third_party/llmservingsim-interconnect-validation/`
- Repository: https://github.com/LiangYuJUI/llmservingsim-research.git
- Pinned merge commit: `df05036fbcd522b4853a2879a07e057fa252ebe6`
- Original interconnect validation commit: `bcb761ab706e6623ae3d8ff74aa847e95f9b9cd6`
- Original experiment base commit: `f487ea2f11c01ccd422d248e01336ffd527fc88b`
- ASTRA-Sim: `df1bdba4d4a09deb3f1dd6738d17a9ab86ae9ba6`
- Analytical backend: `5dc02322f04ac42fcfbb5304d5f7f2fa20d25e3e`

`data/` contains unmodified copies of the 23 summary files. `figures/` contains unmodified copies of the 11 original research figures in PNG, SVG, and PDF. Derived slide figures are compiled from `../../figures/*.tex` and copied here after a successful build. Original third-party files are not overwritten.

Experiment runs used commit `f487ea2`. They were not re-executed on merge commit `df05036`.

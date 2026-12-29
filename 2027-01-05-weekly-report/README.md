# 2027-01-05 Weekly Research Report

English Beamer deck on LLMServingSim intra-rack and inter-node interconnect modeling. The scientific conclusion is that LLMServingSim can estimate communication cost with configurable analytical links, but it does not natively simulate PCIe, NVLink, NVSwitch, InfiniBand, Ethernet, or RoCE / RDMA protocols. Physical node placement does not by itself change network cost, and the current P/D SEND path stops at a prefill virtual rank rather than a remote decode GPU.

## Research objective

Answer which GPU, node, and rack interconnects LLMServingSim can model, and whether bandwidth, latency, topology, and KV transfer can be used in a serving digital twin.

## Slides

1. Cover — LLMServingSim: Intra-Rack and Inter-Node Interconnect Modeling
2. Report Agenda
3. Intra-Rack Interconnect Architecture
4. LLMServingSim Interconnect Modeling Capabilities
5. Intra-Node GPU Communication
6. Inter-Node GPU Rank Mapping
7. Inter-Node Bandwidth and Latency
8. Physical GPU Placement Sensitivity
9. KV Cache Transfer Path
10. KV Payload and Placement Comparison
11. Network Topology and Rack-Level Support
12. Digital Twin Research Implications
13. Appendix A: Network Energy Modeling
14. Appendix B: Experimental Validation Summary
15. Appendix C: Unsupported Cases

## Provenance

- Research repository: https://github.com/LiangYuJUI/llmservingsim-research.git
- Pinned merge commit: `df05036fbcd522b4853a2879a07e057fa252ebe6`
- Original interconnect validation commit: `bcb761ab706e6623ae3d8ff74aa847e95f9b9cd6`
- Original experiment base commit: `f487ea2f11c01ccd422d248e01336ffd527fc88b`
- ASTRA-Sim: `df1bdba4d4a09deb3f1dd6738d17a9ab86ae9ba6`
- Analytical backend: `5dc02322f04ac42fcfbb5304d5f7f2fa20d25e3e`
- Third-party assets: `../third_party/llmservingsim-interconnect-validation/`
- Source mapping: `evidence/source-mapping.md`
- Numerical checks: `evidence/numerical-validation.md`

Experiment runs used commit `f487ea2`. They were not re-executed on the Mac or on merge commit `df05036`. Hardware names on the slides are analytical equivalents. Simulated protocol: none.

## Build

From the repository root, with the existing virtualenv (PyMuPDF and Pillow):

```sh
.venv/bin/python 2027-01-05-weekly-report/scripts/build.py
.venv/bin/python 2027-01-05-weekly-report/scripts/validate.py
```

The build script compiles the vector figures, runs `pdflatex` twice, rejects overfull boxes, writes the PDF to `output/pdf/`, and refreshes `output/qa/pages/` and `output/qa/montage.png`.

## Outputs

- PDF: `output/pdf/2027-01-05-Weekly-Research-Report.pdf`
- QA pages: `output/qa/pages/slide-01.png` … `slide-15.png`
- Montage: `output/qa/montage.png`
- Validation: `output/qa/validation.md`
- Visual QA: `evidence/visual-qa.md`
- Derived figures: `assets/interconnect-validation/figures/`

Local preview after building:

```sh
open 2027-01-05-weekly-report/output/pdf/2027-01-05-Weekly-Research-Report.pdf
```

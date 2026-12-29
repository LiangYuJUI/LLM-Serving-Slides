# 2027-01-05 Weekly Research Report

Concise 4-slide English Beamer deck on LLMServingSim analytical GPU interconnect modeling and KV cache transfer timing validation.

## Research objective

Show clearly and concisely:
1. How LLMServingSim models intra-node and inter-node GPU communication using configurable analytical links.
2. Whether configured bandwidth and latency directly govern simulated KV cache transfer time.
3. How compute–communication overlap determines when KV cache transfer cost impacts TTFT.

## Slides

1. Cover — LLMServingSim: Intra-Rack and Inter-Node Interconnect Modeling
2. Intra-Rack Interconnect Architecture
3. KV Cache Transfer Validation
4. Impact of KV Cache Transfer on TTFT

## Provenance

- Research repository: https://github.com/LiangYuJUI/llmservingsim-research.git (`research-main`)
- Pinned KV transfer timing validation commit: `dc72775fd82926256a1a70526083918eb40962d6`
- Experiment directory: `experiments/kv_transfer_timing_validation/`
- Recorded simulator base commit: `df05036fbcd522b4853a2879a07e057fa252ebe6`
- ASTRA-Sim: `df1bdba4d4a09deb3f1dd6738d17a9ab86ae9ba6`
- Analytical backend: `5dc02322f04ac42fcfbb5304d5f7f2fa20d25e3e`
- Third-party KV timing assets: `../third_party/llmservingsim-kv-transfer-timing-validation/`
- Third-party interconnect audit assets (archived): `../third_party/llmservingsim-interconnect-validation/`
- Source mapping: `evidence/source-mapping.md`
- Numerical checks: `evidence/numerical-validation.md`

## Build

From the repository root, with the existing virtualenv (PyMuPDF and Pillow):

```sh
.venv/bin/python 2027-01-05-weekly-report/scripts/build.py
.venv/bin/python 2027-01-05-weekly-report/scripts/validate.py
```

The build script compiles the vector figures, runs `pdflatex` twice, rejects overfull boxes, writes the PDF to `output/pdf/`, and refreshes `output/qa/pages/` and `output/qa/montage.png`.

## Outputs

- PDF: `output/pdf/2027-01-05-Weekly-Research-Report.pdf`
- QA pages: `output/qa/pages/slide-01.png` … `slide-04.png`
- Montage: `output/qa/montage.png`
- Validation: `output/qa/validation.md`
- Visual QA: `evidence/visual-qa.md`

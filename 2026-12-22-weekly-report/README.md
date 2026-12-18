# 2026-12-22 Weekly Research Report

Eighteen-slide English Beamer deck on workload characterization for energy-aware LLM serving. The evidence is DynamoLLM Tables I–III and the seven paper figures in `figures/`. Conceptual diagrams are labeled as such. Historical meeting decks are unchanged.

## Slides

1. Title — Workload Characterization for Energy-Aware LLM Serving
2. Types of LLM Serving Workloads — synthetic, application-driven, and production trace-driven
3. DynamoLLM: Energy across Request Types — Table I, Wh, row minima highlighted. Upper right links to the request-class supplement.
4. DynamoLLM: Prompt-Token Load — Table II and L_prompt = λ × E[ISL]
5. DynamoLLM: Model Architecture — Table III, dense and MoE tags in paper order
6. DynamoLLM: Production Request Traces — published Figure 2
7. DynamoLLM: Load Swings and Energy — published Figure 14
8. WAGES: SM Allocation and Latency — published Figure 1
9. WAGES: Illustrative SM Sharing — 20/40/40 example, not a measurement
10. WAGES: Frequency and Input Length — published Figure 2
11. Festina: Energy Sweet Spots — published Figure 3
12. Festina: One Shared GPU Frequency — conceptual shared-clock diagram
13. WAGES: Workload Design — Azure-Chat scales and W1–W4
14. Festina: Workload Design — Poisson RPS grid and ShareGPT length scaling
15. Workload Design Comparison
16. Festina: LLM Count and Request Rate — published Figure 10
17. Festina: Input and Output Scaling — published Figure 13
18. DynamoLLM: Request Classes — supplement. Nine classes and the category thresholds. Linked from slide 3.

## Build

From the repository root, with the existing virtualenv (PyMuPDF and Pillow):

```sh
.venv/bin/python 2026-12-22-weekly-report/scripts/build.py
```

The script runs `pdflatex` twice, rejects overfull boxes, writes the PDF to `output/pdf/`, and refreshes `output/qa/pages/`.

Manual compile, from this directory:

```sh
pdflatex -interaction=nonstopmode -halt-on-error -output-directory=output/build 2026-12-22-Weekly-Research-Report.tex
pdflatex -interaction=nonstopmode -halt-on-error -output-directory=output/build 2026-12-22-Weekly-Research-Report.tex
```

Image paths are relative to this directory. No shell escape is required.

## How the slides differ from the original notes

The Notion HTML and the uncaptioned figure folder are not in this repository. The deck uses the copies in `figures/`.

- The eight HTML pages are reflowed into the research slides, and one introductory slide classifies the three workload types. Dense tables and original figures each get a full 16:9 frame.
- DynamoLLM Tables I–III are LaTeX tables. Values are the supplied watt-hour numbers. A dash is an SLO-infeasible cell, not 0 Wh. The minimum feasible cell in each row is highlighted.
- Schematic redraws are replaced by the local paper crops: DynamoLLM Figures 2 and 14, WAGES Figures 1 and 2, and Festina Figures 3, 10, and 13.
- WAGES Figure 1 keeps the three input lengths and the SLO marks. The HTML schematic had collapsed that figure to one pair of curves.
- WAGES Figure 2 keeps the measured energy-versus-clock curves. The similarity of sweet spots is stated for Gemma3-27B on an H100 at 1,024, 4,096, and 8,192 tokens.
- Festina Figure 3 replaces the six schematic curves. The slide uses the workload axes printed on the figure: prefill batch 128 with sequence 128 or 512, and decode inputs of 1,024 or 4,096 with output 128.
- The SM-sharing picture and the shared-frequency picture are TikZ diagrams. Percentages and dot positions are illustrative. They are not readings of the experimental figures.
- The HTML summary of DynamoLLM Figure 14 (47% Conversation, 56% Coding versus SinglePool) is labeled as that summary. The slide shows the original six-policy bars.
- Festina Figure 13 prints the ShareGPT length variants as ShartGPT. The surrounding text uses ShareGPT and notes the figure's spelling.
- The WAGES–Festina comparison covers request arrivals, model diversity, load intensity, token lengths, realism, and which knobs move independently.

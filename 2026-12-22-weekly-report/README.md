# 2026-12-22 Weekly Research Report

Thirty-three-slide English Beamer deck on workload characterization for energy-aware LLM serving, followed by paper discussions on GitHub Copilot agentic traces and KVFlow. The evidence is DynamoLLM Tables I–III, the seven workload paper figures in `figures/`, the Copilot trace figures in `figures/05-Simulation-and-Digital-Twin/`, and the KVFlow figures in `figures/KVFlow-Efficient-Prefix-Caching-MultiAgent-Workflows/`. Conceptual diagrams are labeled as such. Historical meeting decks are unchanged.

## Slides

1. Cover — Agentic Workload Characterization for Energy-Aware LLM Serving
2. Paper Discussion cover — Agentic Coding in the Wild: Characterizing GitHub Copilot Traces at Production Scale.
3. Production Agentic Workload — TikZ Session/Turn hierarchy.
4. Public Trace: Recorded vs. Missing Data — schema hierarchy and released metadata.
5. Trace Reconstruction for Prefix Cache Replay — illustrative synthetic prefixes, replay rules, and experiment controls.
6. Workload Characteristics — Figure 13.
7. KV Cache Lifecycle and Idle Time — Figures 18 and 31; Table 8.
8. Types of LLM Serving Workloads — synthetic, application-driven, and production trace-driven
9. DynamoLLM: Energy across Request Types — Table I, Wh, row minima highlighted. Upper right links to the request-class supplement (slide 22).
10. DynamoLLM: Prompt-Token Load — Table II and L_prompt = λ × E[ISL]
11. DynamoLLM: Model Architecture — Table III, dense and MoE tags in paper order
12. DynamoLLM: Production Request Traces — published Figure 2
13. DynamoLLM: Energy Reduction — published Figure 14
14. WAGES: SM Allocation and Latency — published Figure 1
15. WAGES: Illustrative SM Sharing — 20/40/40 example, not a measurement
16. WAGES: Frequency and Input Length — published Figure 2
17. Festina: Energy Sweet Spots — published Figure 3
18. Festina: One Shared GPU Frequency — conceptual shared-clock diagram
19. WAGES: Workload Design — Azure-Chat scales and W1–W4
20. Festina: Workload Design — Poisson RPS grid and ShareGPT length scaling
21. Workload Design Comparison
22. DynamoLLM: Request Classes — supplement linked from slide 9.
23. Idle-Aware KV Cache Management — TikZ LRI mechanism.
24. DRAM Offloading Evaluation — Figure 35, Figure 36(d), Table 12.
25. SSD Tier Evaluation and Research Implications — Figure 37.
26. Paper Discussion cover — KVFlow: Efficient Prefix Caching for Accelerating LLM-Based Multi-Agent Workflows.
27. KVFlow: Paper Overview — Zaifeng Pan et al. (arXiv:2507.07400, SGLang v0.4.4); end-to-end agentic workflow latency objective.
28. Why LRU Fails in Agentic Workflows — Figure 1.
29. Workflow-Aware KV Cache Eviction — STE-to-Radix-Tree KV-node eviction priority assignment and Figure 3(b).
30. Workflow-Aware KV Cache Management — Steps-to-Execution (STE), proactive prefetching, and Figure 4.
31. Experimental Setup and Storage Hierarchy — A10G/H100 hardware, SGLang/HiCache/KVFlow baselines, HBM–DRAM hierarchy, and Figure 2(b) latency numbers.
32. Workload Sources and Construction — Synthetic vs. PEER-style workloads and references.
33. Future-Aware KV Cache Management — KVFlow vs. Copilot Trace / LRI comparison and research opportunity.

The Copilot workload characterization (slides 2–7) is in `frames-agents-in-the-wild.tex`, GPU energy characterization (slides 8–22) is in `frames-workload-types.tex` / `frames-dynamollm.tex` / `frames-wages-festina.tex`, LRI evaluation (slides 23–25) is in `frames-lri.tex`, and KVFlow discussion (slides 26–33) is in `frames-kvflow.tex`. An unchanged backup of the original 25-page PDF is kept at `output/backup/2026-12-22-Weekly-Research-Report-original-25p.pdf`.

Verified against arXiv:2608.00101v2 (20 November 2026), Sections 3–4, 7, 9 and Appendix C. The revised arXiv title is *Agentic Coding in the Wild: Characterizing GitHub Copilot Traces at Production Scale*. Figure 31(b) aggregates user idle time per Session; Table 8 measures individual resource-idle intervals. GPU replay uses synthetic tokens with real token counts and Session prefix relationships, without original prompt text. The official dataset card confirms 301,026 Sessions, 1,189,581 Turns, 9,310,255 LLM Calls and 37 anonymous labels. The public June 1–7 release differs from the June 8–14 week-long evaluation. Slides 19–20 distinguish recorded counts from synthetic Token IDs and configured models/hardware; reconstructed prefix hits are not guaranteed to match production. Sources: [schema](https://github.com/Azure/AzurePublicDataset/blob/master/analysis/GitHubCopilotCodingAgents/schema.json), [dataset card](https://github.com/Azure/AzurePublicDataset/blob/master/analysis/GitHubCopilotCodingAgents/DATASET_CARD.md), and paper Appendix C.2–C.3.

Local preview after building (from repository root):

```sh
open 2026-12-22-weekly-report/output/pdf/2026-12-22-Weekly-Research-Report.pdf
```

Go to page 17. This Beamer project has no browser application or local route. Rendered previews are `output/qa/pages/slide-17.png` through `slide-25.png`.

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

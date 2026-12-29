# Visual QA — 2027-01-05 weekly research report

PDF: `output/pdf/2027-01-05-Weekly-Research-Report.pdf`  
Rendered pages: `output/qa/pages/slide-01.png` … `slide-15.png`  
Build: `scripts/build.py` PASS, 15 pages, no overfull boxes  
Validation: `scripts/validate.py` PASS

## Page-by-page

| Page | Title | Result |
|---|---|---|
| 1 | Cover | Title, date, advisor, and footer are intact. |
| 2 | Report Agenda | Four research questions are readable. Provenance note is present. |
| 3 | Intra-Rack Interconnect Architecture | NIC, switch, and cross-rack path are dashed and marked conceptual. Labels no longer overlap. |
| 4 | LLMServingSim Interconnect Modeling Capabilities | Native = No for all six interconnects. `simulated protocol: none` is visible. |
| 5 | Intra-Node GPU Communication | Bandwidth chart, 41.5%, 8.4%, latency TPOT, and TP1 negative control are readable. |
| 6 | Inter-Node GPU Rank Mapping | Dimension 0 and dimension 1 arrows are distinct. Simulated protocol: none. |
| 7 | Inter-Node Bandwidth and Latency | TTFT table and 25.9% highlight match CSV. EP is AllGather + ReduceScatter, not ALLTOALL. |
| 8 | Physical GPU Placement Sensitivity | Both uniform-link bars are 80.262 ms. Hierarchical bar is 114.056 ms. |
| 9 | KV Cache Transfer Path | Observed SEND ends at Virtual Rank 1. Decode Rank 2 has no KV RECV. |
| 10 | KV Payload and Placement Comparison | Payload table is labeled logical. Both placements show TTFT 398.043 ms. TTFT is not called KV transfer latency. |
| 11 | Network Topology and Rack-Level Support | Cycle counts are labeled ASTRA-Sim standalone. Frontend remains FullyConnected. |
| 12 | Digital Twin Research Implications | Proposed hardware-profile fields are marked as future extensions. |
| 13 | Appendix A: Network Energy Modeling | Coefficients and axis labels are marked synthetic. No native protocol power claim. |
| 14 | Appendix B: Experimental Validation Summary | 77 / 76 / 1, 53 standalone, and 4 congestion records stay separate. |
| 15 | Appendix C: Unsupported Cases | RTX4090 TP2, cross-node TP, ns-3, and multi-rack serving remain failed or blocked. |

## Corrections made during QA

- Split the original inter-node and KV slides so mapping, sweeps, and the SEND path remain readable.
- Removed overfull frames on intra-node, inter-node, placement, and topology slides.
- Redrew the rack figure so Rack / Node / GPU / NIC labels no longer collide.
- Shortened energy-chart axis labels and mapped them back to the CSV case IDs.
- Kept observation boxes, footers, and page numbers fully visible on every page.

## Remaining notes

- Architecture labels are compact on the 16:9 slide, but they remain legible and unclipped.
- Slide 10 and the appendix pages have unused lower space; this does not hide required numbers or observations.

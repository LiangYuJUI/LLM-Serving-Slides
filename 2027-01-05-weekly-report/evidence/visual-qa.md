# Visual QA — 2027-01-05 weekly research report

PDF: `output/pdf/2027-01-05-Weekly-Research-Report.pdf`  
Rendered pages: `output/qa/pages/slide-01.png` … `slide-04.png`  
Build: `scripts/build.py` PASS, 4 pages, no overfull boxes  
Validation: `scripts/validate.py` PASS  
Pinned KV research commit: `dc72775fd82926256a1a70526083918eb40962d6`

## Page-by-page

| Page | Title | Result |
|---|---|---|
| 1 | Cover | Title, author, advisor, date, and `1 / 4` footer are intact and unchanged. |
| 2 | Intra-Rack Interconnect Architecture | Rack 0 / Node 0–1 / GPU 0–3 diagram, bandwidth/latency labels, Note box, and `2 / 4` footer are intact and unchanged. |
| 3 | KV Cache Transfer Validation | Single-node P/D dashed handoff diagram, compact 4-item config strip, CSV-verified 4-row results table, single-hop analytical formula card, virtual-rank Note, Observation box, and `dc72775` Source footer are clean with zero overlap. |
| 4 | Impact of KV Cache Transfer on TTFT | Widened dual conceptual timelines share a consistent time scale and legend (`100% overlap` vs `Partial overlap` + `Transfer Tail`), with no label collisions; 4-row table highlights `1 GiB/s` cleanly (`Fixed link latency: 500 ns`), followed by scoped Observation and `dc72775` Source footer. |

## Corrections made during QA

- Reduced Slide 4 timeline height slightly to eliminate a `0.86 pt` overfull vbox on initial build.
- Widened `figures/kv-overlap-timeline.tex` so `Transfer Tail`, `TTFT`, and the `Partial overlap` badge sit in non-overlapping horizontal zones and eliminated a slight overlap between the final two green blocks in Timeline 1.
- Adjusted Slide 4 table column spec (`rrrr`) so the highlighted `1 GiB/s` row forms one continuous flush band matching `\toprule` and `\bottomrule`.

# Visual review — E1 redesign

Reviewed all final 2× page renders, `pages/motivation-01.png` through `pages/motivation-20.png`, on December 6, 2026. Final deck: 20 pages, 16:9. No overlapping text, clipped tables, off-page labels, or footer collisions observed.

- Pages 1–8: original layout/content preserved; only total numbering changes.
- Page 9: two methodology panels feed profiling and dynamic configuration. Table I mapping is highlighted; Tables II/III map to E3/E2.
- Page 10: full vector Table I has readable row labels, TP/frequency headers, all nine rows, twelve configuration columns and gray SLO-infeasible cells. Both observation cards fit. Published Evidence is explicit; setup and within-row interpretation remain in the body.
- Page 11: both measurement boundaries and knob sets are visible. Illustrative Example — Not Measured Data is prominent. All five legend components remain on one line. Totals 980/1,030 J and changes −25%/+5.1% agree with the component values. This is a possible reversal, not an empirical claim about reuse.
- Page 12: proposed workloads, fixed-resource controls, pipeline, three output categories, and comparison strip fit above the footer. No assumed sustainable 2 req/s. E4 is the later quota sweep.
- Pages 13–14: E2 tables and hypothetical model charts remain unchanged.
- Pages 15–17: E3 controls, tested-rate axes, power/throughput/energy relationship and SLO feasibility remain unchanged.
- Pages 18–19: E4 configurations C0–C6, heatmap values and feasible minima remain unchanged.
- Page 20: 72-run matrix and evaluation metrics remain unchanged.
- Footers contain takeaways and correct n/20 numbering, without source URLs/citations. No PDF link annotations or manual navigation targets require retargeting.

`preservation.json` records pixel-identical bodies for original pages 1–8 → 1–8 and 11–18 → 13–20, excluding only the bottom 16-point numbering/footer band. The source from the E2 frame through the final frame is byte-identical to the pre-edit working-tree version. The pre-edit deck was already an uncommitted 18-page working tree, not the six-page committed version.

The local and extracted Overleaf PDFs were each compiled twice, with zero actionable LaTeX warnings and matching text/pixels. Build checks enforce evidence labels on their expected pages, requested Table I values, illustrative totals, numbering, titles, in-page text bounds and no footer citations. Published table alignment was separately verified visually against original PDF page 3, not inferred from text extraction. Section III-C on PDF page 5 confirms the GPU-only boundary. No real benchmark was executed.

# Phase B.5 source-to-slide mapping

Study period: 2026-06-01 to 2026-06-07.

Research repository: https://github.com/LiangYuJUI/llmservingsim-research

Branch: `feature/copilot-2026-seven-day-model-switching`

Commit: `2bc1a6a61e128844f730f59b2f3643d9a47ed032`

Dataset: GitHub Copilot Coding Agent Traces 2026, Azure/AzurePublicDataset.

Slide 8 is the workload-characterization section cover. Slides 9–11 report Phase B.5 values as metric blocks. The original analysis figures remain in the research repository and are not copied into this presentation.

Preferred filtering variant on Slides 01 and 02: exclude `tool-model`. Filtering is a sensitivity analysis and does not imply that excluded Calls have no serving cost.

```text
Slide 01:
  weekly_session_model_diversity.csv
  weekly_turn_model_diversity.csv

Slide 02:
  weekly_switch_boundary_comparison.csv
  switch_by_turn_position.csv

Slide 03:
  weekly_switch_boundary_comparison.csv
  tool_model_label_impact.csv
```

## Slide 01 — Model Selection Stability Across Sessions and Turns

Displayed values, exclude `tool-model`:

- Single-model Sessions: 277,991 / 300,888 = 92.39%
- Single-model Turns: 1,169,735 / 1,182,162 = 98.95%

Sources: `weekly_session_model_diversity.csv`, `weekly_turn_model_diversity.csv`, `phase_b5_summary.json`, `phase_b5_findings.md`.

## Slide 02 — Model Switching Concentrates at Turn Boundaries

Displayed values, exclude `tool-model`:

- Within-Turn: 22,908 / 8,016,776 = 0.2858%, shown as 0.286%
- Across-Turn: 40,549 / 881,147 = 4.6018%, shown as 4.602%
- Switch-rate ratio: 16.10×, shown as 16.1×
- Turn 1 → Turn 2: 11,060 / 153,018 = 7.23%
- Turn 2 → Turn 3: 5,537 / 112,473 = 4.92%
- Later boundaries: 16,784 / 460,414 = 3.65%

Sources: `weekly_switch_boundary_comparison.csv`, `switch_by_turn_position.csv`, `phase_b5_summary.json`, `phase_b5_findings.md`.

## Slide 03 — Impact of Special Model Labels

Displayed values:

- All labels: 205,014 / 8,127,581 = 2.5224%
- Exclude `tool-model`: 22,908 / 8,016,776 = 0.2858%
- Exclude `Model Other`: 182,525 / 8,103,502 = 2.2524%
- Exclude both: 526 / 7,992,749 = 0.0066%
- `tool-model` Calls: 111,315 / 9,310,255 = 1.20%
- Within-Turn switches involving `tool-model`: 182,197 / 205,014 = 88.87%

Sources: `tool_model_label_impact.csv`, `weekly_switch_boundary_comparison.csv`, `phase_b5_summary.json`, `phase_b5_findings.md`.

CSV paths above are relative to `workloads/analysis/copilot_2026/reports/phase_b5/`.

Original research figures, preserved in the research repository and not used on these slides:

- `workloads/analysis/copilot_2026/reports/phase_b5/figures/session_turn_model_diversity.pdf`
- `workloads/analysis/copilot_2026/reports/phase_b5/figures/model_switching_by_boundary.pdf`
- `workloads/analysis/copilot_2026/reports/phase_b5/figures/turn_boundary_switch_position.pdf`
- `workloads/analysis/copilot_2026/reports/phase_b5/figures/tool_model_filtering_effect.pdf`

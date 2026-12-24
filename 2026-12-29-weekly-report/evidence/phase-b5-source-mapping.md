# Phase B.5 source-to-slide mapping

Study period: 2026-06-01 to 2026-06-07.

Research repository: https://github.com/LiangYuJUI/llmservingsim-research

Branch: `feature/copilot-2026-seven-day-model-switching`

Commit: `2bc1a6a61e128844f730f59b2f3643d9a47ed032`

Dataset: GitHub Copilot Coding Agent Traces 2026, Azure/AzurePublicDataset.

The figures are generated from our own statistical analysis of the public dataset. They are not figures copied from the original paper.

Preferred filtering variant on all three slides: exclude `tool-model`. Filtering is a sensitivity analysis.

```text
Slide 01:
  session_turn_model_diversity.pdf

Slide 02:
  model_switching_by_boundary.pdf
  turn_boundary_switch_position.pdf

Slide 03:
  tool_model_filtering_effect.pdf
```

## Slide 01 — Model Selection Stability Across Sessions and Turns

```text
Slide 01:
  session_turn_model_diversity.pdf
```

Original path:

`workloads/analysis/copilot_2026/reports/phase_b5/figures/session_turn_model_diversity.pdf`

Local copy:

`figures/session_turn_model_diversity.pdf`

Displayed values, exclude `tool-model`:

- Non-empty Sessions: 300,888
- Single-model Sessions: 277,991 (92.39%)
- Multi-model Sessions: 22,897 (7.61%)
- Non-empty Turns: 1,182,162
- Single-model Turns: 1,169,735 (98.95%)
- Multi-model Turns: 12,427 (1.05%)

All-label comparison:

- Multi-model Session Rate: 13.23% (39,812 / 301,026)
- Multi-model Turn Rate: 5.06% (59,836 / 1,182,650)

Sources: `weekly_session_model_diversity.csv`, `weekly_turn_model_diversity.csv`, `phase_b5_summary.json`, `phase_b5_findings.md`.

## Slide 02 — Model Switching Concentrates at Turn Boundaries

```text
Slide 02:
  model_switching_by_boundary.pdf
  turn_boundary_switch_position.pdf
```

Original paths:

- `workloads/analysis/copilot_2026/reports/phase_b5/figures/model_switching_by_boundary.pdf`
- `workloads/analysis/copilot_2026/reports/phase_b5/figures/turn_boundary_switch_position.pdf`

Local copies:

- `figures/model_switching_by_boundary.pdf`
- `figures/turn_boundary_switch_position.pdf`

Displayed values, exclude `tool-model`:

- Within-Turn: 22,908 / 8,016,776 = 0.2858%
- Across-Turn: 40,549 / 881,147 = 4.6018%
- Switch-rate ratio: 16.10×
- Fraction of confirmed switches occurring across Turn boundaries: 63.90%
- Turn 1 → Turn 2: 11,060 / 153,018 = 7.23%
- Turn 2 → Turn 3: 5,537 / 112,473 = 4.92%
- Later boundaries: 16,784 / 460,414 = 3.65%

Sources: `weekly_switch_boundary_comparison.csv`, `switch_by_turn_position.csv`, `phase_b5_summary.json`, `phase_b5_findings.md`.

## Slide 03 — Special Model Labels Affect Observed Switching

```text
Slide 03:
  tool_model_filtering_effect.pdf
```

Original path:

`workloads/analysis/copilot_2026/reports/phase_b5/figures/tool_model_filtering_effect.pdf`

Local copy:

`figures/tool_model_filtering_effect.pdf`

Displayed values:

- LLM Calls: 9,310,255
- `tool-model` Calls: 111,315 (1.20%)
- Within-Turn switches involving `tool-model`: 182,197 / 205,014 = 88.87%
- All labels: 205,014 / 8,127,581 = 2.5224%
- Exclude `tool-model`: 22,908 / 8,016,776 = 0.2858%
- Exclude `Model Other`: 182,525 / 8,103,502 = 2.2524%
- Exclude both: 526 / 7,992,749 = 0.0066%

Sources: `tool_model_label_impact.csv`, `weekly_switch_boundary_comparison.csv`, `phase_b5_summary.json`, `phase_b5_findings.md`.

CSV paths above are relative to `workloads/analysis/copilot_2026/reports/phase_b5/`.

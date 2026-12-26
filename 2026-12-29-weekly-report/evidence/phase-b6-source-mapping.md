# Phase B.6 source-to-slide mapping

Study period: 2026-06-01 to 2026-06-07.

Research repository: https://github.com/LiangYuJUI/llmservingsim-research

Branch: `feature/copilot-2026-token-length-model-analysis`

Commit: `cfefbf012e68965fead9c3bf921cee8cecd03732`

Dataset: GitHub Copilot Coding Agent Traces 2026, Azure/AzurePublicDataset.

Slides 12–14 report Phase B.6 values as metric blocks and one compact comparison table. The original analysis figures remain in the research repository and are not copied into this presentation.

Preferred Turn-initial filtering variant: exclude `tool-model`. Filtering is a sensitivity analysis and does not imply that excluded Calls have no serving cost.

These slides report observational associations. They do not identify a production routing rule.

```text
Slide 12:
  token_distribution_summary.csv
  model_cached_uncached_tokens.csv
  phase_b6_summary.json
  phase_b6_findings.md

Slide 13:
  turn_initial_model_length_lift.csv
  turn_initial_model_by_input_bucket.csv
  daily_turn_initial_model_by_input_bucket.csv
  cross_day_turn_initial_consistency.csv
  phase_b6_findings.md

Slide 14:
  model_output_length_distribution.csv
  phase_b6_findings.md
```

## Slide 12 — Token Length Characteristics of Agentic Workloads

Displayed values:

- Sessions: 301,026
- Turns: 1,189,581
- LLM Calls: 9,310,255
- Valid prompt-token records: 9,055,169
- Median prompt tokens: 56,826
- Median uncached prompt tokens: 1,192
- Median completion tokens: 175
- P90 prompt tokens: 135,184
- P90 completion tokens: 1,159
- Aggregate cached fraction: 540,950,119,440 / 631,395,603,592 = 85.68%

`tokens.prompt` is processed prompt length. `tokens.cached` is a reported accounting field, not a measured KV-cache residency rate. The cached fraction is not derived from the medians.

## Slide 13 — Input Length Is Associated with Initial Model Usage

Displayed Turn-initial values, exclude `tool-model`, `first_retained`, fixed input buckets:

- 4K-16K, Model F: 47,453 / 203,955 = 23.27%; baseline 12.34%; lift 1.89
- 256K+, Model G: 2,729 / 11,172 = 24.43%; baseline 4.44%; lift 5.51
- 256K+, Model H: 1,845 / 11,172 = 16.51%; baseline 3.63%; lift 4.55

Cross-day evidence, exclude `tool-model`:

- Model F, 4K-16K: 7 / 7 days above baseline with sufficient daily support. Weekday share 20.87%; weekend share 50.04%.
- Model G, 256K+: above baseline on all seven dates; every daily cell is under-supported.
- Model H, 256K+: above baseline on all seven dates; every daily cell is under-supported.

## Slide 14 — Output Token Length Differs Across Models

Displayed weekly values:

- Model A: 2,373,109 records; median 175; mean 582.0; P90 1,107
- Model F: 830,164 records; median 208; mean 557.4; P90 1,448
- Model H: 429,554 records; median 379; mean 1,127.9; P90 2,581

CSV paths above are relative to `workloads/analysis/copilot_2026/reports/phase_b6/`.

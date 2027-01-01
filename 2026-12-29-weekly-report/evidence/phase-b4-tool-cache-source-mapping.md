# Phase B.4 / B.6 tool-cache source-to-slide mapping

Study period: 2026-06-01 to 2026-06-07.

Research repository: https://github.com/LiangYuJUI/llmservingsim-research

Phase B.4 commit: `12398693d42ee9e5c2f1565d63d25ee60eddeb98`

Phase B.6 commit: `cfefbf012e68965fead9c3bf921cee8cecd03732`

Dataset: GitHub Copilot Coding Agent Traces 2026, Azure/AzurePublicDataset.

Slides 15–16 continue the workload-characterization section after the Phase B.6 token-length slides. The original analysis figures remain in the research repository and are not copied into this presentation.

These slides report observational associations. They do not identify a production routing policy, and they do not treat `tokens.cached` as physical KV-cache residency.

```text
Slide 15:
  phase_b4_findings.md
  weekly_model_tool_request_rate.csv

Slide 16:
  phase_b6_findings.md
  model_cached_uncached_tokens.csv
```

## Slide 15 — Model Usage Is Associated with Tool Types

Displayed values use request-weighted Tool Usage Rate, `P(Tool | Parent Model)`. Lift is that rate divided by the overall Tool baseline. The denominator is all LLM Calls for that Model, not the raw Function Call count.

| Model | Tool | Model LLM Calls | Calls Using Tool | Usage Rate | Baseline | Lift |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Model T | `run_command_in_terminal` | 25,302 | 8,959 | 35.41% | 14.49% | 2.444, shown as 2.44× |
| Model E | `replace_string_in_file` | 767,234 | 128,560 | 16.76% | 8.58% | 1.954, shown as 1.95× |
| Model G | `run_command_in_terminal` | 387,557 | 104,568 | 26.98% | 14.49% | 1.862, shown as 1.86× |
| Model I | `code_search` | 400,350 | 46,043 | 11.50% | 7.33% | 1.569, shown as 1.57× |

Each displayed pair remains above its daily baseline on all seven dates. Presentation rows require at least 100 Model LLM Calls and 100 Tool uses.

Sources: `phase_b4_findings.md`, `phase_b4/weekly_model_tool_request_rate.csv`.

## Slide 16 — Model-Specific Cached and Uncached Token Characteristics

Displayed weekly values, variant `all`:

| Model | Eligible Calls | Cached Fraction | Median Prompt | Median Uncached |
| --- | ---: | ---: | ---: | ---: |
| Model A | 2,373,109 | 86.47% | 59,379 | 1,111 |
| Model G | 383,397 | 81.06% | 83,589 | 2,273 |
| Model H | 429,554 | 88.31% | 84,813 | 1,566 |

Cached Fraction is aggregate `cached_tokens_sum / prompt_tokens_sum`. It is not derived from the medians. Median Uncached Input Tokens is the median of per-Call `tokens.prompt - tokens.cached`.

`tokens.cached` is a reported accounting field. It is not a measured HBM, DRAM, or SSD KV-cache residency rate.

Sources: `phase_b6_findings.md`, `phase_b6/model_cached_uncached_tokens.csv`.

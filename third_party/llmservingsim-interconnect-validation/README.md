# Intra-rack and inter-node interconnect validation

Capability validation of LLMServingSim GPU, node, and rack communication modeling.
This directory does not change simulator communication semantics.

## Reproduce

From the repository root of this worktree:

```bash
.venv/bin/python experiments/interconnect_validation/scripts/run_all.py
.venv/bin/python experiments/interconnect_validation/scripts/run_standalone.py
.venv/bin/python experiments/interconnect_validation/scripts/run_congestion.py
.venv/bin/python experiments/interconnect_validation/scripts/analyze.py
```

One experiment:

```bash
.venv/bin/python experiments/interconnect_validation/scripts/run_all.py --only E01
.venv/bin/python experiments/interconnect_validation/scripts/analyze.py
```

`--only` also accepts a case id such as `E01-HW-PCIE-PEAK`.
If a partial rerun overwrites `results/manifests/serving_runs.json`, rebuild it from `results/raw/*/manifest.json` before archiving.

`--skip-existing` reuses Passed manifests only.

## Layout

- `configs/` generated cluster configs and interconnect profiles
- `workloads/` fixed synthetic traces
- `scripts/` runners and analysis
- `results/summaries/` required CSV datasets
- `results/figures/` PNG, SVG, and PDF figures
- `results/topology/` generated `network.yml` and `system.json`
- `reports/` audit, methodology, results, and weekly slides

Serving uses the congestion-unaware analytical backend. Standalone ASTRA-Sim runs are labeled `ASTRA_SIM_STANDALONE`.

# Implementation Verification — LLMServingSim 2.0 Embodied Carbon Model

本文件記錄透過唯讀方式檢查 `https://github.com/LiangYuJUI/llmservingsim-research.git` 後所確認的實際程式實作、分支合併狀態、設定欄位、輸出格式與測試結果。

檢查日期：2026-12-25（於獨立暫存區進行唯讀 bare clone 與單元測試執行，未對 `llmservingsim-research` 進行任何修改）。

---

## 1. Repository Branch & Merge Status

| Branch / Ref | Commit SHA | Contains `d537a37`? | Role / Relevance |
|---|---|---|---|
| `feature/embodied-carbon-model` | `d537a37cb899421b67c4ad52ff80f7d287b31054` | Yes (origin commit) | Original implementation (`feat: add quota-based DRAM and SSD embodied carbon accounting`, 2026-12-11) |
| `research-main` (`HEAD`) | `f5bfe7304cd9d678465a858c644c33de378884ec` | **Yes (Merged)** | `Merge branch 'feature/embodied-carbon-model' into research-main`; zero code diff vs `d537a37` in carbon files |
| `feature/gpu-energy-model` | `b0c47e2c366beb72d868a1fce43306b8e7639f45` | **Yes** | Contains `7a9f2b0` recording co-execution validation (`single_node_power_carbon.json` + `smoke_pure.jsonl`) |
| `feature/gpu-energy-calibration` | `aa40bbffd628bdd4969b968b42d354db8af1336f` | **Yes** | Branched from GPU energy work; includes embodied carbon module |
| `chore/third-party-research-references` | `db17e0bc8bbfe935172d61e565fdecdc01fbdbd9` | **Yes** | Reference pinning & phase-2 energy plan |
| `feature/rack-hetero-memory` | `652196a7f5631c84773fa13a8733968ad8c20cbf` | **No (Not Merged)** | Active 4-node single-rack heterogeneous DRAM branch used in `2026-12-29-weekly-report` (branched from newer upstream `e0a738e`); contains **no** embodied carbon files |

> **Critical Finding**: Embodied Carbon Model v1.0 **is merged into `research-main`**, but **is NOT yet ported/merged into `feature/rack-hetero-memory`**, which is the branch currently running the 4-node heterogeneous DRAM feasibility experiments.

---

## 2. Actual Source Files & Module Architecture (`d537a37` / `research-main`)

| File Path | Role | Verified Symbols / Interfaces |
|---|---|---|
| `serving/core/embodied_carbon_model.py` (204 lines) | Core accounting model, profile loader, validator, formatter, JSON writer | `EmbodiedCarbonModel`, `load_carbon_profile`, `configure_embodied_carbon`, `resolve_carbon_output`, `format_carbon_summary`, `save_carbon_results`; constants `NS_PER_SECOND = 1_000_000_000`, `SECONDS_PER_YEAR = 365 * 24 * 60 * 60`, `GB_PER_GIB = 2**30 / 10**9`, `DEVICES = ("dram", "ssd")` |
| `serving/core/config_builder.py` (+5 lines) | Parses cluster JSON and constructs `carbon_model` | Calls `configure_embodied_carbon(cluster_config, pim_enabled=...)`; returns `"carbon_model"` and `"carbon_profile_path"` in cluster dict |
| `serving/__main__.py` (+25/-2 lines) | CLI flag, output path safety check, post-run accounting hook | CLI flag `--embodied-carbon-output`; invokes `carbon_model.calculate(current)` only after `backend_exit == 0` and `"All Request Has Been Exited\n" in backend_end` |
| `configs/carbon/ecoserve.json` | EcoServe coefficient profile | `profile_id: "ecoserve"`, `capacity_unit: "GB"`, `dram`: DDR4 `0.29`, 5 yr; `ssd`: `generic_ssd` `0.11`, 5 yr |
| `configs/carbon/greencache.json` | GreenCache sensitivity profile | `profile_id: "greencache"`, `capacity_unit: "GB"`, `dram`: DDR4 `0.06`, 5 yr; `ssd`: `generic_ssd` `0.03`, 5 yr |
| `configs/cluster/dual_node_carbon.json` | 2-node cluster example | 2 nodes × 2 RTXPRO6000 instances (Llama-3.1-8B), `cpu_mem.mem_size: 512` GiB; Node 0: 256 GiB DRAM / 2000 GB SSD; Node 1: 128 GiB DRAM / 4000 GB SSD |
| `docs/research/EMBODIED_CARBON_MODEL.md` | Research design & usage spec | Documents v1.0 accounting formula, unit conventions, example run, validation status, and limitations |
| `tests/test_embodied_carbon_model.py` (165 lines) | Unit test suite (`unittest`) | 8 test methods covering full-lifetime values, GiB→GB conversion, zero quotas/duration, linear scaling, immutability, invalid bounds, PIM refusal, profile path safety, and JSON output |

---

## 3. Verified Configuration, Formula, Units & Output Schema

- **Cluster Configuration Fields**:
  - Top-level opt-in: `"embodied_carbon": {"profile": "ecoserve"}` (or `"greencache"`).
  - Per-node required fields when enabled:
    - `"dram_quota_gib"` (bounded by `cpu_mem.mem_size`, in binary GiB)
    - `"ssd_physical_capacity_gb"` (metadata bound, in decimal GB)
    - `"ssd_quota_gb"` (bounded by `ssd_physical_capacity_gb`, in decimal GB)
  - Explicitly refuses PIM (`cpu_mem.pim_config` or `pim_enabled=True`).
- **Implemented Formula (`EmbodiedCarbonModel.calculate(duration_ns)`)**:
  ```python
  duration_seconds = duration_ns / 1_000_000_000
  dram_quota_gb = dram_quota_gib * (2**30 / 10**9)  # 1.073741824 GB/GiB
  emissions[device] = (
      quota_gb * profile["kg_co2e_per_gb"]
      * (duration_seconds / (365 * 24 * 60 * 60) / profile["lifetime_years"])
      * 1000  # kgCO2e -> gCO2e
  )
  ```
- **Accounting Granularity**: Constant per-node quotas from simulated time `0` to final simulator timestamp `current` (`duration_ns`), summed across nodes via `math.fsum` into `cluster_embodied_carbon_g_co2e` (`dram`, `ssd`, `total`).
- **JSON Output Schema (`schema_version: 1`)**:
  - Top-level keys: `schema_version`, `accounting_method` (`"lifetime_amortized_allocated_capacity_time"`), `scope` (`["dram", "ssd"]`), `profile`, `duration_ns`, `duration_seconds`, `units`, `assumptions`, `nodes[]`, `cluster_embodied_carbon_g_co2e`.
  - Protected write (`open("x")`) refuses overwriting existing files or colliding with simulator inputs/outputs.

---

## 4. Test Execution & Validation Evidence

1. **Unit Tests (Executed Directly on `research-main` `f5bfe73`)**:
   - Command: `python3 -m unittest tests/test_embodied_carbon_model.py -v`
   - Result: **8 / 8 tests PASS** (`0.006 s`):
     - `test_independent_full_lifetime_values_and_units` (verifies 1 GiB DRAM over 5 yr = `311.38512896 gCO2e`, 1000 GB SSD = `110000 gCO2e`)
     - `test_zero_quotas_and_duration`
     - `test_scaling_lifetimes_aggregation_and_profile` (verifies EcoServe & GreenCache profiles, 2× duration/quota/nodes, custom lifetimes)
     - `test_pure_calculation`
     - `test_invalid_node_fields_and_duration`
     - `test_enablement_and_pim`
     - `test_profile_validation_and_safe_loading`
     - `test_output_serialization_and_path_errors`
2. **Co-execution Integration Record (`feature/gpu-energy-model`, commit `7a9f2b0`)**:
   - Recorded in `outputs/gpu-energy-model-validation/README.md` (`configs/cluster/single_node_power_carbon.json` + `workloads/energy/smoke_pure.jsonl`, makespan `45,089,157 ns`, 256 GiB DRAM quota, 2,000 GB SSD quota):
   - Legacy & step backends both reported identical DRAM `2.2794671483945506e-05 gCO2e` and SSD `6.290978272450532e-05 gCO2e`, without adding carbon into operational energy totals.
   - **Important caveat**: Operational GPU energy in that validation run carries `calibration_status: "PLACEHOLDER_UNCALIBRATED"` and `validated_prediction: false` — it is NOT a validated operational energy model.
3. **Full Simulator End-to-End Execution (Not Re-run Locally)**:
   - ASTRA-Sim binary / Docker environment (`servingsim_docker`) was not executed during this slide-deck build; end-to-end simulator traces rely on documented commit evidence in `docs/research/EMBODIED_CARBON_MODEL.md` and commit `7a9f2b0`.

---

## 5. Implemented vs. Proposed Features Matrix

| Capability | Status | Evidence / Notes |
|---|---|---|
| EcoServe & GreenCache JSON carbon profiles (`configs/carbon/`) | **Implemented & Validated** | `d537a37`, `research-main`, unit-tested |
| Per-node DRAM/SSD constant-quota accounting (`EmbodiedCarbonModel`) | **Implemented & Validated** | `d537a37`, 8/8 unit tests pass |
| Cluster-level DRAM + SSD aggregation & JSON ledger (`--embodied-carbon-output`) | **Implemented & Validated** | `d537a37`, unit-tested & co-execution checked in `7a9f2b0` |
| Integration with active 4-node rack branch (`feature/rack-hetero-memory`) | **Not Yet Merged** | Absent from `652196a`; requires rebase/port |
| Active DRAM/SSD quota enforcement in KV cache manager | **Proposed Extension** | Explicitly out of scope in v1.0 (`EMBODIED_CARBON_MODEL.md`) |
| SSD KV cache offloading & I/O latency modeling | **Proposed Extension** | Not supported in LLMServingSim 2.0 |
| Dynamic time-varying quota reallocation ($\sum_k S_{\mathrm{alloc}}(k)\Delta t_k$) | **Proposed Extension** | Documented as follow-on work; v1.0 uses constant `[0, T]` quotas |
| Rack-level joint operational + embodied carbon optimization | **Proposed Extension** | Requires calibrated operational energy model + tier capacity coupling |

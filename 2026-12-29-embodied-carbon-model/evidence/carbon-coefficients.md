# Carbon Coefficients & Numerical Verification

本文件詳列 GreenCache、EcoServe 與 ACT 的 DRAM / SSD Embodied Carbon Coefficients 推導過程、文獻引用鏈、版本差異、公式符號釐清，以及 Slide 04 與 Slide 05 所有數值之 Python 程式化驗證結果。

---

## 1. Coefficient Summary Table

| Component | Baseline Technology | GreenCache (2026) | EcoServe (2025) | Ratio (EcoServe / GreenCache) | Unit |
|---|---|---:|---:|---:|---|
| **DRAM** | DDR4 (EcoServe row: DDR4/LPDDR5) | `0.060` (exact `30.8/512 = 0.06015625`) | `0.290` (`0.29`) | `4.8333×` (vs `0.060`) | kgCO₂e/GB |
| **SSD** | Generic server SSD | `0.030` (exact `480/16000 = 0.030`) | `0.110` (`0.11`) | `3.6667×` | kgCO₂e/GB |

> **Unit convention**: All literature coefficients above are applied per **decimal GB** ($10^9\text{ bytes}$). In `LLMServingSim` (`serving/core/embodied_carbon_model.py`), DRAM quotas specified in binary **GiB** ($2^{30}\text{ bytes}$) are explicitly converted to decimal GB via `GB_PER_GIB = 2**30 / 10**9 = 1.073741824` (+7.374%).

---

## 2. GreenCache Coefficient Derivation & Version Check

- **Paper**: Yuyang Tian, Desen Sun, Yi Ding, and Sihang Liu, *"Cache Your Prompt When It's Green — Carbon-Aware Caching for Large Language Model Serving"*, SIGMETRICS 2026 / PACM MACS (DOI: `10.1145/3788087`; `arXiv:2505.23970v2` and `arXiv:2505.23970v3`).
- **Original Table 1 (p. 5, identical in v2 and v3)**:
  - CPU: AMD 7453 → `9.3 kgCO2e [26]`
  - GPU: 4 × NVIDIA L40 → `106.4 kgCO2e [26, 55]`
  - Memory: `512 GB DDR4` → `30.8 kgCO2e [26]`
  - Storage: `(Up to) 16 TB SSD` → `(Up to) 480 kgCO2e [26]`
- **Normalized per-GB derivation**:
  - DRAM: $30.8\text{ kgCO}_2\text{e} / 512\text{ GB} = 0.06015625\text{ kgCO}_2\text{e/GB} \approx 0.060\text{ kgCO}_2\text{e/GB}$ (rounded to `0.06` in `configs/carbon/greencache.json`).
  - SSD: $480\text{ kgCO}_2\text{e} / 16,000\text{ GB} = 0.030\text{ kgCO}_2\text{e/GB}$ (decimal $1\text{ TB} = 1,000\text{ GB}$; directly corroborated by Section 6.6.3 p. 21 evaluating SSD embodied carbon from `30` to `90 kgCO2e/TB`).
- **Underlying tool**: Reference `[26]` is **ACT** — Udit Gupta et al., *"ACT: Designing Sustainable Computer Systems with an Architectural Carbon Modeling Tool"*, ISCA 2022 (`10.1145/3470496.3527408`). ACT models memory and storage embodied carbon via $\text{Capacity} \times \text{CPS}$ using fab/LCA data (e.g., SK hynix, Apple).
- **Important Version Difference & Lifetime Factor Ambiguity (`v2` vs `v3`, Page 7)**:
  - Equation (4) (identical in v2 & v3, Sec. 3.2.1 p. 7) already includes the lifetime amortization factor $\frac{T}{LT}$:
    $$C_{e,\mathrm{Cache}} = S_{\mathrm{Alloc}} \times \frac{T}{LT} C_{e,\mathrm{SSD}}^{\mathrm{Unit}}$$
    with Footnote 1 noting: *"The same carbon modeling also applies to other caching mediums, such as DRAM, CXL-attached memory, and HDD."*
  - **Bug in `arXiv:2505.23970v2` Eq. (5)**: Wrote $C = E \times \mathrm{CI} + \frac{T}{LT}(C_{e,\mathrm{Cache}} + C_{e,\mathrm{Others}})$, which erroneously multiplied $C_{e,\mathrm{Cache}}$ by $\frac{T}{LT}$ a **second time** (double amortization).
  - **Fix in `arXiv:2505.23970v3` Eq. (5)**: Corrected to $C = E \times \mathrm{CI} + C_{e,\mathrm{Cache}} + \frac{T}{LT} C_{e,\mathrm{Others}}$, confirming that hardware lifetime amortization $\frac{T}{LT}$ is applied **exactly once**.
  - **Eq. (6) (Sec. 5.4.1 p. 13)** also applies lifetime amortization once per request prefill duration: $\frac{\mathrm{TTFT}_i^{j_t}}{LT_{\mathrm{SSD}}} S_i^{j_t} C_{e,\mathrm{SSD}}^{\mathrm{Unit}}$.

---

## 3. EcoServe Coefficient Provenance & Version Check

- **Paper**: Yueying Li, Zhanqiu Hu, Esha Choukse, Rodrigo Fonseca, G. Edward Suh, and Udit Gupta, *"EcoServe: Designing Carbon-Aware AI Inference Systems"*, 2025 (`arXiv:2502.05043v1` [14 pp, IEEE format] and `arXiv:2502.05043v2` [15 pp, ACM format]).
- **Version Numbering Mapping (`v1` vs `v2`)**:

| Artifact | `arXiv:2502.05043v1` | `arXiv:2502.05043v2` | Numerical Content |
|---|---|---|---|
| Component table | `TABLE I` (p. 2) | `Table 1` (p. 2) | Identical (`DDR4/LPDDR5`: `0.29 / GB`; `SSD`: `0.110 / GB`) |
| DRAM bit-density & CF trends plot | `Fig. 2` (p. 3) | `Figure 3` (p. 3) | Identical plots (SK hynix, Samsung, Micron across process nodes) |
| Carbon modeling framework diagram | *(not present as Fig. 2)* | `Figure 2` (p. 3) | Added in v2 ("EcoServe's carbon modeling framework...") |
| Memory & Storage text | `Section III-A.2` (p. 3) | `Section 3.1.2` (p. 3) | Identical prose and numbers |

- **DRAM (`0.29 kgCO2e/GB` for DDR4/LPDDR5)**:
  - **Methodology**: Extends ACT (`[31]`) and SCARIF (`[36]`) by scaling wafer-scale DRAM fab carbon emissions from **TechInsights** by publicly available technology-specific DRAM bit densities ($\text{Gb/mm}^2$) from major memory vendors (**SK hynix**, **Micron**, **Samsung**).
  - **Exact Reference Chain (v2 numbers)**:
    - `[38]` Scotten W. Jones, *"Modeling 300mm wafer fab carbon emissions"*, IEEE IEDM 2023 (wafer-level fab carbon model; Jones is Chief Technologist / IC Knowledge at TechInsights).
    - `[77]` TechInsights, *"Micron $1\alpha$ DRAM technology"*, Nov 2024.
    - `[3]` SK hynix Newsroom (DRAM / HBM technology bit-density & density data, accessed May 2024).
  - **Related DRAM/GPU memory coefficients reported in same Table 1**: DDR4/LPDDR5 `0.29`, GDDR6 `0.36`, HBM2 `0.28`, HBM3e `0.24` kgCO₂e/GB.
- **SSD (`0.110 kgCO2e/GB`)**:
  - **Methodology**: Average estimate derived from server-level life cycle assessment of the **Dell PowerEdge R740**, cross-referenced with **SCARIF**.
  - **Exact Reference Chain (v2 numbers)**:
    - `[10]` Andreas Busa, Malcolm Hegeman, Jeff Vickers, Natalia Duque-Ciceri, and Constantin Hermann, *"Life cycle assessment – Dell R740"*, Technical Report, Dell Technologies / **thinkstep**, 2019 (`Full_LCA_Dell_R740.pdf`).
    - `[36]` Shixin Ji et al., *"Towards Data-center Level Carbon Modeling and Optimization for Deep Learning Inference"* (**SCARIF**), `arXiv:2403.04976`, Mar 2024.
  - **Boundary note**: EcoServe explicitly notes that `0.110 kgCO2e/GB` is a **conservative** estimate relative to `0.160 kgCO2e/GB` reported in academic surveys (Swamit Tannu & Prashant J. Nair, *"The Dirty Secret of SSDs: Embodied Carbon"*, ACM SIGENERGY EIR 2023, Ref. `[75]`).

---

## 4. Programmatically Verified Numerical Examples

All values below are computed using Python `decimal.Decimal` at full precision before rounding to 3 decimal places.

### A. Slide 05 Illustrative Comparison

**Assumptions (Hypothetical Calculation — Not an Experimental Result)**:
- DRAM quota: $S_{\mathrm{alloc,DRAM}} = 256\text{ GB}$ (decimal GB)
- SSD quota: $S_{\mathrm{alloc,SSD}} = 1{,}000\text{ GB}$ (decimal GB)
- Hardware lifetime: $LT = 5\text{ years} \times 365\text{ days/yr} \times 24\text{ h/day} = 43{,}800\text{ hours}$
- Allocation duration: $T = 1\text{ hour}$
- Conversion: $1\text{ kgCO}_2\text{e} = 1{,}000\text{ gCO}_2\text{e}$

| Component | Profile / Exact Formula | Exact Value (gCO₂e) | Displayed (3 d.p.) |
|---|---|---:|---:|
| **GreenCache DRAM** (`0.060`) | $0.060 \times 256 \times \frac{1}{43800} \times 1000 = \frac{15.36}{43.8}$ | `0.350684931507` | **`0.351 g`** |
| **GreenCache SSD** (`0.030`) | $0.030 \times 1000 \times \frac{1}{43800} \times 1000 = \frac{30.0}{43.8}$ | `0.684931506849` | **`0.685 g`** |
| **GreenCache Total** | $\frac{45.36}{43.8}$ | `1.035616438356` | **`1.036 g`** |
| **EcoServe DRAM** (`0.290`) | $0.290 \times 256 \times \frac{1}{43800} \times 1000 = \frac{74.24}{43.8}$ | `1.694977168950` | **`1.695 g`** |
| **EcoServe SSD** (`0.110`) | $0.110 \times 1000 \times \frac{1}{43800} \times 1000 = \frac{110.0}{43.8}$ | `2.511415525114` | **`2.511 g`** |
| **EcoServe Total** | $\frac{184.24}{43.8}$ | `4.206392694064` | **`4.206 g`** |

> **Important Correction Note**:
> - The initial task specification listed EcoServe Total as `4.205 g`. Exact full-precision Python arithmetic gives `1.694977168950 + 2.511415525114 = 4.206392694064 g`, which rounds to **`4.206 g`** (and the sum of the rounded components `1.695 + 2.511` is also **`4.206 g`**). The slide deck reports the exact mathematically verified value **`4.206 g`**.
> - **Unrounded GreenCache Table 1 check**: Using exact `30.8 / 512 = 0.06015625 kgCO2e/GB` instead of the profile value `0.060` gives DRAM `0.351598 g` (`0.352 g`) and Total `1.036530 g` (`1.037 g`). The slide uses `0.060` matching `configs/carbon/greencache.json` and the table on Slide 03.
> - **Decimal GB vs. Binary GiB sensitivity**: If DRAM quota were `256 GiB` ($256 \times 1.073741824 = 274.877907\text{ GB}$), EcoServe DRAM attribution would be `1.819968 g` (+7.37%) instead of `1.695 g`.

### B. Slide 04 Illustrative Step Chart Integral

- Windows: $0\text{--}1\text{ h}: 128\text{ GB}$, $1\text{--}2\text{ h}: 256\text{ GB}$, $2\text{--}3\text{ h}: 192\text{ GB}$, $3\text{--}4\text{ h}: 64\text{ GB}$.
- Total capacity-time integral: $\sum_k S_{\mathrm{alloc}}(k)\Delta t_k = (128 + 256 + 192 + 64)\text{ GB}\cdot\text{h} = 640\text{ GB}\cdot\text{h}$.
- Conceptual illustration only (at EcoServe DRAM `0.29 kgCO2e/GB` and `43,800 h` lifetime, $640\text{ GB}\cdot\text{h}$ corresponds to `4.237 gCO2e`).

# Embodied Carbon Modeling for Multi-Tier KV Cache Management (2026-12-29)

本目錄包含 2026-12-29 Research Meeting 之獨立英文 LaTeX Beamer 補充簡報（6 頁正式簡報 + 2 頁 Backup Slides，共 8 頁），說明 Multi-Tier KV Cache Management 中 DRAM / SSD Embodied Carbon Modeling 的資料來源、會計方法、數值範例、LLMServingSim 2.0 實作驗證狀態與限制。

## 目錄結構

```text
2026-12-29-embodied-carbon-model/
├── .gitignore
├── README.md
├── deck_manifest.json
├── 2026-12-29-Embodied-Carbon-Model.tex
├── evidence/
│   ├── source-references.md
│   ├── carbon-coefficients.md
│   └── implementation-verification.md
├── figures/
│   ├── time-varying-quota.{tex,pdf}        # Slide 04 原生 TikZ step chart
│   ├── calculation-comparison.{tex,pdf}    # Slide 05 原生 TikZ 比較長條圖
│   ├── simulator-architecture.{tex,pdf}    # Slide 06 原生 TikZ 實作架構圖
│   ├── capacity-vs-quota.{tex,pdf}         # Slide B02 原生 TikZ 概念圖
│   ├── greencache-table1-crop.pdf          # Slide B01 GreenCache v3 Table 1 原始向量裁切
│   ├── ecoserve-table1-crop.pdf            # Slide B01 EcoServe v1 Table I 原始向量裁切
│   └── ecoserve-fig2-crop.pdf              # Slide B01 EcoServe v1 Fig. 2 原始向量裁切
├── scripts/
│   ├── build.py
│   └── validate.py
└── output/
    ├── build/                              # 暫存編譯產物（已 gitignore）
    ├── pdf/
    │   └── 2026-12-29-Embodied-Carbon-Model.pdf
    └── qa/
        ├── pages/                          # slide-01.png .. slide-08.png
        ├── montage.png
        ├── build-summary.json
        └── validation.md
```

## 建置與驗證指令

使用專案虛擬環境（含 `pymupdf` 與 `Pillow`）或已安裝相依套件之 Python 3：

```bash
python3 scripts/build.py
python3 scripts/validate.py
```

若使用倉庫根目錄的 `.venv`（或主目錄的 `.venv`）：

```bash
../LLM-Serving/.venv/bin/python scripts/build.py
../LLM-Serving/.venv/bin/python scripts/validate.py
```

## 簡報大綱與講者重點（Speaker Notes）

1. **Slide 01 — Cover**：說明本補充報告聚焦於 Multi-Tier KV Cache 的 Capacity-Based Embodied Carbon Accounting。
2. **Slide 02 — Operational Carbon vs. Embodied Carbon**：區分運行電力排放（$E_{\mathrm{IT}} \times \mathrm{PUE} \times \mathrm{CI}$，強調 $E_{\mathrm{IT}}$ 不可重複計入 PUE）與硬體製造碳足跡分攤（$\gamma S_{\mathrm{alloc}} \frac{T}{LT}$），並明確限定本報告不展開 operational energy modeling。
3. **Slide 03 — Embodied Carbon Data Sources**：對比 GreenCache（ACT 2022：`0.060` DRAM / `0.030` SSD）與 EcoServe（TechInsights + SK hynix/Micron/Samsung：`0.290` DRAM；Dell R740 LCA + SCARIF：`0.110` SSD），說明為何係數採 EcoServe、會計方法採 GreenCache。
4. **Slide 04 — Capacity-Based Embodied Carbon Accounting**：說明 GreenCache Eq. (4) 的配額時間分攤公式、與瞬時 KV occupancy 的差異、單次 lifetime amortization 原則，以及我們的多時段分段延伸公式（尚未實作於 v1.0）。
5. **Slide 05 — Embodied Carbon Calculation Example**：以 256 GB DRAM + 1,000 GB SSD、5 年壽命（43,800 h）、1 小時為假設範例，對比 GreenCache (`1.036 g`) 與 EcoServe (`4.206 g`，4.06× 差異），強調此為係數敏感度而非實際減碳。
6. **Slide 06 — Integration into LLMServingSim**：報告 `llmservingsim-research` 實際檢查結果：`EmbodiedCarbonModel`（commit `d537a37`）已合併至 `research-main`（`f5bfe73`）且 8/8 單元測試通過，但尚未合併至目前四節點異質 DRAM 實驗分支 `feature/rack-hetero-memory`（`652196a`）；明確區分已實作與規劃延伸項目。
7. **Slide B01 — Original Carbon Modeling Data Sources**：附上 GreenCache v3 Table 1 與 EcoServe v1 Table I / Fig. 2 原始向量 PDF 裁切與每 GB 推導算式供教授查證。
8. **Slide B02 — Accounting Assumptions and Limitations**：以概念圖區分 Physical Capacity、Logical Quota 與 Cache Occupancy，釐清邏輯配額調整不等於物理減碳（固定 Rack 下製造排放不變），並彙整敏感度分析變數。

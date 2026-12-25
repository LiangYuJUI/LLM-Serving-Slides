# KV Cache Offloading Energy — Speaker Notes

Paper: *Energy Characterization of KV Cache Offloading Under Agentic Workloads*, Gilbert L. Mao and Ruiyang Zhou, HotCarbon 2026.

Original paper: https://hotcarbon.org/assets/2026/paper-20.pdf

主投影片口頭報告合計 12 分鐘，另預留 3 分鐘提問。投影片本文維持英文；以下為繁體中文講稿。

## Slide 12 — Paper Discussion Cover（0:30）

今天討論 HotCarbon 2026 的論文：*Energy Characterization of KV Cache Offloading Under Agentic Workloads*。作者是 Georgia Tech 的 Gilbert L. Mao 與 Ruiyang Zhou。這不是新的 eviction 演算法，而是用真實硬體量測：在 production agentic workload 下，把 KV cache offload 到 CPU DRAM，到底能不能省 GPU 能源。

## Slide 13 — Paper Overview & Research Questions（1:00）

問題很直接：GPU KV pool 是固定大小的。當 concurrency 和 context 把這個 pool 填滿，scheduler 會 preempt request。如果沒有 offloading，恢復時就要在高 GPU power 下重算整段 context；如果有 offloading，就可以從 host DRAM 經 PCIe reload。作者用既有的 vLLM offloading 做 ON/OFF 對照，而不是提出新的 scheduler。核心觀察是：KV cache management 可以靠避免重複 GPU computation 來改善 energy efficiency。

## Slide 14 — Production Agentic Workloads（2:00）

工作負載來自 Applied Compute 的 production multi-turn traces。Office work 中位 37 turns、peak context 51,016 tokens；agentic coding 中位 13 turns、peak context 20,324 tokens。Trace 記錄的是長度、tool-call latency 和多輪結構，沒有原始文字。Replay 時用 synthetic tokens、共用 1,024-token system prompt，並讓 context 隨 turn 累積。請注意：畫面上的 GitHub 連結是 available workload mirror，不是官方 repository，也不能宣稱與實驗 artifact 逐位元相同。Context 成長和 tool-call 等待時間，會一起決定 KV pressure 以及之後還能不能 reuse。

## Slide 15 — Experimental Setup & Energy Measurement（2:00）

這頁先講實驗環境，再講作者實際調整的變數。硬體與軟體是 NVIDIA H200、雙路 Xeon Platinum 8562Y+、Llama-3.1-8B-Instruct、vLLM 0.17.0、BF16 KV。這是 single-model、HBM + DRAM 的真實硬體實驗，沒有 SSD，也沒有 simulator。

本頁重點是四個 Experimental Variables：GPU Memory Budget 22% 與 30% control、DRAM Buffer 8/32/64/96/128 GiB、Concurrency 2–6，以及 KV Cache Offloading ON/OFF。這些變數用來對應後續的 energy characterization，但不要說成所有組合都做了完整的 Cartesian product sweep。每個條件重複三次。

量測方面，GPU 用 NVML accumulated energy counter，CPU 與 DRAM 用 RAPL。主指標是扣掉 idle baseline 之後的 marginal GPU energy per output token，代表每產出一個 token 的邊際 GPU 能耗。這是硬體累積能量，不是 analytical model 預測值。ON/OFF 是同一 node 內的 paired measurements，用來隔離 offloading 本身的能源效果。

口頭補充：GPU Memory Budget 是 vLLM 整體 GPU memory 設定，不等於 runtime KV cache utilization。原文使用四個實體 H200 nodes，但不是四張 GPU 共同執行一個 model。

## Slide 16 — KV Cache Pressure and Energy Savings（2:00）

這是主結果。畫面上使用論文 Figure 2，顯示 energy savings 與 p95 KV cache utilization 的關係。數值仍以 Table 1 為準。低壓時大約只省 2–4%，落在量測雜訊內，preemption 也少於一次。高壓時，marginal GPU energy 可省 14.4–31.9%，throughput 提升 10.6–32.3%，而且每個 measurement window 至少 13 次 preemption。大約 90% 的門檻只適用於這組設定，不是通用的 vLLM preemption threshold。Offloading 真正有用的時候，是 KV pressure 已經造成頻繁 preemption 和重複 GPU computation。

## Slide 17 — Understanding the Recomputation Tax（1:30）

Table 2 把 prompt tokens 拆成 GPU compute、HBM cache hit、DRAM reload。Office c=4 在 OFF 時 compute fraction 是 21.3%，ON 之後降到 3.2%，其中 16.5% 改由 DRAM reload。Peak prefill power 從 565 W 降到 446 W，marginal GPU energy per output token 下降 26.5%。注意：21.3% 不全是 recomputation，因為 `local_compute` 也包含第一次計算。作者是用低壓與高壓的 compute fraction 差距來估計 recomputation tax。Reload 取代了重複 GPU computation，所以 energy 和 throughput 會一起改善。

## Slide 18 — DRAM Buffer Sizing and Host Energy（2:00）

Buffer 不是越大越好到沒有上限，但這篇能量到的是兩組結果：8 GiB 只能拿到大約 21% 的最大效益；32–128 GiB 接近完整效益，Coding c=6 的 energy savings 是 31.9–34.8%。作者的解釋是 residency：buffer 要大到能把可重用的 KV 留到下一次 LLM call。右邊是數量級估計：DRAM+PCIe 搬移大約 0.2 nJ/byte，GPU 重算大約 100 nJ/byte，不是通用校準係數。實測 host energy 差距是 −0.015 ± 0.009 J/token，統計上與零無法區分，但這不代表 DRAM 耗能是零。在這組條件下，host overhead 沒有吃掉 GPU 省下的能源。

## Slide 19 — Research Implications（1:00）

這篇論文證明的是 single-model、HBM+DRAM、真實硬體上的 empirical characterization。我們的方向則延伸到 multi-model、HBM+DRAM+SSD、hardware calibration 加 simulation、predictive energy modeling，以及 joint compute and cache allocation。下面的 digital twin 流程是 proposed path，目前還沒有實作或驗證，不能算成這篇論文的結果。最後的研究問題是：能不能在 SLO 限制下，跨多個 LLM 聯合分配 GPU compute 與 multi-tier KV cache，以降低 energy 和 carbon。

## Timing

| Slide | Duration |
|---|---|
| 12 Cover | 0:30 |
| 13 Overview | 1:00 |
| 14 Workloads | 2:00 |
| 15 Setup | 2:00 |
| 16 Pressure and savings | 2:00 |
| 17 Recomputation tax | 1:30 |
| 18 Buffer and host energy | 2:00 |
| 19 Implications | 1:00 |
| Total speaking time | 12:00 |
| Questions | 3:00 |

Backup slides 20–21 不列入 12 分鐘主講時間。若被問到 throughput collapse，強調那是 Section 4.6 的 failure mode，作者提出 engine-level hypothesis，但沒有獨立驗證 thread-level root cause；也不能把它說成「DRAM 越大越不好」。

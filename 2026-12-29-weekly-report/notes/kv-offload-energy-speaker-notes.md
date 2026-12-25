# KV Cache Offloading Energy — Speaker Notes

Paper: *Energy Characterization of KV Cache Offloading Under Agentic Workloads*, Gilbert L. Mao and Ruiyang Zhou, HotCarbon 2026.

Original paper: https://hotcarbon.org/assets/2026/paper-20.pdf

主投影片口頭報告合計約 12 分鐘，另預留 3 分鐘提問。投影片本文維持英文；以下為繁體中文講稿。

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

這是主結果。OFF 代表 DRAM KV cache offloading 關閉。畫面上使用論文 Figure 2：X 軸是 OFF 條件下，已分配 GPU KV pool 的 p95 utilization；Y 軸是打開 DRAM offloading 後的 marginal GPU energy savings。每個點都是配對的 ON/OFF 實驗。圖例裡的 `gm` 是 vLLM `gpu-memory-utilization`，也就是設定的 GPU memory budget，不是 runtime KV utilization。

數值以 Table 1 為準。Coding c=4 的 OFF KV p95 是 78.8%，preemption 0.3 次，energy savings 2.1%；Coding c=5 是 90.7%、13 次、15.3%；Coding c=6 是 93.8%、55 次、31.9%。低壓時 savings 是 2.0–3.9%，每個 measurement window 少於一次 preemption，作者把它們視為量測雜訊內。高壓時 marginal GPU energy 可省 14.4–31.9%，throughput 提升 10.6–32.3%，而且至少 13 次 preemption。

若時間允許，可補充同一 concurrency 4、gm=0.22 的 workload 差異：Office Work 的 OFF KV p95 是 92.5%，energy savings 26.5%；Agentic Coding 則是 78.8% 與 2.1%。大約 90% 的門檻只適用於這組設定，轉換區間落在 87.4% 與 90.7% 之間。Offloading 不是只有 KV utilization 超過 90% 才啟動；它會持續把新算出的 KV block 寫到 host DRAM。Concurrency 指的是 concurrent session replay workers，不是固定 GPU batch size。Preemption 會暫停未完成 request 並釋放 GPU cache，這和一般 prefix-cache eviction 不同；它也不是被直接控制的獨立實驗變數。Preemption count 與 energy savings 是相關，不是訓練出來的預測模型。

請保留一個圖表差異：Figure 2 裡 Office Work 高壓點看起來和 Table 1 的 26.5% 不一致。投影片保留原始 Figure 2，數值摘要仍用 Table 1，不要改圖，也不要自行解釋這個差異。

## Slide 17 — Understanding the Recomputation Tax（1:30）

Table 2 把 prompt tokens 拆成三條路徑。`local_compute` 是 GPU 新計算，包含第一次計算與 recomputation；`local_cache_hit` 是 GPU prefix-cache hit；`external_kv_transfer` 是從 CPU DRAM reload。畫面上只保留這三個必要說明。

Office Work 三個代表條件：低壓 c=2 OFF 是 3.9% / 96.1% / 0%；高壓 c=4 OFF 是 21.3% / 78.7% / 0%；高壓且 offloading 開啟的 c=4 ON 是 3.2% / 80.3% / 16.5%。Office c=4 ON 使用 32 GiB DRAM buffer。Office c=4 從 OFF 到 ON，GPU compute fraction 從 21.3% 降到 3.2%，peak prefill GPU power 從 565 W 降到 446 W，marginal GPU energy per output token 下降 26.5%。

注意：21.3% 不全是 recomputation。作者用低壓與高壓 compute fraction 的差距來估計 recomputation tax。`external_kv_transfer` 不能區分 preemption recovery 和一般 prefix-cache reload。Peak prefill power 不是 average GPU power。26.5% 是 marginal GPU energy per output token 的下降，不是 total system energy reduction。

## Slide 18 — DRAM Capacity and Cache Residency（2:00）

這頁只講 DRAM capacity 和 cache residency。條件是 Agentic Coding、concurrency 6、GPU memory budget 22%。8 GiB 大約只能拿到最大 energy-saving benefit 的 21%；32–128 GiB 接近完整效益，Coding c=6 的 marginal GPU energy savings 是 31.9–34.8%。不要把兩組長條圖說成連續量測曲線，也不要替 32、64、96、128 GiB 各自編造 savings。8 GiB 時，external KV transfer volume 低於較大 buffer 條件的 16%。

DRAM 在這裡是第二層 KV cache，不是暫時搬運用的 transfer buffer。近似關係是 residency ≈ DRAM capacity / offload write rate。作者量到的 write rate 是 0.1–0.9 GiB/s，p99 tool-call latency 大約 20 s。用 0.9 GiB/s 做說明：8 GiB 約 8.9 s，短於 tool-call 等待；32 GiB 約 35.6 s，長於該等待。更大容量的估計是 64 GiB 71.1 s、96 GiB 106.7 s、128 GiB 142.2 s。

小 buffer 可能在下一次 LLM call 前就失去可重用 KV；足夠的 buffer 比較能跨 tool-call 保留狀態。但保留更多歷史 KV，不代表一定有更多 cache hit 或 energy savings。這個公式是解釋用的近似，不是已驗證的 per-block predictor，也不是 vLLM 的精確 eviction algorithm。Buffer 滿時，實作可能直接無法存入新 block。32 GiB 是測到的最小足夠容量，不是已證明的全域最佳值；8 到 32 GiB 之間沒有測。論文也沒有 block-level popularity distribution，不能說固定一組 hot blocks 解釋了全部效益。

## Slide 19 — Energy Cost of KV Cache Transfer vs. Recomputation（1:30）

這頁問的是：host-side data movement 會不會吃掉 GPU 省下的能源。左邊是數量級估計：DRAM + PCIe 搬移大約 0.2 nJ/byte，GPU 重算大約 100 nJ/byte，大約 500 倍；論文寫的是至少 400 倍。這些不是獨立校準的硬體係數，之後若要用在 LLMServingSim，必須先做獨立的 hardware calibration。

右邊是實測：15 個 high-pressure samples 的 marginal host energy difference 是 −0.015 ± 0.009 J/token；95% confidence upper bound 低於 GPU energy savings 的 1%。在這組條件下，額外 host energy 低於量測雜訊。這不代表 DRAM 或 PCIe transfer 的耗能是零。GPU、PCIe、CPU、DRAM 的 energy domain 要分開看。論文沒有把所有 transfer-energy component 獨立拆開，也沒有評估 SSD transfer energy。這個 host overhead 是相對於 GPU energy savings，不是相對於 total system energy。

## Slide 20 — Key Observations and Research Implications（1:00）

這頁把論文觀察對到我們的研究方向：pressure-dependent savings 對應預測候選資源配置下的 cache pressure 與 preemption；recomputation 對應區分 fresh computation、recomputation 與 cache reload；DRAM capacity 的 diminishing returns 對應優化容量而不是最大化配置記憶體；residency 對應用 workload profile 估計 multi-tier cache demand；transfer energy 較低則對應獨立校準 GPU、DRAM、SSD energy costs。

論文限制要講清楚：single-model serving、一種 GPU、只有 HBM 與 DRAM；沒有 SSD、predictive energy model、carbon optimization，也沒有新的 cache management policy。

若被問到 throughput collapse：Office Work、concurrency 4、DRAM buffer ≥ 64 GiB 時，9 次裡有 6 次 collapse。正常 run 產出 117K–158K tokens，collapse 時大約 27K，GPU power 掉到 177–182 W，而且 collapse 期間 preemption 是 0。作者提出 engine-level synchronization hypothesis，但沒有獨立驗證 root cause。不要把它說成「DRAM 越大越不好」。

最後的 research takeaway 是：這些 empirical observations 支持 workload-aware、energy-efficient 的 compute 與 multi-tier KV cache 聯合配置。這是我們的研究延伸，不是這篇論文已經完成的系統。

## Timing

| Slide | Duration |
|---|---|
| 12 Cover | 0:30 |
| 13 Overview | 1:00 |
| 14 Workloads | 2:00 |
| 15 Setup | 2:00 |
| 16 Pressure and savings | 2:00 |
| 17 Recomputation tax | 1:30 |
| 18 Capacity and residency | 2:00 |
| 19 Transfer vs. recomputation energy | 1:30 |
| 20 Research implications | 1:00 |
| Total speaking time | 13:30 |
| Questions | 3:00 |

Slides 16–20 合計約 8 分鐘。完整 paper discussion 含封面與前三頁說明，口頭上仍應壓在大約 12 分鐘內，必要時縮短 Slide 14 或 18 的補充例子。

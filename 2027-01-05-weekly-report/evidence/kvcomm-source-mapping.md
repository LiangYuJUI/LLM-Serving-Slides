# KVCOMM Evidence Mapping

**Paper:** *KVCOMM: Online Cross-context KV-cache Communication for Efficient LLM-based Multi-agent Systems*  
**Venue:** NeurIPS 2025  
**Authors:** Hancheng Ye, Zhengqi Gao, Mingyuan Ma, Qinsi Wang, Yuzhe Fu, Ming-Yu Chung, Yueqian Lin, Zhijian Liu, Jianyi Zhang, Danyang Zhuo, Yiran Chen (Duke University, MIT, NVIDIA)  
**Paper URL:** https://drive.google.com/file/d/1_XIWTXXPkIUZdnL1RWEglhfG_3wzN0li/view  
**Official Implementation:** https://github.com/FastMAS/KVCOMM

## Slide-to-Evidence Mapping

| Actual PDF Page | Display # | Title | Embedded Assets | Paper Evidence & Interpretation Boundary |
|---:|---|---|---|---|
| 9 | `9 / 10` | KVCOMM: Structured Multi-Agent Workloads | Native TikZ (workload construction + 4-agent DAG) & `booktabs` table | Sec. 3.1, Sec. 4.1, App. 6.3.2. Constructed agentic applications (public datasets + author-defined structures, not production traces). W1–W3 are report-defined IDs; homogeneous checkpoint per app (HumanEval uses Qwen2.5-Coder-7B-Instruct while MMLU/GSM8K use Llama-3.1-8B-Instruct). Single-turn fully-connected predecessor DAG (6 forward edges for 4 agents; not bidirectional within one turn). |
| 10 | `10 / 10` | Workload Characteristics and KV Cache Implications | Native TikZ (cross-context redundancy) & `booktabs` table | Sec. 1, 3.1–3.4, 4.2–4.3, App. 6.4.1, 6.4.4, 6.4.7. Identical text under different preceding contexts produces different KV caches. Optimizes prefill latency and TTFT (not decode latency, energy, or carbon). MATH500 observation is an extension (App. 6.4.1), not GSM8K alone; MMLU CPU offloading is a specific 4K-token anchor-matching experiment (App. 6.4.4). No numerical improvement or QoR numbers shown. |
| 21 | `A11 / A16` | Workload Sources and Reproducibility | Native `booktabs` tables (no raster) | Sec. 4.1, App. 6.3.2, `FastMAS/KVCOMM`. Public benchmark datasets (`hendrycks/test`, `openai/grade-school-math`, `openai/human-eval`) + released multi-agent framework; pre-generated request-level serving trace availability is not verified. Proposed LLMServingSim trace fields (dependencies, token IDs, context provenance, tool events, timing) are explicitly labeled as our proposed extension. |
| 22 | `A12 / A16` | Multi-Agent Application Structures | Native TikZ 3-application workflow diagrams | App. 6.3.2. Five-role sequences for W1 (MMLU / RAG + Wikipedia Retrieval), W2 (GSM8K / Math + Python Execution), and W3 (HumanEval / Collaborative Coding + internal test feedback). Experiments vary 2–5 agents; non-adjacent predecessor edges omitted for readability; no invented tool timings. |
| 23 | `A13 / A16` | Prompt Structure and Context Dependencies | Native TikZ illustrative prompt blocks & `booktabs` placeholder table | Sec. 3.1, Eq. 1, App. 6.2.3. Illustrative segment blocks (not measured token lengths); 5 placeholder categories (`user_question`, `agent_1_current`, `condition_3_current`, `agent_1_history_-1`, `condition_3_history_-1`); single-turn edges $E = M(M-1)/2$; distinguishes exact prefix sharing from cross-context text sharing. |
| 24 | `A14 / A16` | Anchor-based KV Cache Reuse | `Without-Caption/KVCOMM_Fig02.png` + native `booktabs` & TikZ decision flow | Fig. 2, Sec. 3.1–3.4, Eq. 6–7, Alg. 1. Conceptual mechanism: `Estimated KV = Base KV + Weighted Anchor Offsets` with RoPE positional alignment on Key cache; training-free online adaptive heuristic (no MILP/ILP, no extra training; fixed prompt KV caches are precomputed). |
| 25 | `A15 / A16` | Workload-specific Anchor Reuse Characteristics | `Without-Caption/KVCOMM_FigA03.png` + native `booktabs` table | Fig. A.3, Sec. 4.2, App. 6.4.1, 6.4.7. Workload behavior measurements on W2 GSM8K (4 agents, single turn): bimodal short Python result anchors (`< 10` tokens activated `> 1,000` times; most `< 100` activations & `< 200` tokens). Explicitly distinguishes anchor activation frequency from exact KV-block reuse frequency (and invocation-level reuse rate from token/block hit rate). |
| 26 | `A16 / A16` | Memory and Data Movement Overhead | `Without-Caption/KVCOMM_FigA01.png` + partial native Table A.6 (verified against `KVCOMM_TableA06.png`) | Fig. A.1, Table A.6, App. 6.1, 6.4.4, 6.4.5. Anchor memory grows with prefix length, output length, and anchor pool size (5–20 anchors). MMLU 4K-token CPU-offloading overhead: Softmax `104 ms` / `122 ms`, Offloading `1,260 ms` / `1,300 ms`, total Memory Cost `68.5 GB` / `95.1 GB` (3 vs. 4 agents; Accuracy & Reuse Rate rows excluded). Clearly labels workflow-aware KV placement/prefetching as our research implication and notes SSD, heterogeneous models, GPU energy, and carbon are outside KVCOMM's scope. |

## Figure Asset Inventory (`figures/KVCOMM-CrossContext-KVCache-Communication-MultiAgent-NeurIPS2025/`)

Both `Without-Caption/` (7 PNGs) and `With-Caption/` (7 PNGs) are committed in the repository following existing asset conventions.

### Embedded Assets (`Without-Caption/`, 3 files)
- `KVCOMM_Fig02.png` (`1720×1070`, 360 DPI) — Appendix A14 (p. 24)
- `KVCOMM_FigA03.png` (`2035×474`, 360 DPI) — Appendix A15 (p. 25)
- `KVCOMM_FigA01.png` (`2010×435`, 360 DPI) — Appendix A16 (p. 26)

### Reference-Only Assets (`Without-Caption/`, 4 files + `With-Caption/`, 7 files)
- `KVCOMM_TableA06.png` (`1460×410`) — Verification reference for the reconstructed 3-row overhead table on Appendix A16 (Accuracy `66.7% / 68.0%` and Reuse Rate `49.7% / 51.0%` intentionally excluded from slides)
- `KVCOMM_Fig01.png` (`2035×556`), `KVCOMM_Fig03.png` (`2010×965`), `KVCOMM_Fig04.png` (`2040×871`) — Optional reference figures preserved on disk, not embedded
- `With-Caption/*.png` (all 7 files) — Captioned reference copies preserved for verification

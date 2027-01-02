# Helium Evidence Mapping

**Paper:** *Efficient LLM Serving for Agentic Workflows: A Data Systems Perspective (Extended)*  
**Authors:** Noppanat Wadlom, Junyi Shen, Yao Lu (National University of Singapore, March 17, 2026)  
**Paper URL:** https://arxiv.org/pdf/2603.16104v1 (abstract: https://arxiv.org/abs/2603.16104v1)  
**Official Implementation:** https://github.com/mlsys-io/helium_demo

## Slide-to-Evidence Mapping

| Slide | Display # | Embedded Original Asset | Paper Evidence | Scientific Category & Interpretation Boundary |
|---|---|---|---|---|
| Main 07 | `7 / 8` | `Without-Caption/Helium_Fig02.png` | Fig. 2, Sec. 7.1 | Five primitive agentic workflow patterns (W1–W5) paired with author-reported baseline-dependent serving explanations; W1/W2 (TAT-QA) reflects dataset-dependent prefix sharing rather than a separate pattern. |
| Main 08 | `8 / 8` | Native TikZ conceptual workload construction diagram (no raster) | Sec. 1, Sec. 7.1–7.2, `helium_demo` | Optimization objective + conceptual reconstruction showing real-world task datasets and author-defined agentic DAGs as independent inputs to executable workloads and actual LLM inference (not pre-generated production traces). |
| A6 | `A6 / A10` | Native LaTeX `booktabs` table (verified against `Helium_Table01.png`) | Table 1, Sec. 7.1 | Exact 7 primitive benchmark configs (`MapRed-MMLU`, `MapRed-TAT-QA`, `Debate-MMLU`, `Debate-TAT-QA`, `Reflect-TAT-QA`, `Iterative-Amazon`, `Parallel-Amazon`) with Source Dataset column; public task datasets + author templates (not production traces); same base LLM within each workflow. |
| A7 | `A7 / A10` | `Without-Caption/Helium_Fig06.png` | Fig. 6, Sec. 7.2 | Composite Trading workflow (`19 agents`, `88 LLM operators`, `100 stocks`, Day 1 warm-up + Day 2 evaluation). Preserves original Prompt Cache vs. KV Cache legend. Consecutive-day input enables cross-batch reuse on static data and does **not** imply a real 24-hour runtime wait. |
| A8 | `A8 / A10` | `Without-Caption/Helium_Fig03.png` | Fig. 3, Sec. 3–6, Algorithm 1, Table 3 | Four optimization mechanisms (Plan Pruning, Prompt Cache, Proactive KV Caching, CAS), analytical token-step cost model + greedy heuristic + offline profiling (MILP is small-scale reference only). Exact Table 3 Trading ablation: Full `130.14 s`; w/o Plan Pruning `160.53 s` (`+23.35%`); w/o CAS `153.12 s` (`+17.66%`); w/o Prompt Cache `147.79 s` (`+13.56%`); w/o Proactive KV `134.76 s` (`+3.55%`) — separate removals, not additive. |
| A9 | `A9 / A10` | `Without-Caption/Helium_Fig04.png` + native LaTeX `booktabs` Table 4 | Fig. 4, Sec. 5, Table 4 | Templated Radix Tree (static prefixes, dynamic placeholders, operator dependencies) and `Op1 → Op2 → Op3` vs. `Op2 → Op1 → Op3` ordering example. Exact Table 4 (scheduling isolated by disabling proactive KV caching and prompt caching; ordinary prefix caching stays active): `LSPF` `37.9%` hit rate / `188.93 s` vs. `Helium CAS` `56.5%` hit rate / `149.76 s`. |
| A10 | `A10 / A10` | `Without-Caption/Helium_Fig08b.png`, `Without-Caption/Helium_Fig08c.png` | Fig. 8(b–c), Sec. 7.4 | **Measured latency:** Parallel Branches (`4, 8, 12, 16`) and Debate Rounds (`2, 3, 4, 5`). **Author explanation:** growing advantage across rounds attributed to improved reuse across dependent operators. **Proposed extension:** characterizing KV occupancy, reuse intervals, eviction, and tier transfers across width/depth. |

## Figure Asset Inventory (`figures/Helium-Agentic-Workflows-2026/`)

Both `Without-Caption/` (15 PNGs) and `With-Caption/` (15 PNGs) are archived in the repository following the TokenCake asset convention.

### Embedded Assets (`Without-Caption/`, 6 files)

- `Helium_Fig02.png` (`2800×290`, 400 DPI) — Main Slide 07 (full)
- `Helium_Fig03.png` (`1345×984`, 400 DPI) — Appendix A8
- `Helium_Fig04.png` (`1351×945`, 400 DPI) — Appendix A9
- `Helium_Fig06.png` (`2829×551`, 400 DPI) — Appendix A7
- `Helium_Fig08b.png` (`714×483`, 400 DPI) — Appendix A10
- `Helium_Fig08c.png` (`687×484`, 400 DPI) — Appendix A10

### Reference-Only Assets (`Without-Caption/`, 9 files + `With-Caption/`, 15 files)

- `Helium_Fig05.png` (`2824×507`) — Normalized end-to-end latency across primitive benchmarks (retained as reference-only after reorganizing Slide 08 around workload availability)
- `Helium_Fig08.png` (`1362×929`) — Full 4-panel scalability fallback (A10 uses individual panels `Fig08b` & `Fig08c`)
- `Helium_Fig09.png` (`1362×523`) — Combined model + capacity sensitivity reference
- `Helium_Fig09b.png` (`646×502`) — KV cache capacity sensitivity reference (`2^16`, `2^17`, `2^18`, full; retained as reference-only after removing A11)
- `Helium_Fig10.png` (`1357×534`) — Prefix sharing sensitivity across P1–P6 (`2.07×` max Debate speedup; retained as reference-only after removing A11)
- `Helium_Table01.png` (`1345×384`) — Verification reference for native LaTeX Table 1 on A6
- `Helium_Table03.png` (`1079×334`) — Verification reference for exact ablation deltas on A8
- `Helium_Table04.png` (`1079×356`) — Verification reference for native LaTeX Table 4 on A9
- `Helium_Table07.png` (`801×468`) — Reference for Trading batch-16 prefix hit rates (`Qwen3-8B: 59.2%`, `Qwen3-14B: 42.9%`)
- `With-Caption/*.png` (all 15 files) — Original captioned screenshots preserved for verification and interpretation

## External Task Dataset Sources

- MMLU: https://github.com/hendrycks/test
- TAT-QA: https://github.com/NExTplusplus/TAT-QA
- Amazon Reviews 2023: https://amazon-reviews-2023.github.io/

## Key Scientific Limitations Preserved in Slides

- Helium does not systematically characterize per-workflow KV cache occupancy, lifetime, idle time, or eviction frequency.
- Helium does not optimize HBM / DRAM / SSD placement or model energy / carbon emissions.
- Experiments use the same base LLM within each workflow; remote tool/API calls are outside the paper's main experimental scope.
- Benchmarks combine public task datasets with author-defined workflow templates rather than captured production inference traces.
- Figure 5 normalizes latency independently within each workload and does not isolate workflow topology from dataset, prompt length, or request count.
- A high prefix cache hit rate alone does not guarantee low end-to-end latency.

# Helium evidence mapping

Paper: Efficient LLM Serving for Agentic Workflows: A Data Systems Perspective (Extended), Wadlom, Shen, Lu, arXiv:2603.16104v1, March 17, 2026.
- https://arxiv.org/pdf/2603.16104v1
- https://github.com/mlsys-io/helium_demo

| Slide | Paper evidence | Interpretation boundary |
|---|---|---|
| 7 / A6 | Fig. 2, Sec. 7.1, Table 1 | Native tables and conceptual DAG diagrams; not exact reproduced figures |
| 8 / A10 | Sec. 2, Sec. 7.1, Fig. 5, Table 2 | Baseline-dependent normalized latency and author's explanations; not per-pattern KV occupancy |
| A7 | Table 1, Sec. 7.1 | Input item counts differ from operator/request counts; only proactive KV caching and CAS enabled in single-batch microbenchmarks |
| A8 | Fig. 6, Sec. 7.2 | Composite Trading workload; consecutive-day input does not imply real 24h wait |
| A9 | Sec. 3–6, Algorithm 1, Tables 3 and 5 | Four optimization mechanisms; MILP reference only; table 3 removal deltas are not additive |
| A11 | Fig. 8(b–c), Sec. 7.4 | Controlled branch and round parameters; conceptual diagrams, not measured latency plots |
| A12 | Fig. 9(b), Fig. 10, Table 4, Table 7 | Separate experiments, not one joint measurement |
| A13 | Official benchmark repository, Appendix C | Proposed simulator integration; no captured trace, token IDs, or simulator validation claimed |

Original task data: https://github.com/hendrycks/test ; https://github.com/NExTplusplus/TAT-QA ; https://amazon-reviews-2023.github.io/ .

Key limitations: same base LLM in paper; no remote tool calls in scope; no energy/carbon accounting or HBM–DRAM–SSD placement evaluation. The original Figure 2/5/6/8/9/10 images have not been imported; diagrams and qualitative summaries are explicitly labeled. The new source is integrated but the combined PDF and visual QA must be rebuilt locally before merge.

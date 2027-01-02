# Validation report — 2027-01-05 weekly research report

**Result: PASS**

- Pages expected: 28 (12 main + 16 appendix)
- Experiment commit: `dc72775fd82926256a1a70526083918eb40962d6`
- Validation commit: `bcb761ab706e6623ae3d8ff74aa847e95f9b9cd6`
- Pinned merge commit: `df05036fbcd522b4853a2879a07e057fa252ebe6`
- PDF: `output/pdf/2027-01-05-Weekly-Research-Report.pdf`

## Checks

### Notes

- figure rack-interconnect.pdf: 1 page, vector, extractable text
- figure kv-pd-setup.pdf: 1 page, vector, extractable text
- figure kv-overlap-timeline.pdf: 1 page, vector, extractable text
- raster TokenCake_Fig01a.png (embedded): PNG 720x828
- raster TokenCake_Fig01b.png (embedded): PNG 712x832
- raster TokenCake_Fig02a.png (embedded): PNG 724x688
- raster TokenCake_Fig03a.png (embedded): PNG 696x684
- raster TokenCake_Fig06.png (embedded): PNG 1464x576
- raster TokenCake_Fig07.png (embedded): PNG 1472x736
- raster TokenCake_Fig08.png (embedded): PNG 1448x864
- raster Helium_Fig02.png (embedded): PNG 2800x290
- raster Helium_Fig03.png (embedded): PNG 1345x984
- raster Helium_Fig04.png (embedded): PNG 1351x945
- raster Helium_Fig06.png (embedded): PNG 2829x551
- raster Helium_Fig08b.png (embedded): PNG 714x483
- raster Helium_Fig08c.png (embedded): PNG 687x484
- raster KVCOMM_Fig02.png (embedded): PNG 1720x1070
- raster KVCOMM_FigA03.png (embedded): PNG 2035x474
- raster KVCOMM_FigA01.png (embedded): PNG 2010x435
- raster Helium_Fig05.png (reference): PNG 2824x507
- raster Helium_Fig08.png (reference): PNG 1362x929
- raster Helium_Fig09.png (reference): PNG 1362x523
- raster Helium_Fig09b.png (reference): PNG 646x502
- raster Helium_Fig10.png (reference): PNG 1357x534
- raster Helium_Table01.png (reference): PNG 1345x384
- raster Helium_Table03.png (reference): PNG 1079x334
- raster Helium_Table04.png (reference): PNG 1079x356
- raster Helium_Table07.png (reference): PNG 801x468
- raster KVCOMM_Fig01.png (reference): PNG 2035x556
- raster KVCOMM_Fig03.png (reference): PNG 2010x965
- raster KVCOMM_Fig04.png (reference): PNG 2040x871
- raster KVCOMM_TableA06.png (reference): PNG 1460x410
- Helium figure bundle: 15 Without-Caption + 15 With-Caption PNGs verified
- KVCOMM figure bundle: 7 Without-Caption + 7 With-Caption PNGs verified
- slide 1 (1/12): 16:9, non-blank, footer present
- slide 2 (2/12): 16:9, non-blank, footer present
- slide 3 (3/12): 16:9, non-blank, footer present
- slide 4 (4/12): 16:9, non-blank, footer present
- slide 5 (5/12): 16:9, non-blank, footer present
- slide 6 (6/12): 16:9, non-blank, footer present
- slide 7 (7/12): 16:9, non-blank, footer present
- slide 8 (8/12): 16:9, non-blank, footer present
- slide 9 (9/12): 16:9, non-blank, footer present
- slide 10 (10/12): 16:9, non-blank, footer present
- slide 11 (11/12): 16:9, non-blank, footer present
- slide 12 (12/12): 16:9, non-blank, footer present
- slide 13 (A1/A16): 16:9, non-blank, footer present
- slide 14 (A2/A16): 16:9, non-blank, footer present
- slide 15 (A3/A16): 16:9, non-blank, footer present
- slide 16 (A4/A16): 16:9, non-blank, footer present
- slide 17 (A5/A16): 16:9, non-blank, footer present
- slide 18 (A6/A16): 16:9, non-blank, footer present
- slide 19 (A7/A16): 16:9, non-blank, footer present
- slide 20 (A8/A16): 16:9, non-blank, footer present
- slide 21 (A9/A16): 16:9, non-blank, footer present
- slide 22 (A10/A16): 16:9, non-blank, footer present
- slide 23 (A11/A16): 16:9, non-blank, footer present
- slide 24 (A12/A16): 16:9, non-blank, footer present
- slide 25 (A13/A16): 16:9, non-blank, footer present
- slide 26 (A14/A16): 16:9, non-blank, footer present
- slide 27 (A15/A16): 16:9, non-blank, footer present
- slide 28 (A16/A16): 16:9, non-blank, footer present
- internal PDF navigation: Slide 5 -> A1/A2, Slide 6 -> A3/A4/A5, A1..A5 -> Back to Main verified
- Helium slides 7--8 & A6--A10: original figures, native tables, URLs, and bidirectional links verified
- KVCOMM slides 9--10 & A11--A16: native diagrams, Fig02/FigA03/FigA01, Table A.6 overhead rows, QoR exclusion, and bidirectional links verified
- Comparison slides 11--12: 4-paper table, GitHub links, memory hierarchy diagram, capacity table, and scope checks verified

- Directory structure, vector figures, raster PNG assets, 16:9 pages, required values, and provenance checks passed.
- Slide 02 shows Rack 0 / Node 0 / Node 1 configurable analytical links.
- Slide 03 validates KV transfer timing against configured bandwidth/latency and notes the prefill virtual rank limitation.
- Slide 04 presents conceptual compute-transfer overlap timelines and matches CSV TTFT / overlap values.
- Main slides use 1/12..12/12 numbering; appendix slides use A1/A16..A16/A16 numbering with distinct eyebrows and bidirectional PDF hyperlinks.
- Slides 05--06 present concise TokenCake overviews (workloads, bottlenecks, optimization targets) linking to Appendix A1--A5.
- Helium main slides 07--08 and appendix A6--A10 embed original paper figures (Fig. 2, 3, 4, 6, 8b, 8c; Fig. 5, 9b, 10 retained as reference-only) with native Slide 8 workload construction diagram, native Table 1 & Table 4, bidirectional PDF links, and explicit scientific boundaries.
- KVCOMM main slides 09--10 and appendix A11--A16 present constructed multi-agent workloads, cross-context redundancy, anchor-based reuse (Fig. 2), anchor distribution (Fig. A.3), memory/offloading overhead (Fig. A.1 & Table A.6 overhead rows), and bidirectional PDF links without QoR/speedup results.
- Slides 11--12 consolidate TokenCake, Helium, KVCOMM, and KVFlow across workload structures, serving bottlenecks, memory hierarchy tiers, capacity sensitivity, and remaining joint memory/energy/carbon research gaps.
- Appendix A1--A5 provide supplementary deep dives (workflow structure, native Table 1, temporal/spatial/coordinated scheduling) with Back to Main links and no QoR charts or Observation/Source footers.

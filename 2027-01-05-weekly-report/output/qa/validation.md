# Validation report — 2027-01-05 weekly research report

**Result: PASS**

- Pages expected: 21 (8 main + 13 appendix)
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
- raster TokenCake_Fig04.png (reference): PNG 1468x864
- raster TokenCake_Table01.png (reference): PNG 1308x496
- slide 1 (1/8): 16:9, non-blank, footer present
- slide 2 (2/8): 16:9, non-blank, footer present
- slide 3 (3/8): 16:9, non-blank, footer present
- slide 4 (4/8): 16:9, non-blank, footer present
- slide 5 (5/8): 16:9, non-blank, footer present
- slide 6 (6/8): 16:9, non-blank, footer present
- slide 7 (7/8): 16:9, non-blank, footer present
- slide 8 (8/8): 16:9, non-blank, footer present
- slide 9 (A1/A13): 16:9, non-blank, footer present
- slide 10 (A2/A13): 16:9, non-blank, footer present
- slide 11 (A3/A13): 16:9, non-blank, footer present
- slide 12 (A4/A13): 16:9, non-blank, footer present
- slide 13 (A5/A13): 16:9, non-blank, footer present
- slide 14 (A6/A13): 16:9, non-blank, footer present
- slide 15 (A7/A13): 16:9, non-blank, footer present
- slide 16 (A8/A13): 16:9, non-blank, footer present
- slide 17 (A9/A13): 16:9, non-blank, footer present
- slide 18 (A10/A13): 16:9, non-blank, footer present
- slide 19 (A11/A13): 16:9, non-blank, footer present
- slide 20 (A12/A13): 16:9, non-blank, footer present
- slide 21 (A13/A13): 16:9, non-blank, footer present
- internal PDF navigation: Slide 5 -> A1/A2, Slide 6 -> A3/A4/A5, A1..A5 -> Back to Main verified

- Directory structure, vector figures, raster PNG assets, 16:9 pages, required values, and provenance checks passed.
- Slide 02 shows Rack 0 / Node 0 / Node 1 configurable analytical links.
- Slide 03 validates KV transfer timing against configured bandwidth/latency and notes the prefill virtual rank limitation.
- Slide 04 presents conceptual compute-transfer overlap timelines and matches CSV TTFT / overlap values.
- Main slides use 1/8..8/8 numbering; appendix slides use A1/A13..A13/A13 numbering with distinct eyebrows and bidirectional PDF hyperlinks.
- Slides 05--06 present concise TokenCake overviews (workloads, bottlenecks, optimization targets) linking to Appendix A1--A5.
- Helium main slides 07--08 link to A6--A13; all Helium appendices link back to the correct main page.
- Appendix A1--A5 provide supplementary deep dives (workflow structure, native Table 1, temporal/spatial/coordinated scheduling) with Back to Main links and no QoR charts or Observation/Source footers.

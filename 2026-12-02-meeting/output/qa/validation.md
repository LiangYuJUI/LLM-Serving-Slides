# Build and PDF validation

- PASS: EcoServe has 8 main slides and 29 backup slides (37 total).
- PASS: EcoServe 35 links match semantic targets; at most one per slide, placed above the page number; all backup returns validated.
- PASS: Paper Review has 16 main slides and 17 backup slides (33 total).
- PASS: Research Discussion has 7 main slides and zero backup slides.
- PASS: each deck compiled twice with pdfLaTeX, locally and from its standalone ZIP.
- PASS: local and extracted ZIP PDFs match in text and rendered pixels.
- PASS: 16:9 page dimensions, declared page numbering, text/image bounds, and PDF readability checks.
- PASS: 46 internal links resolve to valid PDF pages; every backup page has a return link.
- PASS: no actionable overfull or missing-character LaTeX warnings in local or ZIP builds.
- Paper Review pre-build PDF text/pixels/link destinations preserved: False; original ZIP preserved: False.
- Visual montages and full-resolution page renders are in this directory.
- EcoServe renders and full-resolution page renders are in this directory.
- PASS: Kareto and Research Discussion PDF/ZIP hashes match the pre-task values.
- EcoServe pages 1–37 were rendered for visual review; automated checks do not replace visual inspection.

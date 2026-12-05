# Build and PDF validation

- PASS: Motivation deck has 3 pages and zero backup slides.
- PASS: pdfLaTeX compiled the local source and the extracted Overleaf ZIP twice.
- PASS: local and ZIP PDFs match in extracted text and rendered pixels.
- PASS: pages are 16:9, text stays inside the page, and numbering is 1/3–3/3.
- PASS: no Overfull or Underfull vbox warnings.
- PASS: This Week's Focus appears once, on page 2.
- PASS: page text has no Source, Citation, or arXiv footer line.
- PASS: Overleaf ZIP contains main.tex and README.txt only.
- Full-page renders are in pages/; motivation-montage.png is the contact sheet.

## Visual inspection

Reviewed `pages/motivation-01.png` through `motivation-03.png` at the rendered resolution.

- PASS: Page 1 follows the December 2 cover: eyebrow, two-line title, accent subtitle, short rule, scope line, and the Research Discussion / date row. The title is 22.5 pt so `Carbon-Aware Multi-Model LLM Serving` stays on one line; at 23 pt it wraps before `Serving`.
- PASS: Pages 2 and 3 use the same card positions. Measured title baselines are 59.0 pt, 122.1 pt, and 185.2 pt on both pages.
- PASS: Only M1 uses the mint card and `This Week's Focus`. M2–M6 use the same lilac card.
- PASS: Body text and related-work lines sit inside the cards, including the long M2 sentence. No overlap with the footer.
- PASS: Footers contain the takeaway and `n / 3` only. No source, citation, arXiv line, or paper page number.
- PASS: No clipped card, colliding lines, or text outside the page. The log has no Overfull box.

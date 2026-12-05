# Build and PDF validation

- PASS: Motivation deck has 6 pages and zero backup slides.
- PASS: pdfLaTeX compiled the local source and the extracted Overleaf ZIP twice.
- PASS: local and ZIP PDFs match in extracted text and rendered pixels.
- PASS: pages are 16:9, text stays inside the page, and numbering is 1/6–6/6.
- PASS: no Overfull or Underfull vbox warnings.
- PASS: This Week's Focus appears once, on page 2.
- PASS: page text has no Source, Citation, or arXiv footer line.
- PASS: Overleaf ZIP contains main.tex and README.txt only.
- Full-page renders are in pages/; motivation-montage.png is the contact sheet.

## Visual inspection

Reviewed `pages/motivation-01.png` through `motivation-06.png` after the six-page build.

- PASS: Pages 1–3 keep the previous wording. Only the page count in the footer changes from n/3 to n/6.
- PASS: Page 4 uses the mint/lilac 2×2 cards and a full-width synthesis bar. The bar clears the takeaway.
- PASS: Page 5 keeps the controlled and application panels readable. The token table is labeled as proposed profiling settings.
- PASS: Page 6 places Azure and ServeGen above a wider Mooncake card. The published counts sit inside the card, and the takeaway does not overlap them.
- PASS: This Week's Focus remains only on page 2. Footers contain the takeaway and page number only.
- PASS: No Overfull box, clipped table, or text outside the page.

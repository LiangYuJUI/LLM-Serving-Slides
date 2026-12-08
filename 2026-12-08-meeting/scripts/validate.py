#!/usr/bin/env python3
"""Check the December 8 motivation deliverables against the manifest."""
import hashlib, json
from pathlib import Path

root = Path(__file__).resolve().parents[1]
manifest = json.loads((root / "deck_manifest.json").read_text())
report = json.loads((root / "output/qa/validation.json").read_text())
key = "2026-12-08-Motivation"
cfg = manifest[key]
data = report[key]
assert data["pages"] == cfg["main_slides"] == 20
assert data["backup_slides"] == cfg["backup_slides"] == 0
assert data["local_zip_text_pixel_match"]
assert data["local_warning_count"] == data["zip_warning_count"] == 0
assert data["focus_label_pages"] == [2]
pdf = root / "output/pdf" / cfg["pdf_filename"]
archive = root / "output/overleaf" / cfg["zip_filename"]
assert hashlib.sha256(pdf.read_bytes()).hexdigest() == data["pdf_sha256"]
assert hashlib.sha256(archive.read_bytes()).hexdigest() == data["zip_sha256"]
for phrase in cfg["required_text"]:
    assert any(phrase in page for page in data["page_text"]), phrase
assert data["page_text"][1].count("This Week's Focus") == 1
for index, page in enumerate(data["page_text"]):
    if index != 1:
        assert "This Week's Focus" not in page, index
for path in [
    "2026-12-08-Motivation.tex",
    "experiment-frames.tex",
    "2026-12-08-Motivation-SPEC.md",
    "2026-12-08-Motivation-Evidence.md",
    "README.md",
    "deck_manifest.json",
    "output/pdf/2026-12-08-Motivation.pdf",
    "output/overleaf/Motivation.zip",
    "output/qa/validation.md",
    "output/qa/motivation-montage.png",
    "output/qa/pages/motivation-01.png",
    "output/qa/pages/motivation-02.png",
    "output/qa/pages/motivation-03.png",
    "output/qa/pages/motivation-04.png",
    "output/qa/pages/motivation-05.png",
    "output/qa/pages/motivation-06.png",
    "output/qa/pages/motivation-07.png",
    "output/qa/pages/motivation-08.png",
    "output/qa/pages/motivation-09.png",
    "output/qa/pages/motivation-10.png",
    "output/qa/pages/motivation-11.png",
    "output/qa/pages/motivation-12.png",
    "output/qa/pages/motivation-13.png",
    "output/qa/pages/motivation-14.png",
    "output/qa/pages/motivation-15.png",
    "output/qa/pages/motivation-16.png",
    "output/qa/pages/motivation-17.png",
    "output/qa/pages/motivation-18.png",
    "output/qa/pages/motivation-19.png",
    "output/qa/pages/motivation-20.png",
    "figures/dynamollm-table-i-energy-request-length.pdf",
]:
    assert (root / path).is_file(), path
assert "\n".join(data["page_text"]).count("Not Measured Data") == 5
print("PASS: 20-page motivation deck, evidence, ZIP, and renders are present.")

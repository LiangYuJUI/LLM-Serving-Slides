#!/usr/bin/env python3
"""Validate manifest-driven outputs and required evidence/navigation coverage."""
import hashlib, json, re
from pathlib import Path

root = Path(__file__).resolve().parents[1]
manifest = json.loads((root / "deck_manifest.json").read_text())
report = json.loads((root / "output/qa/validation.json").read_text())
review_key = "2026-12-02-Paper-Review"
discussion_key = "2026-12-02-Research-Discussion"
review = report[review_key]
discussion = report[discussion_key]
expected_review = manifest[review_key]
expected_discussion = manifest[discussion_key]
assert review["main_slides"] == expected_review["main_slides"]
assert review["backup_slides"] == expected_review["backup_slides"]
assert review["pages"] == expected_review["main_slides"] + expected_review["backup_slides"]
assert discussion["pages"] == expected_discussion["main_slides"]
assert discussion["backup_slides"] == expected_discussion["backup_slides"] == 0
assert len(expected_discussion["titles"]) == discussion["pages"]
assert review["local_zip_text_pixel_match"] and discussion["local_zip_text_pixel_match"]
assert review["local_warning_count"] == review["zip_warning_count"] == 0
assert discussion["local_warning_count"] == discussion["zip_warning_count"] == 0
assert len(review["internal_links"]) >= expected_review["backup_slides"]
for page in range(expected_review["main_slides"] + 1, review["pages"] + 1):
    assert any(link["from"] == page for link in review["internal_links"]), page
research_text = "\n".join(discussion["page_text"])
assert "Carbon- and Power-Aware Multi-Tier KV Cache Management" in discussion["page_text"][0]
assert "for Heterogeneous GPU LLM Serving" in discussion["page_text"][0]
for number, title in enumerate(expected_discussion["titles"]):
    assert title in discussion["page_text"][number], (number + 1, title)
assert not re.search(r"Topic [ABC]:|Rank [123]|Heterogeneous GPU Racks|Revised Research Scope", research_text)
for key, cfg in manifest.items():
    data = report[key]
    pdf = root / "output/pdf" / cfg.get("pdf_filename", f"{key}.pdf")
    archive = root / "output/overleaf" / ("Paper-Review.zip" if key == review_key else "Research-Discussion.zip")
    assert hashlib.sha256(pdf.read_bytes()).hexdigest() == data["pdf_sha256"]
    assert hashlib.sha256(archive.read_bytes()).hexdigest() == data["zip_sha256"]
    assert data["local_zip_link_match"]
for path in [
    "2026-12-02-Paper-Review-Evidence.md", "2026-12-02-Research-Discussion-Evidence.md",
    "2026-12-02-Research-Discussion-SPEC.md", "README.md", "deck_manifest.json",
    "output/pdf/2026-12-02-Kareto.pdf", "output/overleaf/Paper-Review.zip",
    "output/qa/paper-review-montage.png",
    "output/pdf/2026-12-02-Research-Discussion.pdf", "output/overleaf/Research-Discussion.zip",
    "output/qa/research-discussion-montage.png",
]:
    assert (root / path).is_file(), path
for prefix, count in [("paper-review", review["pages"]), ("research-discussion", discussion["pages"])]:
    renders = list((root / "output/qa/pages").glob(f"{prefix}-*.png"))
    assert len(renders) == count, (prefix, len(renders), count)
    for page in range(1, count + 1):
        assert (root / "output/qa/pages" / f"{prefix}-{page:02}.png").is_file()
evidence = (root / "2026-12-02-Paper-Review-Evidence.md").read_text()
for status in ["Verified from primary source", "Conceptual illustration", "Proposed research direction", "Hypothesis to validate", "Needs further verification"]:
    assert status in evidence, status
    assert status in (root / "2026-12-02-Research-Discussion-Evidence.md").read_text(), status
print(f"PASS: {review['main_slides']} main + {review['backup_slides']} backup slides, Research Discussion {discussion['pages']} pages, links and deliverables valid.")

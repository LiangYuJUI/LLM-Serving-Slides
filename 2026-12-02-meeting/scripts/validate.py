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
    default_zip = "Paper-Review.zip" if key == review_key else "Research-Discussion.zip"
    archive = root / "output/overleaf" / cfg.get("zip_filename", default_zip)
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
for prefix, count in [("paper-review", review["pages"]), ("research-discussion", discussion["pages"]),
                      (manifest.get("2026-12-02-EcoServe", {}).get("qa_prefix", "ecoserve"),
                       report.get("2026-12-02-EcoServe", {}).get("pages", 0))]:
    if not count:
        continue
    renders = list((root / "output/qa/pages").glob(f"{prefix}-*.png"))
    assert len(renders) == count, (prefix, len(renders), count)
    for page in range(1, count + 1):
        assert (root / "output/qa/pages" / f"{prefix}-{page:02}.png").is_file()
evidence = (root / "2026-12-02-Paper-Review-Evidence.md").read_text()
for status in ["Verified from primary source", "Conceptual illustration", "Proposed research direction", "Hypothesis to validate", "Needs further verification"]:
    assert status in evidence, status
    assert status in (root / "2026-12-02-Research-Discussion-Evidence.md").read_text(), status
print(f"PASS: {review['main_slides']} main + {review['backup_slides']} backup slides, Research Discussion {discussion['pages']} pages, links and deliverables valid.")
if "2026-12-02-EcoServe" in report:
    eco = report["2026-12-02-EcoServe"]
    cfg = manifest["2026-12-02-EcoServe"]
    assert eco["main_slides"] == cfg["main_slides"] == 8
    assert eco["backup_slides"] == cfg["backup_slides"] == 29
    assert eco["pages"] == 37 and eco["local_zip_text_pixel_match"] and eco["local_zip_link_match"]
    assert eco["local_warning_count"] == eco["zip_warning_count"] == 0
    assert len(eco["protected_artifacts_unchanged"]) == 4
    assert len(eco["internal_links"]) >= cfg["backup_slides"]
    for page in range(cfg["main_slides"] + 1, eco["pages"] + 1):
        assert any(link["from"] == page for link in eco["internal_links"]), page

    tex = (root / "2026-12-02-EcoServe.tex").read_text()
    frames = re.findall(r"\\begin\{frame\}([\s\S]*?)\\end\{frame\}", tex)
    assert len(frames) == eco["pages"]
    anchor_page, expected_links = {}, {}
    for page, frame in enumerate(frames, start=1):
        for anchor in re.findall(r"\\target\{([^}]+)\}", frame):
            assert anchor not in anchor_page, ("duplicate semantic frame target", anchor)
            anchor_page[anchor] = page
        links = re.findall(r"\\(?:hyperlink|back|setnavbutton|setnavreturn)\{([^}]+)\}", frame)
        assert len(links) <= 1, ("more than one source hyperlink on slide", page, links)
        expected_links[page] = links
        for target in links:
            assert target in anchor_page or re.search(r"\\target\{" + re.escape(target) + r"\}", tex), (page, target)
    actual_links = {(link["from"], link["to"]) for link in eco["internal_links"]}
    page_width, page_height = eco["page_dimensions_pt"]
    for link in eco["internal_links"]:
        x0, y0, x1, y1 = link["rect_pt"]
        assert x0 >= -1 and x1 <= page_width - 10, ("footer link horizontal placement", link)
        assert page_height - 40 <= y0 < y1 <= page_height - 8, ("footer link vertical placement", link)
    for source_page, targets in expected_links.items():
        for target in targets:
            assert (source_page, anchor_page[target]) in actual_links, ("semantic link mismatch", source_page, target, anchor_page[target])
    for page in range(cfg["main_slides"] + 1, eco["pages"] + 1):
        assert re.search(r"\\back\{", frames[page - 1]), ("backup page lacks semantic return link", page)

    nav = cfg["strategy_navigation"]
    strategy_main = anchor_page[nav["main_target"]]
    for target in nav["button_backup_targets"].values():
        assert (strategy_main, anchor_page[target]) in actual_links, ("4R button destination", target)
    for target in nav["return_backup_targets"]:
        assert (anchor_page[target], strategy_main) in actual_links, ("4R backup return", target)
    resource = cfg["resource_navigation"]
    for main_target, buttons in resource["button_backup_targets"].items():
        for target in buttons.values():
            assert (anchor_page[main_target], anchor_page[target]) in actual_links, ("resource slide button destination", main_target, target)
    for backup_target, main_target in resource["return_backup_targets"].items():
        assert (anchor_page[backup_target], anchor_page[main_target]) in actual_links, ("resource backup return", backup_target, main_target)
    assert (anchor_page["main-architecture"], anchor_page[resource["architecture_reference_target"]]) in actual_links, "Main architecture link"

    assert len(cfg["titles"]) == 7 and len(cfg["backup_titles"]) == 29
    for path in ["2026-12-02-EcoServe.tex", "2026-12-02-EcoServe-SPEC.md", "2026-12-02-EcoServe-Evidence.md"]:
        assert (root / path).is_file(), path
    eco_evidence = (root / "2026-12-02-EcoServe-Evidence.md").read_text()
    for phrase in ["Main 06; B21–B22", "Main 07; B12, B23", "does not state a minutes-to-hours interval"]:
        assert phrase in eco_evidence, phrase
    print("PASS: EcoServe 8+29 pages, semantic links/returns, standalone package, renders and evidence register valid.")

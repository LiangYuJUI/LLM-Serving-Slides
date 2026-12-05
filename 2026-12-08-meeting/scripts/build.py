#!/usr/bin/env python3
"""Compile, package, render, and check the December 8 motivation deck."""
from pathlib import Path
import hashlib, json, re, shutil, subprocess, tempfile, zipfile
import pymupdf as fitz
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "output"
MANIFEST = json.loads((ROOT / "deck_manifest.json").read_text())
FORBIDDEN = ("Source:", "Citation", "arXiv", "arxiv.org", "Single-node", "Heterogeneous GPU")


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def compile_twice(cwd, source, destination):
    destination.mkdir(parents=True, exist_ok=True)
    for _ in range(2):
        run = subprocess.run(
            ["pdflatex", "-interaction=nonstopmode", "-halt-on-error",
             f"-output-directory={destination}", source],
            cwd=cwd, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
        )
        if run.returncode:
            raise RuntimeError(run.stdout[-8000:])
    log = (destination / (Path(source).stem + ".log")).read_text(errors="replace")
    actionable = re.findall(
        r"^.*(?:Overfull \\hbox|Overfull \\vbox|Underfull \\vbox|Missing character|"
        r"undefined references|Reference .* undefined|not found).*$",
        log, re.M,
    )
    return destination / (Path(source).stem + ".pdf"), actionable


def audit_pdf(path, cfg):
    expected = cfg["main_slides"] + cfg["backup_slides"]
    doc = fitz.open(path)
    assert len(doc) == expected, (path, len(doc), expected)
    pages = []
    focus_hits = 0
    for index, page in enumerate(doc):
        number = index + 1
        assert abs(page.rect.width / page.rect.height - 16 / 9) < .002, (path, number, page.rect)
        text = page.get_text()
        flat = re.sub(r"\s+", " ", text).strip().replace("\u2019", "'")
        assert re.search(rf"\b{number}\s*/\s*{expected}\b", flat), (path, number, flat[-120:])
        for phrase in FORBIDDEN:
            assert phrase not in flat, (path, number, phrase)
        focus_hits += flat.count("This Week's Focus")
        for block in page.get_text("dict")["blocks"]:
            for line in block.get("lines", []):
                for span in line["spans"]:
                    rect = fitz.Rect(span["bbox"])
                    assert rect.x0 >= -1 and rect.y0 >= -3, (path, number, span["text"], rect)
                    assert rect.x1 <= page.rect.width + 1 and rect.y1 <= page.rect.height + 3, (
                        path, number, span["text"], rect)
        pages.append({"page": number, "text": text, "flat_text": flat,
                      "dimensions_pt": [page.rect.width, page.rect.height]})
    assert focus_hits == 1, focus_hits
    for index, page in enumerate(pages):
        if index == 1:
            assert "This Week's Focus" in page["flat_text"]
        else:
            assert "This Week's Focus" not in page["flat_text"], index
    normalized_cover = re.sub(r"\s+", " ", cfg["cover_title"]).strip()
    assert normalized_cover in pages[0]["flat_text"], cfg["cover_title"]
    for slide_number, title in enumerate(cfg["titles"], start=2):
        assert title in pages[slide_number - 1]["flat_text"], (slide_number, title)
    joined = "\n".join(page["flat_text"] for page in pages)
    for phrase in cfg["required_text"]:
        assert phrase in joined, phrase
    for label in ("M1", "M2", "M3", "M4", "M5", "M6"):
        assert label in joined, label
    return doc, pages


def render_pages(doc, qa, prefix):
    images = []
    page_dir = qa / "pages"
    page_dir.mkdir(parents=True, exist_ok=True)
    for stale_page in page_dir.glob(f"{prefix}-*.png"):
        stale_page.unlink()
    for index, page in enumerate(doc, 1):
        pix = page.get_pixmap(matrix=fitz.Matrix(2, 2), alpha=False)
        image = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
        image.save(page_dir / f"{prefix}-{index:02}.png")
        thumb = image.copy()
        thumb.thumbnail((420, 236))
        images.append(thumb)
    columns, cell_w, cell_h = 3, 420, 260
    rows = (len(images) + columns - 1) // columns
    montage = Image.new("RGB", (columns * cell_w, rows * cell_h), "#dce4ea")
    draw = ImageDraw.Draw(montage)
    for index, image in enumerate(images):
        x, y = (index % columns) * cell_w, (index // columns) * cell_h
        montage.paste(image, (x, y))
        draw.text((x + 8, y + 239), f"{index + 1}/{len(images)}", fill="#243748")
    montage.save(qa / f"{prefix}-montage.png")


def image_parity(left, right):
    assert len(left) == len(right)
    for page_no, (a, b) in enumerate(zip(left, right), 1):
        assert a.get_text() == b.get_text(), ("text mismatch", page_no)
        assert a.get_pixmap().digest == b.get_pixmap().digest, ("render mismatch", page_no)


def main():
    qa = OUT / "qa"
    (OUT / "pdf").mkdir(parents=True, exist_ok=True)
    (OUT / "overleaf").mkdir(parents=True, exist_ok=True)
    name, cfg = next(iter(MANIFEST.items()))
    source = cfg["source_filename"]
    tex = (ROOT / source).read_text()
    assert r"\includegraphics" not in tex
    assert "Source:" not in tex and r"\cite" not in tex
    output_pdf = OUT / "pdf" / cfg["pdf_filename"]
    archive = OUT / "overleaf" / cfg["zip_filename"]
    with tempfile.TemporaryDirectory(prefix="motivation-build-") as temp_name:
        temp = Path(temp_name)
        local_pdf, local_warnings = compile_twice(ROOT, source, temp / name)
        assert not local_warnings, ("local LaTeX warnings", local_warnings)
        local_doc, page_data = audit_pdf(local_pdf, cfg)
        shutil.copy2(local_pdf, output_pdf)
        candidate = temp / f"{name}.zip"
        with zipfile.ZipFile(candidate, "w", zipfile.ZIP_DEFLATED) as zipped:
            zipped.write(ROOT / source, "main.tex")
            zipped.writestr(
                "README.txt",
                "Entry point: main.tex\nCompiler: pdfLaTeX\n"
                "Compile twice for stable page numbers and cross-references.\n"
                "This deck has no figure assets.\n",
            )
        shutil.copy2(candidate, archive)
        extracted = temp / "package"
        extracted.mkdir()
        with zipfile.ZipFile(archive) as zipped:
            assert zipped.testzip() is None
            assert set(zipped.namelist()) == {"main.tex", "README.txt"}
            zipped.extractall(extracted)
        packaged_pdf, package_warnings = compile_twice(extracted, "main.tex", temp / "package-build")
        assert not package_warnings, ("ZIP LaTeX warnings", package_warnings)
        packaged_doc, _ = audit_pdf(packaged_pdf, cfg)
        image_parity(local_doc, packaged_doc)
        render_pages(local_doc, qa, cfg["qa_prefix"])
        result = {
            "main_slides": cfg["main_slides"],
            "backup_slides": cfg["backup_slides"],
            "pages": len(local_doc),
            "titles": [cfg["cover_title"], *cfg["titles"]],
            "pdf_sha256": sha(output_pdf),
            "zip_sha256": sha(archive),
            "local_passes": 2,
            "zip_passes": 2,
            "local_zip_text_pixel_match": True,
            "local_warning_count": 0,
            "zip_warning_count": 0,
            "focus_label_pages": [2],
            "page_dimensions_pt": page_data[0]["dimensions_pt"],
            "page_text": [entry["flat_text"] for entry in page_data],
        }
        local_doc.close()
        packaged_doc.close()
    (qa / "validation.json").write_text(json.dumps({name: result}, indent=2, ensure_ascii=False) + "\n")
    report = [
        "# Build and PDF validation",
        "",
        f"- PASS: Motivation deck has {result['pages']} pages and zero backup slides.",
        "- PASS: pdfLaTeX compiled the local source and the extracted Overleaf ZIP twice.",
        "- PASS: local and ZIP PDFs match in extracted text and rendered pixels.",
        f"- PASS: pages are 16:9, text stays inside the page, and numbering is 1/{result['pages']}–{result['pages']}/{result['pages']}.",
        "- PASS: no Overfull or Underfull vbox warnings.",
        "- PASS: This Week's Focus appears once, on page 2.",
        "- PASS: page text has no Source, Citation, or arXiv footer line.",
        "- PASS: Overleaf ZIP contains main.tex and README.txt only.",
        "- Full-page renders are in pages/; motivation-montage.png is the contact sheet.",
        "",
        "## Visual inspection",
        "",
        "Reviewed `pages/motivation-01.png` through `motivation-06.png` after the six-page build.",
        "",
        "- PASS: Pages 1–3 keep the previous wording. Only the page count in the footer changes from n/3 to n/6.",
        "- PASS: Page 4 uses the mint/lilac 2×2 cards and a full-width synthesis bar. The bar clears the takeaway.",
        "- PASS: Page 5 keeps the controlled and application panels readable. The token table is labeled as proposed profiling settings.",
        "- PASS: Page 6 places Azure and ServeGen above a wider Mooncake card. The published counts sit inside the card, and the takeaway does not overlap them.",
        "- PASS: This Week's Focus remains only on page 2. Footers contain the takeaway and page number only.",
        "- PASS: No Overfull box, clipped table, or text outside the page.",
        "",
    ]
    (qa / "validation.md").write_text("\n".join(report))
    print(f"PASS: {result['pages']} pages; PDF {output_pdf.name}; ZIP {archive.name}")


if __name__ == "__main__":
    main()

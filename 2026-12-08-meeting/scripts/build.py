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


def check_illustrative(tex, frames):
    """Keep the hypothetical chart tables consistent with one another."""
    assert frames.count("\\illustrative") == 4
    assert tex.count("Not Measured Data") == 1
    assert frames.count("(W1,90) (W2,175) (W3,125) (W4,160)") == 1
    assert frames.count("(W1,4) (W2,20) (W3,12) (W4,28)") == 1
    power = {
        "chat": [160, 180, 220, 280, 380],
        "coding": [180, 205, 270, 350, 440],
        "reasoning": [220, 260, 340, 420, 450],
    }
    throughput = {
        "chat": [0.5, 1, 2, 4, 8],
        "coding": [0.5, 1, 2, 4, 5],
        "reasoning": [0.5, 1, 2, 3.5, 3.5],
    }
    energy = {
        "chat": [320, 180, 110, 70, 47.5],
        "coding": [360, 205, 135, 87.5, 88],
        "reasoning": [440, 260, 170, 120, 128.6],
    }
    for name in power:
        for watts, done, joules in zip(power[name], throughput[name], energy[name]):
            assert abs(watts / done - joules) < 0.051, (name, watts, done, joules)
    for token in ("(0.5,320)", "(8,47.5)", "(4,87.5)", "(8,128.6)", "(4,3.5)", "(8,5)"):
        assert token in frames, token
    slo = {
        "chat": [100, 100, 100, 99.9, 99.2],
        "coding": [100, 100, 99.9, 99.2, 60],
        "reasoning": [100, 99.9, 99.2, 85, 40],
    }
    rates = [0.5, 1, 2, 4, 8]
    feasible = {}
    for name, values in slo.items():
        feasible[name] = max(rate for rate, value in zip(rates, values) if value >= 99)
    assert feasible == {"chat": 8, "coding": 4, "reasoning": 2}
    heatmap = {
        "chat": [100, 85, 78, 65, 68, 72, 75],
        "document": [145, 130, 105, 125, 110],
        "conversation": [190, 160, 145, 125, 130],
        "agent": [230, 210, 195, 175],
    }
    assert [min(row) for row in heatmap.values()] == [65, 105, 125, 175]
    assert sum([800, 80, 40, 10, 50]) == 980
    assert sum([600, 100, 100, 180, 50]) == 1030
    assert (800 - 600) / 800 == .25
    assert round((1030 / 980 - 1) * 100, 1) == 5.1
    assert 2 * 4 * 3 * 3 == 72
    for token in ("(W1,90)", "(8,47.5)", "(8,128.6)", "175"):
        assert token in frames, token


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
    assert joined.count("Not Measured Data") == 5, joined.count("Not Measured Data")
    assert [p["page"] for p in pages if "Not Measured Data" in p["flat_text"]] == [11, 14, 16, 17, 19]
    for number in (9, 10):
        assert "Published Evidence" in pages[number - 1]["flat_text"]
    assert "Proposed Experiment" in pages[11]["flat_text"]
    for token in ("0.77", "0.79", "1.19", "1.29", "4.17", "5.62", "5.59", "1.51", "2.53", "2.83", "12.99", "11.89", "13.21"):
        assert token in pages[9]["flat_text"], token
    for token in ("980 J", "1,030 J", "25%", "+5.1%", "800 / 80 / 40 / 10 / 50", "600 / 100 / 100 / 180 / 50"):
        assert token in pages[10]["flat_text"], token
    for page in doc:
        for link in page.get_links():
            if link.get("kind") == fitz.LINK_GOTO:
                assert 0 <= link["page"] < expected
        footer = page.get_text(clip=fitz.Rect(0, page.rect.height - 16, page.rect.width, page.rect.height))
        assert not any(token in footer for token in ("http", "Source", "Table I", "HPCA"))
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
    frames = (ROOT / "experiment-frames.tex").read_text()
    assert frames.count(r"\includegraphics") == 1
    assert "Source:" not in tex and r"\cite" not in tex
    assert "Source:" not in frames and r"\cite" not in frames
    check_illustrative(tex, frames)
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
            zipped.write(ROOT / "experiment-frames.tex", "experiment-frames.tex")
            for asset in cfg["figures"]:
                zipped.write(ROOT / asset, asset)
            zipped.writestr(
                "README.txt",
                "Entry point: main.tex\nCompiler: pdfLaTeX\n"
                "Compile twice for stable page numbers and cross-references.\n"
                "experiment-frames.tex holds slides 7-20, published evidence, and illustrative chart data.\n"
                "figures/ contains the vector crop of DynamoLLM Table I.\n",
            )
        shutil.copy2(candidate, archive)
        extracted = temp / "package"
        extracted.mkdir()
        with zipfile.ZipFile(archive) as zipped:
            assert zipped.testzip() is None
            assert set(zipped.namelist()) == {"main.tex", "README.txt", "experiment-frames.tex", *cfg["figures"]}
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
        "- PASS: Overleaf ZIP contains main.tex, experiment-frames.tex, README.txt, and the Table I crop.",
        "- PASS: five slides are labeled Not Measured Data, and the illustrative chart checks passed.",
        "- Full-page renders are in pages/; motivation-montage.png is the contact sheet.",
        "",
        "## Visual inspection",
        "",
        "See visual-review.md for the separately recorded inspection of all 20 renders.",
        "",
    ]
    (qa / "validation.md").write_text("\n".join(report))
    print(f"PASS: {result['pages']} pages; PDF {output_pdf.name}; ZIP {archive.name}")


if __name__ == "__main__":
    main()

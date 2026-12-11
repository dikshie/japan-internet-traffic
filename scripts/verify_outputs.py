#!/usr/bin/env python3
"""Verify PDF and PPTX page counts, dimensions, embedded content, and render PNG previews."""

from pathlib import Path
import pymupdf
from pptx import Presentation

ROOT = Path(__file__).resolve().parent.parent
PDF_PATH = ROOT / "output" / "japan_internet_traffic_202605_en.pdf"
PPTX_PATH = ROOT / "output" / "japan_internet_traffic_202605_en.pptx"
PREVIEW_DIR = ROOT / "build" / "preview"


def verify_pdf():
    assert PDF_PATH.exists(), f"Missing {PDF_PATH}"
    doc = pymupdf.open(PDF_PATH)
    assert len(doc) == 10, f"Expected 10 PDF pages, got {len(doc)}"
    PREVIEW_DIR.mkdir(parents=True, exist_ok=True)
    for idx, page in enumerate(doc):
        r = page.rect
        assert 835 <= r.width <= 850 and 590 <= r.height <= 605, (
            f"Page {idx+1} not A4 landscape: {r.width}x{r.height}"
        )
        pix = page.get_pixmap(dpi=150)
        pix.save(PREVIEW_DIR / f"page_{idx+1:02d}.png")
    print(f"PDF verified: {len(doc)} pages, A4 landscape, previews saved to {PREVIEW_DIR}")


def verify_pptx():
    assert PPTX_PATH.exists(), f"Missing {PPTX_PATH}"
    prs = Presentation(str(PPTX_PATH))
    assert len(prs.slides) == 10, f"Expected 10 PPTX slides, got {len(prs.slides)}"
    w_in = prs.slide_width.inches
    h_in = prs.slide_height.inches
    assert abs(w_in - 11.693) < 0.02 and abs(h_in - 8.268) < 0.02, f"Unexpected size {w_in}x{h_in}"
    for idx, slide in enumerate(prs.slides):
        texts = [sh.text_frame.text.strip() for sh in slide.shapes if sh.has_text_frame and sh.text_frame.text.strip()]
        pics = [sh for sh in slide.shapes if sh.shape_type == 13]  # PICTURE
        assert texts, f"Slide {idx+1} has no text"
        if idx > 0:
            assert pics, f"Content slide {idx+1} missing embedded chart/diagram picture"
    print(f"PPTX verified: {len(prs.slides)} slides ({w_in:.3f}x{h_in:.3f} in), all content slides have text + images.")


if __name__ == "__main__":
    verify_pdf()
    verify_pptx()

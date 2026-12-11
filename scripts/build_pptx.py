#!/usr/bin/env python3
"""Build 10-slide A4 landscape editable PowerPoint presentation (.pptx)."""

from pathlib import Path
from PIL import Image
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.util import Inches, Pt
from slide_content import SLIDES

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
OUTPUT = ROOT / "output"

W = Inches(11.693)
H = Inches(8.268)
FONT = "Helvetica Neue"

COLOR_MAP = {
    "normal": RGBColor(0x11, 0x11, 0x11),
    "red": RGBColor(0xD9, 0x1E, 0x18),
    "blue": RGBColor(0x1D, 0x5E, 0xC4),
    "green": RGBColor(0x0B, 0x87, 0x3E),
    "amber": RGBColor(0xD9, 0x82, 0x0B),
    "bold": RGBColor(0x11, 0x11, 0x11),
}


def add_picture_fit(slide, img_path: Path, left, top, max_w, max_h):
    with Image.open(img_path) as im:
        iw, ih = im.size
    ratio = min(max_w / iw, max_h / ih)
    w = int(iw * ratio)
    h = int(ih * ratio)
    x = int(left + (max_w - w) / 2)
    y = int(top + (max_h - h) / 2)
    slide.shapes.add_picture(str(img_path), x, y, width=w, height=h)


def add_header(slide, slide_data):
    tb = slide.shapes.add_textbox(Inches(0.35), Inches(0.14), Inches(10.99), Inches(0.42))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = p.add_run()
    r.text = slide_data["title"]
    r.font.name = FONT
    r.font.size = Pt(18)
    r.font.bold = True
    r.font.color.rgb = RGBColor(0x11, 0x11, 0x11)

    if "subtitle_right" in slide_data:
        sb = slide.shapes.add_textbox(Inches(8.5), Inches(0.24), Inches(2.85), Inches(0.24))
        sp = sb.text_frame.paragraphs[0]
        sp.alignment = PP_ALIGN.RIGHT
        sr = sp.add_run()
        sr.text = slide_data["subtitle_right"]
        sr.font.name = FONT
        sr.font.size = Pt(9.5)
        sr.font.color.rgb = RGBColor(0x22, 0x22, 0x22)

    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.32), Inches(0.57), Inches(11.05), Inches(0.045))
    bar.fill.solid()
    bar.fill.fore_color.rgb = RGBColor(0x2C, 0x5F, 0xA8)
    bar.line.fill.background()


def add_summary_box(slide, bullets, top=Inches(0.68), height=Inches(0.75)):
    box = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.32), top, Inches(11.05), height)
    box.fill.solid()
    box.fill.fore_color.rgb = RGBColor(0xFF, 0xFF, 0xD6)
    box.line.color.rgb = RGBColor(0x33, 0x33, 0x33)
    box.line.width = Pt(1.2)
    tf = box.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = Inches(0.14)
    tf.margin_right = Inches(0.14)
    tf.margin_top = Inches(0.05)
    tf.margin_bottom = Inches(0.05)

    for idx, runs in enumerate(bullets):
        p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        p.space_after = Pt(2)
        bullet_run = p.add_run()
        bullet_run.text = "○ "
        bullet_run.font.name = FONT
        bullet_run.font.size = Pt(10.5)
        bullet_run.font.color.rgb = RGBColor(0x11, 0x11, 0x11)
        for txt, style in runs:
            r = p.add_run()
            r.text = txt
            r.font.name = FONT
            r.font.size = Pt(10.5)
            r.font.bold = style != "normal"
            r.font.color.rgb = COLOR_MAP[style]


def add_footnotes_footer(slide, slide_data, top=Inches(7.32), height=Inches(0.82)):
    tb = slide.shapes.add_textbox(Inches(0.32), top, Inches(10.55), height)
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    for idx, note in enumerate(slide_data["footnotes"]):
        p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        p.space_after = Pt(1)
        r = p.add_run()
        r.text = note
        r.font.name = FONT
        r.font.size = Pt(7.2)
        r.font.color.rgb = RGBColor(0x22, 0x22, 0x22)

    nb = slide.shapes.add_textbox(Inches(10.95), Inches(7.88), Inches(0.45), Inches(0.28))
    np_ = nb.text_frame.paragraphs[0]
    np_.alignment = PP_ALIGN.RIGHT
    nr = np_.add_run()
    nr.text = slide_data["num"]
    nr.font.name = FONT
    nr.font.size = Pt(11.5)
    nr.font.bold = True
    nr.font.color.rgb = RGBColor(0x22, 0x22, 0x22)


def add_text_line(slide, text, left, top, width, height, size=11, bold=True, color=RGBColor(0x11, 0x11, 0x11), align=PP_ALIGN.CENTER):
    tb = slide.shapes.add_textbox(left, top, width, height)
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    for idx, line in enumerate(text.split("\n")):
        p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        p.alignment = align
        r = p.add_run()
        r.text = line
        r.font.name = FONT
        r.font.size = Pt(size)
        r.font.bold = bold
        r.font.color.rgb = color


def build_pptx():
    prs = Presentation()
    prs.slide_width = W
    prs.slide_height = H
    blank = prs.slide_layouts[6]

    # Cover slide
    s0 = SLIDES[0]
    slide = prs.slides.add_slide(blank)
    badge = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(9.65), Inches(0.52), Inches(1.48), Inches(0.48))
    badge.fill.solid()
    badge.fill.fore_color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
    badge.line.color.rgb = RGBColor(0x22, 0x22, 0x22)
    badge.line.width = Pt(1.2)
    bp = badge.text_frame.paragraphs[0]
    bp.alignment = PP_ALIGN.CENTER
    br = bp.add_run()
    br.text = s0["badge"]
    br.font.name = FONT
    br.font.size = Pt(15)
    br.font.color.rgb = RGBColor(0x11, 0x11, 0x11)

    banner = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.80), Inches(2.65), Inches(10.09), Inches(1.65))
    banner.adjustments[0] = 0.14
    banner.fill.solid()
    banner.fill.fore_color.rgb = RGBColor(0xDF, 0xF3, 0xFA)
    banner.line.color.rgb = RGBColor(0x4A, 0x6A, 0x8A)
    banner.line.width = Pt(1.4)
    btf = banner.text_frame
    btf.word_wrap = True
    btf.vertical_anchor = MSO_ANCHOR.MIDDLE
    for idx, line in enumerate(s0["title"].split("\n")):
        p = btf.paragraphs[0] if idx == 0 else btf.add_paragraph()
        p.alignment = PP_ALIGN.CENTER
        r = p.add_run()
        r.text = line
        r.font.name = FONT
        r.font.size = Pt(25)
        r.font.bold = True
        r.font.color.rgb = RGBColor(0x11, 0x11, 0x11)

    add_text_line(slide, s0["date"] + "\n" + s0["org"], Inches(0.8), Inches(5.75), Inches(10.09), Inches(1.4),
                  size=14, bold=False, color=RGBColor(0x11, 0x11, 0x11))

    # Slide 1: Diagram
    s1 = SLIDES[1]
    slide = prs.slides.add_slide(blank)
    add_header(slide, s1)
    add_picture_fit(slide, ASSETS / "slide1_diagram.png", Inches(0.32), Inches(0.68), Inches(11.05), Inches(6.25))
    add_footnotes_footer(slide, s1, top=Inches(7.02), height=Inches(1.12))

    # Slide 2 & Slide 3: Full chart
    for idx, png_name in [(2, "s2_total_linear.png"), (3, "s3_total_semilog.png")]:
        sd = SLIDES[idx]
        slide = prs.slides.add_slide(blank)
        add_header(slide, sd)
        add_summary_box(slide, sd["bullets"], top=Inches(0.68), height=Inches(0.75))
        add_picture_fit(slide, ASSETS / png_name, Inches(0.32), Inches(1.50), Inches(11.05), Inches(5.40))
        add_footnotes_footer(slide, sd, top=Inches(7.00), height=Inches(1.15))

    # Slide 4: Per subscription + source line
    s4 = SLIDES[4]
    slide = prs.slides.add_slide(blank)
    add_header(slide, s4)
    add_summary_box(slide, s4["bullets"], top=Inches(0.68), height=Inches(0.75))
    add_picture_fit(slide, ASSETS / "s4_per_sub.png", Inches(0.32), Inches(1.48), Inches(11.05), Inches(5.15))
    add_text_line(slide, "Source: " + s4["source"], Inches(0.32), Inches(6.70), Inches(11.05), Inches(0.24),
                  size=7.4, bold=False, align=PP_ALIGN.LEFT)
    add_footnotes_footer(slide, s4, top=Inches(6.98), height=Inches(1.15))

    # Slide 5: Weekly/Hourly two columns
    s5 = SLIDES[5]
    slide = prs.slides.add_slide(blank)
    add_header(slide, s5)
    add_summary_box(slide, s5["bullets"], top=Inches(0.68), height=Inches(0.78))
    add_text_line(slide, s5["section_heading"], Inches(0.32), Inches(1.54), Inches(11.05), Inches(0.30), size=12)
    add_text_line(slide, s5["left_heading"], Inches(0.32), Inches(1.88), Inches(5.45), Inches(0.28),
                  size=11.5, color=COLOR_MAP["red"])
    add_text_line(slide, s5["right_heading"], Inches(5.92), Inches(1.88), Inches(5.45), Inches(0.28),
                  size=11.5, color=COLOR_MAP["blue"])
    add_picture_fit(slide, ASSETS / "s5_weekly_dl.png", Inches(0.32), Inches(2.20), Inches(5.45), Inches(4.80))
    add_picture_fit(slide, ASSETS / "s5_weekly_ul.png", Inches(5.92), Inches(2.20), Inches(5.45), Inches(4.80))
    add_footnotes_footer(slide, s5, top=Inches(7.35), height=Inches(0.80))

    # Slide 6: A1 & A2
    s6 = SLIDES[6]
    slide = prs.slides.add_slide(blank)
    add_header(slide, s6)
    add_summary_box(slide, s6["bullets"], top=Inches(0.68), height=Inches(0.75))
    add_text_line(slide, s6["left_heading"], Inches(0.32), Inches(1.52), Inches(5.45), Inches(0.34), size=10.2)
    add_text_line(slide, s6["right_heading"], Inches(5.92), Inches(1.52), Inches(5.45), Inches(0.34), size=10.2)
    add_picture_fit(slide, ASSETS / "s6_a1.png", Inches(0.32), Inches(1.90), Inches(5.45), Inches(4.85))
    add_picture_fit(slide, ASSETS / "s6_a2.png", Inches(5.92), Inches(1.90), Inches(5.45), Inches(4.85))
    add_footnotes_footer(slide, s6, top=Inches(6.92), height=Inches(1.22))

    # Slide 7: B1/C & B2
    s7 = SLIDES[7]
    slide = prs.slides.add_slide(blank)
    add_header(slide, s7)
    add_summary_box(slide, s7["bullets"], top=Inches(0.68), height=Inches(1.18))
    add_text_line(slide, s7["left_heading"], Inches(0.32), Inches(1.94), Inches(5.45), Inches(0.42), size=10.0)
    add_text_line(slide, s7["right_heading"], Inches(5.92), Inches(1.94), Inches(5.45), Inches(0.42), size=10.0)
    add_picture_fit(slide, ASSETS / "s7_b1_c.png", Inches(0.32), Inches(2.38), Inches(5.45), Inches(4.70))
    add_picture_fit(slide, ASSETS / "s7_b2.png", Inches(5.92), Inches(2.38), Inches(5.45), Inches(4.70))
    add_footnotes_footer(slide, s7, top=Inches(7.32), height=Inches(0.82))

    # Slide 8: B3 Overseas
    s8 = SLIDES[8]
    slide = prs.slides.add_slide(blank)
    add_header(slide, s8)
    add_summary_box(slide, s8["bullets"], top=Inches(0.68), height=Inches(0.75))
    add_text_line(slide, s8["chart_heading"], Inches(0.32), Inches(1.52), Inches(11.05), Inches(0.30), size=11.5)
    add_picture_fit(slide, ASSETS / "s8_b3.png", Inches(0.32), Inches(1.86), Inches(11.05), Inches(5.25))
    add_footnotes_footer(slide, s8, top=Inches(7.35), height=Inches(0.80))

    # Slide 9: Fixed vs Mobile
    s9 = SLIDES[9]
    slide = prs.slides.add_slide(blank)
    add_header(slide, s9)
    add_summary_box(slide, s9["bullets"], top=Inches(0.68), height=Inches(0.75))
    add_picture_fit(slide, ASSETS / "s9_fixed_mobile.png", Inches(0.32), Inches(1.50), Inches(11.05), Inches(5.30))
    add_footnotes_footer(slide, s9, top=Inches(6.95), height=Inches(1.20))

    OUTPUT.mkdir(parents=True, exist_ok=True)
    pptx_path = OUTPUT / "japan_internet_traffic_202605_en.pptx"
    prs.save(str(pptx_path))
    print(f"Generated {pptx_path}")


if __name__ == "__main__":
    build_pptx()

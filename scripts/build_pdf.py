#!/usr/bin/env python3
"""Build 10-page A4 landscape print-ready PDF presentation via headless Chrome."""

import html
import subprocess
from pathlib import Path
from slide_content import SLIDES

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
BUILD = ROOT / "build"
OUTPUT = ROOT / "output"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

CSS = """
@page {
  size: 297mm 210mm;
  margin: 0;
}
* { box-sizing: border-box; }
html, body {
  margin: 0;
  padding: 0;
  font-family: "Helvetica Neue", Helvetica, Arial, sans-serif;
  color: #111111;
  -webkit-print-color-adjust: exact;
  print-color-adjust: exact;
}
.slide {
  width: 297mm;
  height: 210mm;
  position: relative;
  overflow: hidden;
  page-break-after: always;
  background: #FFFFFF;
  padding: 6mm 8mm 5mm 8mm;
  display: flex;
  flex-direction: column;
}
.slide:last-child { page-break-after: auto; }

/* Cover slide */
.cover {
  justify-content: space-between;
  align-items: center;
  padding: 14mm 14mm 20mm 14mm;
}
.cover-badge-row {
  width: 100%;
  display: flex;
  justify-content: flex-end;
}
.cover-badge {
  border: 1.5px solid #222222;
  padding: 2mm 7mm;
  font-size: 16pt;
  font-weight: 500;
}
.cover-banner {
  width: 256mm;
  padding: 11mm 10mm;
  border-radius: 7mm;
  border: 1.6px solid #4A6A8A;
  background: linear-gradient(180deg, #D2EFF9 0%, #F4FAFC 50%, #BCE6F5 100%);
  text-align: center;
  font-size: 26pt;
  font-weight: 600;
  line-height: 1.32;
  color: #111111;
}
.cover-footer {
  text-align: center;
  font-size: 15pt;
  line-height: 1.75;
  color: #111111;
}

/* Header & Divider */
.header-row {
  position: relative;
  text-align: center;
  padding-bottom: 1.5mm;
}
.slide-title {
  font-size: 18.5pt;
  font-weight: 700;
  margin: 0;
  letter-spacing: -0.2px;
}
.subtitle-right {
  position: absolute;
  right: 0;
  bottom: 1.5mm;
  font-size: 10pt;
  font-weight: 500;
  color: #222222;
}
.divider {
  width: 100%;
  height: 1.2mm;
  background: #2C5FA8;
  margin-bottom: 2.5mm;
  flex-shrink: 0;
}

/* Key takeaway yellow box */
.summary-box {
  background: #FFFFD6;
  border: 1.4px solid #333333;
  padding: 2.2mm 4mm;
  margin-bottom: 2.2mm;
  font-size: 10.6pt;
  line-height: 1.42;
  flex-shrink: 0;
}
.summary-item {
  margin: 0.4mm 0;
  padding-left: 4.5mm;
  text-indent: -4.5mm;
}
.c-red { color: #D91E18; font-weight: 700; }
.c-blue { color: #1D5EC4; font-weight: 700; }
.c-green { color: #0B873E; font-weight: 700; }
.c-amber { color: #D9820B; font-weight: 700; }
.c-bold { font-weight: 700; }

/* Main body & charts */
.body-area {
  flex: 1;
  display: flex;
  flex-direction: column;
  justify-content: center;
  min-height: 0;
}
.chart-full {
  width: 100%;
  height: 100%;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
}
.chart-full img {
  max-width: 100%;
  max-height: 100%;
  object-fit: contain;
}
.two-col {
  display: flex;
  gap: 3mm;
  flex: 1;
  min-height: 0;
  align-items: stretch;
}
.col {
  flex: 1;
  display: flex;
  flex-direction: column;
  align-items: center;
  min-width: 0;
}
.col-title {
  font-size: 10.5pt;
  font-weight: 700;
  text-align: center;
  margin-bottom: 1mm;
  line-height: 1.25;
}
.col-title-red { color: #D91E18; font-size: 11.5pt; }
.col-title-blue { color: #1D5EC4; font-size: 11.5pt; }
.sec-title {
  font-size: 12pt;
  font-weight: 700;
  text-align: center;
  margin-bottom: 1.2mm;
}
.col img {
  width: 100%;
  max-height: 100%;
  object-fit: contain;
  flex: 1;
  min-height: 0;
}
.source-line {
  font-size: 7.4pt;
  color: #222222;
  margin-top: 0.8mm;
  line-height: 1.25;
}

/* Footnotes & slide number */
.footer-row {
  display: flex;
  justify-content: space-between;
  align-items: flex-end;
  gap: 4mm;
  margin-top: 1.2mm;
  flex-shrink: 0;
}
.footnotes {
  font-size: 7.3pt;
  line-height: 1.28;
  color: #222222;
  flex: 1;
}
.footnotes p { margin: 0.25mm 0; }
.slide-num {
  font-size: 11.5pt;
  font-weight: 700;
  color: #222222;
  min-width: 6mm;
  text-align: right;
}
"""


def render_runs(runs):
    cls_map = {
        "red": "c-red",
        "blue": "c-blue",
        "green": "c-green",
        "amber": "c-amber",
        "bold": "c-bold",
    }
    parts = []
    for text, style in runs:
        esc = html.escape(text)
        if style in cls_map:
            parts.append(f'<span class="{cls_map[style]}">{esc}</span>')
        else:
            parts.append(esc)
    return "".join(parts)


def summary_box(bullets):
    items = "".join(f'<div class="summary-item">&#9675; {render_runs(b)}</div>' for b in bullets)
    return f'<div class="summary-box">{items}</div>'


def footnotes_footer(slide_data):
    notes = "".join(f"<p>{html.escape(n)}</p>" for n in slide_data["footnotes"])
    return f'<div class="footer-row"><div class="footnotes">{notes}</div><div class="slide-num">{slide_data["num"]}</div></div>'


def header_block(slide_data):
    sub = ""
    if "subtitle_right" in slide_data:
        sub = f'<div class="subtitle-right">{html.escape(slide_data["subtitle_right"])}</div>'
    return (
        f'<div class="header-row"><h1 class="slide-title">{html.escape(slide_data["title"])}</h1>{sub}</div>'
        f'<div class="divider"></div>'
    )


def img_uri(filename):
    return (ASSETS / filename).as_uri()


def build_html():
    pages = []

    # Cover
    s0 = SLIDES[0]
    title_html = html.escape(s0["title"]).replace("\n", "<br>")
    org_html = html.escape(s0["org"]).replace("\n", "<br>")
    pages.append(f"""
    <section class="slide cover">
      <div class="cover-badge-row"><div class="cover-badge">{html.escape(s0["badge"])}</div></div>
      <div class="cover-banner">{title_html}</div>
      <div class="cover-footer">
        <div>{html.escape(s0["date"])}</div>
        <div>{org_html}</div>
      </div>
    </section>""")

    # Slide 1: Diagram
    s1 = SLIDES[1]
    pages.append(f"""
    <section class="slide">
      {header_block(s1)}
      <div class="body-area">
        <div class="chart-full"><img src="{img_uri('slide1_diagram.svg')}" alt="Traffic Types Diagram"></div>
      </div>
      {footnotes_footer(s1)}
    </section>""")

    # Slides 2 & 3: Single large chart
    for idx, svg_name in [(2, "s2_total_linear.svg"), (3, "s3_total_semilog.svg")]:
        sd = SLIDES[idx]
        pages.append(f"""
        <section class="slide">
          {header_block(sd)}
          {summary_box(sd["bullets"])}
          <div class="body-area">
            <div class="chart-full"><img src="{img_uri(svg_name)}" alt="Chart {idx}"></div>
          </div>
          {footnotes_footer(sd)}
        </section>""")

    # Slide 4: Per subscription + source line
    s4 = SLIDES[4]
    pages.append(f"""
    <section class="slide">
      {header_block(s4)}
      {summary_box(s4["bullets"])}
      <div class="body-area">
        <div class="chart-full"><img src="{img_uri('s4_per_sub.svg')}" alt="Traffic per Subscription"></div>
        <div class="source-line">Source: {html.escape(s4["source"])}</div>
      </div>
      {footnotes_footer(s4)}
    </section>""")

    # Slide 5: Weekly/Hourly two columns
    s5 = SLIDES[5]
    pages.append(f"""
    <section class="slide">
      {header_block(s5)}
      {summary_box(s5["bullets"])}
      <div class="body-area">
        <div class="sec-title">{html.escape(s5["section_heading"])}</div>
        <div class="two-col">
          <div class="col">
            <div class="col-title col-title-red">{html.escape(s5["left_heading"])}</div>
            <img src="{img_uri('s5_weekly_dl.svg')}" alt="Weekly Download">
          </div>
          <div class="col">
            <div class="col-title col-title-blue">{html.escape(s5["right_heading"])}</div>
            <img src="{img_uri('s5_weekly_ul.svg')}" alt="Weekly Upload">
          </div>
        </div>
      </div>
      {footnotes_footer(s5)}
    </section>""")

    # Slides 6 & 7: Two columns with chart headings
    for idx, left_svg, right_svg in [
        (6, "s6_a1.svg", "s6_a2.svg"),
        (7, "s7_b1_c.svg", "s7_b2.svg"),
    ]:
        sd = SLIDES[idx]
        lh = html.escape(sd["left_heading"]).replace("\n", "<br>")
        rh = html.escape(sd["right_heading"]).replace("\n", "<br>")
        pages.append(f"""
        <section class="slide">
          {header_block(sd)}
          {summary_box(sd["bullets"])}
          <div class="body-area">
            <div class="two-col">
              <div class="col">
                <div class="col-title">{lh}</div>
                <img src="{img_uri(left_svg)}" alt="Left Chart {idx}">
              </div>
              <div class="col">
                <div class="col-title">{rh}</div>
                <img src="{img_uri(right_svg)}" alt="Right Chart {idx}">
              </div>
            </div>
          </div>
          {footnotes_footer(sd)}
        </section>""")

    # Slide 8: Overseas B3
    s8 = SLIDES[8]
    pages.append(f"""
    <section class="slide">
      {header_block(s8)}
      {summary_box(s8["bullets"])}
      <div class="body-area">
        <div class="sec-title">{html.escape(s8["chart_heading"])}</div>
        <div class="chart-full"><img src="{img_uri('s8_b3.svg')}" alt="Overseas Traffic B3"></div>
      </div>
      {footnotes_footer(s8)}
    </section>""")

    # Slide 9: Fixed vs Mobile
    s9 = SLIDES[9]
    pages.append(f"""
    <section class="slide">
      {header_block(s9)}
      {summary_box(s9["bullets"])}
      <div class="body-area">
        <div class="chart-full"><img src="{img_uri('s9_fixed_mobile.svg')}" alt="Fixed vs Mobile Traffic"></div>
      </div>
      {footnotes_footer(s9)}
    </section>""")

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Tabulation Results of Internet Traffic in Japan (May 2026)</title>
<style>{CSS}</style>
</head>
<body>
{''.join(pages)}
</body>
</html>
"""


def main():
    BUILD.mkdir(parents=True, exist_ok=True)
    OUTPUT.mkdir(parents=True, exist_ok=True)
    html_path = BUILD / "slides.html"
    pdf_path = OUTPUT / "japan_internet_traffic_202605_en.pdf"
    html_path.write_text(build_html(), encoding="utf-8")

    subprocess.run(
        [
            CHROME,
            "--headless=new",
            "--disable-gpu",
            "--no-pdf-header-footer",
            f"--print-to-pdf={pdf_path}",
            html_path.as_uri(),
        ],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    print(f"Generated {pdf_path}")


if __name__ == "__main__":
    main()

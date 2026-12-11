# Japan Internet Traffic Presentation (May 2026, English)

Reproducible English presentation replicating Japan's Ministry of Internal Affairs and Communications (MIC) May 2026 Internet traffic tabulation report ([`001088242.pdf`](001088242.pdf), released August 31, 2026), aligned with official English terminology from the 2008 MIC release ([`080221_1_english_2008.pdf`](080221_1_english_2008.pdf)) and Kenjiro Cho's [MAWI JP Traffic Data](https://mawi.wide.ad.jp/jp-traffic/data/) reference.

## Deliverables

- **Print-ready PDF (A4 landscape, 10 slides)**: [`output/japan_internet_traffic_202605_en.pdf`](output/japan_internet_traffic_202605_en.pdf)
- **Editable PowerPoint (A4 landscape, 10 slides)**: [`output/japan_internet_traffic_202605_en.pptx`](output/japan_internet_traffic_202605_en.pptx)

## Data Sources

- [`gt010108.xlsx`](gt010108.xlsx): MIC semi-annual Internet traffic dataset (September 2004 – May 2026) and 9 cooperative ISPs' 2-hour weekly intraday traffic profiles (May 2021 – May 2026).
- [`001088242.pdf`](001088242.pdf): Original Japanese MIC May 2026 report (used as layout reference and source for the quarterly mobile communications curve on Slide 9).
- [`080221_1_english_2008.pdf`](080221_1_english_2008.pdf): Historical 2008 MIC English press release and slide deck.
- [`reference.txt`](reference.txt): `https://mawi.wide.ad.jp/jp-traffic/data/`

## Reproduce

```bash
uv pip install --python .venv/bin/python openpyxl matplotlib python-pptx pymupdf pillow numpy
.venv/bin/python scripts/extract_data.py
.venv/bin/python scripts/build_diagram.py
.venv/bin/python scripts/charts_part1.py
.venv/bin/python scripts/charts_part2.py
.venv/bin/python scripts/charts_part3.py
.venv/bin/python scripts/build_pdf.py
.venv/bin/python scripts/build_pptx.py
.venv/bin/python scripts/verify_outputs.py
```

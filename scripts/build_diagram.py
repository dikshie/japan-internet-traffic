#!/usr/bin/env python3
"""Generate Slide 1 English architecture diagram (SVG + 300-DPI PNG)."""

import subprocess
from pathlib import Path
import pymupdf

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
BUILD = ROOT / "build"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

SVG_CONTENT = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1120 560" width="1120" height="560" font-family="Helvetica Neue, Helvetica, Arial, sans-serif">
  <defs>
    <radialGradient id="gradOverseas" cx="42%" cy="38%" r="60%">
      <stop offset="0%" stop-color="#FFFDF0"/>
      <stop offset="65%" stop-color="#FFE64D"/>
      <stop offset="100%" stop-color="#F5C400"/>
    </radialGradient>
    <radialGradient id="gradDomestic" cx="42%" cy="38%" r="60%">
      <stop offset="0%" stop-color="#FFF7EC"/>
      <stop offset="65%" stop-color="#FFB84D"/>
      <stop offset="100%" stop-color="#F5820A"/>
    </radialGradient>
    <radialGradient id="gradCoop" cx="45%" cy="40%" r="60%">
      <stop offset="0%" stop-color="#F5ECFF"/>
      <stop offset="65%" stop-color="#D2B0FA"/>
      <stop offset="100%" stop-color="#B084F5"/>
    </radialGradient>
    <linearGradient id="gradB3" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#FFE885"/>
      <stop offset="50%" stop-color="#FFF6D6"/>
      <stop offset="100%" stop-color="#F5A623"/>
    </linearGradient>
    <linearGradient id="gradB2" x1="100%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#FFB347"/>
      <stop offset="50%" stop-color="#FFF0DC"/>
      <stop offset="100%" stop-color="#F57C00"/>
    </linearGradient>
    <linearGradient id="gradB1" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#D93829"/>
      <stop offset="50%" stop-color="#FADBD8"/>
      <stop offset="100%" stop-color="#C0392B"/>
    </linearGradient>
    <linearGradient id="gradA1" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#7B7CEB"/>
      <stop offset="50%" stop-color="#E8E8FF"/>
      <stop offset="100%" stop-color="#6A6CE0"/>
    </linearGradient>
    <linearGradient id="gradA2" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#87A8EB"/>
      <stop offset="50%" stop-color="#EBF3FF"/>
      <stop offset="100%" stop-color="#6B8FE0"/>
    </linearGradient>
    <linearGradient id="gradBBBox" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#EAE8FF"/>
      <stop offset="100%" stop-color="#A8A6F5"/>
    </linearGradient>
    <linearGradient id="gradDCBox" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#E6F7FA"/>
      <stop offset="100%" stop-color="#BCE6EE"/>
    </linearGradient>
    <linearGradient id="gradHex" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#E8FCD8"/>
      <stop offset="100%" stop-color="#A3F068"/>
    </linearGradient>
  </defs>

  <rect width="1120" height="560" fill="#FFFFFF"/>

  <!-- Section B Header -->
  <text x="8" y="24" font-size="18" font-weight="700" fill="#111111" text-decoration="underline">B. Exchanged Traffic</text>

  <!-- Overseas Circle -->
  <circle cx="172" cy="118" r="88" fill="url(#gradOverseas)" stroke="#8B7500" stroke-width="1.6"/>
  <text x="172" y="124" text-anchor="middle" font-size="22" font-weight="700" fill="#222222">Overseas</text>
  <text x="172" y="146" text-anchor="middle" font-size="14" fill="#444444">(Overseas ISPs)</text>

  <!-- Domestic Circle -->
  <circle cx="634" cy="112" r="88" fill="url(#gradDomestic)" stroke="#B85C00" stroke-width="1.6"/>
  <text x="634" y="106" text-anchor="middle" font-size="22" font-weight="700" fill="#222222">Domestic</text>
  <text x="634" y="128" text-anchor="middle" font-size="14" fill="#444444">(Domestic ISPs)</text>

  <!-- 9 Cooperative ISPs Circle -->
  <ellipse cx="418" cy="276" rx="138" ry="122" fill="url(#gradCoop)" stroke="#5B2C8C" stroke-width="1.8"/>

  <!-- B3 Double Arrow (Overseas <-> Coop ISPs) -->
  <g transform="translate(266,184) rotate(36)">
    <polygon points="-64,0 -40,-21 -40,-10 40,-10 40,-21 64,0 40,21 40,10 -40,10 -40,21" fill="url(#gradB3)" stroke="#C88A00" stroke-width="1.3"/>
    <text x="-38" y="4" font-size="10.5" font-weight="700" fill="#7A4F00" text-anchor="middle">Out</text>
    <text x="0" y="6" font-size="15.5" font-weight="700" fill="#A35D00" text-anchor="middle">B3</text>
    <text x="38" y="4" font-size="10.5" font-weight="700" fill="#7A4F00" text-anchor="middle">In</text>
  </g>

  <!-- B2 Double Arrow (Domestic <-> Coop ISPs) -->
  <g transform="translate(556,176) rotate(-40)">
    <polygon points="-62,0 -39,-20 -39,-10 39,-10 39,-20 62,0 39,20 39,10 -39,10 -39,20" fill="url(#gradB2)" stroke="#B85C00" stroke-width="1.3"/>
    <text x="-36" y="4" font-size="10.5" font-weight="700" fill="#7A3200" text-anchor="middle">In</text>
    <text x="0" y="6" font-size="15.5" font-weight="700" fill="#9E3B00" text-anchor="middle">B2</text>
    <text x="36" y="4" font-size="10.5" font-weight="700" fill="#7A3200" text-anchor="middle">Out</text>
  </g>

  <!-- 9 Cooperative ISPs Text (drawn above arrows) -->
  <text x="418" y="212" text-anchor="middle" font-size="18" font-weight="700" fill="#1A1A1A">9 Cooperative ISPs</text>
  <g font-size="10.4" fill="#111111" text-anchor="middle" font-weight="500">
    <text x="418" y="232">Internet Initiative Japan Inc. (IIJ)</text>
    <text x="418" y="247">NTT DOCOMO BUSINESS, Inc.</text>
    <text x="418" y="262">NTT DOCOMO, INC. (*6)</text>
    <text x="418" y="277">OPTAGE Inc.</text>
    <text x="418" y="292">KDDI CORPORATION</text>
    <text x="418" y="307">JCOM Co., Ltd. (*7)</text>
    <text x="418" y="322">SoftBank Corp.</text>
    <text x="418" y="337">NIFTY Corporation (*7)</text>
    <text x="418" y="352">BIGLOBE Inc. (*7)</text>
  </g>

  <!-- B1 Double Arrow (Coop ISPs <-> Major IXs) -->
  <g transform="translate(658,282)">
    <polygon points="-108,0 -82,-24 -82,-12 82,-12 82,-24 108,0 82,24 82,12 -82,12 -82,24" fill="url(#gradB1)" stroke="#922B21" stroke-width="1.3"/>
    <text x="-72" y="4" font-size="12" font-weight="700" fill="#7B1F16" text-anchor="middle">In</text>
    <text x="0" y="6" font-size="17" font-weight="700" fill="#7B1F16" text-anchor="middle">B1</text>
    <text x="72" y="4" font-size="12" font-weight="700" fill="#7B1F16" text-anchor="middle">Out</text>
  </g>

  <!-- Major Domestic IXs Hexagon (C) -->
  <g transform="translate(822,282)">
    <!-- 4 corner arrows -->
    <g stroke="#2E7D32" stroke-width="1.3" fill="#B6F08A">
      <polygon points="-58,-42 -42,-58 -38,-50 -24,-64 -18,-58 -32,-44 -24,-38" transform="rotate(0)"/>
      <polygon points="58,-42 42,-58 38,-50 24,-64 18,-58 32,-44 24,-38"/>
      <polygon points="-58,42 -42,58 -38,50 -24,64 -18,58 -32,44 -24,38"/>
      <polygon points="58,42 42,58 38,50 24,64 18,58 32,44 24,38"/>
    </g>
    <polygon points="0,-54 48,-27 48,27 0,54 -48,27 -48,-27" fill="url(#gradHex)" stroke="#2E7D32" stroke-width="2"/>
    <text x="0" y="-12" text-anchor="middle" font-size="13.5" font-weight="700" fill="#145A18">Major</text>
    <text x="0" y="4" text-anchor="middle" font-size="13.5" font-weight="700" fill="#145A18">Domestic</text>
    <text x="0" y="20" text-anchor="middle" font-size="13.5" font-weight="700" fill="#145A18">IXs</text>
    <text x="0" y="38" text-anchor="middle" font-size="15" font-weight="700" fill="#145A18">C</text>
  </g>

  <!-- B3 Description (Left) -->
  <g font-size="12" fill="#111111">
    <text x="8" y="232" font-size="14" font-weight="700">B3: Traffic Exchanged</text>
    <text x="34" y="249" font-size="14" font-weight="700">with Overseas</text>
    <text x="16" y="269">• Private peering</text>
    <text x="16" y="285">• Transit</text>
    <text x="16" y="301">• Public peering at</text>
    <text x="24" y="316">overseas IXs, etc.</text>
    <text x="16" y="334" font-size="10.8" fill="#333333">(Traffic at domestic</text>
    <text x="16" y="348" font-size="10.8" fill="#333333">interconnection points</text>
    <text x="16" y="362" font-size="10.8" fill="#333333">is counted in B2)</text>
  </g>

  <!-- B2 Description (Top Center) -->
  <g font-size="11.5" fill="#111111">
    <text x="282" y="46" font-size="14" font-weight="700">B2: Traffic Exchanged</text>
    <text x="310" y="63" font-size="14" font-weight="700">Domestically</text>
    <text x="290" y="82">• Private peering</text>
    <text x="290" y="98">• Transit</text>
    <text x="290" y="114">• Public peering at domestic IXs</text>
    <text x="298" y="129">other than major domestic IXs, etc.</text>
  </g>

  <!-- B1 Description (Center-Right below arrow) -->
  <g font-size="13.5" font-weight="700" fill="#111111" text-anchor="middle">
    <text x="656" y="330">B1: Traffic Exchanged with</text>
    <text x="656" y="348">Major Domestic IXs</text>
  </g>

  <!-- C Description (Right) -->
  <g fill="#111111">
    <text x="892" y="222" font-size="15.5" font-weight="700">C: Traffic at Major</text>
    <text x="914" y="241" font-size="15.5" font-weight="700">Domestic IXs</text>
    <rect x="892" y="254" width="218" height="106" rx="12" ry="12" fill="#FFFFFF" stroke="#222222" stroke-width="1.4"/>
    <text x="904" y="275" font-size="11.8" font-weight="600">IXs operated by:</text>
    <text x="904" y="292" font-size="11.2">• Internet Multifeed Co. (JPNAP)</text>
    <text x="904" y="307" font-size="11.2">• Equinix Japan K.K.</text>
    <text x="904" y="322" font-size="11.2">• JPIX Co., Ltd.</text>
    <text x="904" y="337" font-size="11.2">• BBIX, Inc.</text>
    <text x="904" y="352" font-size="11.2">• WIDE Project (NSPIXP)</text>
  </g>

  <!-- Estimation Formula Box (Top Right) -->
  <g transform="translate(744,10)">
    <rect x="0" y="24" width="366" height="148" rx="10" ry="10" fill="#FFFFFF" stroke="#2E4B8C" stroke-width="2"/>
    <rect x="14" y="0" width="338" height="42" rx="4" ry="4" fill="#FFF3E0" stroke="#D9534F" stroke-width="1.3"/>
    <text x="183" y="17" text-anchor="middle" font-size="12" font-weight="700" fill="#B71C1C">Estimation Method for Fixed Broadband Subscriber</text>
    <text x="183" y="33" text-anchor="middle" font-size="12" font-weight="700" fill="#B71C1C">Traffic in Japan (Download &amp; Upload)</text>

    <text x="16" y="102" font-size="12.5" font-weight="700" fill="#111111">Est. Value =</text>
    <text x="230" y="75" text-anchor="middle" font-size="11.5" font-weight="600" fill="#111111">Fixed broadband subscriber traffic of</text>
    <text x="230" y="90" text-anchor="middle" font-size="11.5" font-weight="600" fill="#111111">the 9 Cooperative ISPs [A1]</text>
    <line x1="100" y1="98" x2="356" y2="98" stroke="#111111" stroke-width="1.5"/>
    <text x="230" y="114" text-anchor="middle" font-size="11.5" font-weight="600" fill="#111111">Share of the 9 Cooperative ISPs in total</text>
    <text x="230" y="129" text-anchor="middle" font-size="11.5" font-weight="600" fill="#111111">fixed broadband subscriptions [X]</text>
    <text x="230" y="156" text-anchor="middle" font-size="12.5" font-weight="700" fill="#1D4ED8">([X] = 55.3% (May 2026 est.))</text>
  </g>

  <!-- Horizontal Double Divider -->
  <line x1="8" y1="398" x2="1112" y2="398" stroke="#111111" stroke-width="3"/>
  <line x1="8" y1="403" x2="1112" y2="403" stroke="#111111" stroke-width="1.2"/>

  <!-- Section A Header -->
  <text x="8" y="384" font-size="18" font-weight="700" fill="#111111" text-decoration="underline">A. Traffic by Subscriber Type</text>

  <!-- Fixed Broadband Subscribers Box (Bottom Left) -->
  <rect x="20" y="424" width="262" height="122" fill="url(#gradBBBox)" stroke="#4B4BC9" stroke-width="1.6"/>
  <!-- 3 BB subscriber icons -->
  <g transform="translate(74,462)">
    <polygon points="-24,36 24,36 14,14 -14,14" fill="#C9E2F5" stroke="#222" stroke-width="1.3"/>
    <circle cx="0" cy="0" r="20" fill="#D5F2F8" stroke="#222" stroke-width="1.3"/>
    <circle cx="-6" cy="-4" r="2.2" fill="#222"/>
    <circle cx="6" cy="-4" r="2.2" fill="#222"/>
    <path d="M-8,6 Q0,13 8,6" fill="none" stroke="#222" stroke-width="1.4"/>
    <text x="0" y="32" text-anchor="middle" font-size="11" font-weight="700" fill="#111">BB</text>
  </g>
  <g transform="translate(151,462)">
    <polygon points="-24,36 24,36 14,14 -14,14" fill="#C9E2F5" stroke="#222" stroke-width="1.3"/>
    <circle cx="0" cy="0" r="20" fill="#D5F2F8" stroke="#222" stroke-width="1.3"/>
    <circle cx="-6" cy="-4" r="2.2" fill="#222"/>
    <circle cx="6" cy="-4" r="2.2" fill="#222"/>
    <path d="M-8,6 Q0,13 8,6" fill="none" stroke="#222" stroke-width="1.4"/>
    <text x="0" y="32" text-anchor="middle" font-size="11" font-weight="700" fill="#111">BB</text>
  </g>
  <g transform="translate(228,462)">
    <polygon points="-24,36 24,36 14,14 -14,14" fill="#C9E2F5" stroke="#222" stroke-width="1.3"/>
    <circle cx="0" cy="0" r="20" fill="#D5F2F8" stroke="#222" stroke-width="1.3"/>
    <circle cx="-6" cy="-4" r="2.2" fill="#222"/>
    <circle cx="6" cy="-4" r="2.2" fill="#222"/>
    <path d="M-8,6 Q0,13 8,6" fill="none" stroke="#222" stroke-width="1.4"/>
    <text x="0" y="32" text-anchor="middle" font-size="11" font-weight="700" fill="#111">BB</text>
  </g>
  <text x="151" y="518" text-anchor="middle" font-size="12.5" font-weight="700" fill="#111111">Fixed Broadband Subscribers</text>
  <text x="151" y="535" text-anchor="middle" font-size="11.5" font-weight="600" fill="#222222">(FTTH, DSL, CATV, FWA)</text>

  <!-- A1 Description -->
  <g font-size="11.2" fill="#111111">
    <text x="294" y="434" font-size="13.2" font-weight="700">A1: Fixed Broadband(*2)</text>
    <text x="316" y="451" font-size="13.2" font-weight="700">Subscriber(*3) Traffic</text>
    <text x="298" y="472" font-weight="600">Note: Includes the following:</text>
    <text x="298" y="489">• Part of public Wi-Fi traffic of</text>
    <text x="307" y="504">some ISPs</text>
    <text x="298" y="521">• Part of femtocell service traffic</text>
    <text x="307" y="536">of some mobile carriers</text>
  </g>

  <!-- Other Subscribers Box (Bottom Right-Center) -->
  <rect x="544" y="424" width="286" height="122" fill="url(#gradDCBox)" stroke="#2E7D96" stroke-width="1.6"/>
  <!-- Corporate cube -->
  <g transform="translate(558,444)">
    <polygon points="0,12 12,0 74,0 74,42 62,54 0,54" fill="#D5EFF5" stroke="#222" stroke-width="1.3"/>
    <polyline points="0,12 62,12 74,0" fill="none" stroke="#222" stroke-width="1.2"/>
    <line x1="62" y1="12" x2="62" y2="54" stroke="#222" stroke-width="1.2"/>
    <text x="31" y="37" text-anchor="middle" font-size="11.5" font-weight="700" fill="#111">Enterprise</text>
  </g>
  <!-- DC cube -->
  <g transform="translate(646,444)">
    <polygon points="0,12 12,0 74,0 74,42 62,54 0,54" fill="#D5EFF5" stroke="#222" stroke-width="1.3"/>
    <polyline points="0,12 62,12 74,0" fill="none" stroke="#222" stroke-width="1.2"/>
    <line x1="62" y1="12" x2="62" y2="54" stroke="#222" stroke-width="1.2"/>
    <text x="31" y="37" text-anchor="middle" font-size="14" font-weight="700" fill="#111">DC</text>
  </g>
  <!-- CDN Cache cylinder -->
  <g transform="translate(734,444)">
    <path d="M0,10 L0,44 A42,10 0 0,0 84,44 L84,10 Z" fill="#D5EFF5" stroke="#222" stroke-width="1.3"/>
    <ellipse cx="42" cy="10" rx="42" ry="10" fill="#E6F7FA" stroke="#222" stroke-width="1.3"/>
    <text x="42" y="32" text-anchor="middle" font-size="11.5" font-weight="700" fill="#111">CDN</text>
    <text x="42" y="46" text-anchor="middle" font-size="10.5" font-weight="700" fill="#111">Cache(*5)</text>
  </g>
  <text x="687" y="518" text-anchor="middle" font-size="12.5" font-weight="700" fill="#111111">Other Leased Line Subscribers</text>
  <text x="687" y="535" text-anchor="middle" font-size="11.5" font-weight="600" fill="#222222">(Leased Lines, Data Centers, etc.)</text>

  <!-- A2 Description (Far Bottom Right) -->
  <g font-size="11.2" fill="#111111">
    <text x="842" y="434" font-size="13.2" font-weight="700">A2: Other Leased Line, etc.</text>
    <text x="868" y="451" font-size="13.2" font-weight="700">Subscriber Traffic(*4)</text>
    <text x="846" y="473" font-weight="600">Note: Includes the following:</text>
    <text x="846" y="490">• Cooperative ISPs' data centers,</text>
    <text x="855" y="505">CDN caches, and other internal</text>
    <text x="855" y="520">traffic</text>
  </g>

  <!-- A1 Double Arrow (drawn over boxes so Out arrowhead is visible) -->
  <g transform="translate(282,394) rotate(-50)">
    <polygon points="-60,0 -38,-21 -38,-10 38,-10 38,-21 60,0 38,21 38,10 -38,10 -38,21" fill="url(#gradA1)" stroke="#3F42A8" stroke-width="1.3"/>
    <text x="-36" y="4" font-size="10.5" font-weight="700" fill="#23256B" text-anchor="middle">Out</text>
    <text x="0" y="6" font-size="14.5" font-weight="700" fill="#23256B" text-anchor="middle">A1</text>
    <text x="36" y="4" font-size="10.5" font-weight="700" fill="#23256B" text-anchor="middle">In</text>
  </g>

  <!-- A2 Double Arrow (drawn over boxes so Out arrowhead is visible) -->
  <g transform="translate(552,394) rotate(50)">
    <polygon points="-60,0 -38,-21 -38,-10 38,-10 38,-21 60,0 38,21 38,10 -38,10 -38,21" fill="url(#gradA2)" stroke="#3B62B8" stroke-width="1.3"/>
    <text x="-36" y="4" font-size="10.5" font-weight="700" fill="#1F3B7A" text-anchor="middle">In</text>
    <text x="0" y="6" font-size="14.5" font-weight="700" fill="#1F3B7A" text-anchor="middle">A2</text>
    <text x="36" y="4" font-size="10.5" font-weight="700" fill="#1F3B7A" text-anchor="middle">Out</text>
  </g>
</svg>
"""


def main():
    ASSETS.mkdir(parents=True, exist_ok=True)
    BUILD.mkdir(parents=True, exist_ok=True)
    svg_path = ASSETS / "slide1_diagram.svg"
    svg_path.write_text(SVG_CONTENT, encoding="utf-8")

    # Render SVG to high-DPI PNG via headless Chrome -> PDF -> pymupdf PNG for crisp PPTX embedding
    html_path = BUILD / "diagram_render.html"
    pdf_path = BUILD / "diagram_render.pdf"
    html_path.write_text(
        f"""<!DOCTYPE html><html><head><style>
        @page {{ size: 280mm 140mm; margin: 0; }}
        html, body {{ margin: 0; padding: 0; width: 280mm; height: 140mm; overflow: hidden; }}
        svg {{ width: 280mm; height: 140mm; display: block; }}
        </style></head><body>{SVG_CONTENT}</body></html>""",
        encoding="utf-8",
    )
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
    doc = pymupdf.open(pdf_path)
    pix = doc[0].get_pixmap(dpi=300)
    png_path = ASSETS / "slide1_diagram.png"
    pix.save(png_path)
    print(f"Generated {svg_path.name} and {png_path.name} ({pix.width}x{pix.height})")


if __name__ == "__main__":
    main()

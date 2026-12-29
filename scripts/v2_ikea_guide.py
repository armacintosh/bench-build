#!/usr/bin/env python3
"""
v2_ikea_guide.py
28-page swipeable, tablet-first IKEA-style cut & assembly instruction booklet
for the V2 Simplified 80" x 29" Modular Playroom Couch / Bench / Table.

Design principles:
- Zero walls of text: 8 Section Cover cards (finished sub-assembly + key pieces
  + hardware + tools) + 20 Single-Action Step pages (big thick-stroke IKEA
  line-art SVG + 1 short headline + <= 2 concise callout lines).
- Native CSS scroll-snap carousel following Modern Web Guidance patterns:
  scroll-snap-type: x mandatory, overscroll-behavior-x: contain, HTML Prev/Next
  controls before the track in DOM order, finite focus redirection on disable,
  rAF-throttled live marker sync, scrollend with debounced fallback, and polite
  visually-hidden live status region.
"""

# ==============================================================================
# IKEA LINE-ART SVG PRIMITIVES (viewBox="0 0 760 400")
# ==============================================================================

_SVG_DEFS = """<defs>
    <marker id="{p}arr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1.5 L 10 5 L 0 8.5 z" fill="#0f172a"/>
    </marker>
    <marker id="{p}rarr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1.5 L 10 5 L 0 8.5 z" fill="#b91c1c"/>
    </marker>
    <marker id="{p}garr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1.5 L 10 5 L 0 8.5 z" fill="#15803d"/>
    </marker>
  </defs>"""


def _svg(prefix: str, aria: str, body: str) -> str:
    return (
        f'<svg role="img" aria-label="{aria}" viewBox="0 0 760 400" '
        f'class="ikea-svg" xmlns="http://www.w3.org/2000/svg">'
        f'<rect width="760" height="400" fill="#ffffff" rx="10"/>'
        + _SVG_DEFS.format(p=prefix)
        + body
        + '</svg>'
    )


def _check_badge(x: int, y: int, ok: bool, label: str = "") -> str:
    col = "#15803d" if ok else "#b91c1c"
    bg = "#f0fdf4" if ok else "#fef2f2"
    sym = "M -12 0 L -4 8 L 12 -9" if ok else "M -9 -9 L 9 9 M 9 -9 L -9 9"
    lbl = (
        f'<text x="{x}" y="{y + 38}" text-anchor="middle" '
        f'font-family="Inter, system-ui, sans-serif" font-size="13" font-weight="800" fill="{col}">{label}</text>'
        if label else ""
    )
    return (
        f'<circle cx="{x}" cy="{y}" r="21" fill="{bg}" stroke="{col}" stroke-width="3.2"/>'
        f'<g transform="translate({x},{y})">'
        f'<path d="{sym}" fill="none" stroke="{col}" stroke-width="4.2" stroke-linecap="round" stroke-linejoin="round"/>'
        f'</g>' + lbl
    )


def _screw_icon(x: int, y: int, ang: int = 0, label: str = "", color: str = "#0f172a") -> str:
    t = f'translate({x},{y}) rotate({ang})'
    lbl = (
        f'<text x="{x}" y="{y + 28}" text-anchor="middle" '
        f'font-family="JetBrains Mono, monospace" font-size="12" font-weight="800" fill="{color}">{label}</text>'
        if label else ""
    )
    return (
        f'<g transform="{t}">'
        f'<rect x="-24" y="-8" width="6" height="16" rx="1" fill="{color}"/>'
        f'<rect x="-18" y="-3" width="38" height="6" fill="#ffffff" stroke="{color}" stroke-width="2"/>'
        f'<polygon points="20,-3 29,0 20,3" fill="{color}"/>'
        f'<line x1="-10" y1="-4" x2="-6" y2="4" stroke="{color}" stroke-width="1.6"/>'
        f'<line x1="-1" y1="-4" x2="3" y2="4" stroke="{color}" stroke-width="1.6"/>'
        f'<line x1="8" y1="-4" x2="12" y2="4" stroke="{color}" stroke-width="1.6"/>'
        f'</g>' + lbl
    )


def _dim(p: str, x1: float, y1: float, x2: float, y2: float, text: str, lx: float, ly: float,
         color: str = "#0f172a", size: int = 16, anchor: str = "middle") -> str:
    mk = f"{p}rarr" if color == "#b91c1c" else (f"{p}garr" if color == "#15803d" else f"{p}arr")
    return (
        f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="2.2" '
        f'marker-start="url(#{mk})" marker-end="url(#{mk})"/>'
        f'<text x="{lx}" y="{ly}" text-anchor="{anchor}" '
        f'font-family="JetBrains Mono, monospace" font-size="{size}" font-weight="800" fill="{color}">{text}</text>'
    )


def _tag(x: float, y: float, text: str, bg: str = "#fef08a", fg: str = "#0f172a") -> str:
    w = max(38, len(text) * 10 + 18)
    return (
        f'<rect x="{x - w/2:.1f}" y="{y - 13:.1f}" width="{w:.1f}" height="26" rx="13" '
        f'fill="{bg}" stroke="#0f172a" stroke-width="2"/>'
        f'<text x="{x:.1f}" y="{y + 5:.1f}" text-anchor="middle" '
        f'font-family="JetBrains Mono, monospace" font-size="13.5" font-weight="800" fill="{fg}">{text}</text>'
    )


def _xsec_badge(x: float, y: float, bw: float, bh: float, label: str, dims: str,
                fill: str = "#fef08a", stroke: str = "#0f172a") -> str:
    """Compact end-grain cross-section swatch showing exact board face dimensions."""
    bx = x - 118
    return (
        f'<g>'
        f'<rect x="{x - 134:.1f}" y="{y - 20:.1f}" width="166" height="40" rx="7" '
        f'fill="#ffffff" stroke="{stroke}" stroke-width="1.8"/>'
        f'<rect x="{bx - bw/2:.1f}" y="{y - bh/2:.1f}" width="{bw:.1f}" height="{bh:.1f}" '
        f'fill="{fill}" stroke="#0f172a" stroke-width="1.8"/>'
        f'<text x="{x - 90:.1f}" y="{y - 3:.1f}" font-family="JetBrains Mono, monospace" '
        f'font-size="10.5" font-weight="900" fill="#0f172a">{label}</text>'
        f'<text x="{x - 90:.1f}" y="{y + 12:.1f}" font-family="JetBrains Mono, monospace" '
        f'font-size="10" font-weight="800" fill="#475569">{dims}</text>'
        f'</g>'
    )


# ==============================================================================
# 28 IKEA-STYLE SVG ILLUSTRATIONS
# ==============================================================================

def _svg_00_cover() -> str:
    body = (
        # Stack 1: 2x4 boards
        '<g stroke="#0f172a" stroke-width="2.6" stroke-linejoin="round">'
        '<rect x="44" y="138" width="210" height="22" fill="#f8fafc"/>'
        '<rect x="52" y="118" width="210" height="22" fill="#fef08a"/>'
        '<rect x="60" y="98" width="210" height="22" fill="#f8fafc"/>'
        '<rect x="68" y="78" width="210" height="22" fill="#fef08a"/>'
        '<rect x="44" y="166" width="160" height="20" fill="#dbeafe"/>'
        '<rect x="54" y="186" width="160" height="20" fill="#dbeafe"/>'
        '</g>'
        + _tag(155, 52, "2×4  ×8", "#fef08a")
        + '<text x="155" y="232" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="14" font-weight="800" fill="#0f172a">A1 · A2 · B · C · D · E · F · K · N</text>'
        # Stack 2: 1x6 boards
        '<g stroke="#0f172a" stroke-width="2.6" stroke-linejoin="round">'
        '<rect x="330" y="102" width="190" height="24" fill="#ede9fe"/>'
        '<rect x="338" y="128" width="190" height="24" fill="#ede9fe"/>'
        '<rect x="346" y="154" width="120" height="24" fill="#ddd6fe"/>'
        '</g>'
        + _tag(428, 62, "1×6  ×3", "#ede9fe")
        + '<text x="430" y="206" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="14" font-weight="800" fill="#0f172a">H1 · H2 · I ×2</text>'
        # Stack 3: 1/4" sleeves
        '<g stroke="#0f172a" stroke-width="2.4" stroke-linejoin="round">'
        '<rect x="336" y="264" width="150" height="16" fill="#f3e8ff"/>'
        '<rect x="342" y="280" width="150" height="16" fill="#e9d5ff"/>'
        '<rect x="348" y="296" width="150" height="16" fill="#f3e8ff"/>'
        '<rect x="354" y="312" width="150" height="16" fill="#e9d5ff"/>'
        '</g>'
        + _tag(428, 240, "1/4×4  ×20", "#f3e8ff")
        + '<text x="430" y="355" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="14" font-weight="800" fill="#0f172a">[P] 12-3/8&quot; ×20</text>'
        # Stack 4: 3/4" Plywood
        '<g stroke="#0f172a" stroke-width="2.6" stroke-linejoin="round">'
        '<rect x="572" y="96" width="144" height="106" fill="#fef3c7"/>'
        '<rect x="572" y="218" width="68" height="90" fill="#fde68a"/>'
        '<rect x="648" y="218" width="68" height="90" fill="#fde68a"/>'
        '</g>'
        + _tag(644, 62, "3/4&quot; PLY", "#fde68a")
        + '<text x="644" y="154" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="18" font-weight="900" fill="#0f172a">[G]</text>'
        + '<text x="606" y="269" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="16" font-weight="900" fill="#0f172a">[L1]</text>'
        + '<text x="682" y="269" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="16" font-weight="900" fill="#0f172a">[L2]</text>'
        + '<text x="644" y="336" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="13.5" font-weight="800" fill="#0f172a">78-1/2×24-1/2 · 39-1/4×15</text>'
        # Bottom legend rule
        + '<rect x="44" y="294" width="246" height="62" rx="8" fill="#f8fafc" stroke="#0f172a" stroke-width="2" stroke-dasharray="6,4"/>'
        + '<text x="167" y="320" text-anchor="middle" font-family="Inter, sans-serif" font-size="15" font-weight="900" fill="#0f172a">90° STRAIGHT CUTS ONLY</text>'
        + '<text x="167" y="341" text-anchor="middle" font-family="Inter, sans-serif" font-size="13.5" font-weight="700" fill="#15803d">Write part letter on each piece!</text>'
    )
    return _svg("s00", "Finished labeled lumber stacks ready for assembly", body)


def _svg_01_2x4_1_5() -> str:
    rows = [
        ("#1", [("B1 · 78-1/2&quot;", 458, "#fef08a"), ("F · 7&quot;", 56, "#fecaca"), ("F · 7&quot;", 56, "#fecaca")]),
        ("#2", [("B2 · 78-1/2&quot;", 458, "#fef08a"), ("A2 · 12-5/8&quot;", 88, "#dbeafe")]),
        ("#3", [("B3 · 78-1/2&quot;", 458, "#fef08a"), ("A2 · 12-5/8&quot;", 88, "#dbeafe")]),
        ("#4", [("C · 71-1/2&quot;", 422, "#fed7aa"), ("D · 18-1/2&quot;", 118, "#bbf7d0")]),
        ("#5", [("E · 20&quot;", 124, "#bbf7d0"), ("E · 20&quot;", 124, "#bbf7d0"), ("E · 20&quot;", 124, "#bbf7d0"), ("E · 20&quot;", 124, "#bbf7d0"), ("F · 12-1/2&quot;", 86, "#fecaca")]),
    ]
    parts = [
        '<text x="380" y="36" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="16" font-weight="900" fill="#0f172a">96&quot; (8 ft) 2×4 BOARDS #1 – #5  •  ALL 90° CUTS</text>'
    ]
    for i, (num, segs) in enumerate(rows):
        y = 60 + i * 64
        parts.append(f'<text x="28" y="{y + 30}" font-family="JetBrains Mono, monospace" font-size="18" font-weight="900" fill="#0f172a">{num}</text>')
        parts.append(f'<rect x="74" y="{y}" width="654" height="46" fill="#e2e8f0" stroke="#0f172a" stroke-width="2.6" rx="3"/>')
        cx = 74
        for idx, (lbl, w, fill) in enumerate(segs):
            parts.append(f'<rect x="{cx}" y="{y}" width="{w}" height="46" fill="{fill}" stroke="#0f172a" stroke-width="2.4"/>')
            if idx > 0:
                parts.append(f'<line x1="{cx}" y1="{y - 7}" x2="{cx}" y2="{y + 53}" stroke="#b91c1c" stroke-width="2.6" stroke-dasharray="5,3"/>')
            fs = 14 if w >= 110 else (11.5 if w >= 80 else 10)
            parts.append(f'<text x="{cx + w/2:.1f}" y="{y + 28}" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="{fs}" font-weight="800" fill="#0f172a">{lbl}</text>')
            cx += w
    parts.append('<text x="728" y="388" text-anchor="end" font-family="Inter, sans-serif" font-size="13" font-weight="700" fill="#64748b">Gray = spare offcut  •  Red dash = 90° saw cut</text>')
    return _svg("s01", "Cut map for 2x4 boards 1 through 5", "".join(parts))


def _svg_02_2x4_6_8() -> str:
    rows = [
        ("#6", [("A1 · 16-1/8&quot;", 102, "#93c5fd"), ("A1 · 16-1/8&quot;", 102, "#93c5fd"), ("A1 · 16-1/8&quot;", 102, "#93c5fd"), ("A1 · 16-1/8&quot;", 102, "#93c5fd"), ("A2 · 12-5/8&quot;", 82, "#dbeafe"), ("A2 · 12-5/8&quot;", 82, "#dbeafe")]),
        ("#7", [("A1 · 16-1/8&quot;", 102, "#93c5fd"), ("A2 · 12-5/8&quot;", 84, "#dbeafe"), ("D · 18-1/2&quot;", 120, "#bbf7d0"), ("F · 22-3/4&quot;", 148, "#fecaca"), ("F · 22-3/4&quot;", 148, "#fecaca")]),
        ("#8", [("K · 22&quot;", 146, "#fed7aa"), ("K · 22&quot;", 146, "#fed7aa"), ("K · 22&quot;", 146, "#fed7aa"), ("K · 22&quot;", 146, "#fed7aa"), ("4×N", 56, "#86efac")]),
    ]
    parts = [
        '<text x="380" y="38" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="16" font-weight="900" fill="#0f172a">96&quot; (8 ft) 2×4 BOARDS #6 – #8  •  ALL 90° CUTS</text>'
    ]
    for i, (num, segs) in enumerate(rows):
        y = 74 + i * 90
        parts.append(f'<text x="28" y="{y + 34}" font-family="JetBrains Mono, monospace" font-size="19" font-weight="900" fill="#0f172a">{num}</text>')
        parts.append(f'<rect x="74" y="{y}" width="654" height="54" fill="#e2e8f0" stroke="#0f172a" stroke-width="2.6" rx="3"/>')
        cx = 74
        for idx, (lbl, w, fill) in enumerate(segs):
            parts.append(f'<rect x="{cx}" y="{y}" width="{w}" height="54" fill="{fill}" stroke="#0f172a" stroke-width="2.4"/>')
            if idx > 0:
                parts.append(f'<line x1="{cx}" y1="{y - 8}" x2="{cx}" y2="{y + 62}" stroke="#b91c1c" stroke-width="2.6" stroke-dasharray="5,3"/>')
            fs = 12.5 if w >= 110 else (10.5 if w >= 80 else 11)
            parts.append(f'<text x="{cx + w/2:.1f}" y="{y + 32}" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="{fs}" font-weight="800" fill="#0f172a">{lbl}</text>')
            cx += w
    parts.append('<rect x="440" y="328" width="288" height="48" rx="8" fill="#f0fdf4" stroke="#15803d" stroke-width="2.4"/>')
    parts.append('<text x="584" y="350" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="13.5" font-weight="800" fill="#15803d">4× [N] = 1-9/16&quot; EACH</text>')
    parts.append('<text x="584" y="367" text-anchor="middle" font-family="Inter, sans-serif" font-size="12" font-weight="700" fill="#166534">From 7.6&quot; tail of Board #8 (Table Plugs!)</text>')
    return _svg("s02", "Cut map for 2x4 boards 6 through 8", "".join(parts))


def _svg_03_1x6_and_p() -> str:
    body = (
        '<text x="380" y="32" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="16" font-weight="900" fill="#0f172a">1×6 APRONS (×3)  +  1/4&quot;×4&quot; SLEEVES (×7)  —  NO RIP CUTS!</text>'
        # 1x6 boards
        '<text x="26" y="79" font-family="JetBrains Mono, monospace" font-size="16" font-weight="900" fill="#0f172a">1×6 #1</text>'
        '<rect x="108" y="54" width="612" height="38" fill="#e2e8f0" stroke="#0f172a" stroke-width="2.4"/>'
        '<rect x="108" y="54" width="510" height="38" fill="#ede9fe" stroke="#0f172a" stroke-width="2.4"/>'
        '<text x="363" y="78" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="16" font-weight="800" fill="#4c1d95">H1 · 80&quot;</text>'
        '<text x="26" y="129" font-family="JetBrains Mono, monospace" font-size="16" font-weight="900" fill="#0f172a">1×6 #2</text>'
        '<rect x="108" y="104" width="612" height="38" fill="#e2e8f0" stroke="#0f172a" stroke-width="2.4"/>'
        '<rect x="108" y="104" width="500" height="38" fill="#ede9fe" stroke="#0f172a" stroke-width="2.4"/>'
        '<text x="358" y="128" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="16" font-weight="800" fill="#4c1d95">H2 · 78-1/2&quot;</text>'
        '<text x="26" y="179" font-family="JetBrains Mono, monospace" font-size="16" font-weight="900" fill="#0f172a">1×6 #3</text>'
        '<rect x="108" y="154" width="612" height="38" fill="#e2e8f0" stroke="#0f172a" stroke-width="2.4"/>'
        '<rect x="108" y="154" width="188" height="38" fill="#ddd6fe" stroke="#0f172a" stroke-width="2.4"/>'
        '<rect x="296" y="154" width="188" height="38" fill="#ddd6fe" stroke="#0f172a" stroke-width="2.4"/>'
        '<text x="202" y="178" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="15" font-weight="800" fill="#4c1d95">I · 28-1/4&quot;</text>'
        '<text x="390" y="178" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="15" font-weight="800" fill="#4c1d95">I · 28-1/4&quot;</text>'
        # Divider
        '<line x1="28" y1="216" x2="732" y2="216" stroke="#cbd5e1" stroke-width="2" stroke-dasharray="6,6"/>'
        # 1/4 x 4 x 48 Basswood stack cut
        '<text x="26" y="276" font-family="JetBrains Mono, monospace" font-size="15" font-weight="900" fill="#6b21a8">1/4&quot;×4&quot;</text>'
        '<text x="26" y="294" font-family="JetBrains Mono, monospace" font-size="13" font-weight="700" fill="#64748b">×7 (48&quot;)</text>'
        '<rect x="108" y="248" width="440" height="44" fill="#e2e8f0" stroke="#0f172a" stroke-width="2.4"/>'
        '<rect x="108" y="248" width="118" height="44" fill="#f3e8ff" stroke="#0f172a" stroke-width="2.4"/>'
        '<rect x="226" y="248" width="118" height="44" fill="#f3e8ff" stroke="#0f172a" stroke-width="2.4"/>'
        '<rect x="344" y="248" width="118" height="44" fill="#f3e8ff" stroke="#0f172a" stroke-width="2.4"/>'
        '<text x="167" y="275" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="14" font-weight="800" fill="#581c87">P · 12-3/8&quot;</text>'
        '<text x="285" y="275" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="14" font-weight="800" fill="#581c87">P · 12-3/8&quot;</text>'
        '<text x="403" y="275" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="14" font-weight="800" fill="#581c87">P · 12-3/8&quot;</text>'
        '<rect x="572" y="244" width="152" height="58" rx="8" fill="#faf5ff" stroke="#7e22ce" stroke-width="2.4"/>'
        '<text x="648" y="269" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="14" font-weight="900" fill="#581c87">#1–#6: ×3 = 18</text>'
        '<text x="648" y="289" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="14" font-weight="900" fill="#15803d">#7: ×2 = 20 (+1)</text>'
        # Stack icon
        '<rect x="108" y="330" width="220" height="22" fill="#cbd5e1" stroke="#0f172a" stroke-width="2"/>'
        '<rect x="108" y="321" width="220" height="9" fill="#e9d5ff" stroke="#0f172a" stroke-width="1.8"/>'
        '<rect x="108" y="312" width="220" height="9" fill="#f3e8ff" stroke="#0f172a" stroke-width="1.8"/>'
        '<text x="352" y="334" font-family="Inter, sans-serif" font-size="14.5" font-weight="800" fill="#0f172a">Stack 2–3 on scrap 2×4 + clamp speed square guide</text>'
        '<text x="352" y="356" font-family="Inter, sans-serif" font-size="13.5" font-weight="700" fill="#64748b">Blade depth: 1/8&quot; below stack (clean edges!)</text>'
    )
    return _svg("s03", "1x6 aprons and 1/4x4 Basswood leg sleeve cuts", body)


def _svg_04_plywood() -> str:
    body = (
        '<text x="380" y="36" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="16" font-weight="900" fill="#0f172a">3/4&quot; PLYWOOD CROSSCUTS (AFTER STORE 24-1/2&quot; &amp; 15&quot; RIPS)</text>'
        # Strip 1: 24-1/2" wide -> cut at 78-1/2"
        '<rect x="64" y="70" width="540" height="122" fill="#e2e8f0" stroke="#0f172a" stroke-width="2.6"/>'
        '<rect x="64" y="70" width="442" height="122" fill="#fde68a" stroke="#0f172a" stroke-width="2.8"/>'
        '<line x1="506" y1="58" x2="506" y2="204" stroke="#b91c1c" stroke-width="3.2" stroke-dasharray="7,4"/>'
        '<text x="285" y="128" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="24" font-weight="900" fill="#0f172a">[G] SEAT DECK</text>'
        '<text x="285" y="158" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="18" font-weight="800" fill="#92400e">78-1/2&quot; × 24-1/2&quot;</text>'
        '<text x="556" y="136" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="13" font-weight="700" fill="#64748b">SCRAP</text>'
        + _dim("s04", 64, 58, 506, 58, "78-1/2&quot;", 285, 50, "#0f172a", 15)
        + _dim("s04", 44, 70, 44, 192, "24-1/2&quot;", 38, 136, "#0f172a", 13, "end")
        # Strip 2: 15" wide -> cut 39-1/4" twice
        + '<rect x="64" y="238" width="540" height="82" fill="#e2e8f0" stroke="#0f172a" stroke-width="2.6"/>'
        + '<rect x="64" y="238" width="221" height="82" fill="#fed7aa" stroke="#0f172a" stroke-width="2.8"/>'
        + '<rect x="285" y="238" width="221" height="82" fill="#fed7aa" stroke="#0f172a" stroke-width="2.8"/>'
        + '<line x1="285" y1="226" x2="285" y2="332" stroke="#b91c1c" stroke-width="3.2" stroke-dasharray="7,4"/>'
        + '<line x1="506" y1="226" x2="506" y2="332" stroke="#b91c1c" stroke-width="3.2" stroke-dasharray="7,4"/>'
        + '<text x="174" y="276" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="20" font-weight="900" fill="#0f172a">[L1]</text>'
        + '<text x="174" y="300" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="14" font-weight="800" fill="#9a3412">39-1/4&quot; × 15&quot;</text>'
        + '<text x="395" y="276" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="20" font-weight="900" fill="#0f172a">[L2]</text>'
        + '<text x="395" y="300" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="14" font-weight="800" fill="#9a3412">39-1/4&quot; × 15&quot;</text>'
        + _dim("s04", 44, 238, 44, 320, "15&quot;", 38, 285, "#0f172a", 14, "end")
        # Keep-side badge
        + '<rect x="624" y="138" width="118" height="128" rx="10" fill="#f0fdf4" stroke="#15803d" stroke-width="2.6"/>'
        + _check_badge(683, 174, True, "")
        + '<text x="683" y="218" text-anchor="middle" font-family="Inter, sans-serif" font-size="13" font-weight="900" fill="#15803d">BLADE ON</text>'
        + '<text x="683" y="236" text-anchor="middle" font-family="Inter, sans-serif" font-size="13" font-weight="900" fill="#15803d">WASTE SIDE</text>'
        + '<text x="683" y="253" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="11.5" font-weight="700" fill="#166534">(1/8&quot; kerf)</text>'
        + '<text x="334" y="366" text-anchor="middle" font-family="Inter, sans-serif" font-size="14" font-weight="800" fill="#0f172a">Save the 8&quot; strip for shims / saw guide!</text>'
    )
    return _svg("s04", "Crosscutting 3/4 plywood into seat deck G and two backrest panels L", body)


def _svg_05_legs_cover() -> str:
    body = (
        # Front leg finished
        '<g stroke="#0f172a" stroke-width="2.8" stroke-linejoin="round">'
        # Left face (wrapped)
        '<polygon points="150,130 220,164 220,318 150,284" fill="#f3e8ff"/>'
        # Right face (wrapped)
        '<polygon points="220,164 294,130 294,284 220,318" fill="#e9d5ff"/>'
        # Inner tongue A1 protruding above wrap
        '<polygon points="184,74 222,92 222,158 184,140" fill="#dbeafe"/>'
        '<polygon points="222,92 290,60 290,126 222,158" fill="#93c5fd"/>'
        '<polygon points="184,74 252,42 290,60 222,92" fill="#eff6ff"/>'
        # Flat ledge top
        '<polygon points="150,130 184,114 222,132 222,164" fill="#fef08a"/>'
        # 2" rubber pads underneath
        '<rect x="172" y="299" width="26" height="12" fill="#0f172a" transform="skewY(26)"/>'
        '<ellipse cx="222" cy="332" rx="34" ry="10" fill="#0f172a"/>'
        '</g>'
        + _tag(222, 366, "FRONT  ×2", "#dbeafe")
        + _dim("s05", 118, 130, 118, 326, "12-3/8&quot;", 108, 232, "#6b21a8", 15, "end")
        # Rear leg finished with bevel + side roller
        + '<g stroke="#0f172a" stroke-width="2.8" stroke-linejoin="round">'
        '<polygon points="480,130 550,164 550,318 498,292 480,276" fill="#f3e8ff"/>'
        '<polygon points="550,164 624,130 624,284 550,318" fill="#e9d5ff"/>'
        '<polygon points="514,74 552,92 552,158 514,140" fill="#dbeafe"/>'
        '<polygon points="552,92 620,60 620,126 552,158" fill="#93c5fd"/>'
        '<polygon points="514,74 582,42 620,60 552,92" fill="#eff6ff"/>'
        # Side-mount roller
        '<rect x="614" y="232" width="22" height="58" rx="3" fill="#64748b"/>'
        '<circle cx="628" cy="296" r="24" fill="#dc2626"/>'
        '<circle cx="628" cy="296" r="7" fill="#ffffff"/>'
        '</g>'
        + _tag(556, 366, "REAR  ×3", "#fee2e2")
        + '<text x="668" y="270" font-family="JetBrains Mono, monospace" font-size="13" font-weight="800" fill="#b91c1c">20°</text>'
        + '<text x="668" y="286" font-family="JetBrains Mono, monospace" font-size="12" font-weight="800" fill="#b91c1c">bevel</text>'
        + '<text x="385" y="198" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="22" font-weight="900" fill="#6b21a8">4&quot; × 3-1/2&quot;</text>'
        + '<text x="385" y="220" text-anchor="middle" font-family="Inter, sans-serif" font-size="14" font-weight="700" fill="#475569">Clean Hardwood Posts</text>'
    )
    return _svg("s05", "Finished wrapped front and rear 4x3.5 inch legs", body)


def _svg_06_laminate_legs() -> str:
    body = (
        '<text x="380" y="28" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="15.5" font-weight="900" fill="#0f172a">×5 LEGS  •  GLUE WIDE 3-1/2&quot; FACES  •  4× #10 × 2-1/2&quot;</text>'
        # PANEL 1: SIDE EDGE VIEW (shows 1-1/2" thickness of A1 & A2 meeting on wide 3-1/2" faces!)
        '<rect x="18" y="44" width="234" height="332" rx="10" fill="#f8fafc" stroke="#0f172a" stroke-width="2.2"/>'
        + _tag(135, 64, "SIDE EDGE VIEW", "#dbeafe")
        + '<rect x="92" y="106" width="44" height="212" fill="#93c5fd" stroke="#0f172a" stroke-width="2.8"/>'
        + '<rect x="136" y="152" width="44" height="166" fill="#dbeafe" stroke="#0f172a" stroke-width="2.8"/>'
        + '<line x1="60" y1="318" x2="212" y2="318" stroke="#0f172a" stroke-width="3.2"/>'
        # Face labels inside thickness
        + '<text x="114" y="138" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="13" font-weight="900" fill="#0f172a">A1</text>'
        + '<text x="158" y="180" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="13" font-weight="900" fill="#0f172a">A2</text>'
        + _dim("s06", 92, 336, 136, 336, "1-1/2&quot;", 114, 353, "#0f172a", 10.5)
        + _dim("s06", 136, 336, 180, 336, "1-1/2&quot;", 158, 353, "#0f172a", 10.5)
        + _dim("s06", 190, 106, 190, 152, "3-1/2&quot;", 196, 132, "#15803d", 10.5, "start")
        + '<text x="196" y="145" font-family="Inter, sans-serif" font-size="9.5" font-weight="800" fill="#15803d">LEDGE</text>'
        # Glue line seam callout
        + '<line x1="136" y1="152" x2="136" y2="318" stroke="#0284c7" stroke-width="3.4"/>'
        # Red screw entry arrows from A1 outer 3-1/2" face -> A2, stopping 1/2" short
        + '<line x1="36" y1="202" x2="162" y2="202" stroke="#b91c1c" stroke-width="3" marker-end="url(#s06rarr)"/>'
        + '<line x1="36" y1="278" x2="162" y2="278" stroke="#b91c1c" stroke-width="3" marker-end="url(#s06rarr)"/>'
        + '<text x="56" y="191" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="10" font-weight="900" fill="#b91c1c">DRILL</text>'
        + '<text x="56" y="218" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="9.5" font-weight="800" fill="#b91c1c">A1→A2</text>'
        + '<text x="56" y="267" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="10" font-weight="900" fill="#b91c1c">DRILL</text>'
        + '<text x="184" y="206" font-family="JetBrains Mono, monospace" font-size="9" font-weight="800" fill="#b91c1c">1/2&quot; short</text>'
        + '<text x="135" y="369" text-anchor="middle" font-family="Inter, sans-serif" font-size="11" font-weight="800" fill="#0f172a">Total thickness = 3&quot;</text>'
        # PANEL 2: DRILL FACE VIEW (A1's 3-1/2" wide face head-on)
        + '<rect x="266" y="44" width="234" height="332" rx="10" fill="#ffffff" stroke="#0f172a" stroke-width="2.2"/>'
        + _tag(383, 64, "DRILL FACE (A1)", "#fee2e2", "#b91c1c")
        + '<rect x="330" y="106" width="106" height="212" fill="#93c5fd" stroke="#0f172a" stroke-width="2.8"/>'
        + '<line x1="296" y1="318" x2="470" y2="318" stroke="#0f172a" stroke-width="3.2"/>'
        + '<line x1="330" y1="152" x2="436" y2="152" stroke="#0284c7" stroke-width="2" stroke-dasharray="5,3"/>'
        + '<text x="383" y="143" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="9.5" font-weight="800" fill="#1e3a8a">A2 BEHIND ↓</text>'
        # 2x2 screw grid
        + '<circle cx="353" cy="202" r="7" fill="#b91c1c"/>'
        + '<circle cx="413" cy="202" r="7" fill="#b91c1c"/>'
        + '<circle cx="353" cy="278" r="7" fill="#b91c1c"/>'
        + '<circle cx="413" cy="278" r="7" fill="#b91c1c"/>'
        + _dim("s06", 330, 96, 436, 96, "3-1/2&quot; WIDE", 383, 89, "#0f172a", 10)
        + _dim("s06", 330, 336, 353, 336, "3/4&quot;", 341, 352, "#b91c1c", 10)
        + _dim("s06", 413, 336, 436, 336, "3/4&quot;", 425, 352, "#b91c1c", 10)
        + _dim("s06", 312, 202, 312, 318, "10&quot;", 306, 260, "#b91c1c", 11.5, "end")
        + _dim("s06", 452, 278, 452, 318, "3&quot;", 458, 302, "#b91c1c", 11.5, "start")
        + '<text x="383" y="369" text-anchor="middle" font-family="Inter, sans-serif" font-size="11" font-weight="800" fill="#b91c1c">4× #10 × 2-1/2&quot; here</text>'
        # PANEL 3: TOP-DOWN END-GRAIN CHECK (YES vs NO)
        + '<rect x="514" y="44" width="228" height="332" rx="10" fill="#f8fafc" stroke="#0f172a" stroke-width="2.2"/>'
        + _tag(628, 64, "TOP-DOWN CHECK", "#fef08a")
        # YES box
        + '<rect x="530" y="86" width="196" height="126" rx="8" fill="#f0fdf4" stroke="#15803d" stroke-width="2.4"/>'
        + '<rect x="560" y="106" width="84" height="36" fill="#dbeafe" stroke="#0f172a" stroke-width="2.2"/>'
        + '<rect x="560" y="142" width="84" height="36" fill="#93c5fd" stroke="#0f172a" stroke-width="2.2"/>'
        + '<text x="602" y="128" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="11" font-weight="900" fill="#0f172a">A2 (3-1/2&quot;)</text>'
        + '<text x="602" y="164" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="11" font-weight="900" fill="#0f172a">A1 (3-1/2&quot;)</text>'
        + '<line x1="602" y1="194" x2="602" y2="168" stroke="#b91c1c" stroke-width="2.4" marker-end="url(#s06rarr)"/>'
        + _check_badge(688, 134, True, "")
        + '<text x="628" y="200" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="11" font-weight="900" fill="#15803d">3-1/2&quot; × 3&quot; POST ✓</text>'
        # NO box
        + '<rect x="530" y="226" width="196" height="134" rx="8" fill="#fef2f2" stroke="#b91c1c" stroke-width="2.4"/>'
        + '<rect x="546" y="256" width="54" height="24" fill="#93c5fd" stroke="#0f172a" stroke-width="2"/>'
        + '<rect x="600" y="256" width="54" height="24" fill="#dbeafe" stroke="#0f172a" stroke-width="2"/>'
        + '<text x="600" y="297" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="10.5" font-weight="900" fill="#b91c1c">1-1/2&quot; EDGES</text>'
        + '<text x="600" y="311" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="10.5" font-weight="900" fill="#b91c1c">≠ 7&quot; WIDE!</text>'
        + _check_badge(688, 270, False, "")
        + '<text x="628" y="346" text-anchor="middle" font-family="Inter, sans-serif" font-size="11" font-weight="800" fill="#b91c1c">Keep bottoms flush!</text>'
    )
    return _svg("s06", "Three-panel lamination guide showing A1 and A2 wide 3.5 inch faces glued together with screw entry side view, drill face grid, and top-down check", body)


def _svg_07_sleeve_stage1() -> str:
    body = (
        '<text x="380" y="32" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="15.5" font-weight="900" fill="#6b21a8">STAGE 1: #1 FRONT &amp; #2 BACK ON 3-1/2&quot; WIDE FACES (GLUE ONLY)</text>'
        # Top-down view
        '<text x="224" y="64" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="13" font-weight="800" fill="#475569">TOP-DOWN END-GRAIN VIEW</text>'
        '<rect x="132" y="140" width="184" height="58" fill="#dbeafe" stroke="#0f172a" stroke-width="2.8"/>'
        '<rect x="132" y="198" width="184" height="58" fill="#93c5fd" stroke="#0f172a" stroke-width="2.8"/>'
        '<text x="224" y="170" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="14" font-weight="900" fill="#0f172a">A2 (1-1/2&quot;)</text>'
        '<text x="224" y="186" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="10" font-weight="800" fill="#1e3a8a">3-1/2&quot; WIDE FACE</text>'
        '<text x="224" y="228" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="14" font-weight="900" fill="#0f172a">A1 (1-1/2&quot;)</text>'
        '<text x="224" y="244" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="10" font-weight="800" fill="#1e3a8a">3-1/2&quot; WIDE FACE</text>'
        # Seam edge label on left
        + '<text x="122" y="194" text-anchor="end" font-family="JetBrains Mono, monospace" font-size="10" font-weight="900" fill="#475569">3&quot; SEAM</text>'
        + '<text x="122" y="207" text-anchor="end" font-family="JetBrains Mono, monospace" font-size="10" font-weight="800" fill="#475569">EDGE</text>'
        # Exploded Front & Back sleeves sliding on
        + '<rect x="132" y="90" width="184" height="22" fill="#c084fc" stroke="#0f172a" stroke-width="2.6"/>'
        + '<text x="224" y="106" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="11.5" font-weight="900" fill="#ffffff">#2 BACK  3-1/2&quot; × 1/4&quot;</text>'
        + '<line x1="224" y1="114" x2="224" y2="136" stroke="#15803d" stroke-width="3" marker-end="url(#s07garr)"/>'
        + '<rect x="132" y="280" width="184" height="22" fill="#c084fc" stroke="#0f172a" stroke-width="2.6"/>'
        + '<text x="224" y="296" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="11.5" font-weight="900" fill="#ffffff">#1 FRONT  3-1/2&quot; × 1/4&quot;</text>'
        + '<line x1="224" y1="278" x2="224" y2="260" stroke="#15803d" stroke-width="3" marker-end="url(#s07garr)"/>'
        + _dim("s07", 336, 140, 336, 256, "3&quot;", 348, 203, "#0f172a", 13, "start")
        + _dim("s07", 386, 120, 386, 276, "3-1/2&quot;", 396, 198, "#6b21a8", 11, "start")
        + '<text x="396" y="211" font-family="JetBrains Mono, monospace" font-size="9.5" font-weight="800" fill="#6b21a8">F–B</text>'
        + _dim("s07", 132, 328, 316, 328, "3-1/2&quot; WIDE FACE", 224, 349, "#0f172a", 13)
        + '<text x="224" y="368" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="11" font-weight="800" fill="#15803d">1/4&quot; + 3&quot; + 1/4&quot; = 3-1/2&quot; EXACT!</text>'
        # Side gap callout box
        + '<rect x="444" y="68" width="294" height="296" rx="10" fill="#f8fafc" stroke="#0f172a" stroke-width="2.4"/>'
        + '<text x="591" y="96" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="13.5" font-weight="900" fill="#0f172a">SIDE VIEW: BOTTOM-FLUSH</text>'
        + '<rect x="526" y="132" width="42" height="168" fill="#93c5fd" stroke="#0f172a" stroke-width="2.4"/>'
        + '<rect x="568" y="168" width="42" height="132" fill="#dbeafe" stroke="#0f172a" stroke-width="2.4"/>'
        + '<rect x="610" y="178" width="12" height="122" fill="#c084fc" stroke="#0f172a" stroke-width="2.2"/>'
        + '<rect x="514" y="178" width="12" height="122" fill="#c084fc" stroke="#0f172a" stroke-width="2.2"/>'
        + '<text x="547" y="246" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="10.5" font-weight="900" fill="#0f172a">A1</text>'
        + '<text x="589" y="246" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="10.5" font-weight="900" fill="#0f172a">A2</text>'
        + '<text x="547" y="316" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="9.5" font-weight="800" fill="#0f172a">1-1/2&quot;</text>'
        + '<text x="589" y="316" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="9.5" font-weight="800" fill="#0f172a">1-1/2&quot;</text>'
        + '<text x="498" y="244" text-anchor="end" font-family="JetBrains Mono, monospace" font-size="9.5" font-weight="900" fill="#6b21a8">1/4&quot; [P]</text>'
        + '<text x="630" y="244" font-family="JetBrains Mono, monospace" font-size="9.5" font-weight="900" fill="#6b21a8">1/4&quot; [P]</text>'
        + '<line x1="478" y1="300" x2="652" y2="300" stroke="#0f172a" stroke-width="3.2"/>'
        + '<line x1="610" y1="168" x2="646" y2="168" stroke="#b91c1c" stroke-width="2"/>'
        + '<line x1="622" y1="178" x2="646" y2="178" stroke="#b91c1c" stroke-width="2"/>'
        + '<text x="652" y="175" font-family="JetBrains Mono, monospace" font-size="11.5" font-weight="900" fill="#b91c1c">1/4&quot; GAP</text>'
        + '<text x="652" y="189" font-family="Inter, sans-serif" font-size="9.5" font-weight="700" fill="#b91c1c">under ledge</text>'
        + '<text x="591" y="346" text-anchor="middle" font-family="Inter, sans-serif" font-size="12" font-weight="800" fill="#15803d">ZERO screws — wood glue + flush bottoms!</text>'
    )
    return _svg("s07", "Glue front and back 3.5x1/4 inch sleeves onto wide 3.5 inch faces flush with bottom", body)


def _svg_08_sleeve_stage2() -> str:
    body = (
        '<text x="380" y="32" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="15.5" font-weight="900" fill="#6b21a8">STAGE 2: #3 LEFT &amp; #4 RIGHT OVER 3&quot; SEAM EDGES</text>'
        '<text x="290" y="62" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="12.5" font-weight="800" fill="#475569">TOP-DOWN END-GRAIN: COVERS 3&quot; SEAM + TWO 1/4&quot; EDGES</text>'
        # Top-down completed box sleeve
        '<rect x="198" y="126" width="184" height="58" fill="#dbeafe" stroke="#0f172a" stroke-width="2.2"/>'
        '<rect x="198" y="184" width="184" height="58" fill="#93c5fd" stroke="#0f172a" stroke-width="2.2"/>'
        '<text x="290" y="160" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="12" font-weight="900" fill="#0f172a">A2 (3-1/2&quot;×1-1/2&quot;)</text>'
        '<text x="290" y="218" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="12" font-weight="900" fill="#0f172a">A1 (3-1/2&quot;×1-1/2&quot;)</text>'
        '<rect x="198" y="106" width="184" height="20" fill="#e9d5ff" stroke="#0f172a" stroke-width="2.4"/>'
        '<text x="290" y="120" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="10.5" font-weight="900" fill="#581c87">#2 BACK (1/4&quot;)</text>'
        '<rect x="198" y="242" width="184" height="20" fill="#e9d5ff" stroke="#0f172a" stroke-width="2.4"/>'
        '<text x="290" y="256" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="10.5" font-weight="900" fill="#581c87">#1 FRONT (1/4&quot;)</text>'
        # Exploded Left & Right sleeves
        '<rect x="128" y="106" width="24" height="156" fill="#a855f7" stroke="#0f172a" stroke-width="2.6"/>'
        '<text x="140" y="184" text-anchor="middle" transform="rotate(-90 140 184)" font-family="JetBrains Mono, monospace" font-size="11" font-weight="900" fill="#ffffff">#3 LEFT 3-1/2&quot;×1/4&quot;</text>'
        '<line x1="156" y1="184" x2="192" y2="184" stroke="#15803d" stroke-width="3.2" marker-end="url(#s08garr)"/>'
        '<rect x="428" y="106" width="24" height="156" fill="#a855f7" stroke="#0f172a" stroke-width="2.6"/>'
        '<text x="440" y="184" text-anchor="middle" transform="rotate(90 440 184)" font-family="JetBrains Mono, monospace" font-size="11" font-weight="900" fill="#ffffff">#4 RIGHT 3-1/2&quot;×1/4&quot;</text>'
        '<line x1="424" y1="184" x2="388" y2="184" stroke="#15803d" stroke-width="3.2" marker-end="url(#s08garr)"/>'
        # Blue painter's tape wrap indicators
        '<rect x="190" y="92" width="200" height="8" rx="2" fill="#0284c7"/>'
        '<rect x="190" y="268" width="200" height="8" rx="2" fill="#0284c7"/>'
        + _dim("s08", 180, 302, 400, 302, "4&quot; (L–R): 1/4+3-1/2+1/4", 290, 324, "#6b21a8", 13)
        + _dim("s08", 472, 106, 472, 262, "3-1/2&quot;", 482, 182, "#6b21a8", 13, "start")
        + '<text x="482" y="198" font-family="JetBrains Mono, monospace" font-size="10.5" font-weight="800" fill="#6b21a8">F–B</text>'
        # Checklist card on right
        + '<rect x="556" y="88" width="182" height="238" rx="10" fill="#f0f9ff" stroke="#0284c7" stroke-width="2.6"/>'
        + '<text x="647" y="118" text-anchor="middle" font-family="Inter, sans-serif" font-size="14" font-weight="900" fill="#0c4a6e">CLAMP RECIPE</text>'
        + '<text x="572" y="152" font-family="Inter, sans-serif" font-size="13.5" font-weight="800" fill="#0f172a">1. Glue seam + edges</text>'
        + '<text x="572" y="186" font-family="Inter, sans-serif" font-size="13.5" font-weight="800" fill="#0284c7">2. 3 tape bands</text>'
        + '<text x="572" y="220" font-family="Inter, sans-serif" font-size="13.5" font-weight="800" fill="#0f172a">3. 2 L–R + 2 F–B</text>'
        + '<text x="572" y="240" font-family="Inter, sans-serif" font-size="12.5" font-weight="700" fill="#475569">   clamps (30–45m)</text>'
        + '<text x="572" y="276" font-family="Inter, sans-serif" font-size="13.5" font-weight="800" fill="#15803d">4. Wipe wet glue!</text>'
        + '<text x="290" y="366" text-anchor="middle" font-family="Inter, sans-serif" font-size="13.5" font-weight="800" fill="#0f172a">Finished leg = 4&quot; (L–R) × 3-1/2&quot; (F–B)  •  Zero screws on sleeves!</text>'
    )
    return _svg("s08", "Glue left and right 3.5x1/4 inch sleeves over 3 inch seam edges to finish 4x3.5 inch posts", body)


def _svg_09_bevel_pads_rollers() -> str:
    body = (
        # Left box: 2 Front legs -> bottom end-grain view showing 4" x 3-1/2" sleeve & 3-1/2" x 3" core
        '<rect x="24" y="42" width="336" height="332" rx="10" fill="#f8fafc" stroke="#0f172a" stroke-width="2.4"/>'
        + _tag(192, 68, "2 FRONT LEGS — BOTTOM VIEW", "#dbeafe")
        + '<rect x="114" y="106" width="156" height="136" fill="#e9d5ff" stroke="#0f172a" stroke-width="2.8"/>'
        + '<rect x="128" y="118" width="128" height="112" fill="#93c5fd" stroke="#0f172a" stroke-width="2.2"/>'
        + '<line x1="128" y1="174" x2="256" y2="174" stroke="#0284c7" stroke-width="2" stroke-dasharray="5,3"/>'
        # Two 2" circular rubber pads screwed into 2x4 core
        + '<circle cx="160" cy="174" r="24" fill="#0f172a" stroke="#ffffff" stroke-width="2"/>'
        + '<circle cx="160" cy="174" r="5" fill="#cbd5e1"/>'
        + '<circle cx="224" cy="174" r="24" fill="#0f172a" stroke="#ffffff" stroke-width="2"/>'
        + '<circle cx="224" cy="174" r="5" fill="#cbd5e1"/>'
        + _dim("s09", 114, 260, 270, 260, "4&quot; OUTER SLEEVE", 192, 278, "#6b21a8", 11.5)
        + _dim("s09", 286, 106, 286, 242, "3-1/2&quot;", 294, 174, "#6b21a8", 11, "start")
        + '<text x="192" y="100" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="10.5" font-weight="800" fill="#1e3a8a">CORE: 3-1/2&quot; × 3&quot;</text>'
        + '<text x="192" y="308" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="12.5" font-weight="900" fill="#0f172a">2× 2&quot; PADS → 2×4 CORE ONLY</text>'
        + '<text x="192" y="330" text-anchor="middle" font-family="Inter, sans-serif" font-size="11.5" font-weight="700" fill="#15803d">Do NOT screw into 1/4&quot; sleeves!</text>'
        + '<text x="192" y="352" text-anchor="middle" font-family="Inter, sans-serif" font-size="11.5" font-weight="700" fill="#475569">Sleeves float 5/16&quot; off floor</text>'
        # Right box: 3 Rear legs -> side view showing 3-1/2" inner seam face & 4" back face bevel
        + '<rect x="382" y="42" width="354" height="332" rx="10" fill="#fef2f2" stroke="#0f172a" stroke-width="2.4"/>'
        + _tag(559, 68, "3 REAR LEGS — SIDE VIEW", "#fee2e2")
        + '<polygon points="484,114 624,114 624,258 576,288 484,288" fill="#e9d5ff" stroke="#0f172a" stroke-width="2.8"/>'
        # Face labels
        + '<text x="554" y="158" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="11.5" font-weight="900" fill="#581c87">3-1/2&quot; WIDE</text>'
        + '<text x="554" y="174" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="10.5" font-weight="800" fill="#581c87">INNER SEAM FACE</text>'
        + '<text x="642" y="182" font-family="JetBrains Mono, monospace" font-size="10" font-weight="900" fill="#0f172a">4&quot; BACK</text>'
        + '<text x="642" y="195" font-family="JetBrains Mono, monospace" font-size="9.5" font-weight="800" fill="#475569">(A2 side)</text>'
        # Bevel dimensions
        + '<line x1="576" y1="288" x2="624" y2="288" stroke="#b91c1c" stroke-width="2" stroke-dasharray="4,3"/>'
        + '<line x1="624" y1="258" x2="624" y2="288" stroke="#b91c1c" stroke-width="2" stroke-dasharray="4,3"/>'
        + '<text x="600" y="308" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="12" font-weight="900" fill="#b91c1c">3/4&quot;</text>'
        + '<text x="636" y="276" font-family="JetBrains Mono, monospace" font-size="12" font-weight="900" fill="#b91c1c">3/8&quot;</text>'
        + '<text x="588" y="246" font-family="JetBrains Mono, monospace" font-size="13" font-weight="900" fill="#b91c1c">20°</text>'
        # Vertical side roller on 3-1/2" inner face
        + '<rect x="456" y="214" width="28" height="66" rx="3" fill="#64748b" stroke="#0f172a" stroke-width="2.4"/>'
        + '<circle cx="468" cy="288" r="24" fill="#dc2626" stroke="#0f172a" stroke-width="2.6"/>'
        + '<circle cx="468" cy="288" r="7" fill="#ffffff"/>'
        + '<line x1="398" y1="312" x2="690" y2="312" stroke="#0f172a" stroke-width="3"/>'
        + '<text x="559" y="336" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="12" font-weight="900" fill="#0f172a">BOLT TO 3-1/2&quot; INNER FACE</text>'
        + '<text x="559" y="354" text-anchor="middle" font-family="Inter, sans-serif" font-size="11.5" font-weight="700" fill="#b91c1c">BL/BC: Right  •  BR: Left  •  5/16&quot; reveal</text>'
    )
    return _svg("s09", "Bottom end-grain front pad placement and rear leg 20 degree bevel across 4 inch back face with side roller on 3.5 inch inner face", body)


def _svg_10_frame_cover() -> str:
    body = (
        '<g stroke="#0f172a" stroke-width="2.6" stroke-linejoin="round">'
        # 3 Rear legs
        '<rect x="116" y="128" width="38" height="196" fill="#e9d5ff"/>'
        '<rect x="372" y="128" width="38" height="196" fill="#e9d5ff"/>'
        '<rect x="614" y="128" width="38" height="196" fill="#e9d5ff"/>'
        # 2 Front legs
        '<rect x="86" y="170" width="42" height="192" fill="#f3e8ff"/>'
        '<rect x="582" y="170" width="42" height="192" fill="#f3e8ff"/>'
        # Back rail B2
        '<polygon points="116,108 652,108 652,138 116,138" fill="#fef08a"/>'
        # 4 Joists E
        '<polygon points="200,138 220,138 194,174 174,174" fill="#bbf7d0"/>'
        '<polygon points="318,138 338,138 312,174 292,174" fill="#bbf7d0"/>'
        '<polygon points="440,138 460,138 434,174 414,174" fill="#bbf7d0"/>'
        '<polygon points="548,138 568,138 542,174 522,174" fill="#bbf7d0"/>'
        # Inner beam C & outer beam B1
        '<polygon points="124,158 584,158 584,186 124,186" fill="#fed7aa"/>'
        '<polygon points="86,174 624,174 624,204 86,204" fill="#fef08a"/>'
        '</g>'
        + _tag(390, 90, "B2 · 78-1/2&quot;", "#fef08a")
        + _tag(356, 224, "B1 · 78-1/2&quot; + C · 71-1/2&quot;", "#fed7aa")
        + _tag(208, 152, "E ×4", "#bbf7d0")
        + '<text x="380" y="366" text-anchor="middle" font-family="Inter, sans-serif" font-size="14.5" font-weight="800" fill="#0f172a">Goal: Standing ladder bolted to all 5 wrapped legs</text>'
    )
    return _svg("s10", "Finished joist ladder and laminated front beam on 5 legs", body)


def _svg_11_joist_marks() -> str:
    body = (
        '<text x="380" y="30" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="15" font-weight="900" fill="#0f172a">TOP-DOWN LAYOUT + END CROSS-SECTION  •  16× #10 × 2-1/2&quot;</text>'
        # B2 rail (shifted left to make room for END CROSS-SECTION on right)
        '<rect x="58" y="84" width="440" height="32" fill="#fef08a" stroke="#0f172a" stroke-width="2.6"/>'
        '<text x="46" y="105" text-anchor="end" font-family="JetBrains Mono, monospace" font-size="15" font-weight="900" fill="#0f172a">B2</text>'
        # 4 joists
        '<rect x="142" y="116" width="14" height="122" fill="#bbf7d0" stroke="#0f172a" stroke-width="2.2"/>'
        '<rect x="230" y="116" width="14" height="122" fill="#bbf7d0" stroke="#0f172a" stroke-width="2.2"/>'
        '<rect x="320" y="116" width="14" height="122" fill="#bbf7d0" stroke="#0f172a" stroke-width="2.2"/>'
        '<rect x="406" y="116" width="14" height="122" fill="#bbf7d0" stroke="#0f172a" stroke-width="2.2"/>'
        # C rail
        '<rect x="78" y="238" width="400" height="32" fill="#fed7aa" stroke="#0f172a" stroke-width="2.6"/>'
        '<text x="66" y="259" text-anchor="end" font-family="JetBrains Mono, monospace" font-size="15" font-weight="900" fill="#0f172a">C</text>'
        # Exact center tick marks (B2 top)
        '<line x1="149" y1="68" x2="149" y2="116" stroke="#b91c1c" stroke-width="2" stroke-dasharray="4,3"/>'
        '<line x1="237" y1="68" x2="237" y2="116" stroke="#b91c1c" stroke-width="2" stroke-dasharray="4,3"/>'
        '<line x1="327" y1="68" x2="327" y2="116" stroke="#b91c1c" stroke-width="2" stroke-dasharray="4,3"/>'
        '<line x1="413" y1="68" x2="413" y2="116" stroke="#b91c1c" stroke-width="2" stroke-dasharray="4,3"/>'
        '<text x="149" y="61" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="12" font-weight="900" fill="#b91c1c">15-3/4&quot;</text>'
        '<text x="237" y="61" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="12" font-weight="900" fill="#b91c1c">31-1/4&quot;</text>'
        '<text x="327" y="61" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="12" font-weight="900" fill="#b91c1c">47-1/4&quot;</text>'
        '<text x="413" y="61" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="12" font-weight="900" fill="#b91c1c">62-3/4&quot;</text>'
        # Exact center tick marks (C bottom)
        '<line x1="149" y1="238" x2="149" y2="288" stroke="#b91c1c" stroke-width="2" stroke-dasharray="4,3"/>'
        '<line x1="237" y1="238" x2="237" y2="288" stroke="#b91c1c" stroke-width="2" stroke-dasharray="4,3"/>'
        '<line x1="327" y1="238" x2="327" y2="288" stroke="#b91c1c" stroke-width="2" stroke-dasharray="4,3"/>'
        '<line x1="413" y1="238" x2="413" y2="288" stroke="#b91c1c" stroke-width="2" stroke-dasharray="4,3"/>'
        '<text x="149" y="306" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="12" font-weight="900" fill="#b91c1c">12-1/4&quot;</text>'
        '<text x="237" y="306" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="12" font-weight="900" fill="#b91c1c">27-3/4&quot;</text>'
        '<text x="327" y="306" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="12" font-weight="900" fill="#b91c1c">43-3/4&quot;</text>'
        '<text x="413" y="306" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="12" font-weight="900" fill="#b91c1c">59-1/4&quot;</text>'
        # Leg_BC gap note
        '<text x="282" y="172" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="10.5" font-weight="900" fill="#15803d">CLEAR FOR</text>'
        '<text x="282" y="187" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="10.5" font-weight="900" fill="#15803d">LEG_BC!</text>'
        # RIGHT PANEL: END CROSS-SECTION (boards standing on 1-1/2" edge, 3-1/2" tall!)
        '<rect x="520" y="54" width="218" height="272" rx="10" fill="#f8fafc" stroke="#0f172a" stroke-width="2.4"/>'
        + _tag(629, 76, "END CROSS-SECTION", "#fee2e2", "#b91c1c")
        # Rail on edge + joist end butting
        + '<rect x="562" y="128" width="38" height="118" fill="#fef08a" stroke="#0f172a" stroke-width="2.8"/>'
        + '<rect x="600" y="128" width="76" height="118" fill="#bbf7d0" stroke="#0f172a" stroke-width="2.8"/>'
        + '<text x="581" y="191" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="10.5" font-weight="900" fill="#0f172a">B2/C</text>'
        + '<text x="638" y="186" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="11" font-weight="900" fill="#0f172a">[E] END</text>'
        + '<text x="638" y="201" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="9" font-weight="800" fill="#14532d">1-1/2&quot;×3-1/2&quot;</text>'
        # Arrows into outer 3-1/2" face
        + '<line x1="528" y1="162" x2="630" y2="162" stroke="#b91c1c" stroke-width="3" marker-end="url(#s11rarr)"/>'
        + '<line x1="528" y1="214" x2="630" y2="214" stroke="#b91c1c" stroke-width="3" marker-end="url(#s11rarr)"/>'
        + _dim("s11", 562, 262, 600, 262, "1-1/2&quot;", 581, 278, "#0f172a", 10.5)
        + _dim("s11", 688, 128, 688, 246, "3-1/2&quot;", 694, 190, "#0f172a", 9.5, "start")
        + _dim("s11", 550, 128, 550, 162, "1&quot;", 542, 148, "#b91c1c", 10.5, "end")
        + _dim("s11", 550, 214, 550, 246, "1&quot;", 542, 234, "#b91c1c", 10.5, "end")
        + '<text x="629" y="304" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="10.5" font-weight="900" fill="#b91c1c">DRILL OUTER 3-1/2&quot; FACE</text>'
        + '<text x="629" y="319" text-anchor="middle" font-family="Inter, sans-serif" font-size="10" font-weight="700" fill="#475569">All stand on 1-1/2&quot; edge</text>'
        # Bottom summary
        + '<text x="380" y="360" text-anchor="middle" font-family="Inter, sans-serif" font-size="14" font-weight="800" fill="#0f172a">Drive straight through outer 3-1/2&quot; faces of [C] &amp; [B2] into [E] ends (2 screws / end)</text>'
    )
    return _svg("s11", "Joist layout measurements and end cross-section showing B2, C, and E standing on 1.5 inch edge", body)


def _svg_12_laminate_b1() -> str:
    body = (
        '<text x="380" y="30" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="15" font-weight="900" fill="#0f172a">SET ON 5 LEGS  •  GLUE + 10× #10 × 2-1/2&quot; FROM INSIDE (C → B1)</text>'
        # Left: Front beam pair top-down
        '<rect x="34" y="96" width="444" height="44" fill="#fef08a" stroke="#0f172a" stroke-width="2.8"/>'
        '<rect x="58" y="140" width="396" height="44" fill="#fed7aa" stroke="#0f172a" stroke-width="2.8"/>'
        '<text x="256" y="123" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="12.5" font-weight="900" fill="#0f172a">B1 · 78-1/2&quot; (OUTER FRONT, CLEAN)</text>'
        '<text x="256" y="167" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="12.5" font-weight="800" fill="#9a3412">C · 71-1/2&quot; (INSIDE FACE)</text>'
        # Staggered W-pattern screws driven UP from C into B1
        + "".join(
            f'<line x1="{x}" y1="210" x2="{x}" y2="122" stroke="#b91c1c" stroke-width="2.6" marker-end="url(#s12rarr)"/>'
            f'<circle cx="{x}" cy="{y}" r="4.8" fill="#b91c1c"/>'
            for x, y in [(78, 152), (118, 172), (158, 152), (198, 172), (238, 152),
                         (278, 172), (318, 152), (358, 172), (398, 152), (434, 172)]
        )
        + '<text x="256" y="236" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="12.5" font-weight="900" fill="#b91c1c">↑ ZIG-ZAG ~8&quot; APART (DODGE JOISTS!) ↑</text>'
        + '<rect x="58" y="274" width="396" height="68" rx="8" fill="#dbeafe" stroke="#0f172a" stroke-width="2.4"/>'
        + '<text x="256" y="302" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="13.5" font-weight="900" fill="#1e3a8a">CENTER LEG_BC @ 39-1/4&quot; ON [B2]</text>'
        + '<text x="256" y="326" text-anchor="middle" font-family="Inter, sans-serif" font-size="12.5" font-weight="700" fill="#0f172a">Check all 5 wrapped legs sit flat on floor!</text>'
        # RIGHT: SIDE (Y-Z) CROSS-SECTION showing B1 sitting on A2's 1-1/2" ledge!
        + '<rect x="502" y="54" width="234" height="304" rx="10" fill="#f8fafc" stroke="#0f172a" stroke-width="2.4"/>'
        + _tag(619, 76, "SIDE (Y–Z) SECTION", "#fed7aa")
        + '<rect x="556" y="132" width="44" height="178" fill="#93c5fd" stroke="#0f172a" stroke-width="2.6"/>'
        + '<rect x="600" y="196" width="44" height="114" fill="#dbeafe" stroke="#0f172a" stroke-width="2.6"/>'
        + '<rect x="600" y="132" width="44" height="64" fill="#fef08a" stroke="#0f172a" stroke-width="2.6"/>'
        + '<rect x="644" y="132" width="44" height="64" fill="#fed7aa" stroke="#0f172a" stroke-width="2.6"/>'
        + '<text x="578" y="252" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="10.5" font-weight="900" fill="#0f172a">A1</text>'
        + '<text x="622" y="252" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="10.5" font-weight="900" fill="#0f172a">A2</text>'
        + '<text x="622" y="182" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="10.5" font-weight="900" fill="#0f172a">B1</text>'
        + '<text x="666" y="182" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="10.5" font-weight="900" fill="#9a3412">C</text>'
        # Red drill arrow from C's inside 3-1/2" face -> B1
        + '<line x1="726" y1="158" x2="616" y2="158" stroke="#b91c1c" stroke-width="3" marker-end="url(#s12rarr)"/>'
        + '<text x="720" y="148" text-anchor="end" font-family="JetBrains Mono, monospace" font-size="9" font-weight="900" fill="#b91c1c">DRILL C</text>'
        + _dim("s12", 600, 118, 688, 118, "3&quot; BEAM", 644, 111, "#0f172a", 10)
        + _dim("s12", 542, 132, 542, 196, "3-1/2&quot;", 538, 168, "#0f172a", 8.5, "end")
        + '<text x="619" y="330" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="10.5" font-weight="900" fill="#0f172a">WIDE 3-1/2&quot; FACES TOUCH</text>'
        + '<text x="619" y="346" text-anchor="middle" font-family="Inter, sans-serif" font-size="10" font-weight="700" fill="#15803d">B1 rests on A2 1-1/2&quot; ledge</text>'
    )
    return _svg("s12", "Top-down screw zig-zag and side cross-section laminating B1 onto C wide 3.5 inch faces", body)


def _svg_13_lock_legs() -> str:
    body = (
        '<text x="380" y="30" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="15.5" font-weight="900" fill="#0f172a">LOCK ALL 5 LEGS: 3× #10 × 2-1/2&quot; PER LEG (= 15 TOTAL)</text>'
        # LEFT: SIDE CROSS-SECTION (A1 tongue pressing against rail)
        '<rect x="30" y="54" width="330" height="278" rx="10" fill="#f8fafc" stroke="#0f172a" stroke-width="2.4"/>'
        + _tag(195, 78, "SIDE CROSS-SECTION", "#dbeafe")
        + '<rect x="128" y="106" width="54" height="190" fill="#93c5fd" stroke="#0f172a" stroke-width="2.6"/>'
        + '<rect x="182" y="198" width="54" height="98" fill="#dbeafe" stroke="#0f172a" stroke-width="2.6"/>'
        + '<rect x="182" y="106" width="54" height="92" fill="#fef08a" stroke="#0f172a" stroke-width="2.6"/>'
        + '<text x="155" y="160" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="12" font-weight="900" fill="#0f172a">A1</text>'
        + '<text x="209" y="156" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="11.5" font-weight="900" fill="#0f172a">RAIL</text>'
        + '<text x="209" y="254" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="11" font-weight="900" fill="#0f172a">A2</text>'
        # Screw entry arrow A1 -> RAIL
        + '<line x1="68" y1="138" x2="216" y2="138" stroke="#b91c1c" stroke-width="3.2" marker-end="url(#s13rarr)"/>'
        + '<text x="86" y="126" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="10.5" font-weight="900" fill="#b91c1c">DRILL</text>'
        + '<text x="86" y="155" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="10" font-weight="800" fill="#b91c1c">A1→RAIL</text>'
        + _dim("s13", 128, 308, 182, 308, "1-1/2&quot;", 155, 323, "#0f172a", 10.5)
        + _dim("s13", 182, 308, 236, 308, "1-1/2&quot;", 209, 323, "#0f172a", 10.5)
        + _dim("s13", 252, 106, 252, 198, "3-1/2&quot;", 260, 156, "#0f172a", 11, "start")
        # RIGHT: INSIDE 3-1/2" x 3-1/2" FACE VIEW
        + '<rect x="392" y="54" width="338" height="278" rx="10" fill="#ffffff" stroke="#0f172a" stroke-width="2.4"/>'
        + _tag(561, 78, "INSIDE 3-1/2×3-1/2", "#fee2e2", "#b91c1c")
        + '<rect x="442" y="106" width="238" height="92" fill="#fef08a" stroke="#0f172a" stroke-width="2.4"/>'
        + '<rect x="494" y="106" width="134" height="190" fill="#93c5fd" stroke="#0f172a" stroke-width="2.8"/>'
        + '<rect x="482" y="198" width="158" height="98" fill="#e9d5ff" stroke="#0f172a" stroke-width="2.6"/>'
        + '<circle cx="523" cy="132" r="7.5" fill="#b91c1c"/>'
        + '<circle cx="599" cy="132" r="7.5" fill="#b91c1c"/>'
        + '<circle cx="561" cy="172" r="7.5" fill="#b91c1c"/>'
        + _dim("s13", 494, 306, 523, 306, "3/4&quot;", 508, 322, "#b91c1c", 10)
        + _dim("s13", 599, 306, 628, 306, "3/4&quot;", 614, 322, "#b91c1c", 10)
        + _dim("s13", 472, 106, 472, 132, "1&quot;", 462, 123, "#b91c1c", 11, "end")
        + _dim("s13", 648, 106, 648, 172, "2-1/2&quot;", 654, 144, "#b91c1c", 10, "start")
        + '<text x="561" y="250" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="11.5" font-weight="900" fill="#581c87">WRAPPED POST</text>'
        + '<text x="380" y="362" text-anchor="middle" font-family="Inter, sans-serif" font-size="14.5" font-weight="800" fill="#0f172a">2 front legs → B1 (6 screws)   •   3 rear legs → B2 (9 screws)</text>'
    )
    return _svg("s13", "Side cross-section and inside 3.5x3.5 face view for locking A1 tongues into B1 and B2", body)


def _svg_14_slots_cover() -> str:
    body = (
        '<g stroke="#0f172a" stroke-width="2.6" stroke-linejoin="round">'
        # Perimeter base with Deck [G] already installed!
        '<polygon points="90,174 610,174 666,118 146,118" fill="#fde68a"/>'
        '<polygon points="90,174 610,174 610,190 90,190" fill="#f59e0b"/>'
        # Raised rear channel B3 + F behind Deck [G]
        '<polygon points="146,102 666,102 666,120 146,120" fill="#fecaca"/>'
        '<polygon points="154,84 674,84 674,104 154,104" fill="#fef08a"/>'
        # 4 dark green backrest slot openings
        '<rect x="206" y="102" width="18" height="16" fill="#15803d"/>'
        '<rect x="332" y="102" width="18" height="16" fill="#15803d"/>'
        '<rect x="440" y="102" width="18" height="16" fill="#15803d"/>'
        '<rect x="572" y="102" width="18" height="16" fill="#15803d"/>'
        # Front beam under Deck [G]
        '<polygon points="90,190 610,190 610,218 90,218" fill="#fef08a"/>'
        # Short legs stub
        '<rect x="92" y="218" width="38" height="86" fill="#e9d5ff"/>'
        '<rect x="570" y="218" width="38" height="86" fill="#e9d5ff"/>'
        '</g>'
        + _tag(372, 152, "[G] DECK ALREADY ON", "#fef08a")
        + _tag(410, 62, "2-STAGE: [F] → [B2], THEN [B3] → [F]", "#fecaca")
        + '<text x="380" y="346" text-anchor="middle" font-family="Inter, sans-serif" font-size="14.5" font-weight="800" fill="#15803d">Goal: Four 1-5/8&quot; × 1-1/2&quot; slots + 8× #8 plug stops under [B2]</text>'
    )
    return _svg("s14", "Raised rear backrest slot channel mounted flush behind installed seat deck G", body)


def _svg_15_side_rails() -> str:
    body = (
        '<text x="380" y="30" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="15" font-weight="900" fill="#0f172a">2× SIDE RAILS [D] (18-1/2&quot;)  •  8× #10 × 2-1/2&quot; TOE-SCREWS</text>'
        # Left: INSIDE VIEW of Rail D between Front & Rear legs
        '<rect x="74" y="88" width="72" height="222" fill="#93c5fd" stroke="#0f172a" stroke-width="2.8"/>'
        '<rect x="146" y="88" width="282" height="92" fill="#bbf7d0" stroke="#0f172a" stroke-width="3"/>'
        '<rect x="428" y="88" width="72" height="222" fill="#93c5fd" stroke="#0f172a" stroke-width="2.8"/>'
        '<text x="287" y="132" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="16" font-weight="900" fill="#0f172a">[D] 18-1/2&quot;</text>'
        '<text x="287" y="152" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="10.5" font-weight="800" fill="#14532d">INSIDE 3-1/2&quot; FACE</text>'
        '<line x1="60" y1="88" x2="508" y2="88" stroke="#15803d" stroke-width="3" stroke-dasharray="6,4"/>'
        '<text x="287" y="74" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="12.5" font-weight="900" fill="#15803d">TOP FLUSH @ 16-1/2&quot;  (ON 1-1/2&quot; EDGE)</text>'
        # 45 degree pilot + toe-screws entering D's inside 3-1/2" face
        '<line x1="194" y1="112" x2="124" y2="128" stroke="#b91c1c" stroke-width="3" marker-end="url(#s15rarr)"/>'
        '<line x1="194" y1="158" x2="124" y2="174" stroke="#b91c1c" stroke-width="3" marker-end="url(#s15rarr)"/>'
        '<line x1="380" y1="112" x2="450" y2="128" stroke="#b91c1c" stroke-width="3" marker-end="url(#s15rarr)"/>'
        '<line x1="380" y1="158" x2="450" y2="174" stroke="#b91c1c" stroke-width="3" marker-end="url(#s15rarr)"/>'
        + _dim("s15", 146, 198, 194, 198, "1-1/2&quot;", 170, 214, "#b91c1c", 10.5)
        + _dim("s15", 380, 198, 428, 198, "1-1/2&quot;", 404, 214, "#b91c1c", 10.5)
        + _dim("s15", 56, 88, 56, 180, "3-1/2&quot;", 48, 136, "#0f172a", 10, "end")
        + _tag(287, 246, "1/8&quot; PILOT @ 45°", "#fee2e2", "#b91c1c")
        + '<text x="110" y="294" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="10.5" font-weight="900" fill="#0f172a">3-1/2&quot; LEG</text>'
        + '<text x="464" y="294" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="10.5" font-weight="900" fill="#0f172a">3-1/2&quot; LEG</text>'
        # RIGHT: TOP-DOWN END INSET showing 1/4" sleeve setback & 1-1/2"x3-1/2" end butt
        + '<rect x="520" y="54" width="218" height="260" rx="10" fill="#f8fafc" stroke="#0f172a" stroke-width="2.4"/>'
        + _tag(629, 78, "TOP-DOWN CORNER", "#bbf7d0")
        + '<rect x="556" y="114" width="110" height="72" fill="#93c5fd" stroke="#0f172a" stroke-width="2.6"/>'
        + '<rect x="544" y="114" width="12" height="72" fill="#e9d5ff" stroke="#0f172a" stroke-width="2"/>'
        + '<rect x="556" y="186" width="44" height="86" fill="#bbf7d0" stroke="#0f172a" stroke-width="2.6"/>'
        + '<text x="612" y="154" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="10.5" font-weight="900" fill="#0f172a">3-1/2&quot; LEG</text>'
        + '<text x="578" y="232" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="10.5" font-weight="900" fill="#0f172a">[D]</text>'
        + '<text x="578" y="246" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="9" font-weight="800" fill="#14532d">1-1/2&quot;</text>'
        + '<line x1="628" y1="224" x2="584" y2="168" stroke="#b91c1c" stroke-width="2.8" marker-end="url(#s15rarr)"/>'
        + '<text x="652" y="218" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="9.5" font-weight="900" fill="#b91c1c">45° IN</text>'
        + '<text x="652" y="231" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="9.5" font-weight="800" fill="#b91c1c">3-1/2&quot; FACE</text>'
        + '<text x="629" y="294" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="10" font-weight="900" fill="#6b21a8">INSET 1/4&quot; FROM SLEEVE</text>'
        + '<text x="380" y="358" text-anchor="middle" font-family="Inter, sans-serif" font-size="14" font-weight="800" fill="#0f172a">1&quot; from top &amp; bottom edges  •  2 toe-screws / end from INSIDE face + glue</text>'
    )
    return _svg("s15", "Inside face and top-down corner view for toe-screwing side rails D at 45 degrees inset 1/4 inch from leg sleeve", body)


def _svg_16a_spacers_stage1() -> str:
    segs = [
        ("7&quot;", 62, "#fecaca", "×2"),
        ("GAP", 18, "#86efac", ""),
        ("22-3/4&quot;", 180, "#fecaca", "×3"),
        ("GAP", 18, "#86efac", ""),
        ("12-1/2&quot;", 102, "#fecaca", "×2"),
        ("GAP", 18, "#86efac", ""),
        ("22-3/4&quot;", 180, "#fecaca", "×3"),
        ("GAP", 18, "#86efac", ""),
        ("7&quot;", 62, "#fecaca", "×2"),
    ]
    parts = [
        '<text x="380" y="26" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="14.5" font-weight="900" fill="#0f172a">STAGE 1 OF 2: SCREW 5× [F] → [B2] ONLY  (2 BOARDS = 3&quot;, 12× #10)</text>',
        '<text x="51" y="54" font-family="JetBrains Mono, monospace" font-size="11" font-weight="900" fill="#475569">REAR VIEW ACROSS 78-1/2&quot; [B2]:</text>',
        '<text x="709" y="54" text-anchor="end" font-family="JetBrains Mono, monospace" font-size="11" font-weight="900" fill="#15803d">ALL 4 GREEN GAPS = 1-5/8&quot;</text>',
    ]
    cx = 51
    for lbl, w, fill, cnt in segs:
        parts.append(f'<rect x="{cx}" y="62" width="{w}" height="42" fill="{fill}" stroke="#0f172a" stroke-width="2.2"/>')
        if lbl != "GAP":
            parts.append(f'<text x="{cx + w/2:.1f}" y="87" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="11.5" font-weight="900" fill="#0f172a">{lbl}</text>')
            parts.append(f'<text x="{cx + w/2:.1f}" y="121" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="11.5" font-weight="900" fill="#b91c1c">{cnt}</text>')
        cx += w
    parts.append('<text x="380" y="138" text-anchor="middle" font-family="Inter, sans-serif" font-size="11.5" font-weight="800" fill="#15803d">Drop scrap 2×4 (1-1/2&quot;) + 1/8&quot; cardboard shim (= 1-5/8&quot;) inside each gap as a gauge block!</text>')
    # BOTTOM: LARGE SIDE (Y-Z) SECTION — OVERHANG STOP + 2-BOARD SCREW ONLY
    parts.append('<rect x="26" y="150" width="708" height="232" rx="10" fill="#f8fafc" stroke="#0f172a" stroke-width="2.4"/>')
    parts.append(_tag(226, 172, "SIDE (Y–Z) SECTION — STAGE 1", "#fef08a"))
    # Deck [G] already on top of [B2]
    parts.append('<rect x="52" y="218" width="188" height="24" fill="#fde68a" stroke="#0f172a" stroke-width="2.4"/>')
    parts.append('<text x="118" y="234" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="10.5" font-weight="900" fill="#92400e">DECK [G] (3/4&quot;)</text>')
    # Overhanging flat board clamped on top of [G]
    parts.append('<rect x="74" y="196" width="276" height="22" fill="#e2e8f0" stroke="#0f172a" stroke-width="2.4"/>')
    parts.append('<text x="212" y="211" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="9.5" font-weight="900" fill="#0f172a">CLAMPED 8&quot; PLY STOP (+3&quot; OUT)</text>')
    # Simple clamp icon holding stop board to Deck G
    parts.append('<path d="M 66 188 L 66 250 L 92 250" fill="none" stroke="#0284c7" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>')
    parts.append('<path d="M 66 188 L 92 188" fill="none" stroke="#0284c7" stroke-width="4.5" stroke-linecap="round"/>')
    # [B2] mounted 13" off floor
    parts.append('<rect x="184" y="242" width="56" height="106" fill="#fef08a" stroke="#0f172a" stroke-width="2.6"/>')
    parts.append('<text x="212" y="317" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="12.5" font-weight="900" fill="#0f172a">B2</text>')
    parts.append('<text x="212" y="335" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="9" font-weight="800" fill="#475569">1-1/2&quot;</text>')
    # [F] pushed UP tightly against underside of overhang!
    parts.append('<rect x="240" y="218" width="56" height="106" fill="#fecaca" stroke="#0f172a" stroke-width="2.6"/>')
    parts.append('<text x="268" y="236" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="11.5" font-weight="900" fill="#7f1d1d">F</text>')
    # Green PUSH UP arrow under [F]
    parts.append('<line x1="268" y1="354" x2="268" y2="330" stroke="#15803d" stroke-width="3.6" marker-end="url(#s16agarr)"/>')
    parts.append('<text x="268" y="369" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="9.5" font-weight="900" fill="#15803d">PUSH UP</text>')
    # Empty air callout below B2
    parts.append('<text x="116" y="314" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="9.5" font-weight="800" fill="#64748b">13&quot; EMPTY AIR</text>')
    parts.append('<text x="116" y="328" text-anchor="middle" font-family="Inter, sans-serif" font-size="9.5" font-weight="700" fill="#64748b">(do not prop from floor)</text>')
    # Two red #10 x 2-1/2" arrows entering [F] back face, stopping 1" deep inside [B2]!
    parts.append('<line x1="342" y1="260" x2="206" y2="260" stroke="#b91c1c" stroke-width="3.2" marker-end="url(#s16ararr)"/>')
    parts.append('<line x1="342" y1="294" x2="206" y2="294" stroke="#b91c1c" stroke-width="3.2" marker-end="url(#s16ararr)"/>')
    parts.append('<text x="348" y="264" font-family="JetBrains Mono, monospace" font-size="10" font-weight="900" fill="#b91c1c">1-1/2&quot; ↓</text>')
    parts.append('<text x="348" y="298" font-family="JetBrains Mono, monospace" font-size="10" font-weight="900" fill="#b91c1c">2-1/2&quot; ↓</text>')
    parts.append('<line x1="296" y1="218" x2="320" y2="218" stroke="#0f172a" stroke-width="1.6"/>')
    parts.append('<line x1="296" y1="242" x2="320" y2="242" stroke="#0f172a" stroke-width="1.6"/>')
    parts.append('<text x="324" y="234" font-family="JetBrains Mono, monospace" font-size="9" font-weight="900" fill="#15803d">3/4&quot; NO SCREW</text>')
    # Right-side rule card inside bottom container
    parts.append('<rect x="424" y="168" width="292" height="196" rx="8" fill="#ffffff" stroke="#b91c1c" stroke-width="2.2"/>')
    parts.append('<text x="570" y="194" text-anchor="middle" font-family="Inter, sans-serif" font-size="13.5" font-weight="900" fill="#b91c1c">2-BOARD SCREW RULE</text>')
    parts.append('<text x="442" y="222" font-family="Inter, sans-serif" font-size="12" font-weight="800" fill="#0f172a">1. Clamp stop flat on Deck [G]</text>')
    parts.append('<text x="442" y="248" font-family="Inter, sans-serif" font-size="12" font-weight="800" fill="#0f172a">2. Glue &amp; push [F] UP flush</text>')
    parts.append('<text x="442" y="274" font-family="Inter, sans-serif" font-size="12" font-weight="800" fill="#b91c1c">3. Drive 12× #10 × 2-1/2&quot;:</text>')
    parts.append('<text x="454" y="294" font-family="JetBrains Mono, monospace" font-size="10.5" font-weight="800" fill="#334155">F → B2 ONLY (stops 1&quot; deep)</text>')
    parts.append('<text x="442" y="320" font-family="Inter, sans-serif" font-size="12" font-weight="800" fill="#15803d">4. Keep top 3/4&quot; screw-free!</text>')
    parts.append('<text x="442" y="346" font-family="Inter, sans-serif" font-size="11.5" font-weight="700" fill="#475569">Heads hide under [B3] on next page.</text>')
    return _svg("s16a", "Stage 1: Clamp overhanging top stop on deck G, push 5 spacers F up against it, and screw F to B2 only with 12 #10 screws", "".join(parts))


def _svg_16b_b3_stage2_and_stops() -> str:
    body = (
        '<text x="380" y="28" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="14.5" font-weight="900" fill="#0f172a">STAGE 2 OF 2: SCREW [B3] → [F] (12× #10)  +  8× SLOT STOP SCREWS</text>'
        # LEFT PANEL: SIDE (Y-Z) SECTION — STAGE 2 ([B3] -> [F] ONLY, NOT REACHING [B2]!)
        '<rect x="24" y="48" width="438" height="330" rx="10" fill="#f8fafc" stroke="#0f172a" stroke-width="2.4"/>'
        + _tag(243, 74, "STAGE 2: [B3] → [F] ONLY", "#fed7aa")
        # Deck [G]
        + '<rect x="44" y="138" width="144" height="22" fill="#fde68a" stroke="#0f172a" stroke-width="2.2"/>'
        + '<text x="100" y="153" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="9.5" font-weight="900" fill="#92400e">DECK [G]</text>'
        # Overhanging top stop board
        + '<rect x="56" y="116" width="276" height="22" fill="#e2e8f0" stroke="#0f172a" stroke-width="2.4"/>'
        + '<text x="194" y="131" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="9.5" font-weight="900" fill="#0f172a">SAME 3&quot; TOP STOP OVERHANG</text>'
        # Clamp icon
        + '<path d="M 48 108 L 48 168 L 72 168" fill="none" stroke="#0284c7" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'
        + '<path d="M 48 108 L 72 108" fill="none" stroke="#0284c7" stroke-width="4" stroke-linecap="round"/>'
        # [B2], [F], [B3]
        + '<rect x="140" y="160" width="48" height="106" fill="#fef08a" stroke="#0f172a" stroke-width="2.4"/>'
        + '<rect x="188" y="138" width="48" height="106" fill="#fecaca" stroke="#0f172a" stroke-width="2.4"/>'
        + '<rect x="236" y="138" width="48" height="106" fill="#fef08a" stroke="#15803d" stroke-width="2.8"/>'
        + '<text x="164" y="218" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="11.5" font-weight="900" fill="#0f172a">B2</text>'
        + '<text x="212" y="156" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="11" font-weight="900" fill="#7f1d1d">F</text>'
        + '<text x="260" y="156" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="11" font-weight="900" fill="#14532d">B3</text>'
        # Faded gray Stage 1 screws already buried!
        + '<line x1="234" y1="184" x2="156" y2="184" stroke="#94a3b8" stroke-width="2.4" stroke-dasharray="4,3"/>'
        + '<line x1="234" y1="216" x2="156" y2="216" stroke="#94a3b8" stroke-width="2.4" stroke-dasharray="4,3"/>'
        + '<circle cx="234" cy="184" r="3.5" fill="#64748b"/>'
        + '<circle cx="234" cy="216" r="3.5" fill="#64748b"/>'
        # Push up arrow under B3
        + '<line x1="260" y1="274" x2="260" y2="250" stroke="#15803d" stroke-width="3.2" marker-end="url(#s16bgarr)"/>'
        + '<text x="260" y="287" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="9" font-weight="900" fill="#15803d">PUSH UP</text>'
        # Active RED Stage 2 arrows entering [B3] back 3-1/2" face -> stopping 1" inside [F]!
        + '<line x1="336" y1="168" x2="206" y2="168" stroke="#b91c1c" stroke-width="3.2" marker-end="url(#s16brarr)"/>'
        + '<line x1="336" y1="214" x2="206" y2="214" stroke="#b91c1c" stroke-width="3.2" marker-end="url(#s16brarr)"/>'
        + '<text x="342" y="172" font-family="JetBrains Mono, monospace" font-size="10.5" font-weight="900" fill="#b91c1c">1&quot; ↓</text>'
        + '<text x="342" y="218" font-family="JetBrains Mono, monospace" font-size="10.5" font-weight="900" fill="#b91c1c">2-1/2&quot; ↓</text>'
        + '<text x="394" y="192" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="9.5" font-weight="800" fill="#b91c1c">STOPS</text>'
        + '<text x="394" y="204" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="9.5" font-weight="800" fill="#b91c1c">IN [F]!</text>'
        # Bottom bullets
        + '<rect x="44" y="298" width="398" height="66" rx="8" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/>'
        + '<text x="243" y="319" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="11.5" font-weight="900" fill="#b91c1c">12× #10 × 2-1/2&quot; + GLUE  (2 + 3 + 2 + 3 + 2)</text>'
        + '<text x="243" y="338" text-anchor="middle" font-family="Inter, sans-serif" font-size="11.5" font-weight="800" fill="#0f172a">Offset 1&quot; sideways so you miss Stage 1 screw heads!</text>'
        + '<text x="243" y="355" text-anchor="middle" font-family="Inter, sans-serif" font-size="10.5" font-weight="700" fill="#475569">All [B3] heads hide behind 1×6 [H2] in Section 05.</text>'
        # RIGHT PANEL: SIDE / UNDERSIDE VIEW — 8x #8 PLUG STOPS INTO EXPOSED B2 BOTTOM 3/4" STRIP
        + '<rect x="478" y="48" width="258" height="330" rx="10" fill="#f0fdf4" stroke="#15803d" stroke-width="2.6"/>'
        + _tag(607, 74, "8× #8 PLUG STOPS", "#bbf7d0")
        + '<text x="607" y="99" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="9.5" font-weight="900" fill="#065f46">SIDE VIEW — UNDER EACH SLOT</text>'
        # B2, Deck G, open slot space, B3 behind
        + '<rect x="514" y="132" width="46" height="106" fill="#fef08a" stroke="#0f172a" stroke-width="2.4"/>'
        + '<rect x="492" y="110" width="68" height="22" fill="#fde68a" stroke="#0f172a" stroke-width="2"/>'
        + '<rect x="560" y="110" width="46" height="106" fill="#ffffff" stroke="#15803d" stroke-width="2.2" stroke-dasharray="5,3"/>'
        + '<rect x="606" y="110" width="46" height="106" fill="#fef08a" stroke="#0f172a" stroke-width="2.4"/>'
        + '<text x="537" y="176" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="10.5" font-weight="900" fill="#0f172a">B2</text>'
        + '<text x="583" y="160" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="9" font-weight="800" fill="#15803d">SLOT</text>'
        + '<text x="583" y="172" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="8.5" font-weight="800" fill="#15803d">OPEN</text>'
        + '<text x="629" y="166" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="10.5" font-weight="900" fill="#0f172a">B3</text>'
        # Exposed bottom 3/4" strip highlight + screw straight up/horizontal from BELOW/BEHIND into B2 bottom face
        + '<rect x="514" y="216" width="46" height="22" fill="#bbf7d0" stroke="#15803d" stroke-width="2"/>'
        + '<text x="506" y="230" text-anchor="end" font-family="JetBrains Mono, monospace" font-size="8.5" font-weight="900" fill="#15803d">3/4&quot;</text>'
        # Green #8 x 1-3/4" screw driven horizontally straight from rear/below into B2 bottom 3/4" exposed strip!
        + '<line x1="606" y1="227" x2="532" y2="227" stroke="#15803d" stroke-width="4.5"/>'
        + '<polygon points="532,223 522,227 532,231" fill="#15803d"/>'
        + '<circle cx="606" cy="227" r="5" fill="#15803d"/>'
        + '<text x="615" y="230" font-family="JetBrains Mono, monospace" font-size="8.5" font-weight="900" fill="#15803d">← #8 (3/4&quot; OUT)</text>'
        + '<line x1="560" y1="246" x2="606" y2="246" stroke="#15803d" stroke-width="2" marker-start="url(#s16bgarr)" marker-end="url(#s16bgarr)"/>'
        + '<text x="583" y="261" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="8.5" font-weight="900" fill="#15803d">SHELF!</text>'
        # Summary rules
        + '<text x="607" y="288" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="11.5" font-weight="900" fill="#065f46">2 / SLOT × 4 = 8× #8</text>'
        + '<text x="607" y="309" text-anchor="middle" font-family="Inter, sans-serif" font-size="11" font-weight="800" fill="#0f172a">Into B2&apos;s exposed bottom 3/4&quot;</text>'
        + '<text x="607" y="328" text-anchor="middle" font-family="Inter, sans-serif" font-size="11" font-weight="800" fill="#15803d">Drive 1&quot; in · leave 3/4&quot; out</text>'
        + '<text x="607" y="347" text-anchor="middle" font-family="Inter, sans-serif" font-size="10.5" font-weight="700" fill="#475569">Wide-open BEFORE [H2] goes on!</text>'
        + '<text x="607" y="365" text-anchor="middle" font-family="Inter, sans-serif" font-size="10" font-weight="700" fill="#64748b">(Angled drill from underneath)</text>'
    )
    return _svg("s16b", "Stage 2: Screw B3 into spacers F offset 1 inch from Stage 1 screws, then drive 8 plug stop screws into B2 exposed bottom 3/4 inch strip", body)


def _svg_17_deck_cover() -> str:
    body = (
        '<g stroke="#0f172a" stroke-width="2.6" stroke-linejoin="round">'
        '<polygon points="90,190 612,190 668,128 146,128" fill="#fde68a"/>'
        '<polygon points="90,190 612,190 612,206 90,206" fill="#f59e0b"/>'
        '<polygon points="146,112 668,112 668,128 146,128" fill="#fef08a"/>'
        '<rect x="92" y="206" width="38" height="104" fill="#e9d5ff"/>'
        '<rect x="572" y="206" width="38" height="104" fill="#e9d5ff"/>'
        '</g>'
        + _tag(378, 158, "[G]  78-1/2&quot; × 24-1/2&quot;", "#fef08a")
        + _tag(212, 248, "2× [D] UNDER", "#bbf7d0")
        + '<text x="380" y="352" text-anchor="middle" font-family="Inter, sans-serif" font-size="14.5" font-weight="800" fill="#0f172a">Goal: Side rails [D] + Deck [G] flush with front, sides &amp; back of [B2]</text>'
    )
    return _svg("s17", "Finished bench with side rails D and 3/4 inch seat deck G installed flush with back rail B2", body)


def _svg_18_deck_screws() -> str:
    body = (
        '<text x="380" y="28" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="15" font-weight="900" fill="#0f172a">GLUE + 36× #8 × 1-3/4&quot; DOWN INTO 1-1/2&quot; TOP EDGES</text>'
        # Left: top-down screw layout with exact hidden joist marks from LEFT edge!
        '<text x="40" y="54" font-family="JetBrains Mono, monospace" font-size="10" font-weight="900" fill="#92400e">MARK JOISTS FROM LEFT EDGE →</text>'
        '<text x="136" y="72" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="11" font-weight="900" fill="#b91c1c">15-3/4&quot;</text>'
        '<text x="226" y="72" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="11" font-weight="900" fill="#b91c1c">31-1/4&quot;</text>'
        '<text x="316" y="72" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="11" font-weight="900" fill="#b91c1c">47-1/4&quot;</text>'
        '<text x="406" y="72" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="11" font-weight="900" fill="#b91c1c">62-3/4&quot;</text>'
        '<rect x="40" y="80" width="456" height="224" fill="#fde68a" stroke="#0f172a" stroke-width="3"/>'
        + "".join(
            f'<line x1="{x}" y1="80" x2="{x}" y2="304" stroke="#92400e" stroke-width="2" stroke-dasharray="6,5"/>'
            for x in [136, 226, 316, 406]
        )
        + "".join(
            f'<circle cx="{x}" cy="96" r="5" fill="#15803d"/>'
            f'<circle cx="{x}" cy="288" r="5" fill="#15803d"/>'
            for x in [60, 112, 164, 216, 268, 320, 372, 424, 476]
        )
        + "".join(
            f'<circle cx="58" cy="{y}" r="5" fill="#15803d"/>'
            f'<circle cx="478" cy="{y}" r="5" fill="#15803d"/>'
            for y in [144, 192, 240]
        )
        + "".join(
            f'<circle cx="{x}" cy="{y}" r="5" fill="#15803d"/>'
            for x in [136, 226, 316, 406]
            for y in [144, 192, 240]
        )
        + '<text x="268" y="334" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="12.5" font-weight="900" fill="#15803d">9 FRONT + 9 BACK + 6 SIDES + 12 JOISTS = 36</text>'
        + '<text x="268" y="358" text-anchor="middle" font-family="Inter, sans-serif" font-size="12.5" font-weight="700" fill="#475569">Hidden under cushion — no wood filler needed!</text>'
        # RIGHT: SIDE EDGE CALLOUT
        + '<rect x="518" y="54" width="218" height="274" rx="10" fill="#f8fafc" stroke="#0f172a" stroke-width="2.4"/>'
        + _tag(627, 78, "SIDE EDGE CALLOUT", "#fde68a")
        + '<rect x="546" y="138" width="162" height="24" fill="#fde68a" stroke="#0f172a" stroke-width="2.6"/>'
        + '<rect x="572" y="162" width="52" height="84" fill="#fef08a" stroke="#0f172a" stroke-width="2.4"/>'
        + '<rect x="624" y="162" width="52" height="84" fill="#fed7aa" stroke="#0f172a" stroke-width="2.4"/>'
        + '<text x="655" y="154" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="9.5" font-weight="900" fill="#0f172a">[G] 3/4&quot; PLY</text>'
        + '<text x="598" y="210" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="10" font-weight="900" fill="#0f172a">B1</text>'
        + '<text x="650" y="210" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="10" font-weight="900" fill="#9a3412">C</text>'
        # Screw driven straight down
        + '<line x1="598" y1="118" x2="598" y2="196" stroke="#15803d" stroke-width="3.2" marker-end="url(#s18garr)"/>'
        + '<text x="627" y="108" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="10" font-weight="900" fill="#15803d">DRILL ↓ 3/4&quot; IN</text>'
        + _dim("s18", 572, 260, 676, 260, "3&quot; (B1+C)", 624, 276, "#0f172a", 10)
        + '<text x="627" y="298" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="10" font-weight="800" fill="#475569">D / B2 / E edges:</text>'
        + '<text x="627" y="313" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="10.5" font-weight="900" fill="#0f172a">1-1/2&quot; wide (center!)</text>'
    )
    return _svg("s18", "Seat deck G top-down 36 screw layout with hidden joist marks from left edge and side edge callout", body)


def _svg_19_aprons_cover() -> str:
    body = (
        '<g stroke="#0f172a" stroke-width="2.6" stroke-linejoin="round">'
        '<polygon points="90,174 612,174 668,116 146,116" fill="#fde68a"/>'
        # Back H2 flush
        '<polygon points="146,116 668,116 668,158 146,158" fill="#ddd6fe"/>'
        # Front H1 +1" lip
        '<polygon points="82,158 620,158 620,218 82,218" fill="#c4b5fd"/>'
        # Side I
        '<polygon points="620,158 676,104 676,164 620,218" fill="#a78bfa"/>'
        # Legs beneath H1 with 1/2" shadow reveal
        '<rect x="92" y="218" width="40" height="96" fill="#e9d5ff"/>'
        '<rect x="570" y="218" width="40" height="96" fill="#e9d5ff"/>'
        '</g>'
        + _tag(352, 188, "H1 · 80&quot;", "#ede9fe")
        + _tag(668, 134, "I ×2", "#ddd6fe")
        + _tag(390, 96, "H2 · 78-1/2&quot; FLUSH", "#ede9fe")
        + _dim("s19", 62, 158, 62, 174, "+1&quot; LIP", 54, 169, "#b91c1c", 13, "end")
        + '<text x="380" y="356" text-anchor="middle" font-family="Inter, sans-serif" font-size="14.5" font-weight="800" fill="#0f172a">Goal: Crisp 1/2&quot; reveal above 4-sided leg sleeves</text>'
    )
    return _svg("s19", "Finished bench wrapped in 1x6 outer tray aprons", body)


def _svg_20_h2_and_i() -> str:
    body = (
        '<text x="380" y="28" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="15" font-weight="900" fill="#0f172a">1×6 APRONS (3/4&quot;×5-1/2&quot;)  •  DRILL OUTER 5-1/2&quot; FACE  •  24× #8</text>'
        # Left card: H2 rear flush + mini side section
        '<rect x="24" y="48" width="344" height="328" rx="10" fill="#f8fafc" stroke="#0f172a" stroke-width="2.4"/>'
        + _tag(196, 72, "1. REAR [H2]  78-1/2&quot;", "#ede9fe")
        + '<rect x="44" y="114" width="212" height="78" fill="#ddd6fe" stroke="#0f172a" stroke-width="2.6"/>'
        + '<line x1="38" y1="114" x2="262" y2="114" stroke="#15803d" stroke-width="3" stroke-dasharray="6,4"/>'
        + '<text x="150" y="102" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="11.5" font-weight="900" fill="#15803d">TOP FLUSH (0&quot; LIP)</text>'
        + "".join(
            f'<circle cx="{x}" cy="134" r="4.5" fill="#15803d"/><circle cx="{x}" cy="166" r="4.5" fill="#15803d"/>'
            for x in [62, 106, 150, 194, 238]
        )
        # Mini side cross-section for H2
        + '<rect x="272" y="114" width="18" height="106" fill="#ddd6fe" stroke="#0f172a" stroke-width="2"/>'
        + '<rect x="290" y="114" width="36" height="68" fill="#fef08a" stroke="#0f172a" stroke-width="2"/>'
        + '<text x="308" y="177" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="10" font-weight="900" fill="#0f172a">B3</text>'
        + '<text x="308" y="109" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="8.5" font-weight="800" fill="#0f172a">3-1/2&quot;</text>'
        + '<line x1="256" y1="132" x2="310" y2="132" stroke="#b91c1c" stroke-width="2.4" marker-end="url(#s20rarr)"/>'
        + '<line x1="256" y1="160" x2="310" y2="160" stroke="#b91c1c" stroke-width="2.4" marker-end="url(#s20rarr)"/>'
        + '<text x="332" y="135" font-family="JetBrains Mono, monospace" font-size="9.5" font-weight="900" fill="#b91c1c">1&quot;</text>'
        + '<text x="332" y="164" font-family="JetBrains Mono, monospace" font-size="9.5" font-weight="900" fill="#b91c1c">2-1/2&quot;</text>'
        + '<text x="281" y="236" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="9" font-weight="800" fill="#475569">2&quot; hangs below</text>'
        + '<text x="196" y="276" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="13" font-weight="900" fill="#0f172a">5 PAIRS = 10× #8 → [B3]</text>'
        + '<text x="196" y="302" text-anchor="middle" font-family="Inter, sans-serif" font-size="11.5" font-weight="700" fill="#475569">Screws 1&quot; &amp; 2-1/2&quot; down from TOP edge</text>'
        + '<text x="196" y="324" text-anchor="middle" font-family="Inter, sans-serif" font-size="11.5" font-weight="800" fill="#15803d">Pre-drill 1/8&quot; + sink 1/8&quot; deep</text>'
        + '<text x="196" y="348" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="10.5" font-weight="800" fill="#581c87">H2 face: 3/4&quot; thick × 5-1/2&quot; tall</text>'
        # Right card: I sides +1" lip + mini side section
        + '<rect x="386" y="48" width="350" height="328" rx="10" fill="#faf5ff" stroke="#0f172a" stroke-width="2.4"/>'
        + _tag(561, 72, "2. SIDES [I] ×2  28-1/4&quot;", "#ddd6fe")
        + '<rect x="404" y="114" width="212" height="78" fill="#c4b5fd" stroke="#0f172a" stroke-width="2.6"/>'
        + '<rect x="412" y="192" width="38" height="44" fill="#e9d5ff" stroke="#0f172a" stroke-width="2"/>'
        + '<rect x="570" y="192" width="38" height="44" fill="#e9d5ff" stroke="#0f172a" stroke-width="2"/>'
        + '<line x1="398" y1="128" x2="620" y2="128" stroke="#b91c1c" stroke-width="2" stroke-dasharray="5,4"/>'
        + '<text x="510" y="102" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="11.5" font-weight="900" fill="#b91c1c">+1&quot; LIP ABOVE 3/4&quot; DECK</text>'
        + "".join(
            f'<circle cx="{x}" cy="{y}" r="4.5" fill="#15803d"/>'
            for x, y in [(418, 146), (418, 174), (478, 160), (510, 160), (542, 160), (602, 146), (602, 174)]
        )
        # Mini side cross-section for I
        + '<rect x="634" y="114" width="18" height="106" fill="#c4b5fd" stroke="#0f172a" stroke-width="2"/>'
        + '<rect x="652" y="132" width="34" height="16" fill="#fde68a" stroke="#0f172a" stroke-width="2"/>'
        + '<rect x="652" y="148" width="34" height="68" fill="#bbf7d0" stroke="#0f172a" stroke-width="2"/>'
        + '<text x="669" y="186" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="9.5" font-weight="900" fill="#0f172a">D</text>'
        + '<line x1="618" y1="156" x2="672" y2="156" stroke="#b91c1c" stroke-width="2.4" marker-end="url(#s20rarr)"/>'
        + '<line x1="618" y1="184" x2="672" y2="184" stroke="#b91c1c" stroke-width="2.4" marker-end="url(#s20rarr)"/>'
        + '<text x="692" y="159" font-family="JetBrains Mono, monospace" font-size="9" font-weight="900" fill="#b91c1c">2-1/4&quot;</text>'
        + '<text x="692" y="187" font-family="JetBrains Mono, monospace" font-size="9" font-weight="900" fill="#b91c1c">3-3/4&quot;</text>'
        + '<text x="652" y="236" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="8.5" font-weight="800" fill="#581c87">on 1/4&quot; sleeve</text>'
        + '<text x="561" y="276" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="13" font-weight="900" fill="#0f172a">7 / SIDE = 14× #8</text>'
        + '<text x="561" y="302" text-anchor="middle" font-family="Inter, sans-serif" font-size="11" font-weight="700" fill="#475569">Front: 2-1/4&quot; from end → Leg A1</text>'
        + '<text x="561" y="324" text-anchor="middle" font-family="Inter, sans-serif" font-size="11" font-weight="800" fill="#15803d">Rear: 1-1/2&quot; from end → [B3] (skips H2!)</text>'
        + '<text x="561" y="348" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="10" font-weight="800" fill="#581c87">Mid: 3× into [D] · 2-1/4&quot; &amp; 3-3/4&quot; ↓</text>'
    )
    return _svg("s20", "Attach rear apron H2 flush and side aprons I with side cross-sections showing exact screw heights down from top edge", body)


def _svg_21_h1_front() -> str:
    body = (
        '<text x="380" y="30" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="15" font-weight="900" fill="#0f172a">FRONT APRON [H1] (80&quot; × 5-1/2&quot;)  •  12× #8 × 1-3/4&quot;</text>'
        # Left: front elevation
        '<rect x="34" y="102" width="464" height="106" fill="#c4b5fd" stroke="#0f172a" stroke-width="3"/>'
        '<rect x="44" y="208" width="44" height="82" fill="#e9d5ff" stroke="#0f172a" stroke-width="2.4"/>'
        '<rect x="444" y="208" width="44" height="82" fill="#e9d5ff" stroke="#0f172a" stroke-width="2.4"/>'
        '<line x1="28" y1="122" x2="504" y2="122" stroke="#b91c1c" stroke-width="2.2" stroke-dasharray="6,4"/>'
        '<text x="266" y="88" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="12.5" font-weight="900" fill="#b91c1c">+1&quot; LIP  •  DRILL OUTER 5-1/2&quot; FACE</text>'
        + "".join(
            f'<circle cx="{x}" cy="144" r="5.5" fill="#15803d"/><circle cx="{x}" cy="178" r="5.5" fill="#15803d"/>'
            for x in [58, 141, 224, 307, 390, 474]
        )
        + _dim("s21", 34, 224, 58, 224, "1-1/2&quot;", 46, 240, "#0f172a", 10)
        + _dim("s21", 474, 224, 498, 224, "1-1/2&quot;", 486, 240, "#0f172a", 10)
        + '<text x="266" y="264" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="12.5" font-weight="900" fill="#0f172a">OVERLAPS [I] 3/4&quot; ENDS  •  6 PAIRS = 12</text>'
        + '<text x="266" y="346" text-anchor="middle" font-family="Inter, sans-serif" font-size="12.5" font-weight="800" fill="#15803d">Dab glue on [I] front ends + clamp  •  Pre-drill &amp; sink 1/8&quot;</text>'
        # RIGHT: SIDE (Y-Z) CROSS-SECTION
        + '<rect x="520" y="54" width="218" height="270" rx="10" fill="#faf5ff" stroke="#0f172a" stroke-width="2.4"/>'
        + _tag(629, 78, "SIDE (Y–Z) SECTION", "#ede9fe")
        + '<rect x="572" y="106" width="20" height="122" fill="#c4b5fd" stroke="#0f172a" stroke-width="2.4"/>'
        + '<rect x="592" y="128" width="44" height="16" fill="#fde68a" stroke="#0f172a" stroke-width="2"/>'
        + '<rect x="592" y="144" width="44" height="72" fill="#fef08a" stroke="#0f172a" stroke-width="2.4"/>'
        + '<rect x="578" y="228" width="14" height="62" fill="#e9d5ff" stroke="#0f172a" stroke-width="2"/>'
        + '<rect x="592" y="216" width="44" height="74" fill="#93c5fd" stroke="#0f172a" stroke-width="2.2"/>'
        + '<text x="614" y="207" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="10.5" font-weight="900" fill="#0f172a">B1</text>'
        + '<text x="614" y="256" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="9.5" font-weight="900" fill="#0f172a">LEG</text>'
        + '<line x1="538" y1="156" x2="622" y2="156" stroke="#b91c1c" stroke-width="2.6" marker-end="url(#s21rarr)"/>'
        + '<line x1="538" y1="188" x2="622" y2="188" stroke="#b91c1c" stroke-width="2.6" marker-end="url(#s21rarr)"/>'
        + '<text x="646" y="159" font-family="JetBrains Mono, monospace" font-size="9.5" font-weight="900" fill="#b91c1c">2-1/4&quot; ↓</text>'
        + '<text x="646" y="191" font-family="JetBrains Mono, monospace" font-size="9.5" font-weight="900" fill="#b91c1c">3-3/4&quot; ↓</text>'
        + '<text x="629" y="308" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="10" font-weight="900" fill="#581c87">H1: 3/4&quot; × 5-1/2&quot;</text>'
        + '<text x="692" y="122" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="9.5" font-weight="800" fill="#b91c1c">+1&quot; lip</text>'
    )
    return _svg("s21", "Front apron H1 elevation and side cross-section showing 12 screws through outer 5.5 inch face into front legs and B1", body)


def _svg_22_backrest_cover() -> str:
    body = (
        '<g stroke="#0f172a" stroke-width="2.6" stroke-linejoin="round">'
        # Left backrest module
        '<polygon points="104,132 346,132 328,284 86,284" fill="#fed7aa"/>'
        '<polygon points="148,284 176,284 176,336 148,336" fill="#fb923c"/>'
        '<polygon points="278,284 306,284 306,336 278,336" fill="#fb923c"/>'
        # Right backrest module
        '<polygon points="414,132 656,132 638,284 396,284" fill="#fed7aa"/>'
        '<polygon points="458,284 486,284 486,336 458,336" fill="#fb923c"/>'
        '<polygon points="588,284 616,284 616,336 588,336" fill="#fb923c"/>'
        '</g>'
        + _tag(216, 208, "[L1] 39-1/4&quot; × 15&quot;", "#fef08a")
        + _tag(526, 208, "[L2] 39-1/4&quot; × 15&quot;", "#fef08a")
        + _tag(162, 358, "[K] ×2", "#fed7aa")
        + _tag(602, 358, "[K] ×2", "#fed7aa")
        + '<text x="380" y="92" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="16" font-weight="900" fill="#0f172a">2 INDEPENDENT 10° DROP-IN BACKRESTS</text>'
        + '<text x="380" y="384" text-anchor="middle" font-family="Inter, sans-serif" font-size="13.5" font-weight="800" fill="#15803d">Lift straight out for flat Table Mode!</text>'
    )
    return _svg("s22", "Two finished drop-in 10 degree backrest modules", body)


def _svg_23_cut_k() -> str:
    # TRUE 1:1 UNIFORM SCALE (s = 21.5 px/in) so 10° tilt and 90° speed-square lines look EXACT!
    # Blank: 22.00" long (x = 34..507) x 3.50" wide (y = 138..213.3). TOP (0") left, FRONT top, BACK bottom.
    # Exact key points (in px):
    #   Front mark (18.500, 0)       = (431.8, 138.0)
    #   Back mark  (17.883, 3.500)   = (418.5, 213.3)
    #   Peg back-top (18.250, 1.416) = (426.4, 168.4)
    #   Peg front-bot (21.824, 0.586)= (503.2, 150.6)
    #   Peg back-bot  (21.574, 2.002)= (497.8, 181.0)
    body = (
        '<text x="380" y="28" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="14.5" font-weight="900" fill="#0f172a">4× [K] 22&quot; BLANKS  •  EXACT 10° SPEED-SQUARE NOTCH TEMPLATE</text>'
        # LEFT PANEL: 22" x 3-1/2" blank (1:1 true scale!)
        '<rect x="18" y="48" width="516" height="270" rx="10" fill="#f8fafc" stroke="#0f172a" stroke-width="2.2"/>'
        + _tag(276, 70, "22&quot; × 3-1/2&quot; BLANK (TOP LEFT)", "#fed7aa")
        # Full 22" dashed outline
        + '<rect x="34" y="138" width="473" height="75.3" fill="#ffffff" stroke="#94a3b8" stroke-width="1.8" stroke-dasharray="6,4"/>'
        # Tiny front-bottom trim wedge (waste)
        + '<polygon points="431.8,138.0 507.0,138.0 507.0,150.6 503.2,150.6" fill="#fee2e2" stroke="#b91c1c" stroke-width="1.4"/>'
        # Big BACK corner waste block (CUT OFF!)
        + '<polygon points="426.4,168.4 497.8,181.0 507.0,181.0 507.0,213.3 418.5,213.3" fill="#fee2e2" stroke="#b91c1c" stroke-width="1.6"/>'
        # Kept wood polygon (EXACT 10° tilt + 90° peg!)
        + '<polygon points="34.0,138.0 431.8,138.0 503.2,150.6 497.8,181.0 426.4,168.4 418.5,213.3 34.0,213.3" fill="#fed7aa" stroke="#0f172a" stroke-width="2.8" stroke-linejoin="round"/>'
        # Highlighted kept 2-1/8" rear shoulder ledge (GREEN!)
        + '<line x1="426.4" y1="168.4" x2="418.5" y2="213.3" stroke="#15803d" stroke-width="4.2"/>'
        # Angled reference line across 18-1/2" to 17-7/8"
        + '<line x1="431.8" y1="138.0" x2="426.4" y2="168.4" stroke="#b91c1c" stroke-width="2.2" stroke-dasharray="4,3"/>'
        # 90° speed-square symbol at peg back-top corner
        + '<path d="M 434.2 169.8 L 432.8 177.6 L 425.0 176.2" fill="none" stroke="#15803d" stroke-width="2"/>'
        # Top dimension: 18-1/2" FRONT edge
        + _dim("s23", 34, 114, 431.8, 114, "18-1/2&quot; (FRONT EDGE)", 233, 106, "#b91c1c", 12)
        + '<line x1="431.8" y1="114" x2="431.8" y2="138" stroke="#b91c1c" stroke-width="1.6" stroke-dasharray="3,2"/>'
        # Bottom dimension: 17-7/8" BACK edge
        + _dim("s23", 34, 240, 418.5, 240, "17-7/8&quot; (BACK EDGE)", 226, 258, "#b91c1c", 12)
        + '<line x1="418.5" y1="213.3" x2="418.5" y2="240" stroke="#b91c1c" stroke-width="1.6" stroke-dasharray="3,2"/>'
        # Labels on board
        + '<text x="50" y="180" font-family="JetBrains Mono, monospace" font-size="11.5" font-weight="900" fill="#0f172a">TOP (0&quot;)</text>'
        + '<text x="255" y="175" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="11" font-weight="900" fill="#9a3412">BOTH LONG EDGES STAY UNCUT!</text>'
        + '<text x="255" y="191" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="9.5" font-weight="800" fill="#475569">1-1/2&quot; thick  •  10° tilt built in</text>'
        # Peg & waste callouts
        + '<text x="466" y="162" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="9" font-weight="900" fill="#0f172a">PEG</text>'
        + '<text x="478" y="128" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="9" font-weight="900" fill="#b91c1c">TRIM 5/8&quot; WEDGE</text>'
        + '<text x="465" y="201" text-anchor="middle" font-family="Inter, sans-serif" font-size="8.5" font-weight="900" fill="#b91c1c">CUT OFF</text>'
        + '<text x="465" y="211" text-anchor="middle" font-family="Inter, sans-serif" font-size="8" font-weight="800" fill="#b91c1c">BACK</text>'
        # Callout line to 1-7/16" peg & 2-1/8" ledge
        + '<text x="464" y="242" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="9.5" font-weight="900" fill="#15803d">90° OFF LINE:</text>'
        + '<text x="464" y="256" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="9" font-weight="800" fill="#15803d">1-7/16&quot; PEG (front)</text>'
        + '<text x="464" y="270" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="9" font-weight="800" fill="#0f172a">2-1/8&quot; LEDGE (back)</text>'
        + '<text x="276" y="299" text-anchor="middle" font-family="Inter, sans-serif" font-size="11.5" font-weight="800" fill="#15803d">Peg length = 3-3/8&quot; (clears bottom #8 stop screw by 1/8&quot;!)</text>'
        # RIGHT PANEL: DROP-IN CHECK (10° backward!)
        + '<rect x="548" y="48" width="194" height="270" rx="10" fill="#f0fdf4" stroke="#15803d" stroke-width="2.4"/>'
        + _tag(645, 70, "DROP-IN CHECK", "#bbf7d0")
        # Slot walls (B2 left, B3 right, open gap, green stop screw underneath)
        + '<rect x="568" y="212" width="28" height="72" fill="#fef08a" stroke="#0f172a" stroke-width="2"/>'
        + '<rect x="628" y="198" width="28" height="72" fill="#fef08a" stroke="#0f172a" stroke-width="2"/>'
        + '<rect x="656" y="198" width="14" height="72" fill="#ddd6fe" stroke="#0f172a" stroke-width="1.8"/>'
        # Cut K standing inside slot tilted 10° backward!
        + '<polygon points="597,264 626,264 626,198 672,198 696,92 664,86 597,198" fill="#fed7aa" stroke="#0f172a" stroke-width="2.4" stroke-linejoin="round"/>'
        + '<line x1="626" y1="198" x2="672" y2="198" stroke="#15803d" stroke-width="4"/>'
        # Bottom stop screw clearing peg by 1/8"
        + '<line x1="582" y1="276" x2="626" y2="276" stroke="#15803d" stroke-width="3.6"/>'
        + '<circle cx="626" cy="276" r="4" fill="#15803d"/>'
        + '<text x="645" y="302" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="9.5" font-weight="900" fill="#15803d">10° BACK · LEDGE FLAT</text>'
        + '<text x="612" y="148" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="9" font-weight="900" fill="#9a3412">10°</text>'
        + '<text x="652" y="189" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="8" font-weight="900" fill="#15803d">2-1/8&quot;</text>'
        # Bottom summary strip
        + '<rect x="34" y="330" width="708" height="50" rx="8" fill="#fffbeb" stroke="#92400e" stroke-width="2.2"/>'
        + '<text x="388" y="352" text-anchor="middle" font-family="Inter, sans-serif" font-size="13" font-weight="900" fill="#92400e">1) Draw line 18-1/2&quot; (front) → 17-7/8&quot; (back)   •   2) Measure 1-7/16&quot; from front along line</text>'
        + '<text x="388" y="370" text-anchor="middle" font-family="Inter, sans-serif" font-size="12" font-weight="800" fill="#0f172a">3) Use speed square 90° off angled line to mark the 3-3/8&quot; peg   •   Cut off BACK corner + tiny 5/8&quot; front wedge!</text>'
    )
    return _svg("s23", "Exact 10-degree speed-square cut template for 4 single-ply 2x4 uprights K and drop-in check showing rear ledge seating flat", body)


def _svg_24_mount_l() -> str:
    body = (
        '<text x="380" y="30" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="15" font-weight="900" fill="#0f172a">DROP [K] IN SLOTS  •  SPACER 2×4  •  12× #8 × 1-3/4&quot;</text>'
        # Left: Front view of L1 & L2 sitting on scrap 2x4 spacer
        '<line x1="36" y1="302" x2="478" y2="302" stroke="#0f172a" stroke-width="3.6"/>'
        '<rect x="44" y="254" width="426" height="48" fill="#e2e8f0" stroke="#0f172a" stroke-width="2.4" stroke-dasharray="6,4"/>'
        '<text x="257" y="283" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="12.5" font-weight="900" fill="#475569">SCRAP 2×4 ON EDGE (3-1/2&quot; TALL)</text>'
        '<rect x="44" y="88" width="206" height="166" fill="#fed7aa" stroke="#0f172a" stroke-width="3"/>'
        '<rect x="264" y="88" width="206" height="166" fill="#fed7aa" stroke="#0f172a" stroke-width="3"/>'
        + _dim("s24", 250, 74, 264, 74, "1/4&quot;", 257, 65, "#b91c1c", 12)
        + "".join(
            f'<rect x="{x}" y="88" width="18" height="166" fill="#fb923c" fill-opacity="0.38" stroke="#9a3412" stroke-width="2" stroke-dasharray="5,3"/>'
            f'<circle cx="{x + 9}" cy="112" r="5" fill="#15803d"/>'
            f'<circle cx="{x + 9}" cy="171" r="5" fill="#15803d"/>'
            f'<circle cx="{x + 9}" cy="230" r="5" fill="#15803d"/>'
            for x in [78, 198, 298, 418]
        )
        + _dim("s24", 30, 88, 30, 112, "2&quot;", 22, 104, "#15803d", 11.5, "end")
        + _dim("s24", 30, 230, 30, 254, "2&quot;", 22, 246, "#15803d", 11.5, "end")
        + '<text x="257" y="338" text-anchor="middle" font-family="Inter, sans-serif" font-size="12" font-weight="800" fill="#0f172a">1) Clamp [L] on spacer  •  2) Trace [K] on back  •  3) Drill 1/8&quot; dead-center from back</text>'
        + '<text x="257" y="357" text-anchor="middle" font-family="Inter, sans-serif" font-size="12" font-weight="800" fill="#15803d">4) Drive 3× #8 × 1-3/4&quot; from FRONT through holes (sink 1/8&quot;)</text>'
        # RIGHT: SIDE (Y-Z) + TOP-DOWN INSET
        + '<rect x="502" y="52" width="236" height="278" rx="10" fill="#f8fafc" stroke="#0f172a" stroke-width="2.4"/>'
        + _tag(620, 74, "SIDE &amp; TOP INSET", "#fed7aa")
        # Side section
        + '<rect x="564" y="102" width="16" height="106" fill="#fed7aa" stroke="#0f172a" stroke-width="2.2"/>'
        + '<rect x="580" y="102" width="54" height="106" fill="#fb923c" stroke="#0f172a" stroke-width="2.2"/>'
        + '<rect x="564" y="208" width="16" height="32" fill="#e2e8f0" stroke="#0f172a" stroke-width="1.8" stroke-dasharray="3,2"/>'
        + '<text x="614" y="143" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="10.5" font-weight="900" fill="#0f172a">[K]</text>'
        + '<text x="607" y="179" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="8.5" font-weight="800" fill="#7c2d12">3-1/2&quot; F–B</text>'
        + '<line x1="518" y1="122" x2="606" y2="122" stroke="#15803d" stroke-width="2.8" marker-end="url(#s24garr)"/>'
        + '<line x1="518" y1="158" x2="606" y2="158" stroke="#15803d" stroke-width="2.8" marker-end="url(#s24garr)"/>'
        + '<line x1="518" y1="194" x2="606" y2="194" stroke="#15803d" stroke-width="2.8" marker-end="url(#s24garr)"/>'
        + '<text x="676" y="148" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="9" font-weight="900" fill="#0f172a">3/4&quot; [L]</text>'
        + '<text x="676" y="162" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="8.5" font-weight="800" fill="#475569">front face</text>'
        + '<text x="676" y="226" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="8.5" font-weight="800" fill="#475569">3-1/2&quot; spacer</text>'
        # Top-down mini badge showing 1-1/2" edge forward
        + '<line x1="518" y1="248" x2="722" y2="248" stroke="#cbd5e1" stroke-width="1.6"/>'
        + '<rect x="572" y="258" width="96" height="14" fill="#fed7aa" stroke="#0f172a" stroke-width="1.8"/>'
        + '<rect x="606" y="272" width="28" height="36" fill="#fb923c" stroke="#0f172a" stroke-width="1.8"/>'
        + '<text x="620" y="320" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="9.5" font-weight="900" fill="#9a3412">TOP: 1-1/2&quot; EDGE FORWARD</text>'
        + '<text x="556" y="295" text-anchor="end" font-family="JetBrains Mono, monospace" font-size="9" font-weight="800" fill="#15803d">center</text>'
        + '<line x1="560" y1="292" x2="604" y2="274" stroke="#15803d" stroke-width="1.6"/>'
    )
    return _svg("s24", "Front layout and side/top-down inset showing L panels screwed centered into K 1.5 inch narrow forward edge", body)


def _svg_25_finish_cover() -> str:
    body = (
        '<g stroke="#0f172a" stroke-width="2.6" stroke-linejoin="round">'
        # Sofa base
        '<rect x="92" y="218" width="44" height="106" fill="#e9d5ff"/>'
        '<rect x="594" y="218" width="44" height="106" fill="#e9d5ff"/>'
        '<rect x="84" y="168" width="562" height="50" fill="#c4b5fd"/>'
        # Cushion
        '<rect x="104" y="138" width="522" height="36" rx="10" fill="#bae6fd"/>'
        # Backrest + pillows
        '<rect x="104" y="74" width="256" height="72" rx="10" fill="#e0f2fe"/>'
        '<rect x="370" y="74" width="256" height="72" rx="10" fill="#e0f2fe"/>'
        # 4 Baskets in bay
        '<rect x="150" y="238" width="96" height="84" rx="6" fill="#f1f5f9"/>'
        '<rect x="260" y="238" width="96" height="84" rx="6" fill="#f1f5f9"/>'
        '<rect x="370" y="238" width="96" height="84" rx="6" fill="#f1f5f9"/>'
        '<rect x="480" y="238" width="96" height="84" rx="6" fill="#f1f5f9"/>'
        '</g>'
        + _tag(365, 160, "78×24×4 CUSHION", "#bae6fd")
        + '<text x="365" y="362" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="15" font-weight="900" fill="#15803d">SOFA  •  BENCH  •  PLAY TABLE (+4× [N] PLUGS)</text>'
    )
    return _svg("s25", "Finished modular bench sofa with cushion, pillows, and 4 storage baskets", body)


def _svg_26_fill_sand() -> str:
    body = (
        '<rect x="44" y="64" width="206" height="270" rx="12" fill="#f8fafc" stroke="#0f172a" stroke-width="2.6"/>'
        + _tag(147, 94, "1. FILL", "#fef08a")
        + '<rect x="82" y="138" width="130" height="72" fill="#c4b5fd" stroke="#0f172a" stroke-width="2.2"/>'
        + '<circle cx="114" cy="174" r="10" fill="#fde68a" stroke="#0f172a" stroke-width="2"/>'
        + '<circle cx="180" cy="174" r="10" fill="#fde68a" stroke="#0f172a" stroke-width="2"/>'
        + '<text x="147" y="256" text-anchor="middle" font-family="Inter, sans-serif" font-size="14" font-weight="900" fill="#0f172a">Dab wood filler</text>'
        + '<text x="147" y="280" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="14" font-weight="800" fill="#15803d">WAIT 30 MIN</text>'

        + '<rect x="277" y="64" width="206" height="270" rx="12" fill="#f8fafc" stroke="#0f172a" stroke-width="2.6"/>'
        + _tag(380, 94, "2. SAND", "#dbeafe")
        + '<circle cx="380" cy="174" r="44" fill="#fef3c7" stroke="#0f172a" stroke-width="2.8"/>'
        + '<text x="380" y="180" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="14" font-weight="900" fill="#0f172a">80→120→180</text>'
        + '<text x="380" y="256" text-anchor="middle" font-family="Inter, sans-serif" font-size="14" font-weight="900" fill="#0f172a">Sand smooth</text>'
        + '<text x="380" y="280" text-anchor="middle" font-family="Inter, sans-serif" font-size="13" font-weight="700" fill="#475569">All flat faces</text>'

        + '<rect x="510" y="64" width="206" height="270" rx="12" fill="#f0fdf4" stroke="#15803d" stroke-width="2.6"/>'
        + _tag(613, 94, "3. EASE LIP", "#bbf7d0")
        + '<path d="M 556 218 L 556 154 Q 556 132 578 132 L 664 132 L 664 218 Z" fill="#c4b5fd" stroke="#0f172a" stroke-width="2.8"/>'
        + '<circle cx="566" cy="142" r="14" fill="none" stroke="#15803d" stroke-width="2.6" stroke-dasharray="4,3"/>'
        + '<text x="613" y="256" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="15" font-weight="900" fill="#15803d">1/8&quot; SOFT EDGE</text>'
        + '<text x="613" y="280" text-anchor="middle" font-family="Inter, sans-serif" font-size="13" font-weight="700" fill="#0f172a">Top +1&quot; tray lip</text>'
    )
    return _svg("s26", "Fill recessed screw holes, sand 80 to 120 to 180 grit, and ease top lip", body)


def _svg_27_poly_wax_plugs() -> str:
    body = (
        '<rect x="44" y="64" width="206" height="270" rx="12" fill="#f0f9ff" stroke="#0284c7" stroke-width="2.6"/>'
        + _tag(147, 94, "1. MASK PEGS", "#bae6fd")
        + '<polygon points="108,128 164,128 158,200 102,200" fill="#fed7aa" stroke="#0f172a" stroke-width="2.4"/>'
        + '<rect x="102" y="200" width="38" height="44" fill="#0284c7" stroke="#0f172a" stroke-width="2.4"/>'
        + '<text x="147" y="274" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="13.5" font-weight="900" fill="#0c4a6e">3-3/8&quot; TAPE</text>'
        + '<text x="147" y="296" text-anchor="middle" font-family="Inter, sans-serif" font-size="12.5" font-weight="700" fill="#0f172a">Keep pegs bare!</text>'

        + '<rect x="277" y="64" width="206" height="270" rx="12" fill="#f8fafc" stroke="#0f172a" stroke-width="2.6"/>'
        + _tag(380, 94, "2. 3× POLY", "#fef08a")
        + '<rect x="334" y="140" width="92" height="90" rx="8" fill="#fef3c7" stroke="#0f172a" stroke-width="2.8"/>'
        + '<text x="380" y="192" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="16" font-weight="900" fill="#92400e">POLY</text>'
        + '<text x="380" y="274" text-anchor="middle" font-family="Inter, sans-serif" font-size="14" font-weight="900" fill="#0f172a">3 thin coats</text>'
        + '<text x="380" y="296" text-anchor="middle" font-family="Inter, sans-serif" font-size="12.5" font-weight="700" fill="#475569">Water-based</text>'

        + '<rect x="510" y="64" width="206" height="270" rx="12" fill="#f0fdf4" stroke="#15803d" stroke-width="2.6"/>'
        + _tag(613, 94, "3. WAX + [N]", "#bbf7d0")
        + '<rect x="556" y="146" width="32" height="72" fill="#fed7aa" stroke="#0f172a" stroke-width="2.4"/>'
        + '<rect x="606" y="160" width="54" height="58" fill="#86efac" stroke="#0f172a" stroke-width="2.4"/>'
        + '<text x="633" y="194" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="14" font-weight="900" fill="#14532d">[N]</text>'
        + '<text x="613" y="274" text-anchor="middle" font-family="Inter, sans-serif" font-size="13" font-weight="900" fill="#15803d">Sand [N] 10s + wax</text>'
        + '<text x="613" y="296" text-anchor="middle" font-family="Inter, sans-serif" font-size="12" font-weight="700" fill="#0f172a">Pegs &amp; plugs glide!</text>'
    )
    return _svg("s27", "Mask pegs, apply 3 coats poly, and wax pegs plus 4 table-mode plugs", body)


def _svg_cut_p1_legs() -> str:
    rows = [
        ("#1", [("A1 · 16-1/8&quot;", 102, "#93c5fd"), ("A1 · 16-1/8&quot;", 102, "#93c5fd"), ("A1 · 16-1/8&quot;", 102, "#93c5fd"), ("A1 · 16-1/8&quot;", 102, "#93c5fd"), ("A2 · 12-5/8&quot;", 82, "#dbeafe"), ("A2 · 12-5/8&quot;", 82, "#dbeafe")]),
        ("#2", [("A1 · 16-1/8&quot;", 108, "#93c5fd"), ("A2 · 12-5/8&quot;", 88, "#dbeafe"), ("SAVE-A  (67&quot;)", 420, "#dcfce7")]),
        ("#3", [("A2 · 12-5/8&quot;", 88, "#dbeafe"), ("SAVE-B  (83&quot;)", 528, "#dcfce7")]),
        ("#4", [("A2 · 12-5/8&quot;", 88, "#dbeafe"), ("SAVE-C  (83&quot;)", 528, "#dcfce7")]),
    ]
    parts = [
        '<text x="380" y="36" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="16" font-weight="900" fill="#92400e">GRAB 4× 2×4 (8 ft)  •  90° CUTS  •  LABEL GREEN LEFTOVERS!</text>'
    ]
    for i, (num, segs) in enumerate(rows):
        y = 58 + i * 64
        parts.append(f'<text x="26" y="{y + 28}" font-family="JetBrains Mono, monospace" font-size="18" font-weight="900" fill="#0f172a">{num}</text>')
        parts.append(f'<rect x="74" y="{y}" width="654" height="44" fill="#e2e8f0" stroke="#0f172a" stroke-width="2.6" rx="3"/>')
        cx = 74
        for idx, (lbl, w, fill) in enumerate(segs):
            stroke_c = "#15803d" if fill == "#dcfce7" else "#0f172a"
            parts.append(f'<rect x="{cx}" y="{y}" width="{w}" height="44" fill="{fill}" stroke="{stroke_c}" stroke-width="2.4"/>')
            if idx > 0:
                parts.append(f'<line x1="{cx}" y1="{y - 7}" x2="{cx}" y2="{y + 51}" stroke="#b91c1c" stroke-width="2.8" stroke-dasharray="5,3"/>')
            fs = 15 if w >= 220 else (10.5 if w >= 85 else 9.5)
            txt_c = "#14532d" if fill == "#dcfce7" else "#0f172a"
            parts.append(f'<text x="{cx + w/2:.1f}" y="{y + 27}" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="{fs}" font-weight="900" fill="{txt_c}">{lbl}</text>')
            cx += w
    parts.append('<text x="292" y="366" text-anchor="middle" font-family="Inter, sans-serif" font-size="12.5" font-weight="800" fill="#15803d">Label green leftovers SAVE-A, SAVE-B, SAVE-C (Steps 2 &amp; 3)!</text>')
    parts.append(_xsec_badge(696, 360, 16, 28, "2×4 SECTION", "1-1/2&quot; × 3-1/2&quot;", "#93c5fd"))
    return _svg("cp1l", "Cut 4 2x4 boards into 5 A1 and 5 A2 leg plies and label SAVE-A B C leftovers", "".join(parts))


def _svg_cut_p1_sleeves() -> str:
    body = (
        '<text x="380" y="34" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="16" font-weight="900" fill="#6b21a8">GRAB 7× 1/4&quot;×4&quot;×48&quot; BASSWOOD  •  ZERO RIP CUTS!</text>'
        '<text x="26" y="106" font-family="JetBrains Mono, monospace" font-size="16" font-weight="900" fill="#6b21a8">#1–#6</text>'
        '<text x="26" y="126" font-family="JetBrains Mono, monospace" font-size="12.5" font-weight="700" fill="#64748b">(×3 ea)</text>'
        '<rect x="108" y="76" width="540" height="62" fill="#e2e8f0" stroke="#0f172a" stroke-width="2.6" rx="3"/>'
        '<rect x="108" y="76" width="146" height="62" fill="#f3e8ff" stroke="#0f172a" stroke-width="2.6"/>'
        '<rect x="254" y="76" width="146" height="62" fill="#f3e8ff" stroke="#0f172a" stroke-width="2.6"/>'
        '<rect x="400" y="76" width="146" height="62" fill="#f3e8ff" stroke="#0f172a" stroke-width="2.6"/>'
        '<line x1="254" y1="66" x2="254" y2="148" stroke="#b91c1c" stroke-width="2.8" stroke-dasharray="5,3"/>'
        '<line x1="400" y1="66" x2="400" y2="148" stroke="#b91c1c" stroke-width="2.8" stroke-dasharray="5,3"/>'
        '<line x1="546" y1="66" x2="546" y2="148" stroke="#b91c1c" stroke-width="2.8" stroke-dasharray="5,3"/>'
        '<text x="181" y="112" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="15" font-weight="900" fill="#581c87">[P] 12-3/8&quot;</text>'
        '<text x="327" y="112" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="15" font-weight="900" fill="#581c87">[P] 12-3/8&quot;</text>'
        '<text x="473" y="112" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="15" font-weight="900" fill="#581c87">[P] 12-3/8&quot;</text>'
        '<text x="598" y="112" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="12" font-weight="700" fill="#64748b">SCRAP</text>'
        '<text x="694" y="112" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="16" font-weight="900" fill="#581c87">= 18</text>'

        '<text x="26" y="204" font-family="JetBrains Mono, monospace" font-size="16" font-weight="900" fill="#6b21a8">#7</text>'
        '<text x="26" y="224" font-family="JetBrains Mono, monospace" font-size="12.5" font-weight="700" fill="#64748b">(×2)</text>'
        '<rect x="108" y="174" width="540" height="62" fill="#e2e8f0" stroke="#0f172a" stroke-width="2.6" rx="3"/>'
        '<rect x="108" y="174" width="146" height="62" fill="#f3e8ff" stroke="#0f172a" stroke-width="2.6"/>'
        '<rect x="254" y="174" width="146" height="62" fill="#f3e8ff" stroke="#0f172a" stroke-width="2.6"/>'
        '<rect x="400" y="174" width="146" height="62" fill="#f0fdf4" stroke="#15803d" stroke-width="2.2" stroke-dasharray="5,3"/>'
        '<line x1="254" y1="164" x2="254" y2="246" stroke="#b91c1c" stroke-width="2.8" stroke-dasharray="5,3"/>'
        '<line x1="400" y1="164" x2="400" y2="246" stroke="#b91c1c" stroke-width="2.8" stroke-dasharray="5,3"/>'
        '<text x="181" y="210" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="15" font-weight="900" fill="#581c87">[P] 12-3/8&quot;</text>'
        '<text x="327" y="210" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="15" font-weight="900" fill="#581c87">[P] 12-3/8&quot;</text>'
        '<text x="473" y="210" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="13" font-weight="800" fill="#15803d">SPARE</text>'
        '<text x="694" y="210" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="16" font-weight="900" fill="#15803d">= 20</text>'

        '<rect x="34" y="268" width="512" height="94" rx="10" fill="#faf5ff" stroke="#7e22ce" stroke-width="2.4"/>'
        '<rect x="52" y="316" width="166" height="24" fill="#cbd5e1" stroke="#0f172a" stroke-width="2"/>'
        '<rect x="52" y="305" width="166" height="11" fill="#e9d5ff" stroke="#0f172a" stroke-width="1.8"/>'
        '<rect x="52" y="294" width="166" height="11" fill="#f3e8ff" stroke="#0f172a" stroke-width="1.8"/>'
        '<text x="382" y="308" text-anchor="middle" font-family="Inter, sans-serif" font-size="14" font-weight="900" fill="#0f172a">Stack 2–3 on scrap 2×4</text>'
        '<text x="382" y="330" text-anchor="middle" font-family="Inter, sans-serif" font-size="12" font-weight="700" fill="#581c87">Clamp square guide • depth 1/8&quot; below</text>'
        + _xsec_badge(696, 315, 6, 28, "BASSWOOD [P]", "1/4&quot; × 3-1/2&quot;", "#f3e8ff", "#7e22ce")
    )
    return _svg("cp1p", "Cut 7 Basswood boards into 20 quarter-inch leg sleeves at 12-3/8 inches", body)


def _svg_cut_p2_frame() -> str:
    rows = [
        ("SAVE-B", 566, [("B2 · 78-1/2&quot;", 520, "#fef08a")]),
        ("#5", 626, [("B1 · 78-1/2&quot;", 504, "#fef08a"), ("SAVE-D (17&quot;)", 122, "#dcfce7")]),
        ("#6", 626, [("C · 71-1/2&quot;", 462, "#fed7aa"), ("SAVE-E (24&quot;)", 164, "#dcfce7")]),
        ("#7", 626, [("E · 20&quot;", 128, "#bbf7d0"), ("E · 20&quot;", 128, "#bbf7d0"), ("E · 20&quot;", 128, "#bbf7d0"), ("E · 20&quot;", 128, "#bbf7d0"), ("SAVE-F (15&quot;)", 114, "#dcfce7")]),
    ]
    parts = [
        '<text x="380" y="36" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="15.5" font-weight="900" fill="#92400e">GRAB SAVE-B + 3 NEW 2×4s (#5, #6, #7)  •  90° CUTS</text>'
    ]
    for i, (num, bw, segs) in enumerate(rows):
        y = 58 + i * 64
        parts.append(f'<text x="18" y="{y + 28}" font-family="JetBrains Mono, monospace" font-size="15" font-weight="900" fill="#0f172a">{num}</text>')
        parts.append(f'<rect x="102" y="{y}" width="{bw}" height="44" fill="#e2e8f0" stroke="#0f172a" stroke-width="2.6" rx="3"/>')
        cx = 102
        for idx, (lbl, w, fill) in enumerate(segs):
            stroke_c = "#15803d" if fill == "#dcfce7" else "#0f172a"
            parts.append(f'<rect x="{cx}" y="{y}" width="{w}" height="44" fill="{fill}" stroke="{stroke_c}" stroke-width="2.4"/>')
            if idx > 0:
                parts.append(f'<line x1="{cx}" y1="{y - 7}" x2="{cx}" y2="{y + 51}" stroke="#b91c1c" stroke-width="2.8" stroke-dasharray="5,3"/>')
            fs = 14 if w >= 160 else (11.5 if w >= 110 else 10)
            txt_c = "#14532d" if fill == "#dcfce7" else "#0f172a"
            parts.append(f'<text x="{cx + w/2:.1f}" y="{y + 27}" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="{fs}" font-weight="900" fill="{txt_c}">{lbl}</text>')
            cx += w
    parts.append('<text x="292" y="366" text-anchor="middle" font-family="Inter, sans-serif" font-size="12.5" font-weight="800" fill="#15803d">Label green leftovers SAVE-D, SAVE-E, SAVE-F (Section 03)!</text>')
    parts.append(_xsec_badge(696, 360, 16, 28, "2×4 SECTION", "1-1/2&quot; × 3-1/2&quot;", "#fef08a"))
    return _svg("cp2f", "Cut frame rails B1 B2 C and 4 joists E and save offcuts D E F", "".join(parts))


def _svg_cut_p3_slots() -> str:
    rows = [
        ("SAVE-C", 566, [("B3 · 78-1/2&quot;", 520, "#fef08a")]),
        ("SAVE-A", 458, [("D · 18-1/2&quot;", 128, "#bbf7d0"), ("F · 22-3/4&quot;", 156, "#fecaca"), ("F · 22-3/4&quot;", 156, "#fecaca")]),
        ("SAVE-E", 174, [("D · 18-1/2&quot;", 130, "#bbf7d0")]),
        ("SAVE-F", 128, [("F · 12-1/2&quot;", 94, "#fecaca")]),
        ("SAVE-D", 142, [("F · 7&quot;", 56, "#fecaca"), ("F · 7&quot;", 56, "#fecaca")]),
    ]
    parts = [
        '<text x="380" y="34" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="15.5" font-weight="900" fill="#15803d">ZERO NEW BOARDS!  USE SAVED OFFCUTS: A, C, D, E, F</text>'
    ]
    for i, (num, bw, segs) in enumerate(rows):
        y = 60 + i * 64
        parts.append(f'<text x="18" y="{y + 30}" font-family="JetBrains Mono, monospace" font-size="15" font-weight="900" fill="#15803d">{num}</text>')
        parts.append(f'<rect x="102" y="{y}" width="{bw}" height="46" fill="#e2e8f0" stroke="#0f172a" stroke-width="2.6" rx="3"/>')
        cx = 102
        for idx, (lbl, w, fill) in enumerate(segs):
            parts.append(f'<rect x="{cx}" y="{y}" width="{w}" height="46" fill="{fill}" stroke="#0f172a" stroke-width="2.4"/>')
            if idx > 0:
                parts.append(f'<line x1="{cx}" y1="{y - 7}" x2="{cx}" y2="{y + 53}" stroke="#b91c1c" stroke-width="2.6" stroke-dasharray="5,3"/>')
            fs = 14 if w >= 160 else (11.5 if w >= 85 else 10.5)
            parts.append(f'<text x="{cx + w/2:.1f}" y="{y + 28}" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="{fs}" font-weight="900" fill="#0f172a">{lbl}</text>')
            cx += w
    parts.append('<text x="292" y="388" text-anchor="middle" font-family="Inter, sans-serif" font-size="12.5" font-weight="800" fill="#0f172a">Uses 100% of framing 2×4s — set [B3] &amp; 5× [F] aside for Sec 04!</text>')
    parts.append(_xsec_badge(696, 340, 16, 28, "2×4 SECTION", "1-1/2&quot; × 3-1/2&quot;", "#bbf7d0"))
    return _svg("cp3s", "Cut backer rail B3, side rails D, and 5 spacers F from saved offcuts", "".join(parts))


def _svg_cut_p4_deck() -> str:
    body = (
        '<text x="380" y="36" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="15.5" font-weight="900" fill="#92400e">GRAB 24-1/2&quot; × 96&quot; STORE-RIPPED PLYWOOD STRIP</text>'
        '<rect x="96" y="106" width="524" height="162" fill="#e2e8f0" stroke="#0f172a" stroke-width="2.6"/>'
        '<rect x="96" y="106" width="424" height="162" fill="#fde68a" stroke="#0f172a" stroke-width="3"/>'
        '<line x1="520" y1="88" x2="520" y2="286" stroke="#b91c1c" stroke-width="3.6" stroke-dasharray="7,4"/>'
        '<text x="308" y="176" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="28" font-weight="900" fill="#0f172a">[G] SEAT DECK</text>'
        '<text x="308" y="212" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="20" font-weight="800" fill="#92400e">78-1/2&quot; × 24-1/2&quot;</text>'
        '<text x="570" y="192" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="14" font-weight="700" fill="#64748b">SCRAP</text>'
        + _dim("cp4d", 96, 86, 520, 86, "78-1/2&quot;", 308, 76, "#0f172a", 16)
        + _dim("cp4d", 78, 106, 78, 268, "24-1/2&quot;", 70, 192, "#0f172a", 13, "end")
        + '<rect x="636" y="128" width="106" height="118" rx="10" fill="#f0fdf4" stroke="#15803d" stroke-width="2.6"/>'
        + _check_badge(689, 162, True, "")
        + '<text x="689" y="206" text-anchor="middle" font-family="Inter, sans-serif" font-size="12.5" font-weight="900" fill="#15803d">BLADE ON</text>'
        + '<text x="689" y="224" text-anchor="middle" font-family="Inter, sans-serif" font-size="12.5" font-weight="900" fill="#15803d">WASTE SIDE</text>'
        + '<text x="292" y="346" text-anchor="middle" font-family="Inter, sans-serif" font-size="13.5" font-weight="800" fill="#15803d">Save your leftover 8&quot; × 96&quot; ply strip as the Sec 04 top-stop!</text>'
        + _xsec_badge(696, 348, 28, 10, "PLYWOOD [G]", "3/4&quot; THICK", "#fde68a", "#92400e")
    )
    return _svg("cp4d", "Crosscut 24-1/2 inch plywood strip to 78-1/2 inches for seat deck G and save 8 inch strip for Section 04", body)


def _svg_cut_p5_aprons() -> str:
    body = (
        '<text x="380" y="38" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="16" font-weight="900" fill="#5b21b6">GRAB 3× 1×6 (8 ft) BOARDS  •  90° CUTS, ZERO RIPS!</text>'
        '<text x="26" y="114" font-family="JetBrains Mono, monospace" font-size="16" font-weight="900" fill="#0f172a">1×6 #1</text>'
        '<rect x="112" y="80" width="608" height="54" fill="#e2e8f0" stroke="#0f172a" stroke-width="2.6"/>'
        '<rect x="112" y="80" width="506" height="54" fill="#ede9fe" stroke="#0f172a" stroke-width="2.6"/>'
        '<line x1="618" y1="70" x2="618" y2="144" stroke="#b91c1c" stroke-width="2.8" stroke-dasharray="5,3"/>'
        '<text x="365" y="113" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="19" font-weight="900" fill="#4c1d95">H1 · 80&quot;  (FRONT)</text>'

        '<text x="26" y="200" font-family="JetBrains Mono, monospace" font-size="16" font-weight="900" fill="#0f172a">1×6 #2</text>'
        '<rect x="112" y="166" width="608" height="54" fill="#e2e8f0" stroke="#0f172a" stroke-width="2.6"/>'
        '<rect x="112" y="166" width="496" height="54" fill="#ede9fe" stroke="#0f172a" stroke-width="2.6"/>'
        '<line x1="608" y1="156" x2="608" y2="230" stroke="#b91c1c" stroke-width="2.8" stroke-dasharray="5,3"/>'
        '<text x="360" y="199" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="19" font-weight="900" fill="#4c1d95">H2 · 78-1/2&quot;  (REAR)</text>'

        '<text x="26" y="286" font-family="JetBrains Mono, monospace" font-size="16" font-weight="900" fill="#0f172a">1×6 #3</text>'
        '<rect x="112" y="252" width="608" height="54" fill="#e2e8f0" stroke="#0f172a" stroke-width="2.6"/>'
        '<rect x="112" y="252" width="194" height="54" fill="#ddd6fe" stroke="#0f172a" stroke-width="2.6"/>'
        '<rect x="306" y="252" width="194" height="54" fill="#ddd6fe" stroke="#0f172a" stroke-width="2.6"/>'
        '<line x1="306" y1="242" x2="306" y2="316" stroke="#b91c1c" stroke-width="2.8" stroke-dasharray="5,3"/>'
        '<line x1="500" y1="242" x2="500" y2="316" stroke="#b91c1c" stroke-width="2.8" stroke-dasharray="5,3"/>'
        '<text x="209" y="285" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="16" font-weight="900" fill="#4c1d95">I · 28-1/4&quot;</text>'
        '<text x="403" y="285" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="16" font-weight="900" fill="#4c1d95">I · 28-1/4&quot;</text>'

        '<text x="290" y="356" text-anchor="middle" font-family="Inter, sans-serif" font-size="13.5" font-weight="800" fill="#0f172a">All 4 straight 90° cuts — pick prettiest face outward!</text>'
        + _xsec_badge(696, 352, 9, 30, "1×6 APRONS", "3/4&quot; × 5-1/2&quot;", "#ddd6fe", "#5b21b6")
    )
    return _svg("cp5a", "Cut three 1x6 boards into front H1, rear H2, and two side aprons I", body)


def _svg_cut_p6_back() -> str:
    body = (
        '<text x="380" y="36" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="15.5" font-weight="900" fill="#9a3412">GRAB LAST 2×4 (#8)  +  15&quot; × 96&quot; PLYWOOD STRIP</text>'
        # 2x4 #8 -> 4x K (22") + 4x N (1-9/16")
        '<text x="22" y="126" font-family="JetBrains Mono, monospace" font-size="16" font-weight="900" fill="#0f172a">2×4 #8</text>'
        '<rect x="104" y="92" width="626" height="58" fill="#e2e8f0" stroke="#0f172a" stroke-width="2.6"/>'
        '<rect x="104" y="92" width="138" height="58" fill="#fed7aa" stroke="#0f172a" stroke-width="2.4"/>'
        '<rect x="242" y="92" width="138" height="58" fill="#fed7aa" stroke="#0f172a" stroke-width="2.4"/>'
        '<rect x="380" y="92" width="138" height="58" fill="#fed7aa" stroke="#0f172a" stroke-width="2.4"/>'
        '<rect x="518" y="92" width="138" height="58" fill="#fed7aa" stroke="#0f172a" stroke-width="2.4"/>'
        '<rect x="656" y="92" width="64" height="58" fill="#86efac" stroke="#15803d" stroke-width="2.4"/>'
        '<text x="173" y="126" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="14" font-weight="900" fill="#0f172a">K · 22&quot;</text>'
        '<text x="311" y="126" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="14" font-weight="900" fill="#0f172a">K · 22&quot;</text>'
        '<text x="449" y="126" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="14" font-weight="900" fill="#0f172a">K · 22&quot;</text>'
        '<text x="587" y="126" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="14" font-weight="900" fill="#0f172a">K · 22&quot;</text>'
        '<text x="688" y="126" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="13" font-weight="900" fill="#14532d">4×[N]</text>'
        '<text x="688" y="170" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="11.5" font-weight="800" fill="#15803d">1-9/16&quot; ea</text>'

        # 15" plywood strip -> 2x L (39-1/4")
        '<text x="22" y="256" font-family="JetBrains Mono, monospace" font-size="15" font-weight="900" fill="#0f172a">15&quot; PLY</text>'
        '<rect x="104" y="206" width="626" height="90" fill="#e2e8f0" stroke="#0f172a" stroke-width="2.6"/>'
        '<rect x="104" y="206" width="256" height="90" fill="#fde68a" stroke="#0f172a" stroke-width="2.8"/>'
        '<rect x="360" y="206" width="256" height="90" fill="#fde68a" stroke="#0f172a" stroke-width="2.8"/>'
        '<line x1="360" y1="194" x2="360" y2="308" stroke="#b91c1c" stroke-width="3.2" stroke-dasharray="6,4"/>'
        '<line x1="616" y1="194" x2="616" y2="308" stroke="#b91c1c" stroke-width="3.2" stroke-dasharray="6,4"/>'
        '<text x="232" y="246" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="20" font-weight="900" fill="#0f172a">[L1]</text>'
        '<text x="232" y="272" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="15" font-weight="800" fill="#92400e">39-1/4&quot; × 15&quot;</text>'
        '<text x="488" y="246" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="20" font-weight="900" fill="#0f172a">[L2]</text>'
        '<text x="488" y="272" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="15" font-weight="800" fill="#92400e">39-1/4&quot; × 15&quot;</text>'
        '<text x="673" y="256" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="12" font-weight="700" fill="#64748b">SCRAP</text>'
        '<text x="288" y="356" text-anchor="middle" font-family="Inter, sans-serif" font-size="12.5" font-weight="800" fill="#0f172a">Sand [N] faces 10s so they glide smoothly in slots!</text>'
        + _xsec_badge(696, 352, 16, 28, "2×4 / PLY", "1-1/2×3-1/2 | 3/4&quot;", "#fed7aa", "#9a3412")
    )
    return _svg("cp6b", "Cut 2x4 board 8 into four 22-inch K blanks and four N plugs, and 15-inch plywood strip into L1 and L2", body)


# ==============================================================================
# SLIDE DEFINITIONS (31 TOTAL: CUT-AS-YOU-BUILD INSIDE EACH SECTION 01–07)
# ==============================================================================

_IKEA_CHAPTERS = [
    ("01 Legs", 0),
    ("02 Frame", 7),
    ("03 Deck", 12),
    ("04 Slots", 17),
    ("05 Aprons", 20),
    ("06 Back", 24),
    ("07 Finish", 28),
]

_IKEA_SLIDES = [
    # 01 BUILD 5 WRAPPED LEGS (Pages 1–7)
    dict(kind="cover", code="01", sec="Legs", title="Build 5 Wrapped Legs",
         svg=_svg_05_legs_cover,
         parts=["4× 2×4 (8')", "7× 1/4\"×4\" (4')"],
         hw=["#10×2-1/2\" ×20", "Wood Glue", "2\" Pads ×4", "Side Rollers ×3"],
         tools=["Circular Saw", "Speed Square", "Drill (#2 Red)", "4 Clamps", "Painter's Tape", "Damp Rag"]),
    dict(kind="cut", code="1.1", sec="Legs", title="CUT: 5× [A1] + 5× [A2] Leg Plies",
         svg=_svg_cut_p1_legs,
         line="Straight 90° cuts. Label green leftovers SAVE-A (67\"), SAVE-B (83\"), SAVE-C (83\")!"),
    dict(kind="cut", code="1.2", sec="Legs", title="CUT: 20× [P] Leg Sleeves (12-3/8\")",
         svg=_svg_cut_p1_sleeves,
         line="Zero rip cuts! Stack 2–3 Basswood boards on scrap 2×4 + speed square guide."),
    dict(kind="step", code="1.3", sec="Legs", title="Glue & Screw A1 + A2 (×5 Legs)",
         svg=_svg_06_laminate_legs,
         line="Flush at bottom. Drive 4× #10 × 2-1/2\" from A1 → A2 at 3\" & 10\" up."),
    dict(kind="step", code="1.4", sec="Legs", title="Glue [P] Front & Back FIRST",
         svg=_svg_07_sleeve_stage1,
         line="NO SCREWS! Align bottom-flush (1/4\" gap under ledge) on 3-1/2\" faces."),
    dict(kind="step", code="1.5", sec="Legs", title="Glue [P] Left & Right Over Seams",
         svg=_svg_08_sleeve_stage2,
         line="Wrap 3 tape bands, clamp 2 L–R + 2 F–B (30–45 min), wipe wet glue!"),
    dict(kind="step", code="1.6", sec="Legs", title="20° Bevel, Front Pads & Side Rollers",
         svg=_svg_09_bevel_pads_rollers,
         line="Front pads screw to 2×4 core. Rear rollers bolt to inner face (5/16\" reveal)."),

    # 02 JOIST LADDER & FRONT BEAM (Pages 8–12)
    dict(kind="cover", code="02", sec="Frame", title="Joist Ladder & Front Beam",
         svg=_svg_10_frame_cover,
         parts=["SAVE-B (83\")", "3× 2×4 (#5–#7)", "5 Built Legs"],
         hw=["#10×2-1/2\" ×41", "Wood Glue"],
         tools=["Circular Saw", "Speed Square", "Drill (#2 Red)", "Tape Measure", "4 Clamps"]),
    dict(kind="cut", code="2.1", sec="Frame", title="CUT: Rails [B1, B2, C] + 4× [E] Joists",
         svg=_svg_cut_p2_frame,
         line="Save the green leftovers labeled SAVE-D (17\"), SAVE-E (24\"), SAVE-F (15\")!"),
    dict(kind="step", code="2.2", sec="Frame", title="Screw 4 Joists [E] Into [C] & [B2]",
         svg=_svg_11_joist_marks,
         line="Mark centers from LEFT end. Drive 2× #10 straight through outer faces."),
    dict(kind="step", code="2.3", sec="Frame", title="Set on 5 Legs & Laminate [B1]",
         svg=_svg_12_laminate_b1,
         line="Center Leg_BC @ 39-1/4\". Drive 10× #10 from inside C → B1 zig-zag."),
    dict(kind="step", code="2.4", sec="Frame", title="Lock All 5 Legs to [B1] & [B2]",
         svg=_svg_13_lock_legs,
         line="3× #10 × 2-1/2\" through each upper A1 tongue (triangle: 1\" & 2-1/2\" down)."),

    # 03 SIDE RAILS & 3/4" SEAT DECK (Pages 13–17 — keeps 3.1 & 3.2 matching completed work!)
    dict(kind="cover", code="03", sec="Deck", title="Side Rails [D] & 3/4\" Seat Deck",
         svg=_svg_17_deck_cover,
         parts=["SAVE-A, C, D, E, F", "24-1/2\"×96\" Ply Strip"],
         hw=["#10×2-1/2\" ×8", "#8×1-3/4\" ×36", "Wood Glue"],
         tools=["Circular Saw", "Drill (#2 Red + 1/8\")", "Tape Measure", "Pencil"]),
    dict(kind="cut", code="3.1", sec="Deck", title="CUT: [B3], 2× [D] & 5× [F] From Offcuts",
         svg=_svg_cut_p3_slots,
         line="Uses all 5 saved leftovers (A, C, D, E, F). Set [B3] & 5× [F] aside for Sec 04!"),
    dict(kind="step", code="3.2", sec="Deck", title="Toe-Screw Side Rails [D]",
         svg=_svg_15_side_rails,
         line="Top flush @ 16-1/2\". Pre-drill 1/8\" @ 45°, drive 2× #10 per end + glue."),
    dict(kind="cut", code="3.3", sec="Deck", title="CUT: Crosscut Seat Deck [G] to 78-1/2\"",
         svg=_svg_cut_p4_deck,
         line="One straight 90° cut (blade on waste side). Save 8\" ply strip for Sec 04 stop!"),
    dict(kind="step", code="3.4", sec="Deck", title="Glue & Screw Seat Deck [G]",
         svg=_svg_18_deck_screws,
         line="Flush w/ [B1], [D] & back of [B2]. Mark joists @ 15-3/4\", 31-1/4\", 47-1/4\", 62-3/4\"."),

    # 04 RAISED REAR BACKREST SLOTS (Pages 18–20)
    dict(kind="cover", code="04", sec="Slots", title="Raised Rear Backrest Slots",
         svg=_svg_14_slots_cover,
         parts=["Cut [B3] + 5× [F] (from 3.1)"],
         hw=["#10×2-1/2\" ×24", "#8×1-3/4\" ×8", "Wood Glue"],
         tools=["Drill (#2 Red)", "4 Clamps", "8\" Ply Strip (Top Stop)", "Scrap 2×4 + 1/8\" Shim"]),
    dict(kind="step", code="4.1", sec="Slots", title="Stage 1: Clamp Top Stop & Screw 5× [F] → [B2]",
         svg=_svg_16a_spacers_stage1,
         line="Clamp 8\" ply strip overhanging 3\" out back. Push [F] UP; 12× #10 @ 1-1/2\" & 2-1/2\" down."),
    dict(kind="step", code="4.2", sec="Slots", title="Stage 2: Screw [B3] → [F] & Add 8× Plug Stops",
         svg=_svg_16b_b3_stage2_and_stops,
         line="Offset 12× #10 by 1\" sideways. Drive 8× #8 stops into B2's exposed bottom 3/4\" strip (3/4\" out)!"),

    # 05 1x6 OUTER APRONS (Pages 20–23)
    dict(kind="cover", code="05", sec="Aprons", title="1×6 Outer Tray Aprons",
         svg=_svg_19_aprons_cover,
         parts=["3× 1×6 (8')"],
         hw=["#8×1-3/4\" ×36"],
         tools=["Circular Saw", "Speed Square", "Drill (#2 Red + 1/8\")", "4 Clamps"]),
    dict(kind="cut", code="5.1", sec="Aprons", title="CUT: 3× 1×6 Boards (90°, No Rips)",
         svg=_svg_cut_p5_aprons,
         line="#1 → 80\" [H1] · #2 → 78-1/2\" [H2] · #3 → two 28-1/4\" [I]."),
    dict(kind="step", code="5.2", sec="Aprons", title="Rear [H2] Flush & Sides [I] +1\" Lip",
         svg=_svg_20_h2_and_i,
         line="H2 flush (0\" lip). Sides [I]: 2-1/4\" from front → Leg A1, 1-1/2\" from rear → [B3]!"),
    dict(kind="step", code="5.3", sec="Aprons", title="Front [H1] 80\" Overlaps Sides",
         svg=_svg_21_h1_front,
         line="Dab glue on [I] front ends + clamp on leg sleeves (+1\" lip). 12× #8 × 1-3/4\"."),

    # 06 BACKRESTS (Pages 25–28)
    dict(kind="cover", code="06", sec="Back", title="2× Drop-In 10° Backrests",
         svg=_svg_22_backrest_cover,
         parts=["2×4 #8 (96\")", "15\"×96\" Ply Strip"],
         hw=["#8×1-3/4\" ×12", "Wood Glue"],
         tools=["Circular Saw", "Speed Square", "Drill (#2 Red + 1/8\")", "Scrap 2×4"]),
    dict(kind="cut", code="6.1", sec="Back", title="CUT: 4× [K], 4× [N] Plugs & 2× [L]",
         svg=_svg_cut_p6_back,
         line="Cut 4× 22\" [K] + 4× 1-9/16\" [N] from 2×4 #8 (sand [N] faces 10s!). Cut 2× [L]."),
    dict(kind="cut", code="6.2", sec="Back", title="CUT: Exact 10° Notch Template on [K] ×4",
         svg=_svg_23_cut_k,
         line="Mark 18-1/2\" FRONT & 17-7/8\" BACK. Square 90° off line: 1-7/16\" peg × 3-3/8\" deep, cut off BACK corner!"),
    dict(kind="step", code="6.3", sec="Back", title="Mount [L1] & [L2] Using 2×4 Spacer",
         svg=_svg_24_mount_l,
         line="Clamp [L] on spacer, trace [K] on back, drill 1/8\" centered, screw 3× #8 from front (1/4\" gap)."),

    # 07 FINISH (Pages 29–31)
    dict(kind="cover", code="07", sec="Finish", title="Fill, Sand, Poly & Wax",
         svg=_svg_25_finish_cover,
         parts=["[N] Plugs ×4", "78×24×4 Cushion", "Pillows ×2", "Baskets ×4"],
         hw=["Wood Filler", "80/120/180 Discs", "Water-Based Poly", "Household Candle"],
         tools=["5\" Sander", "Brush", "Painter's Tape"]),
    dict(kind="step", code="7.1", sec="Finish", title="Fill Heads, Sand & Soften Lip",
         svg=_svg_26_fill_sand,
         line="Wait 30 min after filling. Sand 80 → 120 → 180; round top lip 1/8\"."),
    dict(kind="step", code="7.2", sec="Finish", title="3× Poly, Candle-Wax Pegs & Plugs",
         svg=_svg_27_poly_wax_plugs,
         line="Tape off bottom 3-3/8\" pegs first! Sand [N] 10s & wax pegs + plugs after poly dries."),
]


# ==============================================================================
# CSS / HTML / JS EXPORTS
# ==============================================================================

def get_v2_ikea_css() -> str:
    return """
    /* IKEA-Style Tablet Step Booklet */
    body[data-page="ikea"] .gs-hero { display: none !important; }
    body[data-page="ikea"] main.container { padding-top: 1rem; padding-bottom: 5.5rem; max-width: 960px; }
    body.ikea-fullscreen .gs-header,
    body.ikea-fullscreen .gs-view-bar,
    body.ikea-fullscreen #sec-8,
    body.ikea-fullscreen .gs-footer { display: none !important; }
    body.ikea-fullscreen main.container { padding-top: 0.5rem; max-width: 100%; padding-inline: 0.65rem; }
    body.ikea-fullscreen #sec-ikea-v2 { margin-top: 0; border-radius: 8px; padding: 0.75rem; }

    .ikea-booklet {
      display: flex;
      flex-direction: column;
      gap: 0.75rem;
    }
    .ikea-topbar {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 0.5rem;
      flex-wrap: wrap;
    }
    .ikea-chapters {
      display: flex;
      gap: 0.35rem;
      overflow-x: auto;
      padding: 0.15rem 0;
      scrollbar-width: none;
      flex: 1 1 auto;
      min-inline-size: 0;
    }
    .ikea-chapters::-webkit-scrollbar { display: none; }
    .ikea-ch-btn {
      flex: 0 0 auto;
      min-block-size: 38px;
      padding: 0.35rem 0.65rem;
      border: 1.5px solid var(--border);
      border-radius: 999px;
      background: var(--card);
      color: var(--foreground);
      font-family: 'JetBrains Mono', monospace;
      font-size: 0.72rem;
      font-weight: 700;
      cursor: pointer;
      touch-action: manipulation;
      transition: scale 140ms ease-out, background 140ms ease-out;
    }
    .ikea-ch-btn[aria-current="true"] {
      background: var(--primary);
      color: #ffffff;
      border-color: var(--foreground);
      outline: 2px solid var(--sage);
      outline-offset: 1px;
      font-weight: 800;
    }
    .ikea-ch-btn:active { scale: 0.96; }
    .ikea-fs-btn {
      flex: 0 0 auto;
      min-block-size: 38px;
      padding: 0.35rem 0.75rem;
      border-radius: 8px;
      border: 1.5px solid var(--border);
      background: var(--muted);
      color: var(--foreground);
      font-size: 0.75rem;
      font-weight: 700;
      cursor: pointer;
      touch-action: manipulation;
    }
    .ikea-top-controls {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 0.5rem;
    }
    .ikea-nav-btn {
      min-block-size: 46px;
      min-inline-size: 108px;
      padding: 0.5rem 0.95rem;
      border-radius: 8px;
      border: 2px solid var(--foreground);
      background: var(--card);
      color: var(--foreground);
      font-size: 0.9rem;
      font-weight: 800;
      cursor: pointer;
      touch-action: manipulation;
      transition: scale 130ms ease-out, background 130ms ease-out;
    }
    .ikea-nav-btn.primary {
      background: var(--primary);
      color: #ffffff;
      border-color: var(--primary);
    }
    .ikea-nav-btn:disabled {
      opacity: 0.38;
      cursor: not-allowed;
    }
    .ikea-nav-btn:active:not(:disabled) { scale: 0.97; }
    .ikea-page-counter {
      font-family: 'JetBrains Mono', monospace;
      font-size: 0.85rem;
      font-weight: 800;
      color: var(--foreground);
      text-align: center;
    }
    .ikea-track {
      display: flex;
      gap: 1rem;
      overflow-x: auto;
      scroll-snap-type: x mandatory;
      overscroll-behavior-x: contain;
      touch-action: manipulation;
      scrollbar-width: none;
      padding: 2px 0 4px;
    }
    .ikea-track::-webkit-scrollbar { display: none; }
    @media (prefers-reduced-motion: no-preference) {
      .ikea-track { scroll-behavior: smooth; }
    }
    .ikea-slide {
      flex: 0 0 100%;
      min-inline-size: 0;
      scroll-snap-align: center;
      background: #ffffff;
      color: #0f172a;
      border: 2.5px solid #0f172a;
      border-radius: 12px;
      padding: 0.9rem 1rem 1rem;
      display: flex;
      flex-direction: column;
      gap: 0.65rem;
      box-sizing: border-box;
    }
    .ikea-slide.is-cover {
      background: #f8fafc;
      border-width: 3px;
    }
    .ikea-slide.is-cut {
      background: #fffbeb;
      border-color: #92400e;
    }
    .ikea-slide.is-cut .ikea-num {
      background: #d97706;
    }
    .ikea-slide.is-cut .ikea-slide-kicker {
      color: #92400e;
    }
    .ikea-slide-head {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 0.65rem;
    }
    .ikea-head-left {
      display: flex;
      align-items: center;
      gap: 0.65rem;
      min-inline-size: 0;
    }
    .ikea-num {
      flex: 0 0 auto;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      min-inline-size: 54px;
      height: 44px;
      padding: 0 0.55rem;
      background: #0f172a;
      color: #ffffff;
      border-radius: 8px;
      font-family: 'JetBrains Mono', monospace;
      font-size: 1.25rem;
      font-weight: 900;
    }
    .ikea-slide.is-cover .ikea-num {
      background: #15803d;
      font-size: 1.05rem;
    }
    .ikea-slide-title {
      margin: 0;
      font-size: clamp(1.05rem, 2.5vw, 1.45rem);
      font-weight: 900;
      color: #0f172a;
      line-height: 1.15;
      text-wrap: balance;
    }
    .ikea-slide-kicker {
      display: block;
      font-family: 'JetBrains Mono', monospace;
      font-size: 0.68rem;
      font-weight: 800;
      text-transform: uppercase;
      letter-spacing: 0.08em;
      color: #475569;
    }
    .ikea-zoom-btn {
      flex: 0 0 auto;
      min-block-size: 38px;
      padding: 0.3rem 0.6rem;
      border: 1.5px solid #cbd5e1;
      border-radius: 6px;
      background: #f8fafc;
      color: #0f172a;
      font-size: 0.72rem;
      font-weight: 800;
      cursor: pointer;
      touch-action: manipulation;
    }
    .ikea-svg-frame {
      background: #ffffff;
      border: 1.5px solid #e2e8f0;
      border-radius: 8px;
      overflow: hidden;
    }
    .ikea-svg {
      display: block;
      width: 100%;
      height: auto;
      max-height: min(56svh, 460px);
    }
    .ikea-caption {
      margin: 0;
      font-size: clamp(0.92rem, 1.9vw, 1.05rem);
      font-weight: 800;
      color: #0f172a;
      background: #fef9c3;
      border: 1.5px solid #facc15;
      border-radius: 8px;
      padding: 0.55rem 0.85rem;
      line-height: 1.3;
    }
    .ikea-cover-grid {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(175px, 1fr));
      gap: 0.55rem;
    }
    .ikea-pill-box {
      background: #ffffff;
      border: 1.5px solid #cbd5e1;
      border-radius: 8px;
      padding: 0.5rem 0.65rem;
    }
    .ikea-pill-box h4 {
      margin: 0 0 0.35rem;
      font-family: 'JetBrains Mono', monospace;
      font-size: 0.68rem;
      font-weight: 900;
      text-transform: uppercase;
      letter-spacing: 0.08em;
      color: #475569;
    }
    .ikea-chips {
      display: flex;
      flex-wrap: wrap;
      gap: 0.3rem;
    }
    .ikea-chip {
      display: inline-block;
      padding: 0.2rem 0.5rem;
      border-radius: 5px;
      border: 1.5px solid #0f172a;
      background: #f8fafc;
      color: #0f172a;
      font-family: 'JetBrains Mono', monospace;
      font-size: 0.72rem;
      font-weight: 800;
    }
    .ikea-chip.hw { background: #fef08a; }
    .ikea-chip.tool { background: #dbeafe; }
    .ikea-slide-foot {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 0.5rem;
      margin-top: 0.1rem;
    }
    .ikea-done-label {
      display: inline-flex;
      align-items: center;
      gap: 0.45rem;
      min-block-size: 40px;
      padding: 0.25rem 0.75rem;
      border-radius: 8px;
      border: 1.5px solid #0f172a;
      background: #f8fafc;
      color: #0f172a;
      font-size: 0.85rem;
      font-weight: 800;
      cursor: pointer;
    }
    .ikea-done-label:has(input:checked) {
      background: #dcfce7;
      border-color: #15803d;
      color: #166534;
    }
    .ikea-done-label input { width: 18px; height: 18px; accent-color: #15803d; }
    .ikea-dots {
      display: flex;
      flex-wrap: wrap;
      justify-content: center;
      gap: 0.25rem;
      padding: 0.25rem 0;
    }
    .ikea-dot {
      min-inline-size: 24px;
      min-block-size: 24px;
      padding: 0;
      border: none;
      background: transparent;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      cursor: pointer;
      touch-action: manipulation;
    }
    .ikea-dot::before {
      content: "";
      width: 9px;
      height: 9px;
      border-radius: 999px;
      background: #cbd5e1;
      border: 1.5px solid #475569;
      transition: width 140ms ease-out, background 140ms ease-out;
    }
    .ikea-dot.is-done::before {
      background: #16a34a;
      border-color: #14532d;
    }
    .ikea-dot[aria-current="true"]::before {
      width: 22px;
      height: 11px;
      background: #0f172a;
      border-color: #0f172a;
      outline: 2px solid var(--sage);
      outline-offset: 2px;
    }
    .visually-hidden {
      position: absolute !important;
      width: 1px; height: 1px;
      overflow: hidden;
      clip-path: inset(50%);
      white-space: nowrap;
    }
    .ikea-nav-btn:focus-visible,
    .ikea-ch-btn:focus-visible,
    .ikea-dot:focus-visible,
    .ikea-fs-btn:focus-visible,
    .ikea-zoom-btn:focus-visible,
    .ikea-track:focus-visible {
      outline: 3px solid var(--sage);
      outline-offset: 2px;
    }
    @media print {
      body[data-page="ikea"] .ikea-topbar,
      body[data-page="ikea"] .ikea-top-controls,
      body[data-page="ikea"] .ikea-dots,
      body[data-page="ikea"] .ikea-zoom-btn { display: none !important; }
      body[data-page="ikea"] .ikea-track { display: block !important; overflow: visible !important; }
      body[data-page="ikea"] .ikea-slide { page-break-after: always; margin-bottom: 1rem; }
    }
    """


def get_v2_ikea_section_html() -> str:
    total = len(_IKEA_SLIDES)
    ch_html = []
    for i, (label, idx) in enumerate(_IKEA_CHAPTERS):
        cur = ' aria-current="true"' if i == 0 else ""
        ch_html.append(
            f'<button type="button" class="ikea-ch-btn" data-ikea-jump="{idx}"{cur} '
            f'onclick="ikeaGoTo({idx})">{label}</button>'
        )

    slides_html = []
    for idx, sl in enumerate(_IKEA_SLIDES):
        pos = idx + 1
        is_cover = sl["kind"] == "cover"
        is_cut = sl["kind"] == "cut"
        cls = "ikea-slide is-cover" if is_cover else ("ikea-slide is-cut" if is_cut else "ikea-slide")
        kicker = (
            f'Section {sl["code"]} · {sl["sec"]} — What you are building'
            if is_cover
            else (f'{sl["sec"]} · Cut Step {sl["code"]}' if is_cut else f'{sl["sec"]} · Step {sl["code"]}')
        )
        num_txt = f'🪚 {sl["code"]}' if is_cut else sl["code"]
        svg_html = sl["svg"]()

        if is_cover:
            parts = "".join(f'<span class="ikea-chip">{p}</span>' for p in sl["parts"])
            hw = "".join(f'<span class="ikea-chip hw">{h}</span>' for h in sl["hw"])
            tools = "".join(f'<span class="ikea-chip tool">{t}</span>' for t in sl["tools"])
            extra = (
                '<div class="ikea-cover-grid">'
                f'<div class="ikea-pill-box"><h4>Pieces</h4><div class="ikea-chips">{parts}</div></div>'
                f'<div class="ikea-pill-box"><h4>Hardware</h4><div class="ikea-chips">{hw}</div></div>'
                f'<div class="ikea-pill-box"><h4>Tools</h4><div class="ikea-chips">{tools}</div></div>'
                '</div>'
            )
        else:
            extra = f'<p class="ikea-caption">{sl["line"]}</p>'

        slides_html.append(
            f'<article class="{cls}" role="group" aria-roledescription="slide" '
            f'aria-label="{pos} of {total}" data-ikea-idx="{idx}" '
            f'data-marker-name="Go to page {pos}: {sl["title"]}">'
            f'<div class="ikea-slide-head">'
            f'<div class="ikea-head-left">'
            f'<span class="ikea-num">{num_txt}</span>'
            f'<div><span class="ikea-slide-kicker">{kicker}</span>'
            f'<h3 class="ikea-slide-title">{sl["title"]}</h3></div>'
            f'</div>'
            f'<button type="button" class="ikea-zoom-btn no-print" '
            f'onclick="ikeaZoomSlide({idx})" aria-label="Zoom diagram for page {pos}">🔍 Zoom</button>'
            f'</div>'
            f'<div class="ikea-svg-frame">{svg_html}</div>'
            f'{extra}'
            f'<div class="ikea-slide-foot">'
            f'<label class="ikea-done-label">'
            f'<input type="checkbox" data-ikea-done="{idx}" onchange="ikeaToggleDone({idx}, this.checked)"/>'
            f'<span>Done</span></label>'
            f'<span class="mono" style="font-size:0.75rem; font-weight:800; color:#475569;">'
            f'Swipe or tap Next → &nbsp; ({pos}/{total})</span>'
            f'</div>'
            f'</article>'
        )

    return f'''
    <div class="edition-v2">
    <section class="card" id="sec-ikea-v2" data-view="ikea">
      <div class="ikea-booklet" aria-roledescription="carousel" aria-label="IKEA-style bench cut and assembly manual">
        <div class="ikea-topbar no-print">
          <div class="ikea-chapters" role="group" aria-label="Jump to build section">
            {"".join(ch_html)}
          </div>
          <button type="button" class="ikea-fs-btn" id="btn-ikea-fs" onclick="toggleIkeaFullscreen()">
            ⛶ Fullscreen
          </button>
        </div>

        <div class="ikea-top-controls no-print">
          <button type="button" class="ikea-nav-btn" id="ikea-btn-prev" onclick="ikeaStep(-1)" disabled>◀ Prev</button>
          <div class="ikea-page-counter" id="ikea-page-counter">Page 1 / {total}</div>
          <button type="button" class="ikea-nav-btn primary" id="ikea-btn-next" onclick="ikeaStep(1)">Next ▶</button>
        </div>

        <div class="ikea-track" id="ikea-track" tabindex="0" role="group" aria-label="Instruction pages">
          {"".join(slides_html)}
        </div>

        <p class="visually-hidden" id="ikea-status" role="status" aria-live="polite"></p>
        <nav class="ikea-dots no-print" id="ikea-dots" aria-label="Choose an instruction page"></nav>
      </div>
    </section>
    </div>
    <div class="edition-v1">
    <section class="card" id="sec-ikea-v1" data-view="ikea">
      <h3>IKEA-Style Booklet Available for V2 Simplified</h3>
      <p>The 30-page swipeable cut-as-you-build shop booklet matches the V2 build (4-sided leg sleeves, zero chiseling, zero miters).</p>
      <button type="button" class="gs-cta-btn" onclick="setDesignEdition('v2')">Switch to V2 IKEA Guide →</button>
    </section>
    </div>'''


def get_v2_ikea_js() -> str:
    total = len(_IKEA_SLIDES)
    starts = [idx for _, idx in _IKEA_CHAPTERS]
    return (
        f"\n    const IKEA_TOTAL = {total};\n"
        f"    const IKEA_CHAPTER_STARTS = {starts};\n"
        + r'''
    // IKEA-Style Swipeable Tablet Carousel (Modern Web Guidance scroll-snap pattern)
    let ikeaSettledIdx = 0;
    let ikeaPendingTarget = null;
    let ikeaRafId = null;
    let ikeaSettleTimer = null;

    function ikeaGetTrack() { return document.getElementById('ikea-track'); }
    function ikeaGetSlides() {
      const t = ikeaGetTrack();
      return t ? Array.from(t.querySelectorAll('.ikea-slide')) : [];
    }

    function ikeaNearestIndex() {
      const track = ikeaGetTrack();
      const slides = ikeaGetSlides();
      if (!track || !slides.length) return 0;
      const center = track.scrollLeft + track.clientWidth / 2;
      let best = 0, bestDist = Infinity;
      for (let i = 0; i < slides.length; i++) {
        const sCenter = slides[i].offsetLeft + slides[i].offsetWidth / 2;
        const d = Math.abs(sCenter - center);
        if (d < bestDist) { bestDist = d; best = i; }
      }
      return best;
    }

    function ikeaChapterFor(idx) {
      let ch = 0;
      for (let i = 0; i < IKEA_CHAPTER_STARTS.length; i++) {
        if (idx >= IKEA_CHAPTER_STARTS[i]) ch = IKEA_CHAPTER_STARTS[i];
      }
      return ch;
    }

    function ikeaSyncMarkers(idx) {
      const dots = document.querySelectorAll('#ikea-dots .ikea-dot');
      dots.forEach((d, i) => {
        if (i === idx) d.setAttribute('aria-current', 'true');
        else d.removeAttribute('aria-current');
      });
      const chStart = ikeaChapterFor(idx);
      document.querySelectorAll('.ikea-ch-btn').forEach(b => {
        const start = parseInt(b.getAttribute('data-ikea-jump'), 10);
        if (start === chStart) b.setAttribute('aria-current', 'true');
        else b.removeAttribute('aria-current');
      });
      const counter = document.getElementById('ikea-page-counter');
      if (counter) counter.textContent = `Page ${idx + 1} / ${IKEA_TOTAL}`;
    }

    function ikeaOnSettled(announce) {
      const track = ikeaGetTrack();
      if (!track) return;
      const idx = ikeaNearestIndex();
      ikeaPendingTarget = null;
      const prevBtn = document.getElementById('ikea-btn-prev');
      const nextBtn = document.getElementById('ikea-btn-next');
      const activeEl = document.activeElement;
      if (prevBtn) prevBtn.disabled = (idx <= 0);
      if (nextBtn) nextBtn.disabled = (idx >= IKEA_TOTAL - 1);
      // WCAG focus redirect if focused button just became disabled
      if (prevBtn && prevBtn.disabled && activeEl === prevBtn && nextBtn) nextBtn.focus();
      if (nextBtn && nextBtn.disabled && activeEl === nextBtn && prevBtn) prevBtn.focus();
      ikeaSyncMarkers(idx);
      if (announce && idx !== ikeaSettledIdx) {
        const st = document.getElementById('ikea-status');
        if (st) st.textContent = `Slide ${idx + 1} of ${IKEA_TOTAL}`;
      }
      ikeaSettledIdx = idx;
      try { localStorage.setItem('gs_ikea_slide', String(idx)); } catch (e) {}
    }

    function ikeaGoTo(idx, instant = false) {
      const track = ikeaGetTrack();
      const slides = ikeaGetSlides();
      if (!track || !slides.length) return;
      const clamped = Math.max(0, Math.min(slides.length - 1, idx));
      const slide = slides[clamped];
      const targetLeft = Math.max(0, slide.offsetLeft - (track.clientWidth - slide.offsetWidth) / 2);
      const reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
      ikeaPendingTarget = clamped;
      ikeaSyncMarkers(clamped);
      track.scrollTo({ left: targetLeft, behavior: (instant || reduced) ? 'auto' : 'smooth' });
      if (instant || reduced || Math.abs(track.scrollLeft - targetLeft) < 2) {
        ikeaOnSettled(false);
      }
    }

    function ikeaStep(delta) {
      const base = ikeaPendingTarget !== null ? ikeaPendingTarget : ikeaNearestIndex();
      ikeaGoTo(base + delta);
    }

    function ikeaToggleDone(idx, checked) {
      try { localStorage.setItem('gs_ikea_done_' + idx, checked ? '1' : '0'); } catch (e) {}
      const dot = document.querySelector(`#ikea-dots .ikea-dot[data-dot-idx="${idx}"]`);
      if (dot) dot.classList.toggle('is-done', checked);
    }

    function ikeaZoomSlide(idx) {
      const slides = ikeaGetSlides();
      const svg = slides[idx] && slides[idx].querySelector('svg');
      if (svg && typeof openSvgZoom === 'function') openSvgZoom(svg);
    }

    function toggleIkeaFullscreen() {
      const on = document.body.classList.toggle('ikea-fullscreen');
      const btn = document.getElementById('btn-ikea-fs');
      if (btn) btn.textContent = on ? '✕ Exit' : '⛶ Fullscreen';
      setTimeout(() => ikeaGoTo(ikeaNearestIndex(), true), 60);
    }

    function syncIkeaOnShow() {
      const track = ikeaGetTrack();
      if (!track || !track.clientWidth) return;
      let saved = 0;
      try {
        const s = parseInt(localStorage.getItem('gs_ikea_slide') || '0', 10);
        if (!Number.isNaN(s) && s >= 0 && s < IKEA_TOTAL) saved = s;
      } catch (e) {}
      setTimeout(() => ikeaGoTo(saved, true), 40);
    }

    function initIkeaBooklet() {
      const track = ikeaGetTrack();
      const dotsNav = document.getElementById('ikea-dots');
      const slides = ikeaGetSlides();
      if (!track || !dotsNav || !slides.length) return;

      // Build accessible marker dots
      dotsNav.innerHTML = '';
      slides.forEach((sl, i) => {
        const b = document.createElement('button');
        b.type = 'button';
        b.className = 'ikea-dot';
        b.setAttribute('data-dot-idx', String(i));
        b.setAttribute('aria-label', sl.getAttribute('data-marker-name') || `Go to page ${i + 1}`);
        b.addEventListener('click', () => ikeaGoTo(i));
        dotsNav.appendChild(b);
      });

      // Restore Done states
      for (let i = 0; i < slides.length; i++) {
        let done = false;
        try { done = localStorage.getItem('gs_ikea_done_' + i) === '1'; } catch (e) {}
        const cb = slides[i].querySelector(`input[data-ikea-done="${i}"]`);
        if (cb) cb.checked = done;
        const dot = dotsNav.querySelector(`[data-dot-idx="${i}"]`);
        if (dot && done) dot.classList.add('is-done');
      }

      // Live rAF-throttled scroll listener (skip while click scroll pending)
      track.addEventListener('scroll', () => {
        if (ikeaPendingTarget !== null) return;
        if (ikeaRafId) return;
        ikeaRafId = requestAnimationFrame(() => {
          ikeaRafId = null;
          ikeaSyncMarkers(ikeaNearestIndex());
        });
      }, { passive: true });

      // Single settle handler: scrollend if supported, else debounced scroll
      if ('onscrollend' in window) {
        track.addEventListener('scrollend', () => ikeaOnSettled(true), { passive: true });
      } else {
        track.addEventListener('scroll', () => {
          clearTimeout(ikeaSettleTimer);
          ikeaSettleTimer = setTimeout(() => ikeaOnSettled(true), 120);
        }, { passive: true });
      }

      // Keyboard Left / Right when viewing IKEA page
      window.addEventListener('keydown', (ev) => {
        if (document.body.getAttribute('data-page') !== 'ikea') return;
        const tag = (ev.target && ev.target.tagName) || '';
        if (['INPUT', 'TEXTAREA', 'SELECT', 'BUTTON', 'A'].includes(tag)) return;
        if (ev.key === 'ArrowRight') { ev.preventDefault(); ikeaStep(1); }
        else if (ev.key === 'ArrowLeft') { ev.preventDefault(); ikeaStep(-1); }
      });

      syncIkeaOnShow();
    }
'''
    )

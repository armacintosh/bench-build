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
        '<text x="380" y="34" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="16" font-weight="900" fill="#0f172a">×5 LEGS  •  4× #10 × 2-1/2&quot; + GLUE EACH</text>'
        # Main diagram (A1 + A2 flush at bottom)
        '<rect x="130" y="72" width="118" height="252" fill="#93c5fd" stroke="#0f172a" stroke-width="3"/>'
        '<rect x="248" y="128" width="118" height="196" fill="#dbeafe" stroke="#0f172a" stroke-width="3"/>'
        '<line x1="90" y1="324" x2="400" y2="324" stroke="#0f172a" stroke-width="3.6"/>'
        '<text x="189" y="108" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="16" font-weight="900" fill="#0f172a">A1</text>'
        '<text x="307" y="160" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="16" font-weight="900" fill="#0f172a">A2</text>'
        # 2x2 screw grid on A1
        '<circle cx="156" cy="176" r="7" fill="#b91c1c"/>'
        '<circle cx="222" cy="176" r="7" fill="#b91c1c"/>'
        '<circle cx="156" cy="276" r="7" fill="#b91c1c"/>'
        '<circle cx="222" cy="276" r="7" fill="#b91c1c"/>'
        '<line x1="156" y1="176" x2="340" y2="176" stroke="#b91c1c" stroke-width="2.4" stroke-dasharray="5,4"/>'
        '<line x1="156" y1="276" x2="340" y2="276" stroke="#b91c1c" stroke-width="2.4" stroke-dasharray="5,4"/>'
        + _dim("s06", 104, 176, 104, 324, "10&quot;", 94, 250, "#b91c1c", 14, "end")
        + _dim("s06", 392, 276, 392, 324, "3&quot;", 404, 305, "#b91c1c", 14, "start")
        + _dim("s06", 392, 72, 392, 128, "3-1/2&quot;", 404, 104, "#15803d", 14, "start")
        + _dim("s06", 130, 56, 156, 56, "3/4&quot;", 143, 49, "#0f172a", 12)
        + _screw_icon(500, 120, 0, "#10 × 2-1/2&quot;  (×4 / leg)", "#b91c1c")
        # OK vs NO boxes
        + '<rect x="466" y="180" width="128" height="162" rx="8" fill="#f0fdf4" stroke="#15803d" stroke-width="2.4"/>'
        + '<rect x="498" y="206" width="28" height="72" fill="#93c5fd" stroke="#0f172a" stroke-width="2"/>'
        + '<rect x="526" y="226" width="28" height="52" fill="#dbeafe" stroke="#0f172a" stroke-width="2"/>'
        + '<line x1="484" y1="278" x2="572" y2="278" stroke="#0f172a" stroke-width="3"/>'
        + _check_badge(530, 308, True, "FLUSH")
        + '<rect x="610" y="180" width="128" height="162" rx="8" fill="#fef2f2" stroke="#b91c1c" stroke-width="2.4"/>'
        + '<rect x="642" y="206" width="28" height="72" fill="#93c5fd" stroke="#0f172a" stroke-width="2"/>'
        + '<rect x="670" y="216" width="28" height="52" fill="#dbeafe" stroke="#0f172a" stroke-width="2"/>'
        + '<line x1="628" y1="278" x2="716" y2="278" stroke="#0f172a" stroke-width="3"/>'
        + _check_badge(674, 308, False, "NO")
        + '<text x="248" y="362" text-anchor="middle" font-family="Inter, sans-serif" font-size="14" font-weight="800" fill="#0f172a">Drive from A1 → A2  (2-1/2&quot; stops 1/2&quot; short)</text>'
    )
    return _svg("s06", "Laminating A1 and A2 flush at bottom with 4 screws", body)


def _svg_07_sleeve_stage1() -> str:
    body = (
        '<text x="380" y="34" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="16" font-weight="900" fill="#6b21a8">STAGE 1: FRONT &amp; BACK FIRST  •  GLUE ONLY (0 SCREWS!)</text>'
        # Top-down view
        '<text x="230" y="68" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="13.5" font-weight="800" fill="#475569">TOP-DOWN VIEW</text>'
        '<rect x="140" y="138" width="180" height="58" fill="#dbeafe" stroke="#0f172a" stroke-width="2.8"/>'
        '<rect x="140" y="196" width="180" height="58" fill="#93c5fd" stroke="#0f172a" stroke-width="2.8"/>'
        '<text x="230" y="172" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="16" font-weight="900" fill="#0f172a">A2 (1-1/2&quot;)</text>'
        '<text x="230" y="230" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="16" font-weight="900" fill="#0f172a">A1 (1-1/2&quot;)</text>'
        # Exploded Front & Back sleeves sliding on
        '<rect x="140" y="92" width="180" height="22" fill="#c084fc" stroke="#0f172a" stroke-width="2.6"/>'
        '<text x="230" y="108" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="12.5" font-weight="900" fill="#ffffff">#1 FRONT [P]</text>'
        '<line x1="230" y1="116" x2="230" y2="134" stroke="#15803d" stroke-width="3" marker-end="url(#s07garr)"/>'
        '<rect x="140" y="278" width="180" height="22" fill="#c084fc" stroke="#0f172a" stroke-width="2.6"/>'
        '<text x="230" y="294" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="12.5" font-weight="900" fill="#ffffff">#2 BACK [P]</text>'
        '<line x1="230" y1="276" x2="230" y2="258" stroke="#15803d" stroke-width="3" marker-end="url(#s07garr)"/>'
        + _dim("s07", 344, 138, 344, 254, "3&quot;", 358, 200, "#0f172a", 15, "start")
        + _dim("s07", 140, 326, 320, 326, "3-1/2&quot; WIDE", 230, 348, "#0f172a", 14)
        # Side gap callout box
        + '<rect x="434" y="84" width="290" height="260" rx="10" fill="#f8fafc" stroke="#0f172a" stroke-width="2.4"/>'
        + '<text x="579" y="110" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="14" font-weight="900" fill="#0f172a">SIDE VIEW: BOTTOM-FLUSH</text>'
        + '<rect x="514" y="144" width="38" height="162" fill="#93c5fd" stroke="#0f172a" stroke-width="2.2"/>'
        + '<rect x="552" y="178" width="38" height="128" fill="#dbeafe" stroke="#0f172a" stroke-width="2.2"/>'
        + '<rect x="590" y="186" width="12" height="120" fill="#c084fc" stroke="#0f172a" stroke-width="2.2"/>'
        + '<rect x="502" y="186" width="12" height="120" fill="#c084fc" stroke="#0f172a" stroke-width="2.2"/>'
        + '<line x1="478" y1="306" x2="626" y2="306" stroke="#0f172a" stroke-width="3.2"/>'
        + '<line x1="602" y1="178" x2="628" y2="178" stroke="#b91c1c" stroke-width="2"/>'
        + '<line x1="602" y1="186" x2="628" y2="186" stroke="#b91c1c" stroke-width="2"/>'
        + '<text x="634" y="186" font-family="JetBrains Mono, monospace" font-size="13" font-weight="900" fill="#b91c1c">1/4&quot; GAP!</text>'
        + '<text x="579" y="330" text-anchor="middle" font-family="Inter, sans-serif" font-size="12.5" font-weight="800" fill="#15803d">0.25 + 3.00 + 0.25 = 3-1/2&quot; exact!</text>'
    )
    return _svg("s07", "Glue front and back sleeves first flush with leg bottom", body)


def _svg_08_sleeve_stage2() -> str:
    body = (
        '<text x="380" y="34" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="16" font-weight="900" fill="#6b21a8">STAGE 2: LEFT &amp; RIGHT OVER SEAMS  •  TAPE + CLAMP</text>'
        # Top-down completed box sleeve
        '<rect x="200" y="126" width="180" height="58" fill="#dbeafe" stroke="#0f172a" stroke-width="2.2"/>'
        '<rect x="200" y="184" width="180" height="58" fill="#93c5fd" stroke="#0f172a" stroke-width="2.2"/>'
        '<rect x="200" y="106" width="180" height="20" fill="#e9d5ff" stroke="#0f172a" stroke-width="2.4"/>'
        '<rect x="200" y="242" width="180" height="20" fill="#e9d5ff" stroke="#0f172a" stroke-width="2.4"/>'
        # Exploded Left & Right sleeves
        '<rect x="132" y="106" width="22" height="156" fill="#a855f7" stroke="#0f172a" stroke-width="2.6"/>'
        '<text x="143" y="184" text-anchor="middle" transform="rotate(-90 143 184)" font-family="JetBrains Mono, monospace" font-size="12" font-weight="900" fill="#ffffff">#3 LEFT [P]</text>'
        '<line x1="158" y1="184" x2="194" y2="184" stroke="#15803d" stroke-width="3.2" marker-end="url(#s08garr)"/>'
        '<rect x="426" y="106" width="22" height="156" fill="#a855f7" stroke="#0f172a" stroke-width="2.6"/>'
        '<text x="437" y="184" text-anchor="middle" transform="rotate(90 437 184)" font-family="JetBrains Mono, monospace" font-size="12" font-weight="900" fill="#ffffff">#4 RIGHT [P]</text>'
        '<line x1="422" y1="184" x2="386" y2="184" stroke="#15803d" stroke-width="3.2" marker-end="url(#s08garr)"/>'
        # Blue painter's tape wrap indicators
        '<rect x="194" y="96" width="192" height="8" rx="2" fill="#0284c7"/>'
        '<rect x="194" y="264" width="192" height="8" rx="2" fill="#0284c7"/>'
        + _dim("s08", 200, 304, 380, 304, "4&quot; FINISHED", 290, 326, "#6b21a8", 15)
        + _dim("s08", 472, 106, 472, 262, "3-1/2&quot;", 486, 189, "#6b21a8", 15, "start")
        # Checklist card on right
        + '<rect x="556" y="88" width="182" height="238" rx="10" fill="#f0f9ff" stroke="#0284c7" stroke-width="2.6"/>'
        + '<text x="647" y="118" text-anchor="middle" font-family="Inter, sans-serif" font-size="14" font-weight="900" fill="#0c4a6e">CLAMP RECIPE</text>'
        + '<text x="572" y="152" font-family="Inter, sans-serif" font-size="13.5" font-weight="800" fill="#0f172a">1. Glue seam + edges</text>'
        + '<text x="572" y="186" font-family="Inter, sans-serif" font-size="13.5" font-weight="800" fill="#0284c7">2. 3 tape bands</text>'
        + '<text x="572" y="220" font-family="Inter, sans-serif" font-size="13.5" font-weight="800" fill="#0f172a">3. 2 L–R + 2 F–B</text>'
        + '<text x="572" y="240" font-family="Inter, sans-serif" font-size="12.5" font-weight="700" fill="#475569">   clamps (30–45m)</text>'
        + '<text x="572" y="276" font-family="Inter, sans-serif" font-size="13.5" font-weight="800" fill="#15803d">4. Wipe wet glue!</text>'
        + '<text x="290" y="366" text-anchor="middle" font-family="Inter, sans-serif" font-size="13.5" font-weight="800" fill="#0f172a">Repeat for all 5 legs  •  Zero screws on sleeves!</text>'
    )
    return _svg("s08", "Glue left and right sleeves over seams with tape and clamps", body)


def _svg_09_bevel_pads_rollers() -> str:
    body = (
        # Left box: 2 Front legs -> 2" pads
        '<rect x="28" y="54" width="332" height="316" rx="10" fill="#f8fafc" stroke="#0f172a" stroke-width="2.4"/>'
        + _tag(194, 80, "2 FRONT LEGS", "#dbeafe")
        + '<rect x="130" y="114" width="128" height="176" fill="#e9d5ff" stroke="#0f172a" stroke-width="2.8"/>'
        + '<rect x="148" y="114" width="92" height="176" fill="none" stroke="#64748b" stroke-width="2" stroke-dasharray="5,4"/>'
        + '<rect x="158" y="304" width="72" height="16" fill="#0f172a" rx="2"/>'
        + '<line x1="194" y1="302" x2="194" y2="288" stroke="#15803d" stroke-width="3" marker-end="url(#s09garr)"/>'
        + '<text x="194" y="346" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="14" font-weight="900" fill="#0f172a">2× PADS → 2×4 CORE</text>'
        + '<text x="194" y="363" text-anchor="middle" font-family="Inter, sans-serif" font-size="12" font-weight="700" fill="#15803d">Sleeves float 5/16&quot; off floor</text>'
        # Right box: 3 Rear legs -> 20° bevel + side-mount roller
        + '<rect x="394" y="54" width="338" height="316" rx="10" fill="#fef2f2" stroke="#0f172a" stroke-width="2.4"/>'
        + _tag(563, 80, "3 REAR LEGS", "#fee2e2")
        + '<polygon points="484,114 614,114 614,264 566,292 484,292" fill="#e9d5ff" stroke="#0f172a" stroke-width="2.8"/>'
        # Bevel dimensions
        + '<line x1="566" y1="292" x2="614" y2="292" stroke="#b91c1c" stroke-width="2" stroke-dasharray="4,3"/>'
        + '<line x1="614" y1="264" x2="614" y2="292" stroke="#b91c1c" stroke-width="2" stroke-dasharray="4,3"/>'
        + '<text x="590" y="312" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="12.5" font-weight="900" fill="#b91c1c">3/4&quot;</text>'
        + '<text x="626" y="282" font-family="JetBrains Mono, monospace" font-size="12.5" font-weight="900" fill="#b91c1c">3/8&quot;</text>'
        + '<text x="602" y="252" font-family="JetBrains Mono, monospace" font-size="13.5" font-weight="900" fill="#b91c1c">20°</text>'
        # Vertical side roller on inner face
        + '<rect x="456" y="218" width="28" height="66" rx="3" fill="#64748b" stroke="#0f172a" stroke-width="2.4"/>'
        + '<circle cx="468" cy="292" r="24" fill="#dc2626" stroke="#0f172a" stroke-width="2.6"/>'
        + '<circle cx="468" cy="292" r="7" fill="#ffffff"/>'
        + '<line x1="406" y1="316" x2="660" y2="316" stroke="#0f172a" stroke-width="3"/>'
        + '<text x="563" y="346" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="13.5" font-weight="900" fill="#0f172a">INNER FACE: BL/BC Right · BR Left</text>'
        + '<text x="563" y="363" text-anchor="middle" font-family="Inter, sans-serif" font-size="12" font-weight="700" fill="#b91c1c">5/16&quot; wheel reveal below leg</text>'
    )
    return _svg("s09", "Attach front pads, cut 20 degree bevel, and mount rear side rollers", body)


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
        '<text x="380" y="34" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="15.5" font-weight="900" fill="#0f172a">MEASURE FROM LEFT END  •  16× #10 × 2-1/2&quot; (2 / END)</text>'
        # B2 rail
        '<rect x="76" y="76" width="628" height="36" fill="#fef08a" stroke="#0f172a" stroke-width="2.6"/>'
        '<text x="52" y="100" text-anchor="end" font-family="JetBrains Mono, monospace" font-size="17" font-weight="900" fill="#0f172a">B2</text>'
        # 4 joists
        '<rect x="196" y="112" width="18" height="118" fill="#bbf7d0" stroke="#0f172a" stroke-width="2.4"/>'
        '<rect x="320" y="112" width="18" height="118" fill="#bbf7d0" stroke="#0f172a" stroke-width="2.4"/>'
        '<rect x="448" y="112" width="18" height="118" fill="#bbf7d0" stroke="#0f172a" stroke-width="2.4"/>'
        '<rect x="572" y="112" width="18" height="118" fill="#bbf7d0" stroke="#0f172a" stroke-width="2.4"/>'
        # C rail
        '<rect x="104" y="230" width="572" height="36" fill="#fed7aa" stroke="#0f172a" stroke-width="2.6"/>'
        '<text x="84" y="254" text-anchor="end" font-family="JetBrains Mono, monospace" font-size="17" font-weight="900" fill="#0f172a">C</text>'
        # Exact center tick marks & labels (B2 top)
        '<line x1="205" y1="62" x2="205" y2="112" stroke="#b91c1c" stroke-width="2.4" stroke-dasharray="4,3"/>'
        '<line x1="329" y1="62" x2="329" y2="112" stroke="#b91c1c" stroke-width="2.4" stroke-dasharray="4,3"/>'
        '<line x1="457" y1="62" x2="457" y2="112" stroke="#b91c1c" stroke-width="2.4" stroke-dasharray="4,3"/>'
        '<line x1="581" y1="62" x2="581" y2="112" stroke="#b91c1c" stroke-width="2.4" stroke-dasharray="4,3"/>'
        '<text x="205" y="56" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="14" font-weight="900" fill="#b91c1c">15-3/4&quot;</text>'
        '<text x="329" y="56" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="14" font-weight="900" fill="#b91c1c">31-1/4&quot;</text>'
        '<text x="457" y="56" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="14" font-weight="900" fill="#b91c1c">47-1/4&quot;</text>'
        '<text x="581" y="56" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="14" font-weight="900" fill="#b91c1c">62-3/4&quot;</text>'
        # Exact center tick marks & labels (C bottom)
        '<line x1="205" y1="230" x2="205" y2="282" stroke="#b91c1c" stroke-width="2.4" stroke-dasharray="4,3"/>'
        '<line x1="329" y1="230" x2="329" y2="282" stroke="#b91c1c" stroke-width="2.4" stroke-dasharray="4,3"/>'
        '<line x1="457" y1="230" x2="457" y2="282" stroke="#b91c1c" stroke-width="2.4" stroke-dasharray="4,3"/>'
        '<line x1="581" y1="230" x2="581" y2="282" stroke="#b91c1c" stroke-width="2.4" stroke-dasharray="4,3"/>'
        '<text x="205" y="302" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="14" font-weight="900" fill="#b91c1c">12-1/4&quot;</text>'
        '<text x="329" y="302" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="14" font-weight="900" fill="#b91c1c">27-3/4&quot;</text>'
        '<text x="457" y="302" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="14" font-weight="900" fill="#b91c1c">43-3/4&quot;</text>'
        '<text x="581" y="302" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="14" font-weight="900" fill="#b91c1c">59-1/4&quot;</text>'
        # Leg_BC gap note
        '<text x="393" y="176" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="12.5" font-weight="900" fill="#15803d">CLEAR FOR</text>'
        '<text x="393" y="194" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="12.5" font-weight="900" fill="#15803d">LEG_BC!</text>'
        # Drive note
        '<text x="380" y="346" text-anchor="middle" font-family="Inter, sans-serif" font-size="14.5" font-weight="800" fill="#0f172a">Drive straight through outer faces of [C] and [B2] (1&quot; from top &amp; bottom)</text>'
        + _screw_icon(380, 372, 0, "", "#b91c1c")
    )
    return _svg("s11", "Exact joist layout measurements on B2 and C rails", body)


def _svg_12_laminate_b1() -> str:
    body = (
        '<text x="380" y="34" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="15.5" font-weight="900" fill="#0f172a">SET ON 5 LEGS  •  GLUE + 10× #10 × 2-1/2&quot; FROM INSIDE (C → B1)</text>'
        # Front beam pair top-down
        '<rect x="74" y="114" width="612" height="44" fill="#fef08a" stroke="#0f172a" stroke-width="2.8"/>'
        '<rect x="108" y="158" width="544" height="44" fill="#fed7aa" stroke="#0f172a" stroke-width="2.8"/>'
        '<text x="380" y="141" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="15" font-weight="900" fill="#0f172a">B1 (78-1/2&quot; — FRONT OUTER, NO SCREW HEADS!)</text>'
        '<text x="380" y="185" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="14" font-weight="800" fill="#9a3412">C (71-1/2&quot; — INSIDE)</text>'
        # Staggered W-pattern screws driven UP from C into B1
        + "".join(
            f'<line x1="{x}" y1="226" x2="{x}" y2="140" stroke="#b91c1c" stroke-width="2.8" marker-end="url(#s12rarr)"/>'
            f'<circle cx="{x}" cy="{y}" r="5.5" fill="#b91c1c"/>'
            for x, y in [(136, 170), (186, 190), (242, 170), (294, 190), (352, 170),
                         (412, 190), (470, 170), (528, 190), (582, 170), (624, 190)]
        )
        + '<text x="380" y="256" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="14" font-weight="900" fill="#b91c1c">↑ ZIG-ZAG ~8&quot; APART (DODGE JOISTS!) ↑</text>'
        # Rear center leg alignment callout
        + '<rect x="196" y="294" width="368" height="62" rx="8" fill="#dbeafe" stroke="#0f172a" stroke-width="2.4"/>'
        + '<text x="380" y="320" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="15" font-weight="900" fill="#1e3a8a">CENTER LEG_BC @ 39-1/4&quot; ON [B2]</text>'
        + '<text x="380" y="342" text-anchor="middle" font-family="Inter, sans-serif" font-size="13" font-weight="700" fill="#0f172a">Double-check all 5 legs sit flush on floor!</text>'
    )
    return _svg("s12", "Laminate outer front rail B1 from inside C with 10 staggered screws", body)


def _svg_13_lock_legs() -> str:
    body = (
        '<text x="380" y="34" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="16" font-weight="900" fill="#0f172a">LOCK ALL 5 LEGS: 3× #10 × 2-1/2&quot; PER LEG (= 15 TOTAL)</text>'
        # Enlarged inside view of 1 leg tongue behind rail
        '<rect x="214" y="88" width="332" height="106" fill="#fef08a" stroke="#0f172a" stroke-width="3"/>'
        '<rect x="308" y="88" width="144" height="218" fill="#93c5fd" stroke="#0f172a" stroke-width="3"/>'
        '<rect x="296" y="194" width="168" height="112" fill="#e9d5ff" stroke="#0f172a" stroke-width="2.8"/>'
        # Triangle screw pattern on upper A1 tongue
        '<circle cx="342" cy="118" r="8" fill="#b91c1c"/>'
        '<circle cx="418" cy="118" r="8" fill="#b91c1c"/>'
        '<circle cx="380" cy="166" r="8" fill="#b91c1c"/>'
        + _dim("s13", 280, 88, 280, 118, "1&quot;", 266, 108, "#b91c1c", 14, "end")
        + _dim("s13", 480, 88, 480, 166, "2-1/2&quot;", 494, 132, "#b91c1c", 14, "start")
        + _tag(380, 70, "INSIDE VIEW (A1 → B1 / B2)", "#dbeafe")
        + '<text x="380" y="256" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="14" font-weight="800" fill="#581c87">WRAPPED POST</text>'
        + '<text x="380" y="346" text-anchor="middle" font-family="Inter, sans-serif" font-size="15" font-weight="800" fill="#0f172a">2 front legs → B1 (6 screws)   •   3 rear legs → B2 (9 screws)</text>'
        + _screw_icon(380, 374, 0, "", "#b91c1c")
    )
    return _svg("s13", "Lock upper A1 leg tongues into B1 and B2 with 3 screws each", body)


def _svg_14_slots_cover() -> str:
    body = (
        '<g stroke="#0f172a" stroke-width="2.6" stroke-linejoin="round">'
        # Perimeter base
        '<polygon points="90,174 610,174 666,118 146,118" fill="#f8fafc"/>'
        # Left & right side rails D
        '<polygon points="90,174 146,118 164,118 108,174" fill="#bbf7d0"/>'
        '<polygon points="592,174 648,118 666,118 610,174" fill="#bbf7d0"/>'
        # Raised rear channel B3 + F
        '<polygon points="146,102 666,102 666,132 146,132" fill="#fecaca"/>'
        '<polygon points="154,84 674,84 674,112 154,112" fill="#fef08a"/>'
        # 4 dark green backrest slot openings
        '<rect x="206" y="102" width="18" height="16" fill="#15803d"/>'
        '<rect x="332" y="102" width="18" height="16" fill="#15803d"/>'
        '<rect x="440" y="102" width="18" height="16" fill="#15803d"/>'
        '<rect x="572" y="102" width="18" height="16" fill="#15803d"/>'
        # Front beam
        '<polygon points="90,174 610,174 610,204 90,204" fill="#fef08a"/>'
        # Short legs stub
        '<rect x="92" y="204" width="38" height="92" fill="#e9d5ff"/>'
        '<rect x="570" y="204" width="38" height="92" fill="#e9d5ff"/>'
        '</g>'
        + _tag(100, 134, "D ×2", "#bbf7d0")
        + _tag(410, 62, "RAISED +3/4&quot;  [F] + [B3]", "#fecaca")
        + '<text x="380" y="346" text-anchor="middle" font-family="Inter, sans-serif" font-size="14.5" font-weight="800" fill="#15803d">Goal: Closed perimeter + 4 clean 1-5/8&quot; × 1-1/2&quot; backrest slots</text>'
    )
    return _svg("s14", "Finished perimeter frame and raised rear backrest slot channel", body)


def _svg_15_side_rails() -> str:
    body = (
        '<text x="380" y="34" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="16" font-weight="900" fill="#0f172a">2× SIDE RAILS [D] (18-1/2&quot;)  •  8× #10 × 2-1/2&quot; TOE-SCREWS</text>'
        # Front leg, Rail D, Rear leg
        '<rect x="108" y="88" width="90" height="230" fill="#93c5fd" stroke="#0f172a" stroke-width="2.8"/>'
        '<rect x="198" y="88" width="364" height="96" fill="#bbf7d0" stroke="#0f172a" stroke-width="3"/>'
        '<rect x="562" y="88" width="90" height="230" fill="#93c5fd" stroke="#0f172a" stroke-width="2.8"/>'
        '<text x="380" y="142" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="20" font-weight="900" fill="#0f172a">[D] 18-1/2&quot;</text>'
        # Top flush line
        '<line x1="90" y1="88" x2="670" y2="88" stroke="#15803d" stroke-width="3" stroke-dasharray="6,4"/>'
        '<text x="380" y="76" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="13.5" font-weight="900" fill="#15803d">TOP FLUSH @ 16-1/2&quot;</text>'
        # 45 degree pilot + toe-screws each end
        '<line x1="252" y1="112" x2="178" y2="128" stroke="#b91c1c" stroke-width="3.2" marker-end="url(#s15rarr)"/>'
        '<line x1="252" y1="162" x2="178" y2="178" stroke="#b91c1c" stroke-width="3.2" marker-end="url(#s15rarr)"/>'
        '<line x1="508" y1="112" x2="582" y2="128" stroke="#b91c1c" stroke-width="3.2" marker-end="url(#s15rarr)"/>'
        '<line x1="508" y1="162" x2="582" y2="178" stroke="#b91c1c" stroke-width="3.2" marker-end="url(#s15rarr)"/>'
        + _tag(252, 224, "1/8&quot; PILOT @ 45°", "#fee2e2", "#b91c1c")
        + _tag(508, 224, "1/8&quot; PILOT @ 45°", "#fee2e2", "#b91c1c")
        + '<text x="380" y="346" text-anchor="middle" font-family="Inter, sans-serif" font-size="14.5" font-weight="800" fill="#0f172a">2 toe-screws / end from INSIDE face + glue (4 ends = 8 screws)</text>'
        + '<text x="153" y="294" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="13" font-weight="900" fill="#0f172a">LEG</text>'
        + '<text x="607" y="294" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="13" font-weight="900" fill="#0f172a">LEG</text>'
    )
    return _svg("s15", "Toe-screw both side rails D between corner legs at 45 degrees", body)


def _svg_16_spacers_slots() -> str:
    # Exact spacer sequence across 78.5"
    segs = [
        ("7&quot;", 62, "#fecaca", 2),
        ("GAP", 18, "#86efac", 0),
        ("22-3/4&quot;", 180, "#fecaca", 3),
        ("GAP", 18, "#86efac", 0),
        ("12-1/2&quot;", 102, "#fecaca", 2),
        ("GAP", 18, "#86efac", 0),
        ("22-3/4&quot;", 180, "#fecaca", 3),
        ("GAP", 18, "#86efac", 0),
        ("7&quot;", 62, "#fecaca", 2),
    ]
    parts = [
        '<text x="380" y="34" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="15" font-weight="900" fill="#0f172a">PROP [F] &amp; [B3] ON SCRAP 3/4&quot; PLY  •  +3/4&quot; ABOVE [B2]!</text>',
        '<rect x="51" y="76" width="658" height="32" fill="#fef08a" stroke="#0f172a" stroke-width="2.4"/>',
        '<text x="380" y="97" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="13.5" font-weight="900" fill="#0f172a">B2 (MAIN BACK RAIL)</text>',
        '<rect x="51" y="164" width="658" height="32" fill="#fef08a" stroke="#15803d" stroke-width="2.8"/>',
        '<text x="380" y="185" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="13.5" font-weight="900" fill="#15803d">B3 (78-1/2&quot; — FLUSH WITH TOP OF [F]!)</text>',
    ]
    cx = 51
    for lbl, w, fill, cnt in segs:
        parts.append(f'<rect x="{cx}" y="114" width="{w}" height="44" fill="{fill}" stroke="#0f172a" stroke-width="2.2"/>')
        if lbl != "GAP":
            parts.append(f'<text x="{cx + w/2:.1f}" y="141" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="12" font-weight="900" fill="#0f172a">{lbl}</text>')
            # screw count badges above B3
            parts.append(f'<text x="{cx + w/2:.1f}" y="220" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="12" font-weight="900" fill="#b91c1c">×{cnt}</text>')
        cx += w
    parts.append('<text x="380" y="242" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="12.5" font-weight="800" fill="#b91c1c">12× #10 (F→B2)  +  12× #10 (B3→F)  •  ALL 4 GAPS = 1-5/8&quot;!</text>')
    # Bottom zoom inset: stop screws inside slot
    parts.append('<rect x="116" y="262" width="528" height="114" rx="10" fill="#f0fdf4" stroke="#15803d" stroke-width="2.6"/>')
    parts.append('<rect x="150" y="278" width="44" height="84" fill="#fef08a" stroke="#0f172a" stroke-width="2"/>')
    parts.append('<rect x="194" y="278" width="48" height="84" fill="#ffffff" stroke="#15803d" stroke-width="2"/>')
    parts.append('<rect x="242" y="278" width="44" height="84" fill="#fef08a" stroke="#0f172a" stroke-width="2"/>')
    parts.append('<circle cx="204" cy="348" r="5" fill="#15803d"/>')
    parts.append('<circle cx="232" cy="348" r="5" fill="#15803d"/>')
    parts.append('<text x="456" y="302" text-anchor="middle" font-family="Inter, sans-serif" font-size="15" font-weight="900" fill="#065f46">TABLE-PLUG STOP SCREWS (8× #8)</text>')
    parts.append('<text x="456" y="328" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="13.5" font-weight="800" fill="#0f172a">3-5/8&quot; down inside each slot</text>')
    parts.append('<text x="456" y="350" text-anchor="middle" font-family="Inter, sans-serif" font-size="13" font-weight="700" fill="#15803d">Leave 1/4&quot; head sticking out!</text>')
    return _svg("s16", "Raised spacer layout, backer rail B3, and 8 slot stop screws", "".join(parts))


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
        + '<text x="380" y="352" text-anchor="middle" font-family="Inter, sans-serif" font-size="14.5" font-weight="800" fill="#0f172a">Goal: Deck flush with front, sides &amp; raised back slots</text>'
    )
    return _svg("s17", "Finished bench with 3/4 inch seat deck installed", body)


def _svg_18_deck_screws() -> str:
    body = (
        '<text x="380" y="34" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="16" font-weight="900" fill="#0f172a">GLUE + 36× #8 × 1-3/4&quot; (3/4&quot; IN FROM EDGES)</text>'
        '<rect x="74" y="74" width="612" height="236" fill="#fde68a" stroke="#0f172a" stroke-width="3"/>'
        # Joist lines
        + "".join(
            f'<line x1="{x}" y1="74" x2="{x}" y2="310" stroke="#92400e" stroke-width="2" stroke-dasharray="6,5"/>'
            for x in [202, 322, 442, 562]
        )
        # 9 front + 9 rear
        + "".join(
            f'<circle cx="{x}" cy="92" r="5.5" fill="#15803d"/>'
            f'<circle cx="{x}" cy="292" r="5.5" fill="#15803d"/>'
            for x in [98, 168, 238, 308, 380, 452, 522, 592, 662]
        )
        # 3 each side (top/bottom already drawn, add 3 inner)
        + "".join(
            f'<circle cx="92" cy="{y}" r="5.5" fill="#15803d"/>'
            f'<circle cx="668" cy="{y}" r="5.5" fill="#15803d"/>'
            for y in [140, 192, 244]
        )
        # 3 into each of 4 joists
        + "".join(
            f'<circle cx="{x}" cy="{y}" r="5.5" fill="#15803d"/>'
            for x in [202, 322, 442, 562]
            for y in [140, 192, 244]
        )
        + '<text x="380" y="346" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="14" font-weight="900" fill="#15803d">9 FRONT  +  9 BACK  +  6 SIDES  +  12 JOISTS  =  36</text>'
        + '<text x="380" y="370" text-anchor="middle" font-family="Inter, sans-serif" font-size="13.5" font-weight="700" fill="#475569">Hidden under cushion — no wood filler needed!</text>'
    )
    return _svg("s18", "36 screw positions for gluing and screwing seat deck G", body)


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
        '<text x="380" y="34" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="15.5" font-weight="900" fill="#0f172a">PRE-DRILL 1/8&quot; + SINK 1/8&quot; DEEP  •  24× #8 × 1-3/4&quot;</text>'
        # Left card: H2 rear flush
        '<rect x="30" y="60" width="336" height="304" rx="10" fill="#f8fafc" stroke="#0f172a" stroke-width="2.4"/>'
        + _tag(198, 86, "1. REAR [H2]  78-1/2&quot;", "#ede9fe")
        + '<rect x="54" y="136" width="288" height="90" fill="#ddd6fe" stroke="#0f172a" stroke-width="2.8"/>'
        + '<line x1="48" y1="136" x2="348" y2="136" stroke="#15803d" stroke-width="3" stroke-dasharray="6,4"/>'
        + '<text x="198" y="124" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="13" font-weight="900" fill="#15803d">TOP FLUSH (0&quot; LIP!)</text>'
        + "".join(
            f'<circle cx="{x}" cy="158" r="5" fill="#15803d"/><circle cx="{x}" cy="204" r="5" fill="#15803d"/>'
            for x in [78, 138, 198, 258, 318]
        )
        + '<text x="198" y="264" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="14" font-weight="900" fill="#0f172a">5 PAIRS = 10× #8 → [B3]</text>'
        + '<text x="198" y="294" text-anchor="middle" font-family="Inter, sans-serif" font-size="13" font-weight="700" fill="#475569">Between side aprons</text>'
        # Right card: I sides +1" lip
        + '<rect x="394" y="60" width="336" height="304" rx="10" fill="#faf5ff" stroke="#0f172a" stroke-width="2.4"/>'
        + _tag(562, 86, "2. SIDES [I] ×2  28-1/4&quot;", "#ddd6fe")
        + '<rect x="422" y="136" width="280" height="90" fill="#c4b5fd" stroke="#0f172a" stroke-width="2.8"/>'
        + '<rect x="434" y="226" width="44" height="58" fill="#e9d5ff" stroke="#0f172a" stroke-width="2.2"/>'
        + '<rect x="646" y="226" width="44" height="58" fill="#e9d5ff" stroke="#0f172a" stroke-width="2.2"/>'
        + '<line x1="416" y1="156" x2="708" y2="156" stroke="#b91c1c" stroke-width="2" stroke-dasharray="5,4"/>'
        + '<text x="562" y="124" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="13" font-weight="900" fill="#b91c1c">+1&quot; LIP ABOVE DECK!</text>'
        + "".join(
            f'<circle cx="{x}" cy="{y}" r="5" fill="#15803d"/>'
            for x, y in [(438, 162), (438, 206), (512, 184), (562, 184), (612, 184), (686, 162), (686, 206)]
        )
        + '<text x="562" y="314" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="14" font-weight="900" fill="#0f172a">7 / SIDE = 14× #8</text>'
        + '<text x="562" y="338" text-anchor="middle" font-family="Inter, sans-serif" font-size="13" font-weight="700" fill="#15803d">Rest bottom on outer leg sleeves!</text>'
    )
    return _svg("s20", "Attach rear apron H2 flush and side aprons I with 1 inch lip", body)


def _svg_21_h1_front() -> str:
    body = (
        '<text x="380" y="34" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="15.5" font-weight="900" fill="#0f172a">FRONT APRON [H1] (80&quot;)  •  12× #8 × 1-3/4&quot; (PRE-DRILL &amp; SINK 1/8&quot;)</text>'
        '<rect x="64" y="102" width="632" height="106" fill="#c4b5fd" stroke="#0f172a" stroke-width="3"/>'
        # Front leg sleeves right underneath at Z=12.75
        '<rect x="78" y="208" width="54" height="86" fill="#e9d5ff" stroke="#0f172a" stroke-width="2.6"/>'
        '<rect x="628" y="208" width="54" height="86" fill="#e9d5ff" stroke="#0f172a" stroke-width="2.6"/>'
        # Deck reference line (+1" lip)
        '<line x1="56" y1="126" x2="704" y2="126" stroke="#b91c1c" stroke-width="2.4" stroke-dasharray="6,4"/>'
        '<text x="380" y="90" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="14" font-weight="900" fill="#b91c1c">+1&quot; CUSHION LIP  (REST ON FRONT LEG SLEEVES)</text>'
        # 12 screws (2 per end into legs + 4 vertical pairs along B1)
        + "".join(
            f'<circle cx="{x}" cy="138" r="6" fill="#15803d"/><circle cx="{x}" cy="186" r="6" fill="#15803d"/>'
            for x in [92, 206, 322, 438, 554, 668]
        )
        + _dim("s21", 64, 240, 92, 240, "1-1/2&quot;", 78, 258, "#0f172a", 12)
        + '<text x="380" y="264" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="15" font-weight="900" fill="#0f172a">OVERLAPS SIDES [I]  •  2×6 PAIRS = 12 SCREWS</text>'
        + '<text x="380" y="346" text-anchor="middle" font-family="Inter, sans-serif" font-size="14" font-weight="800" fill="#15803d">Rest bottom edge right on top of front leg sleeves (Z = 12-3/4&quot;)</text>'
    )
    return _svg("s21", "Attach 80 inch front apron H1 overlapping sides with 12 screws", body)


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
    body = (
        '<text x="380" y="32" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="15.5" font-weight="900" fill="#0f172a">4× [K] 22&quot; BLANKS  •  MEASURE FROM SQUARE TOP END!</text>'
        # Horizontal 22" 2x4 blank with exact 4-mark template
        '<rect x="64" y="120" width="540" height="126" fill="#f8fafc" stroke="#0f172a" stroke-width="2.4" stroke-dasharray="6,4"/>'
        # Kept wood polygon
        '<polygon points="64,120 494,120 494,174 604,174 604,246 472,246 64,246" fill="#fed7aa" stroke="#0f172a" stroke-width="3"/>'
        # Keep/cut line angled
        '<line x1="494" y1="120" x2="472" y2="246" stroke="#b91c1c" stroke-width="3.2" stroke-dasharray="7,4"/>'
        '<line x1="494" y1="174" x2="604" y2="174" stroke="#b91c1c" stroke-width="3.2"/>'
        # Top edge mark 18-1/2" (Front)
        + _dim("s23", 64, 96, 494, 96, "18-1/2&quot; (FRONT EDGE)", 279, 86, "#b91c1c", 14)
        # Bottom edge mark 17-7/8" (Back)
        + _dim("s23", 64, 272, 472, 272, "17-7/8&quot; (BACK EDGE)", 268, 294, "#b91c1c", 14)
        # Peg thickness 1-7/16"
        + _dim("s23", 516, 120, 516, 174, "1-7/16&quot; PEG", 528, 152, "#15803d", 13, "start")
        # Rear ledge 2-1/8"
        + _dim("s23", 516, 174, 516, 246, "2-1/8&quot; LEDGE", 528, 214, "#0f172a", 13, "start")
        # Peg length 3-1/2"
        + _dim("s23", 494, 152, 604, 152, "3-1/2&quot;", 549, 144, "#0f172a", 12)
        # Waste X
        + '<rect x="528" y="122" width="74" height="50" fill="#fee2e2" fill-opacity="0.7" stroke="#b91c1c" stroke-width="1.6"/>'
        + '<text x="565" y="152" text-anchor="middle" font-family="Inter, sans-serif" font-size="13" font-weight="900" fill="#b91c1c">CUT OFF</text>'
        # Square top label
        + '<text x="86" y="188" font-family="JetBrains Mono, monospace" font-size="15" font-weight="900" fill="#0f172a">TOP (0&quot;)</text>'
        + '<rect x="116" y="318" width="528" height="52" rx="8" fill="#f0fdf4" stroke="#15803d" stroke-width="2.4"/>'
        + '<text x="380" y="342" text-anchor="middle" font-family="Inter, sans-serif" font-size="14" font-weight="900" fill="#15803d">BOTH LONG 2×4 EDGES STAY UNCUT!</text>'
        + '<text x="380" y="360" text-anchor="middle" font-family="Inter, sans-serif" font-size="12.5" font-weight="700" fill="#0f172a">Use speed square 90° to angled line to draw the 3-1/2&quot; peg.</text>'
    )
    return _svg("s23", "4-mark cut template for single-ply 2x4 backrest uprights K", body)


def _svg_24_mount_l() -> str:
    body = (
        '<text x="380" y="34" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="15.5" font-weight="900" fill="#0f172a">DROP [K] IN SLOTS  •  SPACER 2×4  •  12× #8 × 1-3/4&quot;</text>'
        # Rear deck line + flat 2x4 spacer
        '<line x1="72" y1="306" x2="688" y2="306" stroke="#0f172a" stroke-width="3.6"/>'
        '<rect x="92" y="256" width="576" height="50" fill="#e2e8f0" stroke="#0f172a" stroke-width="2.4" stroke-dasharray="6,4"/>'
        '<text x="380" y="287" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="14.5" font-weight="900" fill="#475569">SCRAP 2×4 SPACER (3-1/2&quot;)</text>'
        # 2 panels resting on spacer
        '<rect x="90" y="86" width="282" height="170" fill="#fed7aa" stroke="#0f172a" stroke-width="3"/>'
        '<rect x="388" y="86" width="282" height="170" fill="#fed7aa" stroke="#0f172a" stroke-width="3"/>'
        # Center 3/8" gap
        + _dim("s24", 372, 72, 388, 72, "3/8&quot;", 380, 62, "#b91c1c", 13)
        # 4 upright outlines behind panels
        + "".join(
            f'<rect x="{x}" y="86" width="24" height="170" fill="#fb923c" fill-opacity="0.35" stroke="#9a3412" stroke-width="2" stroke-dasharray="5,3"/>'
            f'<circle cx="{x + 12}" cy="112" r="5.5" fill="#15803d"/>'
            f'<circle cx="{x + 12}" cy="171" r="5.5" fill="#15803d"/>'
            f'<circle cx="{x + 12}" cy="230" r="5.5" fill="#15803d"/>'
            for x in [136, 304, 430, 598]
        )
        + _dim("s24", 72, 86, 72, 112, "2&quot;", 60, 104, "#15803d", 13, "end")
        + _dim("s24", 72, 230, 72, 256, "2&quot;", 60, 248, "#15803d", 13, "end")
        + '<text x="380" y="346" text-anchor="middle" font-family="Inter, sans-serif" font-size="14" font-weight="800" fill="#0f172a">Pre-drill 1/8&quot; centered on 1-1/2&quot; upright edge  •  Sink 1/8&quot; &amp; fill!</text>'
    )
    return _svg("s24", "Mount backrest panels L onto uprights K using scrap 2x4 spacer", body)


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
        + '<text x="147" y="274" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="13.5" font-weight="900" fill="#0c4a6e">3-1/2&quot; TAPE</text>'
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
        + '<text x="613" y="274" text-anchor="middle" font-family="Inter, sans-serif" font-size="13.5" font-weight="900" fill="#15803d">Rub candle wax</text>'
        + '<text x="613" y="296" text-anchor="middle" font-family="Inter, sans-serif" font-size="12.5" font-weight="700" fill="#0f172a">Pegs + 4× plugs!</text>'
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
        y = 66 + i * 74
        parts.append(f'<text x="26" y="{y + 32}" font-family="JetBrains Mono, monospace" font-size="18" font-weight="900" fill="#0f172a">{num}</text>')
        parts.append(f'<rect x="74" y="{y}" width="654" height="50" fill="#e2e8f0" stroke="#0f172a" stroke-width="2.6" rx="3"/>')
        cx = 74
        for idx, (lbl, w, fill) in enumerate(segs):
            stroke_c = "#15803d" if fill == "#dcfce7" else "#0f172a"
            parts.append(f'<rect x="{cx}" y="{y}" width="{w}" height="50" fill="{fill}" stroke="{stroke_c}" stroke-width="2.4"/>')
            if idx > 0:
                parts.append(f'<line x1="{cx}" y1="{y - 8}" x2="{cx}" y2="{y + 58}" stroke="#b91c1c" stroke-width="2.8" stroke-dasharray="5,3"/>')
            fs = 15 if w >= 220 else (10.5 if w >= 85 else 9.5)
            txt_c = "#14532d" if fill == "#dcfce7" else "#0f172a"
            parts.append(f'<text x="{cx + w/2:.1f}" y="{y + 30}" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="{fs}" font-weight="900" fill="{txt_c}">{lbl}</text>')
            cx += w
    parts.append('<text x="380" y="382" text-anchor="middle" font-family="Inter, sans-serif" font-size="13.5" font-weight="800" fill="#15803d">Write SAVE-A, SAVE-B, SAVE-C on the green leftovers — used in Steps 2 &amp; 3!</text>')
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

        '<rect x="92" y="268" width="576" height="94" rx="10" fill="#faf5ff" stroke="#7e22ce" stroke-width="2.4"/>'
        '<rect x="118" y="316" width="210" height="24" fill="#cbd5e1" stroke="#0f172a" stroke-width="2"/>'
        '<rect x="118" y="305" width="210" height="11" fill="#e9d5ff" stroke="#0f172a" stroke-width="1.8"/>'
        '<rect x="118" y="294" width="210" height="11" fill="#f3e8ff" stroke="#0f172a" stroke-width="1.8"/>'
        '<text x="492" y="308" text-anchor="middle" font-family="Inter, sans-serif" font-size="15" font-weight="900" fill="#0f172a">Stack 2–3 on scrap 2×4</text>'
        '<text x="492" y="330" text-anchor="middle" font-family="Inter, sans-serif" font-size="13.5" font-weight="700" fill="#581c87">Clamp speed square guide • depth 1/8&quot; below stack</text>'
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
        y = 66 + i * 74
        parts.append(f'<text x="18" y="{y + 32}" font-family="JetBrains Mono, monospace" font-size="15" font-weight="900" fill="#0f172a">{num}</text>')
        parts.append(f'<rect x="102" y="{y}" width="{bw}" height="50" fill="#e2e8f0" stroke="#0f172a" stroke-width="2.6" rx="3"/>')
        cx = 102
        for idx, (lbl, w, fill) in enumerate(segs):
            stroke_c = "#15803d" if fill == "#dcfce7" else "#0f172a"
            parts.append(f'<rect x="{cx}" y="{y}" width="{w}" height="50" fill="{fill}" stroke="{stroke_c}" stroke-width="2.4"/>')
            if idx > 0:
                parts.append(f'<line x1="{cx}" y1="{y - 8}" x2="{cx}" y2="{y + 58}" stroke="#b91c1c" stroke-width="2.8" stroke-dasharray="5,3"/>')
            fs = 14 if w >= 160 else (11.5 if w >= 110 else 10)
            txt_c = "#14532d" if fill == "#dcfce7" else "#0f172a"
            parts.append(f'<text x="{cx + w/2:.1f}" y="{y + 30}" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="{fs}" font-weight="900" fill="{txt_c}">{lbl}</text>')
            cx += w
    parts.append('<text x="380" y="382" text-anchor="middle" font-family="Inter, sans-serif" font-size="13.5" font-weight="800" fill="#15803d">Write SAVE-D, SAVE-E, SAVE-F on the green leftovers — used next in Section 03!</text>')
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
    parts.append('<text x="380" y="388" text-anchor="middle" font-family="Inter, sans-serif" font-size="13.5" font-weight="800" fill="#0f172a">Uses up 100% of your 7 framing 2×4s — only #8 remains for the backrest!</text>')
    return _svg("cp3s", "Cut backer rail B3, side rails D, and 5 spacers F from saved offcuts", "".join(parts))


def _svg_cut_p4_deck() -> str:
    body = (
        '<text x="380" y="38" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="16" font-weight="900" fill="#92400e">GRAB 24-1/2&quot; × 96&quot; STORE-RIPPED PLYWOOD STRIP</text>'
        '<rect x="64" y="106" width="556" height="162" fill="#e2e8f0" stroke="#0f172a" stroke-width="2.6"/>'
        '<rect x="64" y="106" width="454" height="162" fill="#fde68a" stroke="#0f172a" stroke-width="3"/>'
        '<line x1="518" y1="88" x2="518" y2="286" stroke="#b91c1c" stroke-width="3.6" stroke-dasharray="7,4"/>'
        '<text x="291" y="176" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="28" font-weight="900" fill="#0f172a">[G] SEAT DECK</text>'
        '<text x="291" y="212" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="20" font-weight="800" fill="#92400e">78-1/2&quot; × 24-1/2&quot;</text>'
        '<text x="569" y="192" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="14" font-weight="700" fill="#64748b">SCRAP</text>'
        + _dim("cp4d", 64, 86, 518, 86, "78-1/2&quot;", 291, 76, "#0f172a", 16)
        + _dim("cp4d", 42, 106, 42, 268, "24-1/2&quot;", 34, 192, "#0f172a", 13, "end")
        + '<rect x="636" y="128" width="106" height="118" rx="10" fill="#f0fdf4" stroke="#15803d" stroke-width="2.6"/>'
        + _check_badge(689, 162, True, "")
        + '<text x="689" y="206" text-anchor="middle" font-family="Inter, sans-serif" font-size="12.5" font-weight="900" fill="#15803d">BLADE ON</text>'
        + '<text x="689" y="224" text-anchor="middle" font-family="Inter, sans-serif" font-size="12.5" font-weight="900" fill="#15803d">WASTE SIDE</text>'
        + '<text x="380" y="336" text-anchor="middle" font-family="Inter, sans-serif" font-size="14.5" font-weight="800" fill="#0f172a">Just ONE straight 90° crosscut!</text>'
    )
    return _svg("cp4d", "Crosscut 24-1/2 inch plywood strip to 78-1/2 inches for seat deck G", body)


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

        '<text x="380" y="358" text-anchor="middle" font-family="Inter, sans-serif" font-size="14.5" font-weight="800" fill="#0f172a">All 4 straight 90° cuts — pick prettiest face outward!</text>'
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
        '<text x="380" y="352" text-anchor="middle" font-family="Inter, sans-serif" font-size="14" font-weight="800" fill="#0f172a">Next page notches the 4× [K] blanks — keep 4× [N] plugs for Table Mode!</text>'
    )
    return _svg("cp6b", "Cut 2x4 board 8 into four 22-inch K blanks and four N plugs, and 15-inch plywood strip into L1 and L2", body)


# ==============================================================================
# SLIDE DEFINITIONS (30 TOTAL: CUT-AS-YOU-BUILD INSIDE EACH SECTION 01–07)
# ==============================================================================

_IKEA_CHAPTERS = [
    ("01 Legs", 0),
    ("02 Frame", 7),
    ("03 Slots", 12),
    ("04 Deck", 16),
    ("05 Aprons", 19),
    ("06 Back", 23),
    ("07 Finish", 27),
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

    # 03 SIDE RAILS & BACKREST SLOTS (Pages 13–16)
    dict(kind="cover", code="03", sec="Slots", title="Side Rails & Backrest Slots",
         svg=_svg_14_slots_cover,
         parts=["SAVE-A, C, D, E, F (0 new boards!)"],
         hw=["#10×2-1/2\" ×32", "#8×1-3/4\" ×8", "Wood Glue"],
         tools=["Circular Saw", "Drill (#2 Red + 1/8\")", "4 Clamps", "Scrap 3/4\" Ply"]),
    dict(kind="cut", code="3.1", sec="Slots", title="CUT: [B3], 2× [D] & 5× [F] From Offcuts",
         svg=_svg_cut_p3_slots,
         line="Uses all 5 saved leftovers (A, C, D, E, F). Only 2×4 #8 remains!"),
    dict(kind="step", code="3.2", sec="Slots", title="Toe-Screw Side Rails [D]",
         svg=_svg_15_side_rails,
         line="Top flush @ 16-1/2\". Pre-drill 1/8\" @ 45°, drive 2× #10 per end + glue."),
    dict(kind="step", code="3.3", sec="Slots", title="Raised [F] + [B3] & Slot Stops",
         svg=_svg_16_spacers_slots,
         line="Prop +3/4\" on scrap ply. Stop-screws 3-5/8\" down, 1/4\" protruding!"),

    # 04 SEAT DECK (Pages 17–19)
    dict(kind="cover", code="04", sec="Deck", title="3/4\" Birch / Spruce Seat Deck",
         svg=_svg_17_deck_cover,
         parts=["24-1/2\"×96\" Ply Strip"],
         hw=["#8×1-3/4\" ×36", "Wood Glue"],
         tools=["Circular Saw", "Drill (#2 Red)", "Tape Measure", "Pencil"]),
    dict(kind="cut", code="4.1", sec="Deck", title="CUT: Crosscut Deck [G] to 78-1/2\"",
         svg=_svg_cut_p4_deck,
         line="One straight 90° cut — keep saw blade on the waste side (1/8\" kerf)."),
    dict(kind="step", code="4.2", sec="Deck", title="Glue & Screw Seat Deck [G]",
         svg=_svg_18_deck_screws,
         line="Flush front, sides & back slots. 9 front · 9 back · 6 sides · 12 joists."),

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
         line="Pre-drill & sink 1/8\" deep. H2 top flush (0\" lip); I rests on leg sleeves."),
    dict(kind="step", code="5.3", sec="Aprons", title="Front [H1] 80\" Overlaps Sides",
         svg=_svg_21_h1_front,
         line="Rest on front leg sleeves (+1\" lip). Pre-drill & sink 12× #8 × 1-3/4\"."),

    # 06 BACKRESTS (Pages 24–27)
    dict(kind="cover", code="06", sec="Back", title="2× Drop-In 10° Backrests",
         svg=_svg_22_backrest_cover,
         parts=["2×4 #8 (96\")", "15\"×96\" Ply Strip"],
         hw=["#8×1-3/4\" ×12", "Wood Glue"],
         tools=["Circular Saw", "Speed Square", "Drill (#2 Red + 1/8\")", "Scrap 2×4"]),
    dict(kind="cut", code="6.1", sec="Back", title="CUT: 4× [K], 4× [N] Plugs & 2× [L]",
         svg=_svg_cut_p6_back,
         line="Cut 4× 22\" [K] + 4× 1-9/16\" [N] from 2×4 #8, and two 39-1/4\" panels [L]."),
    dict(kind="cut", code="6.2", sec="Back", title="CUT: 4-Mark Notch Template on [K] ×4",
         svg=_svg_23_cut_k,
         line="From TOP end: 18-1/2\" front · 17-7/8\" back → 1-7/16\" peg × 3-1/2\"."),
    dict(kind="step", code="6.3", sec="Back", title="Mount [L1] & [L2] Using 2×4 Spacer",
         svg=_svg_24_mount_l,
         line="Drop [K] in slots, rest [L] on flat 2×4. Pre-drill 1/8\", 3× #8 / upright."),

    # 07 FINISH (Pages 28–30)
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
         line="Tape off bottom 3-1/2\" pegs first! Rub candle wax after poly dries."),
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

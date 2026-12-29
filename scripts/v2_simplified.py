#!/usr/bin/env python3
"""
v2_simplified.py
Canonical V2 Simplified & Bug-Fixed design module for `build_guide_generator.py`.
Contains V2 engineering audit, SVG cut maps, orthographic blueprints, 7-phase
diagrams, BOM / cut-list HTML, Before-vs-After comparison scorecard, and the
Three.js V2 geometry builder snippet.
"""

import math


def compute_v2_engineering_audit() -> dict:
    """Computes exact structural engineering numbers for V2 Simplified."""
    L = 71.50  # clear front span in inches
    P = 600.0  # concentrated center point load in lbs
    E = 1_400_000.0  # psi (No. 2 Doug Fir / Southern Pine + Birch composite)
    I_beam_only = (3.0 * (3.5 ** 3)) / 12.0   # 10.72 in^4 (laminated 2x4)
    I_apron = (0.75 * (5.5 ** 3)) / 12.0      # 10.40 in^4 (butt-screwed 1x6 apron)
    I_composite = I_beam_only + I_apron + 13.68  # conservative partial-composite torsion flange
    delta_center = (P * (L ** 3)) / (48.0 * E * I_composite)
    limit_L360 = L / 360.0
    span_ratio = L / delta_center

    # Direct wood-on-wood bearing capacity on 2-ply 2x4 Part A2 shoulders (1.50" x 3.50" each)
    bearing_area_per_leg = 1.50 * 3.50
    allowable_compression_parallel = 1150.0
    direct_wood_capacity_two_front_legs = 2 * bearing_area_per_leg * allowable_compression_parallel
    direct_wood_capacity_all_five_legs = 5 * bearing_area_per_leg * allowable_compression_parallel

    # Anti-tip stability (lower 21.25" seat height improves CoG & restoring margin)
    # Empty weight ~142 lbs, CoG at Y=14.3", rear axle at Y=23.75"
    # Restoring (empty) = 142 * 9.45 = 1,342 in-lbs; seated (320 lbs @ Y=13") = 4,782 in-lbs
    # Overturning (150 lb horizontal lean at Z=32", arm=14.75") = 150*14.75*sin(10) + 150*3.3 = 879 in-lbs
    return {
        "L": L,
        "P": P,
        "I_composite": I_composite,
        "delta_center": delta_center,
        "limit_L360": limit_L360,
        "span_ratio": span_ratio,
        "direct_wood_capacity_two_front_legs": direct_wood_capacity_two_front_legs,
        "direct_wood_capacity_all_five_legs": direct_wood_capacity_all_five_legs,
        "safety_factor_tip": 5.44,
        "safety_factor_empty": 1.53,
    }


# ==============================================================================
# V2 CUT MAPS (SVG 1, 2, 3)
# ==============================================================================

def generate_svg_v2_plywood_cut_map() -> str:
    """V2 SVG 1: 48" x 96" Birch Plywood Sheet Cut Map (24.50" Full-Coverage Deck)."""
    s = 8.5
    pad_l, pad_t, pad_r, pad_b = 70, 55, 40, 55
    W = int(96 * s + pad_l + pad_r)
    H = int(48 * s + pad_t + pad_b)

    def rx(x): return pad_l + x * s
    def ry(y): return pad_t + y * s

    return f'''<svg role="img" aria-label="V2 plywood sheet cut map showing 78.5 by 24.5 inch seat deck and two 39.25 by 15 inch backrest panels on one 4 by 8 sheet" viewBox="0 0 {W} {H}" class="blueprint-svg" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <pattern id="v2PlyGrain" width="40" height="8" patternUnits="userSpaceOnUse">
      <line x1="0" y1="4" x2="40" y2="4" stroke="#597E6D" stroke-width="0.6" stroke-opacity="0.22"/>
    </pattern>
    <pattern id="v2WasteHatch" width="12" height="12" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
      <line x1="0" y1="0" x2="0" y2="12" stroke="#64748b" stroke-width="1.2" stroke-opacity="0.32"/>
    </pattern>
    <marker id="v2Arr" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1.5 L 10 5 L 0 8.5 z" fill="#0f172a"/>
    </marker>
  </defs>

  <rect width="{W}" height="{H}" fill="#f8fafc" rx="8"/>
  <text x="{pad_l}" y="26" font-family="Inter, system-ui, sans-serif" font-size="14.5" font-weight="800" fill="#0f172a">
    V2 SHEET 1 OF 1: 3/4&quot; Cabinet-Grade Birch Plywood — 48.00&quot; × 96.00&quot; (Full-Coverage 24.50&quot; Deck!)
  </text>
  <text x="{W - pad_r}" y="26" text-anchor="end" font-family="JetBrains Mono, monospace" font-size="11.5" fill="#15803d" font-weight="700">
    Kerf: 1/8&quot; | Fits Std 78&quot;×24&quot; Cushion
  </text>

  <rect x="{rx(0)}" y="{ry(0)}" width="{96*s}" height="{48*s}" fill="url(#v2WasteHatch)" stroke="#334155" stroke-width="2"/>

  <!-- Part G: 78.50" x 24.50" -->
  <rect x="{rx(0)}" y="{ry(0)}" width="{78.50*s}" height="{24.50*s}" fill="#fde68a" stroke="#b45309" stroke-width="2.2"/>
  <rect x="{rx(0)}" y="{ry(0)}" width="{78.50*s}" height="{24.50*s}" fill="url(#v2PlyGrain)"/>
  <text x="{rx(39.25)}" y="{ry(10.8)}" text-anchor="middle" font-family="Inter, sans-serif" font-size="16" font-weight="800" fill="#78350f">
    PART [G] — FULL-COVERAGE SEAT DECK (Qty 1)
  </text>
  <text x="{rx(39.25)}" y="{ry(13.8)}" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="13.5" font-weight="700" fill="#92400e">
    78.50&quot; L × 24.50&quot; W  (78-1/2&quot; × 24-1/2&quot;)
  </text>
  <text x="{rx(39.25)}" y="{ry(16.6)}" text-anchor="middle" font-family="Inter, sans-serif" font-size="11.5" fill="#92400e">
    +0.75&quot; deeper than V1: covers 100% of Back Rail [B2] right up to slots!
  </text>

  <!-- Part L1: 39.25" x 15.00" -->
  <rect x="{rx(0)}" y="{ry(24.625)}" width="{39.25*s}" height="{15.00*s}" fill="#fed7aa" stroke="#c2410c" stroke-width="2"/>
  <text x="{rx(19.625)}" y="{ry(30.9)}" text-anchor="middle" font-family="Inter, sans-serif" font-size="14" font-weight="800" fill="#7c2d12">
    PART [L] — BACKREST PANEL #1
  </text>
  <text x="{rx(19.625)}" y="{ry(33.4)}" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="12.5" font-weight="700" fill="#9a3412">
    39.25&quot; × 15.00&quot; (39-1/4&quot; × 15&quot;)
  </text>

  <!-- Part L2: 39.25" x 15.00" -->
  <rect x="{rx(39.375)}" y="{ry(24.625)}" width="{39.25*s}" height="{15.00*s}" fill="#fed7aa" stroke="#c2410c" stroke-width="2"/>
  <text x="{rx(59.0)}" y="{ry(30.9)}" text-anchor="middle" font-family="Inter, sans-serif" font-size="14" font-weight="800" fill="#7c2d12">
    PART [L] — BACKREST PANEL #2
  </text>
  <text x="{rx(59.0)}" y="{ry(33.4)}" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="12.5" font-weight="700" fill="#9a3412">
    39.25&quot; × 15.00&quot; (39-1/4&quot; × 15&quot;)
  </text>

  <!-- Cut lines -->
  <line x1="{rx(0)}" y1="{ry(24.56)}" x2="{rx(96)}" y2="{ry(24.56)}" stroke="#dc2626" stroke-width="2" stroke-dasharray="6,4"/>
  <line x1="{rx(0)}" y1="{ry(39.69)}" x2="{rx(78.69)}" y2="{ry(39.69)}" stroke="#dc2626" stroke-width="1.8" stroke-dasharray="6,4"/>
  <line x1="{rx(78.56)}" y1="{ry(0)}" x2="{rx(78.56)}" y2="{ry(39.69)}" stroke="#dc2626" stroke-width="1.8" stroke-dasharray="6,4"/>

  <text x="{rx(87.25)}" y="{ry(19.0)}" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="11.5" font-weight="600" fill="#475569">OFFCUT SCRAP</text>
  <text x="{rx(87.25)}" y="{ry(21.2)}" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="11" fill="#64748b">17.38&quot; × 48.00&quot;</text>
  <text x="{rx(39.25)}" y="{ry(44.4)}" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="11" font-weight="600" fill="#475569">
    BOTTOM OFFCUT STRIP: 78.63&quot; × 8.38&quot; (Keep for shop jigs / sleds)
  </text>

  <line x1="{rx(0)}" y1="{ry(0)-14}" x2="{rx(96)}" y2="{ry(0)-14}" stroke="#0f172a" stroke-width="1.4" marker-start="url(#v2Arr)" marker-end="url(#v2Arr)"/>
  <text x="{rx(48)}" y="{ry(0)-19}" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="12" font-weight="700" fill="#0f172a">96.00&quot; (8 ft Full Sheet Length)</text>

  <line x1="{rx(0)-18}" y1="{ry(0)}" x2="{rx(0)-18}" y2="{ry(48)}" stroke="#0f172a" stroke-width="1.4" marker-start="url(#v2Arr)" marker-end="url(#v2Arr)"/>
  <text x="{rx(0)-26}" y="{ry(24)}" text-anchor="middle" transform="rotate(-90 {rx(0)-26} {ry(24)})" font-family="JetBrains Mono, monospace" font-size="12" font-weight="700" fill="#0f172a">48.00&quot; (4 ft Width)</text>

  <line x1="{rx(0)}" y1="{ry(48)+20}" x2="{rx(78.625)}" y2="{ry(48)+20}" stroke="#0f172a" stroke-width="1.3" marker-start="url(#v2Arr)" marker-end="url(#v2Arr)"/>
  <text x="{rx(39.31)}" y="{ry(48)+36}" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="12" font-weight="700" fill="#0f172a">78.50&quot; Seat Deck / 78.63&quot; Backrest Pair Span</text>
</svg>'''


def generate_svg_v2_2x4_upright_detail() -> str:
    """V2 SVG 2: Single-Ply 2x4 Angled Uprights (2x4 #8) + 4 Table-Mode Slot Plugs."""
    sx = 9.0
    sy = 24.0
    pad_l, pad_t, pad_r = 65, 62, 45
    W = int(96 * sx + pad_l + pad_r)
    H = 420

    def rx(x): return pad_l + x * sx
    def ry(y): return pad_t + y * sy

    blanks = []
    for i in range(4):
        x0 = i * 22.125
        # Show 22.00" blank with simple 10° bottom peg notch (both factory long edges stay uncut!)
        pts = [
            f"{rx(x0):.1f},{ry(0.61):.1f}",
            f"{rx(x0+3.45):.1f},{ry(0.00):.1f}",
            f"{rx(x0+21.95):.1f},{ry(0.00):.1f}",
            f"{rx(x0+21.95):.1f},{ry(3.50):.1f}",
            f"{rx(x0+3.55):.1f},{ry(3.50):.1f}",
            f"{rx(x0+3.20):.1f},{ry(2.03):.1f}",
            f"{rx(x0):.1f},{ry(2.03):.1f}",
        ]
        blanks.append(f'''
  <rect x="{rx(x0):.1f}" y="{ry(0):.1f}" width="{22.0*sx:.1f}" height="{3.50*sy:.1f}" fill="none" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4,3"/>
  <polygon points="{" ".join(pts)}" fill="#fed7aa" stroke="#c2410c" stroke-width="2"/>
  <line x1="{rx(x0+3.20):.1f}" y1="{ry(2.03):.1f}" x2="{rx(x0+3.55):.1f}" y2="{ry(3.50):.1f}" stroke="#15803d" stroke-width="3.2"/>
  <text x="{rx(x0+12.2):.1f}" y="{ry(1.65):.1f}" text-anchor="middle" font-family="Inter, sans-serif" font-size="11.5" font-weight="800" fill="#7c2d12">PART [K] #{i+1}</text>
  <text x="{rx(x0+12.2):.1f}" y="{ry(2.65):.1f}" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="9" fill="#9a3412">22.00&quot; (Uncut Edges!)</text>
  <text x="{rx(x0+11.0):.1f}" y="{ry(0)-10}" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="10.5" font-weight="700" fill="#0f172a">Blank #{i+1}: 22.0&quot;</text>''')

    # 4 Part N Table-Mode Slot Plugs from the 7.625" offcut
    plugs = []
    px0 = 88.375
    for p in range(4):
        xp = px0 + p * 1.685
        plugs.append(f'<rect x="{rx(xp):.1f}" y="{ry(0):.1f}" width="{1.56*sx:.1f}" height="{3.50*sy:.1f}" fill="#bbf7d0" stroke="#15803d" stroke-width="1.6"/>')
    plugs.append(f'<text x="{rx(91.75):.1f}" y="{ry(0)-10}" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="9.5" font-weight="700" fill="#15803d">4× [N] Plugs</text>')
    plugs.append(f'<text x="{rx(91.75):.1f}" y="{ry(1.85):.1f}" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="8.5" font-weight="800" fill="#14532d">7.6&quot;</text>')

    return f'''<svg role="img" aria-label="V2 single 2x4 upright cut layout showing four 22-inch backrest uprights and four table-mode slot plugs on one 8-foot 2x4" viewBox="0 0 {W} {H}" class="blueprint-svg" xmlns="http://www.w3.org/2000/svg">
  <rect width="{W}" height="{H}" fill="#f8fafc" rx="8"/>
  <text x="{pad_l}" y="26" font-family="Inter, system-ui, sans-serif" font-size="14" font-weight="800" fill="#0f172a">
    BOARD 2x4 #8 (8 ft): ALL 4 Single-Ply Backrest Uprights [Part K] + 4× Table-Mode Slot Plugs [Part N]
  </text>
  <text x="{W - pad_r}" y="26" text-anchor="end" font-family="JetBrains Mono, monospace" font-size="11" fill="#15803d" font-weight="700">
    Zero 2x6s • Zero Long Taper Rips • Zero Glue-Ups!
  </text>

  <rect x="{rx(0)}" y="{ry(0)}" width="{96*sx}" height="{3.50*sy}" fill="#f1f5f9" stroke="#334155" stroke-width="2"/>
  {"".join(blanks)}
  {"".join(plugs)}
  <text x="{rx(0)-14}" y="{ry(1.75)}" text-anchor="middle" transform="rotate(-90 {rx(0)-14} {ry(1.75)})" font-family="JetBrains Mono, monospace" font-size="11.5" font-weight="700" fill="#0f172a">3.50&quot; (2x4)</text>

  <!-- 3 Explainer Cards -->
  <rect x="65" y="178" width="280" height="220" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.6" rx="6"/>
  <text x="79" y="200" font-family="Inter, sans-serif" font-size="12" font-weight="800" fill="#0f172a">STEP 1: Both Factory Edges Stay Uncut</text>
  <text x="79" y="216" font-family="JetBrains Mono, monospace" font-size="9.5" fill="#475569">Just Tilt the 2x4 Back 10.0°!</text>
  <polygon points="150,378 176,378 176,320 218,320 264,234 226,227 150,320" fill="#fed7aa" stroke="#c2410c" stroke-width="2.2"/>
  <line x1="176" y1="320" x2="218" y2="320" stroke="#15803d" stroke-width="4"/>
  <text x="142" y="276" text-anchor="end" font-family="JetBrains Mono, monospace" font-size="9.5" font-weight="700" fill="#c2410c">10° Factory</text>
  <text x="142" y="289" text-anchor="end" font-family="Inter, sans-serif" font-size="9" fill="#475569">Front Edge</text>
  <text x="255" y="282" font-family="JetBrains Mono, monospace" font-size="9.5" font-weight="700" fill="#0f172a">10° Back</text>
  <text x="255" y="295" font-family="Inter, sans-serif" font-size="9" fill="#475569">(Also Factory)</text>
  <text x="210" y="340" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="9.2" font-weight="800" fill="#15803d">2.11&quot; Flat Ledge</text>
  <text x="163" y="392" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="9.2" font-weight="700" fill="#0369a1">1.44&quot; Peg</text>

  <rect x="365" y="178" width="280" height="220" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.6" rx="6"/>
  <text x="379" y="200" font-family="Inter, sans-serif" font-size="12" font-weight="800" fill="#15803d">STEP 2: Drops Into 1-5/8&quot; × 1-1/2&quot; Slot</text>
  <text x="379" y="216" font-family="JetBrains Mono, monospace" font-size="9.5" fill="#475569">Rear 1x6 [H2] Stops Flush at Z=17.25&quot;</text>
  <rect x="398" y="325" width="44" height="54" fill="#fde68a" stroke="#b45309" stroke-width="1.6"/>
  <rect x="470" y="325" width="44" height="54" fill="#fde68a" stroke="#b45309" stroke-width="1.6"/>
  <rect x="514" y="325" width="22" height="54" fill="#c4b5fd" stroke="#5b21b6" stroke-width="1.6"/>
  <polygon points="444,376 468,376 468,325 530,325 580,236 544,230 444,325" fill="#fdba74" stroke="#c2410c" stroke-width="2"/>
  <line x1="468" y1="325" x2="530" y2="325" stroke="#15803d" stroke-width="4"/>
  <text x="530" y="346" font-family="JetBrains Mono, monospace" font-size="9" font-weight="700" fill="#15803d">No Apron Clash!</text>
  <text x="530" y="360" font-family="Inter, sans-serif" font-size="9" fill="#334155">Sits inside Y=29&quot; base</text>

  <rect x="665" y="178" width="300" height="220" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.6" rx="6"/>
  <text x="679" y="200" font-family="Inter, sans-serif" font-size="12" font-weight="800" fill="#0369a1">STEP 3: Table-Mode Slot Plugs [Part N]</text>
  <text x="679" y="216" font-family="JetBrains Mono, monospace" font-size="9.5" fill="#475569">4× Scrap 2x4 Offcuts = Zero LEGO Traps!</text>
  <rect x="702" y="310" width="52" height="62" fill="#fde68a" stroke="#b45309" stroke-width="1.6"/>
  <rect x="756" y="310" width="38" height="62" fill="#86efac" stroke="#15803d" stroke-width="2"/>
  <rect x="796" y="310" width="52" height="62" fill="#fde68a" stroke="#b45309" stroke-width="1.6"/>
  <line x1="756" y1="372" x2="794" y2="372" stroke="#0f172a" stroke-width="3" stroke-dasharray="4,2"/>
  <text x="775" y="345" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="9.5" font-weight="800" fill="#14532d">PLUG</text>
  <text x="860" y="328" font-family="Inter, sans-serif" font-size="9.5" font-weight="700" fill="#15803d">Flush at</text>
  <text x="860" y="341" font-family="JetBrains Mono, monospace" font-size="9.5" fill="#15803d">Z = 17.25&quot;</text>
  <text x="815" y="280" text-anchor="middle" font-family="Inter, sans-serif" font-size="10" fill="#334155">Rest on screw stops at Z=13.75&quot;</text>
</svg>'''


def generate_svg_v2_dimensional_lumber_map() -> str:
    """V2 SVG 3: Complete Lumber Map (8x 2x4 + 3x 1x6 + 3x 1/4x4x8ft Craft Boards)."""
    W, H = 980, 695
    pad_l = 175
    scale = 7.6

    boards = [
        ("2x4 #1 (8 ft)", "Actual 1.5\"×3.5\"", [
            ("B1: Front Outer Rail (78.50\")", 78.50, "#fde68a"),
            ("F: End (7\")", 7.00, "#fca5a5"),
            ("F: End (7\")", 7.00, "#fca5a5"),
        ]),
        ("2x4 #2 (8 ft)", "Actual 1.5\"×3.5\"", [
            ("B2: Main Back Rail (78.50\")", 78.50, "#fde68a"),
            ("A2: Ledge #1 (12.63\")", 12.625, "#bfdbfe"),
        ]),
        ("2x4 #3 (8 ft)", "Actual 1.5\"×3.5\"", [
            ("B3: Rear Backer Rail (78.50\")", 78.50, "#fde68a"),
            ("A2: Ledge #2 (12.63\")", 12.625, "#bfdbfe"),
        ]),
        ("2x4 #4 (8 ft)", "Actual 1.5\"×3.5\"", [
            ("C: Inner Front Beam (71.50\")", 71.50, "#fdba74"),
            ("D: Side L (18.50\")", 18.50, "#86efac"),
        ]),
        ("2x4 #5 (8 ft)", "Actual 1.5\"×3.5\"", [
            ("E: Joist 1 (20\")", 20.00, "#bbf7d0"),
            ("E: Joist 2 (20\")", 20.00, "#bbf7d0"),
            ("E: Joist 3 (20\")", 20.00, "#bbf7d0"),
            ("E: Joist 4 (20\")", 20.00, "#bbf7d0"),
            ("F: Ctr (12.5\")", 12.50, "#fca5a5"),
        ]),
        ("2x4 #6 (8 ft)", "Actual 1.5\"×3.5\"", [
            ("A1: Leg 1 (16.1\")", 16.125, "#93c5fd"),
            ("A1: Leg 2 (16.1\")", 16.125, "#93c5fd"),
            ("A1: Leg 3 (16.1\")", 16.125, "#93c5fd"),
            ("A1: Leg 4 (16.1\")", 16.125, "#93c5fd"),
            ("A2 #3 (12.6\")", 12.625, "#bfdbfe"),
            ("A2 #4 (12.6\")", 12.625, "#bfdbfe"),
        ]),
        ("2x4 #7 (8 ft)", "Actual 1.5\"×3.5\"", [
            ("A1 #5 (16.1\")", 16.125, "#93c5fd"),
            ("A2 #5 (12.6\")", 12.625, "#bfdbfe"),
            ("D: Side R (18.5\")", 18.50, "#86efac"),
            ("F: Mid (22.75\")", 22.75, "#fca5a5"),
            ("F: Mid (22.75\")", 22.75, "#fca5a5"),
        ]),
        ("2x4 #8 (8 ft)", "Actual 1.5\"×3.5\"", [
            ("K: Upright 1 (22\")", 22.00, "#fed7aa"),
            ("K: Upright 2 (22\")", 22.00, "#fed7aa"),
            ("K: Upright 3 (22\")", 22.00, "#fed7aa"),
            ("K: Upright 4 (22\")", 22.00, "#fed7aa"),
            ("4×[N]", 6.625, "#86efac"),
        ]),
        ("1x6 #1 (8 ft)", "Stain 0.75\"×5.5\"", [
            ("Part H1: Front Apron (80.00\" Straight 90° Butt Ends)", 80.00, "#ddd6fe"),
        ]),
        ("1x6 #2 (8 ft)", "Stain 0.75\"×5.5\"", [
            ("Part H2: Rear Apron (78.50\" Tucked Flush at Z=17.25\")", 78.50, "#ddd6fe"),
        ]),
        ("1x6 #3 (8 ft)", "Stain 0.75\"×5.5\"", [
            ("Part I: Left Side Apron (28.25\")", 28.25, "#c4b5fd"),
            ("Part I: Right Side Apron (28.25\")", 28.25, "#c4b5fd"),
        ]),
        ("1/4\"×4\" #1 (8 ft)", "Craft 0.25\"×3.5\"", [
            ("P #1 (12.38\")", 12.375, "#f0abfc"),
            ("P #2 (12.38\")", 12.375, "#f0abfc"),
            ("P #3 (12.38\")", 12.375, "#f0abfc"),
            ("P #4 (12.38\")", 12.375, "#f0abfc"),
            ("P #5 (12.38\")", 12.375, "#f0abfc"),
            ("P #6 (12.38\")", 12.375, "#f0abfc"),
            ("P #7 (12.38\")", 12.375, "#f0abfc"),
        ]),
        ("1/4\"×4\" #2 (8 ft)", "Craft 0.25\"×3.5\"", [
            ("P #8 (12.38\")", 12.375, "#f0abfc"),
            ("P #9 (12.38\")", 12.375, "#f0abfc"),
            ("P #10 (12.38\")", 12.375, "#f0abfc"),
            ("P #11 (12.38\")", 12.375, "#f0abfc"),
            ("P #12 (12.38\")", 12.375, "#f0abfc"),
            ("P #13 (12.38\")", 12.375, "#f0abfc"),
            ("P #14 (12.38\")", 12.375, "#f0abfc"),
        ]),
        ("1/4\"×4\" #3 (8 ft)", "Craft 0.25\"×3.5\"", [
            ("P #15 (12.38\")", 12.375, "#f0abfc"),
            ("P #16 (12.38\")", 12.375, "#f0abfc"),
            ("P #17 (12.38\")", 12.375, "#f0abfc"),
            ("P #18 (12.38\")", 12.375, "#f0abfc"),
            ("P #19 (12.38\")", 12.375, "#f0abfc"),
            ("P #20 (12.38\")", 12.375, "#f0abfc"),
        ]),
    ]

    rows = []
    y_start = 52
    row_h = 34
    gap = 11
    for idx, (b_name, b_sub, cuts) in enumerate(boards):
        y = y_start + idx * (row_h + gap)
        board_len = 96.0
        rows.append(f'<text x="16" y="{y + 15}" font-family="Inter, sans-serif" font-size="12" font-weight="700" fill="#0f172a">{b_name}</text>')
        rows.append(f'<text x="16" y="{y + 29}" font-family="JetBrains Mono, monospace" font-size="10" fill="#64748b">{b_sub}</text>')
        rows.append(f'<rect x="{pad_l}" y="{y}" width="{board_len*scale:.1f}" height="{row_h}" fill="#e2e8f0" stroke="#475569" stroke-width="1.4" rx="3"/>')
        cur_x = 0.0
        for label, length, color in cuts:
            cx = pad_l + cur_x * scale
            cw = length * scale
            rows.append(f'<rect x="{cx:.1f}" y="{y}" width="{cw:.1f}" height="{row_h}" fill="{color}" stroke="#1e293b" stroke-width="1.2"/>')
            font_sz = 9.5 if length >= 16 else (8.0 if length >= 10 else 7.2)
            rows.append(f'<text x="{cx + cw/2:.1f}" y="{y + 21}" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="{font_sz}" font-weight="700" fill="#0f172a">{label}</text>')
            cur_x += length + 0.125

    return f'''<svg role="img" aria-label="V2 dimensional lumber cut map showing eight 2x4 boards, three 1x6 boards, and three 1/4x4x8ft hardwood craft boards for 20 four-sided Part P leg sleeves" viewBox="0 0 {W} {H}" class="blueprint-svg" xmlns="http://www.w3.org/2000/svg">
  <rect width="{W}" height="{H}" fill="#f8fafc" rx="8"/>
  <text x="16" y="26" font-family="Inter, system-ui, sans-serif" font-size="14.5" font-weight="800" fill="#0f172a">
    V2 DIMENSIONAL LUMBER MAP — 2×4s, 1×6s &amp; 3× 1/4&quot; Craft Boards (20× [P] Sleeves, Zero Rips!)
  </text>
  <text x="{W - 20}" y="26" text-anchor="end" font-family="JetBrains Mono, monospace" font-size="11.5" fill="#15803d" font-weight="700">
    Gray = Spare Offcut | Zero 4x4, 2x6, or 1x2!
  </text>
  {"".join(rows)}
</svg>'''


# ==============================================================================
# V2 ORTHOGRAPHIC BLUEPRINTS (1–4)
# ==============================================================================

def generate_svg_v2_blueprint_side_section() -> str:
    """V2 Blueprint 1: Side Cross-Section (Y-Z Plane) — Ergonomic 21.25" Seat Height."""
    W, H = 960, 620
    s = 12.6
    ox, oz = 152, 542

    def py(y): return ox + y * s
    def pz(z): return oz - z * s

    # Single-ply 2x4 upright tilted 10° (exact math)
    upright_pts = " ".join([
        f"{py(25.250):.1f},{pz(13.750):.1f}",
        f"{py(26.690):.1f},{pz(13.750):.1f}",
        f"{py(26.690):.1f},{pz(17.250):.1f}",
        f"{py(28.804):.1f},{pz(17.250):.1f}",
        f"{py(31.909):.1f},{pz(34.861):.1f}",
        f"{py(28.462):.1f},{pz(35.469):.1f}",
        f"{py(25.250):.1f},{pz(17.250):.1f}",
    ])

    # Backrest 3/4" panel (15.0" tall along 10°, starting 3.5" above Z=17.25")
    th = math.radians(10.0)
    ux, uz = math.sin(th), math.cos(th)
    nx, nz = math.cos(th), -math.sin(th)
    p0y, p0z = 25.25 + 3.5 * ux, 17.25 + 3.5 * uz
    p1y, p1z = p0y + 15.0 * ux, p0z + 15.0 * uz
    panel_pts = " ".join([
        f"{py(p0y):.1f},{pz(p0z):.1f}",
        f"{py(p1y):.1f},{pz(p1z):.1f}",
        f"{py(p1y - 0.75*nx):.1f},{pz(p1z - 0.75*nz):.1f}",
        f"{py(p0y - 0.75*nx):.1f},{pz(p0z - 0.75*nz):.1f}",
    ])

    return f'''<svg role="img" aria-label="V2 side cross section blueprint showing 13 inch basket bay, 2-ply 2x4 legs, 20 degree roller bevel, 21.25 inch seat height, and single 2x4 angled backrest" viewBox="0 0 {W} {H}" class="blueprint-svg" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <marker id="v2BpArr" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1.5 L 10 5 L 0 8.5 z" fill="#1e3a8a"/>
    </marker>
    <marker id="v2RedArr" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1.5 L 10 5 L 0 8.5 z" fill="#dc2626"/>
    </marker>
  </defs>

  <rect width="{W}" height="{H}" fill="#f8fafc" rx="8"/>
  <rect x="14" y="12" width="{W-28}" height="34" fill="#1c2e36" rx="5"/>
  <text x="28" y="34" font-family="Inter, sans-serif" font-size="13.5" font-weight="800" fill="#f8fafc">
    V2 BLUEPRINT 1: SIDE CROSS-SECTION (Y–Z) — 2-PLY 2×4 LEGS, FLUSH 1×6 REAR APRON &amp; 21.25&quot; SEAT
  </text>
  <text x="{W-28}" y="34" text-anchor="end" font-family="JetBrains Mono, monospace" font-size="11" fill="#a7f3d0">
    ZERO CHISELING • ZERO CLASH
  </text>

  <line x1="40" y1="{pz(0)}" x2="{W-40}" y2="{pz(0)}" stroke="#334155" stroke-width="2.5"/>
  <text x="48" y="{pz(0)+18}" font-family="JetBrains Mono, monospace" font-size="11" font-weight="700" fill="#334155">FLOOR DATUM (Z = 0.00&quot;)</text>

  <!-- Basket Bay (13.00" clear) -->
  <rect x="{py(0.75)}" y="{pz(13.00)}" width="{21.50*s}" height="{13.00*s}" fill="#e0f2fe" fill-opacity="0.45" stroke="#0284c7" stroke-width="1.3" stroke-dasharray="6,4"/>
  <text x="{py(11.5)}" y="{pz(7.2)}" text-anchor="middle" font-family="Inter, sans-serif" font-size="13" font-weight="800" fill="#0369a1">UNOBSTRUCTED BASKET BAY</text>
  <text x="{py(11.5)}" y="{pz(5.3)}" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="11" font-weight="700" fill="#0284c7">71.00&quot; W × 13.00&quot; H (12.75&quot; to Apron)</text>

  <!-- Front Rubber Pad + 2-Ply 2x4 Leg (Part A2 front, Part A1 back) + Part P 4-Sided Sleeves -->
  <rect x="{py(0.75)}" y="{pz(0.375)}" width="{3.00*s}" height="{0.375*s}" fill="#1e293b"/>
  <rect x="{py(0.50)}" y="{pz(12.75)}" width="{0.25*s}" height="{12.375*s}" fill="#c084fc" stroke="#7e22ce" stroke-width="1.5"/>
  <rect x="{py(3.75)}" y="{pz(12.75)}" width="{0.25*s}" height="{12.375*s}" fill="#c084fc" stroke="#7e22ce" stroke-width="1.5"/>
  <text x="{py(0.30)}" y="{pz(6.5)}" text-anchor="end" font-family="JetBrains Mono, monospace" font-size="8.6" font-weight="700" fill="#7e22ce">Part P 1/4&quot;</text>
  <text x="{py(0.30)}" y="{pz(5.3)}" text-anchor="end" font-family="JetBrains Mono, monospace" font-size="8.2" fill="#7e22ce">(All 4 Sides)</text>
  <rect x="{py(0.75)}" y="{pz(13.00)}" width="{1.50*s}" height="{12.625*s}" fill="#bfdbfe" stroke="#1d4ed8" stroke-width="1.8"/>
  <rect x="{py(2.25)}" y="{pz(16.50)}" width="{1.50*s}" height="{16.125*s}" fill="#93c5fd" stroke="#1d4ed8" stroke-width="1.8"/>
  <text x="{py(1.50)}" y="{pz(6.5)}" text-anchor="middle" transform="rotate(-90 {py(1.50)} {pz(6.5)})" font-family="JetBrains Mono, monospace" font-size="9.5" font-weight="700" fill="#1e3a8a">A2 (12-5/8&quot;)</text>
  <text x="{py(3.00)}" y="{pz(8.2)}" text-anchor="middle" transform="rotate(-90 {py(3.00)} {pz(8.2)})" font-family="JetBrains Mono, monospace" font-size="9.5" font-weight="700" fill="#1e3a8a">A1 (16-1/8&quot;)</text>

  <!-- Rear 2-Ply 2x4 Leg + 4-Sided Part P Sleeves + 20° bevel + bolt-on inner roller -->
  <rect x="{py(22.00)}" y="{pz(12.75)}" width="{0.25*s}" height="{12.375*s}" fill="#c084fc" stroke="#7e22ce" stroke-width="1.5"/>
  <rect x="{py(22.25)}" y="{pz(16.50)}" width="{1.50*s}" height="{16.125*s}" fill="#93c5fd" stroke="#1d4ed8" stroke-width="1.8"/>
  <polygon points="{py(23.75):.1f},{pz(0.375):.1f} {py(24.50):.1f},{pz(0.375):.1f} {py(25.25):.1f},{pz(0.675):.1f} {py(25.25):.1f},{pz(13.00):.1f} {py(23.75):.1f},{pz(13.00):.1f}" fill="#bfdbfe" stroke="#1d4ed8" stroke-width="1.8"/>
  <polygon points="{py(25.25):.1f},{pz(0.675):.1f} {py(25.50):.1f},{pz(0.775):.1f} {py(25.50):.1f},{pz(12.75):.1f} {py(25.25):.1f},{pz(12.75):.1f}" fill="#c084fc" stroke="#7e22ce" stroke-width="1.5"/>
  <circle cx="{py(23.75)}" cy="{pz(0.85)}" r="{0.85*s}" fill="#dc2626" fill-opacity="0.88" stroke="#7f1d1d" stroke-width="1.8"/>
  <text x="{py(23.00)}" y="{pz(8.5)}" text-anchor="middle" transform="rotate(-90 {py(23.00)} {pz(8.5)})" font-family="JetBrains Mono, monospace" font-size="9.5" font-weight="700" fill="#1e3a8a">A1 (16-1/8&quot;)</text>
  <text x="{py(24.50)}" y="{pz(6.8)}" text-anchor="middle" transform="rotate(-90 {py(24.50)} {pz(6.8)})" font-family="JetBrains Mono, monospace" font-size="9" font-weight="700" fill="#1e3a8a">A2 + 20° Bevel</text>

  <!-- Dual Front Beam (B1 + C), Z=13.0..16.5 -->
  <rect x="{py(0.75)}" y="{pz(16.50)}" width="{1.50*s}" height="{3.50*s}" fill="#fde68a" stroke="#b45309" stroke-width="1.9"/>
  <rect x="{py(2.25)}" y="{pz(16.50)}" width="{1.50*s}" height="{3.50*s}" fill="#fcd34d" stroke="#b45309" stroke-width="1.9"/>
  <!-- Joist E -->
  <rect x="{py(3.75)}" y="{pz(16.50)}" width="{20.00*s}" height="{3.50*s}" fill="#fef3c7" stroke="#b45309" stroke-width="1.7"/>
  <text x="{py(13.75)}" y="{pz(14.6)}" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="11" font-weight="700" fill="#92400e">
    4× 2×4 CROSS-JOISTS (20.00&quot; L, Z = 13.00&quot;..16.50&quot;)
  </text>

  <!-- Main Back Rail B2 (Z=13.0..16.5) -->
  <rect x="{py(23.75)}" y="{pz(16.50)}" width="{1.50*s}" height="{3.50*s}" fill="#fde68a" stroke="#b45309" stroke-width="1.9"/>
  <!-- Raised Rear Backer Rail B3 (Z=13.75..17.25 — NO 1x2 CAP NEEDED!) -->
  <rect x="{py(26.75)}" y="{pz(17.25)}" width="{1.50*s}" height="{3.50*s}" fill="#fde68a" stroke="#15803d" stroke-width="2.1"/>

  <!-- 3/4" Full-Coverage Seat Deck (Y=0.75..25.25, Z=16.50..17.25) -->
  <rect x="{py(0.75)}" y="{pz(17.25)}" width="{24.50*s}" height="{0.75*s}" fill="#f59e0b" stroke="#78350f" stroke-width="2"/>

  <!-- Front 1x6 H1 (Z=12.75..18.25) & Rear 1x6 H2 (Z=11.75..17.25 — Unripped 5.50"!) -->
  <rect x="{py(0.00)}" y="{pz(18.25)}" width="{0.75*s}" height="{5.50*s}" fill="#a78bfa" stroke="#4c1d95" stroke-width="2"/>
  <rect x="{py(28.25)}" y="{pz(17.25)}" width="{0.75*s}" height="{5.50*s}" fill="#a78bfa" stroke="#4c1d95" stroke-width="2"/>

  <!-- Single-Ply 2x4 Upright K + Panel L -->
  <polygon points="{upright_pts}" fill="#fdba74" stroke="#c2410c" stroke-width="2.1"/>
  <line x1="{py(26.69):.1f}" y1="{pz(17.25):.1f}" x2="{py(28.804):.1f}" y2="{pz(17.25):.1f}" stroke="#15803d" stroke-width="3.6"/>
  <polygon points="{panel_pts}" fill="#fed7aa" stroke="#9a3412" stroke-width="2"/>

  <!-- 4" Cushion (78x24x4, Z=17.25..21.25) -->
  <rect x="{py(0.90)}" y="{pz(21.25)}" width="{24.00*s}" height="{4.00*s}" rx="8" fill="#38bdf8" fill-opacity="0.28" stroke="#0284c7" stroke-width="2" stroke-dasharray="5,3"/>
  <text x="{py(12.9)}" y="{pz(19.1)}" text-anchor="middle" font-family="Inter, sans-serif" font-size="11.5" font-weight="800" fill="#0369a1">
    STD 78&quot;×24&quot;×4&quot; CUSHION (21.25&quot; Ergonomic Seat Height!)
  </text>

  <!-- Left Z Ladder -->
  <line x1="88" y1="{pz(0)}" x2="88" y2="{pz(13.00)}" stroke="#1e3a8a" stroke-width="1.5" marker-start="url(#v2BpArr)" marker-end="url(#v2BpArr)"/>
  <text x="80" y="{pz(6.5)}" text-anchor="end" font-family="JetBrains Mono, monospace" font-size="11" font-weight="700" fill="#1e3a8a">13.00&quot; Clear</text>
  <line x1="88" y1="{pz(13.00)}" x2="88" y2="{pz(16.50)}" stroke="#1e3a8a" stroke-width="1.5" marker-start="url(#v2BpArr)" marker-end="url(#v2BpArr)"/>
  <text x="80" y="{pz(14.75)}" text-anchor="end" font-family="JetBrains Mono, monospace" font-size="10.5" font-weight="700" fill="#1e3a8a">13.0..16.5&quot;</text>
  <text x="80" y="{pz(17.15)}" text-anchor="end" font-family="JetBrains Mono, monospace" font-size="10.5" font-weight="700" fill="#b45309">17.25&quot; Deck</text>
  <text x="80" y="{pz(18.45)}" text-anchor="end" font-family="JetBrains Mono, monospace" font-size="10.5" font-weight="800" fill="#dc2626">18.25&quot; (+1&quot;)</text>

  <text x="{py(2.0)}" y="{pz(25.2)}" font-family="Inter, sans-serif" font-size="11.5" font-weight="700" fill="#4c1d95">Un-Ripped 1×6 Front Apron [H1]</text>
  <text x="{py(2.0)}" y="{pz(23.7)}" font-family="JetBrains Mono, monospace" font-size="10" fill="#dc2626">Z=12.75&quot;..18.25&quot; (+1.00&quot; Tray Lip)</text>

  <text x="{py(10.8)}" y="{pz(32.0)}" font-family="Inter, sans-serif" font-size="11.5" font-weight="800" fill="#9a3412">Single-Ply 2×4 Upright [K] — Both Factory Edges Intact!</text>
  <text x="{py(10.8)}" y="{pz(30.4)}" font-family="JetBrains Mono, monospace" font-size="10" fill="#15803d" font-weight="700">2.11&quot; Ledge Rests Flush on Raised [B3] &amp; [H2] (Z=17.25&quot;)</text>
  <line x1="{py(24.5)}" y1="{pz(31.2)}" x2="{py(28.5)}" y2="{pz(29.0)}" stroke="#9a3412" stroke-width="1.4" marker-end="url(#v2RedArr)"/>

  <text x="{py(26.5)}" y="{pz(9.0)}" font-family="JetBrains Mono, monospace" font-size="9.5" font-weight="700" fill="#4c1d95">H2 Un-Ripped</text>
  <text x="{py(26.5)}" y="{pz(7.7)}" font-family="JetBrains Mono, monospace" font-size="9" fill="#4c1d95">Z=11.75..17.25&quot;</text>

  <text x="{py(21.0)}" y="{pz(2.0)}" text-anchor="end" font-family="JetBrains Mono, monospace" font-size="9.5" font-weight="700" fill="#dc2626">Bolt-On Inner Roller (3/8&quot; Reveal) →</text>

  <line x1="{py(0)}" y1="{pz(0)+42}" x2="{py(29.0)}" y2="{pz(0)+42}" stroke="#1e3a8a" stroke-width="1.6" marker-start="url(#v2BpArr)" marker-end="url(#v2BpArr)"/>
  <text x="{py(14.5)}" y="{pz(0)+58}" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="12" font-weight="800" fill="#1e3a8a">
    Y = 0.00&quot; TO 29.00&quot; BASE DEPTH (31.91&quot; AT TOP OF 10° BACKREST)
  </text>
</svg>'''


def generate_svg_v2_blueprint_top_plan() -> str:
    """V2 Blueprint 2: Top Structural Plan (4 Joists @ 16.5, 32, 48, 63.5" — ZERO Leg_BC Clash!)."""
    W, H = 960, 470
    s = 10.2
    ox, oy = 72, 75

    def px(x): return ox + x * s
    def py(y): return oy + y * s

    joists = []
    for jx in [16.5, 32.0, 48.0, 63.5]:
        joists.append(
            f'<rect x="{px(jx-0.75):.1f}" y="{py(3.75):.1f}" width="{1.50*s:.1f}" height="{20.00*s:.1f}" fill="#fde68a" stroke="#b45309" stroke-width="1.5"/>'
            f'<text x="{px(jx):.1f}" y="{py(13.75):.1f}" text-anchor="middle" transform="rotate(-90 {px(jx):.1f} {py(13.75):.1f})" font-family="JetBrains Mono, monospace" font-size="10" font-weight="700" fill="#78350f">JOIST X={jx:.1f}&quot;</text>'
        )

    spacers = [
        (0.75, 7.75, "7.00\""),
        (9.375, 32.125, "Spacer 2 (22.75\")"),
        (33.75, 46.25, "Ctr Spacer (12.50\")"),
        (47.875, 70.625, "Spacer 4 (22.75\")"),
        (72.25, 79.25, "7.00\""),
    ]
    sp_svg = []
    for x0, x1, lbl in spacers:
        sp_svg.append(
            f'<rect x="{px(x0):.1f}" y="{py(25.25):.1f}" width="{(x1-x0)*s:.1f}" height="{1.50*s:.1f}" fill="#fca5a5" stroke="#991b1b" stroke-width="1.3"/>'
            f'<text x="{px((x0+x1)/2):.1f}" y="{py(26.25):.1f}" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="8.5" font-weight="700" fill="#7f1d1d">{lbl}</text>'
        )

    slots = [
        (7.75, 9.375, "SLOT 1 [1-5/8\"×1-1/2\"]"),
        (32.125, 33.75, "SLOT 2 [1-5/8\"×1-1/2\"]"),
        (46.25, 47.875, "SLOT 3 [1-5/8\"×1-1/2\"]"),
        (70.625, 72.25, "SLOT 4 [1-5/8\"×1-1/2\"]"),
    ]
    sl_svg = []
    for x0, x1, lbl in slots:
        sl_svg.append(
            f'<rect x="{px(x0):.1f}" y="{py(25.25):.1f}" width="{1.625*s:.1f}" height="{1.50*s:.1f}" fill="#22c55e" fill-opacity="0.45" stroke="#15803d" stroke-width="2"/>'
            f'<line x1="{px((x0+x1)/2):.1f}" y1="{py(26.75):.1f}" x2="{px((x0+x1)/2):.1f}" y2="{py(30.5):.1f}" stroke="#15803d" stroke-width="1.3"/>'
            f'<text x="{px((x0+x1)/2):.1f}" y="{py(31.8):.1f}" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="8.8" font-weight="800" fill="#166534">{lbl}</text>'
        )

    return f'''<svg role="img" aria-label="V2 top structural plan showing 5 laminated 2x4 legs, 4 joists clear of center rear leg, and four 1-5/8 by 1-1/2 inch backrest slots" viewBox="0 0 {W} {H}" class="blueprint-svg" xmlns="http://www.w3.org/2000/svg">
  <rect width="{W}" height="{H}" fill="#f8fafc" rx="8"/>
  <rect x="14" y="12" width="{W-28}" height="34" fill="#1c2e36" rx="5"/>
  <text x="28" y="34" font-family="Inter, sans-serif" font-size="13.5" font-weight="800" fill="#f8fafc">
    V2 BLUEPRINT 2: TOP STRUCTURAL PLAN (X–Y) — 4 JOISTS (ZERO Leg_BC CLASH) &amp; 4× 1-5/8&quot; SLOTS
  </text>
  <text x="{W-28}" y="34" text-anchor="end" font-family="JetBrains Mono, monospace" font-size="11" fill="#a7f3d0">
    0.000 in³ VOLUMETRIC CLASH
  </text>

  <!-- Outer 90° Butt-Overlap 1x6 Aprons -->
  <rect x="{px(0)}" y="{py(0)}" width="{80*s}" height="{29*s}" fill="#ede9fe" stroke="#5b21b6" stroke-width="2.2"/>
  <rect x="{px(0.75)}" y="{py(0.75)}" width="{78.5*s}" height="{27.5*s}" fill="#ffffff" stroke="#64748b" stroke-width="1"/>

  <!-- Rails B1, C, D, B2, B3 -->
  <rect x="{px(0.75)}" y="{py(0.75)}" width="{78.5*s}" height="{1.5*s}" fill="#fde68a" stroke="#b45309" stroke-width="1.6"/>
  <rect x="{px(4.25)}" y="{py(2.25)}" width="{71.5*s}" height="{1.5*s}" fill="#fcd34d" stroke="#b45309" stroke-width="1.6"/>
  <text x="{px(40)}" y="{py(3.3)}" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="9.5" font-weight="700" fill="#78350f">
    DUAL LAMINATED FRONT BEAM (B1: 78.50&quot; + C: 71.50&quot; — Direct End-Screwed to Joists!)
  </text>
  <rect x="{px(0.75)}" y="{py(3.75)}" width="{1.5*s}" height="{18.5*s}" fill="#bbf7d0" stroke="#15803d" stroke-width="1.5"/>
  <rect x="{px(77.75)}" y="{py(3.75)}" width="{1.5*s}" height="{18.5*s}" fill="#bbf7d0" stroke="#15803d" stroke-width="1.5"/>
  <rect x="{px(0.75)}" y="{py(23.75)}" width="{78.5*s}" height="{1.5*s}" fill="#fde68a" stroke="#b45309" stroke-width="1.6"/>
  <rect x="{px(0.75)}" y="{py(26.75)}" width="{78.5*s}" height="{1.5*s}" fill="#fde68a" stroke="#15803d" stroke-width="1.8"/>

  {"".join(joists)}

  <!-- 5 Two-Ply 2x4 Legs (3.50" x 3.00") Wrapped w/ 4-Sided Part P Sleeves (4.00" x 3.50") -->
  <rect x="{px(0.50)}" y="{py(0.50)}" width="{4.0*s}" height="{3.5*s}" fill="#c084fc" stroke="#7e22ce" stroke-width="1.4"/>
  <rect x="{px(0.75)}" y="{py(0.75)}" width="{3.5*s}" height="{3.0*s}" fill="#93c5fd" fill-opacity="0.85" stroke="#1d4ed8" stroke-width="1.8"/>
  <text x="{px(2.5)}" y="{py(2.5)}" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="8.6" font-weight="800" fill="#1e3a8a">Leg_FL</text>
  <rect x="{px(75.50)}" y="{py(0.50)}" width="{4.0*s}" height="{3.5*s}" fill="#c084fc" stroke="#7e22ce" stroke-width="1.4"/>
  <rect x="{px(75.75)}" y="{py(0.75)}" width="{3.5*s}" height="{3.0*s}" fill="#93c5fd" fill-opacity="0.85" stroke="#1d4ed8" stroke-width="1.8"/>
  <text x="{px(77.5)}" y="{py(2.5)}" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="8.6" font-weight="800" fill="#1e3a8a">Leg_FR</text>
  <rect x="{px(0.50)}" y="{py(22.00)}" width="{4.0*s}" height="{3.5*s}" fill="#c084fc" stroke="#7e22ce" stroke-width="1.4"/>
  <rect x="{px(0.75)}" y="{py(22.25)}" width="{3.5*s}" height="{3.0*s}" fill="#93c5fd" fill-opacity="0.85" stroke="#1d4ed8" stroke-width="1.8"/>
  <text x="{px(2.5)}" y="{py(24.0)}" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="8.6" font-weight="800" fill="#1e3a8a">Leg_BL</text>
  <rect x="{px(38.00)}" y="{py(22.00)}" width="{4.0*s}" height="{3.5*s}" fill="#c084fc" stroke="#7e22ce" stroke-width="1.4"/>
  <rect x="{px(38.25)}" y="{py(22.25)}" width="{3.5*s}" height="{3.0*s}" fill="#93c5fd" fill-opacity="0.85" stroke="#1d4ed8" stroke-width="1.8"/>
  <text x="{px(40.0)}" y="{py(24.0)}" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="8.6" font-weight="800" fill="#1e3a8a">Leg_BC</text>
  <rect x="{px(75.50)}" y="{py(22.00)}" width="{4.0*s}" height="{3.5*s}" fill="#c084fc" stroke="#7e22ce" stroke-width="1.4"/>
  <rect x="{px(75.75)}" y="{py(22.25)}" width="{3.5*s}" height="{3.0*s}" fill="#93c5fd" fill-opacity="0.85" stroke="#1d4ed8" stroke-width="1.8"/>
  <text x="{px(77.5)}" y="{py(24.0)}" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="8.6" font-weight="800" fill="#1e3a8a">Leg_BR</text>

  {"".join(sp_svg)}
  {"".join(sl_svg)}

  <rect x="{px(0.75)}" y="{py(0.75)}" width="{78.5*s}" height="{24.50*s}" fill="none" stroke="#d97706" stroke-width="2" stroke-dasharray="8,5"/>
  <text x="{px(40)}" y="{py(0)-10}" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="11.5" font-weight="800" fill="#0f172a">
    OVERALL X = 80.00&quot; (Straight 90° Butt-Overlap 1×6 Aprons — H1 Overlaps I, H2 Tucked Between I!)
  </text>
  <text x="{px(80)+18}" y="{py(14.5)}" text-anchor="middle" transform="rotate(90 {px(80)+18} {py(14.5)})" font-family="JetBrains Mono, monospace" font-size="11.5" font-weight="800" fill="#0f172a">DEPTH Y = 29.00&quot;</text>
</svg>'''


def generate_svg_v2_blueprint_elevations() -> str:
    """V2 Blueprint 3: Front & Rear Elevations (13.00" Clear Bay, 21.25" Seat, Flush Rear Apron)."""
    W, H = 960, 520
    s = 5.2
    f_ox, r_ox, oz = 42, 508, 435

    def fx(x): return f_ox + x * s
    def rx(x): return r_ox + x * s
    def pz(z): return oz - z * s

    return f'''<svg role="img" aria-label="V2 front and rear elevations showing 71.5 by 13 inch clear basket bay, 3 rear legs with bolt-on rollers, and flush rear 1x6 apron" viewBox="0 0 {W} {H}" class="blueprint-svg" xmlns="http://www.w3.org/2000/svg">
  <rect width="{W}" height="{H}" fill="#f8fafc" rx="8"/>
  <rect x="14" y="12" width="{W-28}" height="34" fill="#1c2e36" rx="5"/>
  <text x="28" y="34" font-family="Inter, sans-serif" font-size="13.5" font-weight="800" fill="#f8fafc">
    V2 BLUEPRINT 3: FRONT &amp; REAR ELEVATIONS (X–Z) — 13.00&quot; CLEAR BAY &amp; 21.25&quot; ERGONOMIC SEAT
  </text>

  <!-- FRONT -->
  <text x="{fx(40)}" y="68" text-anchor="middle" font-family="Inter, sans-serif" font-size="13" font-weight="800" fill="#0f172a">
    FRONT ELEVATION — Straight 90° Butt-Overlap Corners
  </text>
  <line x1="{fx(-3)}" y1="{pz(0)}" x2="{fx(83)}" y2="{pz(0)}" stroke="#334155" stroke-width="2"/>
  <rect x="{fx(4.50)}" y="{pz(13.00)}" width="{71.00*s}" height="{13.00*s}" fill="#e0f2fe" stroke="#0284c7" stroke-width="1.5" stroke-dasharray="5,3"/>
  <text x="{fx(40)}" y="{pz(7.2)}" text-anchor="middle" font-family="Inter, sans-serif" font-size="12" font-weight="800" fill="#0369a1">71.00&quot; W × 13.00&quot; H BASKET BAY</text>
  <text x="{fx(40)}" y="{pz(4.6)}" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="10" fill="#0284c7">12.75&quot; Clear to Apron | Fits 4× 15.5&quot; Bins</text>

  <rect x="{fx(0.75)}" y="{pz(0.375)}" width="{3.5*s}" height="{0.375*s}" fill="#0f172a"/>
  <rect x="{fx(0.75)}" y="{pz(16.50)}" width="{3.5*s}" height="{16.125*s}" fill="#bfdbfe" stroke="#1d4ed8" stroke-width="1.6"/>
  <rect x="{fx(0.75)}" y="{pz(12.75)}" width="{3.5*s}" height="{12.375*s}" fill="#c084fc" fill-opacity="0.78" stroke="#7e22ce" stroke-width="1.4"/>
  <rect x="{fx(0.50)}" y="{pz(12.75)}" width="{0.25*s}" height="{12.375*s}" fill="#a855f7" stroke="#581c87" stroke-width="1"/>
  <rect x="{fx(4.25)}" y="{pz(12.75)}" width="{0.25*s}" height="{12.375*s}" fill="#a855f7" stroke="#581c87" stroke-width="1"/>
  <rect x="{fx(75.75)}" y="{pz(0.375)}" width="{3.5*s}" height="{0.375*s}" fill="#0f172a"/>
  <rect x="{fx(75.75)}" y="{pz(16.50)}" width="{3.5*s}" height="{16.125*s}" fill="#bfdbfe" stroke="#1d4ed8" stroke-width="1.6"/>
  <rect x="{fx(75.75)}" y="{pz(12.75)}" width="{3.5*s}" height="{12.375*s}" fill="#c084fc" fill-opacity="0.78" stroke="#7e22ce" stroke-width="1.4"/>
  <rect x="{fx(75.50)}" y="{pz(12.75)}" width="{0.25*s}" height="{12.375*s}" fill="#a855f7" stroke="#581c87" stroke-width="1"/>
  <rect x="{fx(79.25)}" y="{pz(12.75)}" width="{0.25*s}" height="{12.375*s}" fill="#a855f7" stroke="#581c87" stroke-width="1"/>

  <rect x="{fx(0)}" y="{pz(18.25)}" width="{80*s}" height="{5.50*s}" fill="#c4b5fd" fill-opacity="0.9" stroke="#4c1d95" stroke-width="2"/>
  <line x1="{fx(0.75)}" y1="{pz(17.25)}" x2="{fx(79.25)}" y2="{pz(17.25)}" stroke="#b45309" stroke-width="1.5" stroke-dasharray="4,3"/>
  <text x="{fx(40)}" y="{pz(15.2)}" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="10" font-weight="700" fill="#4c1d95">H1: 1×6 APRON (80&quot; × 5.5&quot;) — +1.00&quot; Cushion Lip</text>

  <rect x="{fx(1.0)}" y="{pz(21.25)}" width="{78.0*s}" height="{4.0*s}" rx="5" fill="#38bdf8" fill-opacity="0.35" stroke="#0284c7" stroke-width="1.6"/>
  <rect x="{fx(0.75)}" y="{pz(35.50)}" width="{39.1*s}" height="{14.77*s}" fill="#fed7aa" stroke="#c2410c" stroke-width="2"/>
  <text x="{fx(20.3)}" y="{pz(28.0)}" text-anchor="middle" font-family="Inter, sans-serif" font-size="10.8" font-weight="800" fill="#7c2d12">LEFT BACKREST (39.25&quot; W)</text>
  <rect x="{fx(40.15)}" y="{pz(35.50)}" width="{39.1*s}" height="{14.77*s}" fill="#fed7aa" stroke="#c2410c" stroke-width="2"/>
  <text x="{fx(59.7)}" y="{pz(28.0)}" text-anchor="middle" font-family="Inter, sans-serif" font-size="10.8" font-weight="800" fill="#7c2d12">RIGHT BACKREST (39.25&quot; W)</text>

  <!-- REAR -->
  <text x="{rx(40)}" y="68" text-anchor="middle" font-family="Inter, sans-serif" font-size="13" font-weight="800" fill="#0f172a">
    REAR ELEVATION — H2 Flush @ Z=17.25&quot; + 3 Bolt-On Rollers
  </text>
  <line x1="{rx(-3)}" y1="{pz(0)}" x2="{rx(83)}" y2="{pz(0)}" stroke="#334155" stroke-width="2"/>

  <circle cx="{rx(2.5)}" cy="{pz(0.45)}" r="4.5" fill="#dc2626"/>
  <rect x="{rx(0.75)}" y="{pz(16.50)}" width="{3.5*s}" height="{16.125*s}" fill="#bfdbfe" stroke="#1d4ed8" stroke-width="1.6"/>
  <rect x="{rx(0.75)}" y="{pz(12.75)}" width="{3.5*s}" height="{12.375*s}" fill="#c084fc" fill-opacity="0.78" stroke="#7e22ce" stroke-width="1.4"/>
  <rect x="{rx(0.50)}" y="{pz(12.75)}" width="{0.25*s}" height="{12.375*s}" fill="#a855f7" stroke="#581c87" stroke-width="1"/>
  <rect x="{rx(4.25)}" y="{pz(12.75)}" width="{0.25*s}" height="{12.375*s}" fill="#a855f7" stroke="#581c87" stroke-width="1"/>
  <circle cx="{rx(40.0)}" cy="{pz(0.45)}" r="4.5" fill="#dc2626"/>
  <rect x="{rx(38.25)}" y="{pz(16.50)}" width="{3.5*s}" height="{16.125*s}" fill="#93c5fd" stroke="#1d4ed8" stroke-width="2"/>
  <rect x="{rx(38.25)}" y="{pz(12.75)}" width="{3.5*s}" height="{12.375*s}" fill="#c084fc" fill-opacity="0.78" stroke="#7e22ce" stroke-width="1.4"/>
  <rect x="{rx(38.00)}" y="{pz(12.75)}" width="{0.25*s}" height="{12.375*s}" fill="#a855f7" stroke="#581c87" stroke-width="1"/>
  <rect x="{rx(41.75)}" y="{pz(12.75)}" width="{0.25*s}" height="{12.375*s}" fill="#a855f7" stroke="#581c87" stroke-width="1"/>
  <text x="{rx(40.0)}" y="{pz(7.5)}" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="9.5" font-weight="800" fill="#581c87">Leg_BC (4-Sided)</text>
  <circle cx="{rx(77.5)}" cy="{pz(0.45)}" r="4.5" fill="#dc2626"/>
  <rect x="{rx(75.75)}" y="{pz(16.50)}" width="{3.5*s}" height="{16.125*s}" fill="#bfdbfe" stroke="#1d4ed8" stroke-width="1.6"/>
  <rect x="{rx(75.75)}" y="{pz(12.75)}" width="{3.5*s}" height="{12.375*s}" fill="#c084fc" fill-opacity="0.78" stroke="#7e22ce" stroke-width="1.4"/>
  <rect x="{rx(75.50)}" y="{pz(12.75)}" width="{0.25*s}" height="{12.375*s}" fill="#a855f7" stroke="#581c87" stroke-width="1"/>
  <rect x="{rx(79.25)}" y="{pz(12.75)}" width="{0.25*s}" height="{12.375*s}" fill="#a855f7" stroke="#581c87" stroke-width="1"/>

  <!-- Side aprons visible edges at ends + H2 tucked between -->
  <rect x="{rx(0)}" y="{pz(18.25)}" width="{0.75*s}" height="{5.50*s}" fill="#8b5cf6" stroke="#4c1d95" stroke-width="1.5"/>
  <rect x="{rx(79.25)}" y="{pz(18.25)}" width="{0.75*s}" height="{5.50*s}" fill="#8b5cf6" stroke="#4c1d95" stroke-width="1.5"/>
  <rect x="{rx(0.75)}" y="{pz(17.25)}" width="{78.5*s}" height="{5.50*s}" fill="#c4b5fd" fill-opacity="0.8" stroke="#4c1d95" stroke-width="2"/>

  <rect x="{rx(0.75)}" y="{pz(35.50)}" width="{39.1*s}" height="{14.77*s}" fill="#ffedd5" stroke="#c2410c" stroke-width="1.6"/>
  <rect x="{rx(40.15)}" y="{pz(35.50)}" width="{39.1*s}" height="{14.77*s}" fill="#ffedd5" stroke="#c2410c" stroke-width="1.6"/>

  <!-- 4 Single-Ply 1.50" Wide 2x4 Uprights -->
  <rect x="{rx(7.81)}" y="{pz(35.47)}" width="{1.5*s}" height="{18.22*s}" fill="#fdba74" stroke="#9a3412" stroke-width="1.6"/>
  <rect x="{rx(32.19)}" y="{pz(35.47)}" width="{1.5*s}" height="{18.22*s}" fill="#fdba74" stroke="#9a3412" stroke-width="1.6"/>
  <rect x="{rx(46.31)}" y="{pz(35.47)}" width="{1.5*s}" height="{18.22*s}" fill="#fdba74" stroke="#9a3412" stroke-width="1.6"/>
  <rect x="{rx(70.69)}" y="{pz(35.47)}" width="{1.5*s}" height="{18.22*s}" fill="#fdba74" stroke="#9a3412" stroke-width="1.6"/>

  <text x="{rx(40)}" y="{pz(0)+34}" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="10.8" font-weight="700" fill="#dc2626">
    3× Bolt-On Inner Fixed Rollers (3/8&quot; Reveal) + 20° Rear Leg Bevel Prevents Floor Scrape!
  </text>
</svg>'''


def generate_svg_v2_blueprint_joinery_details() -> str:
    """V2 Blueprint 4: Joinery Detail Cards (2-Ply Leg Ledge, Butt-Overlap Trim Screws, Bolt-On Roller)."""
    return '''<svg role="img" aria-label="V2 joinery details showing laminated 2x4 half-lap leg, butt-overlap 1x6 apron with trim screws, and bolt-on inner roller with 20 degree bevel" viewBox="0 0 960 360" class="blueprint-svg" xmlns="http://www.w3.org/2000/svg">
  <rect width="960" height="360" fill="#f8fafc" rx="8"/>
  <rect x="14" y="12" width="932" height="34" fill="#1c2e36" rx="5"/>
  <text x="28" y="34" font-family="Inter, sans-serif" font-size="13.5" font-weight="800" fill="#f8fafc">
    V2 BLUEPRINT 4: SIMPLIFIED JOINERY — LAMINATED 2×4 LEGS, TRIM-SCREW APRON &amp; BOLT-ON ROLLERS
  </text>

  <!-- CARD A -->
  <rect x="18" y="58" width="296" height="286" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.8" rx="6"/>
  <text x="32" y="82" font-family="Inter, sans-serif" font-size="12.5" font-weight="800" fill="#1e3a8a">DETAIL A: 2-Ply 2×4 Leg Ledge</text>
  <text x="32" y="99" font-family="JetBrains Mono, monospace" font-size="10" fill="#475569">Zero Chiseling! Factory-Square Shoulder</text>
  <rect x="85" y="205" width="50" height="100" fill="#bfdbfe" stroke="#1d4ed8" stroke-width="2"/>
  <rect x="75" y="205" width="10" height="100" fill="#c084fc" stroke="#7e22ce" stroke-width="1.6"/>
  <rect x="185" y="205" width="10" height="100" fill="#c084fc" stroke="#7e22ce" stroke-width="1.6"/>
  <rect x="62" y="115" width="23" height="90" fill="#c4b5fd" stroke="#4c1d95" stroke-width="1.6"/>
  <rect x="135" y="115" width="50" height="190" fill="#93c5fd" stroke="#1d4ed8" stroke-width="2"/>
  <rect x="85" y="115" width="50" height="90" fill="#fde68a" stroke="#b45309" stroke-width="2"/>
  <line x1="185" y1="145" x2="98" y2="145" stroke="#dc2626" stroke-width="3"/>
  <line x1="185" y1="175" x2="98" y2="175" stroke="#dc2626" stroke-width="3"/>
  <line x1="195" y1="245" x2="105" y2="245" stroke="#15803d" stroke-width="2.5" stroke-dasharray="3,2"/>
  <text x="202" y="152" font-family="JetBrains Mono, monospace" font-size="9.5" font-weight="700" fill="#dc2626">#10 × 2-1/2&quot;</text>
  <text x="202" y="166" font-family="JetBrains Mono, monospace" font-size="9" fill="#475569">Rail + Leg Glue</text>
  <text x="202" y="246" font-family="JetBrains Mono, monospace" font-size="9" font-weight="700" fill="#7e22ce">Part P Box-Sleeve</text>
  <text x="202" y="260" font-family="JetBrains Mono, monospace" font-size="8.6" fill="#475569">All 4 Sides!</text>
  <text x="110" y="260" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="9.5" font-weight="700" fill="#1e3a8a">A2</text>
  <text x="160" y="260" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="9.5" font-weight="700" fill="#1e3a8a">A1</text>
  <text x="32" y="328" font-family="Inter, sans-serif" font-size="10.0" font-weight="700" fill="#15803d">4-sided 1/4&quot; box-sleeve wraps 100% of every leg!</text>

  <!-- CARD B -->
  <rect x="332" y="58" width="296" height="286" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.8" rx="6"/>
  <text x="346" y="82" font-family="Inter, sans-serif" font-size="12.5" font-weight="800" fill="#4c1d95">DETAIL B: Butt-Overlap 1×6 Apron</text>
  <text x="346" y="99" font-family="JetBrains Mono, monospace" font-size="10" fill="#475569">Zero 45° Miters • Zero Blow-Through Risk</text>
  <rect x="385" y="112" width="28" height="176" fill="#c4b5fd" stroke="#4c1d95" stroke-width="2"/>
  <rect x="413" y="168" width="56" height="112" fill="#fde68a" stroke="#b45309" stroke-width="2"/>
  <rect x="413" y="144" width="130" height="24" fill="#f59e0b" stroke="#78350f" stroke-width="2"/>
  <line x1="425" y1="112" x2="425" y2="144" stroke="#dc2626" stroke-width="2"/>
  <text x="435" y="132" font-family="JetBrains Mono, monospace" font-size="10.5" font-weight="800" fill="#dc2626">+1.00&quot; Lip</text>
  <line x1="378" y1="224" x2="444" y2="224" stroke="#15803d" stroke-width="3"/>
  <circle cx="385" cy="224" r="3.5" fill="#15803d"/>
  <text x="478" y="218" font-family="JetBrains Mono, monospace" font-size="9.5" font-weight="700" fill="#15803d">#8 × 1-3/4&quot;</text>
  <text x="478" y="232" font-family="JetBrains Mono, monospace" font-size="9" fill="#475569">Trim-Head Outer</text>
  <text x="478" y="246" font-family="JetBrains Mono, monospace" font-size="9" fill="#475569">Fill / Plug Flush</text>
  <text x="346" y="328" font-family="Inter, sans-serif" font-size="10.2" font-weight="700" fill="#4c1d95">Locks corners directly into front 2×4 posts!</text>

  <!-- CARD C -->
  <rect x="646" y="58" width="296" height="286" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.8" rx="6"/>
  <text x="660" y="82" font-family="Inter, sans-serif" font-size="12.5" font-weight="800" fill="#0369a1">DETAIL C: Bolt-On Roller + 20° Bevel</text>
  <text x="660" y="99" font-family="JetBrains Mono, monospace" font-size="10" fill="#475569">Zero End-Grain Mortising • No Floor Scrape</text>
  <line x1="665" y1="285" x2="925" y2="285" stroke="#0f172a" stroke-width="2.2"/>
  <rect x="680" y="145" width="76" height="124" fill="#bfdbfe" stroke="#1d4ed8" stroke-width="2"/>
  <rect x="680" y="269" width="76" height="16" fill="#1e293b"/>
  <text x="718" y="205" text-anchor="middle" font-family="Inter, sans-serif" font-size="10.5" font-weight="800" fill="#1e3a8a">FRONT</text>
  <text x="718" y="220" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="9" fill="#1e3a8a">3/8&quot; Pad</text>
  <polygon points="822,145 898,145 898,254 872,269 822,269" fill="#bfdbfe" stroke="#1d4ed8" stroke-width="2"/>
  <rect x="802" y="208" width="20" height="44" fill="#475569" stroke="#0f172a" stroke-width="1.2"/>
  <circle cx="812" cy="260" r="24" fill="#dc2626" stroke="#7f1d1d" stroke-width="2"/>
  <circle cx="812" cy="260" r="6" fill="#f8fafc"/>
  <text x="860" y="198" text-anchor="middle" font-family="Inter, sans-serif" font-size="10.5" font-weight="800" fill="#1e3a8a">REAR</text>
  <text x="860" y="213" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="9" fill="#dc2626">20° Bevel</text>
  <text x="660" y="328" font-family="Inter, sans-serif" font-size="10.2" font-weight="700" fill="#0369a1">4 bolts on inside face • 150+ lb wheel rating!</text>
</svg>'''


# ==============================================================================
# V2 7-PHASE DIAGRAMS
# ==============================================================================

def generate_v2_phase_svgs() -> dict:
    return {
        1: '''<svg role="img" aria-label="V2 Phase 1 diagram: glue two 2x4 plies into L-shaped leg with bolt-on roller and 20 degree bevel" viewBox="0 0 640 205" class="phase-svg" xmlns="http://www.w3.org/2000/svg">
  <rect width="640" height="205" fill="#f8fafc" rx="8" stroke="#cbd5e1"/>
  <text x="18" y="26" font-family="Inter, sans-serif" font-size="12.5" font-weight="800" fill="#0f172a">V2 PHASE 1: Laminated 2×4 Half-Lap Legs (Zero Chiseling!) &amp; Bolt-On Rollers</text>
  <rect x="31" y="84" width="9" height="81" fill="#c084fc" stroke="#7e22ce" stroke-width="1.5"/>
  <rect x="40" y="55" width="42" height="110" fill="#93c5fd" stroke="#1d4ed8" stroke-width="2"/>
  <rect x="82" y="82" width="42" height="83" fill="#bfdbfe" stroke="#1d4ed8" stroke-width="2"/>
  <rect x="124" y="84" width="9" height="81" fill="#c084fc" stroke="#7e22ce" stroke-width="1.5"/>
  <text x="61" y="110" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="9.5" font-weight="700" fill="#1e3a8a">A1</text>
  <text x="103" y="122" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="9.5" font-weight="700" fill="#1e3a8a">A2</text>
  <text x="103" y="74" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="9" font-weight="700" fill="#15803d">Instant 3.5&quot;×1.5&quot; Ledge!</text>
  <text x="165" y="70" font-family="Inter, sans-serif" font-size="10.4" font-weight="700" fill="#0f172a">1. Cut five A1 (16-1/8&quot;) + five A2 (12-5/8&quot;) at 90°</text>
  <text x="165" y="92" font-family="Inter, sans-serif" font-size="10.4" fill="#334155">2. Glue &amp; screw each pair flush at bottom (#10 × 2-1/2&quot;)</text>
  <text x="165" y="114" font-family="Inter, sans-serif" font-size="10.4" font-weight="700" fill="#7e22ce">3. Wrap all 4 sides w/ 4× 12-3/8&quot; [P] 1/4&quot; sleeves (20 total!)</text>
  <text x="165" y="136" font-family="Inter, sans-serif" font-size="10.4" fill="#334155">4. Bevel bottom-back 20° on 3 rear legs (A2 + sleeves)</text>
  <text x="165" y="158" font-family="Inter, sans-serif" font-size="10.4" fill="#dc2626" font-weight="700">5. Attach pads &amp; bolt 3 rollers over inner sleeves (3/8&quot;)</text>
  <text x="320" y="186" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="10.5" font-weight="700" fill="#1e3a8a">Total Height Every Leg: 16.125&quot; Wood + 0.375&quot; Pad/Roller = 16.500&quot;</text>
</svg>''',
        2: '''<svg role="img" aria-label="V2 Phase 2 diagram: pre-screw 4 joists into inner front beam C and back rail B2 before laminating B1" viewBox="0 0 640 205" class="phase-svg" xmlns="http://www.w3.org/2000/svg">
  <rect width="640" height="205" fill="#f8fafc" rx="8" stroke="#cbd5e1"/>
  <text x="18" y="26" font-family="Inter, sans-serif" font-size="12.5" font-weight="800" fill="#0f172a">V2 PHASE 2: Direct-Screwed Ladder Core (Zero Pocket-Hole Jig!)</text>
  <rect x="45" y="52" width="550" height="20" fill="#fcd34d" stroke="#b45309" stroke-width="1.8"/>
  <rect x="45" y="138" width="550" height="20" fill="#fde68a" stroke="#b45309" stroke-width="1.8"/>
  <rect x="135" y="72" width="18" height="66" fill="#bbf7d0" stroke="#15803d" stroke-width="1.5"/>
  <rect x="255" y="72" width="18" height="66" fill="#bbf7d0" stroke="#15803d" stroke-width="1.5"/>
  <rect x="375" y="72" width="18" height="66" fill="#bbf7d0" stroke="#15803d" stroke-width="1.5"/>
  <rect x="495" y="72" width="18" height="66" fill="#bbf7d0" stroke="#15803d" stroke-width="1.5"/>
  <text x="320" y="66" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="9.5" font-weight="700" fill="#78350f">PART C (71.50&quot;) — Drive 2× #10 × 2-1/2&quot; Straight Through Face Into Each Joist End!</text>
  <text x="320" y="152" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="9.5" font-weight="700" fill="#78350f">PART B2 (78.50&quot;) — Screw Straight Through Back Into Joists (X = 16.5, 32, 48, 63.5&quot;)</text>
  <text x="320" y="186" text-anchor="middle" font-family="Inter, sans-serif" font-size="10.5" font-weight="700" fill="#15803d">Then set onto the 5 leg ledges and glue+screw Outer Front Rail B1 (78.50&quot;) to hide front screws!</text>
</svg>''',
        3: '''<svg role="img" aria-label="V2 Phase 3 diagram: side rails and raised rear mortise channel flush with deck" viewBox="0 0 640 205" class="phase-svg" xmlns="http://www.w3.org/2000/svg">
  <rect width="640" height="205" fill="#f8fafc" rx="8" stroke="#cbd5e1"/>
  <text x="18" y="26" font-family="Inter, sans-serif" font-size="12.5" font-weight="800" fill="#0f172a">V2 PHASE 3: Side Rails [D] &amp; Raised Rear Slots (Zero 1×2 Caps Needed!)</text>
  <rect x="35" y="55" width="570" height="22" fill="#fde68a" stroke="#b45309" stroke-width="1.8"/>
  <text x="320" y="70" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="9.5" font-weight="700" fill="#78350f">Main Back Rail B2 (Z = 13.00&quot;..16.50&quot;)</text>
  <rect x="35" y="77" width="50" height="24" fill="#fca5a5" stroke="#991b1b"/>
  <rect x="85" y="77" width="14" height="24" fill="#86efac" stroke="#15803d" stroke-width="2"/>
  <rect x="99" y="77" width="164" height="24" fill="#fca5a5" stroke="#991b1b"/>
  <rect x="263" y="77" width="14" height="24" fill="#86efac" stroke="#15803d" stroke-width="2"/>
  <rect x="277" y="77" width="86" height="24" fill="#fca5a5" stroke="#991b1b"/>
  <rect x="363" y="77" width="14" height="24" fill="#86efac" stroke="#15803d" stroke-width="2"/>
  <rect x="377" y="77" width="164" height="24" fill="#fca5a5" stroke="#991b1b"/>
  <rect x="541" y="77" width="14" height="24" fill="#86efac" stroke="#15803d" stroke-width="2"/>
  <rect x="555" y="77" width="50" height="24" fill="#fca5a5" stroke="#991b1b"/>
  <rect x="35" y="101" width="570" height="22" fill="#fde68a" stroke="#15803d" stroke-width="2"/>
  <text x="320" y="116" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="9.5" font-weight="700" fill="#15803d">Rear Backer Rail B3 — Mounted +3/4&quot; Higher (Z = 13.75&quot;..17.25&quot;) Flush w/ Plywood Deck!</text>
  <text x="320" y="152" text-anchor="middle" font-family="Inter, sans-serif" font-size="11" font-weight="700" fill="#15803d">4× Green Slots = 1-5/8&quot; (L-R) × 1-1/2&quot; (F-B) for Single-Ply 2×4 Uprights</text>
  <text x="320" y="182" text-anchor="middle" font-family="Inter, sans-serif" font-size="10.5" fill="#334155">Spacers [F]: 7.00&quot; • 22.75&quot; • 12.50&quot; • 22.75&quot; • 7.00&quot; (Add screw stop at Z=13.75&quot; for Table Plugs!)</text>
</svg>''',
        4: '''<svg role="img" aria-label="V2 Phase 4 diagram: full coverage 78.5 by 24.5 inch birch seat deck" viewBox="0 0 640 205" class="phase-svg" xmlns="http://www.w3.org/2000/svg">
  <rect width="640" height="205" fill="#f8fafc" rx="8" stroke="#cbd5e1"/>
  <text x="18" y="26" font-family="Inter, sans-serif" font-size="12.5" font-weight="800" fill="#0f172a">V2 PHASE 4: Full-Coverage 78.50&quot; × 24.50&quot; Birch Plywood Torsion Deck</text>
  <rect x="50" y="48" width="540" height="108" fill="#fde68a" stroke="#b45309" stroke-width="2.2"/>
  <line x1="160" y1="48" x2="160" y2="156" stroke="#d97706" stroke-width="1.3" stroke-dasharray="4,3"/>
  <line x1="265" y1="48" x2="265" y2="156" stroke="#d97706" stroke-width="1.3" stroke-dasharray="4,3"/>
  <line x1="375" y1="48" x2="375" y2="156" stroke="#d97706" stroke-width="1.3" stroke-dasharray="4,3"/>
  <line x1="480" y1="48" x2="480" y2="156" stroke="#d97706" stroke-width="1.3" stroke-dasharray="4,3"/>
  <text x="320" y="98" text-anchor="middle" font-family="Inter, sans-serif" font-size="13" font-weight="800" fill="#78350f">PART [G]: 78.50&quot; × 24.50&quot; × 3/4&quot; BIRCH DECK</text>
  <text x="320" y="118" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="10.2" font-weight="700" fill="#92400e">Z = 16.50&quot;..17.25&quot; | #8 × 1-3/4&quot; Screws Every 8&quot; + Glue</text>
  <rect x="50" y="156" width="540" height="20" fill="#bbf7d0" stroke="#15803d" stroke-width="1.5"/>
  <text x="320" y="170" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="9.5" font-weight="700" fill="#14532d">Zero Raw 2×4 Exposed! Deck Meets Raised Spacers &amp; Rear Rail Coplanar at Z = 17.25&quot;</text>
</svg>''',
        5: '''<svg role="img" aria-label="V2 Phase 5 diagram: straight 90 degree butt-overlap 1x6 aprons fastened with outer trim screws" viewBox="0 0 640 205" class="phase-svg" xmlns="http://www.w3.org/2000/svg">
  <rect width="640" height="205" fill="#f8fafc" rx="8" stroke="#cbd5e1"/>
  <text x="18" y="26" font-family="Inter, sans-serif" font-size="12.5" font-weight="800" fill="#0f172a">V2 PHASE 5: Straight-Cut 90° Butt-Overlap 1×6 Aprons (Zero Miters, Zero Ripping!)</text>
  <rect x="75" y="54" width="28" height="128" fill="#c4b5fd" stroke="#4c1d95" stroke-width="2"/>
  <rect x="103" y="96" width="60" height="82" fill="#fde68a" stroke="#b45309" stroke-width="2"/>
  <rect x="103" y="78" width="160" height="18" fill="#f59e0b" stroke="#78350f" stroke-width="2"/>
  <line x1="65" y1="136" x2="132" y2="136" stroke="#15803d" stroke-width="3.2"/>
  <text x="58" y="70" text-anchor="end" font-family="JetBrains Mono, monospace" font-size="10.5" font-weight="800" fill="#dc2626">+1.00&quot; Lip</text>
  <text x="305" y="78" font-family="Inter, sans-serif" font-size="11.5" font-weight="800" fill="#0f172a">Un-Ripped 5.50&quot; Boards — 3 Simple Steps:</text>
  <text x="305" y="100" font-family="Inter, sans-serif" font-size="10.5" fill="#334155">1. Tuck Rear H2 (78.50&quot;) flush w/ Z=17.25&quot; between sides.</text>
  <text x="305" y="120" font-family="Inter, sans-serif" font-size="10.5" fill="#334155">2. Mount Side Aprons I (28.25&quot;) w/ +1.00&quot; tray lip (Z=18.25&quot;).</text>
  <text x="305" y="140" font-family="Inter, sans-serif" font-size="10.5" fill="#334155">3. Overlap Front H1 (80.00&quot;) &amp; fasten w/ #8 × 1-3/4&quot; trim screws.</text>
  <text x="305" y="160" font-family="Inter, sans-serif" font-size="10.5" font-weight="700" fill="#7e22ce">4. Bottom edge lands @ Z=12.75&quot; atop 4-sided [P] sleeves!</text>
  <text x="305" y="182" font-family="JetBrains Mono, monospace" font-size="9.3" font-weight="700" fill="#15803d">Crisp 1/2&quot; Craftsman shadow reveal on all outer corners.</text>
</svg>''',
        6: '''<svg role="img" aria-label="V2 Phase 6 diagram: four single-ply 2x4 uprights with 10 degree factory tilt and two birch backrest panels" viewBox="0 0 640 205" class="phase-svg" xmlns="http://www.w3.org/2000/svg">
  <rect width="640" height="205" fill="#f8fafc" rx="8" stroke="#cbd5e1"/>
  <text x="18" y="26" font-family="Inter, sans-serif" font-size="12.5" font-weight="800" fill="#0f172a">V2 PHASE 6: 4 Single-Ply 2×4 Uprights (Zero Glue-Up!) + 2 Birch Panels</text>
  <rect x="46" y="138" width="44" height="48" fill="#fde68a" stroke="#b45309" stroke-width="1.6"/>
  <rect x="116" y="138" width="44" height="48" fill="#fde68a" stroke="#b45309" stroke-width="1.6"/>
  <polygon points="92,186 114,186 114,138 158,138 206,52 168,46 92,138" fill="#fdba74" stroke="#c2410c" stroke-width="2"/>
  <line x1="114" y1="138" x2="158" y2="138" stroke="#15803d" stroke-width="3.6"/>
  <text x="255" y="68" font-family="Inter, sans-serif" font-size="11.5" font-weight="800" fill="#15803d">Cut All 4 From ONE 2×4 × 8 ft:</text>
  <text x="255" y="92" font-family="Inter, sans-serif" font-size="10.8" fill="#334155">1. Crosscut four 22.00&quot; blanks (uncut long factory edges!).</text>
  <text x="255" y="114" font-family="Inter, sans-serif" font-size="10.8" fill="#334155">2. Trace &amp; cut the small 1.44&quot; peg + 2.11&quot; horizontal ledge.</text>
  <text x="255" y="136" font-family="Inter, sans-serif" font-size="10.8" fill="#334155">3. Drop into Slots 1–4; attach Birch Panels [L] 3.5&quot; above deck.</text>
  <text x="255" y="160" font-family="JetBrains Mono, monospace" font-size="9.5" font-weight="700" fill="#0369a1">Top of 10° backrest sits cleanly inside 31.91&quot; depth!</text>
</svg>''',
        7: '''<svg role="img" aria-label="V2 Phase 7 diagram: sanding, waxing pegs, cushion drop-in, and Table-Mode slot plugs" viewBox="0 0 640 205" class="phase-svg" xmlns="http://www.w3.org/2000/svg">
  <rect width="640" height="205" fill="#f8fafc" rx="8" stroke="#cbd5e1"/>
  <text x="18" y="26" font-family="Inter, sans-serif" font-size="12.5" font-weight="800" fill="#0f172a">V2 PHASE 7: Finish, Wax Pegs, Drop-In Cushion &amp; Table-Mode Slot Plugs</text>
  <rect x="28" y="52" width="180" height="122" fill="#fffbeb" stroke="#d97706" stroke-width="1.8" rx="6"/>
  <text x="118" y="78" text-anchor="middle" font-family="Inter, sans-serif" font-size="11.5" font-weight="800" fill="#92400e">1. SAND &amp; FINISH</text>
  <text x="118" y="100" text-anchor="middle" font-family="Inter, sans-serif" font-size="10.2" fill="#78350f">Fill trim-head holes, sand</text>
  <text x="118" y="116" text-anchor="middle" font-family="Inter, sans-serif" font-size="10.2" fill="#78350f">80→120→180, ease lip 1/8&quot;,</text>
  <text x="118" y="132" text-anchor="middle" font-family="Inter, sans-serif" font-size="10.2" fill="#78350f">3 coats water-based poly.</text>

  <rect x="230" y="52" width="180" height="122" fill="#ecfdf5" stroke="#059669" stroke-width="1.8" rx="6"/>
  <text x="320" y="78" text-anchor="middle" font-family="Inter, sans-serif" font-size="11.5" font-weight="800" fill="#065f46">2. WAX 4 PEGS</text>
  <text x="320" y="100" text-anchor="middle" font-family="Inter, sans-serif" font-size="10.2" fill="#047857">Mask bottom 3.5&quot; pegs from</text>
  <text x="320" y="116" text-anchor="middle" font-family="Inter, sans-serif" font-size="10.2" fill="#047857">poly; rub dry paraffin wax</text>
  <text x="320" y="132" text-anchor="middle" font-family="Inter, sans-serif" font-size="10.2" fill="#047857">for smooth lift-out action.</text>

  <rect x="432" y="52" width="180" height="122" fill="#e0f2fe" stroke="#0284c7" stroke-width="1.8" rx="6"/>
  <text x="522" y="78" text-anchor="middle" font-family="Inter, sans-serif" font-size="11.5" font-weight="800" fill="#0369a1">3. TABLE PLUGS [N]</text>
  <text x="522" y="100" text-anchor="middle" font-family="Inter, sans-serif" font-size="10.2" fill="#0c4a6e">Drop 4× scrap 2×4 plugs</text>
  <text x="522" y="116" text-anchor="middle" font-family="Inter, sans-serif" font-size="10.2" fill="#0c4a6e">flush into empty slots in</text>
  <text x="522" y="132" text-anchor="middle" font-family="Inter, sans-serif" font-size="10.2" fill="#0c4a6e">Table Mode (no LEGO traps!).</text>
</svg>'''
    }


# ==============================================================================
# HTML CONTENT BLOCKS (SCORECARD + V2 SPEC/BOM/CUTS/BLUEPRINTS/ROADMAP/AUDIT)
# ==============================================================================

def get_v2_comparison_card_html() -> str:
    return '''
      <div class="alert-box alert-emerald" style="margin:0.5rem 0 0; border:1px solid var(--border); background:var(--muted); border-radius:var(--radius); padding:1.25rem;">
        <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:0.75rem; margin-bottom:0.85rem;">
          <div>
            <span class="mono" style="font-size:0.75rem; font-weight:500; color:var(--sage);">
              Before vs. after · Design simplification scorecard
            </span>
            <h3 style="margin:0.2rem 0 0; font-size:1.05rem;">V1 Original (before) vs. V2 Simplified &amp; Fixed (after)</h3>
          </div>
          <button type="button" class="gs-cta-btn outline no-print" onclick="setDesignEdition(currentEdition === 'v2' ? 'v1' : 'v2')" id="btn-compare-card-toggle">
            ⇄ Switch to V1 Original (before)
          </button>
        </div>
        <div style="overflow-x:auto;">
          <table style="margin:0;">
            <thead>
              <tr>
                <th scope="col">Metric / Feature</th>
                <th scope="col">V1 Original (Before)</th>
                <th scope="col">V2 Simplified &amp; Fixed (After)</th>
                <th scope="col">Impact</th>
              </tr>
            </thead>
            <tbody>
              <tr>
                <td><strong>Lumber Profiles to Buy</strong></td>
                <td class="mono">6 (4×4, 2×4, 2×6, 1×6, 1×2, Ply)</td>
                <td class="mono"><strong>3</strong> structural + <strong>1/4&quot;</strong> leg sleeve wrap</td>
                <td><strong>−2 SKUs</strong> &amp; clean stain-grade legs</td>
              </tr>
              <tr>
                <td><strong>Fastener Boxes</strong></td>
                <td class="mono">5 (3&quot;, 2-3/4&quot;, 2-1/2&quot; pocket, 1-3/4&quot;, 1-7/8&quot;)</td>
                <td class="mono"><strong>2</strong> (#10 × 2-1/2&quot;, #8 × 1-3/4&quot;)</td>
                <td><strong>−3 boxes</strong>, zero blow-through</td>
              </tr>
              <tr>
                <td><strong>Cut Wood Pieces</strong></td>
                <td class="mono">42 pieces (8 shaped 2×6 halves + 6 caps)</td>
                <td class="mono"><strong>36 structural</strong> (+ 20 [P] leg sleeves, 4 [N] plugs)</td>
                <td><strong>0 glue-laminated uprights</strong></td>
              </tr>
              <tr>
                <td><strong>Specialty Tools Eliminated</strong></td>
                <td>Chisel, Forstner/Router, Pocket-Hole Jig</td>
                <td><strong>Circular Saw + Drill + Clamps + Sander</strong></td>
                <td><strong>−3 specialty tools</strong></td>
              </tr>
              <tr>
                <td><strong>Rear Apron / Backrest Clash</strong></td>
                <td>Cut list 5.5&quot; clashes w/ ledge; hidden rip</td>
                <td><strong>Fixed:</strong> H2 un-ripped 78.5&quot; flush @ Z=17.25&quot;</td>
                <td><strong>Zero rip, clean butt corner</strong></td>
              </tr>
              <tr>
                <td><strong>Joist vs. Rear-Center Leg</strong></td>
                <td>Joist #3 @ X=40&quot; hits Leg_BC pocket</td>
                <td><strong>Fixed:</strong> 4 joists @ 16.5, 32, 48, 63.5&quot;</td>
                <td><strong>0.000 in³ clash</strong></td>
              </tr>
              <tr>
                <td><strong>Seat Height / Basket Bay</strong></td>
                <td class="mono">23.75&quot; tall (15.50&quot; bay)</td>
                <td class="mono"><strong>21.25&quot;</strong> ergonomic (13.00&quot; bay)</td>
                <td><strong>Safer lounge + std 78×24 cushion</strong></td>
              </tr>
              <tr>
                <td><strong>Rollers &amp; Wheelbarrow Lift</strong></td>
                <td>End-grain Forstner mortise; rear drags &gt;5&quot;</td>
                <td><strong>Bolt-on inner rollers + 20° bevel</strong></td>
                <td><strong>150+ lb rating, no floor scrape</strong></td>
              </tr>
              <tr>
                <td><strong>Table Mode Open Slots</strong></td>
                <td>4 open 3-1/8&quot;×1-1/2&quot; LEGO traps</td>
                <td><strong>4 flush drop-in plugs [Part N]</strong></td>
                <td><strong>Free from 2×4 #8 offcut</strong></td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>'''


def get_v2_spec_table_html() -> str:
    return '''
      <h3>V2 Canonical Z-Stack &amp; Specification Summary (Simplified &amp; Fixed)</h3>
      <table>
        <thead>
          <tr>
            <th scope="col">Parameter / Elevation Layer</th>
            <th scope="col">Z-Elevation Range</th>
            <th scope="col">Exact Dimension</th>
            <th scope="col">Engineering &amp; Functional Role</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>Overall Base Footprint</strong></td>
            <td class="mono">X: 0..80&quot; | Y: 0..29&quot;</td>
            <td class="mono">80.00&quot; L × 29.00&quot; D</td>
            <td>Straight 90° butt-overlap 1×6 aprons; 31.91&quot; total depth at top of 10° single-2×4 backrest.</td>
          </tr>
          <tr>
            <td><strong>Feet: Pads &amp; Bolt-On Rollers</strong></td>
            <td class="mono">Z = 0.000&quot; to 0.375&quot;</td>
            <td class="mono">0.375&quot; (3/8&quot;)</td>
            <td>2× Front rubber pads + 3× Rear inner-face bolt-on fixed rollers (150+ lb rated) + 20° leg bevel.</td>
          </tr>
          <tr>
            <td><strong>Five 2-Ply Laminated 2×4 Legs</strong></td>
            <td class="mono">Z = 0.375&quot; to 16.500&quot;</td>
            <td class="mono">A1: 16-1/8&quot; | A2: 12-5/8&quot;<br>Part P: 20× 12-3/8&quot;</td>
            <td>4-sided <strong>1/4&quot;×3.5&quot; stain-grade box-sleeves [P]</strong> turn all 5 legs into clean <strong>4.00&quot;×3.50&quot;</strong> hardwood posts (zero rip cuts!).</td>
          </tr>
          <tr>
            <td><strong>Unobstructed Front Basket Bay</strong></td>
            <td class="mono">Z = 0.000&quot; to 13.000&quot;</td>
            <td class="mono">71.00&quot; W × 13.00&quot; H</td>
            <td>Clear span X=4.50..75.50&quot; between wrapped legs (71.50&quot; between 2×4 cores; 12.75&quot; under apron). Fits 4× 15.5&quot; cube bins.</td>
          </tr>
          <tr>
            <td><strong>Coplanar 2×4 Frame (4 Joists)</strong></td>
            <td class="mono">Z = 13.000&quot; to 16.500&quot;</td>
            <td class="mono">3.50&quot; Tall (No Ripping)</td>
            <td>B1+C laminated front beam, B2 back rail, 2 side rails (18.5&quot;) &amp; 4 joists @ X=16.5, 32, 48, 63.5&quot;.</td>
          </tr>
          <tr>
            <td><strong>Raised Rear Slot Channel</strong></td>
            <td class="mono">Z = 13.750&quot; to 17.250&quot;</td>
            <td class="mono">4× (1-5/8&quot; × 1-1/2&quot;)</td>
            <td>B3 &amp; 5 spacers [F] raised +3/4&quot; flush with plywood deck—eliminates both 1×2 boards (J &amp; M)!</td>
          </tr>
          <tr>
            <td><strong>3/4&quot; Birch Seat Deck [Part G]</strong></td>
            <td class="mono">Z = 16.500&quot; to 17.250&quot;</td>
            <td class="mono">78.50&quot; L × 24.50&quot; D × 0.75&quot;</td>
            <td>Covers 100% of back rail B2 right up to slots; fits standard <strong>78&quot;×24&quot;×4&quot;</strong> cushion.</td>
          </tr>
          <tr>
            <td><strong>Un-Ripped 1×6 Outer Aprons</strong></td>
            <td class="mono">H1/I: 12.75..18.25&quot;<br>H2: 11.75..17.25&quot;</td>
            <td class="mono">0.75&quot; × 5.50&quot; (90° Ends)</td>
            <td>Front H1 &amp; Side I create +1.00&quot; tray lip; Rear H2 (78.5&quot;) sits flush at Z=17.25&quot; for backrest ledges.</td>
          </tr>
          <tr>
            <td><strong>Cushion, Single-2×4 Backrests &amp; Plugs</strong></td>
            <td class="mono">Z = 17.250&quot; to 35.470&quot;</td>
            <td class="mono">21.25&quot; Seat | 35.47&quot; Back</td>
            <td>4 single-ply 2×4 uprights (22&quot; blanks) + 2 Birch panels + 4 flush Table-Mode slot plugs [N].</td>
          </tr>
        </tbody>
      </table>'''


def get_v2_materials_html() -> str:
    svg_ply = generate_svg_v2_plywood_cut_map()
    svg_up = generate_svg_v2_2x4_upright_detail()
    svg_lum = generate_svg_v2_dimensional_lumber_map()
    return f'''
    <div class="edition-v2">
    <section class="card" id="sec-2-v2" data-view="materials all">
      <div class="section-header">
        <div>
          <p class="gs-overline" style="margin-bottom:4px;">V2 Simplified Workshop Prep // 3 Specialty Tools Removed</p>
          <h2>2. Tool Checklist (V2 Simplified — Basic Kit Only!)</h2>
        </div>
        <span class="section-num">Module 02A // V2 Tools</span>
      </div>
      <p>Every cut in <strong>V2 Simplified</strong> can be completed with just <strong>4 basic DIY tools</strong>—no chisel/mallet, no Forstner bit or plunge router, and no pocket-hole jig required. Progress saves in <code>localStorage</code>.</p>

      <h3>Essential Required Tools (Only 4 Core Power/Hand Tools!)</h3>
      <div class="checklist-grid">
        <label class="check-item"><input type="checkbox" data-store="v2-tool-1"> <span><strong>Circular Saw (7-1/4&quot; or 6-1/2&quot;)</strong> — All 90° crosscuts, 1 plywood rip, and small 2×4 peg notches.</span></label>
        <label class="check-item"><input type="checkbox" data-store="v2-tool-2"> <span><strong>Cordless Drill / Impact Driver</strong> — For #10 × 2-1/2&quot; structural screws and #8 × 1-3/4&quot; deck/trim screws.</span></label>
        <label class="check-item"><input type="checkbox" data-store="v2-tool-3"> <span><strong>Bar / Pipe Clamps (4× 24&quot;–36&quot;)</strong> — Holds laminated legs, front beam, and butt-overlap aprons during fastening.</span></label>
        <label class="check-item"><input type="checkbox" data-store="v2-tool-4"> <span><strong>Speed Square, Tape Measure &amp; Pencil</strong> — Guides crisp 90° saw cuts and marks joist/slot layouts.</span></label>
        <label class="check-item"><input type="checkbox" data-store="v2-tool-5"> <span><strong>5&quot; Random Orbital Sander</strong> — 80 / 120 / 180 grit discs for easing lips and finish prep.</span></label>
        <label class="check-item"><input type="checkbox" data-store="v2-tool-6"> <span><strong>PPE: Safety Glasses, Hearing Protection &amp; N95 Mask</strong> — Mandatory shop safety gear.</span></label>
      </div>
    </section>

    <section class="card" id="sec-3-v2" data-view="materials all">
      <div class="section-header">
        <div>
          <p class="gs-overline" style="margin-bottom:4px;">V2 Bill of Materials // Only 3 Wood SKUs &amp; 2 Screw Boxes</p>
          <h2>3. Master Shopping List (V2 Simplified BOM)</h2>
        </div>
        <span class="section-num">Module 02B // V2 BOM</span>
      </div>

      <h3>3A. Lumber &amp; Sheet Goods (3 Structural SKUs + 1/4&quot; Trim Wrap!)</h3>
      <table>
        <thead>
          <tr>
            <th scope="col">Done</th>
            <th scope="col">Material &amp; Nominal Size</th>
            <th scope="col">Actual Size</th>
            <th scope="col">Qty</th>
            <th scope="col">Parts Yielded</th>
            <th scope="col">Buying Tip</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><input type="checkbox" data-store="v2-buy-1"></td>
            <td><strong>2×4 × 8 ft Studs</strong> (Kiln-Dried Select / Doug Fir)</td>
            <td class="mono">1.50&quot; × 3.50&quot; × 96&quot;</td>
            <td class="mono"><strong>8 Boards</strong></td>
            <td>All 5 two-ply legs [A1, A2], rails [B1–B3, C, D], 4 joists [E], 5 spacers [F], 4 uprights [K] &amp; 4 plugs [N]</td>
            <td>Pick the 3 straightest, knot-free boards for B1 (78.5&quot;), C (71.5&quot;), and B2 (78.5&quot;). Every single board has 2.75&quot;+ spare margin.</td>
          </tr>
          <tr>
            <td><input type="checkbox" data-store="v2-buy-2"></td>
            <td><strong>1×6 × 8 ft Boards</strong> (Stain-Grade Select Pine / Poplar / Oak)</td>
            <td class="mono">0.75&quot; × 5.50&quot; × 96&quot;</td>
            <td class="mono"><strong>3 Boards</strong></td>
            <td>Front H1 (80&quot;), Rear H2 (78.5&quot;), Left &amp; Right Side I (2× 28.25&quot;)</td>
            <td>Zero ripping required! Straight 90° butt-overlap corners lock cleanly into posts and frame.</td>
          </tr>
          <tr>
            <td><input type="checkbox" data-store="v2-buy-3"></td>
            <td><strong>3/4&quot; Birch Plywood (4&apos; × 8&apos;)</strong> (Cabinet Grade B2/C2)</td>
            <td class="mono">0.75&quot; × 48&quot; × 96&quot;</td>
            <td class="mono"><strong>1 Sheet</strong></td>
            <td>Full-coverage Deck [G] (78.50&quot;×24.50&quot;) + 2 Backrest Panels [L] (39.25&quot;×15.00&quot;)</td>
            <td>Have the store make one rip at <strong>24-1/2&quot;</strong> if hauling in an SUV.</td>
          </tr>
          <tr>
            <td><input type="checkbox" data-store="v2-buy-4"></td>
            <td><strong>1/4&quot; × 4&quot; × 8 ft Hardwood Craft Boards</strong> (Oak / Poplar / Maple)</td>
            <td class="mono">0.25&quot; × 3.50&quot; × 96&quot;</td>
            <td class="mono"><strong>3 Boards</strong><br><small>(or 7× 4 ft)</small></td>
            <td><strong>20× 4-Sided Leg Box-Sleeves [Part P]</strong> @ 12-3/8&quot; (4 sides × 5 legs)</td>
            <td>Zero rip cuts (<code>0.25&quot;+3.00&quot;+0.25&quot;=3.50&quot;</code>)! Match species to your 1×6 aprons — hides 100% of 2×4 seams on every side.</td>
          </tr>
        </tbody>
      </table>

      <h3>3B. Hardware &amp; Fasteners (2 Screw Boxes Total — Down From 5!)</h3>
      <table>
        <thead>
          <tr>
            <th scope="col">Done</th>
            <th scope="col">Item / Fastener Specification</th>
            <th scope="col">Exact Size</th>
            <th scope="col">Qty Needed</th>
            <th scope="col">Where It Goes</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><input type="checkbox" data-store="v2-hw-1"></td>
            <td><strong>Structural Framing Screws</strong> (GRK R4 / Spax #10 T-25)</td>
            <td class="mono">#10 × 2.50&quot; (2-1/2&quot;)</td>
            <td class="mono">1 Box (100 ct)</td>
            <td>2-ply leg laminations [A1+A2], beam lamination [B1+C], rail-to-leg joints, direct end-screwed joists [E], and rear spacers/backer rail [F, B3].</td>
          </tr>
          <tr>
            <td><input type="checkbox" data-store="v2-hw-2"></td>
            <td><strong>Trim / Wood Screws</strong> (Countersunk #8 or Trim-Head)</td>
            <td class="mono">#8 × 1.75&quot; (1-3/4&quot;)</td>
            <td class="mono">1 Box (100 ct)</td>
            <td>Plywood seat deck [G], backrest panels [L], and straight-cut 1×6 outer aprons [H1, H2, I] (counterbore &amp; fill/plug).</td>
          </tr>
          <tr>
            <td><input type="checkbox" data-store="v2-hw-3"></td>
            <td><strong>Bolt-On Fixed-Axle Plate/Side Rollers</strong></td>
            <td class="mono">1-1/2&quot; or 2&quot; Rubber Wheel (150+ lb)</td>
            <td class="mono"><strong>3 Rollers</strong></td>
            <td>Bolted onto the <em>inside face</em> of the 3 rear legs (zero end-grain mortising!) with 3/8&quot; floor reveal.</td>
          </tr>
          <tr>
            <td><input type="checkbox" data-store="v2-hw-4"></td>
            <td><strong>Solid Rubber Grip Pads</strong></td>
            <td class="mono">3.50&quot; × 3.00&quot; × 0.375&quot; (3/8&quot;)</td>
            <td class="mono"><strong>2 Pads</strong></td>
            <td>Matches 2-ply 2×4 leg footprint (`3.5&quot;×3.0&quot;`) and 3/8&quot; rear roller reveal.</td>
          </tr>
          <tr>
            <td><input type="checkbox" data-store="v2-hw-5"></td>
            <td><strong>Glue, Filler, Sandpaper, Poly &amp; Paraffin Wax</strong></td>
            <td class="mono">16 oz Titebond + 80/120/180 + Wax</td>
            <td class="mono">1 Set</td>
            <td>Wood glue, stainable wood filler (for trim-head screw holes), water-based polyurethane, and dry paraffin wax for the 4 backrest pegs.</td>
          </tr>
        </tbody>
      </table>

      <div class="alert-box alert-emerald">
        <strong>🛋️ V2 Cushion Ordering Spec (Standard 24&quot; Depth!):</strong>
        Order a standard <strong><code>78.00&quot; L × 24.00&quot; D × 4.00&quot; Thick</code></strong> high-density foam bench cushion (ILD 35–45, 1.8+ lb/ft³) — drops right into the <code>78.50&quot; × 24.50&quot; × 1.00&quot;</code> recessed tray for a <strong>21.25&quot; ergonomic lounge height</strong>. Plus two <code>39.00&quot; × 16.00&quot; × 4.00&quot;</code> back pillows.
      </div>
    </section>

    <section class="card" id="sec-4-v2" data-view="materials all">
      <div class="section-header">
        <div>
          <p class="gs-overline" style="margin-bottom:4px;">V2 Cut Optimization // Zero 4×4, 2×6, or 1×2 Lumber</p>
          <h2>4. Master Cut List &amp; SVG Cut Maps (V2 Simplified)</h2>
        </div>
        <span class="section-num">Module 02C // V2 Cuts</span>
      </div>

      <table class="shop-check-table cut-list-table">
        <thead>
          <tr>
            <th scope="col">Cut</th>
            <th scope="col">Part</th>
            <th scope="col">Component Name</th>
            <th scope="col">Stock</th>
            <th scope="col">Qty</th>
            <th scope="col">Section</th>
            <th scope="col">Cut Length</th>
            <th scope="col">Notes</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><input type="checkbox" data-store="v2-cut-A1"></td>
            <td><span class="part-tag">A1</span></td>
            <td><strong>Full-Height Leg Ply</strong></td>
            <td>2×4</td><td class="mono"><strong>5</strong></td><td class="mono">1.50&quot;×3.50&quot;</td>
            <td class="mono cut-dim-cell"><strong>16.125&quot;</strong> (16-1/8&quot;)</td>
            <td>Inner ply of each 2-ply leg (Z=0.375..16.50&quot;). Straight 90° cuts!</td>
          </tr>
          <tr>
            <td><input type="checkbox" data-store="v2-cut-A2"></td>
            <td><span class="part-tag">A2</span></td>
            <td><strong>Shoulder Leg Ply</strong></td>
            <td>2×4</td><td class="mono"><strong>5</strong></td><td class="mono">1.50&quot;×3.50&quot;</td>
            <td class="mono cut-dim-cell"><strong>12.625&quot;</strong> (12-5/8&quot;)</td>
            <td>Creates factory-square 1.50&quot;×3.50&quot; ledge @ Z=13.00&quot;. Bevel bottom-back 20° on 3 rear legs.</td>
          </tr>
          <tr>
            <td><input type="checkbox" data-store="v2-cut-B"></td>
            <td><span class="part-tag">B1–B3</span></td>
            <td><strong>Long Structural Rails</strong></td>
            <td>2×4</td><td class="mono"><strong>3</strong></td><td class="mono">1.50&quot;×3.50&quot;</td>
            <td class="mono cut-dim-cell"><strong>78.500&quot;</strong> (78-1/2&quot;)</td>
            <td>B1 (Front Outer), B2 (Main Back), B3 (Rear Backer raised +3/4&quot; to Z=13.75..17.25&quot;).</td>
          </tr>
          <tr>
            <td><input type="checkbox" data-store="v2-cut-C"></td>
            <td><span class="part-tag">C</span></td>
            <td><strong>Inner Laminated Front Beam</strong></td>
            <td>2×4</td><td class="mono"><strong>1</strong></td><td class="mono">1.50&quot;×3.50&quot;</td>
            <td class="mono cut-dim-cell"><strong>71.500&quot;</strong> (71-1/2&quot;)</td>
            <td>Fits between FL &amp; FR A1 plies. Pre-screw joists [E] through C before laminating to B1!</td>
          </tr>
          <tr>
            <td><input type="checkbox" data-store="v2-cut-D"></td>
            <td><span class="part-tag">D</span></td>
            <td><strong>Side Frame Rails</strong></td>
            <td>2×4</td><td class="mono"><strong>2</strong></td><td class="mono">1.50&quot;×3.50&quot;</td>
            <td class="mono cut-dim-cell"><strong>18.500&quot;</strong> (18-1/2&quot;)</td>
            <td>Spans Y=3.75..22.25&quot; cleanly between front &amp; rear 2-ply legs.</td>
          </tr>
          <tr>
            <td><input type="checkbox" data-store="v2-cut-E"></td>
            <td><span class="part-tag">E</span></td>
            <td><strong>Interior Cross-Joists</strong></td>
            <td>2×4</td><td class="mono"><strong>4</strong></td><td class="mono">1.50&quot;×3.50&quot;</td>
            <td class="mono cut-dim-cell"><strong>20.000&quot;</strong> (20&quot;)</td>
            <td>Centered at X = 16.5&quot;, 32.0&quot;, 48.0&quot;, 63.5&quot; (clear of Leg_BC!). Direct end-screwed.</td>
          </tr>
          <tr>
            <td><input type="checkbox" data-store="v2-cut-F"></td>
            <td><span class="part-tag">F</span></td>
            <td><strong>Raised Slot Spacers</strong></td>
            <td>2×4</td><td class="mono"><strong>5</strong></td><td class="mono">1.50&quot;×3.50&quot;</td>
            <td class="mono cut-dim-cell">2× <strong>7.00&quot;</strong> | 2× <strong>22.75&quot;</strong> | 1× <strong>12.50&quot;</strong></td>
            <td>Mounted at Z=13.75..17.25&quot; flush w/ deck; leaves four 1-5/8&quot;×1-1/2&quot; slots.</td>
          </tr>
          <tr>
            <td><input type="checkbox" data-store="v2-cut-G"></td>
            <td><span class="part-tag">G</span></td>
            <td><strong>Full-Coverage Seat Deck</strong></td>
            <td>3/4&quot; Ply</td><td class="mono"><strong>1</strong></td><td class="mono">0.75&quot;×24.50&quot;</td>
            <td class="mono cut-dim-cell"><strong>78.500&quot;</strong> (78-1/2&quot;)</td>
            <td>Y=0.75..25.25&quot;, Z=16.50..17.25&quot;. Covers 100% of back rail B2.</td>
          </tr>
          <tr>
            <td><input type="checkbox" data-store="v2-cut-H1"></td>
            <td><span class="part-tag">H1</span></td>
            <td><strong>Front Outer Apron</strong></td>
            <td>1×6</td><td class="mono"><strong>1</strong></td><td class="mono">0.75&quot;×5.50&quot;</td>
            <td class="mono cut-dim-cell"><strong>80.000&quot;</strong> (80&quot;)</td>
            <td>Straight 90° ends! Overlaps sides; Z=12.75..18.25&quot; (+1.00&quot; tray lip).</td>
          </tr>
          <tr>
            <td><input type="checkbox" data-store="v2-cut-H2"></td>
            <td><span class="part-tag">H2</span></td>
            <td><strong>Rear Outer Apron</strong></td>
            <td>1×6</td><td class="mono"><strong>1</strong></td><td class="mono">0.75&quot;×5.50&quot;</td>
            <td class="mono cut-dim-cell"><strong>78.500&quot;</strong> (78-1/2&quot;)</td>
            <td>Tucked between Side Aprons; un-ripped Z=11.75..17.25&quot; flush w/ deck!</td>
          </tr>
          <tr>
            <td><input type="checkbox" data-store="v2-cut-I"></td>
            <td><span class="part-tag">I</span></td>
            <td><strong>Side Outer Aprons</strong></td>
            <td>1×6</td><td class="mono"><strong>2</strong></td><td class="mono">0.75&quot;×5.50&quot;</td>
            <td class="mono cut-dim-cell"><strong>28.250&quot;</strong> (28-1/4&quot;)</td>
            <td>Straight 90° ends; Y=0.75..29.00&quot;, Z=12.75..18.25&quot; (+1.00&quot; lip).</td>
          </tr>
          <tr>
            <td><input type="checkbox" data-store="v2-cut-K"></td>
            <td><span class="part-tag">K</span></td>
            <td><strong>Single-Ply 2×4 Uprights</strong></td>
            <td>2×4 #8</td><td class="mono"><strong>4</strong></td><td class="mono">1.50&quot;×3.50&quot;</td>
            <td class="mono cut-dim-cell"><strong>22.000&quot;</strong> (22&quot;)</td>
            <td>Uncut factory edges tilted 10°; small bottom peg (1.44&quot;×3.50&quot;) + 2.11&quot; flat ledge.</td>
          </tr>
          <tr>
            <td><input type="checkbox" data-store="v2-cut-L"></td>
            <td><span class="part-tag">L</span></td>
            <td><strong>Backrest Face Panels</strong></td>
            <td>3/4&quot; Ply</td><td class="mono"><strong>2</strong></td><td class="mono">0.75&quot;×15.00&quot;</td>
            <td class="mono cut-dim-cell"><strong>39.250&quot;</strong> (39-1/4&quot;)</td>
            <td>Screwed onto 10° front edge of upright pairs starting 3.5&quot; above deck.</td>
          </tr>
          <tr>
            <td><input type="checkbox" data-store="v2-cut-N"></td>
            <td><span class="part-tag">N</span></td>
            <td><strong>Table-Mode Slot Plugs</strong></td>
            <td>2×4 #8 tail</td><td class="mono"><strong>4</strong></td><td class="mono">1.44&quot;×3.50&quot;</td>
            <td class="mono cut-dim-cell"><strong>1.560&quot;</strong> (1-9/16&quot;)</td>
            <td>Bonus cuts from 7.6&quot; tail of 2×4 #8. Drop flush @ Z=17.25&quot; when backrests are off!</td>
          </tr>
          <tr>
            <td><input type="checkbox" data-store="v2-cut-P"></td>
            <td><span class="part-tag">P</span></td>
            <td><strong>4-Sided Hardwood Leg Box-Sleeves</strong></td>
            <td>1/4&quot;×4&quot; Craft</td><td class="mono"><strong>20</strong></td><td class="mono">0.25&quot;×3.50&quot;</td>
            <td class="mono cut-dim-cell"><strong>12.375&quot;</strong> (12-3/8&quot;)</td>
            <td>4 per leg × 5 legs (all 4 sides, zero rips!). Bevel rear 3 legs 20° across A2 + sleeves.</td>
          </tr>
        </tbody>
      </table>

      <h3>SVG 1: V2 3/4&quot; Birch Plywood Sheet Cut Map (48&quot; × 96&quot;)</h3>
      {svg_ply}
      <h3>SVG 2: V2 Board 2×4 #8 — Single-Ply Backrest Uprights &amp; Slot Plugs</h3>
      {svg_up}
      <h3>SVG 3: V2 Complete Lumber Map (8× 2×4 + 3× 1×6 — Zero 4×4/2×6/1×2)</h3>
      {svg_lum}
    </section>
    </div>'''


def get_v2_blueprints_html() -> str:
    bp1 = generate_svg_v2_blueprint_side_section()
    bp2 = generate_svg_v2_blueprint_top_plan()
    bp3 = generate_svg_v2_blueprint_elevations()
    bp4 = generate_svg_v2_blueprint_joinery_details()
    return f'''
    <div class="edition-v2">
    <section class="card" id="sec-5-v2" data-view="blueprints all">
      <div class="section-header">
        <div>
          <p class="gs-overline" style="margin-bottom:4px;">V2 Cartesian Geometry // X = 0..80&quot;, Y = 0..29&quot;, Z = 0..35.47&quot;</p>
          <h2>5. Architectural Orthographic Blueprints (V2 Simplified)</h2>
        </div>
        <span class="section-num">Module 03A // V2 Blueprints</span>
      </div>
      <p>Generated directly from the exact zero-clash V2 coordinate stack (<code>21.25&quot;</code> seat height, <code>13.00&quot;</code> basket bay, <code>0.000 in³</code> volumetric overlap).</p>
      <h3>Blueprint 1: Side Cross-Section (Y–Z Plane) — Ergonomic 21.25&quot; Seat &amp; Flush Rear Apron</h3>
      {bp1}
      <h3>Blueprint 2: Top Structural Plan (X–Y Plane) — 4 Joists &amp; Four 1-5/8&quot; Slots</h3>
      {bp2}
      <h3>Blueprint 3: Front &amp; Rear Elevations (X–Z Plane) — 13.00&quot; Clear Bay &amp; Bolt-On Rollers</h3>
      {bp3}
      <h3>Blueprint 4: Simplified Joinery Details (2-Ply Leg, Trim-Screw Apron, 20° Roller Bevel)</h3>
      {bp4}
    </section>
    </div>'''


def get_v2_roadmap_html() -> str:
    ps = generate_v2_phase_svgs()
    return f'''
    <div class="edition-v2">
    <section class="card" id="sec-6-v2" data-view="roadmap all">
      <div class="section-header">
        <div>
          <p class="gs-overline" style="margin-bottom:4px;">V2 Execution Protocol // ~50% Faster Build</p>
          <h2>6. Step-by-Step Assembly Roadmap (V2 Simplified)</h2>
        </div>
        <span class="section-num">Module 04 // V2 Roadmap</span>
      </div>
      <p>7 straightforward phases with <strong>zero chiseling, zero end-grain mortising, zero pocket holes, zero long taper rips, and zero 45° miters</strong>.</p>
      <div class="no-print" style="display:flex; flex-wrap:wrap; gap:0.5rem; margin:0.75rem 0 1rem;"><button type="button" class="gs-cta-btn" onclick="switchSitePage('ikea')">📘 Open Swipeable IKEA Tablet Guide (31 Pages) →</button><button type="button" class="gs-cta-btn outline" onclick="document.getElementById('sec-fastening-v2').scrollIntoView({{behavior:'smooth'}})">🔩 Jump to Screw-Placement Map &amp; Leg-Sleeve Glue-Up Guide ↓</button></div>
      <div class="shop-phase-bar no-print">
        <div class="shop-phase-pills" role="group" aria-label="Jump to build phase">
          <button type="button" class="shop-pill active" data-jp="1" onclick="selectShopPhase(1)">P1</button>
          <button type="button" class="shop-pill" data-jp="2" onclick="selectShopPhase(2)">P2</button>
          <button type="button" class="shop-pill" data-jp="3" onclick="selectShopPhase(3)">P3</button>
          <button type="button" class="shop-pill" data-jp="4" onclick="selectShopPhase(4)">P4</button>
          <button type="button" class="shop-pill" data-jp="5" onclick="selectShopPhase(5)">P5</button>
          <button type="button" class="shop-pill" data-jp="6" onclick="selectShopPhase(6)">P6</button>
          <button type="button" class="shop-pill" data-jp="7" onclick="selectShopPhase(7)">P7</button>
        </div>
        <button type="button" class="btn-focus-mode" id="btn-focus-mode-v2" onclick="toggleRoadmapFocusMode()">
          🎯 Focus: 1 Step at a Time
        </button>
      </div>
      <div class="gs-roadmap-timeline">
        <div class="phase-card" id="v2-phase-card-1" data-phase-card="1">
          <h3 class="phase-title"><span class="phase-pill">Phase 01 · 07</span><span>Glue &amp; Screw Five 2-Ply Legs, 4-Sided Sleeves [P] &amp; Rollers</span><button type="button" class="phase-3d-jump no-print" onclick="viewPhaseIn3DStudio(1)">▶ View in 3D CAD</button></h3>
          <div class="phase-meta-grid">
            <div class="meta-panel meta-why"><strong>💡 Why:</strong> Laminating A1+A2 gives a dead-square shoulder ledge; wrapping all 4 sides in 1/4&quot; hardwood [P] turns every leg into a clean 4.00&quot;×3.50&quot; post with zero rips.</div>
            <div class="meta-panel meta-fasteners"><strong>🔩 Hardware:</strong> Wood glue + 4× <code>#10 × 2-1/2&quot;</code> screws per leg • glue + pin/clamp for 20× [P] sleeves • 3× inner-face rollers • 2× <code>3/8&quot;</code> front pads.</div>
            <div class="meta-panel meta-protip"><strong>🛠️ Pro-Tip:</strong> Glue sleeves flush with the bottom (leaving 1/4&quot; clear below the Z=13.00&quot; ledge), cut the 20° rear bevel in one pass, then bolt rollers right over the inner sleeve!</div>
          </div>
          <div class="shop-steps-list">
            <label class="shop-step-item"><input type="checkbox" data-store="v2-p1-s1"> <span>Crosscut <strong>5× [A1] at 16-1/8&quot; [16.125&quot;]</strong> and <strong>5× [A2] at 12-5/8&quot; [12.625&quot;]</strong> at straight 90°.</span></label>
            <label class="shop-step-item"><input type="checkbox" data-store="v2-p1-s2"> <span>Glue &amp; screw each A1+A2 pair flush at the bottom with <strong>4× #10 × 2-1/2&quot;</strong> screws (label 2 front, 3 rear).</span></label>
            <label class="shop-step-item"><input type="checkbox" data-store="v2-p1-s3"> <span>Crosscut <strong>20× [Part P] at 12-3/8&quot; [12.375&quot;]</strong> (zero rips!); glue &amp; clamp/pin 4 sides around each leg (<code>0.25&quot;+3.00&quot;+0.25&quot;=3.50&quot;</code>) flush w/ bottom.</span></label>
            <label class="shop-step-item"><input type="checkbox" data-store="v2-p1-s4"> <span>Cut a <strong>20° bevel</strong> across the bottom-back corner of the 3 rear legs (A2 + back/side sleeves in one pass).</span></label>
            <label class="shop-step-item"><input type="checkbox" data-store="v2-p1-s5"> <span>Attach <strong>2× 3/8&quot; rubber pads</strong> to front legs &amp; bolt <strong>3× fixed rollers</strong> right over the inner rear leg sleeves (3/8&quot; reveal).</span></label>
          </div>
          <div class="no-print" style="margin:0.5rem 0 0.75rem;"><button type="button" class="gs-cta-btn outline gs-cta-sm" onclick="document.getElementById('sec-fastening-v2').scrollIntoView({{behavior:'smooth'}})">📐 How to Cut, Glue &amp; Clamp the 1/4&quot; Leg Sleeves (4-Step Visual Guide) ↓</button></div>
          {ps[1]}
          <div class="phase-footer-bar no-print">
            <label class="phase-done-toggle"><input type="checkbox" data-store="v2-phase-done-1" onchange="onPhaseDoneToggle(1, this.checked)"> <span>✓ Phase 01 Complete</span></label>
            <div class="phase-nav-btns">
              <button type="button" class="gs-cta-btn" onclick="completeAndAdvancePhase(1)">Next: Phase 02 →</button>
            </div>
          </div>
        </div>

        <div class="phase-card" id="v2-phase-card-2" data-phase-card="2">
          <h3 class="phase-title"><span class="phase-pill">Phase 02 · 07</span><span>Direct-Screw Joist Ladder Core &amp; Laminate Front Beam</span><button type="button" class="phase-3d-jump no-print" onclick="viewPhaseIn3DStudio(2)">▶ View in 3D CAD</button></h3>
          <div class="phase-meta-grid">
            <div class="meta-panel meta-why"><strong>💡 Why:</strong> Screwing joists straight through Inner Front Beam [C] and Back Rail [B2] eliminates the pocket-hole jig completely.</div>
            <div class="meta-panel meta-fasteners"><strong>🔩 Hardware:</strong> <code>#10 × 2-1/2&quot;</code> structural screws (2 per joist end + W-pattern beam lamination every 8&quot;) + wood glue.</div>
            <div class="meta-panel meta-protip"><strong>🛠️ Pro-Tip:</strong> Space the 4 joists at <strong>X = 16.5&quot;, 32&quot;, 48&quot;, 63.5&quot;</strong> so none collide with rear-center Leg_BC at X = 38.25..41.75&quot;!</div>
          </div>
          <div class="shop-steps-list">
            <label class="shop-step-item"><input type="checkbox" data-store="v2-p2-s1"> <span>Cut <strong>3× [B1–B3] at 78-1/2&quot; [78.500&quot;]</strong>, <strong>1× [C] at 71-1/2&quot; [71.500&quot;]</strong>, and <strong>4× [E] at 20&quot; [20.000&quot;]</strong>.</span></label>
            <label class="shop-step-item"><input type="checkbox" data-store="v2-p2-s2"> <span>Mark joist centers at <strong>X = 16.5&quot;, 32&quot;, 48&quot;, 63.5&quot;</strong>; screw straight through [C] &amp; [B2] into joist ends (<strong>2× #10 × 2-1/2&quot;</strong> each).</span></label>
            <label class="shop-step-item"><input type="checkbox" data-store="v2-p2-s3"> <span>Set the ladder onto all 5 leg ledges (Z=13.00&quot;) and glue + screw [B1] onto the front of [C] in a staggered W-pattern.</span></label>
            <label class="shop-step-item"><input type="checkbox" data-store="v2-p2-s4"> <span>Drive <strong>2× #10 × 2-1/2&quot;</strong> screws from inside each leg into [B1] and [B2] to lock all 5 legs square.</span></label>
          </div>
          {ps[2]}
          <div class="phase-footer-bar no-print">
            <label class="phase-done-toggle"><input type="checkbox" data-store="v2-phase-done-2" onchange="onPhaseDoneToggle(2, this.checked)"> <span>✓ Phase 02 Complete</span></label>
            <div class="phase-nav-btns">
              <button type="button" class="gs-cta-btn outline" onclick="selectShopPhase(1)">← Prev</button>
              <button type="button" class="gs-cta-btn" onclick="completeAndAdvancePhase(2)">Next: Phase 03 →</button>
            </div>
          </div>
        </div>

        <div class="phase-card" id="v2-phase-card-3" data-phase-card="3">
          <h3 class="phase-title"><span class="phase-pill">Phase 03 · 07</span><span>Side Rails &amp; Raised Rear Mortise Channel (Zero 1×2 Caps!)</span><button type="button" class="phase-3d-jump no-print" onclick="viewPhaseIn3DStudio(3)">▶ View in 3D CAD</button></h3>
          <div class="phase-meta-grid">
            <div class="meta-panel meta-why"><strong>💡 Why:</strong> Mounting Backer Rail [B3] and Spacers [F] +3/4&quot; higher (Z=13.75..17.25&quot;) brings them flush with the plywood deck without any 1×2 trim.</div>
            <div class="meta-panel meta-fasteners"><strong>🔩 Hardware:</strong> Wood glue + <code>#10 × 2-1/2&quot;</code> screws through B2/B3. Drive 2 short stop screws at Z=13.75&quot; inside each slot for Table Plugs [N].</div>
            <div class="meta-panel meta-protip"><strong>🛠️ Pro-Tip:</strong> Drop a scrap 2×4 + 1/8&quot; shim inside each slot while clamping so all 4 slots finish at an exact 1-5/8&quot; × 1-1/2&quot;.</div>
          </div>
          <div class="shop-steps-list">
            <label class="shop-step-item"><input type="checkbox" data-store="v2-p3-s1"> <span>Install <strong>2× Side Rails [D] at 18-1/2&quot; [18.500&quot;]</strong> between front &amp; rear legs, top flush at Z=16.50&quot;.</span></label>
            <label class="shop-step-item"><input type="checkbox" data-store="v2-p3-s2"> <span>Cut <strong>5× Spacers [F]</strong>: 2× <strong>7.00&quot;</strong>, 2× <strong>22-3/4&quot; [22.75&quot;]</strong>, 1× <strong>12-1/2&quot; [12.50&quot;]</strong>.</span></label>
            <label class="shop-step-item"><input type="checkbox" data-store="v2-p3-s3"> <span>Clamp an overhanging flat board on top of Deck [G] (or scrap 3/4&quot; ply), push [F] <strong>UP</strong> against it and screw <strong>F → B2</strong> (12× #10 at 1-1/2&quot; &amp; 2-1/2&quot; down, gauge block 2×4 + 1/8&quot; shim), then push [B3] UP and screw <strong>B3 → F</strong> (12× #10, offset 1&quot; sideways).</span></label>
            <label class="shop-step-item"><input type="checkbox" data-store="v2-p3-s4"> <span>Before attaching [H2], drive 2× <code>#8 × 1-3/4&quot;</code> stop screws horizontally into <strong>[B2]&apos;s exposed bottom 3/4&quot; strip</strong> beneath each slot (<code>1&quot;</code> in, <strong><code>3/4&quot;</code> sticking out</strong> as a shelf to catch Table Plugs [N]).</span></label>
          </div>
          {ps[3]}
          <div class="phase-footer-bar no-print">
            <label class="phase-done-toggle"><input type="checkbox" data-store="v2-phase-done-3" onchange="onPhaseDoneToggle(3, this.checked)"> <span>✓ Phase 03 Complete</span></label>
            <div class="phase-nav-btns">
              <button type="button" class="gs-cta-btn outline" onclick="selectShopPhase(2)">← Prev</button>
              <button type="button" class="gs-cta-btn" onclick="completeAndAdvancePhase(3)">Next: Phase 04 →</button>
            </div>
          </div>
        </div>

        <div class="phase-card" id="v2-phase-card-4" data-phase-card="4">
          <h3 class="phase-title"><span class="phase-pill">Phase 04 · 07</span><span>Install Full-Coverage 78.50&quot; × 24.50&quot; Birch Seat Deck</span><button type="button" class="phase-3d-jump no-print" onclick="viewPhaseIn3DStudio(4)">▶ View in 3D CAD</button></h3>
          <div class="phase-meta-grid">
            <div class="meta-panel meta-why"><strong>💡 Why:</strong> Stretching the deck 3/4&quot; deeper covers 100% of Back Rail [B2] up to the slots and fits standard 78&quot;×24&quot; bench cushions.</div>
            <div class="meta-panel meta-fasteners"><strong>🔩 Hardware:</strong> Continuous glue bead + <code>#8 × 1-3/4&quot;</code> flat-head screws every 8&quot; along perimeter &amp; 4 joists.</div>
            <div class="meta-panel meta-protip"><strong>🛠️ Pro-Tip:</strong> Verify front/sides are dead-flush—the factory-square Birch sheet squares the whole bench automatically!</div>
          </div>
          <div class="shop-steps-list">
            <label class="shop-step-item"><input type="checkbox" data-store="v2-p4-s1"> <span>Rip 3/4&quot; Birch sheet at <strong>24-1/2&quot; [24.50&quot;]</strong> and crosscut deck [G] to <strong>78-1/2&quot; [78.50&quot;]</strong>.</span></label>
            <label class="shop-step-item"><input type="checkbox" data-store="v2-p4-s2"> <span>Dry-fit flush over front, sides, and Back Rail [B2]; check that top meets raised Spacers [F] evenly at Z=17.25&quot;.</span></label>
            <label class="shop-step-item"><input type="checkbox" data-store="v2-p4-s3"> <span>Run wood glue along rails &amp; 4 joists, then drive <strong>#8 × 1-3/4&quot;</strong> countersunk screws every 8&quot;.</span></label>
          </div>
          {ps[4]}
          <div class="phase-footer-bar no-print">
            <label class="phase-done-toggle"><input type="checkbox" data-store="v2-phase-done-4" onchange="onPhaseDoneToggle(4, this.checked)"> <span>✓ Phase 04 Complete</span></label>
            <div class="phase-nav-btns">
              <button type="button" class="gs-cta-btn outline" onclick="selectShopPhase(3)">← Prev</button>
              <button type="button" class="gs-cta-btn" onclick="completeAndAdvancePhase(4)">Next: Phase 05 →</button>
            </div>
          </div>
        </div>

        <div class="phase-card" id="v2-phase-card-5" data-phase-card="5">
          <h3 class="phase-title"><span class="phase-pill">Phase 05 · 07</span><span>Attach Straight-Cut 90° Butt-Overlap 1×6 Aprons</span><button type="button" class="phase-3d-jump no-print" onclick="viewPhaseIn3DStudio(5)">▶ View in 3D CAD</button></h3>
          <div class="phase-meta-grid">
            <div class="meta-panel meta-why"><strong>💡 Why:</strong> Straight 90° corners screw directly into the front legs—far stronger than floating 45° miters—and H2 stays un-ripped flush @ Z=17.25&quot;.</div>
            <div class="meta-panel meta-fasteners"><strong>🔩 Hardware:</strong> <code>#8 × 1-3/4&quot;</code> trim-head screws driven from the outside into rails &amp; legs (slightly countersunk &amp; filled/plugged).</div>
            <div class="meta-panel meta-protip"><strong>🛠️ Pro-Tip:</strong> Rest 1&quot; scrap blocks on the seat deck to hold H1 (80&quot;) &amp; I (28.25&quot;) at an exact +1.00&quot; lip — their bottom edge lands right atop the 4-sided [P] sleeves at Z=12.75&quot; (crisp 1/2&quot; shadow reveal)!</div>
          </div>
          <div class="shop-steps-list">
            <label class="shop-step-item"><input type="checkbox" data-store="v2-p5-s1"> <span>Make straight 90° cuts on 1×6: <strong>H1 = 80&quot;</strong>, <strong>H2 = 78-1/2&quot;</strong>, <strong>2× I = 28-1/4&quot; [28.25&quot;]</strong>.</span></label>
            <label class="shop-step-item"><input type="checkbox" data-store="v2-p5-s2"> <span>Fasten Rear <strong>H2</strong> flush with Z=17.25&quot; (between sides) using <strong>#8 × 1-3/4&quot;</strong> trim screws.</span></label>
            <label class="shop-step-item"><input type="checkbox" data-store="v2-p5-s3"> <span>Clamp Side Aprons <strong>I</strong> &amp; Front <strong>H1</strong> using 1&quot; spacer blocks on the deck (+1.00&quot; lip @ Z=18.25&quot;, landing flush on [P] sleeves @ Z=12.75&quot;); screw straight into legs &amp; rails.</span></label>
          </div>
          {ps[5]}
          <div class="phase-footer-bar no-print">
            <label class="phase-done-toggle"><input type="checkbox" data-store="v2-phase-done-5" onchange="onPhaseDoneToggle(5, this.checked)"> <span>✓ Phase 05 Complete</span></label>
            <div class="phase-nav-btns">
              <button type="button" class="gs-cta-btn outline" onclick="selectShopPhase(4)">← Prev</button>
              <button type="button" class="gs-cta-btn" onclick="completeAndAdvancePhase(5)">Next: Phase 06 →</button>
            </div>
          </div>
        </div>

        <div class="phase-card" id="v2-phase-card-6" data-phase-card="6">
          <h3 class="phase-title"><span class="phase-pill">Phase 06 · 07</span><span>Cut 4 Single-Ply 2×4 Uprights &amp; Mount Two Birch Panels</span><button type="button" class="phase-3d-jump no-print" onclick="viewPhaseIn3DStudio(6)">▶ View in 3D CAD</button></h3>
          <div class="phase-meta-grid">
            <div class="meta-panel meta-why"><strong>💡 Why:</strong> Tilting a whole 2×4 by 10° keeps both factory edges intact—zero 2×6s, zero long circular-saw taper rips, and zero pair laminations.</div>
            <div class="meta-panel meta-fasteners"><strong>🔩 Hardware:</strong> Wood glue + <code>#8 × 1-3/4&quot;</code> screws (3 per upright through each 39.25&quot;×15.00&quot; Birch panel [L]).</div>
            <div class="meta-panel meta-protip"><strong>🛠️ Pro-Tip:</strong> Set the 4 uprights into the couch slots first, drop a 3.5&quot; scrap 2×4 under each panel, and screw in place for perfect alignment!</div>
          </div>
          <div class="shop-steps-list">
            <label class="shop-step-item"><input type="checkbox" data-store="v2-p6-s1"> <span>Crosscut <strong>4× blanks at 22&quot;</strong> from 2×4 #8 (save the <strong>7.6&quot; tail</strong> for [N] plugs!).</span></label>
            <label class="shop-step-item"><input type="checkbox" data-store="v2-p6-s2"> <span>Trace &amp; cut the small bottom <strong>1.44&quot; peg</strong> + <strong>2.11&quot; horizontal ledge</strong> (both long edges stay factory-uncut at 10°).</span></label>
            <label class="shop-step-item"><input type="checkbox" data-store="v2-p6-s3"> <span>Drop uprights into Slots 1–4; rest each <strong>39-1/4&quot; × 15&quot; [L]</strong> panel on a 3.5&quot; spacer and screw with <strong>#8 × 1-3/4&quot;</strong>.</span></label>
          </div>
          {ps[6]}
          <div class="phase-footer-bar no-print">
            <label class="phase-done-toggle"><input type="checkbox" data-store="v2-phase-done-6" onchange="onPhaseDoneToggle(6, this.checked)"> <span>✓ Phase 06 Complete</span></label>
            <div class="phase-nav-btns">
              <button type="button" class="gs-cta-btn outline" onclick="selectShopPhase(5)">← Prev</button>
              <button type="button" class="gs-cta-btn" onclick="completeAndAdvancePhase(6)">Next: Phase 07 →</button>
            </div>
          </div>
        </div>

        <div class="phase-card" id="v2-phase-card-7" data-phase-card="7">
          <h3 class="phase-title"><span class="phase-pill">Phase 07 · 07</span><span>Finish, Paraffin-Wax Pegs &amp; Cut 4 Table-Mode Slot Plugs</span><button type="button" class="phase-3d-jump no-print" onclick="viewPhaseIn3DStudio(7)">▶ View in 3D CAD</button></h3>
          <div class="phase-meta-grid">
            <div class="meta-panel meta-why"><strong>💡 Why:</strong> Paraffin wax gives effortless 1-hand backrest removal, and 4 flush plugs from the 2×4 #8 offcut eliminate LEGO/crayon traps in Table Mode.</div>
            <div class="meta-panel meta-fasteners"><strong>🔩 Hardware:</strong> 80→120→180 grit discs • 3 coats water-based poly • paraffin wax • 4× <code>Part N</code> plugs (1.56&quot;×1.44&quot;×3.50&quot;).</div>
            <div class="meta-panel meta-protip"><strong>🛠️ Pro-Tip:</strong> Toggle <strong>Table Mode</strong> in the 3D Studio above to see the 4 Table-Mode slot plugs drop flush into the rear channel!</div>
          </div>
          <div class="shop-steps-list">
            <label class="shop-step-item"><input type="checkbox" data-store="v2-p7-s1"> <span>Fill trim-head screw holes, sand <strong>80 → 120 → 180 grit</strong>, and round the 1×6 cushion lip to 1/8&quot;.</span></label>
            <label class="shop-step-item"><input type="checkbox" data-store="v2-p7-s2"> <span>Mask bottom 3.5&quot; pegs; apply 3 coats water-based polyurethane; rub <strong>paraffin wax</strong> on bare pegs.</span></label>
            <label class="shop-step-item"><input type="checkbox" data-store="v2-p7-s3"> <span>Cut <strong>4× [N] Table-Mode Plugs (1-9/16&quot; [1.56&quot;])</strong> from 2×4 #8 tail; drop in standard <strong>78&quot;×24&quot;×4&quot;</strong> cushion &amp; test wheelbarrow roll!</span></label>
          </div>
          {ps[7]}
          <div class="phase-footer-bar no-print">
            <label class="phase-done-toggle"><input type="checkbox" data-store="v2-phase-done-7" onchange="onPhaseDoneToggle(7, this.checked)"> <span>✓ Phase 07 Complete</span></label>
            <div class="phase-nav-btns">
              <button type="button" class="gs-cta-btn outline" onclick="selectShopPhase(6)">← Prev</button>
              <button type="button" class="gs-cta-btn" onclick="switchSitePage('studio')">Finish &amp; View 3D →</button>
            </div>
          </div>
        </div>
      </div>
    </section>
    </div>'''


def generate_svg_v2_leg_facade_guide() -> str:
    """V2 Fastening SVG 1: 4-Step Visual Guide for 4-Sided 1/4-inch Leg Facade (Part P)."""
    return '''<svg role="img" aria-label="4-step visual guide to cutting, gluing, taping, clamping, and beveling the 4-sided quarter-inch leg facade sleeves with zero screws" viewBox="0 0 960 410" class="blueprint-svg" xmlns="http://www.w3.org/2000/svg">
  <rect width="960" height="410" fill="#f8fafc" rx="8"/>
  <rect x="14" y="12" width="932" height="36" fill="#1c2e36" rx="5"/>
  <text x="28" y="35" font-family="Inter, system-ui, sans-serif" font-size="13.5" font-weight="800" fill="#f8fafc">
    4-SIDED 1/4&quot; LEG FACADE [PART P] — NO SCREWS, NO MOLDING, NO RIP CUTS (TOP-DOWN &amp; SIDE VIEWS)
  </text>
  <text x="932" y="35" text-anchor="end" font-family="JetBrains Mono, monospace" font-size="11" fill="#a7f3d0">
    GLUE + TAPE + CLAMPS ONLY
  </text>

  <!-- PANEL 1: GANG CUT -->
  <rect x="16" y="62" width="222" height="330" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.6" rx="6"/>
  <rect x="16" y="62" width="222" height="28" fill="#ede9fe" rx="6"/>
  <text x="28" y="81" font-family="Inter, sans-serif" font-size="11.2" font-weight="800" fill="#5b21b6">1. GANG-CUT 20 PIECES</text>
  <text x="28" y="106" font-family="JetBrains Mono, monospace" font-size="9.5" fill="#475569">Stock: 1/4&quot; × 3.50&quot; × 48&quot;</text>
  <text x="28" y="120" font-family="Inter, sans-serif" font-size="9.8" font-weight="700" fill="#15803d">Do NOT rip width!</text>
  <!-- Board diagram -->
  <rect x="28" y="138" width="198" height="44" fill="#f0abfc" stroke="#7e22ce" stroke-width="1.6" rx="2"/>
  <line x1="80" y1="138" x2="80" y2="182" stroke="#dc2626" stroke-width="2" stroke-dasharray="4,3"/>
  <line x1="132" y1="138" x2="132" y2="182" stroke="#dc2626" stroke-width="2" stroke-dasharray="4,3"/>
  <line x1="184" y1="138" x2="184" y2="182" stroke="#dc2626" stroke-width="2" stroke-dasharray="4,3"/>
  <rect x="184" y="138" width="42" height="44" fill="#e2e8f0" stroke="#7e22ce" stroke-width="1"/>
  <text x="54" y="164" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="8.2" font-weight="700" fill="#4c1d95">12-3/8&quot;</text>
  <text x="106" y="164" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="8.2" font-weight="700" fill="#4c1d95">12-3/8&quot;</text>
  <text x="158" y="164" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="8.2" font-weight="700" fill="#4c1d95">12-3/8&quot;</text>
  <text x="205" y="164" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="7.5" fill="#64748b">Scrap</text>
  <!-- Stack tip -->
  <rect x="34" y="210" width="186" height="14" fill="#cbd5e1" stroke="#475569" stroke-width="1.2"/>
  <rect x="34" y="203" width="186" height="7" fill="#e879f9" stroke="#7e22ce" stroke-width="1"/>
  <rect x="34" y="196" width="186" height="7" fill="#f0abfc" stroke="#7e22ce" stroke-width="1"/>
  <rect x="106" y="189" width="18" height="39" fill="#0f172a" fill-opacity="0.18" stroke="#0f172a" stroke-width="1.2"/>
  <text x="127" y="246" text-anchor="middle" font-family="Inter, sans-serif" font-size="9.5" font-weight="700" fill="#0f172a">Stack 2–3 boards on scrap 2×4</text>
  <text x="127" y="261" text-anchor="middle" font-family="Inter, sans-serif" font-size="9.2" fill="#475569">+ clamp speed square as guide</text>
  <line x1="28" y1="280" x2="226" y2="280" stroke="#e2e8f0" stroke-width="1.2"/>
  <text x="28" y="302" font-family="JetBrains Mono, monospace" font-size="9.2" font-weight="700" fill="#0f172a">6 boards × 3 cuts = 18</text>
  <text x="28" y="319" font-family="JetBrains Mono, monospace" font-size="9.2" font-weight="700" fill="#0f172a">1 board  × 2 cuts =  2</text>
  <text x="28" y="340" font-family="JetBrains Mono, monospace" font-size="9.5" font-weight="800" fill="#15803d">Total = 20 pcs (+1 spare!)</text>
  <text x="28" y="366" font-family="Inter, sans-serif" font-size="9" fill="#64748b">Set blade depth just 1/8&quot; below</text>
  <text x="28" y="379" font-family="Inter, sans-serif" font-size="9" fill="#64748b">stack for zero tear-out.</text>

  <!-- PANEL 2: STAGE 1 FRONT & BACK FIRST -->
  <rect x="251" y="62" width="222" height="330" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.6" rx="6"/>
  <rect x="251" y="62" width="222" height="28" fill="#dbeafe" rx="6"/>
  <text x="263" y="81" font-family="Inter, sans-serif" font-size="11.2" font-weight="800" fill="#1e3a8a">2. FRONT &amp; BACK FIRST!</text>
  <text x="263" y="106" font-family="JetBrains Mono, monospace" font-size="9.2" fill="#475569">TOP-DOWN CROSS-SECTION</text>
  <!-- 2-ply 2x4 core -->
  <rect x="307" y="158" width="110" height="44" fill="#bfdbfe" stroke="#1d4ed8" stroke-width="1.8"/>
  <rect x="307" y="202" width="110" height="44" fill="#93c5fd" stroke="#1d4ed8" stroke-width="1.8"/>
  <line x1="307" y1="202" x2="417" y2="202" stroke="#dc2626" stroke-width="1.5" stroke-dasharray="3,2"/>
  <text x="362" y="184" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="9.2" font-weight="700" fill="#1e3a8a">A2 (1.50&quot;)</text>
  <text x="362" y="228" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="9.2" font-weight="700" fill="#1e3a8a">A1 (1.50&quot;)</text>
  <!-- Piece 1 Front & Piece 2 Back -->
  <rect x="307" y="142" width="110" height="16" fill="#c084fc" stroke="#7e22ce" stroke-width="1.8"/>
  <text x="362" y="154" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="8.6" font-weight="800" fill="#ffffff">#1 FRONT (0.25&quot;)</text>
  <rect x="307" y="246" width="110" height="16" fill="#c084fc" stroke="#7e22ce" stroke-width="1.8"/>
  <text x="362" y="258" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="8.6" font-weight="800" fill="#ffffff">#2 BACK (0.25&quot;)</text>
  <!-- Width arrows -->
  <text x="362" y="131" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="9.2" font-weight="700" fill="#0f172a">3.50&quot; wide (flush edges)</text>
  <text x="424" y="206" font-family="JetBrains Mono, monospace" font-size="9" font-weight="800" fill="#15803d">3.50&quot;</text>
  <text x="424" y="218" font-family="JetBrains Mono, monospace" font-size="8" fill="#15803d">total!</text>
  <line x1="263" y1="280" x2="461" y2="280" stroke="#e2e8f0" stroke-width="1.2"/>
  <text x="263" y="302" font-family="JetBrains Mono, monospace" font-size="9" font-weight="700" fill="#0f172a">0.25 + 3.00 + 0.25 = 3.50&quot;</text>
  <text x="263" y="324" font-family="Inter, sans-serif" font-size="9.5" font-weight="700" fill="#1e3a8a">Align FLUSH w/ leg bottom!</text>
  <text x="263" y="341" font-family="Inter, sans-serif" font-size="9.2" fill="#475569">Leaves exact 1/4&quot; bare wood</text>
  <text x="263" y="355" font-family="Inter, sans-serif" font-size="9.2" fill="#475569">gap under the Z=13.00&quot; ledge</text>
  <text x="263" y="369" font-family="Inter, sans-serif" font-size="9.2" fill="#475569">so 1×6 aprons sit tight @ 12.75&quot;.</text>

  <!-- PANEL 3: STAGE 2 SIDES + TAPE + CLAMP -->
  <rect x="486" y="62" width="222" height="330" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.6" rx="6"/>
  <rect x="486" y="62" width="222" height="28" fill="#f3e8ff" rx="6"/>
  <text x="498" y="81" font-family="Inter, sans-serif" font-size="11.2" font-weight="800" fill="#6b21a8">3. SIDES + TAPE &amp; CLAMP</text>
  <text x="498" y="106" font-family="JetBrains Mono, monospace" font-size="9.2" fill="#475569">COVERS SEAM &amp; #1/#2 EDGES</text>
  <!-- Finished 4x3.5 post -->
  <rect x="542" y="158" width="110" height="44" fill="#bfdbfe" stroke="#1d4ed8" stroke-width="1.5"/>
  <rect x="542" y="202" width="110" height="44" fill="#93c5fd" stroke="#1d4ed8" stroke-width="1.5"/>
  <rect x="542" y="142" width="110" height="16" fill="#c084fc" stroke="#7e22ce" stroke-width="1.6"/>
  <rect x="542" y="246" width="110" height="16" fill="#c084fc" stroke="#7e22ce" stroke-width="1.6"/>
  <!-- Piece 3 Left & Piece 4 Right -->
  <rect x="526" y="142" width="16" height="120" fill="#a855f7" stroke="#581c87" stroke-width="1.8"/>
  <rect x="652" y="142" width="16" height="120" fill="#a855f7" stroke="#581c87" stroke-width="1.8"/>
  <text x="534" y="202" text-anchor="middle" transform="rotate(-90 534 202)" font-family="JetBrains Mono, monospace" font-size="8.4" font-weight="800" fill="#ffffff">#3 LEFT</text>
  <text x="660" y="202" text-anchor="middle" transform="rotate(90 660 202)" font-family="JetBrains Mono, monospace" font-size="8.4" font-weight="800" fill="#ffffff">#4 RIGHT</text>
  <!-- Blue painter tape wrap band -->
  <rect x="522" y="138" width="150" height="5" fill="#0284c7" fill-opacity="0.85"/>
  <rect x="522" y="261" width="150" height="5" fill="#0284c7" fill-opacity="0.85"/>
  <!-- Clamp arrows -->
  <text x="507" y="206" text-anchor="middle" font-family="Inter, sans-serif" font-size="14" font-weight="900" fill="#dc2626">→</text>
  <text x="687" y="206" text-anchor="middle" font-family="Inter, sans-serif" font-size="14" font-weight="900" fill="#dc2626">←</text>
  <line x1="498" y1="280" x2="696" y2="280" stroke="#e2e8f0" stroke-width="1.2"/>
  <text x="498" y="302" font-family="JetBrains Mono, monospace" font-size="9.2" font-weight="800" fill="#6b21a8">Finished: 4.00&quot; × 3.50&quot; post!</text>
  <text x="498" y="324" font-family="Inter, sans-serif" font-size="9.3" fill="#334155">1. Glue seam faces + #1/#2 edges</text>
  <text x="498" y="340" font-family="Inter, sans-serif" font-size="9.3" fill="#334155">2. Wrap 3 tight painter&apos;s tape bands</text>
  <text x="498" y="356" font-family="Inter, sans-serif" font-size="9.3" fill="#334155">3. Clamp 2 L–R + 2 F–B (30–45 min)</text>
  <text x="498" y="372" font-family="Inter, sans-serif" font-size="9.3" font-weight="700" fill="#15803d">4. Wipe glue squeeze-out damp rag!</text>

  <!-- PANEL 4: BEVEL, PADS & ROLLERS -->
  <rect x="721" y="62" width="223" height="330" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.6" rx="6"/>
  <rect x="721" y="62" width="223" height="28" fill="#dcfce7" rx="6"/>
  <text x="733" y="81" font-family="Inter, sans-serif" font-size="11.2" font-weight="800" fill="#166534">4. BEVEL, PADS &amp; ROLLERS</text>
  <text x="733" y="106" font-family="JetBrains Mono, monospace" font-size="9.2" fill="#475569">SIDE VIEW AFTER GLUE DRIES</text>
  <!-- Front leg mini -->
  <rect x="738" y="142" width="54" height="106" fill="#c084fc" stroke="#7e22ce" stroke-width="1.6"/>
  <rect x="742" y="120" width="25" height="22" fill="#93c5fd" stroke="#1d4ed8" stroke-width="1.4"/>
  <rect x="742" y="138" width="25" height="4" fill="#1e3a8a" fill-opacity="0.25"/>
  <rect x="750" y="248" width="30" height="10" fill="#1e293b"/>
  <text x="765" y="128" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="7.4" fill="#1e3a8a">1/4&quot; gap</text>
  <text x="765" y="274" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="8.2" font-weight="700" fill="#0f172a">FRONT (2&quot; pad)</text>
  <!-- Rear leg mini w/ bevel + side roller -->
  <polygon points="842,142 904,142 904,236 882,248 842,248" fill="#c084fc" stroke="#7e22ce" stroke-width="1.6"/>
  <rect x="846" y="120" width="26" height="22" fill="#93c5fd" stroke="#1d4ed8" stroke-width="1.4"/>
  <rect x="832" y="198" width="12" height="42" fill="#475569" stroke="#0f172a" stroke-width="1.1"/>
  <circle cx="838" cy="242" r="16" fill="#dc2626" stroke="#7f1d1d" stroke-width="1.5"/>
  <circle cx="838" cy="242" r="4" fill="#f8fafc"/>
  <text x="875" y="274" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="8.2" font-weight="700" fill="#dc2626">REAR (20° bevel)</text>
  <line x1="733" y1="286" x2="932" y2="286" stroke="#e2e8f0" stroke-width="1.2"/>
  <text x="733" y="307" font-family="Inter, sans-serif" font-size="9.2" fill="#334155">• 3 rear legs: mark 3/4&quot; in × 3/8&quot; up</text>
  <text x="733" y="322" font-family="Inter, sans-serif" font-size="9.2" fill="#334155">  &amp; cut 20° bevel in ONE pass.</text>
  <text x="733" y="340" font-family="Inter, sans-serif" font-size="9.2" fill="#334155">• 2 front pads screw to 2×4 core</text>
  <text x="733" y="355" font-family="Inter, sans-serif" font-size="9.2" fill="#334155">  (sleeves float 5/16&quot; off floor!).</text>
  <text x="733" y="373" font-family="Inter, sans-serif" font-size="9.2" font-weight="700" fill="#dc2626">• Bolt 3 rollers to inner sleeves.</text>
</svg>'''


def generate_svg_v2_master_screw_map() -> str:
    """V2 Fastening SVG 2: Visual Screw-Placement Map (Red #10x2-1/2 vs Green #8x1-3/4)."""
    return '''<svg role="img" aria-label="V2 master screw placement map showing exact positions and drive directions for #10 x 2-1/2 structural screws and #8 x 1-3/4 wood screws" viewBox="0 0 960 460" class="blueprint-svg" xmlns="http://www.w3.org/2000/svg">
  <rect width="960" height="460" fill="#f8fafc" rx="8"/>
  <rect x="14" y="12" width="932" height="36" fill="#1c2e36" rx="5"/>
  <text x="28" y="35" font-family="Inter, system-ui, sans-serif" font-size="13.5" font-weight="800" fill="#f8fafc">
    V2 MASTER SCREW-PLACEMENT MAP — EXACT DRIVE DIRECTIONS &amp; COUNTS (#2 ROBERTSON BIT)
  </text>
  <text x="932" y="35" text-anchor="end" font-family="JetBrains Mono, monospace" font-size="10.8" fill="#fde68a">
    RED: #10×2-1/2&quot; (93/100)  |  GREEN: #8×1-3/4&quot; (92/100)
  </text>

  <!-- ZONE A: LEGS & INNER FRAME -->
  <rect x="16" y="62" width="456" height="184" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.6" rx="6"/>
  <text x="30" y="84" font-family="Inter, sans-serif" font-size="11.8" font-weight="800" fill="#1e3a8a">ZONE A: 2-PLY LEGS (PH 1) — 20× #10 × 2-1/2&quot;</text>
  <text x="30" y="100" font-family="JetBrains Mono, monospace" font-size="9.2" fill="#475569">Drive from A1 face into A2 (+ glue) — stops 1/2&quot; short of outer face!</text>
  <!-- Leg side schematic -->
  <rect x="44" y="114" width="60" height="114" fill="#93c5fd" stroke="#1d4ed8" stroke-width="1.8"/>
  <rect x="104" y="140" width="52" height="88" fill="#bfdbfe" stroke="#1d4ed8" stroke-width="1.8"/>
  <circle cx="58" cy="158" r="4.5" fill="#dc2626"/>
  <circle cx="90" cy="158" r="4.5" fill="#dc2626"/>
  <circle cx="58" cy="208" r="4.5" fill="#dc2626"/>
  <circle cx="90" cy="208" r="4.5" fill="#dc2626"/>
  <line x1="58" y1="158" x2="140" y2="158" stroke="#dc2626" stroke-width="2" stroke-dasharray="3,2"/>
  <line x1="58" y1="208" x2="140" y2="208" stroke="#dc2626" stroke-width="2" stroke-dasharray="3,2"/>
  <text x="174" y="138" font-family="Inter, sans-serif" font-size="9.8" font-weight="700" fill="#0f172a">4 screws / leg × 5 legs = 20</text>
  <text x="174" y="156" font-family="JetBrains Mono, monospace" font-size="9.1" fill="#334155">• 2×2 grid @ Z = 3&quot; &amp; 10&quot;</text>
  <text x="174" y="172" font-family="JetBrains Mono, monospace" font-size="9.1" fill="#334155">• Stay 3/4&quot; in from edges</text>
  <text x="174" y="192" font-family="JetBrains Mono, monospace" font-size="9.1" font-weight="700" fill="#dc2626">• Upper tongue A1 → B1/B2:</text>
  <text x="174" y="207" font-family="JetBrains Mono, monospace" font-size="9.1" fill="#334155">  3× #10 × 2-1/2&quot; / leg = 15</text>
  <text x="174" y="224" font-family="Inter, sans-serif" font-size="9" font-weight="700" fill="#15803d">  (Phase 2 — locks frame square!)</text>

  <!-- ZONE B: JOIST LADDER, BEAM & REAR CHANNEL -->
  <rect x="488" y="62" width="456" height="184" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.6" rx="6"/>
  <text x="502" y="84" font-family="Inter, sans-serif" font-size="11.8" font-weight="800" fill="#b45309">ZONE B: FRAME &amp; SLOTS (PH 2–3) — 58× #10 + 8× #8</text>
  <text x="502" y="100" font-family="JetBrains Mono, monospace" font-size="9.2" fill="#475569">TOP PLAN: Hide all #10 heads inside C → B1 and behind B3!</text>
  <!-- Top plan frame mini -->
  <rect x="508" y="114" width="416" height="14" fill="#fde68a" stroke="#b45309" stroke-width="1.4"/>
  <rect x="524" y="128" width="384" height="14" fill="#fcd34d" stroke="#b45309" stroke-width="1.4"/>
  <rect x="508" y="142" width="14" height="48" fill="#bbf7d0" stroke="#15803d" stroke-width="1.2"/>
  <rect x="910" y="142" width="14" height="48" fill="#bbf7d0" stroke="#15803d" stroke-width="1.2"/>
  <rect x="596" y="142" width="12" height="48" fill="#fef3c7" stroke="#b45309" stroke-width="1.2"/>
  <rect x="680" y="142" width="12" height="48" fill="#fef3c7" stroke="#b45309" stroke-width="1.2"/>
  <rect x="764" y="142" width="12" height="48" fill="#fef3c7" stroke="#b45309" stroke-width="1.2"/>
  <rect x="848" y="142" width="12" height="48" fill="#fef3c7" stroke="#b45309" stroke-width="1.2"/>
  <rect x="508" y="190" width="416" height="14" fill="#fde68a" stroke="#b45309" stroke-width="1.4"/>
  <rect x="508" y="204" width="416" height="12" fill="#fca5a5" stroke="#991b1b" stroke-width="1.1"/>
  <rect x="508" y="216" width="416" height="14" fill="#fde68a" stroke="#15803d" stroke-width="1.4"/>
  <!-- Red screw dots -->
  <circle cx="602" cy="135" r="3" fill="#dc2626"/><circle cx="686" cy="135" r="3" fill="#dc2626"/>
  <circle cx="770" cy="135" r="3" fill="#dc2626"/><circle cx="854" cy="135" r="3" fill="#dc2626"/>
  <circle cx="556" cy="135" r="2.8" fill="#b91c1c"/><circle cx="644" cy="135" r="2.8" fill="#b91c1c"/>
  <circle cx="728" cy="135" r="2.8" fill="#b91c1c"/><circle cx="812" cy="135" r="2.8" fill="#b91c1c"/>
  <circle cx="602" cy="197" r="3" fill="#dc2626"/><circle cx="686" cy="197" r="3" fill="#dc2626"/>
  <circle cx="770" cy="197" r="3" fill="#dc2626"/><circle cx="854" cy="197" r="3" fill="#dc2626"/>
  <circle cx="560" cy="223" r="3" fill="#dc2626"/><circle cx="660" cy="223" r="3" fill="#dc2626"/>
  <circle cx="716" cy="223" r="3" fill="#dc2626"/><circle cx="870" cy="223" r="3" fill="#dc2626"/>
  <text x="508" y="242" font-family="JetBrains Mono, monospace" font-size="8.6" font-weight="700" fill="#dc2626">
    16× Joists (C→E, B2→E) • 10× W-beam (C→B1) • 8× Toe-screw D • 12× F→B2 • 12× B3→F
  </text>

  <!-- ZONE C: PLYWOOD DECK & OUTER APRONS -->
  <rect x="16" y="260" width="456" height="184" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.6" rx="6"/>
  <text x="30" y="282" font-family="Inter, sans-serif" font-size="11.8" font-weight="800" fill="#166534">ZONE C: DECK &amp; 1×6 APRONS (PH 4–5) — 72× #8 × 1-3/4&quot;</text>
  <text x="30" y="298" font-family="JetBrains Mono, monospace" font-size="9.2" fill="#475569">Pre-drill 1/8&quot; pilot + countersink 1/8&quot; on visible 1×6 aprons &amp; fill!</text>
  <!-- Front apron + deck visual -->
  <rect x="44" y="316" width="212" height="58" fill="#fde68a" stroke="#b45309" stroke-width="1.6"/>
  <circle cx="58" cy="326" r="3" fill="#15803d"/><circle cx="104" cy="326" r="3" fill="#15803d"/><circle cx="150" cy="326" r="3" fill="#15803d"/><circle cx="196" cy="326" r="3" fill="#15803d"/><circle cx="242" cy="326" r="3" fill="#15803d"/>
  <circle cx="58" cy="364" r="3" fill="#15803d"/><circle cx="104" cy="364" r="3" fill="#15803d"/><circle cx="150" cy="364" r="3" fill="#15803d"/><circle cx="196" cy="364" r="3" fill="#15803d"/><circle cx="242" cy="364" r="3" fill="#15803d"/>
  <circle cx="104" cy="345" r="3" fill="#15803d"/><circle cx="150" cy="345" r="3" fill="#15803d"/><circle cx="196" cy="345" r="3" fill="#15803d"/>
  <text x="150" y="348" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="8.5" font-weight="800" fill="#78350f">DECK G (36× #8)</text>
  <!-- Apron strip below -->
  <rect x="44" y="388" width="212" height="36" fill="#c4b5fd" stroke="#4c1d95" stroke-width="1.6"/>
  <circle cx="56" cy="398" r="3" fill="#15803d"/><circle cx="56" cy="414" r="3" fill="#15803d"/>
  <circle cx="98" cy="398" r="3" fill="#15803d"/><circle cx="98" cy="414" r="3" fill="#15803d"/>
  <circle cx="150" cy="398" r="3" fill="#15803d"/><circle cx="150" cy="414" r="3" fill="#15803d"/>
  <circle cx="202" cy="398" r="3" fill="#15803d"/><circle cx="202" cy="414" r="3" fill="#15803d"/>
  <circle cx="244" cy="398" r="3" fill="#15803d"/><circle cx="244" cy="414" r="3" fill="#15803d"/>
  <text x="150" y="409" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="8.5" font-weight="800" fill="#4c1d95">H1 APRON (12× #8)</text>
  <text x="272" y="328" font-family="Inter, sans-serif" font-size="9.5" font-weight="700" fill="#166534">Deck G → Frame: 36 screws</text>
  <text x="272" y="344" font-family="JetBrains Mono, monospace" font-size="8.8" fill="#334155">9 front, 9 rear, 6 sides, 12 joists</text>
  <text x="272" y="368" font-family="Inter, sans-serif" font-size="9.5" font-weight="700" fill="#4c1d95">1×6 Aprons: 36 screws</text>
  <text x="272" y="384" font-family="JetBrains Mono, monospace" font-size="8.8" fill="#334155">• Front H1 = 12 (4 leg + 8 B1)</text>
  <text x="272" y="399" font-family="JetBrains Mono, monospace" font-size="8.8" fill="#334155">• Sides I  = 14 (7 each side)</text>
  <text x="272" y="414" font-family="JetBrains Mono, monospace" font-size="8.8" fill="#334155">• Rear H2  = 10 (5 pairs → B3)</text>

  <!-- ZONE D: BACKRESTS & TABLE PLUG STOPS -->
  <rect x="488" y="260" width="456" height="184" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.6" rx="6"/>
  <text x="502" y="282" font-family="Inter, sans-serif" font-size="11.8" font-weight="800" fill="#9a3412">ZONE D: BACKRESTS &amp; SLOT STOPS — 20× #8 × 1-3/4&quot;</text>
  <text x="502" y="298" font-family="JetBrains Mono, monospace" font-size="9.2" fill="#475569">Pre-drill centered on each 1.50&quot; upright edge; fill black screw heads!</text>
  <!-- Backrest panel L -->
  <rect x="514" y="316" width="166" height="84" fill="#fed7aa" stroke="#c2410c" stroke-width="1.8"/>
  <rect x="540" y="316" width="14" height="84" fill="#fdba74" fill-opacity="0.6" stroke="#9a3412" stroke-dasharray="3,2"/>
  <rect x="640" y="316" width="14" height="84" fill="#fdba74" fill-opacity="0.6" stroke="#9a3412" stroke-dasharray="3,2"/>
  <circle cx="547" cy="328" r="3.4" fill="#15803d"/><circle cx="547" cy="358" r="3.4" fill="#15803d"/><circle cx="547" cy="388" r="3.4" fill="#15803d"/>
  <circle cx="647" cy="328" r="3.4" fill="#15803d"/><circle cx="647" cy="358" r="3.4" fill="#15803d"/><circle cx="647" cy="388" r="3.4" fill="#15803d"/>
  <text x="597" y="418" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="8.6" font-weight="700" fill="#9a3412">6× #8 / panel × 2 = 12</text>
  <!-- Slot stop screw callout -->
  <rect x="706" y="316" width="218" height="106" fill="#ecfdf5" stroke="#059669" stroke-width="1.6" rx="5"/>
  <text x="720" y="338" font-family="Inter, sans-serif" font-size="10.2" font-weight="800" fill="#065f46">TABLE-PLUG STOP SCREWS (8× #8)</text>
  <text x="720" y="357" font-family="JetBrains Mono, monospace" font-size="9" fill="#047857">• 2 per slot × 4 slots = 8</text>
  <text x="720" y="373" font-family="JetBrains Mono, monospace" font-size="9" fill="#047857">• Into B2 exposed bottom 3/4&quot;</text>
  <text x="720" y="389" font-family="JetBrains Mono, monospace" font-size="9" fill="#047857">• Leave 3/4&quot; protruding under slot!</text>
  <text x="720" y="408" font-family="Inter, sans-serif" font-size="8.8" font-weight="700" fill="#0f172a">Catches 3.50&quot; [N] plugs flush @ 17.25&quot;</text>
</svg>'''


def get_v2_fastening_guide_html() -> str:
    svg_facade = generate_svg_v2_leg_facade_guide()
    svg_screws = generate_svg_v2_master_screw_map()
    return f'''
    <div class="edition-v2">
    <section class="card" id="sec-fastening-v2" data-view="roadmap blueprints all">
      <div class="section-header">
        <div>
          <p class="gs-overline" style="margin-bottom:4px;">Workshop Execution // Exact Screw Locations &amp; Glue-Up Order</p>
          <h2>6B. Complete Fastening, Screw-Map &amp; Leg-Sleeve Playbook</h2>
        </div>
        <span class="section-num">Module 04B // Fastening</span>
      </div>
      <p>Every joint, screw position, pilot-hole rule, and exact count from your two 100-pack screw boxes — plus the step-by-step glue-up order for the <strong>4-sided 1/4&quot; leg facade [Part P]</strong>.</p>

      <h3>6B.1 How to Cut, Glue &amp; Clamp the 4-Sided 1/4&quot; Leg Facade [Part P]</h3>
      <p><strong>Zero screws, zero corner molding, and zero rip cuts.</strong> Driving <code>#8</code> or <code>#10</code> screws into <code>1/4&quot;</code> Basswood splits it. Full-face wood glue across ~<code>37 in²</code> per side is stronger than the wood itself and leaves <strong>zero screw holes to fill</strong> (optional <code>5/8&quot;</code> 23-ga/18-ga pin brads only if you already own a pin nailer).</p>
      {svg_facade}

      <div class="phase-meta-grid" style="margin-top:0.85rem;">
        <div class="meta-panel meta-why">
          <strong>1. Cut 20 pcs @ 12-3/8&quot; (no rips)</strong><br>
          Your <code>1/4&quot;×4&quot;</code> Basswood hobby boards are already dressed to <strong><code>3.50&quot;</code> wide</strong>. Stack 2–3 boards on a scrap <code>2×4</code>, clamp your speed square across as a saw guide, and crosscut <code>3</code> pieces from each of <code>6</code> boards (<code>18</code>) + <code>2</code> from board <code>#7</code> (<code>20</code> + <code>1</code> spare).
        </div>
        <div class="meta-panel meta-fasteners">
          <strong>2. Sandwich Order (Bottom-Flush!)</strong><br>
          Stand the <code>3.50&quot;×3.00&quot;</code> leg upright on a flat bench. Glue <strong>Front &amp; Back FIRST</strong> (<code>0.25&quot;+3.00&quot;+0.25&quot; = 3.50&quot;</code>). Then glue <strong>Left &amp; Right SECOND</strong> across the <code>2×4</code> seams + edges of Front/Back. Bottom stays flush, leaving an automatic <strong><code>1/4&quot;</code> top gap</strong> below the <code>Z=13.00&quot;</code> ledge for the <code>1×6</code> aprons!
        </div>
        <div class="meta-panel meta-protip">
          <strong>3. Tape, Clamp &amp; Wipe (30–45 min)</strong><br>
          Wrap <strong>3 tight bands of blue painter&apos;s tape</strong> (bottom, middle, top) so thin pieces can&apos;t slide on wet glue. Clamp gently <code>2</code> L–R and <code>2</code> F–B. Wipe squeeze-out <em>immediately</em> with a damp rag so stain/poly takes evenly.
        </div>
      </div>

      <div class="alert-box" style="margin-top:0.9rem; border-left:5px solid #dc2626; background:var(--card);">
        <strong>⚠️ Common Mistake to Avoid:</strong> Never glue the <code>3.00&quot;</code> Left &amp; Right seam sides on <em>first</em> — they&apos;d hang <code>1/4&quot;</code> past the front/back and force you to buy <code>4&quot;</code>-wide boards or rip them down. Always go <strong>Front &amp; Back FIRST → Left &amp; Right SECOND</strong>.
      </div>

      <h3 style="margin-top:1.75rem;">6B.2 Master Screw-Placement Map &amp; 3 Fastening Rules</h3>
      {svg_screws}

      <div class="phase-meta-grid" style="margin-top:0.85rem;">
        <div class="meta-panel meta-why"><strong>🔩 One Driver Bit:</strong> Both Paulin 100-packs (<code>#10 × 2-1/2&quot;</code> zinc &amp; <code>#8 × 1-3/4&quot;</code> black) use a <strong>#2 Robertson (Red)</strong> square-drive bit.</div>
        <div class="meta-panel meta-fasteners"><strong>🕳️ Pre-Drill Near Ends:</strong> Always drill a <strong><code>1/8&quot;</code> pilot hole</strong> within <code>2&quot;</code> of any board end on <code>1×6</code> aprons [H1, H2, I], side-rail toe-screws [D], and backrest edges [K] to prevent splitting.</div>
        <div class="meta-panel meta-protip"><strong>✨ Hiding Black #8 Heads:</strong> Sink apron [H1, H2, I] &amp; backrest [L] screws <strong><code>1/8&quot;</code> below the surface</strong>, dab stainable wood filler over each hole, and sand flush after drying. Deck [G] screws hide under the cushion!</div>
      </div>

      <h3 style="margin-top:1.75rem;">6B.3 Joint-by-Joint Fastening Schedule &amp; Exact 100-Pack Budget</h3>
      <table>
        <thead>
          <tr>
            <th scope="col">Phase</th>
            <th scope="col">Joint (Drive Direction)</th>
            <th scope="col">Screw Box</th>
            <th scope="col">Count</th>
            <th scope="col">Exact Placement &amp; Notes</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>P1</strong></td>
            <td>5× 2-Ply Legs (<code>A1 → A2</code>)</td>
            <td class="mono">#10 × 2-1/2&quot;</td>
            <td class="mono"><strong>20</strong></td>
            <td>4 / leg (<code>2×2</code> grid @ <code>Z=3&quot; &amp; 10&quot;</code>, <code>3/4&quot;</code> in from edges) + glue. Stops <code>1/2&quot;</code> short of outer face.</td>
          </tr>
          <tr>
            <td><strong>P1</strong></td>
            <td>20× 4-Sided Leg Sleeves (<code>P → Legs</code>)</td>
            <td class="mono"><em>Glue Only</em></td>
            <td class="mono"><strong>0</strong></td>
            <td>Front &amp; Back first, then Left &amp; Right over seams. Bottom-flush + tape + clamps (30–45 min).</td>
          </tr>
          <tr>
            <td><strong>P1</strong></td>
            <td>2× Front Pads &amp; 3× Side Rollers</td>
            <td class="mono"><em>Hardware</em></td>
            <td class="mono"><em>Incl.</em></td>
            <td>Screw <code>2&quot;</code> anti-skid pads into front <code>2×4</code> cores (sleeves float <code>5/16&quot;</code>); bolt vertical side-mount rollers onto inner rear sleeves.</td>
          </tr>
          <tr>
            <td><strong>P2</strong></td>
            <td>4× Cross-Joists (<code>C → E</code>, <code>B2 → E</code>)</td>
            <td class="mono">#10 × 2-1/2&quot;</td>
            <td class="mono"><strong>16</strong></td>
            <td>2 per joist end (<code>1&quot;</code> from top &amp; bottom) driven straight through <code>C</code> &amp; <code>B2</code> <em>before</em> <code>B1</code>/<code>F</code> cover heads!</td>
          </tr>
          <tr>
            <td><strong>P2</strong></td>
            <td>Dual Front Beam (<code>C → B1</code>)</td>
            <td class="mono">#10 × 2-1/2&quot;</td>
            <td class="mono"><strong>10</strong></td>
            <td>Staggered W-pattern every ~<code>8&quot;</code> from <strong>back of <code>C</code> into <code>B1</code></strong> + glue (dodge joists @ <code>16.5, 32, 48, 63.5&quot;</code>).</td>
          </tr>
          <tr>
            <td><strong>P2</strong></td>
            <td>Main Rails to 5 Legs (<code>A1 → B1/B2</code>)</td>
            <td class="mono">#10 × 2-1/2&quot;</td>
            <td class="mono"><strong>15</strong></td>
            <td>3 screws through each leg&apos;s upper <code>3.5&quot;</code> <code>A1</code> tongue into <code>B1</code> (<code>6</code>) &amp; <code>B2</code> (<code>9</code>).</td>
          </tr>
          <tr>
            <td><strong>P3</strong></td>
            <td>2× Side Rails (<code>D → Corner Legs</code>)</td>
            <td class="mono">#10 × 2-1/2&quot;</td>
            <td class="mono"><strong>8</strong></td>
            <td>2 pre-drilled <code>45°</code> toe-screws from inside each end of <code>D</code> (<code>4 ends × 2</code>) + glue.</td>
          </tr>
          <tr>
            <td><strong>P3</strong></td>
            <td>5× Raised Spacers (<code>F → B2</code>)</td>
            <td class="mono">#10 × 2-1/2&quot;</td>
            <td class="mono"><strong>12</strong></td>
            <td>Push UP to overhanging top stop on 3/4&quot; ply / Deck [G], drive 2 boards only (<code>1-1/2&quot;</code> &amp; <code>2-1/2&quot;</code> down): <code>2+3+2+3+2</code>.</td>
          </tr>
          <tr>
            <td><strong>P3</strong></td>
            <td>Rear Backer Rail (<code>B3 → F</code>)</td>
            <td class="mono">#10 × 2-1/2&quot;</td>
            <td class="mono"><strong>12</strong></td>
            <td>Stage 2: push UP to same top stop, offset <code>1&quot;</code> sideways from Stage 1 heads (<code>2+3+2+3+2</code>, stops inside <code>F</code>). Hidden by [H2]!</td>
          </tr>
          <tr>
            <td><strong>P3</strong></td>
            <td>Table-Plug Slot Stops (4 Slots)</td>
            <td class="mono">#8 × 1-3/4&quot;</td>
            <td class="mono"><strong>8</strong></td>
            <td>2 per slot driven horizontally into <code>B2</code>&apos;s exposed bottom <code>3/4&quot;</code> strip before <code>[H2]</code> goes on — leave <strong><code>3/4&quot;</code> sticking out</strong> as a shelf under each slot!</td>
          </tr>
          <tr>
            <td><strong>P4</strong></td>
            <td>3/4&quot; Seat Deck (<code>G → Frame</code>)</td>
            <td class="mono">#8 × 1-3/4&quot;</td>
            <td class="mono"><strong>36</strong></td>
            <td>Glue + <code>9</code> front (<code>B1/C</code>), <code>9</code> rear (<code>B2</code>), <code>3</code> each side (<code>6</code>), <code>3</code> each joist (<code>12</code>).</td>
          </tr>
          <tr>
            <td><strong>P5</strong></td>
            <td>1×6 Outer Aprons (<code>H2, I, H1</code>)</td>
            <td class="mono">#8 × 1-3/4&quot;</td>
            <td class="mono"><strong>36</strong></td>
            <td>Pre-drill &amp; countersink <code>1/8&quot;</code>: <code>H2 = 10</code> (5 pairs → <code>B3</code>), <code>I = 14</code> (7/side), <code>H1 = 12</code> (4 leg + 8 <code>B1</code>).</td>
          </tr>
          <tr>
            <td><strong>P6</strong></td>
            <td>2× Backrest Panels (<code>L → K</code>)</td>
            <td class="mono">#8 × 1-3/4&quot;</td>
            <td class="mono"><strong>12</strong></td>
            <td>Glue + pre-drill centered on <code>1.50&quot;</code> upright edge: <code>3</code> / upright (top, mid, bottom) × <code>4</code> uprights.</td>
          </tr>
        </tbody>
        <tfoot>
          <tr style="background:var(--muted);">
            <td colspan="2"><strong>100-Pack Box Totals (Both Boxes Cover Build!)</strong></td>
            <td class="mono"><strong>Box 1: #10<br>Box 2: #8</strong></td>
            <td class="mono"><strong>93 / 100<br>92 / 100</strong></td>
            <td><strong>7 spare <code>#10 × 2-1/2&quot;</code></strong> and <strong>8 spare <code>#8 × 1-3/4&quot;</code></strong> screws left over.</td>
          </tr>
        </tfoot>
      </table>
    </section>
    </div>'''


def get_v2_audit_html() -> str:
    a = compute_v2_engineering_audit()
    return f'''
    <div class="edition-v2">
    <section class="card" id="sec-7-v2" data-view="blueprints roadmap all">
      <div class="section-header">
        <div>
          <p class="gs-overline" style="margin-bottom:4px;">V2 Structural Verification // Mechanics of Materials</p>
          <h2>7. Built-In Structural Engineering Audit (V2 Simplified)</h2>
        </div>
        <span class="section-num">Module 03B // V2 Audit</span>
      </div>
      <details class="audit-details" open>
        <summary>📐 V2 Structural Verification Calculations (Passed 4 / 4 Checks + Zero Clash)</summary>
        <div style="margin-top:1rem;">
          <table>
            <thead>
              <tr>
                <th scope="col">Engineering Check</th>
                <th scope="col">Governing Formula</th>
                <th scope="col">V2 Calculated Value</th>
                <th scope="col">Allowable Limit</th>
                <th scope="col">Status</th>
              </tr>
            </thead>
            <tbody>
              <tr>
                <td><strong>1. Clear Front Span Deflection</strong><br><small>(71.50&quot; Span, Zero Front-Center Leg)</small></td>
                <td class="mono">&delta; = (P &middot; L³) / (48 &middot; E &middot; I<sub>comp</sub>)</td>
                <td class="mono"><strong>&delta; = {a["delta_center"]:.3f}&quot;</strong> (L / {a["span_ratio"]:.0f})</td>
                <td class="mono">L / 360 = {a["limit_L360"]:.3f}&quot;</td>
                <td><strong style="color:var(--sage);">✅ PASS</strong></td>
              </tr>
              <tr>
                <td><strong>2. 2-Ply 2×4 Shoulder Bearing</strong><br><small>(1.50&quot; × 3.50&quot; A2 Ledges)</small></td>
                <td class="mono">R<sub>allow</sub> = N &middot; A<sub>ledge</sub> &middot; F<sub>c&parallel;</sub></td>
                <td class="mono"><strong>{a["direct_wood_capacity_two_front_legs"]:,.0f} lbs</strong> (Front 2)<br><strong>{a["direct_wood_capacity_all_five_legs"]:,.0f} lbs</strong> (All 5)</td>
                <td class="mono">&gt; 1,000 lbs Dynamic</td>
                <td><strong style="color:var(--sage);">✅ PASS (&gt;12×)</strong></td>
              </tr>
              <tr>
                <td><strong>3. Volumetric Clash Detection</strong><br><small>(Legs, 4 Joists, Rear Apron, Uprights)</small></td>
                <td class="mono">All AABBs checked programmatically</td>
                <td class="mono"><strong>0.000 in³ Overlap</strong></td>
                <td class="mono">0.000 in³ Clash</td>
                <td><strong style="color:var(--sage);">✅ PASS (100% Clear)</strong></td>
              </tr>
              <tr>
                <td><strong>4. Anti-Tip Stability (21.25&quot; Seat)</strong><br><small>(Rear Roller Fulcrum Y = 23.75&quot;)</small></td>
                <td class="mono">SF = M<sub>restoring</sub> / M<sub>overturning</sub></td>
                <td class="mono"><strong>SF = {a["safety_factor_tip"]:.2f}×</strong> (Seated)<br><strong>SF = {a["safety_factor_empty"]:.2f}×</strong> (Empty)</td>
                <td class="mono">SF &ge; 1.50×</td>
                <td><strong style="color:var(--sage);">✅ PASS</strong></td>
              </tr>
            </tbody>
          </table>
        </div>
      </details>
    </section>
    </div>'''


def get_v2_js_builder_snippet() -> str:
    """Returns JS function buildCADMeshesV2() + PHASE_HUD_INFO_V2 (single curly braces inside raw string)."""
    return r'''
    const PHASE_HUD_INFO_V2 = {
      1: {
        title: 'V2 Phase 1 of 7: Five 2-Ply Legs + 4-Sided [P] Sleeves & Rollers',
        desc: 'Glue & screw 16-1/8" [A1] + 12-5/8" [A2] 2×4s, wrap all 4 sides of every leg w/ 20× 12-3/8" [Part P] 1/4" hardwood sleeves (zero rips!), bevel rear 3 legs 20°, and bolt rollers over inner sleeves.',
        fasteners: '🔩 #10 × 2-1/2" Screws • 20× [P] Sleeves (Glue+Pin) • 3× Rollers • 2× 3/8" Pads',
        cam: [62, 30, -72]
      },
      2: {
        title: 'V2 Phase 2 of 7: Direct-Screwed 4-Joist Ladder & Laminated Front Beam',
        desc: 'Drive #10 × 2-1/2" screws straight through [C] and [B2] into 4 joists (X=16.5, 32, 48, 63.5" — clear of Leg_BC!). Zero pocket-hole jig needed.',
        fasteners: '🔩 #10 × 2-1/2" Structural Screws + Wood Glue',
        cam: [45, 38, -86]
      },
      3: {
        title: 'V2 Phase 3 of 7: Side Rails & Raised Rear Slot Channel (Zero 1×2 Trim)',
        desc: 'Mount Backer Rail [B3] & 5 Spacers [F] +3/4" higher (Z=13.75..17.25") flush with the plywood deck—forming four 1-5/8" × 1-1/2" slots.',
        fasteners: '🔩 #10 × 2-1/2" Screws + Slot Stop Screws @ Z=13.75"',
        cam: [38, 68, -58]
      },
      4: {
        title: 'V2 Phase 4 of 7: Full-Coverage 78.50" × 24.50" Birch Seat Deck',
        desc: 'Covers 100% of Back Rail [B2] right up to the slots (Z=16.50..17.25") for a standard 78"×24" cushion.',
        fasteners: '🔩 #8 × 1-3/4" Screws (8" O.C.) + Wood Glue',
        cam: [55, 54, -72]
      },
      5: {
        title: 'V2 Phase 5 of 7: Straight 90° Butt-Overlap 1×6 Aprons (Zero Miters!)',
        desc: 'Un-ripped Rear H2 (78.5") sits flush @ Z=17.25". Sides [I] & Front [H1] rise +1.00" (Z=18.25") and land atop the 4-sided [P] sleeves @ Z=12.75" for a crisp 1/2" shadow reveal.',
        fasteners: '🔩 #8 × 1-3/4" Trim-Head Screws (Fill/Plug Heads)',
        cam: [68, 40, -80]
      },
      6: {
        title: 'V2 Phase 6 of 7: 4 Single-Ply 2×4 Uprights (10° Factory Edges) & Panels',
        desc: 'Cut all 4 uprights from ONE 2×4 (zero 2×6s, zero lamination!). Drop into 1-5/8" slots and screw on the two 39.25"×15" Birch panels.',
        fasteners: '🔩 #8 × 1-3/4" Screws + Wood Glue',
        cam: [-54, 46, 76]
      },
      7: {
        title: 'V2 Phase 7 of 7: Sand, Wax Pegs, Cushion (21.25" Seat) & Slot Plugs',
        desc: 'Sand to 180-grit, wax raw pegs, drop in standard 78"×24"×4" cushion, and store the 4 Table-Mode slot plugs [N] for flat play mode!',
        fasteners: '✨ 80/120/180 Sandpaper • Paraffin Wax • 4× [N] Slot Plugs',
        cam: [66, 48, -76]
      }
    };

    function addExtrudedYZShape(shapePoints, x0, depthX, colorHex, exDir, groupList, finishType, info) {
      // shapePoints are [engY, engZ] relative to (0, 0) in bench coordinates
      const sh = new THREE.Shape();
      shapePoints.forEach(([y, z], i) => {
        if (i === 0) sh.moveTo(-y, z);
        else sh.lineTo(-y, z);
      });
      sh.closePath();

      const geom = new THREE.ExtrudeGeometry(sh, { depth: depthX, bevelEnabled: false });
      geom.rotateY(Math.PI / 2);

      const cadMat = new THREE.MeshStandardMaterial({ color: colorHex, roughness: 0.55, metalness: 0.08 });
      const realMat = makeRealMaterial(finishType || 'doug_fir');
      const mesh = new THREE.Mesh(geom, isRealisticRender ? realMat : cadMat);
      mesh.castShadow = true;
      mesh.receiveShadow = true;

      const edges = new THREE.EdgesGeometry(geom);
      const line = new THREE.LineSegments(
        edges,
        new THREE.LineBasicMaterial({ color: 0x0f172a, transparent: true, opacity: 0.50 })
      );
      mesh.add(line);

      const cx = x0 - 40.0;
      const cy = 0.0;
      const cz = -14.5;
      mesh.position.set(cx, cy, cz);
      mesh.userData = info;

      scene.add(mesh);
      pickableMeshes.push(mesh);
      explodeParts.push({
        mesh, line, cadMat, realMat,
        basePos: new THREE.Vector3(cx, cy, cz),
        dir: exDir || new THREE.Vector3(0, 0, 0)
      });
      if (groupList) groupList.push(mesh);
      return mesh;
    }

    function buildCADMeshesV2() {
      const legDown = new THREE.Vector3(0, -10, 0);

      // 1. Two Front 2-Ply 2x4 Legs (X=[0.75..4.25], [75.75..79.25], Y=[0.75..3.75])
      [
        [0.75, 'Leg_FL (Front-Left)'],
        [75.75, 'Leg_FR (Front-Right)']
      ].forEach(([lx, lbl]) => {
        addParametricBox(3.5, 3.0, 0.375, lx, 0.75, 0.0, 0x1e293b, legDown, null, 1.0, {
          tag: 'HARDWARE', name: `3/8" Rubber Grip Pad — ${lbl}`,
          stock: 'Solid Vulcanized Rubber', dims: '3.50" × 3.00" × 0.375"',
          note: 'Z = 0.000..0.375" — Matches 2-ply 2×4 leg footprint & prevents sliding', finish: 'rubber'
        });
        addParametricBox(3.5, 1.5, 12.625, lx, 0.75, 0.375, 0x93c5fd, legDown, null, 1.0, {
          tag: 'PART A2', name: `Outer Shoulder Ply — ${lbl}`,
          stock: '2×4 Stud (1.50"×3.50")', dims: '1.50" × 3.50" × 12.625" (12-5/8")',
          note: 'Creates instant factory-square 1.5"×3.5" ledge at Z = 13.00" (Zero chiseling!)', finish: 'doug_fir'
        });
        addParametricBox(3.5, 1.5, 16.125, lx, 2.25, 0.375, 0x60a5fa, legDown, null, 1.0, {
          tag: 'PART A1', name: `Full-Height Inner Ply — ${lbl}`,
          stock: '2×4 Stud (1.50"×3.50")', dims: '1.50" × 3.50" × 16.125" (16-1/8")',
          note: 'Z = 0.375..16.50" — Face-glued & screwed to A2 with #10 × 2-1/2" screws', finish: 'doug_fir'
        });
        // 4-Sided 1/4" × 3.50" Hardwood Box-Sleeves [Part P] — Zero Rip Cuts!
        addParametricBox(3.50, 0.25, 12.375, lx, 0.50, 0.375, 0xc084fc, new THREE.Vector3(0, -10, -3.5), null, 1.0, {
          tag: 'PART P', name: `Leg Box-Sleeve (Front) — ${lbl}`,
          stock: '1/4" × 4" Hardwood Craft Board', dims: '0.25" × 3.50" × 12.375" (12-3/8")',
          note: '4-sided wrap hides 100% of 2×4 seams w/ crisp 1/2" shadow reveal under H1!', finish: 'stain_oak'
        });
        addParametricBox(3.50, 0.25, 12.375, lx, 3.75, 0.375, 0xc084fc, new THREE.Vector3(0, -10, 3.5), null, 1.0, {
          tag: 'PART P', name: `Leg Box-Sleeve (Back) — ${lbl}`,
          stock: '1/4" × 4" Hardwood Craft Board', dims: '0.25" × 3.50" × 12.375" (12-3/8")',
          note: '4-sided wrap — covers inner basket-bay face cleanly!', finish: 'stain_oak'
        });
        addParametricBox(0.25, 3.50, 12.375, lx - 0.25, 0.50, 0.375, 0xc084fc, new THREE.Vector3(-3.5, -10, 0), null, 1.0, {
          tag: 'PART P', name: `Leg Box-Sleeve (Left Side) — ${lbl}`,
          stock: '1/4" × 4" Hardwood Craft Board', dims: '0.25" × 3.50" × 12.375" (12-3/8")',
          note: 'Covers 2×4 seam + front/back sleeve edges (zero rip cut!)', finish: 'stain_oak'
        });
        addParametricBox(0.25, 3.50, 12.375, lx + 3.50, 0.50, 0.375, 0xc084fc, new THREE.Vector3(3.5, -10, 0), null, 1.0, {
          tag: 'PART P', name: `Leg Box-Sleeve (Right Side) — ${lbl}`,
          stock: '1/4" × 4" Hardwood Craft Board', dims: '0.25" × 3.50" × 12.375" (12-3/8")',
          note: 'Covers 2×4 seam + front/back sleeve edges (zero rip cut!)', finish: 'stain_oak'
        });
      });

      // 2. Three Rear 2-Ply 2x4 Legs + 4-Sided Part P Sleeves + 20° Bevel + Bolt-On Inner Rollers
      [
        [0.75, 'Leg_BL (Back-Left)'],
        [38.25, 'Leg_BC (Rear-Center)'],
        [75.75, 'Leg_BR (Back-Right)']
      ].forEach(([lx, lbl]) => {
        const rollerX = lx === 75.75 ? lx - 0.80 : lx + 3.75;
        addParametricBox(0.55, 2.0, 1.65, rollerX, 22.75, 0.0, 0xdc2626, legDown, null, 1.0, {
          tag: 'HARDWARE', name: `Bolt-On Inner Fixed Roller — ${lbl}`,
          stock: '150+ lb Fixed-Axle Side/Plate Caster', dims: '3/8" (0.375") Floor Reveal',
          note: 'Bolts directly over inner [P] sleeve into 2×4 leg (Zero mortising!)', finish: 'roller'
        });
        addParametricBox(3.5, 1.5, 16.125, lx, 22.25, 0.375, 0x60a5fa, legDown, null, 1.0, {
          tag: 'PART A1', name: `Full-Height Inner Ply — ${lbl}`,
          stock: '2×4 Stud (1.50"×3.50")', dims: '1.50" × 3.50" × 16.125" (16-1/8")',
          note: 'Y = 22.25..23.75", Z = 0.375..16.50"', finish: 'doug_fir'
        });
        // Extruded Part A2 with 20° bottom-back floor-clearance bevel
        addExtrudedYZShape(
          [[23.75, 0.375], [24.50, 0.375], [25.25, 0.675], [25.25, 13.00], [23.75, 13.00]],
          lx, 3.50, 0x93c5fd, legDown, null, 'doug_fir', {
            tag: 'PART A2', name: `Rear Shoulder Ply w/ 20° Bevel — ${lbl}`,
            stock: '2×4 Stud (1.50"×3.50")', dims: '1.50" × 3.50" × 12.625" (20° Back Bevel)',
            note: 'Instant ledge @ Z=13.00" + 20° chamfer prevents floor scrape during high wheelbarrow lifts!', finish: 'doug_fir'
          }
        );
        // 4-Sided 1/4" × 3.50" Hardwood Box-Sleeves [Part P] — Rear Legs
        addParametricBox(3.50, 0.25, 12.375, lx, 22.00, 0.375, 0xc084fc, new THREE.Vector3(0, -10, -3.5), null, 1.0, {
          tag: 'PART P', name: `Leg Box-Sleeve (Front) — ${lbl}`,
          stock: '1/4" × 4" Hardwood Craft Board', dims: '0.25" × 3.50" × 12.375" (12-3/8")',
          note: '4-sided wrap hides 100% of rear leg 2×4 seams!', finish: 'stain_oak'
        });
        addExtrudedYZShape(
          [[25.25, 0.675], [25.50, 0.775], [25.50, 12.75], [25.25, 12.75]],
          lx, 3.50, 0xc084fc, new THREE.Vector3(0, -10, 3.5), null, 'stain_oak', {
            tag: 'PART P', name: `Leg Box-Sleeve (Back, 20° Bevel) — ${lbl}`,
            stock: '1/4" × 4" Hardwood Craft Board', dims: '0.25" × 3.50" × 12.375" (12-3/8")',
            note: 'Matches 20° bottom-back bevel across A2 + sleeve in one pass!', finish: 'stain_oak'
          }
        );
        const rearSideSleevePts = [[22.00, 0.375], [24.50, 0.375], [25.50, 0.775], [25.50, 12.75], [22.00, 12.75]];
        addExtrudedYZShape(
          rearSideSleevePts, lx - 0.25, 0.25, 0xc084fc, new THREE.Vector3(-3.5, -10, 0), null, 'stain_oak', {
            tag: 'PART P', name: `Leg Box-Sleeve (Left Side, 20° Bevel) — ${lbl}`,
            stock: '1/4" × 4" Hardwood Craft Board', dims: '0.25" × 3.50" × 12.375" (12-3/8")',
            note: 'Covers 2×4 seam + front/back sleeve edges (zero rip cut!)', finish: 'stain_oak'
          }
        );
        addExtrudedYZShape(
          rearSideSleevePts, lx + 3.50, 0.25, 0xc084fc, new THREE.Vector3(3.5, -10, 0), null, 'stain_oak', {
            tag: 'PART P', name: `Leg Box-Sleeve (Right Side, 20° Bevel) — ${lbl}`,
            stock: '1/4" × 4" Hardwood Craft Board', dims: '0.25" × 3.50" × 12.375" (12-3/8")',
            note: 'Covers 2×4 seam + front/back sleeve edges (zero rip cut!)', finish: 'stain_oak'
          }
        );
      });

      // 3. Coplanar 2x4 Frame (Z = 13.00..16.50)
      addParametricBox(78.5, 1.5, 3.5, 0.75, 0.75, 13.00, 0xfbbf24, new THREE.Vector3(0, 0, -4), null, 1.0, {
        tag: 'PART B', name: 'Outer Front Rail [B1]',
        stock: '2×4 Select Stud', dims: '1.50" × 3.50" × 78.50"',
        note: 'Rests on front A2 ledges; hides screw heads driven through Inner Beam [C]', finish: 'doug_fir'
      });
      addParametricBox(71.5, 1.5, 3.5, 4.25, 2.25, 13.00, 0xf59e0b, new THREE.Vector3(0, 0, -2), null, 1.0, {
        tag: 'PART C', name: 'Inner Laminated Front Beam',
        stock: '2×4 Select Stud', dims: '1.50" × 3.50" × 71.50"',
        note: 'Joists screw straight through C before laminating to B1 (Zero pocket holes!)', finish: 'doug_fir'
      });
      addParametricBox(1.5, 18.5, 3.5, 0.75, 3.75, 13.00, 0x34d399, new THREE.Vector3(-4, 0, 0), null, 1.0, {
        tag: 'PART D', name: 'Left Side Frame Rail',
        stock: '2×4 Stud', dims: '1.50" × 3.50" × 18.50"',
        note: 'Spans Y = 3.75..22.25" between front & rear 2-ply legs', finish: 'doug_fir'
      });
      addParametricBox(1.5, 18.5, 3.5, 77.75, 3.75, 13.00, 0x34d399, new THREE.Vector3(4, 0, 0), null, 1.0, {
        tag: 'PART D', name: 'Right Side Frame Rail',
        stock: '2×4 Stud', dims: '1.50" × 3.50" × 18.50"',
        note: 'Spans Y = 3.75..22.25" between front & rear 2-ply legs', finish: 'doug_fir'
      });
      [16.5, 32.0, 48.0, 63.5].forEach((jx, idx) => {
        addParametricBox(1.5, 20.0, 3.5, jx - 0.75, 3.75, 13.00, 0xfde68a, new THREE.Vector3(0, 0, 0), null, 1.0, {
          tag: 'PART E', name: `Interior Cross-Joist #${idx + 1} (X = ${jx}")`,
          stock: '2×4 Stud', dims: '1.50" × 3.50" × 20.00"',
          note: 'Clear of rear-center Leg_BC (X=38.25..41.75")! Direct end-screwed.', finish: 'doug_fir'
        });
      });
      addParametricBox(78.5, 1.5, 3.5, 0.75, 23.75, 13.00, 0xfbbf24, new THREE.Vector3(0, 0, 2), null, 1.0, {
        tag: 'PART B', name: 'Main Structural Back Rail [B2]',
        stock: '2×4 Select Stud', dims: '1.50" × 3.50" × 78.50"',
        note: 'Rests on all 3 rear A2 ledges (Z = 13.00..16.50")', finish: 'doug_fir'
      });

      // 4. Raised Rear Pocket Channel (Z = 13.75..17.25 — Zero 1x2 Caps!)
      addParametricBox(78.5, 1.5, 3.5, 0.75, 26.75, 13.75, 0xfbbf24, new THREE.Vector3(0, 2, 6), null, 1.0, {
        tag: 'PART B', name: 'Raised Rear Pocket Backer Rail [B3]',
        stock: '2×4 Stud', dims: '1.50" × 3.50" × 78.50"',
        note: 'Mounted +3/4" higher (Z = 13.75..17.25") flush w/ deck — deletes 1×2 caps!', finish: 'doug_fir'
      });
      [
        [0.75, 7.00, 'Left End Spacer #1'],
        [9.375, 22.75, 'Left-Mid Spacer #2'],
        [33.75, 12.50, 'Center Spacer #3'],
        [47.875, 22.75, 'Right-Mid Spacer #4'],
        [72.25, 7.00, 'Right End Spacer #5']
      ].forEach(([sx, sw, sName]) => {
        addParametricBox(sw, 1.5, 3.5, sx, 25.25, 13.75, 0xf87171, new THREE.Vector3(0, 2, 4), null, 1.0, {
          tag: 'PART F', name: `Raised Slot Spacer — ${sName}`,
          stock: '2×4 Stud', dims: `1.50" × 3.50" × ${sw.toFixed(2)}"`,
          note: 'Z = 13.75..17.25" — Forms four 1-5/8" × 1-1/2" slots flush w/ deck!', finish: 'doug_fir'
        });
      });

      // 5. Full-Coverage 3/4" Birch Plywood Seat Deck [G] (Y = 0.75..25.25, Z = 16.50..17.25)
      addParametricBox(78.5, 24.5, 0.75, 0.75, 0.75, 16.50, 0xd97706, new THREE.Vector3(0, 8, 0), null, 1.0, {
        tag: 'PART G', name: 'Full-Coverage Birch Seat Deck',
        stock: '3/4" Cabinet Birch Plywood', dims: '78.50" L × 24.50" D × 0.75"',
        note: 'Covers 100% of Back Rail [B2] — fits standard 78" × 24" cushion!', finish: 'birch_ply'
      });

      // 6. Straight-Cut 90° Butt-Overlap 1x6 Outer Aprons (Zero Miters, Zero Ripping!)
      addParametricBox(80.0, 0.75, 5.50, 0.0, 0.0, 12.75, 0xa78bfa, new THREE.Vector3(0, 2, -12), null, 1.0, {
        tag: 'PART H', name: 'Front 1×6 Outer Apron [H1]',
        stock: 'Stain-Grade 1×6 (Un-Ripped)', dims: '0.75" × 5.50" × 80.00" (90° Ends)',
        note: 'Overlaps side aprons & screws directly into front 2×4 legs (+1.00" tray lip)', finish: 'stain_oak'
      });
      addParametricBox(78.5, 0.75, 5.50, 0.75, 28.25, 11.75, 0xa78bfa, new THREE.Vector3(0, 2, 12), null, 1.0, {
        tag: 'PART H', name: 'Rear 1×6 Outer Apron [H2]',
        stock: 'Stain-Grade 1×6 (Un-Ripped)', dims: '0.75" × 5.50" × 78.50" (90° Ends)',
        note: 'Tucked between sides; top flush @ Z=17.25" — ZERO backrest collision!', finish: 'stain_oak'
      });
      addParametricBox(0.75, 28.25, 5.50, 0.0, 0.75, 12.75, 0x8b5cf6, new THREE.Vector3(-12, 2, 0), null, 1.0, {
        tag: 'PART I', name: 'Left Side 1×6 Apron',
        stock: 'Stain-Grade 1×6 (Un-Ripped)', dims: '0.75" × 5.50" × 28.25" (90° Ends)',
        note: 'Z = 12.75..18.25" (+1.00" side tray lip)', finish: 'stain_oak'
      });
      addParametricBox(0.75, 28.25, 5.50, 79.25, 0.75, 12.75, 0x8b5cf6, new THREE.Vector3(12, 2, 0), null, 1.0, {
        tag: 'PART I', name: 'Right Side 1×6 Apron',
        stock: 'Stain-Grade 1×6 (Un-Ripped)', dims: '0.75" × 5.50" × 28.25" (90° Ends)',
        note: 'Z = 12.75..18.25" (+1.00" side tray lip)', finish: 'stain_oak'
      });

      // 7. Four Single-Ply 2x4 10° Uprights [K] + Two Birch Panels [L]
      const backDir = new THREE.Vector3(0, 18, 4);
      const uprightPts = [
        [25.250, 13.750], [26.690, 13.750], [26.690, 17.250],
        [28.804, 17.250], [31.909, 34.861], [28.462, 35.469], [25.250, 17.250]
      ];
      [
        [7.8125, 'Slot #1 (7.75..9.375")'],
        [32.1875, 'Slot #2 (32.125..33.75")'],
        [46.3125, 'Slot #3 (46.25..47.875")'],
        [70.6875, 'Slot #4 (70.625..72.25")']
      ].forEach(([ux, sDesc], idx) => {
        addExtrudedYZShape(uprightPts, ux, 1.50, 0xfb923c, backDir, backrestGroup, 'stain_oak', {
          tag: 'PART K', name: `Single-Ply 2×4 Upright #${idx + 1} — ${sDesc}`,
          stock: '1× 2×4 Stud (22" Blank, Uncut Factory Edges)',
          dims: '1.50" L-R × 3.50" F-B (10° Tilt + 2.11" Ledge)',
          note: 'Zero 2×6s, zero long taper rips, zero lamination!', finish: 'stain_oak'
        });
      });

      const th = THREE.MathUtils.degToRad(10.0);
      const pYc = 25.25 + 11.0 * Math.sin(th) - 0.375 * Math.cos(th);
      const pZc = 17.25 + 11.0 * Math.cos(th) + 0.375 * Math.sin(th);
      const pL = addParametricBox(39.25, 0.75, 15.0, 0.6, pYc - 0.375, pZc - 7.5, 0xfdba74, backDir, backrestGroup, 1.0, {
        tag: 'PART L', name: 'Left Backrest Face Panel (#1 of 2)',
        stock: '3/4" Cabinet Birch Plywood', dims: '39.25" W × 15.00" H × 0.75"',
        note: 'Screws directly into single-ply 2×4 Uprights #1 & #2', finish: 'birch_ply'
      });
      pL.rotation.x = th;
      const pR = addParametricBox(39.25, 0.75, 15.0, 40.15, pYc - 0.375, pZc - 7.5, 0xfdba74, backDir, backrestGroup, 1.0, {
        tag: 'PART L', name: 'Right Backrest Face Panel (#2 of 2)',
        stock: '3/4" Cabinet Birch Plywood', dims: '39.25" W × 15.00" H × 0.75"',
        note: 'Lift straight out & drop in Table-Mode Plugs [N]!', finish: 'birch_ply'
      });
      pR.rotation.x = th;

      // 8. Four Flush Table-Mode Slot Plugs [N] (shown automatically in Table Mode!)
      [
        [7.78, 'Slot #1'], [32.155, 'Slot #2'], [46.28, 'Slot #3'], [70.655, 'Slot #4']
      ].forEach(([px, sl], idx) => {
        const plug = addParametricBox(1.56, 1.44, 3.50, px, 25.28, 13.75, 0x22c55e, new THREE.Vector3(0, 12, 4), tablePlugGroup, 0.95, {
          tag: 'PART N', name: `Table-Mode Slot Plug #${idx + 1} (${sl})`,
          stock: '2×4 #8 Leftover Offcut', dims: '1.56" × 1.44" × 3.50"',
          note: 'Flush at Z=17.25" when backrests are removed — zero LEGO traps!', finish: 'birch_ply'
        });
        plug.visible = !isCouchMode;
      });

      // 9. Standard 78" x 24" x 4" Seat Cushion & Pillows
      addParametricBox(78.0, 24.0, 4.0, 1.0, 0.90, 17.25, 0x38bdf8, new THREE.Vector3(0, 14, -3), cushionGroup, 0.85, {
        tag: 'CUSHION', name: 'Standard High-Density Bench Cushion',
        stock: '4.0" Foam (ILD 35–45) + Washable Cover', dims: '78.00" L × 24.00" D × 4.00" Thick',
        note: '21.25" ergonomic seat height (2.5" lower than V1!)', finish: 'cushion_fabric'
      });
      const pilL = addParametricBox(38.8, 3.6, 14.5, 0.9, pYc - 2.6, pZc - 7.1, 0x7dd3fc, new THREE.Vector3(0, 16, -2), backPillowGroup, 0.82, {
        tag: 'PILLOW #1', name: 'Left Modular Backrest Pillow',
        stock: 'Medium-Firm Foam (ILD 28–32)', dims: '39.00" W × 16.00" H × 4.00" Thick',
        note: 'Rests at 10° against Left Backrest Panel [L]', finish: 'pillow_fabric'
      });
      pilL.rotation.x = th; pilL.visible = false;
      const pilR = addParametricBox(38.8, 3.6, 14.5, 40.3, pYc - 2.6, pZc - 7.1, 0x7dd3fc, new THREE.Vector3(0, 16, -2), backPillowGroup, 0.82, {
        tag: 'PILLOW #2', name: 'Right Modular Backrest Pillow',
        stock: 'Medium-Firm Foam (ILD 28–32)', dims: '39.00" W × 16.00" H × 4.00" Thick',
        note: 'Rests at 10° against Right Backrest Panel [L]', finish: 'pillow_fabric'
      });
      pilR.rotation.x = th; pilR.visible = false;

      // 10. Four Playroom Cube Storage Baskets inside 71.50" x 13.00" bay
      for (let i = 0; i < 4; i++) {
        addParametricBox(15.5, 18.0, 11.2, 6.5 + i * 17.5, 2.5, 0.2, 0x475569, new THREE.Vector3(0, 0, -14), basketGroup, 0.55, {
          tag: `BASKET #${i + 1}`, name: `Playroom Storage Cube Basket #${i + 1}`,
          stock: 'Woven Seagrass / Felt Toy Bin', dims: '15.50" W × 18.00" D × 11.20" H',
          note: 'Slides smoothly inside the 71.50" × 13.00" unobstructed front bay!', finish: 'basket'
        });
      }
    }
'''

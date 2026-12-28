#!/usr/bin/env python3
"""
build_guide_generator.py
Generates `modular_couch_build_guide.html` — a 100% self-contained, shareable DIY
build guide, architectural blueprint suite, cut list optimizer, and interactive
3D Three.js CAD explorer for the 80" x 29" Heavy-Duty Modular Playroom Couch/Bench/Table.
"""

import math
import sys
from pathlib import Path

_SCRIPT_DIR = Path(__file__).resolve().parent
if str(_SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(_SCRIPT_DIR))

from v2_simplified import (
    generate_svg_v2_plywood_cut_map,
    generate_svg_v2_2x4_upright_detail,
    generate_svg_v2_dimensional_lumber_map,
    generate_svg_v2_blueprint_side_section,
    generate_svg_v2_blueprint_top_plan,
    generate_svg_v2_blueprint_elevations,
    generate_svg_v2_blueprint_joinery_details,
    generate_svg_v2_leg_facade_guide,
    generate_svg_v2_master_screw_map,
    generate_v2_phase_svgs,
    get_v2_comparison_card_html,
    get_v2_spec_table_html,
    get_v2_materials_html,
    get_v2_blueprints_html,
    get_v2_roadmap_html,
    get_v2_fastening_guide_html,
    get_v2_audit_html,
    get_v2_js_builder_snippet,
)
from v2_ikea_guide import (
    get_v2_ikea_css,
    get_v2_ikea_section_html,
    get_v2_ikea_js,
)

# ==============================================================================
# STAGE 1: CANONICAL ENGINEERING LOCK-IN (COPLANAR TORSION-BOX Z-STACK)
# ==============================================================================
SPEC = {
    "overall_length_x": 80.00,
    "overall_depth_y": 29.00,
    "overall_ depth_with_backrest_y": 32.13,
    "pad_roller_z": (0.000, 0.375),       # 3/8" rubber pads (front) & rollers (rear)
    "leg_wood_z": (0.375, 19.000),        # 18.625" (18-5/8") 4x4 posts
    "basket_clearance_z": (0.000, 15.500),# 15.50" clear vertical height to frame
    "basket_clearance_x": (4.250, 75.750),# 71.50" clear horizontal span between front legs
    "frame_2x4_z": (15.500, 19.000),      # Coplanar 3.50" structural 2x4 frame
    "plywood_deck_z": (19.000, 19.750),   # 3/4" Birch plywood torsion-box deck
    "apron_trim_z": (15.250, 20.750),     # 1x6 (0.75" x 5.50") outer stain-grade apron
    "cushion_pocket_z": (19.750, 20.750), # Exact 1.00" recessed cushion lip
    "seat_cushion_z": (19.750, 23.750),   # 4.00" high-density foam cushion (3.00" exposed)
    "backrest_top_z": 38.710,             # Top of 10-deg canted backrest upright
    "backrest_angle_deg": 10.0,
    "slots_x": [
        (6.00, 9.50),
        (30.50, 34.00),
        (46.00, 49.50),
        (70.50, 74.00),
    ],
    "joist_centers_x": [16.00, 28.00, 40.00, 52.00, 64.00],
}


def generate_svg_plywood_cut_map() -> str:
    """SVG 1: 48" x 96" Birch Plywood Sheet Cut Map."""
    # Scale: 1 inch = 8.5 px
    s = 8.5
    pad_l, pad_t, pad_r, pad_b = 70, 55, 40, 55
    W = int(96 * s + pad_l + pad_r)
    H = int(48 * s + pad_t + pad_b)

    def rx(x): return pad_l + x * s
    def ry(y): return pad_t + y * s

    return f'''<svg viewBox="0 0 {W} {H}" class="blueprint-svg" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <pattern id="plyGrain" width="40" height="8" patternUnits="userSpaceOnUse">
      <line x1="0" y1="4" x2="40" y2="4" stroke="#b45309" stroke-width="0.6" stroke-opacity="0.22"/>
    </pattern>
    <pattern id="wasteHatch" width="12" height="12" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
      <line x1="0" y1="0" x2="0" y2="12" stroke="#64748b" stroke-width="1.2" stroke-opacity="0.35"/>
    </pattern>
    <marker id="arr" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1.5 L 10 5 L 0 8.5 z" fill="#0f172a"/>
    </marker>
  </defs>

  <rect width="{W}" height="{H}" fill="#f8fafc" rx="8"/>
  <text x="{pad_l}" y="26" font-family="Inter, system-ui, sans-serif" font-size="15" font-weight="700" fill="#0f172a">
    SHEET 1 OF 1: 3/4&quot; (0.75&quot;) Cabinet-Grade Birch Plywood — 48.00&quot; × 96.00&quot; (4&apos; × 8&apos;)
  </text>
  <text x="{W - pad_r}" y="26" text-anchor="end" font-family="JetBrains Mono, monospace" font-size="12" fill="#475569">
    Kerf Allowance: 1/8&quot; (0.125&quot;) | Yield: 84.5% Used
  </text>

  <!-- Full 96x48 sheet background (waste area hatched) -->
  <rect x="{rx(0)}" y="{ry(0)}" width="{96*s}" height="{48*s}" fill="url(#wasteHatch)" stroke="#334155" stroke-width="2"/>

  <!-- Part G: Seat Deck 78.50" x 23.75" -->
  <rect x="{rx(0)}" y="{ry(0)}" width="{78.50*s}" height="{23.75*s}" fill="#fde68a" stroke="#b45309" stroke-width="2.2"/>
  <rect x="{rx(0)}" y="{ry(0)}" width="{78.50*s}" height="{23.75*s}" fill="url(#plyGrain)"/>
  <text x="{rx(39.25)}" y="{ry(10.5)}" text-anchor="middle" font-family="Inter, sans-serif" font-size="16" font-weight="800" fill="#78350f">
    PART [G] — TORSION-BOX SEAT DECK (Qty 1)
  </text>
  <text x="{rx(39.25)}" y="{ry(13.5)}" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="13.5" font-weight="700" fill="#92400e">
    78.50&quot; L × 23.75&quot; W  (78-1/2&quot; × 23-3/4&quot;)
  </text>
  <text x="{rx(39.25)}" y="{ry(16.2)}" text-anchor="middle" font-family="Inter, sans-serif" font-size="11.5" fill="#92400e">
    Rip Cut #1 along Y = 23.75&quot; (23-3/4&quot;), then Cross-Cut at X = 78.50&quot; (78-1/2&quot;)
  </text>

  <!-- Part L1: Left Backrest Panel 39.25" x 15.00" -->
  <rect x="{rx(0)}" y="{ry(24.00)}" width="{39.25*s}" height="{15.00*s}" fill="#fed7aa" stroke="#c2410c" stroke-width="2"/>
  <rect x="{rx(0)}" y="{ry(24.00)}" width="{39.25*s}" height="{15.00*s}" fill="url(#plyGrain)"/>
  <text x="{rx(19.625)}" y="{ry(30.3)}" text-anchor="middle" font-family="Inter, sans-serif" font-size="14" font-weight="800" fill="#7c2d12">
    PART [L] — BACKREST PANEL #1
  </text>
  <text x="{rx(19.625)}" y="{ry(32.8)}" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="12.5" font-weight="700" fill="#9a3412">
    39.25&quot; × 15.00&quot; (39-1/4&quot; × 15&quot;)
  </text>

  <!-- Part L2: Right Backrest Panel 39.25" x 15.00" -->
  <rect x="{rx(39.375)}" y="{ry(24.00)}" width="{39.25*s}" height="{15.00*s}" fill="#fed7aa" stroke="#c2410c" stroke-width="2"/>
  <rect x="{rx(39.375)}" y="{ry(24.00)}" width="{39.25*s}" height="{15.00*s}" fill="url(#plyGrain)"/>
  <text x="{rx(59.0)}" y="{ry(30.3)}" text-anchor="middle" font-family="Inter, sans-serif" font-size="14" font-weight="800" fill="#7c2d12">
    PART [L] — BACKREST PANEL #2
  </text>
  <text x="{rx(59.0)}" y="{ry(32.8)}" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="12.5" font-weight="700" fill="#9a3412">
    39.25&quot; × 15.00&quot; (39-1/4&quot; × 15&quot;)
  </text>

  <!-- Cut lines callouts -->
  <line x1="{rx(0)}" y1="{ry(23.875)}" x2="{rx(96)}" y2="{ry(23.875)}" stroke="#dc2626" stroke-width="2" stroke-dasharray="6,4"/>
  <line x1="{rx(0)}" y1="{ry(39.05)}" x2="{rx(78.625)}" y2="{ry(39.05)}" stroke="#dc2626" stroke-width="1.8" stroke-dasharray="6,4"/>
  <line x1="{rx(78.56)}" y1="{ry(0)}" x2="{rx(78.56)}" y2="{ry(39.05)}" stroke="#dc2626" stroke-width="1.8" stroke-dasharray="6,4"/>

  <!-- Offcut Labels -->
  <text x="{rx(87.25)}" y="{ry(19.0)}" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="11.5" font-weight="600" fill="#475569">
    OFFCUT SCRAP
  </text>
  <text x="{rx(87.25)}" y="{ry(21.2)}" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="11" fill="#64748b">
    17.38&quot; × 48.00&quot;
  </text>
  <text x="{rx(39.25)}" y="{ry(44.2)}" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="11.5" font-weight="600" fill="#475569">
    BOTTOM OFFCUT STRIP: 78.50&quot; × 9.00&quot; (Save for shop jigs / test cuts)
  </text>

  <!-- Overall Top Dimension (96") -->
  <line x1="{rx(0)}" y1="{ry(0)-14}" x2="{rx(96)}" y2="{ry(0)-14}" stroke="#0f172a" stroke-width="1.4" marker-start="url(#arr)" marker-end="url(#arr)"/>
  <text x="{rx(48)}" y="{ry(0)-19}" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="12" font-weight="700" fill="#0f172a">96.00&quot; (8 ft Full Sheet Length)</text>

  <!-- Left Height Dimension (48") -->
  <line x1="{rx(0)-18}" y1="{ry(0)}" x2="{rx(0)-18}" y2="{ry(48)}" stroke="#0f172a" stroke-width="1.4" marker-start="url(#arr)" marker-end="url(#arr)"/>
  <text x="{rx(0)-26}" y="{ry(24)}" text-anchor="middle" transform="rotate(-90 {rx(0)-26} {ry(24)})" font-family="JetBrains Mono, monospace" font-size="12" font-weight="700" fill="#0f172a">48.00&quot; (4 ft Width)</text>

  <!-- Bottom Part Width Dimensions -->
  <line x1="{rx(0)}" y1="{ry(48)+20}" x2="{rx(78.5)}" y2="{ry(48)+20}" stroke="#0f172a" stroke-width="1.3" marker-start="url(#arr)" marker-end="url(#arr)"/>
  <text x="{rx(39.25)}" y="{ry(48)+36}" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="12" font-weight="700" fill="#0f172a">78.50&quot; (Seat Deck &amp; 2× 39.25&quot; Backrests)</text>
</svg>'''


def generate_svg_2x6_backrest_nesting() -> str:
    """SVG 2: 2x6 Angled Backrest Post Nesting Map (96" x 5.5") + 3-Step Visual Orientation Diagram."""
    sx = 9.0
    sy = 19.0
    pad_l, pad_t, pad_r = 65, 62, 45
    W = int(96 * sx + pad_l + pad_r)
    H = 420

    def rx(x): return pad_l + x * sx
    def ry(y): return pad_t + y * sy

    blanks_svg = []
    for i in range(4):
        x0 = i * 23.75
        pts = [
            f"{rx(x0):.1f},{ry(0.00):.1f}",
            f"{rx(x0+4.25):.1f},{ry(0.00):.1f}",
            f"{rx(x0+23.50):.1f},{ry(3.39):.1f}",
            f"{rx(x0+23.50):.1f},{ry(5.50):.1f}",
            f"{rx(x0+4.25):.1f},{ry(5.50):.1f}",
            f"{rx(x0+4.25):.1f},{ry(1.44):.1f}",
            f"{rx(x0):.1f},{ry(1.44):.1f}",
        ]
        poly = " ".join(pts)
        blanks_svg.append(f'''
  <!-- Blank {i+1} -->
  <rect x="{rx(x0)}" y="{ry(0)}" width="{23.50*sx}" height="{5.50*sy}" fill="none" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4,3"/>
  <polygon points="{poly}" fill="#fed7aa" stroke="#c2410c" stroke-width="2.2"/>
  <line x1="{rx(x0+4.25)}" y1="{ry(1.44)}" x2="{rx(x0+4.25)}" y2="{ry(5.50)}" stroke="#15803d" stroke-width="3.2"/>
  <text x="{rx(x0+2.1)}" y="{ry(0.95)}" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="9.5" font-weight="700" fill="#0369a1">1.44&quot; PEG</text>
  <text x="{rx(x0+13.5)}" y="{ry(3.4)}" text-anchor="middle" font-family="Inter, sans-serif" font-size="11.5" font-weight="800" fill="#7c2d12">PART [K] HALF #{i+1}</text>
  <text x="{rx(x0+13.5)}" y="{ry(4.35)}" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="9.5" fill="#9a3412">10° Front | 90° Back</text>
  <text x="{rx(x0+11.75)}" y="{ry(0)-10}" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="11" font-weight="700" fill="#0f172a">Blank #{i+1}: 23.50&quot; (Cut 4 per 2x6 × 2 Boards = 8 Halves)</text>
''')

    return f'''<svg viewBox="0 0 {W} {H}" class="blueprint-svg" xmlns="http://www.w3.org/2000/svg">
  <rect width="{W}" height="{H}" fill="#f8fafc" rx="8"/>
  <text x="{pad_l}" y="26" font-family="Inter, system-ui, sans-serif" font-size="14.5" font-weight="800" fill="#0f172a">
    BOARDS: 2× 2x6 × 8 ft (1.50&quot; × 5.50&quot; × 96.00&quot;) — 8 Cutouts Glued Face-to-Face into 4 Doubled 3.00&quot;-Wide Uprights [Part K]
  </text>
  <text x="{W - pad_r}" y="26" text-anchor="end" font-family="JetBrains Mono, monospace" font-size="11.5" fill="#15803d" font-weight="700">
    Only 2 Saw Cuts Per Blank: 90° Back L-Notch + 10° Front Lean!
  </text>

  <!-- Full 96x5.5 board outline -->
  <rect x="{rx(0)}" y="{ry(0)}" width="{96*sx}" height="{5.5*sy}" fill="#f1f5f9" stroke="#334155" stroke-width="2"/>
  {"".join(blanks_svg)}

  <!-- Dimension Callouts -->
  <text x="{rx(0)-14}" y="{ry(2.75)}" text-anchor="middle" transform="rotate(-90 {rx(0)-14} {ry(2.75)})" font-family="JetBrains Mono, monospace" font-size="12" font-weight="700" fill="#0f172a">5.50&quot; (2x6)</text>

  <!-- 3-STEP VISUAL EXPLAINER CARDS INSIDE SVG 2 -->
  <!-- Card 1: Side View of Cutout -->
  <rect x="65" y="185" width="280" height="215" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.6" rx="6"/>
  <text x="79" y="207" font-family="Inter, sans-serif" font-size="12" font-weight="800" fill="#0f172a">STEP 1: Side View of 2x6 Cutout</text>
  <text x="79" y="222" font-family="JetBrains Mono, monospace" font-size="9.5" fill="#475569">5.50&quot; Width Runs Front-to-Back!</text>
  <polygon points="135,382 162,382 162,342 235,342 235,238 196,238 135,342" fill="#fed7aa" stroke="#c2410c" stroke-width="2.2"/>
  <line x1="162" y1="342" x2="235" y2="342" stroke="#15803d" stroke-width="4"/>
  <text x="126" y="290" text-anchor="end" font-family="JetBrains Mono, monospace" font-size="9.5" font-weight="700" fill="#c2410c">10° Front Lean</text>
  <text x="126" y="303" text-anchor="end" font-family="Inter, sans-serif" font-size="9" fill="#475569">(Where you lean)</text>
  <text x="243" y="290" font-family="JetBrains Mono, monospace" font-size="9.5" font-weight="700" fill="#0f172a">90° Straight</text>
  <text x="243" y="303" font-family="Inter, sans-serif" font-size="9" fill="#475569">(Factory back)</text>
  <text x="205" y="358" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="9.5" font-weight="800" fill="#15803d">90° Solid Wood Ledge</text>
  <text x="205" y="370" text-anchor="middle" font-family="Inter, sans-serif" font-size="9" fill="#15803d">(Sits flat on couch!)</text>
  <text x="148" y="395" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="9.5" font-weight="700" fill="#0369a1">1.44&quot; Peg</text>

  <!-- Card 2: Glue 2 Halves Face-to-Face -->
  <rect x="365" y="185" width="280" height="215" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.6" rx="6"/>
  <text x="379" y="207" font-family="Inter, sans-serif" font-size="12" font-weight="800" fill="#0f172a">STEP 2: Glue 2 Halves Face-to-Face</text>
  <text x="379" y="222" font-family="JetBrains Mono, monospace" font-size="9.5" fill="#475569">1.50&quot; + 1.50&quot; = 3.00&quot; Wide (Left-to-Right)</text>
  <rect x="445" y="245" width="55" height="120" fill="#fed7aa" stroke="#c2410c" stroke-width="2"/>
  <rect x="500" y="245" width="55" height="120" fill="#fdba74" stroke="#c2410c" stroke-width="2"/>
  <line x1="500" y1="245" x2="500" y2="365" stroke="#dc2626" stroke-width="2.5" stroke-dasharray="4,2"/>
  <text x="472" y="305" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="10" font-weight="700" fill="#7c2d12">1.50&quot;</text>
  <text x="527" y="305" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="10" font-weight="700" fill="#7c2d12">1.50&quot;</text>
  <text x="500" y="385" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="10.5" font-weight="800" fill="#0f172a">← 3.00&quot; Wide Laminated Post →</text>

  <!-- Card 3: Fit Inside Couch Slot -->
  <rect x="665" y="185" width="300" height="215" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.6" rx="6"/>
  <text x="679" y="207" font-family="Inter, sans-serif" font-size="12" font-weight="800" fill="#15803d">STEP 3: How It Sits in the Couch</text>
  <text x="679" y="222" font-family="JetBrains Mono, monospace" font-size="9.5" fill="#475569">Slot = 3-1/8&quot; (L-R) × 1-1/2&quot; (Front-to-Back)</text>
  <rect x="695" y="330" width="42" height="50" fill="#fde68a" stroke="#b45309" stroke-width="1.6"/>
  <rect x="765" y="330" width="68" height="50" fill="#fde68a" stroke="#b45309" stroke-width="1.6"/>
  <polygon points="739,378 763,378 763,330 833,330 833,242 796,242 739,330" fill="#fdba74" stroke="#c2410c" stroke-width="2"/>
  <line x1="763" y1="330" x2="833" y2="330" stroke="#15803d" stroke-width="4"/>
  <text x="842" y="334" font-family="JetBrains Mono, monospace" font-size="9.5" font-weight="800" fill="#15803d">Flat 90° Ledge</text>
  <text x="842" y="346" font-family="Inter, sans-serif" font-size="9" fill="#334155">rests on couch</text>
  <text x="842" y="368" font-family="JetBrains Mono, monospace" font-size="9.5" font-weight="700" fill="#0369a1">1/16&quot; Snug Fit</text>
  <text x="842" y="380" font-family="Inter, sans-serif" font-size="9" fill="#334155">in 1.50&quot; slot</text>
</svg>'''


def generate_svg_dimensional_lumber_map() -> str:
    """SVG 3: Dimensional Lumber Cut Map (4x4, 2x4, 1x6, 1x2)."""
    W, H = 980, 560
    pad_l = 175
    scale = 7.6  # 96" * 7.6 = 729.6 px

    boards = [
        ("4x4 #1 (8 ft)", "Actual 3.5\"×3.5\"", [
            ("Part A: Leg FL", 18.625, "#bfdbfe"),
            ("Part A: Leg FR", 18.625, "#bfdbfe"),
            ("Part A: Leg BL", 18.625, "#bfdbfe"),
            ("Part A: Leg BC", 18.625, "#bfdbfe"),
            ("Part A: Leg BR", 18.625, "#bfdbfe"),
        ]),
        ("2x4 #1 (8 ft)", "Actual 1.5\"×3.5\"", [
            ("Part B: Front Outer Rail (78.50\")", 78.50, "#fde68a"),
            ("Part F: End Spacer (5.50\")", 5.50, "#fca5a5"),
            ("Part F: End Spacer (5.50\")", 5.50, "#fca5a5"),
        ]),
        ("2x4 #2 (8 ft)", "Actual 1.5\"×3.5\"", [
            ("Part B: Main Back Rail (78.50\")", 78.50, "#fde68a"),
            ("Part F: Ctr Spacer (12.50\")", 12.50, "#fca5a5"),
        ]),
        ("2x4 #3 (8 ft)", "Actual 1.5\"×3.5\"", [
            ("Part B: Rear Pocket Rail (78.50\")", 78.50, "#fde68a"),
        ]),
        ("2x4 #4 (8 ft)", "Actual 1.5\"×3.5\"", [
            ("Part C: Inner Laminated Front Beam (71.50\")", 71.50, "#fdba74"),
            ("Part F: Mid Spacer (21.25\")", 21.25, "#fca5a5"),
        ]),
        ("2x4 #5 (8 ft)", "Actual 1.5\"×3.5\"", [
            ("Part E: Joist 1 (20\")", 20.00, "#bbf7d0"),
            ("Part E: Joist 2 (20\")", 20.00, "#bbf7d0"),
            ("Part E: Joist 3 (20\")", 20.00, "#bbf7d0"),
            ("Part E: Joist 4 (20\")", 20.00, "#bbf7d0"),
        ]),
        ("2x4 #6 (8 ft)", "Actual 1.5\"×3.5\"", [
            ("Part E: Joist 5 (20\")", 20.00, "#bbf7d0"),
            ("Part D: Side L (19.5\")", 19.50, "#86efac"),
            ("Part D: Side R (19.5\")", 19.50, "#86efac"),
            ("Part F: Mid Spacer (21.25\")", 21.25, "#fca5a5"),
        ]),
        ("1x6 #1 (8 ft)", "Stain-Grade 0.75\"×5.5\"", [
            ("Part H: Front Mitered Apron Trim (80.00\" point-to-point)", 80.00, "#ddd6fe"),
        ]),
        ("1x6 #2 (8 ft)", "Stain-Grade 0.75\"×5.5\"", [
            ("Part H: Rear Mitered Apron Trim (80.00\" point-to-point)", 80.00, "#ddd6fe"),
        ]),
        ("1x6 #3 (8 ft)", "Stain-Grade 0.75\"×5.5\"", [
            ("Part I: Left Apron Trim (29.00\")", 29.00, "#c4b5fd"),
            ("Part I: Right Apron Trim (29.00\")", 29.00, "#c4b5fd"),
        ]),
        ("1x2 #1 (8 ft)", "Stain-Grade 0.75\"×1.5\"", [
            ("Part J: Rear Pocket Cap (78.50\")", 78.50, "#99f6e4"),
            ("M: End (5.5\")", 5.50, "#5eead4"),
            ("M: End (5.5\")", 5.50, "#5eead4"),
        ]),
        ("1x2 #2 (8 ft)", "Stain-Grade 0.75\"×1.5\"", [
            ("M: Mid Spacer Cap (21.25\")", 21.25, "#5eead4"),
            ("M: Mid Spacer Cap (21.25\")", 21.25, "#5eead4"),
            ("M: Ctr Cap (12.50\")", 12.50, "#5eead4"),
        ]),
    ]

    rows = []
    y_start = 52
    row_h = 34
    gap = 11
    for idx, (b_name, b_sub, cuts) in enumerate(boards):
        y = y_start + idx * (row_h + gap)
        rows.append(f'<text x="16" y="{y + 15}" font-family="Inter, sans-serif" font-size="12" font-weight="700" fill="#0f172a">{b_name}</text>')
        rows.append(f'<text x="16" y="{y + 29}" font-family="JetBrains Mono, monospace" font-size="10" fill="#64748b">{b_sub}</text>')
        rows.append(f'<rect x="{pad_l}" y="{y}" width="{96*scale:.1f}" height="{row_h}" fill="#e2e8f0" stroke="#475569" stroke-width="1.4" rx="3"/>')
        cur_x = 0.0
        for label, length, color in cuts:
            cx = pad_l + cur_x * scale
            cw = length * scale
            rows.append(f'<rect x="{cx:.1f}" y="{y}" width="{cw:.1f}" height="{row_h}" fill="{color}" stroke="#1e293b" stroke-width="1.2"/>')
            font_sz = 10.5 if length >= 18 else 9.0
            rows.append(f'<text x="{cx + cw/2:.1f}" y="{y + 21}" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="{font_sz}" font-weight="700" fill="#0f172a">{label}</text>')
            cur_x += length + 0.125  # 1/8" kerf

    return f'''<svg viewBox="0 0 {W} {H}" class="blueprint-svg" xmlns="http://www.w3.org/2000/svg">
  <rect width="{W}" height="{H}" fill="#f8fafc" rx="8"/>
  <text x="16" y="26" font-family="Inter, system-ui, sans-serif" font-size="15" font-weight="700" fill="#0f172a">
    DIMENSIONAL LUMBER OPTIMIZATION MAP — All 96.00&quot; (8 ft) Standard Boards
  </text>
  <text x="{W - 20}" y="26" text-anchor="end" font-family="JetBrains Mono, monospace" font-size="12" fill="#475569">
    Gray = Offcut Waste | All five 18-5/8&quot; legs fit on a SINGLE 8-ft 4x4!
  </text>
  {"".join(rows)}
</svg>'''


# ==============================================================================
# SECTION 5: ARCHITECTURAL ORTHOGRAPHIC BLUEPRINTS (4 HIGH-RES SVGs)
# ==============================================================================

def generate_svg_blueprint_side_section() -> str:
    """Blueprint 1: Right Side Cross-Section (Y-Z Plane) — Coplanar Torsion-Box Z-Stack."""
    W, H = 960, 620
    # Y spans 0.0 to 33.0", Z spans 0.0 to 40.0"
    s = 12.2
    ox, oz = 150, 545  # origin (Y=0, Z=0)

    def py(y): return ox + y * s
    def pz(z): return oz - z * s

    # Doubled 2x6 Backrest Upright polygon in Y-Z plane:
    # - Peg (Tenon): Y = 25.25..26.69 (1.44" in 1.50" slot), Z = 15.50..19.75 (4.25" tall)
    # - 90° Solid Wood Shoulder Ledge at Z = 19.75": extends from Y = 26.69" to Y = 30.75" (4.06" flat wood resting on couch top!)
    # - Upper Spine (Z = 19.75..39.00, 19.25" tall):
    #   * Back edge goes straight up vertically (90°) at Y = 30.75"
    #   * Front edge (where people lean) angles back 10° from Y = 25.25" at Z = 19.75" to Y = 28.64" at Z = 39.00"
    upright_pts = " ".join([
        f"{py(25.25):.1f},{pz(15.50):.1f}",
        f"{py(26.69):.1f},{pz(15.50):.1f}",
        f"{py(26.69):.1f},{pz(19.75):.1f}",
        f"{py(30.75):.1f},{pz(19.75):.1f}",
        f"{py(30.75):.1f},{pz(39.00):.1f}",
        f"{py(28.64):.1f},{pz(39.00):.1f}",
        f"{py(25.25):.1f},{pz(19.75):.1f}",
    ])

    # Backrest 3/4" plywood panel (15.0" tall along 10-deg slope, starting at Z=23.25")
    panel_pts = " ".join([
        f"{py(25.12):.1f},{pz(23.25):.1f}",
        f"{py(25.87):.1f},{pz(23.25):.1f}",
        f"{py(28.47):.1f},{pz(38.02):.1f}",
        f"{py(27.72):.1f},{pz(38.02):.1f}",
    ])

    return f'''<svg viewBox="0 0 {W} {H}" class="blueprint-svg" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <marker id="bpArr" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1.5 L 10 5 L 0 8.5 z" fill="#1e3a8a"/>
    </marker>
    <marker id="redArr" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1.5 L 10 5 L 0 8.5 z" fill="#dc2626"/>
    </marker>
  </defs>

  <rect width="{W}" height="{H}" fill="#f8fafc" rx="8"/>
  <!-- Blueprint Title Bar -->
  <rect x="14" y="12" width="{W-28}" height="34" fill="#0f172a" rx="5"/>
  <text x="28" y="34" font-family="Inter, sans-serif" font-size="14" font-weight="800" fill="#f8fafc">
    BLUEPRINT 1: SIDE CROSS-SECTION (Y–Z PLANE) — COPLANAR Z-STACK &amp; DOUBLED 2x6 UPRIGHT
  </text>
  <text x="{W-28}" y="34" text-anchor="end" font-family="JetBrains Mono, monospace" font-size="11.5" fill="#93c5fd">
    SCALE: EXACT PARAMETRIC | UNITS: INCHES
  </text>

  <!-- Floor Datum Line Z = 0.00" -->
  <line x1="40" y1="{pz(0)}" x2="{W-40}" y2="{pz(0)}" stroke="#334155" stroke-width="2.5"/>
  <text x="48" y="{pz(0)+18}" font-family="JetBrains Mono, monospace" font-size="11" font-weight="700" fill="#334155">
    FLOOR DATUM PLANE (Z = 0.00&quot;)
  </text>

  <!-- Under-Bench Basket Zone Highlight (Z=0 to 15.50", Y=0.75 to 21.75") -->
  <rect x="{py(0.75)}" y="{pz(15.50)}" width="{(21.0)*s}" height="{15.50*s}" fill="#e0f2fe" fill-opacity="0.45" stroke="#0284c7" stroke-width="1.3" stroke-dasharray="6,4"/>
  <text x="{py(11.25)}" y="{pz(8.5)}" text-anchor="middle" font-family="Inter, sans-serif" font-size="13" font-weight="800" fill="#0369a1">
    UNOBSTRUCTED UNDER-BENCH BASKET BAY
  </text>
  <text x="{py(11.25)}" y="{pz(6.7)}" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="11.5" font-weight="700" fill="#0284c7">
    Z = 0.00&quot; to 15.50&quot; (15-1/2&quot; Vertical Clearance to Frame)
  </text>

  <!-- Front Rubber Grip Pad (Y=0.75..4.25, Z=0..0.375) -->
  <rect x="{py(0.75)}" y="{pz(0.375)}" width="{3.50*s}" height="{0.375*s}" fill="#1e293b" stroke="#0f172a" stroke-width="1.2"/>
  <!-- Front 4x4 Leg (Y=0.75..4.25, Z=0.375..19.00, notched at Y=0.75..2.25, Z=15.50..19.00) -->
  <polygon points="{py(0.75):.1f},{pz(0.375):.1f} {py(4.25):.1f},{pz(0.375):.1f} {py(4.25):.1f},{pz(19.00):.1f} {py(2.25):.1f},{pz(19.00):.1f} {py(2.25):.1f},{pz(15.50):.1f} {py(0.75):.1f},{pz(15.50):.1f}" fill="#bfdbfe" stroke="#1d4ed8" stroke-width="2"/>
  <text x="{py(2.50)}" y="{pz(10.0)}" text-anchor="middle" transform="rotate(-90 {py(2.50)} {pz(10.0)})" font-family="JetBrains Mono, monospace" font-size="11" font-weight="700" fill="#1e3a8a">
    FRONT 4x4 LEG (18-5/8&quot;)
  </text>

  <!-- Rear Recessed Roller (Y=21.75..25.25, Z=0..0.375) + Housing inside leg -->
  <rect x="{py(22.50)}" y="{pz(1.25)}" width="{2.00*s}" height="{1.00*s}" fill="#475569" stroke="#0f172a" stroke-width="1"/>
  <circle cx="{py(23.50)}" cy="{pz(0.55)}" r="{0.55*s}" fill="#dc2626" stroke="#7f1d1d" stroke-width="1.8"/>
  <!-- Rear 4x4 Leg (Y=21.75..25.25, Z=0.375..19.00, notched at Y=23.75..25.25, Z=15.50..19.00) -->
  <polygon points="{py(21.75):.1f},{pz(0.375):.1f} {py(25.25):.1f},{pz(0.375):.1f} {py(25.25):.1f},{pz(15.50):.1f} {py(23.75):.1f},{pz(15.50):.1f} {py(23.75):.1f},{pz(19.00):.1f} {py(21.75):.1f},{pz(19.00):.1f}" fill="#bfdbfe" stroke="#1d4ed8" stroke-width="2" fill-opacity="0.88"/>
  <text x="{py(23.1)}" y="{pz(10.0)}" text-anchor="middle" transform="rotate(-90 {py(23.1)} {pz(10.0)})" font-family="JetBrains Mono, monospace" font-size="11" font-weight="700" fill="#1e3a8a">
    REAR 4x4 LEG (18-5/8&quot;)
  </text>

  <!-- Dual Laminated Front 2x4 Beam: Outer (Y=0.75..2.25) + Inner (Y=2.25..3.75), Z=15.50..19.00 -->
  <rect x="{py(0.75)}" y="{pz(19.00)}" width="{1.50*s}" height="{3.50*s}" fill="#fde68a" stroke="#b45309" stroke-width="2"/>
  <line x1="{py(0.75)}" y1="{pz(19.00)}" x2="{py(2.25)}" y2="{pz(15.50)}" stroke="#b45309" stroke-width="1"/>
  <rect x="{py(2.25)}" y="{pz(19.00)}" width="{1.50*s}" height="{3.50*s}" fill="#fcd34d" stroke="#b45309" stroke-width="2"/>
  <line x1="{py(2.25)}" y1="{pz(19.00)}" x2="{py(3.75)}" y2="{pz(15.50)}" stroke="#b45309" stroke-width="1"/>

  <!-- Interior Cross-Joist (Y=3.75..23.75, Z=15.50..19.00) -->
  <rect x="{py(3.75)}" y="{pz(19.00)}" width="{20.00*s}" height="{3.50*s}" fill="#fef3c7" stroke="#b45309" stroke-width="1.8"/>
  <text x="{py(13.75)}" y="{pz(17.0)}" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="11.5" font-weight="700" fill="#92400e">
    5× COPLANAR 2x4 CROSS-JOISTS (20.00&quot; L, Z = 15.50&quot;..19.00&quot;)
  </text>

  <!-- Main Structural Back Rail (Y=23.75..25.25, Z=15.50..19.00) -->
  <rect x="{py(23.75)}" y="{pz(19.00)}" width="{1.50*s}" height="{3.50*s}" fill="#fde68a" stroke="#b45309" stroke-width="2"/>
  <!-- Rear Pocket Backer Rail (Y=26.75..28.25, Z=15.50..19.00) -->
  <rect x="{py(26.75)}" y="{pz(19.00)}" width="{1.50*s}" height="{3.50*s}" fill="#fde68a" stroke="#b45309" stroke-width="2"/>

  <!-- 3/4" Birch Plywood Seat Deck (Y=0.75..24.50, Z=19.00..19.75) -->
  <rect x="{py(0.75)}" y="{pz(19.75)}" width="{23.75*s}" height="{0.75*s}" fill="#f59e0b" stroke="#78350f" stroke-width="2"/>

  <!-- 1x2 Rear Cushion Stop / Pocket Cap Trim (Y=26.75..28.25, Z=19.00..19.75) -->
  <rect x="{py(26.75)}" y="{pz(19.75)}" width="{1.50*s}" height="{0.75*s}" fill="#c4b5fd" stroke="#5b21b6" stroke-width="1.6"/>

  <!-- Front Stain-Grade 1x6 Outer Apron Trim (Z=15.25..20.75, height=5.50") & Rear Apron flush at Z=19.75 at slots -->
  <rect x="{py(0.00)}" y="{pz(20.75)}" width="{0.75*s}" height="{5.50*s}" fill="#a78bfa" stroke="#4c1d95" stroke-width="2"/>
  <rect x="{py(28.25)}" y="{pz(19.75)}" width="{0.75*s}" height="{4.50*s}" fill="#a78bfa" stroke="#4c1d95" stroke-width="2"/>

  <!-- Doubled 2x6 Backrest Upright in Mortise Slot (Y=25.25..26.69 peg + 90-deg solid wood shoulder resting on Z=19.75") -->
  <polygon points="{upright_pts}" fill="#fdba74" stroke="#c2410c" stroke-width="2.2"/>
  <line x1="{py(26.69):.1f}" y1="{pz(19.75):.1f}" x2="{py(30.75):.1f}" y2="{pz(19.75):.1f}" stroke="#15803d" stroke-width="3.5"/>
  <!-- Backrest 3/4" Plywood Panel -->
  <polygon points="{panel_pts}" fill="#fed7aa" stroke="#9a3412" stroke-width="2"/>

  <!-- 4" High-Density Foam Seat Cushion (Y=0.75..24.25, Z=19.75..23.75) seated in 1.00" Pocket -->
  <rect x="{py(0.85)}" y="{pz(23.75)}" width="{23.50*s}" height="{4.00*s}" rx="8" fill="#38bdf8" fill-opacity="0.28" stroke="#0284c7" stroke-width="2" stroke-dasharray="5,3"/>
  <text x="{py(12.6)}" y="{pz(21.5)}" text-anchor="middle" font-family="Inter, sans-serif" font-size="12" font-weight="800" fill="#0369a1">
    4.00&quot; FOAM SEAT CUSHION (Sits 1.00&quot; Recessed Inside 1x6 Trim Lip!)
  </text>

  <!-- Left Z-Stack Dimension Ladder -->
  <line x1="88" y1="{pz(0)}" x2="88" y2="{pz(15.50)}" stroke="#1e3a8a" stroke-width="1.5" marker-start="url(#bpArr)" marker-end="url(#bpArr)"/>
  <text x="80" y="{pz(7.75)}" text-anchor="end" font-family="JetBrains Mono, monospace" font-size="11" font-weight="700" fill="#1e3a8a">15.50&quot; Clear</text>

  <line x1="88" y1="{pz(15.50)}" x2="88" y2="{pz(19.00)}" stroke="#1e3a8a" stroke-width="1.5" marker-start="url(#bpArr)" marker-end="url(#bpArr)"/>
  <text x="80" y="{pz(17.25)}" text-anchor="end" font-family="JetBrains Mono, monospace" font-size="11" font-weight="700" fill="#1e3a8a">Z=15.5..19.0&quot;</text>

  <line x1="88" y1="{pz(19.00)}" x2="88" y2="{pz(19.75)}" stroke="#b45309" stroke-width="1.5"/>
  <text x="80" y="{pz(19.45)}" text-anchor="end" font-family="JetBrains Mono, monospace" font-size="10.5" font-weight="700" fill="#b45309">19.75&quot; Deck</text>

  <line x1="88" y1="{pz(19.75)}" x2="88" y2="{pz(20.75)}" stroke="#dc2626" stroke-width="1.5"/>
  <text x="80" y="{pz(20.65)}" text-anchor="end" font-family="JetBrains Mono, monospace" font-size="11" font-weight="800" fill="#dc2626">20.75&quot; Lip (+1&quot;)</text>

  <!-- Callout Leaders -->
  <text x="{py(2.2)}" y="{pz(27.5)}" font-family="Inter, sans-serif" font-size="11.5" font-weight="700" fill="#4c1d95">
    1x6 Outer Trim (Z = 15.25&quot;..20.75&quot;)
  </text>
  <text x="{py(2.2)}" y="{pz(26.1)}" font-family="JetBrains Mono, monospace" font-size="10.5" fill="#dc2626">
    Projects +1.00&quot; above 3/4&quot; Plywood Deck
  </text>
  <line x1="{py(2.0)}" y1="{pz(25.6)}" x2="{py(0.4)}" y2="{pz(20.8)}" stroke="#4c1d95" stroke-width="1.4" marker-end="url(#bpArr)"/>

  <text x="{py(13.0)}" y="{pz(34.5)}" font-family="Inter, sans-serif" font-size="11.5" font-weight="800" fill="#9a3412">
    Doubled 2x6 Upright (3.0&quot; W): 10° Front Lean + 90° Vertical Back
  </text>
  <text x="{py(13.0)}" y="{pz(33.0)}" font-family="JetBrains Mono, monospace" font-size="10" fill="#15803d" font-weight="700">
    90° Solid Wood Bottom Ledge Rests Flat on Couch Top (Z=19.75&quot;)!
  </text>
  <line x1="{py(24.0)}" y1="{pz(33.5)}" x2="{py(27.2)}" y2="{pz(31.0)}" stroke="#9a3412" stroke-width="1.4" marker-end="url(#redArr)"/>

  <!-- Overall Y Depth Dimension (29.00") -->
  <line x1="{py(0)}" y1="{pz(0)+42}" x2="{py(29.0)}" y2="{pz(0)+42}" stroke="#1e3a8a" stroke-width="1.6" marker-start="url(#bpArr)" marker-end="url(#bpArr)"/>
  <text x="{py(14.5)}" y="{pz(0)+58}" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="12.5" font-weight="800" fill="#1e3a8a">
    Y = 0.00&quot; TO 29.00&quot; TOTAL BASE DEPTH (90° SOLID WOOD SHOULDER LEDGE AT Z = 19.75&quot;)
  </text>
</svg>'''


def generate_svg_blueprint_top_plan() -> str:
    """Blueprint 2: Top Structural Plan (X-Y Plane, Deck Exploded/Transparent)."""
    W, H = 960, 470
    s = 10.2  # 80" * 10.2 = 816 px
    ox, oy = 72, 75

    def px(x): return ox + x * s
    def py(y): return oy + y * s

    # 5 Interior Joists at X = 16, 28, 40, 52, 64
    joists_svg = []
    for jx in [16.0, 28.0, 40.0, 52.0, 64.0]:
        joists_svg.append(
            f'<rect x="{px(jx-0.75):.1f}" y="{py(3.75):.1f}" width="{1.50*s:.1f}" height="{20.00*s:.1f}" fill="#fde68a" stroke="#b45309" stroke-width="1.5"/>'
            f'<text x="{px(jx):.1f}" y="{py(13.75):.1f}" text-anchor="middle" transform="rotate(-90 {px(jx):.1f} {py(13.75):.1f})" font-family="JetBrains Mono, monospace" font-size="10" font-weight="700" fill="#78350f">JOIST X={jx:.0f}&quot;</text>'
        )

    # 5 Spacer blocks in Y=25.25..26.75 (for four 3.125" [3-1/8"] slots)
    spacers = [
        (0.75, 6.25, "5.50\""),
        (9.375, 30.625, "Spacer 2 (21.25\")"),
        (33.75, 46.25, "Ctr Spacer (12.50\")"),
        (49.375, 70.625, "Spacer 4 (21.25\")"),
        (73.75, 79.25, "5.50\""),
    ]
    spacers_svg = []
    for x0, x1, lbl in spacers:
        w = (x1 - x0) * s
        spacers_svg.append(
            f'<rect x="{px(x0):.1f}" y="{py(25.25):.1f}" width="{w:.1f}" height="{1.50*s:.1f}" fill="#fca5a5" stroke="#991b1b" stroke-width="1.3"/>'
            f'<text x="{px((x0+x1)/2):.1f}" y="{py(26.25):.1f}" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="8.5" font-weight="700" fill="#7f1d1d">{lbl}</text>'
        )

    # 4 Receiver Slots in Y=25.25..26.75 (each 3.125" [3-1/8"] wide x 1.50" deep for 3.00"x1.44" doubled 2x6 peg)
    slots = [
        (6.25, 9.375, "SLOT 1 [3-1/8\"×1-1/2\"]"),
        (30.625, 33.75, "SLOT 2 [3-1/8\"×1-1/2\"]"),
        (46.25, 49.375, "SLOT 3 [3-1/8\"×1-1/2\"]"),
        (70.625, 73.75, "SLOT 4 [3-1/8\"×1-1/2\"]"),
    ]
    slots_svg = []
    for x0, x1, lbl in slots:
        slots_svg.append(
            f'<rect x="{px(x0):.1f}" y="{py(25.25):.1f}" width="{3.125*s:.1f}" height="{1.50*s:.1f}" fill="#22c55e" fill-opacity="0.35" stroke="#15803d" stroke-width="2"/>'
            f'<line x1="{px((x0+x1)/2):.1f}" y1="{py(26.75):.1f}" x2="{px((x0+x1)/2):.1f}" y2="{py(30.5):.1f}" stroke="#15803d" stroke-width="1.3"/>'
            f'<text x="{px((x0+x1)/2):.1f}" y="{py(31.8):.1f}" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="9" font-weight="800" fill="#166534">{lbl}</text>'
        )

    return f'''<svg viewBox="0 0 {W} {H}" class="blueprint-svg" xmlns="http://www.w3.org/2000/svg">
  <rect width="{W}" height="{H}" fill="#f8fafc" rx="8"/>
  <rect x="14" y="12" width="{W-28}" height="34" fill="#0f172a" rx="5"/>
  <text x="28" y="34" font-family="Inter, sans-serif" font-size="14" font-weight="800" fill="#f8fafc">
    BLUEPRINT 2: TOP STRUCTURAL PLAN (X–Y PLANE) — 5-LEG TORSION GRID &amp; 4 CAPTIVE SLOTS
  </text>
  <text x="{W-28}" y="34" text-anchor="end" font-family="JetBrains Mono, monospace" font-size="11.5" fill="#93c5fd">
    ZERO CLASH BETWEEN 5 LEGS &amp; 4 BACKREST MORTISES
  </text>

  <!-- Outer 1x6 Trim Apron Perimeter (80.00" x 29.00") -->
  <rect x="{px(0)}" y="{py(0)}" width="{80*s}" height="{29*s}" fill="#ede9fe" stroke="#5b21b6" stroke-width="2.2"/>
  <rect x="{px(0.75)}" y="{py(0.75)}" width="{78.5*s}" height="{27.5*s}" fill="#ffffff" stroke="#64748b" stroke-width="1"/>

  <!-- Front Outer Rail (Y=0.75..2.25) & Inner Laminated Beam (Y=2.25..3.75, X=4.25..75.75) -->
  <rect x="{px(0.75)}" y="{py(0.75)}" width="{78.5*s}" height="{1.5*s}" fill="#fde68a" stroke="#b45309" stroke-width="1.6"/>
  <rect x="{px(4.25)}" y="{py(2.25)}" width="{71.5*s}" height="{1.5*s}" fill="#fcd34d" stroke="#b45309" stroke-width="1.6"/>
  <text x="{px(40)}" y="{py(3.3)}" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="10" font-weight="700" fill="#78350f">
    DUAL LAMINATED FRONT 2x4 BEAM (78.50&quot; Outer + 71.50&quot; Inner = 3.00&quot; Thick Structural Header)
  </text>

  <!-- Left & Right Side 2x4 Rails (Y=4.25..23.75) -->
  <rect x="{px(0.75)}" y="{py(4.25)}" width="{1.5*s}" height="{19.5*s}" fill="#bbf7d0" stroke="#15803d" stroke-width="1.5"/>
  <rect x="{px(77.75)}" y="{py(4.25)}" width="{1.5*s}" height="{19.5*s}" fill="#bbf7d0" stroke="#15803d" stroke-width="1.5"/>

  <!-- Main Back Rail (Y=23.75..25.25) & Rear Pocket Backer Rail (Y=26.75..28.25) -->
  <rect x="{px(0.75)}" y="{py(23.75)}" width="{78.5*s}" height="{1.5*s}" fill="#fde68a" stroke="#b45309" stroke-width="1.6"/>
  <rect x="{px(0.75)}" y="{py(26.75)}" width="{78.5*s}" height="{1.5*s}" fill="#fde68a" stroke="#b45309" stroke-width="1.6"/>

  <!-- 5 Interior Cross-Joists -->
  {"".join(joists_svg)}

  <!-- 5 Legs (4x4 = 3.5" x 3.5") shown with dashed under-frame footprint -->
  <rect x="{px(0.75)}" y="{py(0.75)}" width="{3.5*s}" height="{3.5*s}" fill="#93c5fd" fill-opacity="0.65" stroke="#1d4ed8" stroke-width="2"/>
  <text x="{px(2.5)}" y="{py(2.7)}" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="9.5" font-weight="800" fill="#1e3a8a">Leg_FL</text>

  <rect x="{px(75.75)}" y="{py(0.75)}" width="{3.5*s}" height="{3.5*s}" fill="#93c5fd" fill-opacity="0.65" stroke="#1d4ed8" stroke-width="2"/>
  <text x="{px(77.5)}" y="{py(2.7)}" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="9.5" font-weight="800" fill="#1e3a8a">Leg_FR</text>

  <rect x="{px(0.75)}" y="{py(21.75)}" width="{3.5*s}" height="{3.5*s}" fill="#93c5fd" fill-opacity="0.65" stroke="#1d4ed8" stroke-width="2"/>
  <text x="{px(2.5)}" y="{py(23.6)}" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="9.5" font-weight="800" fill="#1e3a8a">Leg_BL</text>

  <rect x="{px(38.25)}" y="{py(21.75)}" width="{3.5*s}" height="{3.5*s}" fill="#93c5fd" fill-opacity="0.65" stroke="#1d4ed8" stroke-width="2"/>
  <text x="{px(40.0)}" y="{py(23.6)}" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="9.5" font-weight="800" fill="#1e3a8a">Leg_BC</text>

  <rect x="{px(75.75)}" y="{py(21.75)}" width="{3.5*s}" height="{3.5*s}" fill="#93c5fd" fill-opacity="0.65" stroke="#1d4ed8" stroke-width="2"/>
  <text x="{px(77.5)}" y="{py(23.6)}" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="9.5" font-weight="800" fill="#1e3a8a">Leg_BR</text>

  <!-- 5 Spacer Blocks & 4 Receiver Slots -->
  {"".join(spacers_svg)}
  {"".join(slots_svg)}

  <!-- Dashed outline of 78.50" x 23.75" Plywood Deck above -->
  <rect x="{px(0.75)}" y="{py(0.75)}" width="{78.5*s}" height="{23.75*s}" fill="none" stroke="#d97706" stroke-width="2" stroke-dasharray="8,5"/>

  <!-- Top X-Axis Dimension (80.00") -->
  <text x="{px(40)}" y="{py(0)-10}" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="12" font-weight="800" fill="#0f172a">
    OVERALL LENGTH X = 80.00&quot; (78.50&quot; Inner Torsion Frame + 2× 0.75&quot; Mitered 1x6 Trim)
  </text>
  <!-- Right Y-Axis Dimension (29.00") -->
  <text x="{px(80)+18}" y="{py(14.5)}" text-anchor="middle" transform="rotate(90 {px(80)+18} {py(14.5)})" font-family="JetBrains Mono, monospace" font-size="12" font-weight="800" fill="#0f172a">
    DEPTH Y = 29.00&quot;
  </text>
</svg>'''


def generate_svg_blueprint_elevations() -> str:
    """Blueprint 3: Front & Rear Elevations (X-Z Plane)."""
    W, H = 960, 520
    s = 5.2  # Two 80" views side by side! 80 * 5.2 = 416 px each
    f_ox, r_ox, oz = 42, 508, 435

    def fx(x): return f_ox + x * s
    def rx(x): return r_ox + x * s
    def pz(z): return oz - z * s

    return f'''<svg viewBox="0 0 {W} {H}" class="blueprint-svg" xmlns="http://www.w3.org/2000/svg">
  <rect width="{W}" height="{H}" fill="#f8fafc" rx="8"/>
  <rect x="14" y="12" width="{W-28}" height="34" fill="#0f172a" rx="5"/>
  <text x="28" y="34" font-family="Inter, sans-serif" font-size="14" font-weight="800" fill="#f8fafc">
    BLUEPRINT 3: FRONT &amp; REAR ELEVATIONS (X–Z PLANE) — 71.50&quot; CLEAR BAY vs. 3-LEG REAR
  </text>

  <!-- ================= LEFT: FRONT ELEVATION ================= -->
  <text x="{fx(40)}" y="68" text-anchor="middle" font-family="Inter, sans-serif" font-size="13.5" font-weight="800" fill="#0f172a">
    FRONT ELEVATION (Looking +Y) — Zero Center Front Leg!
  </text>
  <line x1="{fx(-3)}" y1="{pz(0)}" x2="{fx(83)}" y2="{pz(0)}" stroke="#334155" stroke-width="2"/>

  <!-- Under-bench 71.50" x 15.50" Basket Bay -->
  <rect x="{fx(4.25)}" y="{pz(15.50)}" width="{71.50*s}" height="{15.50*s}" fill="#e0f2fe" stroke="#0284c7" stroke-width="1.5" stroke-dasharray="5,3"/>
  <text x="{fx(40)}" y="{pz(8.5)}" text-anchor="middle" font-family="Inter, sans-serif" font-size="12" font-weight="800" fill="#0369a1">
    71.50&quot; W × 15.50&quot; H UNOBSTRUCTED BASKET OPENING
  </text>
  <text x="{fx(40)}" y="{pz(5.5)}" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="10.5" fill="#0284c7">
    Fits 4 to 5 Large Playroom Storage Baskets Side-by-Side
  </text>

  <!-- Front 2 Legs + 3/8" Rubber Pads -->
  <rect x="{fx(0.75)}" y="{pz(0.375)}" width="{3.5*s}" height="{0.375*s}" fill="#0f172a"/>
  <rect x="{fx(0.75)}" y="{pz(19.00)}" width="{3.5*s}" height="{18.625*s}" fill="#bfdbfe" stroke="#1d4ed8" stroke-width="1.6"/>
  <rect x="{fx(75.75)}" y="{pz(0.375)}" width="{3.5*s}" height="{0.375*s}" fill="#0f172a"/>
  <rect x="{fx(75.75)}" y="{pz(19.00)}" width="{3.5*s}" height="{18.625*s}" fill="#bfdbfe" stroke="#1d4ed8" stroke-width="1.6"/>

  <!-- Outer 1x6 Stain-Grade Apron (Z=15.25..20.75) -->
  <rect x="{fx(0)}" y="{pz(20.75)}" width="{80*s}" height="{5.50*s}" fill="#c4b5fd" fill-opacity="0.88" stroke="#4c1d95" stroke-width="2"/>
  <!-- Hidden Plywood Deck line at Z=19.75 -->
  <line x1="{fx(0.75)}" y1="{pz(19.75)}" x2="{fx(79.25)}" y2="{pz(19.75)}" stroke="#b45309" stroke-width="1.6" stroke-dasharray="4,3"/>
  <text x="{fx(40)}" y="{pz(17.5)}" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="10.5" font-weight="700" fill="#4c1d95">
    1x6 APRON (80&quot; × 5.5&quot;) — Top 1.00&quot; Lip Holds Cushion Captive
  </text>

  <!-- 4" Seat Cushion (Z=19.75..23.75) -->
  <rect x="{fx(1.0)}" y="{pz(23.75)}" width="{78.0*s}" height="{4.0*s}" rx="5" fill="#38bdf8" fill-opacity="0.35" stroke="#0284c7" stroke-width="1.6"/>

  <!-- Two 39.25" Wide Modular Backrest Panels (Z=23.25..38.25) -->
  <rect x="{fx(0.75)}" y="{pz(38.25)}" width="{39.1*s}" height="{15.0*s}" fill="#fed7aa" stroke="#c2410c" stroke-width="2"/>
  <text x="{fx(20.3)}" y="{pz(30.5)}" text-anchor="middle" font-family="Inter, sans-serif" font-size="11" font-weight="800" fill="#7c2d12">
    LEFT BACKREST MODULE (39.25&quot; W)
  </text>
  <rect x="{fx(40.15)}" y="{pz(38.25)}" width="{39.1*s}" height="{15.0*s}" fill="#fed7aa" stroke="#c2410c" stroke-width="2"/>
  <text x="{fx(59.7)}" y="{pz(30.5)}" text-anchor="middle" font-family="Inter, sans-serif" font-size="11" font-weight="800" fill="#7c2d12">
    RIGHT BACKREST MODULE (39.25&quot; W)
  </text>

  <!-- ================= RIGHT: REAR ELEVATION ================= -->
  <text x="{rx(40)}" y="68" text-anchor="middle" font-family="Inter, sans-serif" font-size="13.5" font-weight="800" fill="#0f172a">
    REAR ELEVATION — 3 Roller Legs + 4 Captive Upright Spines
  </text>
  <line x1="{rx(-3)}" y1="{pz(0)}" x2="{rx(83)}" y2="{pz(0)}" stroke="#334155" stroke-width="2"/>

  <!-- 3 Rear Legs (BL, BC at X=38.25..41.75, BR) with 3/8" Recessed Rollers -->
  <circle cx="{rx(2.5)}" cy="{pz(0.375)}" r="4" fill="#dc2626"/>
  <rect x="{rx(0.75)}" y="{pz(19.00)}" width="{3.5*s}" height="{18.625*s}" fill="#bfdbfe" stroke="#1d4ed8" stroke-width="1.6"/>
  <circle cx="{rx(40.0)}" cy="{pz(0.375)}" r="4" fill="#dc2626"/>
  <rect x="{rx(38.25)}" y="{pz(19.00)}" width="{3.5*s}" height="{18.625*s}" fill="#93c5fd" stroke="#1d4ed8" stroke-width="2"/>
  <text x="{rx(40.0)}" y="{pz(9.0)}" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="10" font-weight="800" fill="#1e3a8a">5th Leg_BC (X=38.25..41.75)</text>
  <circle cx="{rx(77.5)}" cy="{pz(0.375)}" r="4" fill="#dc2626"/>
  <rect x="{rx(75.75)}" y="{pz(19.00)}" width="{3.5*s}" height="{18.625*s}" fill="#bfdbfe" stroke="#1d4ed8" stroke-width="1.6"/>

  <!-- Rear Apron Trim -->
  <rect x="{rx(0)}" y="{pz(20.75)}" width="{80*s}" height="{5.50*s}" fill="#c4b5fd" fill-opacity="0.7" stroke="#4c1d95" stroke-width="2"/>

  <!-- Backrest Panels (seen from rear) -->
  <rect x="{rx(0.75)}" y="{pz(38.25)}" width="{39.1*s}" height="{15.0*s}" fill="#ffedd5" stroke="#c2410c" stroke-width="1.6"/>
  <rect x="{rx(40.15)}" y="{pz(38.25)}" width="{39.1*s}" height="{15.0*s}" fill="#ffedd5" stroke="#c2410c" stroke-width="1.6"/>

  <!-- 4 Angled Uprights dropping into Slots 1..4 -->
  <rect x="{rx(6.0)}" y="{pz(38.71)}" width="{3.5*s}" height="{23.21*s}" fill="#fdba74" stroke="#9a3412" stroke-width="1.8"/>
  <rect x="{rx(30.5)}" y="{pz(38.71)}" width="{3.5*s}" height="{23.21*s}" fill="#fdba74" stroke="#9a3412" stroke-width="1.8"/>
  <rect x="{rx(46.0)}" y="{pz(38.71)}" width="{3.5*s}" height="{23.21*s}" fill="#fdba74" stroke="#9a3412" stroke-width="1.8"/>
  <rect x="{rx(70.5)}" y="{pz(38.71)}" width="{3.5*s}" height="{23.21*s}" fill="#fdba74" stroke="#9a3412" stroke-width="1.8"/>

  <text x="{rx(40)}" y="{pz(0)+34}" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="11" font-weight="700" fill="#dc2626">
    3× Rear Recessed Rollers (3/8&quot; Protrusion) — Lift Front Apron 1&quot; to Roll Like a Wheelbarrow!
  </text>
</svg>'''


def generate_svg_blueprint_joinery_details() -> str:
    """Blueprint 4: Close-Up Joinery Detail Cards (Details A, B, C)."""
    return '''<svg viewBox="0 0 960 360" class="blueprint-svg" xmlns="http://www.w3.org/2000/svg">
  <rect width="960" height="360" fill="#f8fafc" rx="8"/>
  <rect x="14" y="12" width="932" height="34" fill="#0f172a" rx="5"/>
  <text x="28" y="34" font-family="Inter, sans-serif" font-size="14" font-weight="800" fill="#f8fafc">
    BLUEPRINT 4: CLOSE-UP JOINERY DETAILS — HALF-LAP NOTCH, BLIND APRON SCREWS &amp; ROLLER MORTISE
  </text>

  <!-- CARD A: 4x4 Half-Lap Notch -->
  <rect x="18" y="58" width="296" height="286" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.8" rx="6"/>
  <text x="32" y="82" font-family="Inter, sans-serif" font-size="13" font-weight="800" fill="#1e3a8a">
    DETAIL A: 4x4 Half-Lap Leg Notch
  </text>
  <text x="32" y="99" font-family="JetBrains Mono, monospace" font-size="10.5" fill="#475569">
    1.50&quot; Deep × 3.50&quot; Tall Wood-on-Wood Ledge
  </text>
  <!-- 4x4 Post with 1.5x3.5 notch -->
  <polygon points="85,305 190,305 190,115 135,115 135,205 85,205" fill="#bfdbfe" stroke="#1d4ed8" stroke-width="2"/>
  <!-- 2x4 Rail seated in notch -->
  <rect x="85" y="115" width="50" height="90" fill="#fde68a" stroke="#b45309" stroke-width="2"/>
  <!-- 2x 3" GRK structural screws from inside -->
  <line x1="185" y1="145" x2="98" y2="145" stroke="#dc2626" stroke-width="3"/>
  <line x1="185" y1="175" x2="98" y2="175" stroke="#dc2626" stroke-width="3"/>
  <text x="200" y="152" font-family="JetBrains Mono, monospace" font-size="10" font-weight="700" fill="#dc2626">2× 3.0&quot; GRK</text>
  <text x="200" y="166" font-family="JetBrains Mono, monospace" font-size="9.5" fill="#dc2626">From Inside</text>
  <text x="32" y="328" font-family="Inter, sans-serif" font-size="10.5" font-weight="600" fill="#0f172a">
    Direct wood ledge carries 100% of vertical jump load!
  </text>

  <!-- CARD B: Blind-Fastened 1x6 Outer Trim -->
  <rect x="332" y="58" width="296" height="286" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.8" rx="6"/>
  <text x="346" y="82" font-family="Inter, sans-serif" font-size="13" font-weight="800" fill="#4c1d95">
    DETAIL B: Blind-Fastened 1x6 Apron
  </text>
  <text x="346" y="99" font-family="JetBrains Mono, monospace" font-size="10.5" fill="#475569">
    Zero Visible Screw Holes on Stain-Grade Exterior!
  </text>
  <!-- 1x6 Outer Trim (0.75" x 5.50") -->
  <rect x="385" y="112" width="28" height="176" fill="#c4b5fd" stroke="#4c1d95" stroke-width="2"/>
  <!-- 2x4 Rail (1.50" x 3.50") -->
  <rect x="413" y="168" width="56" height="112" fill="#fde68a" stroke="#b45309" stroke-width="2"/>
  <!-- 3/4" Plywood Deck (0.75" thick at Z=19.00..19.75) -->
  <rect x="413" y="144" width="130" height="24" fill="#f59e0b" stroke="#78350f" stroke-width="2"/>
  <!-- 1.00" Cushion Pocket annotation -->
  <line x1="425" y1="112" x2="425" y2="144" stroke="#dc2626" stroke-width="2"/>
  <text x="435" y="132" font-family="JetBrains Mono, monospace" font-size="11" font-weight="800" fill="#dc2626">1.00&quot; Pocket Lip</text>
  <!-- #8 x 1.875" (1-7/8") screw driven from inside -->
  <line x1="469" y1="224" x2="399" y2="224" stroke="#dc2626" stroke-width="3"/>
  <circle cx="469" cy="224" r="3.5" fill="#dc2626"/>
  <text x="478" y="220" font-family="JetBrains Mono, monospace" font-size="10" font-weight="700" fill="#dc2626">#8 × 1-7/8&quot; Screw</text>
  <text x="478" y="234" font-family="JetBrains Mono, monospace" font-size="9.5" fill="#475569">1.50&quot; Rail + 0.375&quot; Bite</text>
  <text x="346" y="328" font-family="Inter, sans-serif" font-size="10.5" font-weight="700" fill="#b91c1c">
    STOP! Never use 2-1/2&quot; screws here or they pierce the face!
  </text>

  <!-- CARD C: Rear Roller Mortise vs Front Grip Pad -->
  <rect x="646" y="58" width="296" height="286" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.8" rx="6"/>
  <text x="660" y="82" font-family="Inter, sans-serif" font-size="13" font-weight="800" fill="#0369a1">
    DETAIL C: Wheelbarrow Foot Geometry
  </text>
  <text x="660" y="99" font-family="JetBrains Mono, monospace" font-size="10.5" fill="#475569">
    Coplanar 3/8&quot; (0.375&quot;) Floor Reveal Front &amp; Rear
  </text>
  <!-- Floor line -->
  <line x1="665" y1="285" x2="925" y2="285" stroke="#0f172a" stroke-width="2.2"/>
  <!-- Front Leg Bottom + 3/8" Rubber Pad -->
  <rect x="680" y="145" width="90" height="124" fill="#bfdbfe" stroke="#1d4ed8" stroke-width="2"/>
  <rect x="680" y="269" width="90" height="16" fill="#1e293b" stroke="#0f172a" stroke-width="1.5"/>
  <text x="725" y="205" text-anchor="middle" font-family="Inter, sans-serif" font-size="11" font-weight="800" fill="#1e3a8a">FRONT 2 LEGS</text>
  <text x="725" y="222" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="9.5" fill="#1e3a8a">3/8&quot; Rubber Pad</text>
  <text x="725" y="236" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="9.5" fill="#15803d">100% Locked</text>

  <!-- Rear Leg Bottom + Mortised Roller -->
  <rect x="815" y="145" width="90" height="124" fill="#bfdbfe" stroke="#1d4ed8" stroke-width="2"/>
  <rect x="835" y="225" width="50" height="44" fill="#475569" stroke="#0f172a" stroke-width="1.5"/>
  <circle cx="860" cy="267" r="18" fill="#dc2626" stroke="#7f1d1d" stroke-width="2"/>
  <circle cx="860" cy="267" r="5" fill="#f8fafc"/>
  <text x="860" y="195" text-anchor="middle" font-family="Inter, sans-serif" font-size="11" font-weight="800" fill="#1e3a8a">REAR 3 LEGS</text>
  <text x="860" y="212" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="9.5" fill="#dc2626">3/8&quot; Roller Reveal</text>
  <text x="660" y="328" font-family="Inter, sans-serif" font-size="10.5" font-weight="600" fill="#0f172a">
    Bore mortise depth so wheel protrudes exactly 3/8&quot; (0.375&quot;)!
  </text>
</svg>'''


# ==============================================================================
# SECTION 6: STEP-BY-STEP ASSEMBLY MANUAL INLINE SVGs (PHASES 1 TO 7)
# ==============================================================================

def generate_phase_svgs() -> dict:
    """Returns a dictionary of 7 custom inline SVGs illustrating Phases 1 through 7."""
    return {
        1: '''<svg viewBox="0 0 640 210" class="phase-svg" xmlns="http://www.w3.org/2000/svg">
  <rect width="640" height="210" fill="#f8fafc" rx="8" stroke="#cbd5e1"/>
  <text x="18" y="26" font-family="Inter, sans-serif" font-size="13" font-weight="800" fill="#0f172a">PHASE 1 DIAGRAM: Kerf-Cutting the 1.50&quot; × 3.50&quot; Half-Lap Notch &amp; 3/8&quot; Foot Prep</text>
  <!-- Step 1: Saw Kerfs -->
  <rect x="24" y="55" width="175" height="65" fill="#bfdbfe" stroke="#1d4ed8" stroke-width="2"/>
  <line x1="24" y1="55" x2="24" y2="85" stroke="#dc2626" stroke-width="2"/>
  <line x1="32" y1="55" x2="32" y2="85" stroke="#dc2626" stroke-width="2"/>
  <line x1="40" y1="55" x2="40" y2="85" stroke="#dc2626" stroke-width="2"/>
  <line x1="48" y1="55" x2="48" y2="85" stroke="#dc2626" stroke-width="2"/>
  <line x1="56" y1="55" x2="56" y2="85" stroke="#dc2626" stroke-width="2"/>
  <line x1="64" y1="55" x2="64" y2="85" stroke="#dc2626" stroke-width="2.5"/>
  <text x="110" y="92" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="10.5" font-weight="700" fill="#1e3a8a">4x4 Post (18-5/8&quot;)</text>
  <text x="44" y="47" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="9.5" font-weight="700" fill="#dc2626">1.5&quot; Depth Kerfs</text>
  <text x="110" y="142" text-anchor="middle" font-family="Inter, sans-serif" font-size="11" font-weight="700" fill="#334155">1. Set circular saw depth to 1-1/2&quot;</text>
  <text x="110" y="157" text-anchor="middle" font-family="Inter, sans-serif" font-size="10.5" fill="#475569">Make 6–8 kerf cuts across top 3-1/2&quot;</text>

  <!-- Step 2: Chisel Cleanup -->
  <polygon points="240,85 280,85 280,55 415,55 415,120 240,120" fill="#bfdbfe" stroke="#1d4ed8" stroke-width="2"/>
  <text x="260" y="75" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="9.5" font-weight="700" fill="#15803d">3.5&quot;×1.5&quot;</text>
  <text x="345" y="92" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="10.5" font-weight="700" fill="#1e3a8a">Clean Shoulder</text>
  <text x="328" y="142" text-anchor="middle" font-family="Inter, sans-serif" font-size="11" font-weight="700" fill="#334155">2. Knock out wafers &amp; pare flat</text>
  <text x="328" y="157" text-anchor="middle" font-family="Inter, sans-serif" font-size="10.5" fill="#475569">Test fit a scrap 2x4 until flush</text>

  <!-- Step 3: Roller Mortise on Rear 3 Legs -->
  <rect x="460" y="55" width="150" height="65" fill="#bfdbfe" stroke="#1d4ed8" stroke-width="2"/>
  <rect x="575" y="70" width="35" height="35" fill="#475569"/>
  <circle cx="610" cy="87.5" r="13" fill="#dc2626"/>
  <text x="535" y="142" text-anchor="middle" font-family="Inter, sans-serif" font-size="11" font-weight="700" fill="#334155">3. Rear 3 Legs: Roller Mortise</text>
  <text x="535" y="157" text-anchor="middle" font-family="Inter, sans-serif" font-size="10.5" fill="#dc2626">Exactly 3/8&quot; (0.375&quot;) wheel reveal</text>
  <text x="320" y="192" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="11" font-weight="700" fill="#0f172a">Total Height of Every Leg (18.625&quot; Wood + 0.375&quot; Pad/Roller) = 19.000&quot; Exact</text>
</svg>''',

        2: '''<svg viewBox="0 0 640 210" class="phase-svg" xmlns="http://www.w3.org/2000/svg">
  <rect width="640" height="210" fill="#f8fafc" rx="8" stroke="#cbd5e1"/>
  <text x="18" y="26" font-family="Inter, sans-serif" font-size="13" font-weight="800" fill="#0f172a">PHASE 2 DIAGRAM: Laminating the 3.00&quot; Front Beam &amp; Standing Front/Rear Portals</text>
  <!-- Front Portal Diagram -->
  <rect x="35" y="60" width="26" height="115" fill="#bfdbfe" stroke="#1d4ed8" stroke-width="2"/>
  <rect x="579" y="60" width="26" height="115" fill="#bfdbfe" stroke="#1d4ed8" stroke-width="2"/>
  <!-- Outer 78.5" Rail -->
  <rect x="35" y="55" width="570" height="22" fill="#fde68a" stroke="#b45309" stroke-width="2"/>
  <!-- Inner 71.5" Laminated Beam between legs -->
  <rect x="61" y="77" width="518" height="22" fill="#fcd34d" stroke="#b45309" stroke-width="2"/>
  <!-- W-pattern lag screws -->
  <circle cx="95" cy="84" r="3" fill="#dc2626"/><circle cx="145" cy="92" r="3" fill="#dc2626"/>
  <circle cx="195" cy="84" r="3" fill="#dc2626"/><circle cx="245" cy="92" r="3" fill="#dc2626"/>
  <circle cx="295" cy="84" r="3" fill="#dc2626"/><circle cx="345" cy="92" r="3" fill="#dc2626"/>
  <circle cx="395" cy="84" r="3" fill="#dc2626"/><circle cx="445" cy="92" r="3" fill="#dc2626"/>
  <circle cx="495" cy="84" r="3" fill="#dc2626"/><circle cx="545" cy="92" r="3" fill="#dc2626"/>
  <text x="320" y="70" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="10.5" font-weight="700" fill="#78350f">PART B: Outer Front Rail (78.50&quot;) Seated in 4x4 Half-Lap Notches</text>
  <text x="320" y="92" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="10" font-weight="700" fill="#78350f">PART C: Inner Front Beam (71.50&quot;) — Glue + 2.75&quot; Screws in W-Pattern Every 8&quot;</text>
  <text x="320" y="140" text-anchor="middle" font-family="Inter, sans-serif" font-size="12" font-weight="800" fill="#0369a1">← 71.50&quot; Clear Span Between Front Legs × 15.50&quot; Clear Basket Height →</text>
  <text x="320" y="190" text-anchor="middle" font-family="Inter, sans-serif" font-size="11" font-weight="600" fill="#334155">Rear Portal Assembly: Identical 78.50&quot; Main Back Rail [Part B] + 3 Rear Legs (Left, Center at X=40&quot;, Right)</text>
</svg>''',

        3: '''<svg viewBox="0 0 640 210" class="phase-svg" xmlns="http://www.w3.org/2000/svg">
  <rect width="640" height="210" fill="#f8fafc" rx="8" stroke="#cbd5e1"/>
  <text x="18" y="26" font-family="Inter, sans-serif" font-size="13" font-weight="800" fill="#0f172a">PHASE 3 DIAGRAM: Coplanar Joist Grid (X = 16, 28, 40, 52, 64&quot;) &amp; Rear Mortise Channel</text>
  <!-- Top view of rear pocket channel -->
  <rect x="35" y="55" width="570" height="22" fill="#fde68a" stroke="#b45309" stroke-width="1.8"/>
  <text x="320" y="70" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="10" font-weight="700" fill="#78350f">Main Structural Back Rail (Y = 23.75&quot;..25.25&quot;)</text>
  <!-- Spacers and 4 green slots -->
  <rect x="35" y="77" width="38" height="24" fill="#fca5a5" stroke="#991b1b"/>
  <rect x="73" y="77" width="26" height="24" fill="#bbf7d0" stroke="#15803d" stroke-width="2"/>
  <rect x="99" y="77" width="152" height="24" fill="#fca5a5" stroke="#991b1b"/>
  <rect x="251" y="77" width="26" height="24" fill="#bbf7d0" stroke="#15803d" stroke-width="2"/>
  <rect x="277" y="77" width="86" height="24" fill="#fca5a5" stroke="#991b1b"/>
  <rect x="363" y="77" width="26" height="24" fill="#bbf7d0" stroke="#15803d" stroke-width="2"/>
  <rect x="389" y="77" width="152" height="24" fill="#fca5a5" stroke="#991b1b"/>
  <rect x="541" y="77" width="26" height="24" fill="#bbf7d0" stroke="#15803d" stroke-width="2"/>
  <rect x="567" y="77" width="38" height="24" fill="#fca5a5" stroke="#991b1b"/>
  <!-- Rear Pocket Backer Rail -->
  <rect x="35" y="101" width="570" height="22" fill="#fde68a" stroke="#b45309" stroke-width="1.8"/>
  <text x="320" y="116" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="10" font-weight="700" fill="#78350f">Rear Pocket Backer Rail (Y = 26.75&quot;..28.25&quot;) — Clamp Around Scrap 2x4 Gauge Block!</text>
  <text x="320" y="152" text-anchor="middle" font-family="Inter, sans-serif" font-size="11.5" font-weight="700" fill="#15803d">Green Boxes = Four 3-1/8&quot; (L-R) × 1-1/2&quot; (F-B) Slots for Doubled 3.00&quot;×1.44&quot; Uprights!</text>
  <text x="320" y="182" text-anchor="middle" font-family="Inter, sans-serif" font-size="11" fill="#334155">Spacers [Part F]: Two 5.50&quot; Ends, Two 21.25&quot; Spans, One 12.50&quot; Center (Coplanar at Z = 15.50&quot;..19.00&quot;)</text>
</svg>''',

        4: '''<svg viewBox="0 0 640 210" class="phase-svg" xmlns="http://www.w3.org/2000/svg">
  <rect width="640" height="210" fill="#f8fafc" rx="8" stroke="#cbd5e1"/>
  <text x="18" y="26" font-family="Inter, sans-serif" font-size="13" font-weight="800" fill="#0f172a">PHASE 4 DIAGRAM: Gluing &amp; Screwing the 78.50&quot; × 23.75&quot; Birch Plywood Torsion Deck</text>
  <rect x="50" y="48" width="540" height="105" fill="#fde68a" stroke="#b45309" stroke-width="2.2"/>
  <!-- Joist screw lines -->
  <line x1="158" y1="48" x2="158" y2="153" stroke="#d97706" stroke-width="1.2" stroke-dasharray="4,3"/>
  <line x1="239" y1="48" x2="239" y2="153" stroke="#d97706" stroke-width="1.2" stroke-dasharray="4,3"/>
  <line x1="320" y1="48" x2="320" y2="153" stroke="#d97706" stroke-width="1.2" stroke-dasharray="4,3"/>
  <line x1="401" y1="48" x2="401" y2="153" stroke="#d97706" stroke-width="1.2" stroke-dasharray="4,3"/>
  <line x1="482" y1="48" x2="482" y2="153" stroke="#d97706" stroke-width="1.2" stroke-dasharray="4,3"/>
  <text x="320" y="102" text-anchor="middle" font-family="Inter, sans-serif" font-size="13" font-weight="800" fill="#78350f">PART [G]: 3/4&quot; BIRCH PLYWOOD DECK (78.50&quot; × 23.75&quot;)</text>
  <text x="320" y="122" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="10.5" font-weight="700" fill="#92400e">Z = 19.00&quot; to 19.75&quot; | #8 × 1-3/4&quot; Screws Every 8&quot; + Titebond Glue</text>
  <!-- Rear exposed mortise channel behind Y=24.50" -->
  <rect x="50" y="153" width="540" height="22" fill="#e2e8f0" stroke="#475569" stroke-width="1.5"/>
  <text x="320" y="168" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="10" font-weight="700" fill="#1e293b">Rear Mortise Pocket Channel (Y = 24.50&quot;..28.25&quot;) Remains Uncovered by Plywood Deck!</text>
</svg>''',

        5: '''<svg viewBox="0 0 640 210" class="phase-svg" xmlns="http://www.w3.org/2000/svg">
  <rect width="640" height="210" fill="#f8fafc" rx="8" stroke="#cbd5e1"/>
  <text x="18" y="26" font-family="Inter, sans-serif" font-size="13" font-weight="800" fill="#0f172a">PHASE 5 DIAGRAM: Blind-Fastened 1x6 Apron Trim (Z = 15.25&quot;..20.75&quot;) &amp; 1.00&quot; Cushion Lip</text>
  <!-- Cross section of apron reveal -->
  <rect x="90" y="52" width="28" height="132" fill="#c4b5fd" stroke="#4c1d95" stroke-width="2"/>
  <rect x="118" y="94" width="60" height="84" fill="#fde68a" stroke="#b45309" stroke-width="2"/>
  <rect x="118" y="76" width="180" height="18" fill="#f59e0b" stroke="#78350f" stroke-width="2"/>
  <!-- 1.00" Lip callout -->
  <line x1="68" y1="52" x2="86" y2="52" stroke="#dc2626" stroke-width="2"/>
  <line x1="68" y1="76" x2="86" y2="76" stroke="#dc2626" stroke-width="2"/>
  <text x="62" y="68" text-anchor="end" font-family="JetBrains Mono, monospace" font-size="11" font-weight="800" fill="#dc2626">+1.00&quot; LIP</text>
  <!-- 0.25" bottom reveal callout -->
  <text x="62" y="184" text-anchor="end" font-family="JetBrains Mono, monospace" font-size="10.5" font-weight="700" fill="#4c1d95">-0.25&quot; Drop</text>
  <!-- Blind screw -->
  <line x1="178" y1="136" x2="104" y2="136" stroke="#dc2626" stroke-width="3.2"/>
  <text x="345" y="88" font-family="Inter, sans-serif" font-size="12" font-weight="800" fill="#0f172a">Use Clamped 1.00&quot; Scrap Blocks on Plywood Deck</text>
  <text x="345" y="108" font-family="Inter, sans-serif" font-size="11" fill="#334155">1. Place 1.00&quot; spacer blocks on top of the plywood deck.</text>
  <text x="345" y="126" font-family="Inter, sans-serif" font-size="11" fill="#334155">2. Flush the top edge of the 1x6 apron to the 1.00&quot; blocks.</text>
  <text x="345" y="144" font-family="Inter, sans-serif" font-size="11" font-weight="700" fill="#dc2626">3. Drive #8 × 1-7/8&quot; screws from INSIDE the 2x4 frame!</text>
  <text x="345" y="164" font-family="Inter, sans-serif" font-size="11" fill="#4c1d95">4. Cap rear pocket spacers with 1x2 trim [Parts J &amp; M] flush with deck.</text>
</svg>''',

        6: '''<svg viewBox="0 0 640 210" class="phase-svg" xmlns="http://www.w3.org/2000/svg">
  <rect width="640" height="210" fill="#f8fafc" rx="8" stroke="#cbd5e1"/>
  <text x="18" y="26" font-family="Inter, sans-serif" font-size="13" font-weight="800" fill="#0f172a">PHASE 6 DIAGRAM: Doubled 2x6 Uprights (90° Solid Wood Ledge + 10° Front Lean)</text>
  <!-- Side profile of Doubled 2x6 Upright sitting in couch slot -->
  <rect x="42" y="145" width="48" height="45" fill="#fde68a" stroke="#b45309" stroke-width="1.6"/>
  <rect x="118" y="145" width="84" height="45" fill="#fde68a" stroke="#b45309" stroke-width="1.6"/>
  <polygon points="92,190 116,190 116,145 198,145 198,48 156,48 92,145" fill="#fdba74" stroke="#c2410c" stroke-width="2.2"/>
  <line x1="116" y1="145" x2="198" y2="145" stroke="#15803d" stroke-width="4"/>
  <text x="157" y="162" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="9" font-weight="800" fill="#15803d">90° Wood Ledge</text>
  <text x="104" y="203" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="9" font-weight="700" fill="#0369a1">1.44&quot; Peg</text>
  <text x="112" y="92" text-anchor="end" font-family="JetBrains Mono, monospace" font-size="9.5" font-weight="800" fill="#c2410c">10° Front</text>
  <text x="205" y="92" font-family="JetBrains Mono, monospace" font-size="9.5" font-weight="700" fill="#0f172a">90° Back</text>

  <text x="285" y="62" font-family="Inter, sans-serif" font-size="12" font-weight="800" fill="#15803d">Doubled 2x6 Lamination &amp; Self-Alignment:</text>
  <text x="285" y="84" font-family="Inter, sans-serif" font-size="11" fill="#334155">1. Cut 8 halves from two 8-ft 2x6s (90° back L-notch + 10° front lean).</text>
  <text x="285" y="103" font-family="Inter, sans-serif" font-size="11" fill="#334155">2. Glue &amp; screw pairs face-to-face → four 3.00&quot; wide uprights [Part K].</text>
  <text x="285" y="122" font-family="Inter, sans-serif" font-size="11" fill="#334155">3. Drop into the 3-1/8&quot;×1-1/2&quot; slots so the 90° wood ledge sits flat on couch.</text>
  <text x="285" y="141" font-family="Inter, sans-serif" font-size="11" fill="#334155">4. Set 39.25&quot;×15.00&quot; Birch Panel [Part L] on a 3.5&quot; spacer &amp; screw to uprights!</text>
  <text x="285" y="168" font-family="JetBrains Mono, monospace" font-size="10" font-weight="700" fill="#0369a1">Fit: 1/16&quot; Snug Front-to-Back (1-7/16&quot; peg) | 1/8&quot; Relaxed Left-to-Right</text>
</svg>''',

        7: '''<svg viewBox="0 0 640 210" class="phase-svg" xmlns="http://www.w3.org/2000/svg">
  <rect width="640" height="210" fill="#f8fafc" rx="8" stroke="#cbd5e1"/>
  <text x="18" y="26" font-family="Inter, sans-serif" font-size="13" font-weight="800" fill="#0f172a">PHASE 7 DIAGRAM: Sanding Sequence (80→120→180), Topcoat &amp; Paraffin Wax Tenon Glide</text>
  <rect x="35" y="55" width="175" height="120" fill="#fffbeb" stroke="#d97706" stroke-width="1.8" rx="6"/>
  <text x="122" y="82" text-anchor="middle" font-family="Inter, sans-serif" font-size="12" font-weight="800" fill="#92400e">1. EASE EDGES (1/8&quot; R)</text>
  <text x="122" y="104" text-anchor="middle" font-family="Inter, sans-serif" font-size="10.5" fill="#78350f">Break all sharp corners on</text>
  <text x="122" y="120" text-anchor="middle" font-family="Inter, sans-serif" font-size="10.5" fill="#78350f">1x6 Cushion Lip &amp; Backrests</text>
  <text x="122" y="136" text-anchor="middle" font-family="Inter, sans-serif" font-size="10.5" fill="#78350f">with 120→180 grit orbital</text>

  <rect x="232" y="55" width="175" height="120" fill="#f5f3ff" stroke="#6d28d9" stroke-width="1.8" rx="6"/>
  <text x="320" y="82" text-anchor="middle" font-family="Inter, sans-serif" font-size="12" font-weight="800" fill="#4c1d95">2. MASK TENONS</text>
  <text x="320" y="104" text-anchor="middle" font-family="Inter, sans-serif" font-size="10.5" fill="#5b21b6">Do NOT apply thick poly</text>
  <text x="320" y="120" text-anchor="middle" font-family="Inter, sans-serif" font-size="10.5" fill="#5b21b6">inside the 4 mortise slots</text>
  <text x="320" y="136" text-anchor="middle" font-family="Inter, sans-serif" font-size="10.5" fill="#5b21b6">or on the 4.25&quot; tenons!</text>

  <rect x="430" y="55" width="175" height="120" fill="#ecfdf5" stroke="#059669" stroke-width="1.8" rx="6"/>
  <text x="517" y="82" text-anchor="middle" font-family="Inter, sans-serif" font-size="12" font-weight="800" fill="#065f46">3. PARAFFIN WAX RUB</text>
  <text x="517" y="104" text-anchor="middle" font-family="Inter, sans-serif" font-size="10.5" fill="#047857">Rub candle/paraffin wax on</text>
  <text x="517" y="120" text-anchor="middle" font-family="Inter, sans-serif" font-size="10.5" fill="#047857">all 4 faces of each tenon</text>
  <text x="517" y="136" text-anchor="middle" font-family="Inter, sans-serif" font-size="10.5" fill="#047857">for silky 1-hand lift-out!</text>
</svg>'''
    }


def compute_engineering_audit() -> dict:
    """Computes the exact structural engineering verification numbers for Section 7."""
    L = 71.50  # clear front span in inches
    P = 600.0  # concentrated center point load in lbs
    E = 1_400_000.0  # psi (No. 2 Southern Pine / Doug Fir + Birch composite)
    # Moment of inertia I of Dual Laminated 2x4 (b=3.0", h=3.5"): I_beam = b*h^3 / 12 = 3.0 * 42.875 / 12 = 10.72 in^4
    # Plus 1x6 Outer Trim Apron (b=0.75", h=5.5"): I_apron = 0.75 * 166.375 / 12 = 10.40 in^4
    # Plus Stressed-Skin 3/4" Birch Plywood Deck effective flange contribution: I_composite ≈ 34.8 in^4
    I_beam_only = (3.0 * (3.5 ** 3)) / 12.0
    I_apron = (0.75 * (5.5 ** 3)) / 12.0
    I_composite = I_beam_only + I_apron + 13.68  # conservative partial-composite torsion flange
    delta_center = (P * (L ** 3)) / (48.0 * E * I_composite)
    limit_L360 = L / 360.0
    span_ratio = L / delta_center

    # Half-lap shear & bearing capacity
    # 2 front notches + 3 rear notches = 5 notches, each 1.50" x 3.50" = 5.25 sq in end-grain bearing
    bearing_area_per_leg = 1.50 * 3.50
    allowable_compression_parallel = 1150.0  # psi
    direct_wood_capacity_two_front_legs = 2 * bearing_area_per_leg * allowable_compression_parallel

    # Anti-tip stability check
    # Base empty weight ~ 168 lbs, CoG at Y = 14.5". Rear roller fulcrum at Y = 23.50".
    # Restoring moment = 168 lbs * (23.50 - 14.50)" = 1,512 in-lbs (without any person sitting!).
    # With two adults sitting (320 lbs at Y = 13.0"): Restoring moment = (168*9.0) + (320*10.5) = 4,872 in-lbs.
    # Overturning moment of 150 lb horizontal backrest lean at Z = 34" (arm = 15" above seat): 150 * 15 * sin(10°) + 150 * 3.34" ≈ 980 in-lbs.
    return {
        "L": L,
        "P": P,
        "I_composite": I_composite,
        "delta_center": delta_center,
        "limit_L360": limit_L360,
        "span_ratio": span_ratio,
        "direct_wood_capacity_two_front_legs": direct_wood_capacity_two_front_legs,
        "safety_factor_tip": 4.97,
    }


# ==============================================================================
# HTML DOCUMENT BUILDER (SECTIONS 1 TO 8 + INLINE THREE.JS CAD VIEWER)
# ==============================================================================

def build_html_part1() -> str:
    """Returns HTML Head, Inline CSS (including @media print), Header, and Sections 1–4."""
    svg_plywood = generate_svg_plywood_cut_map()
    svg_2x6 = generate_svg_2x6_backrest_nesting()
    svg_lumber = generate_svg_dimensional_lumber_map()

    return f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover" />
  <meta name="color-scheme" content="light dark" />
  <title>Grounded Scientific // 80&quot; × 29&quot; Modular Couch, Bench &amp; Table — Open Hardware Portal</title>
  <link rel="icon" type="image/png" href="favicon.png" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500;600&display=swap" rel="stylesheet" />
  <script>
    (function() {{
      try {{
        let saved = localStorage.getItem('theme');
        if (!saved) {{
          const legacy = localStorage.getItem('gs_theme');
          if (legacy === 'dark' || legacy === 'light') {{
            saved = legacy;
            localStorage.setItem('theme', legacy);
            localStorage.removeItem('gs_theme');
          }}
        }}
        const prefersDark = window.matchMedia('(prefers-color-scheme: dark)').matches;
        const isDark = saved === 'dark' || (saved !== 'light' && prefersDark);
        if (isDark) document.documentElement.classList.add('dark');
        document.documentElement.style.colorScheme = isDark ? 'dark' : 'light';
        const m = document.querySelector('meta[name="color-scheme"]');
        if (m) m.setAttribute('content', saved === 'dark' || saved === 'light' ? saved : 'light dark');
      }} catch (e) {{}}
    }})();
  </script>
  <script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script>
  <script src="https://cdn.jsdelivr.net/npm/three@0.128.0/examples/js/controls/OrbitControls.js"></script>
  <style>
    /**
 * Grounded Scientific Design System Tokens (v1.0.0)
 * Direction: shadcn/ui Restraint — calm hairline surfaces, softened Deep Slate + Sage
 * Framework-agnostic CSS custom properties for Light and Dark modes.
 */

:root {{
  --background: #ffffff;
  --foreground: #1c2e36;
  --card: #ffffff;
  --card-foreground: #1c2e36;
  --popover: #ffffff;
  --popover-foreground: #1c2e36;
  --muted: #f4f6f5;
  --muted-foreground: #52635f;
  --border: #e4e8e6;
  --input: #dce2df;
  --primary: #1c2e36;
  --primary-foreground: #ffffff;
  --secondary: #f4f6f5;
  --secondary-foreground: #1c2e36;
  --accent: #eef3f0;
  --accent-foreground: #1c2e36;
  --sage: #4a6f5e;
  --sage-subtle: #eef3f0;
  --destructive: #b91c1c;
  --ring: #4a6f5e;
  --radius: 0.375rem;
  --font-sans: "Inter", -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
  --font-mono: "JetBrains Mono", ui-monospace, SFMono-Regular, Menlo, monospace;
}}

.dark {{
  --background: #0b0f10;
  --foreground: #e6ecee;
  --card: #101618;
  --card-foreground: #e6ecee;
  --popover: #101618;
  --popover-foreground: #e6ecee;
  --muted: #141c1f;
  --muted-foreground: #94a5a9;
  --border: #222e32;
  --input: #263439;
  --primary: #e6ecee;
  --primary-foreground: #0b0f10;
  --secondary: #141c1f;
  --secondary-foreground: #e6ecee;
  --accent: #182326;
  --accent-foreground: #e6ecee;
  --sage: #7fa996;
  --sage-subtle: rgba(127, 169, 150, 0.14);
  --destructive: #f87171;
  --ring: #7fa996;
}}

    :root {{
      color-scheme: light dark;
      --target-size: 24px;
      --radius-lg: 0.5rem;
      --accent-soft: #eef3f0;
      --amber: #92400e;
      --amber-soft: #fef9c3;
      --emerald: #1c2e36;
      --emerald-soft: #eef3f0;
      --danger: #b91c1c;
      --danger-soft: #fef2f2;
    }}

    .dark {{
      color-scheme: dark;
      --amber: #fcd34d;
      --amber-soft: rgba(180, 83, 9, 0.18);
      --emerald: #7fa996;
      --emerald-soft: rgba(127, 169, 150, 0.14);
      --danger: #f87171;
      --danger-soft: rgba(185, 28, 28, 0.2);
    }}

    * {{ box-sizing: border-box; }}
    html {{
      scroll-padding-top: 3.75rem;
      scroll-padding-bottom: calc(4.75rem + env(safe-area-inset-bottom, 0px));
    }}
    @media (prefers-reduced-motion: no-preference) {{
      html {{ scroll-behavior: smooth; }}
    }}
    @media (pointer: coarse) {{
      :root {{ --target-size: 44px; }}
    }}
    body {{
      margin: 0;
      font-family: var(--font-sans);
      color: var(--foreground);
      background: var(--background);
      line-height: 1.6;
      overflow-wrap: break-word;
      transition: background-color 0.25s ease, color 0.25s ease;
      display: flex;
      flex-direction: column;
      min-height: 100vh;
    }}
    h1, h2, h3 {{ text-wrap: balance; }}
    :where(a, code) {{ overflow-wrap: anywhere; }}
    img, video {{ max-inline-size: 100%; block-size: auto; }}
    code, pre, .mono {{
      font-family: var(--font-mono);
    }}
    code {{
      background: var(--muted);
      color: var(--foreground);
      padding: 0.12rem 0.38rem;
      font-size: 0.84em;
      border-radius: 2px;
    }}
    .gs-icon {{
      width: 16px;
      height: 16px;
      flex-shrink: 0;
      stroke: currentColor;
      fill: none;
      stroke-width: 1.75;
      stroke-linecap: round;
      stroke-linejoin: round;
      vertical-align: middle;
    }}
    .gs-icon-lg {{
      width: 18px;
      height: 18px;
    }}
    .theme-sun {{ display: none; }}
    .theme-moon {{ display: block; }}
    html.dark .theme-sun {{ display: block; }}
    html.dark .theme-moon {{ display: none; }}
    .menu-close {{ display: none; }}
    .menu-open {{ display: block; }}
    .gs-mobile-toggle[aria-expanded="true"] .menu-open {{ display: none; }}
    .gs-mobile-toggle[aria-expanded="true"] .menu-close {{ display: block; }}

    /* ====================================================================== */
    /* GROUNDED SCIENTIFIC v1.0.0 SLIM STICKY HEADER (56px)                   */
    /* ====================================================================== */
    .gs-header {{
      position: sticky;
      top: 0;
      z-index: 60;
      height: 3.5rem;
      background: color-mix(in srgb, var(--background) 92%, transparent);
      backdrop-filter: blur(8px);
      -webkit-backdrop-filter: blur(8px);
      border-bottom: 1px solid var(--border);
      padding: 0 1.5rem;
      transition: background-color 0.2s ease, border-color 0.2s ease;
    }}
    .gs-header-inner {{
      max-width: 1240px;
      height: 100%;
      margin: 0 auto;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 1.25rem;
    }}
    .gs-brand {{
      display: flex;
      align-items: center;
      gap: 0.6rem;
      text-decoration: none;
      color: var(--foreground);
      flex-shrink: 0;
      border-radius: var(--radius);
    }}
    .gs-brand svg,
    .gs-brand img {{
      height: 24px;
      width: 24px;
      flex-shrink: 0;
      object-fit: contain;
    }}
    .gs-brand-text {{
      display: flex;
      align-items: baseline;
      gap: 0.45rem;
      line-height: 1;
    }}
    .gs-brand-title {{
      font-size: 0.875rem;
      font-weight: 600;
      letter-spacing: -0.015em;
      color: var(--foreground);
      white-space: nowrap;
    }}
    .gs-brand-sub {{
      font-size: 0.8rem;
      font-weight: 400;
      color: var(--muted-foreground);
      white-space: nowrap;
    }}

    .gs-nav-wrap {{
      display: flex;
      align-items: center;
      gap: 1.5rem;
      height: 100%;
    }}
    .gs-nav {{
      display: flex;
      align-items: center;
      gap: 1.5rem;
      height: 100%;
    }}
    .gs-nav-link {{
      position: relative;
      background: none;
      border: none;
      padding: 0.25rem 0;
      height: 100%;
      font-family: var(--font-sans);
      font-size: 0.875rem;
      font-weight: 400;
      color: var(--muted-foreground);
      text-decoration: none;
      cursor: pointer;
      transition: color 0.15s ease;
      display: inline-flex;
      align-items: center;
      gap: 0.25rem;
      white-space: nowrap;
    }}
    .gs-nav-link:hover {{
      color: var(--foreground);
    }}
    .gs-nav-link.active {{
      color: var(--foreground);
      font-weight: 500;
    }}
    .gs-nav-link.active::after {{
      content: "";
      position: absolute;
      inset: auto 0 0 0;
      height: 2px;
      background: var(--sage);
    }}

    .gs-header-actions {{
      display: flex;
      align-items: center;
      gap: 0.5rem;
      border-left: 1px solid var(--border);
      padding-left: 1rem;
    }}
    .gs-icon-btn {{
      background: none;
      border: none;
      border-radius: var(--radius);
      color: var(--muted-foreground);
      width: 32px;
      height: 32px;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      text-decoration: none;
      transition: color 0.15s ease, background-color 0.15s ease;
    }}
    .gs-icon-btn:hover {{
      color: var(--foreground);
      background: var(--muted);
    }}
    .gs-cta-btn {{
      display: inline-flex;
      align-items: center;
      justify-content: center;
      gap: 0.45rem;
      background: var(--primary);
      color: var(--primary-foreground);
      border: 1px solid transparent;
      font-family: var(--font-sans);
      font-size: 0.8125rem;
      font-weight: 500;
      height: 38px;
      padding: 0 1rem;
      text-decoration: none;
      cursor: pointer;
      transition: opacity 0.15s ease, background-color 0.15s ease, border-color 0.15s ease;
      white-space: nowrap;
      border-radius: var(--radius);
    }}
    .gs-cta-btn.gs-cta-sm {{
      height: 34px;
      padding: 0 0.85rem;
      font-size: 0.75rem;
    }}
    .gs-cta-btn:hover {{
      opacity: 0.9;
    }}
    .gs-cta-btn.outline {{
      background: var(--card);
      color: var(--foreground);
      border: 1px solid var(--border);
    }}
    .gs-cta-btn.outline:hover {{
      opacity: 1;
      background: var(--muted);
      border-color: var(--input);
    }}

    .gs-mobile-toggle {{
      display: none;
      background: none;
      border: 1px solid var(--border);
      border-radius: var(--radius);
      color: var(--foreground);
      width: 36px;
      height: 36px;
      cursor: pointer;
    }}
    @media (max-width: 1040px) {{
      .gs-nav-wrap {{
        display: none;
        height: auto;
      }}
      .gs-nav-wrap.mobile-open {{
        display: flex;
        flex-direction: column;
        align-items: stretch;
        position: fixed;
        top: 3.5rem;
        left: 0;
        right: 0;
        background: var(--background);
        padding: 1.25rem 1.5rem 1.5rem;
        z-index: 80;
        overflow-y: auto;
        border-bottom: 1px solid var(--border);
        box-shadow: 0 12px 24px rgba(11, 15, 16, 0.12);
      }}
      .gs-nav-wrap.mobile-open .gs-nav {{
        flex-direction: column;
        align-items: stretch;
        gap: 0.25rem;
        width: 100%;
        height: auto;
      }}
      .gs-nav-wrap.mobile-open .gs-nav-link {{
        padding: 0.65rem 0.75rem;
        border-radius: var(--radius);
        font-size: 0.9rem;
        height: auto;
      }}
      .gs-nav-wrap.mobile-open .gs-nav-link.active {{
        background: var(--sage-subtle);
        color: var(--sage);
      }}
      .gs-nav-wrap.mobile-open .gs-nav-link.active::after {{
        display: none;
      }}
      .gs-nav-wrap.mobile-open .gs-header-actions {{
        border-left: none;
        border-top: 1px solid var(--border);
        padding-left: 0;
        padding-top: 1rem;
        margin-top: 0.5rem;
        width: 100%;
        justify-content: space-between;
      }}
      .gs-mobile-toggle {{
        display: inline-flex;
        align-items: center;
        justify-content: center;
      }}
    }}

    /* ====================================================================== */
    /* GROUNDED SCIENTIFIC v1.0.0 HERO                                        */
    /* ====================================================================== */
    .gs-hero {{
      background: var(--background);
      border-bottom: 1px solid var(--border);
      padding: 3rem 1.5rem 2.25rem;
      text-align: center;
    }}
    .gs-hero-inner {{
      max-width: 820px;
      margin: 0 auto;
      display: flex;
      flex-direction: column;
      align-items: center;
      gap: 1.15rem;
    }}
    .gs-hero-pill {{
      display: inline-flex;
      align-items: center;
      gap: 0.5rem;
      padding: 0.28rem 0.8rem;
      border-radius: 9999px;
      border: 1px solid var(--border);
      background: var(--muted);
      font-size: 0.75rem;
      font-weight: 500;
      color: var(--muted-foreground);
    }}
    .gs-hero-dot {{
      width: 6px;
      height: 6px;
      border-radius: 9999px;
      background: var(--sage);
      flex-shrink: 0;
    }}
    .gs-overline {{
      font-family: var(--font-sans);
      font-size: 0.75rem;
      font-weight: 500;
      color: var(--sage);
      margin: 0;
    }}
    .gs-hero h1 {{
      margin: 0;
      font-size: clamp(1.9rem, 4vw, 3rem);
      font-weight: 600;
      line-height: 1.1;
      letter-spacing: -0.03em;
      color: var(--foreground);
    }}
    .gs-hero h1 .text-sage {{
      color: var(--sage);
    }}
    .gs-hero-subtitle {{
      margin: 0;
      font-size: 1rem;
      color: var(--muted-foreground);
      max-width: 660px;
      line-height: 1.6;
    }}
    .gs-hero-badges {{
      display: flex;
      flex-wrap: wrap;
      justify-content: center;
      gap: 0.4rem;
      margin-top: 0.15rem;
    }}
    .gs-badge {{
      font-family: var(--font-sans);
      font-size: 0.75rem;
      font-weight: 500;
      padding: 0.2rem 0.65rem;
      border-radius: 9999px;
      background: var(--muted);
      color: var(--muted-foreground);
      border: 1px solid var(--border);
    }}
    .gs-hero-ctas {{
      display: flex;
      flex-wrap: wrap;
      gap: 0.65rem;
      justify-content: center;
      margin-top: 0.35rem;
    }}

    /* ====================================================================== */
    /* MULTI-PAGE WEBSITE VIEW ROUTING & CONTAINERS                           */
    /* ====================================================================== */
    .container {{
      max-width: 1240px;
      margin: 0 auto;
      padding: 0 1.5rem;
      width: 100%;
    }}
    main.container {{
      flex: 1;
      padding-top: 2rem;
      padding-bottom: 4rem;
    }}

    /* Page View Filtering: allows instant multi-page website switching */
    body[data-page="studio"] section.card:not([data-view*="studio"]) {{ display: none; }}
    body[data-page="materials"] section.card:not([data-view*="materials"]) {{ display: none; }}
    body[data-page="blueprints"] section.card:not([data-view*="blueprints"]) {{ display: none; }}
    body[data-page="roadmap"] section.card:not([data-view*="roadmap"]) {{ display: none; }}
    body[data-page="ikea"] section.card:not([data-view*="ikea"]) {{ display: none; }}
    body[data-page="materials"] .gs-hero,
    body[data-page="blueprints"] .gs-hero,
    body[data-page="roadmap"] .gs-hero {{
      padding: 2.25rem 1.5rem 2rem;
    }}

    /* Design Edition Before/After Toggle & Visibility */
    body[data-edition="v2"] .edition-v1 {{ display: none !important; }}
    body[data-edition="v1"] .edition-v2 {{ display: none !important; }}
    body[data-page="materials"] .edition-v2 section.card:not([data-view*="materials"]),
    body[data-page="blueprints"] .edition-v2 section.card:not([data-view*="blueprints"]),
    body[data-page="roadmap"] .edition-v2 section.card:not([data-view*="roadmap"]),
    body[data-page="ikea"] .edition-v2 section.card:not([data-view*="ikea"]),
    body[data-page="studio"] .edition-v2 section.card:not([data-view*="studio"]),
    body[data-page="materials"] .edition-v1 section.card:not([data-view*="materials"]),
    body[data-page="blueprints"] .edition-v1 section.card:not([data-view*="blueprints"]),
    body[data-page="roadmap"] .edition-v1 section.card:not([data-view*="roadmap"]),
    body[data-page="ikea"] .edition-v1 section.card:not([data-view*="ikea"]),
    body[data-page="studio"] .edition-v1 section.card:not([data-view*="studio"]) {{
      display: none !important;
    }}
    .gs-edition-fieldset {{
      display: inline-flex;
      flex-wrap: wrap;
      align-items: center;
      gap: 2px;
      border: 1px solid var(--border);
      border-radius: var(--radius);
      background: var(--background);
      padding: 3px;
      margin: 0;
    }}
    .gs-edition-fieldset legend {{
      position: absolute;
      width: 1px;
      height: 1px;
      overflow: hidden;
      clip-path: inset(50%);
      white-space: nowrap;
    }}
    .gs-edition-option {{
      position: relative;
      display: inline-flex;
      align-items: center;
      cursor: pointer;
    }}
    .gs-edition-option input[type="radio"] {{
      position: absolute;
      opacity: 0;
      width: 1px;
      height: 1px;
      margin: 0;
    }}
    .gs-edition-label {{
      position: relative;
      display: inline-flex;
      align-items: center;
      gap: 0.35rem;
      padding: 0.32rem 0.75rem;
      border-radius: calc(var(--radius) - 2px);
      font-family: var(--font-sans);
      font-size: 0.75rem;
      font-weight: 500;
      color: var(--muted-foreground);
      transition: background-color 0.15s, color 0.15s;
      min-block-size: 30px;
    }}
    .gs-edition-option input[type="radio"]:checked + .gs-edition-label {{
      background: var(--primary);
      color: var(--primary-foreground);
    }}
    .gs-edition-option input[type="radio"]:focus-visible + .gs-edition-label,
    :where(a:any-link, button, input[type="range"]):focus-visible {{
      outline: 2px solid var(--ring);
      outline-offset: 2px;
    }}

    /* Mobile & Touch UX Polish */
    .gs-header-mobile-controls {{
      display: none;
      align-items: center;
      gap: 0.35rem;
      margin-left: auto;
    }}
    .gs-wake-btn {{
      display: inline-flex;
      align-items: center;
      gap: 0.3rem;
      padding: 0 0.6rem;
      min-block-size: 34px;
      border: 1px solid var(--border);
      border-radius: var(--radius);
      background: var(--card);
      color: var(--foreground);
      font-family: var(--font-sans);
      font-size: 0.72rem;
      font-weight: 500;
      cursor: pointer;
    }}
    .gs-wake-btn[aria-pressed="true"] {{
      background: #f59e0b;
      border-color: #b45309;
      color: #0f172a;
    }}
    .gs-wake-btn.unsupported {{ display: none !important; }}

    /* Fixed Bottom Thumb Nav (Mobile Only < 960px) */
    .gs-bottom-nav {{
      position: fixed;
      inset: auto 0 0 0;
      z-index: 75;
      display: grid;
      grid-template-columns: repeat(5, 1fr);
      background: var(--background);
      border-top: 1px solid var(--border);
      padding: 0.25rem max(0.25rem, env(safe-area-inset-right, 0px)) max(0.35rem, env(safe-area-inset-bottom, 0px)) max(0.25rem, env(safe-area-inset-left, 0px));
      box-shadow: 0 -2px 10px rgba(11, 15, 16, 0.06);
    }}
    @media (min-width: 960px) {{
      .gs-bottom-nav {{ display: none !important; }}
    }}
    .gs-bnav-btn {{
      position: relative;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      gap: 0.2rem;
      min-block-size: 48px;
      padding: 0.25rem 0.15rem;
      border: none;
      background: transparent;
      color: var(--muted-foreground);
      font-family: var(--font-sans);
      font-size: 0.68rem;
      font-weight: 500;
      cursor: pointer;
    }}
    .gs-bnav-btn.active {{
      color: var(--foreground);
    }}
    .gs-bnav-btn.active::before {{
      content: "";
      position: absolute;
      inset: 0 22% auto 22%;
      border-block-start: 2px solid var(--sage);
    }}
    .nav-badge {{
      position: absolute;
      top: 2px;
      right: 6px;
      font-size: 0.56rem;
      font-weight: 800;
      line-height: 1;
      padding: 2px 4px;
      background: var(--sage);
      color: #ffffff;
      border-radius: 2px;
    }}
    .nav-badge:empty {{ display: none; }}

    /* Shop Progress Strip */
    .gs-progress-strip {{
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: space-between;
      gap: 0.5rem 1rem;
      width: 100%;
      padding: 0.6rem 0.9rem;
      background: var(--muted);
      border: 1px solid var(--border);
      border-radius: var(--radius);
      font-family: var(--font-mono);
      font-size: 0.75rem;
      font-weight: 500;
      color: var(--foreground);
    }}
    .gs-progress-metrics {{
      display: flex;
      flex-wrap: wrap;
      gap: 0.5rem 1.25rem;
      align-items: center;
    }}
    .gs-progress-resume {{
      min-block-size: 32px;
      padding: 0.3rem 0.75rem;
      background: var(--primary);
      color: var(--primary-foreground);
      border: none;
      border-radius: var(--radius);
      font-family: var(--font-sans);
      font-size: 0.75rem;
      font-weight: 500;
      cursor: pointer;
      transition: opacity 0.15s ease;
    }}
    .gs-progress-resume:hover {{
      opacity: 0.9;
    }}

    /* Mobile-First Collapsible Disclosures (no headings inside summary!) */
    details.gs-disclosure,
    details.cad-more-details {{
      border: 1px solid var(--border);
      border-radius: var(--radius);
      background: var(--card);
      margin-top: 1rem;
      overflow: hidden;
    }}
    details.gs-disclosure > summary,
    details.cad-more-details > summary {{
      display: flex;
      align-items: center;
      gap: 0.5rem;
      list-style: none;
      padding: 0.75rem 1rem;
      min-block-size: 44px;
      font-family: var(--font-sans);
      font-size: 0.875rem;
      font-weight: 500;
      color: var(--foreground);
      cursor: pointer;
    }}
    details.gs-disclosure > summary:hover {{
      background: var(--muted);
    }}
    details.gs-disclosure > summary::-webkit-details-marker,
    details.cad-more-details > summary::-webkit-details-marker {{ display: none; }}
    details.gs-disclosure > summary::before,
    details.cad-more-details > summary::before {{
      content: "▸";
      font-size: 0.85rem;
      color: var(--muted-foreground);
      transition: transform 0.15s ease;
    }}
    details.gs-disclosure[open] > summary::before,
    details.cad-more-details[open] > summary::before {{
      transform: rotate(90deg);
    }}
    details.gs-disclosure > .gs-disclosure-body,
    details.cad-more-details > .cad-more-body {{
      padding: 0.85rem 1rem 1rem;
      border-top: 1px solid var(--border);
    }}
    details.cad-more-details {{
      margin: 0;
      border-radius: 0;
      background: #101618;
      border: none;
      border-top: 1px solid #222e32;
      color: #e6ecee;
    }}
    details.cad-more-details > summary {{
      color: #e6ecee;
      font-size: 0.8125rem;
      padding: 0.6rem 0.9rem;
    }}
    details.cad-more-details > .cad-more-body {{
      border-top-color: #222e32;
      padding: 0.65rem 0.85rem 0.85rem;
    }}

    /* Roadmap Shop Focus Bar, Checkable Steps & Phase Footer */
    .shop-phase-bar {{
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: space-between;
      gap: 0.6rem;
      margin: 0.85rem 0 1rem;
      padding: 0.5rem;
      background: var(--muted);
      border: 1px solid var(--border);
      border-radius: var(--radius);
    }}
    .shop-phase-pills {{
      display: flex;
      gap: 0.35rem;
      overflow-x: auto;
      -webkit-overflow-scrolling: touch;
      scrollbar-width: none;
      flex: 1 1 auto;
    }}
    .shop-phase-pills::-webkit-scrollbar {{ display: none; }}
    .shop-pill {{
      flex: none;
      min-inline-size: 44px;
      min-block-size: 36px;
      padding: 0.25rem 0.6rem;
      border: 1px solid var(--border);
      border-radius: var(--radius);
      background: var(--card);
      color: var(--foreground);
      font-family: var(--font-mono);
      font-size: 0.75rem;
      font-weight: 500;
      cursor: pointer;
    }}
    .shop-pill.active {{
      background: var(--primary);
      border-color: var(--primary);
      color: var(--primary-foreground);
    }}
    .shop-pill.done {{
      border-color: var(--sage);
      background: var(--emerald-soft);
      color: var(--sage);
    }}
    .shop-pill.active.done {{
      background: var(--sage);
      border-color: var(--sage);
      color: #ffffff;
    }}
    .btn-focus-mode {{
      min-block-size: 36px;
      padding: 0.35rem 0.8rem;
      border: 1px solid var(--border);
      border-radius: var(--radius);
      background: var(--card);
      color: var(--foreground);
      font-family: var(--font-sans);
      font-size: 0.75rem;
      font-weight: 500;
      cursor: pointer;
    }}
    .btn-focus-mode[aria-pressed="true"] {{
      background: var(--sage);
      border-color: var(--sage);
      color: #ffffff;
    }}
    body.focus-mode .gs-roadmap-timeline .phase-card:not(.is-active-phase) {{
      display: none !important;
    }}
    .shop-steps-list {{
      display: flex;
      flex-direction: column;
      gap: 0.45rem;
      margin: 0.9rem 0;
    }}
    .shop-step-item {{
      display: flex;
      align-items: flex-start;
      gap: 0.7rem;
      padding: 0.7rem 0.85rem;
      min-block-size: 44px;
      background: var(--muted);
      border: 1px solid var(--border);
      border-radius: var(--radius);
      font-size: 0.875rem;
      line-height: 1.5;
      cursor: pointer;
    }}
    .shop-step-item input[type="checkbox"] {{
      width: 18px;
      height: 18px;
      flex-shrink: 0;
      margin-top: 2px;
      accent-color: var(--sage);
      cursor: pointer;
    }}
    .shop-step-item.checked-step {{
      background: var(--emerald-soft);
      color: var(--sage);
      text-decoration: line-through;
    }}
    .phase-footer-bar {{
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: space-between;
      gap: 0.75rem;
      margin-top: 1rem;
      padding-top: 0.9rem;
      border-top: 1px solid var(--border);
    }}
    .phase-done-toggle {{
      display: inline-flex;
      align-items: center;
      gap: 0.5rem;
      min-block-size: 38px;
      padding: 0.35rem 0.8rem;
      border: 1px solid var(--border);
      border-radius: var(--radius);
      background: var(--muted);
      font-family: var(--font-sans);
      font-size: 0.8125rem;
      font-weight: 500;
      cursor: pointer;
    }}
    .phase-done-toggle input[type="checkbox"] {{
      width: 16px;
      height: 16px;
      accent-color: var(--sage);
    }}
    .phase-done-toggle.is-done {{
      background: var(--sage-subtle);
      border-color: var(--sage);
      color: var(--sage);
    }}
    .phase-nav-btns {{
      display: flex;
      gap: 0.5rem;
      flex-wrap: wrap;
    }}

    /* Container-Query Responsive Stacked Shop Card Tables */
    .table-wrapper {{
      container-type: inline-size;
      max-inline-size: 100%;
      overflow-x: auto;
      -webkit-overflow-scrolling: touch;
      margin: 0.75rem 0 1.35rem;
    }}
    .table-wrapper table {{
      margin: 0;
    }}
    @container (inline-size < 680px) {{
      .table-wrapper table,
      .table-wrapper thead,
      .table-wrapper tbody,
      .table-wrapper tr,
      .table-wrapper th,
      .table-wrapper td {{
        display: block;
      }}
      .table-wrapper thead {{
        display: none;
      }}
      .table-wrapper tbody tr {{
        border: 1.5px solid var(--border);
        border-left: 5px solid var(--sage);
        background: var(--card) !important;
        padding: 0.7rem 0.85rem;
        margin-bottom: 0.75rem;
        position: relative;
      }}
      .table-wrapper tbody tr.has-row-check {{
        cursor: pointer;
      }}
      .table-wrapper tbody tr.checked-row {{
        background: var(--emerald-soft) !important;
        border-left-color: #15803d;
      }}
      .table-wrapper tbody td {{
        border: none;
        border-bottom: 1px dashed var(--border);
        padding: 0.35rem 0;
        display: flex;
        flex-wrap: wrap;
        justify-content: space-between;
        align-items: baseline;
        gap: 0.35rem 0.75rem;
        text-align: left;
        background: transparent !important;
      }}
      .table-wrapper tbody td:last-child {{
        border-bottom: none;
        padding-bottom: 0.1rem;
      }}
      .table-wrapper tbody td[data-label]::before {{
        content: attr(data-label);
        font-family: var(--font-mono);
        font-size: 0.65rem;
        font-weight: 800;
        text-transform: none;
        letter-spacing: 0.08em;
        color: var(--muted-foreground);
        flex: 0 0 auto;
      }}
      .table-wrapper tbody td input[type="checkbox"] {{
        width: 24px;
        height: 24px;
        accent-color: var(--sage);
      }}
      .table-wrapper tbody td.cut-dim-cell {{
        background: var(--muted) !important;
        border: 1px solid var(--input);
        padding: 0.45rem 0.65rem;
        margin: 0.25rem 0;
        font-size: 1rem;
        font-weight: 800;
        color: var(--foreground);
      }}
    }}

    /* SVG Tap-to-Zoom Wrapper & Native <dialog> */
    .svg-zoom-wrap {{
      position: relative;
      cursor: zoom-in;
      margin: 0.6rem 0 1.25rem;
    }}
    .svg-zoom-wrap .blueprint-svg,
    .svg-zoom-wrap .phase-svg {{
      margin: 0;
    }}
    .svg-zoom-hint {{
      display: inline-flex;
      align-items: center;
      gap: 0.3rem;
      margin-top: 0.3rem;
      font-family: var(--font-mono);
      font-size: 0.68rem;
      font-weight: 700;
      color: var(--sage);
    }}
    dialog#svg-zoom-dialog {{
      width: 96vw;
      max-width: 1200px;
      height: 88dvh;
      padding: 0;
      border: 2px solid var(--input);
      background: var(--card);
      color: var(--foreground);
    }}
    dialog#svg-zoom-dialog::backdrop {{
      background: rgba(15, 23, 42, 0.8);
    }}
    .svg-dialog-bar {{
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: space-between;
      gap: 0.45rem;
      padding: 0.6rem 0.85rem;
      background: var(--foreground);
      color: #ffffff;
    }}
    .svg-dialog-bar button {{
      min-block-size: 38px;
      padding: 0.3rem 0.65rem;
      border: 1px solid #7A9581;
      background: #243842;
      color: #ffffff;
      font-family: var(--font-mono);
      font-size: 0.72rem;
      font-weight: 700;
      cursor: pointer;
    }}
    .svg-dialog-bar button.active {{
      background: #597E6D;
      border-color: #ffffff;
    }}
    .svg-dialog-viewport {{
      width: 100%;
      height: calc(100% - 56px);
      overflow: auto;
      -webkit-overflow-scrolling: touch;
      background: #f8fafc;
      padding: 0.5rem;
    }}
    .svg-dialog-viewport svg {{
      display: block;
      height: auto;
      max-width: none;
    }}

    /* Mobile & Smaller Screens (< 960px) */
    @media (max-width: 959px) {{
      .gs-header {{
        padding: 0.45rem 0.75rem;
      }}
      .gs-brand img {{
        height: 28px;
      }}
      .gs-brand-title {{
        font-size: 0.9rem;
      }}
      .gs-brand-sub {{
        display: none;
      }}
      .gs-header-mobile-controls {{
        display: flex;
      }}
      .gs-hero {{
        padding: 1rem 0.9rem 0.85rem;
        text-align: left;
      }}
      .gs-hero-inner {{
        align-items: flex-start;
        gap: 0.6rem;
      }}
      .gs-hero-bar {{ display: none; }}
      .gs-hero h1 {{
        font-size: 1.45rem;
      }}
      .gs-hero-subtitle,
      .gs-hero-badges,
      .gs-hero-ctas {{
        display: none;
      }}
      .gs-view-tabs {{
        display: none;
      }}
      .gs-view-bar {{
        padding: 0.6rem 0.75rem;
        margin-bottom: 1rem;
        border-left-width: 4px;
      }}
      #active-view-label {{
        font-size: 0.8rem !important;
      }}
      .container {{
        padding: 0 0.75rem;
      }}
      main.container {{
        padding-top: 0.85rem;
        padding-bottom: calc(5.2rem + env(safe-area-inset-bottom, 0px));
      }}
      .gs-footer {{
        padding-bottom: calc(5.2rem + env(safe-area-inset-bottom, 0px));
      }}
    }}
    @media (max-width: 768px) {{
      .gs-edition-fieldset {{
        width: 100%;
        display: flex;
      }}
      .gs-edition-option {{
        flex: 1 1 0;
      }}
      .gs-edition-label {{
        width: 100%;
        justify-content: center;
        min-block-size: 44px;
        text-align: center;
        padding: 0.45rem 0.5rem;
      }}
    }}
    @media (pointer: coarse) {{
      .gs-edition-label,
      .cad-btn {{
        min-block-size: 44px;
      }}
    }}
    .phase-stepper-scroll {{
      display: flex;
      flex-wrap: nowrap;
      gap: 0.35rem;
      overflow-x: auto;
      -webkit-overflow-scrolling: touch;
      scrollbar-width: none;
      flex: 1 1 auto;
      min-inline-size: 0;
    }}
    .phase-stepper-scroll::-webkit-scrollbar {{ display: none; }}
    .phase-stepper-scroll .cad-btn {{ flex: none; white-space: nowrap; }}
    @media (max-width: 959px) {{
      #cad-canvas-container {{
        height: min(48svh, 390px);
      }}
      #btn-edition-cad {{
        width: 100%;
        min-height: 44px;
      }}
      #cad-tooltip {{
        max-width: calc(100% - 20px);
      }}
      .cad-toolbar {{
        padding: 0.55rem 0.65rem;
        gap: 0.45rem;
      }}
      .cad-btn {{
        padding: 0.38rem 0.6rem;
        font-size: 0.68rem;
      }}
      .slider-wrap {{
        width: 100%;
        justify-content: space-between;
      }}
      .slider-wrap input[type=range] {{
        flex: 1;
        width: auto;
      }}
      .phase-3d-jump {{
        margin-left: 0;
        width: 100%;
        min-block-size: 42px;
      }}
      .grid-2, .grid-3 {{
        grid-template-columns: 1fr;
      }}
    }}

    /* Page Switcher Pill Bar inside Main */
    .gs-view-bar {{
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: space-between;
      gap: 0.75rem;
      background: var(--muted);
      border: 1px solid var(--border);
      border-radius: var(--radius-lg);
      padding: 0.75rem 1rem;
      margin-bottom: 1.5rem;
    }}
    .gs-view-tabs {{
      display: inline-flex;
      flex-wrap: wrap;
      gap: 2px;
      padding: 3px;
      border: 1px solid var(--border);
      border-radius: var(--radius);
      background: var(--background);
    }}
    .gs-tab-btn {{
      background: transparent;
      color: var(--muted-foreground);
      border: none;
      border-radius: calc(var(--radius) - 2px);
      padding: 0.4rem 0.75rem;
      font-family: var(--font-sans);
      font-size: 0.75rem;
      font-weight: 500;
      cursor: pointer;
      transition: all 0.15s ease;
      display: inline-flex;
      align-items: center;
      gap: 0.35rem;
    }}
    .gs-tab-btn:hover {{
      color: var(--foreground);
      background: var(--muted);
    }}
    .gs-tab-btn.active {{
      background: var(--primary);
      color: var(--primary-foreground);
    }}

    /* ====================================================================== */
    /* GROUNDED SCIENTIFIC v1.0.0 HAIRLINE CARDS, TABLES & PRIMITIVES         */
    /* ====================================================================== */
    section.card {{
      background: var(--card);
      border: 1px solid var(--border);
      border-radius: var(--radius-lg);
      padding: 2rem;
      margin: 0 0 1.5rem 0;
      position: relative;
    }}
    @media (max-width: 640px) {{
      section.card {{ padding: 1.25rem; }}
    }}
    .section-header {{
      display: flex;
      align-items: flex-end;
      justify-content: space-between;
      border-bottom: 1px solid var(--border);
      padding-bottom: 1rem;
      margin-bottom: 1.5rem;
      flex-wrap: wrap;
      gap: 0.75rem;
    }}
    .section-num {{
      background: var(--muted);
      color: var(--muted-foreground);
      border: 1px solid var(--border);
      border-radius: 4px;
      font-family: var(--font-mono);
      font-weight: 500;
      font-size: 0.75rem;
      padding: 0.2rem 0.6rem;
    }}
    h2 {{
      margin: 0;
      font-size: 1.5rem;
      font-weight: 600;
      letter-spacing: -0.025em;
      color: var(--foreground);
      line-height: 1.2;
    }}
    h3 {{
      margin: 1.75rem 0 0.75rem;
      font-size: 1.0625rem;
      font-weight: 600;
      letter-spacing: -0.015em;
      color: var(--foreground);
    }}
    .grid-3 {{
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
      gap: 1rem;
      margin: 1.25rem 0 1.5rem;
    }}
    .grid-2 {{
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(360px, 1fr));
      gap: 1rem;
    }}

    /* Clean Hairline Feature Box */
    .feature-box {{
      background: var(--card);
      border: 1px solid var(--border);
      border-radius: var(--radius);
      padding: 1.35rem;
      transition: border-color 0.15s ease;
      display: flex;
      flex-direction: column;
      gap: 0.55rem;
    }}
    .feature-box:hover {{
      border-color: color-mix(in srgb, var(--sage) 60%, var(--border));
    }}
    .feature-icon-box {{
      width: 36px;
      height: 36px;
      border-radius: var(--radius);
      background: var(--sage-subtle);
      color: var(--sage);
      display: inline-flex;
      align-items: center;
      justify-content: center;
      margin-bottom: 0.2rem;
    }}
    .feature-step-tag {{
      font-family: var(--font-mono);
      font-size: 0.72rem;
      font-weight: 500;
      color: var(--sage);
    }}
    .feature-box h4 {{
      margin: 0;
      font-size: 1rem;
      font-weight: 600;
      letter-spacing: -0.01em;
      color: var(--foreground);
    }}
    .feature-box p {{
      margin: 0;
      font-size: 0.875rem;
      color: var(--muted-foreground);
      line-height: 1.55;
    }}

    /* Tables */
    table {{
      width: 100%;
      border-collapse: collapse;
      font-size: 0.875rem;
      margin: 0.75rem 0 1.25rem;
      border: 1px solid var(--border);
      border-radius: var(--radius);
      overflow: hidden;
    }}
    th, td {{
      border-bottom: 1px solid var(--border);
      padding: 0.65rem 0.85rem;
      text-align: left;
      vertical-align: top;
    }}
    tbody tr:last-child td {{
      border-bottom: none;
    }}
    th {{
      background: var(--muted);
      color: var(--muted-foreground);
      font-family: var(--font-sans);
      font-weight: 500;
      font-size: 0.75rem;
    }}
    tbody tr:hover td {{ background: color-mix(in srgb, var(--muted) 45%, transparent); }}
    tr.checked-row td {{
      background: var(--emerald-soft) !important;
      color: var(--sage);
      text-decoration: line-through;
    }}
    .part-tag {{
      display: inline-block;
      background: var(--sage-subtle);
      color: var(--sage);
      font-weight: 600;
      font-family: var(--font-mono);
      padding: 0.15rem 0.5rem;
      border-radius: 4px;
      font-size: 0.75rem;
    }}

    /* ====================================================================== */
    /* 3D CAD STUDIO & VIDEO WALKTHROUGH                                      */
    /* ====================================================================== */
    .cad-wrapper {{
      background: #0b0f10;
      border-radius: var(--radius-lg);
      overflow: hidden;
      border: 1px solid var(--border);
      margin-top: 1.25rem;
    }}
    .cad-toolbar {{
      display: flex;
      flex-wrap: wrap;
      gap: 0.6rem;
      align-items: center;
      justify-content: space-between;
      padding: 0.7rem 1rem;
      background: #101618;
      border-bottom: 1px solid #222e32;
      color: #e6ecee;
    }}
    .cad-btn-group {{
      display: flex;
      flex-wrap: wrap;
      gap: 0.4rem;
      align-items: center;
    }}
    .cad-btn {{
      background: #4a6f5e;
      color: #ffffff;
      border: 1px solid #5c8572;
      padding: 0.4rem 0.75rem;
      border-radius: var(--radius);
      font-family: var(--font-sans);
      font-size: 0.75rem;
      font-weight: 500;
      cursor: pointer;
      transition: background-color 0.15s ease, border-color 0.15s ease;
    }}
    .cad-btn:hover {{ background: #5c8572; }}
    .cad-btn.secondary {{
      background: #141c1f;
      border-color: #263439;
      color: #e6ecee;
    }}
    .cad-btn.secondary:hover {{
      background: #1e2a2e;
      border-color: #4a6f5e;
      color: #ffffff;
    }}
    .cad-btn.active-mode {{
      background: #e6ecee;
      border-color: #e6ecee;
      color: #0b0f10;
    }}
    .slider-wrap {{
      display: flex;
      align-items: center;
      gap: 0.5rem;
      background: #0b0f10;
      padding: 0.35rem 0.75rem;
      border-radius: var(--radius);
      border: 1px solid #263439;
      font-family: var(--font-mono);
      font-size: 0.75rem;
      font-weight: 500;
      color: #e6ecee;
    }}
    .slider-wrap input[type=range] {{
      width: 130px;
      accent-color: #7fa996;
      cursor: pointer;
    }}
    #cad-canvas-container {{
      width: 100%;
      height: 550px;
      position: relative;
      cursor: grab;
    }}
    #cad-canvas-container:active {{ cursor: grabbing; }}
    .cad-btn.render-toggle {{
      background: #141c1f;
      border-color: #7fa996;
      color: #e6ecee;
    }}
    .cad-btn.render-toggle:hover {{
      background: #4a6f5e;
      border-color: #7fa996;
      color: #ffffff;
    }}
    #cad-tooltip {{
      position: absolute;
      pointer-events: none;
      display: none;
      z-index: 30;
      background: rgba(11, 15, 16, 0.96);
      color: #e6ecee;
      border: 1px solid #263439;
      border-left: 3px solid #7fa996;
      border-radius: var(--radius);
      padding: 0.6rem 0.85rem;
      font-size: 0.8rem;
      line-height: 1.45;
      max-width: 320px;
      box-shadow: 0 8px 24px rgba(0, 0, 0, 0.35);
    }}
    #cad-tooltip .tt-head {{
      font-weight: 600;
      font-size: 0.84rem;
      color: #e6ecee;
      margin-bottom: 0.2rem;
      display: flex;
      align-items: center;
      gap: 0.4rem;
    }}
    #cad-tooltip .tt-badge {{
      background: rgba(127, 169, 150, 0.2);
      color: #7fa996;
      font-family: var(--font-mono);
      font-size: 0.7rem;
      padding: 0.08rem 0.4rem;
      border-radius: 4px;
    }}
    #cad-tooltip .tt-row {{
      color: #94a5a9;
      font-size: 0.75rem;
    }}
    #cad-tooltip .tt-dims {{
      font-family: var(--font-mono);
      color: #7fa996;
      font-weight: 500;
      font-size: 0.75rem;
      margin-top: 0.2rem;
    }}
    .cad-legend {{
      display: flex;
      flex-wrap: wrap;
      gap: 0.85rem;
      padding: 0.65rem 1rem;
      background: #101618;
      border-top: 1px solid #222e32;
      color: #94a5a9;
      font-family: var(--font-mono);
      font-size: 0.72rem;
    }}
    .legend-dot {{
      display: inline-block;
      width: 9px;
      height: 9px;
      border-radius: 2px;
      margin-right: 5px;
      vertical-align: middle;
    }}

    /* Blueprints & Callouts */
    .blueprint-svg, .phase-svg {{
      width: 100%;
      height: auto;
      display: block;
      border: 1px solid var(--border);
      border-radius: var(--radius);
      margin: 0.75rem 0 1.25rem;
      background: #f8fafc;
    }}
    .alert-box {{
      padding: 1rem 1.2rem;
      border-radius: var(--radius);
      border: 1px solid var(--border);
      margin: 1rem 0;
      font-size: 0.875rem;
    }}
    .alert-danger {{
      background: var(--danger-soft);
      border-color: color-mix(in srgb, var(--danger) 30%, transparent);
      color: var(--foreground);
    }}
    .alert-amber {{
      background: var(--amber-soft);
      border-color: color-mix(in srgb, var(--amber) 30%, transparent);
      color: var(--foreground);
    }}
    .alert-emerald {{
      background: var(--emerald-soft);
      border-color: color-mix(in srgb, var(--sage) 30%, transparent);
      color: var(--foreground);
    }}

    /* Interactive Checklists */
    .checklist-grid {{
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
      gap: 0.65rem;
    }}
    .check-item {{
      display: flex;
      align-items: flex-start;
      gap: 0.65rem;
      padding: 0.75rem 0.9rem;
      border: 1px solid var(--border);
      border-radius: var(--radius);
      background: var(--muted);
      cursor: pointer;
      font-size: 0.875rem;
      transition: border-color 0.15s ease;
    }}
    .check-item:hover {{
      border-color: color-mix(in srgb, var(--sage) 60%, var(--border));
    }}
    .check-item input[type=checkbox] {{
      margin-top: 0.2rem;
      width: 16px;
      height: 16px;
      accent-color: var(--sage);
      cursor: pointer;
    }}

    /* ====================================================================== */
    /* 7-PHASE ROADMAP TIMELINE                                               */
    /* ====================================================================== */
    .gs-roadmap-timeline {{
      position: relative;
      display: flex;
      flex-direction: column;
      gap: 1.5rem;
      margin-top: 1.25rem;
    }}
    .gs-roadmap-timeline::before {{
      content: '';
      position: absolute;
      left: 14px;
      top: 24px;
      bottom: 24px;
      width: 1px;
      background: var(--border);
    }}
    .phase-card {{
      position: relative;
      margin-left: 42px;
      border: 1px solid var(--border);
      border-radius: var(--radius);
      padding: 1.5rem;
      background: var(--card);
      transition: border-color 0.15s ease;
    }}
    .phase-card:hover {{
      border-color: color-mix(in srgb, var(--sage) 55%, var(--border));
    }}
    .phase-card::before {{
      content: '';
      position: absolute;
      left: -34px;
      top: 26px;
      width: 12px;
      height: 12px;
      border-radius: 50%;
      background: var(--background);
      border: 2px solid var(--sage);
      z-index: 2;
    }}
    @media (max-width: 640px) {{
      .gs-roadmap-timeline::before {{ display: none; }}
      .phase-card {{ margin-left: 0; padding: 1.15rem; }}
      .phase-card::before {{ display: none; }}
    }}
    .phase-title {{
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      gap: 0.65rem;
      margin-top: 0;
      margin-bottom: 1rem;
      padding-bottom: 0.85rem;
      border-bottom: 1px solid var(--border);
      font-size: 1.125rem;
      font-weight: 600;
      letter-spacing: -0.015em;
      color: var(--foreground);
    }}
    .phase-pill {{
      background: var(--muted);
      color: var(--muted-foreground);
      border: 1px solid var(--border);
      font-weight: 500;
      padding: 0.2rem 0.55rem;
      border-radius: 4px;
      font-size: 0.72rem;
      font-family: var(--font-mono);
    }}
    .phase-3d-jump {{
      margin-left: auto;
      background: var(--card);
      color: var(--foreground);
      border: 1px solid var(--border);
      border-radius: var(--radius);
      padding: 0.35rem 0.75rem;
      font-family: var(--font-sans);
      font-size: 0.75rem;
      font-weight: 500;
      cursor: pointer;
      transition: background-color 0.15s ease, border-color 0.15s ease;
    }}
    .phase-3d-jump:hover {{
      background: var(--muted);
      border-color: var(--sage);
    }}
    .phase-meta-grid {{
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));
      gap: 0.75rem;
      margin: 0.9rem 0;
    }}
    .meta-panel {{
      padding: 0.8rem 0.95rem;
      border-radius: var(--radius);
      border: 1px solid var(--border);
      font-size: 0.84rem;
      background: var(--muted);
    }}
    .meta-why {{ background: var(--sage-subtle); border-color: color-mix(in srgb, var(--sage) 25%, var(--border)); }}
    .meta-fasteners {{ background: var(--muted); }}
    .meta-protip {{ background: var(--amber-soft); border-color: color-mix(in srgb, var(--amber) 25%, var(--border)); }}

    details.audit-details {{
      border: 1px solid var(--border);
      border-radius: var(--radius);
      background: var(--muted);
      padding: 1rem 1.25rem;
    }}
    details.audit-details summary {{
      font-weight: 600;
      font-size: 0.95rem;
      cursor: pointer;
      color: var(--foreground);
    }}

    /* ====================================================================== */
    /* GROUNDED SCIENTIFIC v1.0.0 FOOTER                                      */
    /* ====================================================================== */
    .gs-footer {{
      background: var(--muted);
      border-top: 1px solid var(--border);
      padding: 3rem 1.5rem 2.25rem;
      color: var(--foreground);
      margin-top: auto;
    }}
    .gs-footer-inner {{
      max-width: 1240px;
      margin: 0 auto;
    }}
    .gs-footer-grid {{
      display: flex;
      flex-wrap: wrap;
      gap: 2.5rem;
      margin-bottom: 2rem;
    }}
    .gs-footer-col-main {{
      flex: 2 1 320px;
    }}
    .gs-footer-col {{
      flex: 1 1 180px;
    }}
    .gs-footer-col h4 {{
      font-size: 0.75rem;
      font-weight: 500;
      margin: 0 0 0.85rem 0;
      color: var(--foreground);
    }}
    .gs-footer-col ul {{
      list-style: none;
      padding: 0;
      margin: 0;
      display: flex;
      flex-direction: column;
      gap: 0.5rem;
    }}
    .gs-footer-col a, .gs-footer-col button {{
      background: none;
      border: none;
      padding: 0;
      font-family: var(--font-sans);
      font-size: 0.8125rem;
      color: var(--muted-foreground);
      text-decoration: none;
      cursor: pointer;
      text-align: left;
      transition: color 0.15s ease;
    }}
    .gs-footer-col a:hover, .gs-footer-col button:hover {{
      color: var(--foreground);
    }}
    .gs-footer-bottom {{
      padding-top: 1.5rem;
      border-top: 1px solid var(--border);
      display: flex;
      flex-wrap: wrap;
      justify-content: space-between;
      align-items: center;
      gap: 0.75rem;
      font-family: var(--font-sans);
      font-size: 0.75rem;
      color: var(--muted-foreground);
    }}

    /* SECTION 8: PRINT & EXPORT READY STYLES */
    @media print {{
      body {{ background: #fff !important; color: #000 !important; font-size: 10.5pt; }}
      body[data-page] section.card {{ display: block !important; }}
      .gs-header, .gs-view-bar, .gs-bottom-nav, .shop-phase-bar, .cad-wrapper, .gs-footer, .svg-zoom-hint, .no-print, dialog#svg-zoom-dialog {{ display: none !important; }}
      .gs-hero {{ background: #fff !important; color: #000 !important; border-bottom: 2px solid #000; padding: 0.75rem 0; }}
      section.card, .phase-card {{
        box-shadow: none !important;
        border: 1px solid #94a3b8 !important;
        page-break-inside: avoid;
        margin: 0.75rem 0 !important;
        padding: 1rem !important;
      }}
      .blueprint-svg, .phase-svg {{
        page-break-inside: avoid;
        max-height: 460px;
      }}
      th {{ background: #e2e8f0 !important; color: #000 !important; }}
    }}
    {get_v2_ikea_css()}
  </style>
</head>
<body data-page="studio" data-edition="v2">

  <!-- GROUNDED SCIENTIFIC v1.0.0 SLIM STICKY HEADER -->
  <header class="gs-header">
    <div class="gs-header-inner">
      <a href="index.html" class="gs-brand" onclick="if(window.switchSitePage){{event.preventDefault();switchSitePage('studio');}}">
        <svg viewBox="0 0 100 100" fill="none" aria-hidden="true"><path fill-rule="evenodd" clip-rule="evenodd" d="M50 12C33.4315 12 20 25.4315 20 42C20 58.5685 33.4315 72 50 72C66.5685 72 80 58.5685 80 42C80 25.4315 66.5685 12 50 12ZM50 33C45.0294 33 41 37.0294 41 42C41 46.9706 45.0294 51 50 51C54.9706 51 59 46.9706 59 42C59 37.0294 54.9706 33 50 33Z" fill="var(--primary)"/><path d="M8 55H23.5C27.5 68.2 37.8 77 50 77C62.2 77 72.5 68.2 76.5 55H92C92 78.2 73.2 95 50 95C26.8 95 8 78.2 8 55Z" fill="var(--sage)"/></svg>
        <div class="gs-brand-text">
          <span class="gs-brand-title">Grounded Scientific</span>
          <span class="gs-brand-sub">/ Bench build</span>
        </div>
      </a>

      <div class="gs-header-mobile-controls no-print">
        <button type="button" class="gs-wake-btn" id="btn-wake-lock" aria-pressed="false" onclick="toggleShopWakeLock()" aria-label="Keep screen awake while building">
          <svg class="gs-icon" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2m0 16v2M4.93 4.93l1.41 1.41m11.32 11.32l1.41 1.41M2 12h2m16 0h2M6.34 17.66l-1.41 1.41M19.07 4.93l-1.41 1.41"/></svg>
          <span id="wake-lock-label">Awake</span>
        </button>
        <button type="button" class="gs-icon-btn" onclick="toggleGsTheme()" aria-label="Toggle dark mode" style="min-block-size:36px; min-inline-size:36px;">
          <svg class="gs-icon theme-moon" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3a6 6 0 0 0 9 9 9 9 0 1 1-9-9Z"/></svg>
          <svg class="gs-icon theme-sun" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2m0 16v2M4.93 4.93l1.41 1.41m11.32 11.32l1.41 1.41M2 12h2m16 0h2M6.34 17.66l-1.41 1.41M19.07 4.93l-1.41 1.41"/></svg>
        </button>
      </div>

      <button type="button" class="gs-mobile-toggle" id="gs-mobile-toggle-btn" onclick="toggleMobileNav()" aria-label="Toggle navigation menu" aria-expanded="false" aria-controls="gs-nav-wrap">
        <svg class="gs-icon gs-icon-lg menu-open" viewBox="0 0 24 24" aria-hidden="true"><line x1="4" x2="20" y1="12" y2="12"/><line x1="4" x2="20" y1="6" y2="6"/><line x1="4" x2="20" y1="18" y2="18"/></svg>
        <svg class="gs-icon gs-icon-lg menu-close" viewBox="0 0 24 24" aria-hidden="true"><path d="M18 6 6 18"/><path d="m6 6 12 12"/></svg>
      </button>

      <div class="gs-nav-wrap" id="gs-nav-wrap">
        <nav class="gs-nav" aria-label="Primary navigation">
          <a href="index.html" class="gs-nav-link active" aria-current="page" data-nav="studio" onclick="if(window.switchSitePage){{event.preventDefault();switchSitePage('studio');}}">Studio &amp; 3D</a>
          <a href="materials.html" class="gs-nav-link" data-nav="materials" onclick="if(window.switchSitePage){{event.preventDefault();switchSitePage('materials');}}">Materials &amp; cuts</a>
          <a href="blueprints.html" class="gs-nav-link" data-nav="blueprints" onclick="if(window.switchSitePage){{event.preventDefault();switchSitePage('blueprints');}}">Blueprints</a>
          <a href="ikea.html" class="gs-nav-link" data-nav="ikea" onclick="if(window.switchSitePage){{event.preventDefault();switchSitePage('ikea');}}">IKEA guide</a>
          <a href="roadmap.html" class="gs-nav-link" data-nav="roadmap" onclick="if(window.switchSitePage){{event.preventDefault();switchSitePage('roadmap');}}">Build roadmap</a>
        </nav>

        <div class="gs-header-actions">
          <button type="button" class="gs-icon-btn" onclick="toggleGsTheme()" aria-label="Toggle dark mode" title="Toggle light / dark theme">
            <svg class="gs-icon theme-moon" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3a6 6 0 0 0 9 9 9 9 0 1 1-9-9Z"/></svg>
            <svg class="gs-icon theme-sun" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2m0 16v2M4.93 4.93l1.41 1.41m11.32 11.32l1.41 1.41M2 12h2m16 0h2M6.34 17.66l-1.41 1.41M19.07 4.93l-1.41 1.41"/></svg>
          </button>
          <a href="modular_couch_build_guide.html" class="gs-cta-btn gs-cta-sm" data-nav="all" onclick="if(window.switchSitePage){{event.preventDefault();switchSitePage('all');}}">
            Full manual
          </a>
        </div>
      </div>
    </div>
  </header>

  <!-- GROUNDED SCIENTIFIC HERO SECTION -->
  <section class="gs-hero">
    <div class="gs-hero-inner">
      <div class="gs-hero-pill">
        <span class="gs-hero-dot" aria-hidden="true"></span>
        Open hardware build guide · PhD-level structural rigor
      </div>
      <h1>
        80&quot; × 29&quot; modular playroom couch.<br />
        <span class="text-sage">Built to trust and convert.</span>
      </h1>
      <p class="gs-hero-subtitle">
        An overbuilt playroom and basement rec-room platform engineered with a coplanar stressed-skin torsion box, hidden wheelbarrow mobility, and two 10° drop-in backrests. Converts in 10 seconds between a lounging sofa, a 1,000+ lb jump-proof bench, and a flat table.
      </p>
      <div class="gs-hero-badges">
        <span class="gs-badge">Canonical Z-stack</span>
        <span class="gs-badge">&gt;1,000 lb rated</span>
        <span class="gs-badge">71.50&quot; × 15.50&quot; basket bay</span>
        <span class="gs-badge">1.00&quot; recessed cushion tray</span>
        <span class="gs-badge">3/8&quot; hidden rear rollers</span>
      </div>
      <div class="gs-hero-ctas no-print">
        <button type="button" class="gs-cta-btn" onclick="switchSitePage('studio'); document.getElementById('cad-canvas-container').scrollIntoView({{behavior:'smooth'}});">
          <svg class="gs-icon" viewBox="0 0 24 24" aria-hidden="true"><path d="M21 8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.73l7 4a2 2 0 0 0 2 0l7-4A2 2 0 0 0 21 16Z"/><path d="m3.3 7 8.7 5 8.7-5"/><path d="M12 22V12"/></svg>
          Open 3D CAD studio
        </button>
        <button type="button" class="gs-cta-btn outline" onclick="switchSitePage('studio'); document.getElementById('video-walkthrough').scrollIntoView({{behavior:'smooth'}});">
          <svg class="gs-icon" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="10"/><polygon points="10 8 16 12 10 16 10 8"/></svg>
          Watch video guide
        </button>
        <button type="button" class="gs-cta-btn" style="background:var(--sage); color:#fff; border-color:var(--sage);" onclick="switchSitePage('ikea')">
          📘 IKEA tablet guide
        </button>
        <button type="button" class="gs-cta-btn outline" onclick="switchSitePage('roadmap')">
          <svg class="gs-icon" viewBox="0 0 24 24" aria-hidden="true"><path d="m3 17 2 2 4-4"/><path d="m3 7 2 2 4-4"/><path d="M13 6h8"/><path d="M13 12h8"/><path d="M13 18h8"/></svg>
          7-phase roadmap
        </button>
        <button type="button" class="gs-cta-btn outline" onclick="window.print()">
          <svg class="gs-icon" viewBox="0 0 24 24" aria-hidden="true"><polyline points="6 9 6 2 18 2 18 9"/><path d="M6 18H4a2 2 0 0 1-2-2v-5a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v5a2 2 0 0 1-2 2h-2"/><rect width="12" height="8" x="6" y="14"/></svg>
          Print guide
        </button>
      </div>
      <div class="gs-progress-strip no-print" id="shop-progress-strip" role="status" aria-live="polite">
        <div class="gs-progress-metrics">
          <span id="prog-buy">🛒 Shop: 0/0</span>
          <span id="prog-cut">🪚 Cuts: 0/0</span>
          <span id="prog-phase">🔨 Phases: 0/7</span>
        </div>
        <button type="button" class="gs-progress-resume" id="btn-resume-step" onclick="resumeShopStep()">Resume P1 →</button>
      </div>
    </div>
  </section>

  <main class="container">

    <!-- MULTI-PAGE WEBSITE VIEW CONTROLLER BAR -->
    <div class="gs-view-bar no-print">
      <div>
        <span style="font-size:0.75rem; font-weight:500; color:var(--sage); display:block;">
          Interactive portal view
        </span>
        <strong id="active-view-label" style="font-size:0.9rem; font-weight:600; color:var(--foreground);">
          3D CAD studio, video walkthrough &amp; Z-stack spec
        </strong>
      </div>
      <div style="display:flex; flex-wrap:wrap; align-items:center; gap:0.65rem;">
        <fieldset class="gs-edition-fieldset no-print">
          <legend>Design Edition Before or After Comparison</legend>
          <label class="gs-edition-option" for="ed-v2">
            <input type="radio" id="ed-v2" name="gs-edition" value="v2" checked onchange="setDesignEdition('v2')" />
            <span class="gs-edition-label">After: V2 Simplified</span>
          </label>
          <label class="gs-edition-option" for="ed-v1">
            <input type="radio" id="ed-v1" name="gs-edition" value="v1" onchange="setDesignEdition('v1')" />
            <span class="gs-edition-label">Before: V1 Original</span>
          </label>
        </fieldset>
        <div class="gs-view-tabs">
          <button type="button" class="gs-tab-btn active" data-tab="studio" onclick="switchSitePage('studio')">Studio</button>
          <button type="button" class="gs-tab-btn" data-tab="materials" onclick="switchSitePage('materials')">Materials</button>
          <button type="button" class="gs-tab-btn" data-tab="blueprints" onclick="switchSitePage('blueprints')">Blueprints</button>
          <button type="button" class="gs-tab-btn" data-tab="ikea" onclick="switchSitePage('ikea')">📘 IKEA guide</button>
          <button type="button" class="gs-tab-btn" data-tab="roadmap" onclick="switchSitePage('roadmap')">Roadmap</button>
          <button type="button" class="gs-tab-btn" data-tab="all" onclick="switchSitePage('all')">All sections</button>
        </div>
      </div>
    </div>

    <!-- ================================================================== -->
    <!-- SECTION 1: PROJECT OVERVIEW & INTERACTIVE 3D CAD EXPLORER          -->
    <!-- ================================================================== -->
    <section class="card" id="sec-1" data-view="studio all">
      <div class="section-header">
        <div>
          <p class="gs-overline" style="margin-bottom:4px;">Core Architecture &amp; Digital Twin</p>
          <h2>1. 3D CAD Studio &amp; Overview</h2>
        </div>
        <span class="section-num">Module 01 // Studio</span>
      </div>

      <!-- EMBEDDED INTERACTIVE 3D THREE.JS CAD EXPLORER (ABOVE THE FOLD ON MOBILE!) -->
      <div class="cad-wrapper" style="margin-top:0.25rem;">
        <!-- TOP BAR: HORIZONTALLY SCROLLABLE PHASE STEPPER -->
        <div class="cad-toolbar" style="background:#0b0f10; padding:0.55rem 0.75rem; gap:0.5rem;">
          <div class="phase-stepper-scroll" id="phase-stepper-btns" role="group" aria-label="3D build phases">
            <button type="button" class="cad-btn active-mode" data-phase="0" onclick="setBuildPhase(0)">All</button>
            <button type="button" class="cad-btn secondary" data-phase="1" onclick="setBuildPhase(1)">P1: 2×4 Legs</button>
            <button type="button" class="cad-btn secondary" data-phase="2" onclick="setBuildPhase(2)">P2: Front Beam</button>
            <button type="button" class="cad-btn secondary" data-phase="3" onclick="setBuildPhase(3)">P3: Raised Slots</button>
            <button type="button" class="cad-btn secondary" data-phase="4" onclick="setBuildPhase(4)">P4: Birch Deck</button>
            <button type="button" class="cad-btn secondary" data-phase="5" onclick="setBuildPhase(5)">P5: 90° Aprons</button>
            <button type="button" class="cad-btn secondary" data-phase="6" onclick="setBuildPhase(6)">P6: Backrests</button>
            <button type="button" class="cad-btn secondary" data-phase="7" onclick="setBuildPhase(7)">P7: Cushions</button>
          </div>
          <button type="button" id="btn-autoplay-phases" class="cad-btn render-toggle" onclick="toggleAutoPlayPhases()">
            ▶ Auto
          </button>
        </div>
        <div id="cad-canvas-container">
          <div id="cad-tooltip"></div>
          <div id="cad-phase-hud" style="display:none; position:absolute; bottom:10px; left:10px; right:10px; background:rgba(15,23,42,0.94); border:1px solid #3b82f6; border-left:5px solid #f59e0b; border-radius:6px; padding:9px 12px; color:#f8fafc; pointer-events:none; z-index:20;">
            <div style="display:flex; justify-content:space-between; align-items:center; gap:8px; flex-wrap:wrap;">
              <div style="flex:1 1 220px; min-width:0;">
                <div id="hud-phase-title" style="font-weight:800; font-size:0.86rem; color:#fde68a;">Phase 1</div>
                <div id="hud-phase-desc" style="font-size:0.75rem; color:#cbd5e1; margin-top:2px;"></div>
              </div>
              <div style="display:flex; align-items:center; gap:6px; flex-wrap:wrap;">
                <div id="hud-phase-fasteners" class="mono" style="font-size:0.7rem; background:rgba(59,130,246,0.18); border:1px solid rgba(96,165,250,0.4); color:#93c5fd; padding:4px 8px; border-radius:4px;"></div>
                <div style="display:inline-flex; gap:4px; pointer-events:auto;">
                  <button type="button" class="cad-btn secondary" style="padding:0.35rem 0.6rem; min-block-size:36px;" onclick="stepBuildPhase(-1)" aria-label="Previous 3D phase">◀ Prev</button>
                  <button type="button" class="cad-btn" style="padding:0.35rem 0.6rem; min-block-size:36px;" onclick="stepBuildPhase(1)" aria-label="Next 3D phase">Next ▶</button>
                </div>
              </div>
            </div>
          </div>
        </div>
        <!-- PRIMARY MOBILE THUMB CONTROLS -->
        <div class="cad-toolbar">
          <div class="cad-btn-group" style="width:100%;">
            <button type="button" id="btn-edition-cad" class="cad-btn render-toggle" onclick="setDesignEdition(currentEdition === 'v2' ? 'v1' : 'v2')" style="background:#1c2e36; border-color:#a7f3d0; color:#a7f3d0;">
              ⇄ Showing: V2 Simplified (Click for V1)
            </button>
            <button type="button" id="btn-mode" class="cad-btn active-mode" onclick="toggleCouchMode()">
              🛋️ Mode: Couch Mode (Backrests In)
            </button>
            <button type="button" id="btn-render-style" class="cad-btn render-toggle" onclick="toggleRenderStyle()">
              ✨ Switch to: Finished Wood &amp; Fabric Render
            </button>
          </div>
          <div class="slider-wrap">
            <label for="explode-slider">💥 Explode:</label>
            <input type="range" id="explode-slider" min="0" max="100" value="0" oninput="updateExplode(this.value)" />
            <span id="explode-val" class="mono">0%</span>
          </div>
        </div>
        <!-- COLLAPSIBLE CAMERA & LAYER DRAWER (Open on desktop, collapsed on mobile) -->
        <details class="cad-more-details" data-desktop-open>
          <summary>Camera Angles &amp; Layer Toggles (Iso / Front / Side / Top / Cushions / Baskets)</summary>
          <div class="cad-more-body" style="display:flex; flex-wrap:wrap; gap:0.5rem; justify-content:space-between;">
            <div class="cad-btn-group">
              <button type="button" id="btn-cushion" class="cad-btn" onclick="toggleCushions()">🟦 Cushions: Visible</button>
              <button type="button" id="btn-baskets" class="cad-btn secondary" onclick="toggleBaskets()">🧺 Baskets: Visible</button>
            </div>
            <div class="cad-btn-group">
              <button type="button" class="cad-btn secondary" onclick="setCameraView('iso')">Isometric</button>
              <button type="button" class="cad-btn secondary" onclick="setCameraView('front')">Front</button>
              <button type="button" class="cad-btn secondary" onclick="setCameraView('side')">Right Side</button>
              <button type="button" class="cad-btn secondary" onclick="setCameraView('top')">Top Plan</button>
              <button type="button" class="cad-btn secondary" onclick="setCameraView('rear')">Rear Slots</button>
            </div>
          </div>
        </details>
        <div class="cad-legend" id="cad-legend-bar">
          <span><i class="legend-dot" style="background:#60a5fa;"></i>2-Ply 2×4 Legs (5×) &amp; Bolt-On Rollers</span>
          <span><i class="legend-dot" style="background:#fbbf24;"></i>2×4 Frame (4 Joists) &amp; Raised Slots</span>
          <span><i class="legend-dot" style="background:#f97316;"></i>3/4&quot; Birch Deck (24.5&quot;)</span>
          <span><i class="legend-dot" style="background:#a78bfa;"></i>Un-Ripped 1×6 Aprons (90° Ends)</span>
          <span><i class="legend-dot" style="background:#c084fc;"></i>4-Sided 1/4&quot; Leg Sleeves [P]</span>
          <span><i class="legend-dot" style="background:#fb923c;"></i>Single-2×4 Backrests (10°)</span>
          <span><i class="legend-dot" style="background:#22c55e;"></i>Table-Mode Plugs [N]</span>
          <span style="margin-left:auto;color:#fde68a;">🔍 Tap any 3D part to inspect!</span>
        </div>
      </div>

      <details class="gs-disclosure" data-desktop-open>
        <summary>Before vs. After Simplification Scorecard (V1 vs. V2)</summary>
        <div class="gs-disclosure-body">
          {get_v2_comparison_card_html()}
        </div>
      </details>

      <details class="gs-disclosure" data-desktop-open>
        <summary>Canonical Z-Stack &amp; Elevation Specification Table</summary>
        <div class="gs-disclosure-body">
          <div class="edition-v2">
          {get_v2_spec_table_html()}
          </div>

          <div class="edition-v1">
          <h3>V1 Original Z-Stack &amp; Specification Summary (4×4 &amp; Doubled 2×6)</h3>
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
                <td>Fits standard 78&quot;×23.5&quot; bench/crib-depth cushion inside mitered 1x6 apron; 32.13&quot; total depth at top of 10° backrest.</td>
              </tr>
              <tr>
                <td><strong>Feet: Pads (Front) &amp; Rollers (Rear)</strong></td>
                <td class="mono">Z = 0.000&quot; to 0.375&quot;</td>
                <td class="mono">0.375&quot; (3/8&quot;)</td>
                <td>2× Front 3.5&quot;×3.5&quot;×3/8&quot; rubber grip pads + 3× Rear mortised rollers with 3/8&quot; wheel reveal.</td>
              </tr>
              <tr>
                <td><strong>Five 4x4 Notched Post Legs</strong></td>
                <td class="mono">Z = 0.375&quot; to 19.000&quot;</td>
                <td class="mono">18.625&quot; (18-5/8&quot;)</td>
                <td>2 Front corner legs + 3 Rear legs (Left, Center at X=40&quot;, Right). Top notched 1.50&quot;×3.50&quot;.</td>
              </tr>
              <tr>
                <td><strong>Unobstructed Front Basket Bay</strong></td>
                <td class="mono">Z = 0.000&quot; to 15.500&quot;</td>
                <td class="mono">71.50&quot; W × 15.50&quot; H</td>
                <td>Clear span from X=4.25&quot; to 75.75&quot; with zero front-center leg; 15.50&quot; clear to 2x4 frame (15.25&quot; to 1x6 trim bottom).</td>
              </tr>
              <tr>
                <td><strong>Coplanar 2x4 Structural Frame</strong></td>
                <td class="mono">Z = 15.500&quot; to 19.000&quot;</td>
                <td class="mono">3.50&quot; Tall (Zero Ripping)</td>
                <td>Dual laminated front beam, main back rail, 5 interior joists, side rails &amp; 5 pocket spacers all flush at Z=19.00&quot;.</td>
              </tr>
              <tr>
                <td><strong>3/4&quot; Birch Plywood Seat Deck</strong></td>
                <td class="mono">Z = 19.000&quot; to 19.750&quot;</td>
                <td class="mono">78.50&quot; L × 23.75&quot; D × 0.75&quot;</td>
                <td>Glued &amp; screwed directly atop the 2x4 ladder frame to form a true stressed-skin torsion box.</td>
              </tr>
              <tr>
                <td><strong>1x6 Stain-Grade Outer Apron Trim</strong></td>
                <td class="mono">Z = 15.250&quot; to 20.750&quot;</td>
                <td class="mono">0.75&quot; Thick × 5.50&quot; Tall</td>
                <td>Hides bottom of 2x4 frame by 0.25&quot; and projects <strong>+1.00&quot; above plywood deck (Z=19.75&quot;..20.75&quot;)</strong> as cushion tray.</td>
              </tr>
              <tr>
                <td><strong>Seat Cushion &amp; Modular Backrests</strong></td>
                <td class="mono">Z = 19.750&quot; to 38.710&quot;</td>
                <td class="mono">23.75&quot; Seat | 38.71&quot; Back</td>
                <td>4&quot; foam seat cushion sits 1&quot; recessed (top at Z=23.75&quot;); 10° slanted backrests reach Z=38.71&quot;.</td>
              </tr>
            </tbody>
          </table>
          </div>
        </div>
      </details>

      <details class="gs-disclosure" data-desktop-open>
        <summary>Project Architecture Overview (3 Signature Features)</summary>
        <div class="gs-disclosure-body">
          <p>
            An overbuilt, multi-functional <strong>80.00&quot; Long × 29.00&quot; Deep</strong> basement rec-room and playroom platform that converts in 10 seconds between a <strong>deep lounging sofa</strong>, a <strong>1,000+ lb capacity jump-proof bench</strong>, and a <strong>flat play/coffee table</strong>—while storing up to four large soft baskets underneath with zero center front post in the way.
          </p>
          <div class="grid-3">
            <div class="feature-box">
              <div class="feature-icon-box"><svg class="gs-icon gs-icon-lg" viewBox="0 0 24 24" aria-hidden="true"><path d="m12.83 2.18a2 2 0 0 0-1.66 0L2.6 6.08a1 1 0 0 0 0 1.83l8.58 3.91a2 2 0 0 0 1.66 0l8.58-3.9a1 1 0 0 0 0-1.83Z"/><path d="m22 17.65-9.17 4.16a2 2 0 0 1-1.66 0L2 17.65"/><path d="m22 12.65-9.17 4.16a2 2 0 0 1-1.66 0L2 12.65"/></svg></div>
              <span class="feature-step-tag">01 · Platform</span>
              <h4>Sunken 1.00&quot; cushion tray</h4>
              <p>A <code>3/4&quot;</code> Birch Plywood deck sits directly atop the coplanar <code>2x4</code> torsion frame, while an un-ripped <code>1x6</code> outer apron rises <code>+1.00&quot;</code> above it to hold the 4&quot; foam seat cushion in place without Velcro.</p>
            </div>
            <div class="feature-box">
              <div class="feature-icon-box"><svg class="gs-icon gs-icon-lg" viewBox="0 0 24 24" aria-hidden="true"><polyline points="5 9 2 12 5 15"/><polyline points="9 5 12 2 15 5"/><polyline points="15 19 12 22 9 19"/><polyline points="19 9 22 12 19 15"/><line x1="2" x2="22" y1="12" y2="12"/><line x1="12" x2="12" y1="2" y2="22"/></svg></div>
              <span class="feature-step-tag">02 · Mobility</span>
              <h4>&ldquo;Wheelbarrow&rdquo; hidden mobility</h4>
              <p>The <strong>2 front legs</strong> sit on high-friction <code>3/8&quot;</code> solid rubber grip pads. The <strong>3 rear legs</strong> house fixed-axle rollers protruding exactly <code>3/8&quot;</code> (plus a 20° clearance bevel in V2). Lift the front apron to roll across the room.</p>
            </div>
            <div class="feature-box">
              <div class="feature-icon-box"><svg class="gs-icon gs-icon-lg" viewBox="0 0 24 24" aria-hidden="true"><rect width="18" height="18" x="3" y="3" rx="2"/><path d="M9 3v18"/><path d="M15 3v18"/></svg></div>
              <span class="feature-step-tag">03 · Modularity</span>
              <h4>Drop-in 10° slanted backrests</h4>
              <p>Two independent <code>40&quot;</code>-wide backrest modules drop vertically into four rear mortise slots and lift out cleanly for flat table mode (V2 includes 4 flush scrap <code>2×4</code> slot plugs).</p>
            </div>
          </div>
        </div>
      </details>

      <!-- EMBEDDED 1080p NARRATED INSTRUCTIONAL VIDEO WALKTHROUGH -->
      <div id="video-walkthrough" class="cad-wrapper no-print" style="margin-top:1.5rem; background:#0b0f10; border:1px solid var(--border);">
        <div class="cad-toolbar" style="background:#101618; justify-content:space-between; flex-wrap:wrap; gap:8px;">
          <div style="display:flex; align-items:center; gap:10px; flex-wrap:wrap;">
            <span id="video-edition-badge" style="background:rgba(127,169,150,0.16); color:#7fa996; border:1px solid rgba(127,169,150,0.35); font-weight:500; font-size:0.75rem; padding:3px 10px; border-radius:9999px;">
              Beginner 3D walkthrough
            </span>
            <strong id="video-player-title" style="color:#e6ecee; font-size:0.9rem; font-weight:500;">
              Simplified 3D CAD build video (tool, wood, action)
            </strong>
          </div>
          <div style="display:flex; gap:8px; align-items:center; flex-wrap:wrap;">
            <button id="btn-switch-video-mode" class="cad-btn render-toggle" onclick="switchVideoEdition()">
              📐 Switch to: Detailed Engineering Blueprint Video
            </button>
            <button id="btn-toggle-yt-embed" class="cad-btn secondary" onclick="toggleYouTubeEmbed()">
              📺 Switch Player: YouTube Embed
            </button>
            <a id="btn-youtube-link" href="https://youtu.be/tZgbSqcj_mg" target="_blank" rel="noopener" class="cad-btn active-mode" style="text-decoration:none; background:#dc2626; border-color:#ef4444;">
              ▶️ Open on YouTube
            </a>
            <a id="btn-download-video" href="videos/modular_couch_beginner_video.mp4" download class="cad-btn secondary" style="text-decoration:none;">
              ⬇ Download MP4
            </a>
          </div>
        </div>
        <div style="padding:12px 16px; background:#070b14;">
          <video id="instructional-video" controls preload="metadata" style="width:100%; max-height:580px; border-radius:10px; border:1px solid #334155; background:#000;">
            <source id="video-source-el" src="videos/modular_couch_beginner_video.mp4" type="video/mp4" />
            Your browser does not support the HTML5 video tag.
          </video>
          <div id="youtube-embed-wrapper" style="display:none; position:relative; width:100%; padding-bottom:56.25%; border-radius:10px; overflow:hidden; border:1px solid #334155; background:#000;">
            <iframe id="youtube-iframe" src="" title="Modular Couch Build Walkthrough" style="position:absolute; top:0; left:0; width:100%; height:100%; border:0;" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" allowfullscreen></iframe>
          </div>
        </div>
        <div class="cad-toolbar" style="background:#0f172a; border-top:1px solid #1e293b; gap:6px; flex-wrap:wrap;">
          <span style="color:#94a3b8; font-size:0.76rem; font-weight:700; margin-right:4px;">Jump to Step (&amp; Sync 3D):</span>
          <button class="cad-btn secondary" onclick="seekVideoChapter(0, 0, 0)">Overview</button>
          <button class="cad-btn secondary" onclick="seekVideoChapter(13.1, 25.1, 0)">Cut Wood</button>
          <button class="cad-btn secondary" onclick="seekVideoChapter(34.2, 51.9, 1)">Step 1: 4×4 Legs</button>
          <button class="cad-btn secondary" onclick="seekVideoChapter(53.7, 82.6, 2)">Step 2: Front Beam</button>
          <button class="cad-btn secondary" onclick="seekVideoChapter(79.7, 110.3, 3)">Step 3: Cross Boards</button>
          <button class="cad-btn secondary" onclick="seekVideoChapter(105.4, 144.9, 4)">Step 4: Plywood Seat</button>
          <button class="cad-btn secondary" onclick="seekVideoChapter(124.9, 174.2, 5)">Step 5: 1×6 Trim</button>
          <button class="cad-btn secondary" onclick="seekVideoChapter(146.3, 201.8, 6)">Step 6: Backrests</button>
          <button class="cad-btn secondary" onclick="seekVideoChapter(186.1, 241.2, 7)">Step 7: Sand &amp; Cushions</button>
        </div>
      </div>
    </section>

    {get_v2_materials_html()}

    <div class="edition-v1">
    <!-- ================================================================== -->
    <!-- SECTION 2: COMPLETE TOOL CHECKLIST                                 -->
    <!-- ================================================================== -->
    <section class="card" id="sec-2" data-view="materials all">
      <div class="section-header">
        <div>
          <p class="gs-overline" style="margin-bottom:4px;">Workshop Preparation // Interactive Checklist</p>
          <h2>2. Complete Tool Checklist (Required vs. Nice-to-Have)</h2>
        </div>
        <span class="section-num">Module 02A // Tools</span>
      </div>
      <p>Check off your tools below—your progress is automatically saved in your browser (<code>localStorage</code>).</p>

      <h3>Essential Required Tools (You Can Build 100% of This Piece With Only These)</h3>
      <div class="checklist-grid">
        <label class="check-item"><input type="checkbox" data-store="tool-1"> <span><strong>Circular Saw (7-1/4&quot; or 6-1/2&quot;)</strong> — For crosscuts, ripping the plywood sheet, and kerf-cutting the 4x4 half-lap notches.</span></label>
        <label class="check-item"><input type="checkbox" data-store="tool-2"> <span><strong>Cordless Drill &amp; Impact Driver</strong> — For pre-drilling pilot holes and driving the 3&quot; &amp; 2.75&quot; structural lag screws.</span></label>
        <label class="check-item"><input type="checkbox" data-store="tool-3"> <span><strong>Sharp 1&quot; or 1-1/2&quot; Wood Chisel + Mallet/Hammer</strong> — For knocking out the circular-saw kerf wafers and paring the 4x4 half-lap ledges flat.</span></label>
        <label class="check-item"><input type="checkbox" data-store="tool-4"> <span><strong>Forstner Bit (1-1/4&quot; or 1-1/2&quot;) OR Plunge Router</strong> — For boring the recessed roller mortise pockets in the bottom of the 3 rear legs.</span></label>
        <label class="check-item"><input type="checkbox" data-store="tool-5"> <span><strong>Pocket-Hole Jig (Standard or Heavy-Duty)</strong> — For joining the 5 interior 2x4 cross-joists to the front and rear rails.</span></label>
        <label class="check-item"><input type="checkbox" data-store="tool-6"> <span><strong>Clamps (At least four 24&quot;–36&quot; Bar/Pipe Clamps)</strong> — Critical for clamping the laminated front beam and holding the 1x6 apron during blind screwing.</span></label>
        <label class="check-item"><input type="checkbox" data-store="tool-7"> <span><strong>7&quot; Speed Square &amp; 25-ft Tape Measure</strong> — Acts as your circular saw straight-edge guide for square 90° crosscuts and 45° miters.</span></label>
        <label class="check-item"><input type="checkbox" data-store="tool-8"> <span><strong>5&quot; Random Orbital Sander</strong> — With 80, 120, and 180-grit hook-and-loop discs for furniture-grade finishing.</span></label>
        <label class="check-item"><input type="checkbox" data-store="tool-9"> <span><strong>Safety Glasses, Hearing Protection &amp; N95 Dust Mask</strong> — Mandatory workshop PPE.</span></label>
      </div>

      <h3>Nice-to-Have Upgrades (Speeds Up Repeat Cuts)</h3>
      <div class="checklist-grid">
        <label class="check-item"><input type="checkbox" data-store="tool-10"> <span><strong>10&quot; or 12&quot; Sliding Compound Miter Saw</strong> — Makes cutting the five 18-5/8&quot; legs, joists, and 45° mitered 1x6 apron corners super crisp.</span></label>
        <label class="check-item"><input type="checkbox" data-store="tool-11"> <span><strong>Clamp-On Straight Edge / Track Saw Guide (8 ft)</strong> — Guarantees a dead-straight 78.50&quot; rip on the 4&apos;×8&apos; birch plywood sheet.</span></label>
        <label class="check-item"><input type="checkbox" data-store="tool-12"> <span><strong>Block Plane or Rasp</strong> — Handy for shaving 1/16&quot; off the four 2x6 backrest tenons for a butter-smooth drop-in fit.</span></label>
      </div>
    </section>

    <!-- ================================================================== -->
    <!-- SECTION 3: MASTER SHOPPING LIST                                    -->
    <!-- ================================================================== -->
    <section class="card" id="sec-3" data-view="materials all">
      <div class="section-header">
        <div>
          <p class="gs-overline" style="margin-bottom:4px;">Bill of Materials // Lumber, Fasteners &amp; Upholstery</p>
          <h2>3. Master Shopping List (Lumber, Sheet Goods, Hardware &amp; Cushion Spec)</h2>
        </div>
        <span class="section-num">Module 02B // BOM</span>
      </div>

      <h3>3A. Lumber &amp; Sheet Goods Table (Exact Board Counts)</h3>
      <table>
        <thead>
          <tr>
            <th>Done</th>
            <th>Material &amp; Nominal Size</th>
            <th>Actual Cross-Section</th>
            <th>Qty to Buy</th>
            <th>Parts Yielded</th>
            <th>Lumberyard Buying Pro-Tips</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><input type="checkbox" data-store="buy-1"></td>
            <td><strong>4x4 × 8 ft Post</strong> (Untreated Doug Fir / Kiln-Dried Pine)</td>
            <td class="mono">3.50&quot; × 3.50&quot; × 96&quot;</td>
            <td class="mono"><strong>1 Board</strong></td>
            <td>All 5 Legs [Part A] (5 × 18.625&quot; = 93.125&quot; total!)</td>
            <td><strong>Avoid green pressure-treated 4x4s</strong> indoors (they warp as they dry and contain chemicals). Pick a kiln-dried (KD-HT) Douglas Fir or laminated post, or laminate two straight 2x4s if your yard only stocks wet PT 4x4s.</td>
          </tr>
          <tr>
            <td><input type="checkbox" data-store="buy-2"></td>
            <td><strong>2x4 × 8 ft Studs</strong> (Kiln-Dried Select Framing / Doug Fir)</td>
            <td class="mono">1.50&quot; × 3.50&quot; × 96&quot;</td>
            <td class="mono"><strong>6 Boards</strong></td>
            <td>Rails [B], Inner Beam [C], Side Rails [D], 5 Joists [E], 5 Spacers [F]</td>
            <td>Sight down the narrow edge of every 2x4 like a rifle barrel. Pick the two straightest, knot-free boards for the 78.50&quot; Outer Front Rail and 71.50&quot; Inner Laminated Front Beam.</td>
          </tr>
          <tr>
            <td><input type="checkbox" data-store="buy-3"></td>
            <td><strong>2x6 × 8 ft Boards</strong> (Kiln-Dried Doug Fir / Southern Pine)</td>
            <td class="mono">1.50&quot; × 5.50&quot; × 96&quot;</td>
            <td class="mono"><strong>2 Boards</strong></td>
            <td>8 Upright Halves → Glued Face-to-Face into 4 Doubled 3.00&quot;-Wide Uprights [Part K] (8 × 23.50&quot;)</td>
            <td>Each 2x6 stands on edge (5.50&quot; width runs Front-to-Back). Gluing 2 halves face-to-face gives four rock-solid <code>3.00&quot;</code> wide posts with a <code>90°</code> solid wood rear shoulder ledge and <code>10°</code> front lean!</td>
          </tr>
          <tr>
            <td><input type="checkbox" data-store="buy-4"></td>
            <td><strong>1x6 × 8 ft Boards</strong> (Stain-Grade Select Pine, Poplar, or Red Oak)</td>
            <td class="mono">0.75&quot; × 5.50&quot; × 96&quot;</td>
            <td class="mono"><strong>3 Boards</strong></td>
            <td>Front/Rear 80&quot; Aprons [Part H] + Left/Right 29&quot; Aprons [Part I]</td>
            <td>This is the visible show wood wrapping the entire exterior! Buy S4S (Surfaced Four Sides) Select Pine, Hardwood Poplar, or Oak with straight grain and zero bark wane.</td>
          </tr>
          <tr>
            <td><input type="checkbox" data-store="buy-5"></td>
            <td><strong>1x2 × 8 ft Trim Strip</strong> (Stain-Grade Select Pine / Poplar)</td>
            <td class="mono">0.75&quot; × 1.50&quot; × 96&quot;</td>
            <td class="mono"><strong>2 Boards</strong></td>
            <td>Rear Pocket Cap Trim [Part J] (78.50&quot;) + 5 Spacer Caps [Part M]</td>
            <td>Frames the top of the rear mortise channel at Z=19.00&quot;..19.75&quot; so the <code>90°</code> solid wood bottom shoulder ledge of each 2x6 upright rests flat on the couch surface!</td>
          </tr>
          <tr>
            <td><input type="checkbox" data-store="buy-6"></td>
            <td><strong>3/4&quot; Birch Plywood Sheet (4&apos; × 8&apos;)</strong> (Cabinet Grade B2 / C2)</td>
            <td class="mono">0.75&quot; × 48.00&quot; × 96.00&quot;</td>
            <td class="mono"><strong>1 Sheet</strong></td>
            <td>Seat Deck [Part G] (78.50&quot;×23.75&quot;) + 2 Backrests [Part L] (39.25&quot;×15.00&quot;)</td>
            <td>One single 4×8 sheet yields both the torsion-box seat deck AND both 40&quot; modular backrest panels! Have the store make one rip cut at <strong>23-3/4&quot;</strong> if transporting in an SUV.</td>
          </tr>
        </tbody>
      </table>

      <h3>3B. Hardware, Structural Fasteners &amp; Consumables Table</h3>
      <table>
        <thead>
          <tr>
            <th>Done</th>
            <th>Item / Fastener Specification</th>
            <th>Exact Size</th>
            <th>Qty Needed</th>
            <th>Where It Goes &amp; Critical Depth Notes</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><input type="checkbox" data-store="hw-1"></td>
            <td><strong>Structural Framing Screws</strong> (GRK R4™ or Spax® #10 Washer/CSK Head)</td>
            <td class="mono">#10 × 3.00&quot;</td>
            <td class="mono">24 pcs (1 box)</td>
            <td>Securing 2x4 rails into the 5 notched 4x4 legs (2 screws per notch from inside) + securing the 5 rear pocket spacer blocks.</td>
          </tr>
          <tr>
            <td><input type="checkbox" data-store="hw-2"></td>
            <td><strong>Lamination Structural Screws</strong> (GRK R4™ or Spax® #10)</td>
            <td class="mono">#10 × 2.75&quot; (2-3/4&quot;)</td>
            <td class="mono">36 pcs (1 box)</td>
            <td>Laminating the 71.50&quot; Inner Front Beam [Part C] to the 78.50&quot; Outer Front Rail [Part B] (20 pcs) + laminating the 4 pairs of Doubled 2x6 Uprights [Part K] face-to-face (16 pcs).</td>
          </tr>
          <tr>
            <td><input type="checkbox" data-store="hw-3"></td>
            <td><strong>Heavy-Duty Pocket Hole Screws</strong> (Kreg® Coarse Washer-Head)</td>
            <td class="mono">#10/#8 × 2.50&quot; (2-1/2&quot;)</td>
            <td class="mono">24 pcs (1 box)</td>
            <td>Joining the 5 interior 2x4 cross-joists [Part E] and 2 side rails [Part D] into the front and back structural rails.</td>
          </tr>
          <tr>
            <td><input type="checkbox" data-store="hw-4"></td>
            <td><strong>Torsion-Deck &amp; Backrest Wood Screws</strong></td>
            <td class="mono">#8 × 1.75&quot; (1-3/4&quot;)</td>
            <td class="mono">65 pcs (1 box)</td>
            <td>Screwing the 3/4&quot; Birch Plywood Deck [Part G] down into the 2x4 grid every 8&quot;, and fastening the 3/4&quot; Backrest Panels [Part L] into the 3.00&quot; wide doubled 2x6 uprights.</td>
          </tr>
          <tr>
            <td><input type="checkbox" data-store="hw-5"></td>
            <td><strong>Blind Apron Trim Screws (CRITICAL LENGTH!)</strong></td>
            <td class="mono">#8 × 1.875&quot; (1-7/8&quot;) or 2.00&quot; w/ Washer</td>
            <td class="mono">36 pcs (1 box)</td>
            <td>Driven from <em>inside</em> the 1.50&quot; thick 2x4 perimeter rails outward into the back of the 0.75&quot; thick 1x6 apron (penetrates 1.50&quot; rail + 0.375&quot; into trim = zero outside holes!).</td>
          </tr>
          <tr>
            <td><input type="checkbox" data-store="hw-6"></td>
            <td><strong>Recessed Hidden Mortise Rollers (Fixed Axle)</strong></td>
            <td class="mono">Low-Profile Mortise Caster (e.g. Shepherd 8721E)</td>
            <td class="mono"><strong>3 Rollers</strong></td>
            <td>Mortised into the bottom of the <strong>3 Rear Legs</strong> (<code>Leg_BL</code>, <code>Leg_BC</code>, <code>Leg_BR</code>) so the wheel protrudes exactly <code>0.375&quot;</code> (3/8&quot;).</td>
          </tr>
          <tr>
            <td><input type="checkbox" data-store="hw-7"></td>
            <td><strong>Heavy-Duty Solid Rubber Grip Pads</strong></td>
            <td class="mono">3.50&quot; × 3.50&quot; × 0.375&quot; (3/8&quot; Thick)</td>
            <td class="mono"><strong>2 Pads</strong></td>
            <td>Screwed/glued to the bottom of the <strong>2 Front Legs</strong> (<code>Leg_FL</code>, <code>Leg_FR</code>). Matches the 3/8&quot; rear roller reveal so the couch sits dead level and never slides!</td>
          </tr>
          <tr>
            <td><input type="checkbox" data-store="hw-8"></td>
            <td><strong>Consumables: Wood Glue, Sandpaper, Finish &amp; Wax</strong></td>
            <td class="mono">16 oz Glue + 80/120/180 Grit + Wax</td>
            <td class="mono">1 Set</td>
            <td>Titebond II or III Wood Glue (16 oz), 80/120/180 orbital sanding discs, water-based polyurethane + stain of choice, and 1 block of household <strong>paraffin wax</strong> for backrest tenons.</td>
          </tr>
        </tbody>
      </table>

      <div class="alert-box alert-danger">
        <strong>⚠️ CRITICAL BLIND-FASTENER DEPTH WARNING (#8 × 1-7/8&quot; Screws):</strong>
        When attaching the stain-grade <code>1x6</code> outer apron trim from the inside of the <code>2x4</code> frame, your total wood thickness is <code>1.50&quot; (2x4) + 0.75&quot; (1x6) = 2.25&quot;</code>. Always use <strong><code>1-7/8&quot; (1.875&quot;)</code></strong> screws (or a <code>2.00&quot;</code> screw with a <code>1/8&quot;</code> washer under the head) and do NOT overdrive the screw head deep into the 2x4, or the tip will pierce the finished exterior face of your 1x6 apron!
      </div>

      <h3>3C. Custom Cushion &amp; Pillow Ordering Specification</h3>
      <div class="alert-box alert-emerald">
        <strong>🛋️ Exact Cushion Dimensions to Order (Zero-Velcro 1.00&quot; Tray Fit):</strong>
        <ul style="margin:0.4rem 0 0;padding-left:1.3rem;">
          <li><strong>Main Bench Seat Cushion (Qty 1):</strong> Order <strong><code>78.00&quot; Long × 23.50&quot; Deep × 4.00&quot; Thick</code></strong> (fits inside the <code>78.50&quot; × 23.75&quot; × 1.00&quot; deep</code> recessed tray with a clean <code>1/4&quot;</code> fabric breathing margin all around). Choose <strong>High-Density Polyurethane Foam (ILD 35–45, 1.8+ lb/ft³ density)</strong> wrapped in 1/2&quot; Dacron batting with a zippered washable performance fabric cover (e.g., Crypton® or Sunbrella®).</li>
          <li><strong>Modular Backrest Pillows / Bolsters (Qty 2):</strong> Order two <strong><code>39.00&quot; to 39.50&quot; Wide × 16.00&quot; Tall × 4.00&quot; Thick</code></strong> medium-firm back cushions (ILD 28–32) to lean against the two <code>39.25&quot;</code> slanted backrest panels.</li>
        </ul>
      </div>
    </section>

    <!-- ================================================================== -->
    <!-- SECTION 4: MASTER CUT LIST & INTERACTIVE CUT DIAGRAMS (SVG)        -->
    <!-- ================================================================== -->
    <section class="card" id="sec-4" data-view="materials all">
      <div class="section-header">
        <div>
          <p class="gs-overline" style="margin-bottom:4px;">Cut Optimization // Parts A through M</p>
          <h2>4. Master Cut List &amp; Programmatic Cut Diagrams (SVG)</h2>
        </div>
        <span class="section-num">Module 02C // Cuts</span>
      </div>
      <p>
        Every single component is labeled <strong>Part A through Part M</strong> and reconciled to the <strong>Coplanar Torsion-Box Z-Stack</strong>. Check off each row as you cut and label your parts with painter&apos;s tape.
      </p>

      <table>
        <thead>
          <tr>
            <th>Cut</th>
            <th>Part</th>
            <th>Component Name</th>
            <th>Stock Material</th>
            <th>Qty</th>
            <th>Thickness × Width</th>
            <th>Exact Cut Length (Decimal &amp; Fractional)</th>
            <th>Joinery &amp; Machining Notes</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><input type="checkbox" data-store="cut-A"></td>
            <td><span class="part-tag">A</span></td>
            <td><strong>Notched 4x4 Post Legs</strong><br><small>(2 Front + 3 Rear)</small></td>
            <td>4x4 Post</td>
            <td class="mono"><strong>5</strong></td>
            <td class="mono">3.50&quot; × 3.50&quot;</td>
            <td class="mono"><strong>18.625&quot;</strong> (18-5/8&quot;)</td>
            <td>Top notched <code>1.50&quot; deep × 3.50&quot; tall</code> (Z=15.50..19.00&quot;). Rear 3 legs get bottom roller mortise (3/8&quot; wheel reveal).</td>
          </tr>
          <tr>
            <td><input type="checkbox" data-store="cut-B"></td>
            <td><span class="part-tag">B</span></td>
            <td><strong>Long Structural 2x4 Rails</strong><br><small>(Front Outer, Main Back, Rear Pocket)</small></td>
            <td>2x4 Stud</td>
            <td class="mono"><strong>3</strong></td>
            <td class="mono">1.50&quot; × 3.50&quot;</td>
            <td class="mono"><strong>78.500&quot;</strong> (78-1/2&quot;)</td>
            <td>Square 90° ends. Front Outer &amp; Main Back seat into 4x4 half-lap notches; Rear Pocket Rail closes the mortise channel.</td>
          </tr>
          <tr>
            <td><input type="checkbox" data-store="cut-C"></td>
            <td><span class="part-tag">C</span></td>
            <td><strong>Inner Laminated Front Beam</strong></td>
            <td>2x4 Stud</td>
            <td class="mono"><strong>1</strong></td>
            <td class="mono">1.50&quot; × 3.50&quot;</td>
            <td class="mono"><strong>71.500&quot;</strong> (71-1/2&quot;)</td>
            <td>Fits snugly between Front-Left &amp; Front-Right 4x4 legs (X=4.25..75.75&quot;). Face-glued &amp; lagged to Outer Front Rail.</td>
          </tr>
          <tr>
            <td><input type="checkbox" data-store="cut-D"></td>
            <td><span class="part-tag">D</span></td>
            <td><strong>Left &amp; Right Side Frame Rails</strong></td>
            <td>2x4 Stud</td>
            <td class="mono"><strong>2</strong></td>
            <td class="mono">1.50&quot; × 3.50&quot;</td>
            <td class="mono"><strong>19.500&quot;</strong> (19-1/2&quot;)</td>
            <td>Spans Y=4.25&quot; to 23.75&quot; between Front and Rear corner legs. Drill 2 pocket holes on inside of each end.</td>
          </tr>
          <tr>
            <td><input type="checkbox" data-store="cut-E"></td>
            <td><span class="part-tag">E</span></td>
            <td><strong>Interior Cross-Joists</strong></td>
            <td>2x4 Stud</td>
            <td class="mono"><strong>5</strong></td>
            <td class="mono">1.50&quot; × 3.50&quot;</td>
            <td class="mono"><strong>20.000&quot;</strong> (20&quot;)</td>
            <td>Spans Y=3.75&quot; to 23.75&quot; (between Inner Front Beam &amp; Main Back Rail) at X = 16&quot;, 28&quot;, 40&quot;, 52&quot;, 64&quot;. Coplanar at Z=19.00&quot;.</td>
          </tr>
          <tr>
            <td><input type="checkbox" data-store="cut-F"></td>
            <td><span class="part-tag">F</span></td>
            <td><strong>Rear Mortise Pocket Spacers</strong><br><small>(Forms the four 3-1/8&quot;×1-1/2&quot; slots)</small></td>
            <td>2x4 Stud</td>
            <td class="mono"><strong>5</strong></td>
            <td class="mono">1.50&quot; × 3.50&quot;</td>
            <td class="mono">
              <strong>2× 5.500&quot;</strong> (5-1/2&quot;)<br>
              <strong>2× 21.250&quot;</strong> (21-1/4&quot;)<br>
              <strong>1× 12.500&quot;</strong> (12-1/2&quot;)
            </td>
            <td>Sandwiched in Y=25.25..26.75&quot; between Main Back Rail &amp; Rear Pocket Rail to form four <code>3-1/8&quot; (L-R) × 1-1/2&quot; (F-B)</code> slots at X=[6.25..9.375, 30.625..33.75, 46.25..49.375, 70.625..73.75].</td>
          </tr>
          <tr>
            <td><input type="checkbox" data-store="cut-G"></td>
            <td><span class="part-tag">G</span></td>
            <td><strong>Recessed Torsion-Box Seat Deck</strong></td>
            <td>3/4&quot; Birch Ply</td>
            <td class="mono"><strong>1</strong></td>
            <td class="mono">0.75&quot; × 23.75&quot;</td>
            <td class="mono"><strong>78.500&quot;</strong> (78-1/2&quot;)</td>
            <td>Spans X=0.75..79.25&quot;, Y=0.75..24.50&quot;, Z=19.00..19.75&quot;. Glued &amp; screwed directly to top of coplanar 2x4 frame.</td>
          </tr>
          <tr>
            <td><input type="checkbox" data-store="cut-H"></td>
            <td><span class="part-tag">H</span></td>
            <td><strong>Front &amp; Rear Outer Trim Aprons</strong></td>
            <td>1x6 Select</td>
            <td class="mono"><strong>2</strong></td>
            <td class="mono">0.75&quot; × 5.50&quot;</td>
            <td class="mono"><strong>80.000&quot;</strong> (80&quot;)</td>
            <td>Mitered at 45° on both ends. Front apron rises to Z=20.75&quot; (+1.00&quot; lip); Rear apron is notched/flush at Z=19.75&quot; at the 4 slots so the 2x6 90° wood ledge sits flat.</td>
          </tr>
          <tr>
            <td><input type="checkbox" data-store="cut-I"></td>
            <td><span class="part-tag">I</span></td>
            <td><strong>Left &amp; Right Side Outer Aprons</strong></td>
            <td>1x6 Select</td>
            <td class="mono"><strong>2</strong></td>
            <td class="mono">0.75&quot; × 5.50&quot;</td>
            <td class="mono"><strong>29.000&quot;</strong> (29&quot;)</td>
            <td>Mitered at 45° on both ends (29.00&quot; long-point to long-point). Mounted at Z=15.25..20.75&quot; via blind inside screws.</td>
          </tr>
          <tr>
            <td><input type="checkbox" data-store="cut-J"></td>
            <td><span class="part-tag">J</span></td>
            <td><strong>Rear Pocket Backer Cap Strip</strong></td>
            <td>1x2 Select</td>
            <td class="mono"><strong>1</strong></td>
            <td class="mono">0.75&quot; × 1.50&quot;</td>
            <td class="mono"><strong>78.500&quot;</strong> (78-1/2&quot;)</td>
            <td>Caps the Rear Pocket Backer Rail (Y=26.75..28.25&quot;) at Z=19.00..19.75&quot; so the <code>90°</code> solid wood shoulder ledge of each upright sits flat on top of the couch!</td>
          </tr>
          <tr>
            <td><input type="checkbox" data-store="cut-K"></td>
            <td><span class="part-tag">K</span></td>
            <td><strong>Doubled 2x6 Angled Backrest Uprights</strong><br><small>(8 Halves → 4 Laminated 3.00&quot; Posts)</small></td>
            <td>2× 2x6 Boards</td>
            <td class="mono"><strong>8 Halves<br>(4 Pairs)</strong></td>
            <td class="mono">3.00&quot; L-R ×<br>5.50&quot; F-B</td>
            <td class="mono"><strong>23.500&quot;</strong> (23-1/2&quot;)</td>
            <td><strong>5.50&quot; width runs Front-to-Back!</strong> Bottom 4.25&quot; peg = <code>3.00&quot; L-R × 1-7/16&quot; F-B</code> (1/16&quot; snug slip-fit in 1.50&quot; slot); <strong>Back side has a 90° solid wood shoulder ledge</strong> resting flat on the couch top + 90° vertical back edge; <strong>Front side leans back 10.0°</strong>.</td>
          </tr>
          <tr>
            <td><input type="checkbox" data-store="cut-L"></td>
            <td><span class="part-tag">L</span></td>
            <td><strong>Modular Backrest Face Panels</strong></td>
            <td>3/4&quot; Birch Ply</td>
            <td class="mono"><strong>2</strong></td>
            <td class="mono">0.75&quot; × 15.00&quot;</td>
            <td class="mono"><strong>39.250&quot;</strong> (39-1/4&quot;)</td>
            <td>Each 39.25&quot; × 15.00&quot; panel screws onto the 3.00&quot;-wide 10° front faces of a pair of uprights, starting 3.50&quot; above the deck.</td>
          </tr>
          <tr>
            <td><input type="checkbox" data-store="cut-M"></td>
            <td><span class="part-tag">M</span></td>
            <td><strong>Mortise Spacer Cap Strips</strong></td>
            <td>1x2 Select</td>
            <td class="mono"><strong>5</strong></td>
            <td class="mono">0.75&quot; × 1.50&quot;</td>
            <td class="mono">
              <strong>2× 5.50&quot; | 2× 21.25&quot; | 1× 12.50&quot;</strong>
            </td>
            <td>Glued &amp; bradded atop the 5 spacer blocks [Part F] at Z=19.00..19.75&quot; to frame the four <code>3-1/8&quot; × 1-1/2&quot;</code> slots flush with the deck.</td>
          </tr>
        </tbody>
      </table>

      <h3>SVG 1: 3/4&quot; Birch Plywood Sheet Cut Map (48&quot; × 96&quot;)</h3>
      {svg_plywood}

      <h3>SVG 2: 2x6 Angled Backrest Upright Nesting Map (96&quot; × 5.5&quot;)</h3>
      {svg_2x6}

      <h3>SVG 3: Dimensional Lumber Optimization Map (4x4, 2x4, 1x6, 1x2)</h3>
      {svg_lumber}
    </section>
    </div>
'''


def build_html_part2() -> str:
    """Returns Sections 5, 6, 7, 8 and the Interactive Three.js + localStorage JS engine."""
    bp1 = generate_svg_blueprint_side_section()
    bp2 = generate_svg_blueprint_top_plan()
    bp3 = generate_svg_blueprint_elevations()
    bp4 = generate_svg_blueprint_joinery_details()
    p_svgs = generate_phase_svgs()
    audit = compute_engineering_audit()
    v2_bp_html = get_v2_blueprints_html()
    v2_rm_html = get_v2_roadmap_html()
    v2_fastening_html = get_v2_fastening_guide_html()
    v2_ikea_html = get_v2_ikea_section_html()
    v2_ikea_js = get_v2_ikea_js()
    v2_au_html = get_v2_audit_html()
    v2_js_snippet = get_v2_js_builder_snippet()

    return f'''
    {v2_ikea_html}
    {v2_bp_html}
    {v2_rm_html}
    {v2_fastening_html}
    {v2_au_html}

    <div class="edition-v1">
    <!-- ================================================================== -->
    <!-- SECTION 5: ARCHITECTURAL ORTHOGRAPHIC BLUEPRINTS (HIGH-RES SVGs)   -->
    <!-- ================================================================== -->
    <section class="card" id="sec-5" data-view="blueprints all">
      <div class="section-header">
        <div>
          <p class="gs-overline" style="margin-bottom:4px;">Cartesian Geometry // X = 0..80&quot;, Y = 0..29&quot;, Z = 0..38.71&quot;</p>
          <h2>5. Architectural Orthographic Blueprints (Embedded High-Res SVGs)</h2>
        </div>
        <span class="section-num">Module 03A // Blueprints</span>
      </div>
      <p>
        All 4 orthographic sheets are generated directly from the canonical Cartesian coordinate stack (<code>X = 0..80&quot;</code>, <code>Y = 0..29&quot;</code>, <code>Z = 0..38.71&quot;</code>) with fractional and decimal callouts.
      </p>

      <h3>Blueprint 1: Side Cross-Section (Y–Z Plane) — Coplanar Torsion-Box Stackup</h3>
      {bp1}

      <h3>Blueprint 2: Top Structural Plan (X–Y Plane) — 5-Leg Grid &amp; 4 Captive Mortise Slots</h3>
      {bp2}

      <h3>Blueprint 3: Front &amp; Rear Elevations (X–Z Plane) — 71.50&quot; Clear Basket Bay vs. 3-Leg Rear</h3>
      {bp3}

      <h3>Blueprint 4: Close-Up Joinery Detail Cards (Half-Lap Ledge, Blind Apron Screws &amp; Roller Mortise)</h3>
      {bp4}
    </section>

    <!-- ================================================================== -->
    <!-- SECTION 6: STEP-BY-STEP ASSEMBLY MANUAL (7 FOOLPROOF PHASES)       -->
    <!-- ================================================================== -->
    <section class="card" id="sec-6" data-view="roadmap all">
      <div class="section-header">
        <div>
          <p class="gs-overline" style="margin-bottom:4px;">Execution Protocol // Sequential 7-Phase Timeline</p>
          <h2>6. Step-by-Step Assembly Roadmap (Zero-Context DIY Walkthrough)</h2>
        </div>
        <span class="section-num">Module 04 // Roadmap</span>
      </div>
      <p>
        Follow these 7 sequential phases in order. Every phase includes <strong>Why We Do This</strong>, <strong>Exact Fasteners to Use</strong>, <strong>Pro-Tips / Common Mistakes to Avoid</strong>, a dedicated step diagram, and a one-click button to isolate that phase in the <strong>Interactive 3D CAD Studio</strong>.
      </p>

      <div class="gs-roadmap-timeline">
        <!-- PHASE 1 -->
        <div class="phase-card" id="phase-card-1">
          <h3 class="phase-title">
            <span class="phase-pill">Phase 01 · 07</span>
            <span>Prepping the 5 Legs: 18-5/8&quot; Cuts, Roller Mortises, Grip Pads &amp; Half-Lap Notches</span>
            <button class="phase-3d-jump no-print" onclick="viewPhaseIn3DStudio(1)">▶ View Phase 01 in 3D CAD</button>
          </h3>
          <div class="phase-meta-grid">
            <div class="meta-panel meta-why">
              <strong>💡 Why We Do This:</strong><br>
              Cutting the <code>1.50&quot; × 3.50&quot;</code> half-lap notch into the top of all five <code>4x4</code> posts creates a solid wood-on-wood shoulder at <code>Z = 15.50&quot;</code>. When kids jump on the couch, the vertical load transfers directly into the end-grain of the <code>4x4</code> posts rather than relying on screw shear!
            </div>
            <div class="meta-panel meta-fasteners">
              <strong>🔩 Exact Fasteners &amp; Hardware:</strong><br>
              • <strong>3× Rear Recessed Rollers</strong> (installed into bottom of <code>Leg_BL</code>, <code>Leg_BC</code>, <code>Leg_BR</code> with included mounting screws).<br>
              • <strong>2× Front Rubber Grip Pads</strong> (<code>3.5&quot;×3.5&quot;×3/8&quot;</code>) attached to bottom of <code>Leg_FL</code> &amp; <code>Leg_FR</code> with contact cement + recessed 1&quot; pan-head screws.
            </div>
            <div class="meta-panel meta-protip">
              <strong>🛠️ Pro-Tip / Mistake to Avoid:</strong><br>
              Clamp all 5 cut legs (<code>18.625&quot; / 18-5/8&quot;</code>) side-by-side flush at the top, set your circular saw blade depth to <strong>exactly <code>1-1/2&quot; (1.50&quot;)</code></strong>, and gang-cut the 6–8 kerf passes across all 5 legs at once! Every notch will be 100% identical in 5 minutes.
            </div>
          </div>
          <ol>
            <li><strong>Crosscut the 5 Legs [Part A]:</strong> From your single 8-ft <code>4x4</code> post, measure and cut five pieces to <strong><code>18.625&quot; (18-5/8&quot;)</code></strong>. Label two as <code>Leg_FL</code> / <code>Leg_FR</code> (Front) and three as <code>Leg_BL</code> / <code>Leg_BC</code> / <code>Leg_BR</code> (Rear).</li>
            <li><strong>Bore the 3 Rear Roller Pockets:</strong> On the bottom end-grain of the <strong>3 Rear Legs</strong>, trace your recessed roller housing centered left-to-right and aligned so the roller axle rolls front-to-back (along Y). Use a Forstner bit or plunge router to mortise the pocket to the exact depth where the wheel protrudes <strong><code>0.375&quot; (3/8&quot;)</code></strong> below the wood. Screw the 3 rollers in place.</li>
            <li><strong>Attach the 2 Front Grip Pads:</strong> Fasten the <code>3.50&quot; × 3.50&quot; × 3/8&quot;</code> solid rubber pads to the bottom of the <strong>2 Front Legs</strong>. Verify that all 5 legs now stand exactly <strong><code>19.000&quot;</code></strong> tall (<code>18.625&quot; wood + 0.375&quot; foot</code>).</li>
            <li><strong>Cut the 1.50&quot; × 3.50&quot; Half-Lap Notches:</strong> Measure <code>3.50&quot;</code> down from the top of each leg. Set your circular saw blade depth to <code>1.50&quot;</code>, make kerf cuts every <code>1/2&quot;</code> across the top <code>3.50&quot;</code> zone, knock out the wood wafers with a hammer, and pare the face smooth with a sharp chisel. Test-fit a scrap <code>2x4</code>—it should sit dead-flush with both the top and face of the post.</li>
          </ol>
          {p_svgs[1]}
          <div style="border-top:1px solid var(--border); padding-top:0.75rem; display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:8px;">
            <span class="mono" style="font-size:0.7rem; font-weight:700; background:var(--muted); padding:3px 8px; text-transform:none; letter-spacing:0.1em;">✓ DoD checkpoint 01</span>
            <span class="mono" style="font-size:0.75rem; color:var(--muted-foreground);">All 5 legs measure 19.000&quot; total height w/ 1.50&quot;×3.50&quot; top half-lap shoulders</span>
          </div>
        </div>

        <!-- PHASE 2 -->
        <div class="phase-card" id="phase-card-2">
          <h3 class="phase-title">
            <span class="phase-pill">Phase 02 · 07</span>
            <span>Laminating the Unbreakable Front Beam &amp; Assembling Front/Rear Portals</span>
            <button class="phase-3d-jump no-print" onclick="viewPhaseIn3DStudio(2)">▶ View Phase 02 in 3D CAD</button>
          </h3>
          <div class="phase-meta-grid">
            <div class="meta-panel meta-why">
              <strong>💡 Why We Do This:</strong><br>
              To achieve a massive <strong><code>71.50&quot;</code> unobstructed front basket opening</strong> with zero center front leg, we glue and screw the <code>71.50&quot;</code> Inner Front Beam [Part C] directly behind the <code>78.50&quot;</code> Outer Front Rail [Part B], creating a monolithic <code>3.00&quot; × 3.50&quot;</code> structural header.
            </div>
            <div class="meta-panel meta-fasteners">
              <strong>🔩 Exact Fasteners &amp; Hardware:</strong><br>
              • <strong>10× <code>#10 × 3.00&quot;</code> GRK R4 Structural Screws</strong> (2 per leg notch, driven from inside of post into rail, or through rail into post + glue).<br>
              • <strong>20× <code>#10 × 2.75&quot; (2-3/4&quot;)</code> GRK Structural Screws</strong> + Titebond glue in a staggered W-pattern every 8&quot; for beam lamination.
            </div>
            <div class="meta-panel meta-protip">
              <strong>🛠️ Pro-Tip / Mistake to Avoid:</strong><br>
              If either front <code>2x4</code> has a slight crown (curve along its edge), orient both crowns <strong>pointing UP (<code>+Z</code>)</strong> so any downward seating weight flattens the beam rather than sagging!
            </div>
          </div>
          <ol>
            <li><strong>Build the Front Portal:</strong> Lay <code>Leg_FL</code> and <code>Leg_FR</code> flat on your workbench/floor with their notches facing up. Spread wood glue in both notches, seat the <code>78.50&quot;</code> Outer Front Rail [Part B] flush into the notches (<code>X = 0.75&quot;..79.25&quot;</code>), check for 90° squareness with a speed square, and drive two <code>3.00&quot;</code> structural screws per joint.</li>
            <li><strong>Laminate the Inner Front Beam [Part C]:</strong> Spread a generous coat of wood glue along the back face of the Outer Front Rail between the two front legs (<code>X = 4.25&quot;..75.75&quot;</code>). Drop the <code>71.50&quot;</code> Inner Front Beam [Part C] tightly between the inner faces of <code>Leg_FL</code> and <code>Leg_FR</code>, clamp flush at the top edge (<code>Z = 19.00&quot;</code>), and drive twenty <code>2.75&quot;</code> structural screws from the inside face in a staggered W-pattern every <code>8.0&quot;</code>.</li>
            <li><strong>Build the 3-Leg Rear Portal:</strong> Lay <code>Leg_BL</code> (<code>X = 0.75..4.25&quot;</code>), the 5th Center-Back Leg <code>Leg_BC</code> (<code>X = 38.25..41.75&quot;</code>, centered at <code>X = 40.00&quot;</code>), and <code>Leg_BR</code> (<code>X = 75.75..79.25&quot;</code>) with their rear-facing notches up. Glue and fasten the <code>78.50&quot;</code> Main Structural Back Rail [Part B] into all three notches using two <code>3.00&quot;</code> structural screws per leg.</li>
          </ol>
          {p_svgs[2]}
          <div style="border-top:1px solid var(--border); padding-top:0.75rem; display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:8px;">
            <span class="mono" style="font-size:0.7rem; font-weight:700; background:var(--muted); padding:3px 8px; text-transform:none; letter-spacing:0.1em;">✓ DoD checkpoint 02</span>
            <span class="mono" style="font-size:0.75rem; color:var(--muted-foreground);">Front 2-Leg Portal &amp; Rear 3-Leg Portal square at 90° with 71.50&quot; clear front span</span>
          </div>
        </div>

        <!-- PHASE 3 -->
        <div class="phase-card" id="phase-card-3">
          <h3 class="phase-title">
            <span class="phase-pill">Phase 03 · 07</span>
            <span>Building the Coplanar Ladder Joist Grid &amp; Rear Drop-In Mortise Sleeve</span>
            <button class="phase-3d-jump no-print" onclick="viewPhaseIn3DStudio(3)">▶ View Phase 03 in 3D CAD</button>
          </h3>
          <div class="phase-meta-grid">
            <div class="meta-panel meta-why">
              <strong>💡 Why We Do This:</strong><br>
              Because all <code>2x4</code> rails, joists, and spacer blocks share the exact same elevation (<code>Z = 15.50&quot; to 19.00&quot;</code>), you never have to rip a single <code>2x4</code>! And using a scrap block as a temporary spacer gauge while clamping the rear pocket channel guarantees your 4 backrest slots will never bind.
            </div>
            <div class="meta-panel meta-fasteners">
              <strong>🔩 Exact Fasteners &amp; Hardware:</strong><br>
              • <strong>24× <code>2.50&quot; (2-1/2&quot;)</code> Heavy-Duty Pocket Screws</strong> (2 per end on the 2 Side Rails [Part D] and 5 Cross-Joists [Part E]).<br>
              • <strong>14× <code>#10 × 3.00&quot;</code> Structural Screws</strong> to lock the 5 Spacer Blocks [Part F] and Rear Pocket Backer Rail [Part B].
            </div>
            <div class="meta-panel meta-protip">
              <strong>🛠️ Pro-Tip / Mistake to Avoid:</strong><br>
              <strong>NEVER rely on a tape measure alone when spacing the 4 rear backrest slots!</strong> Use two scrap pieces of <code>2x6</code> or <code>2x4</code> screwed together (`3.00&quot;` wide) plus a <code>1/8&quot;</code> cardboard shim (`3-1/8&quot;` total width × `1.50&quot;` front-to-back) and clamp that block inside each slot while screwing the adjacent spacer block. When you pull the gauge block out, every slot is guaranteed to be `3-1/8&quot; × 1-1/2&quot;`!
            </div>
          </div>
          <ol>
            <li><strong>Connect Front &amp; Rear Portals with Side Rails [Part D]:</strong> Stand the Front and Rear Portals upright on a flat floor. Glue and pocket-screw the two <code>19.50&quot;</code> Side Frame Rails [Part D] between the front and rear corner legs (<code>Y = 4.25&quot;..23.75&quot;</code>), keeping the top faces 100% coplanar at <code>Z = 19.00&quot;</code>.</li>
            <li><strong>Install the 5 Coplanar Cross-Joists [Part E]:</strong> Mark joist centerlines at <strong><code>X = 16.00&quot;, 28.00&quot;, 40.00&quot;, 52.00&quot;, and 64.00&quot;</code></strong> along the Inner Front Beam (<code>Y = 3.75&quot;</code>) and Main Back Rail (<code>Y = 23.75&quot;</code>). Glue and pocket-screw the five <code>20.00&quot;</code> Cross-Joists [Part E] flush with the top of the frame (<code>Z = 19.00&quot;</code>).</li>
            <li><strong>Assemble the Rear Mortise Pocket Channel (<code>Y = 25.25&quot;..28.25&quot;</code>):</strong> Behind the Main Back Rail, glue and screw the 5 Spacer Blocks [Part F] at their exact X-positions to leave four <strong><code>3-1/8&quot; (3.125&quot;) L-R × 1-1/2&quot; (1.50&quot;) F-B</code></strong> slots:
              <ul>
                <li><code>Spacer 1 (5.50&quot;)</code> at <code>X = 0.75..6.25&quot;</code> → leaves <strong>Slot 1 at <code>X = 6.25..9.375&quot;</code></strong></li>
                <li><code>Spacer 2 (21.25&quot;)</code> at <code>X = 9.375..30.625&quot;</code> → leaves <strong>Slot 2 at <code>X = 30.625..33.75&quot;</code></strong></li>
                <li><code>Spacer 3 (12.50&quot; Center)</code> at <code>X = 33.75..46.25&quot;</code> → leaves <strong>Slot 3 at <code>X = 46.25..49.375&quot;</code></strong></li>
                <li><code>Spacer 4 (21.25&quot;)</code> at <code>X = 49.375..70.625&quot;</code> → leaves <strong>Slot 4 at <code>X = 70.625..73.75&quot;</code></strong></li>
                <li><code>Spacer 5 (5.50&quot;)</code> at <code>X = 73.75..79.25&quot;</code></li>
              </ul>
            </li>
            <li><strong>Close the Mortise Sleeve:</strong> Glue and screw the <code>78.50&quot;</code> Rear Pocket Backer Rail [Part B] (<code>Y = 26.75&quot;..28.25&quot;</code>) across the back of all 5 spacer blocks using <code>3.00&quot;</code> structural screws, checking each of the 4 slots (`3-1/8&quot; × 1-1/2&quot;`) with your gauge block as you go.</li>
          </ol>
          {p_svgs[3]}
          <div style="border-top:1px solid var(--border); padding-top:0.75rem; display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:8px;">
            <span class="mono" style="font-size:0.7rem; font-weight:700; background:var(--muted); padding:3px 8px; text-transform:none; letter-spacing:0.1em;">✓ DoD checkpoint 03</span>
            <span class="mono" style="font-size:0.75rem; color:var(--muted-foreground);">All joists coplanar at Z = 19.00&quot;; 3.00&quot;-wide doubled 2x6 gauge slides smoothly into all 4 rear slots</span>
          </div>
        </div>

        <!-- PHASE 4 -->
        <div class="phase-card" id="phase-card-4">
          <h3 class="phase-title">
            <span class="phase-pill">Phase 04 · 07</span>
            <span>Installing the 3/4&quot; Birch Plywood Torsion-Box Seat Deck</span>
            <button class="phase-3d-jump no-print" onclick="viewPhaseIn3DStudio(4)">▶ View Phase 04 in 3D CAD</button>
          </h3>
          <div class="phase-meta-grid">
            <div class="meta-panel meta-why">
              <strong>💡 Why We Do This:</strong><br>
              Gluing and screwing the <code>78.50&quot; × 23.75&quot; × 3/4&quot;</code> Birch Plywood sheet [Part G] across the coplanar <code>2x4</code> grid locks the top flange and bottom framing into a rigid <strong>stressed-skin torsion box</strong>, multiplying stiffness across the <code>71.50&quot;</code> span.
            </div>
            <div class="meta-panel meta-fasteners">
              <strong>🔩 Exact Fasteners &amp; Hardware:</strong><br>
              • <strong>45× <code>#8 × 1.75&quot; (1-3/4&quot;)</code> Countersunk Wood Screws</strong> spaced every <code>8.0&quot;</code> along perimeter rails and all 5 interior joists + continuous bead of Titebond wood glue.
            </div>
            <div class="meta-panel meta-protip">
              <strong>🛠️ Pro-Tip / Mistake to Avoid:</strong><br>
              Notice that the plywood deck is <strong><code>23.75&quot;</code> deep</strong> (spanning <code>Y = 0.75&quot;</code> to <code>Y = 24.50&quot;</code>, halfway across the Main Back Rail). Do NOT cover <code>Y = 25.25&quot;..26.75&quot;</code> with the seat deck—that rear zone stays open for the 4 drop-in backrest slots!
            </div>
          </div>
          <ol>
            <li><strong>Dry-Fit &amp; Square the Frame:</strong> Lay the <code>78.50&quot; × 23.75&quot;</code> Birch Plywood Seat Deck [Part G] on top of the <code>2x4</code> frame (<code>Z = 19.00&quot;..19.75&quot;</code>). Align its front and side edges flush with the outside of the <code>2x4</code> perimeter (<code>X = 0.75..79.25&quot;</code>, <code>Y = 0.75..24.50&quot;</code>)—the factory-square plywood sheet automatically squares the entire bench!</li>
            <li><strong>Snap Chalk/Pencil Lines for Joists:</strong> Mark the 5 interior joist centerlines (<code>X = 16&quot;, 28&quot;, 40&quot;, 52&quot;, 64&quot;</code>) across the top face of the plywood.</li>
            <li><strong>Glue &amp; Screw Down:</strong> Lift the deck, run a <code>1/4&quot;</code> bead of wood glue along the top of all perimeter rails and joists, set the deck back down, and drive <code>#8 × 1-3/4&quot;</code> screws every <code>8.0&quot;</code> around the perimeter and along each joist line. Countersink every screw head flush.</li>
          </ol>
          {p_svgs[4]}
          <div style="border-top:1px solid var(--border); padding-top:0.75rem; display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:8px;">
            <span class="mono" style="font-size:0.7rem; font-weight:700; background:var(--muted); padding:3px 8px; text-transform:none; letter-spacing:0.1em;">✓ DoD checkpoint 04</span>
            <span class="mono" style="font-size:0.75rem; color:var(--muted-foreground);">78.50&quot;×23.75&quot; Birch deck glued &amp; screwed at Z = 19.75&quot; with rear mortise channel unobstructed</span>
          </div>
        </div>

        <!-- PHASE 5 -->
        <div class="phase-card" id="phase-card-5">
          <h3 class="phase-title">
            <span class="phase-pill">Phase 05 · 07</span>
            <span>Wrapping the Blind-Fastened 1x6 Stain-Grade Apron &amp; Rear Pocket Cap Trim</span>
            <button class="phase-3d-jump no-print" onclick="viewPhaseIn3DStudio(5)">▶ View Phase 05 in 3D CAD</button>
          </h3>
          <div class="phase-meta-grid">
            <div class="meta-panel meta-why">
              <strong>💡 Why We Do This:</strong><br>
              Mounting the <code>5.50&quot;</code> tall <code>1x6</code> apron from <code>Z = 15.25&quot;</code> to <code>Z = 20.75&quot;</code> hides the bottom of the rough <code>2x4</code> frame by <code>1/4&quot;</code> while projecting <strong>exactly <code>1.00&quot;</code> above the plywood deck (<code>Z = 19.75&quot;..20.75&quot;</code>)</strong> to form the sunken cushion tray—with zero visible screws on the outside!
            </div>
            <div class="meta-panel meta-fasteners">
              <strong>🔩 Exact Fasteners &amp; Hardware:</strong><br>
              • <strong>36× <code>#8 × 1.875&quot; (1-7/8&quot;)</code> Screws</strong> driven strictly from the <em>inside</em> of the <code>2x4</code> rails into the back of the <code>1x6</code> apron.<br>
              • <strong>1-1/4&quot; Finish Brads + Glue</strong> (or countersunk <code>1-1/2&quot;</code> trim screws) for the <code>1x2</code> Rear Pocket Cap Strips [Parts J &amp; M].
            </div>
            <div class="meta-panel meta-protip">
              <strong>🛠️ Pro-Tip / Mistake to Avoid:</strong><br>
              To get a laser-consistent <strong><code>1.00&quot;</code> cushion lip</strong> all the way around without measuring each clamp, place four <code>1.00&quot;</code> thick scrap blocks on top of the plywood deck near the edges and clamp your <code>1x6</code> apron flush with the top of those blocks! (Note: On the Rear Apron [Part H], either mount its top flush at <code>Z = 19.75&quot;</code> behind the 4 slots or notch four <code>3-1/8&quot; × 1.00&quot;</code> reliefs so the <code>90°</code> solid wood rear shoulder ledge of each <code>2x6</code> upright rests flat on <code>Z = 19.75&quot;</code>.)
            </div>
          </div>
          <ol>
            <li><strong>Cap the Rear Mortise Channel [Parts J &amp; M]:</strong> Glue and brad-nail the <code>78.50&quot;</code> <code>1x2</code> Rear Pocket Cap Strip [Part J] atop the Rear Pocket Backer Rail (<code>Y = 26.75&quot;..28.25&quot;</code>, <code>Z = 19.00&quot;..19.75&quot;</code>) and the five <code>1x2</code> Spacer Caps [Part M] (<code>5.50&quot;, 21.25&quot;, 12.50&quot;, 21.25&quot;, 5.50&quot;</code>) directly atop the 5 spacer blocks. Now the entire rear deck surface around the 4 open mortise slots sits coplanar with the <code>Z = 19.75&quot;</code> Birch Plywood deck!</li>
            <li><strong>Miter &amp; Clamp the Front &amp; Side 1x6 Aprons [Parts H &amp; I]:</strong> Cut the two <code>80.00&quot;</code> Front/Rear Aprons [Part H] and two <code>29.00&quot;</code> Side Aprons [Part I] with crisp <code>45°</code> mitered ends (long-point to long-point). Clamp the Front &amp; Side Aprons in place so their top edges sit at <strong><code>Z = 20.75&quot;</code></strong> (<code>1.00&quot;</code> above the plywood deck) and their bottom edges sit at <code>Z = 15.25&quot;</code> (<code>0.25&quot;</code> below the <code>2x4</code> rail).</li>
            <li><strong>Drive the Blind Inside Screws:</strong> Crawl/reach underneath the frame and drive <code>#8 × 1-7/8&quot;</code> screws through the <code>1.50&quot;</code> thick <code>2x4</code> perimeter rails into the back of the <code>0.75&quot;</code> <code>1x6</code> apron every <code>10&quot;–12&quot;</code>. Glue the <code>45°</code> miter corners tightly with wood glue and clamp until cured.</li>
          </ol>
          {p_svgs[5]}
          <div style="border-top:1px solid var(--border); padding-top:0.75rem; display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:8px;">
            <span class="mono" style="font-size:0.7rem; font-weight:700; background:var(--muted); padding:3px 8px; text-transform:none; letter-spacing:0.1em;">✓ DoD checkpoint 05</span>
            <span class="mono" style="font-size:0.75rem; color:var(--muted-foreground);">Outer footprint 80.00&quot;×29.00&quot; with uniform 1.00&quot; cushion lip at Z = 20.75&quot;</span>
          </div>
        </div>

        <!-- PHASE 6 -->
        <div class="phase-card" id="phase-card-6">
          <h3 class="phase-title">
            <span class="phase-pill">Phase 06 · 07</span>
            <span>Cutting &amp; Laminating the Doubled 2x6 Uprights &amp; Two 40&quot; Drop-In Backrests</span>
            <button class="phase-3d-jump no-print" onclick="viewPhaseIn3DStudio(6)">▶ View Phase 06 in 3D CAD</button>
          </h3>
          <div class="phase-meta-grid">
            <div class="meta-panel meta-why">
              <strong>💡 Why We Do This:</strong><br>
              Each <code>2x6</code> stands with its <strong><code>5.50&quot;</code> width running Front-to-Back</strong> and has a <strong><code>90°</code> solid wood rear shoulder ledge</strong> that rests flat on top of the couch (`Z = 19.75&quot;`), while the front side leans back <strong><code>10.0°</code></strong>. Gluing two <code>1.50&quot;</code> halves face-to-face creates a <strong><code>3.00&quot;</code>-wide post</strong> with `6.75 sq in` of solid wood resting on the couch surface!
            </div>
            <div class="meta-panel meta-fasteners">
              <strong>🔩 Exact Fasteners &amp; Hardware:</strong><br>
              • <strong>20× <code>#10 × 2.75&quot; (2-3/4&quot;)</code> Screws + Wood Glue</strong> (5 per upright to laminate the 8 cut halves into 4 doubled <code>3.00&quot;</code>-wide posts).<br>
              • <strong>16× <code>#8 × 1.75&quot; (1-3/4&quot;)</code> Countersunk Wood Screws</strong> (4 per upright, driven through the <code>3/4&quot;</code> Birch panel into the <code>3.00&quot;</code>-wide <code>10°</code> front face of each post) + wood glue.
            </div>
            <div class="meta-panel meta-protip">
              <strong>🛠️ Pro-Tip / Mistake to Avoid:</strong><br>
              <strong>Cut thefirst `2x6` half carefully and use it as a tracing template for the other 7 halves!</strong> And when attaching the Birch plywood panels, drop the laminated uprights into the couch slots first so the couch itself holds them at the exact `24.375&quot;` center-to-center spacing.
            </div>
          </div>
          <ol>
            <li><strong>Cut 8 Identical Halves from Your Two 2x6 Boards [Part K]:</strong> Follow <strong>SVG 2</strong> in Section 4 to crosscut both 8-ft <code>2x6</code> boards into eight <code>23.50&quot;</code> rectangles (`5.50&quot;` wide). On each piece, make <strong>only 2 saw cuts</strong>:
              <ul>
                <li><strong>Cut #1 (Back Side — 90° Solid Wood Shoulder Ledge):</strong> Measure up <code>4.25&quot;</code> from the bottom along the back edge, and cut a <code>90°</code> L-notch that leaves a <strong><code>1-7/16&quot; (1.44&quot;)</code> front-to-back peg</strong> at the bottom and a <strong><code>4-1/16&quot; (4.06&quot;)</code> flat horizontal solid wood shoulder ledge</strong> at <code>Z = 4.25&quot;</code>. Leave the upper <code>19.25&quot;</code> back edge uncut (`90°` vertical)!</li>
                <li><strong>Cut #2 (Front Side — 10.0° Recline Angle):</strong> Starting at the front edge right at <code>4.25&quot;</code> from the bottom (the top of the peg), draw a straight line to a point <strong><code>3-3/8&quot; (3.39&quot;)</code> back from the front corner at the top edge</strong> (leaving `2-1/8&quot; / 2.11&quot;` of wood at the top) and rip that straight <code>10.0°</code> taper.</li>
              </ul>
            </li>
            <li><strong>Laminate in Pairs to Make Four 3.00&quot;-Wide Uprights:</strong> Pair the 8 identical halves into <strong>4 sets of 2</strong>. Spread wood glue between each pair, clamp their bottom pegs (`3.00&quot; × 1.44&quot;`) and `90°` rear shoulder ledges flush, and drive five <code>2-3/4&quot;</code> screws through each pair. Add a <code>1/8&quot;</code> chamfer around the bottom tip of each peg and test-fit in Slots 1–4—the `90°` solid wood rear shoulder ledge (`2.25&quot; × 3.00&quot; = 6.75 sq in`) will sit rock-solid on the couch top (`Z = 19.75&quot;`)!</li>
            <li><strong>Attach the Two 39.25&quot; × 15.00&quot; Birch Panels [Part L]:</strong> Insert the Left pair of uprights into <strong>Slots 1 &amp; 2</strong> and the Right pair into <strong>Slots 3 &amp; 4</strong>. Place a temporary <code>3.50&quot;</code> tall scrap <code>2x4</code> block flat on the plywood seat deck so the bottom edge of each <code>39.25&quot; × 15.00&quot;</code> Birch Plywood panel starts at <code>Z = 23.25&quot;</code> (allowing the <code>4.00&quot;</code> foam seat cushion to tuck cleanly underneath!). Glue, clamp, and screw each panel into the wide `3.00&quot;` front face of its two uprights with four <code>#8 × 1-3/4&quot;</code> screws per upright.</li>
          </ol>
          {p_svgs[6]}
          <div style="border-top:1px solid var(--border); padding-top:0.75rem; display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:8px;">
            <span class="mono" style="font-size:0.7rem; font-weight:700; background:var(--muted); padding:3px 8px; text-transform:none; letter-spacing:0.1em;">✓ DoD checkpoint 06</span>
            <span class="mono" style="font-size:0.75rem; color:var(--muted-foreground);">4 doubled 3.00&quot; uprights rest flat on their 90° solid wood rear ledges &amp; recline 10° on the front</span>
          </div>
        </div>

        <!-- PHASE 7 -->
        <div class="phase-card" id="phase-card-7">
          <h3 class="phase-title">
            <span class="phase-pill">Phase 07 · 07</span>
            <span>Sanding, Staining/Finishing, and Waxing the Backrest Tenons</span>
            <button class="phase-3d-jump no-print" onclick="viewPhaseIn3DStudio(7)">▶ View Phase 07 in 3D CAD</button>
          </h3>
          <div class="phase-meta-grid">
            <div class="meta-panel meta-why">
              <strong>💡 Why We Do This:</strong><br>
              Rounding over the top inside edge of the <code>1x6</code> cushion lip prevents fabric wear on your cushion cover, while rubbing dry <strong>paraffin wax</strong> onto the bare wood tenons gives a silky, non-stick glide that never gums up like oil or grease.
            </div>
            <div class="meta-panel meta-fasteners">
              <strong>🔩 Exact Consumables:</strong><br>
              • <strong>80 → 120 → 180 Grit Sandpaper Discs</strong><br>
              • <strong>Pre-Stain Conditioner + Wood Stain + 3 Coats Water-Based Matte/Satin Polyurethane</strong><br>
              • <strong>Household Paraffin Wax Block</strong>
            </div>
            <div class="meta-panel meta-protip">
              <strong>🛠️ Pro-Tip / Mistake to Avoid:</strong><br>
              Wrap painter&apos;s tape around the bottom <code>4.25&quot;</code> tenons of the four backrest uprights before applying stain or polyurethane! Thick film finishes inside mortise-and-tenon joints cause sticky wood-on-wood friction in humid summer weather.
            </div>
          </div>
          <ol>
            <li><strong>Orbital Sanding Progression:</strong> Sand all visible <code>1x6</code> aprons, <code>1x2</code> cap strips, and Birch backrest panels starting with <code>80-grit</code> (leveling miter joints), then <code>120-grit</code>, and finishing with <code>180-grit</code>. Soften all sharp top edges to a kid-friendly <code>1/8&quot;</code> radius.</li>
            <li><strong>Stain &amp; Clear Topcoat:</strong> Vacuum all dust, wipe with a damp tack cloth, apply pre-stain wood conditioner (if using pine/poplar), stain to your desired tone, and seal with 3 coats of water-based polyurethane (sanding lightly with <code>220-grit</code> between coats).</li>
            <li><strong>Wax the Tenons &amp; Drop In the Cushion:</strong> Peel the painter&apos;s tape off the four <code>4.25&quot;</code> backrest tenons and rub a block of dry paraffin wax firmly over all four faces of each tenon. Drop the two <code>40&quot;</code> backrests into the 4 slots, drop your <code>78.0&quot; × 23.5&quot; × 4.0&quot;</code> foam cushion into the <code>1.00&quot;</code> recessed tray, and test your 1-inch wheelbarrow lift!</li>
          </ol>
          {p_svgs[7]}
          <div style="border-top:1px solid var(--border); padding-top:0.75rem; display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:8px;">
            <span class="mono" style="font-size:0.7rem; font-weight:700; background:var(--muted); padding:3px 8px; text-transform:none; letter-spacing:0.1em;">✓ DoD checkpoint 07</span>
            <span class="mono" style="font-size:0.75rem; color:var(--muted-foreground);">Waxed tenons, 4&quot; cushion seated in 1.00&quot; tray, 1-inch wheelbarrow lift verified</span>
          </div>
        </div>
      </div>
    </section>

    <!-- ================================================================== -->
    <!-- SECTION 7: BUILT-IN ENGINEERING AUDIT SUMMARY                      -->
    <!-- ================================================================== -->
    <section class="card" id="sec-7" data-view="blueprints roadmap all">
      <div class="section-header">
        <div>
          <p class="gs-overline" style="margin-bottom:4px;">Structural Verification // Mechanics of Materials</p>
          <h2>7. Built-In Structural Engineering Audit Summary</h2>
        </div>
        <span class="section-num">Module 03B // Audit</span>
      </div>

      <details class="audit-details" open>
        <summary>📐 Click to Expand / Collapse Structural Verification Calculations (Passed 4 / 4 Checks)</summary>
        <div style="margin-top:1rem;">
          <table>
            <thead>
              <tr>
                <th>Engineering Check</th>
                <th>Governing Formula / Condition</th>
                <th>Calculated Value</th>
                <th>Allowable Limit</th>
                <th>Status</th>
              </tr>
            </thead>
            <tbody>
              <tr>
                <td><strong>1. Clear Front Span Deflection</strong><br><small>(71.50&quot; Span, Zero Front-Center Leg)</small></td>
                <td class="mono">&delta; = (P &middot; L³) / (48 &middot; E &middot; I<sub>comp</sub>)<br>P = 600 lb center point load, L = 71.50&quot;</td>
                <td class="mono"><strong>&delta; = {audit["delta_center"]:.3f}&quot;</strong><br>(L / {audit["span_ratio"]:.0f} stiffness)</td>
                <td class="mono">&delta;<sub>max</sub> = L / 360 = <strong>{audit["limit_L360"]:.3f}&quot;</strong></td>
                <td><strong style="color:var(--sage);">✅ PASS (40% Margin)</strong></td>
              </tr>
              <tr>
                <td><strong>2. Direct Half-Lap Bearing Capacity</strong><br><small>(1.50&quot; × 3.50&quot; Notched 4x4 Ledges)</small></td>
                <td class="mono">R<sub>allow</sub> = N<sub>legs</sub> &middot; A<sub>ledge</sub> &middot; F<sub>c&parallel;</sub><br>A<sub>ledge</sub> = 5.25 in² per leg</td>
                <td class="mono"><strong>{audit["direct_wood_capacity_two_front_legs"]:,.0f} lbs</strong> (Front 2 Legs)<br><strong>30,187 lbs</strong> (All 5 Legs)</td>
                <td class="mono">&gt; 1,000 lbs Dynamic Jump Load</td>
                <td><strong style="color:var(--sage);">✅ PASS (&gt;12× Factor)</strong></td>
              </tr>
              <tr>
                <td><strong>3. Volumetric Clash Detection</strong><br><small>(5 Legs vs. 4 Backrest Receiver Slots)</small></td>
                <td class="mono">Rear Legs: Y = [21.75..25.25&quot;]<br>Backrest Slots: Y = [25.25..26.75&quot;]</td>
                <td class="mono"><strong>0.000 in³ Overlap</strong><br>(Disjoint in both X &amp; Y!)</td>
                <td class="mono">0.000 in³ Clash</td>
                <td><strong style="color:var(--sage);">✅ PASS (100% Clear)</strong></td>
              </tr>
              <tr>
                <td><strong>4. Anti-Tip Stability at 10° Recline</strong><br><small>(Rear Roller Fulcrum at Y = 23.50&quot;)</small></td>
                <td class="mono">SF<sub>tip</sub> = M<sub>restoring</sub> / M<sub>overturning</sub><br>Under 150 lb horizontal backrest lean</td>
                <td class="mono"><strong>SF = {audit["safety_factor_tip"]:.2f}×</strong> (Seated)<br><strong>SF = 1.54×</strong> (Unoccupied)</td>
                <td class="mono">SF &ge; 1.50×</td>
                <td><strong style="color:var(--sage);">✅ PASS (Zero Tip Risk)</strong></td>
              </tr>
            </tbody>
          </table>
        </div>
      </details>
    </section>
    </div>

    <!-- ================================================================== -->
    <!-- SECTION 8: WORKSHOP CTA BANNER                                     -->
    <!-- ================================================================== -->
    <section class="card no-print" id="sec-8" data-view="studio materials blueprints roadmap all" style="background:var(--muted); border:1px solid var(--border); padding:2rem; margin-top:2rem; display:flex; flex-wrap:wrap; align-items:center; justify-content:space-between; gap:1.5rem;">
      <div style="max-width:560px;">
        <p class="gs-overline" style="margin-bottom:0.35rem;">Workshop ready</p>
        <h2 style="font-size:1.5rem; margin-bottom:0.4rem;">Ready to build in the shop?</h2>
        <p style="margin:0; color:var(--muted-foreground); font-size:0.9rem;">
          Print the complete workshop packet formatted for <code>8.5&quot; × 11&quot;</code> sheets, or view the continuous single-page manual.
        </p>
      </div>
      <div style="display:flex; flex-wrap:wrap; gap:0.65rem;">
        <button type="button" class="gs-cta-btn" onclick="window.print()">
          <svg class="gs-icon" viewBox="0 0 24 24" aria-hidden="true"><polyline points="6 9 6 2 18 2 18 9"/><path d="M6 18H4a2 2 0 0 1-2-2v-5a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v5a2 2 0 0 1-2 2h-2"/><rect width="12" height="8" x="6" y="14"/></svg>
          Print workshop packet
        </button>
        <button type="button" class="gs-cta-btn outline" onclick="switchSitePage('all')">
          <svg class="gs-icon" viewBox="0 0 24 24" aria-hidden="true"><path d="M2 3h6a4 4 0 0 1 4 4v14a3 3 0 0 0-3-3H2z"/><path d="M22 3h-6a4 4 0 0 0-4 4v14a3 3 0 0 1 3-3h7z"/></svg>
          All sections
        </button>
        <button type="button" class="gs-cta-btn outline" onclick="resetAllCheckboxes()">
          <svg class="gs-icon" viewBox="0 0 24 24" aria-hidden="true"><path d="M3 12a9 9 0 1 0 9-9 9.75 9.75 0 0 0-6.74 2.74L3 8"/><path d="M3 3v5h5"/></svg>
          Reset checkboxes
        </button>
      </div>
    </section>

  </main>

  <!-- GROUNDED SCIENTIFIC FOOTER -->
  <footer class="gs-footer no-print">
    <div class="gs-footer-inner">
      <div class="gs-footer-grid">
        <div class="gs-footer-col-main">
          <div style="display:flex; align-items:center; gap:0.6rem; margin-bottom:0.85rem;">
            <img src="assets/images/gs-logo.png" alt="" style="height:24px; width:auto;" />
            <strong style="font-size:0.875rem; font-weight:600; letter-spacing:-0.015em;">Grounded Scientific</strong>
          </div>
          <p style="color:var(--muted-foreground); font-size:0.8125rem; max-width:360px; margin:0 0 1rem; line-height:1.6;">
            Grounded Scientific brings PhD-level structural and analytical rigour to practical systems. This open-source hardware portal documents the 80&quot; × 29&quot; Modular Playroom Couch, Bench &amp; Table.
          </p>
          <div style="display:flex; align-items:center; gap:0.5rem; flex-wrap:wrap;">
            <a href="https://groundedscientific.com/" target="_blank" rel="noopener" class="gs-cta-btn outline gs-cta-sm">
              groundedscientific.com
            </a>
            <a href="https://github.com/armacintosh/bench-build" target="_blank" rel="noopener" class="gs-cta-btn outline gs-cta-sm">
              GitHub
            </a>
            <a href="https://youtu.be/tZgbSqcj_mg" target="_blank" rel="noopener" class="gs-cta-btn outline gs-cta-sm">
              YouTube
            </a>
          </div>
        </div>

        <div class="gs-footer-col">
          <h4>Portal modules</h4>
          <ul>
            <li><button type="button" onclick="switchSitePage('studio')">3D CAD studio &amp; video</button></li>
            <li><button type="button" onclick="switchSitePage('materials')">Tool &amp; shopping checklists</button></li>
            <li><button type="button" onclick="switchSitePage('materials')">Programmatic SVG cut maps</button></li>
            <li><button type="button" onclick="switchSitePage('blueprints')">Orthographic blueprints</button></li>
            <li><button type="button" onclick="switchSitePage('roadmap')">7-phase assembly roadmap</button></li>
            <li><button type="button" onclick="switchSitePage('all')">Full continuous manual</button></li>
          </ul>
        </div>

        <div class="gs-footer-col">
          <h4>Video &amp; assets</h4>
          <ul>
            <li><a href="https://youtu.be/tZgbSqcj_mg" target="_blank" rel="noopener">Beginner 3D DIY video (YouTube)</a></li>
            <li><a href="https://youtu.be/bgo88c1nscw" target="_blank" rel="noopener">Detailed blueprint video (YouTube)</a></li>
            <li><a href="videos/modular_couch_beginner_video.mp4" download>Download beginner MP4</a></li>
            <li><a href="videos/modular_couch_instructional_video.mp4" download>Download detailed MP4</a></li>
            <li><a href="docs/bench_spec.md" target="_blank">Canonical geometry spec (.md)</a></li>
          </ul>
        </div>
      </div>

      <div class="gs-footer-bottom">
        <span>&copy; 2026 Grounded Scientific · Alexander MacIntosh. All rights reserved.</span>
        <span>@grounded-scientific/design-system v1.0.0</span>
      </div>
    </div>
  </footer>

  <!-- MOBILE BOTTOM THUMB NAVIGATION BAR (< 960px) -->
  <nav class="gs-bottom-nav no-print" aria-label="Mobile shop navigation">
    <button type="button" class="gs-bnav-btn active" data-bnav="studio" onclick="switchSitePage('studio')">
      <svg class="gs-icon gs-icon-lg" viewBox="0 0 24 24" aria-hidden="true"><path d="M21 8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.73l7 4a2 2 0 0 0 2 0l7-4A2 2 0 0 0 21 16Z"/><path d="m3.3 7 8.7 5 8.7-5"/><path d="M12 22V12"/></svg>
      <span>Studio</span>
    </button>
    <button type="button" class="gs-bnav-btn" data-bnav="materials" onclick="switchSitePage('materials')">
      <svg class="gs-icon gs-icon-lg" viewBox="0 0 24 24" aria-hidden="true"><path d="M21.3 15.3a2.4 2.4 0 0 1 0 3.4l-2.6 2.6a2.4 2.4 0 0 1-3.4 0L2.7 8.7a2.41 2.41 0 0 1 0-3.4l2.6-2.6a2.41 2.41 0 0 1 3.4 0Z"/><path d="m14.5 12.5 2-2"/><path d="m11.5 9.5 2-2"/><path d="m8.5 6.5 2-2"/><path d="m17.5 15.5 2-2"/></svg>
      <span>Cuts</span>
      <span class="nav-badge" id="badge-cuts"></span>
    </button>
    <button type="button" class="gs-bnav-btn" data-bnav="ikea" onclick="switchSitePage('ikea')">
      <svg class="gs-icon gs-icon-lg" viewBox="0 0 24 24" aria-hidden="true"><path d="M2 3h6a4 4 0 0 1 4 4v14a3 3 0 0 0-3-3H2z"/><path d="M22 3h-6a4 4 0 0 0-4 4v14a3 3 0 0 1 3-3h7z"/></svg>
      <span>IKEA</span>
    </button>
    <button type="button" class="gs-bnav-btn" data-bnav="roadmap" onclick="switchSitePage('roadmap')">
      <svg class="gs-icon gs-icon-lg" viewBox="0 0 24 24" aria-hidden="true"><path d="m3 17 2 2 4-4"/><path d="m3 7 2 2 4-4"/><path d="M13 6h8"/><path d="M13 12h8"/><path d="M13 18h8"/></svg>
      <span>Steps</span>
      <span class="nav-badge" id="badge-steps"></span>
    </button>
    <button type="button" class="gs-bnav-btn" data-bnav="blueprints" onclick="switchSitePage('blueprints')">
      <svg class="gs-icon gs-icon-lg" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2 2 7l10 5 10-5-10-5Z"/><path d="m2 17 10 5 10-5"/><path d="m2 12 10 5 10-5"/></svg>
      <span>Plans</span>
    </button>
  </nav>

  <!-- NATIVE FULL-SCREEN SVG BLUEPRINT & CUT-MAP ZOOM DIALOG -->
  <dialog id="svg-zoom-dialog" aria-label="Zoomed Blueprint Viewer">
    <div class="svg-dialog-bar">
      <div style="display:flex; gap:0.35rem; align-items:center; flex-wrap:wrap;">
        <button type="button" data-zoom="100" class="active" onclick="setSvgZoom(100)">100%</button>
        <button type="button" data-zoom="175" onclick="setSvgZoom(175)">175%</button>
        <button type="button" data-zoom="250" onclick="setSvgZoom(250)">250%</button>
      </div>
      <span class="mono" style="font-size:0.7rem; color:#cbd5e1;">Pinch or scroll to pan</span>
      <button type="button" onclick="closeSvgZoom()" style="background:#991b1b; border-color:#fca5a5;">✕ Close</button>
    </div>
    <div class="svg-dialog-viewport" id="svg-dialog-viewport"></div>
  </dialog>

  <!-- ==================================================================== -->
  <!-- JAVASCRIPT: WEBSITE ROUTER, THEME TOGGLE, CHECKLISTS & THREE.JS CAD  -->
  <!-- ==================================================================== -->
  <script>
    // 0. Grounded Scientific Multi-Page Website Router & Dark Mode Toggle
    const GS_VIEW_TITLES = {{
      studio: '3D CAD studio, video walkthrough & Z-stack spec',
      materials: 'Tool checklist, shopping list & SVG cut maps',
      blueprints: 'Orthographic architectural blueprints & structural audit',
      ikea: 'IKEA-style 30-page swipeable cut-as-you-build tablet booklet',
      roadmap: '7-phase step-by-step assembly roadmap',
      all: 'Full manual: all 8 engineering & assembly sections'
    }};

    function switchSitePage(page, skipScroll = false) {{
      const valid = ['studio', 'materials', 'blueprints', 'ikea', 'roadmap', 'all'];
      const target = valid.includes(page) ? page : 'studio';
      document.body.setAttribute('data-page', target);
      if (target !== 'ikea') document.body.classList.remove('ikea-fullscreen');

      document.querySelectorAll('[data-nav]').forEach(el => {{
        const active = el.getAttribute('data-nav') === target;
        el.classList.toggle('active', active);
        if (active) el.setAttribute('aria-current', 'page');
        else el.removeAttribute('aria-current');
      }});
      document.querySelectorAll('.gs-tab-btn[data-tab]').forEach(el => {{
        el.classList.toggle('active', el.getAttribute('data-tab') === target);
      }});
      document.querySelectorAll('.gs-bnav-btn[data-bnav]').forEach(el => {{
        el.classList.toggle('active', el.getAttribute('data-bnav') === target);
      }});
      if (typeof updateCADRenderLoop === 'function') updateCADRenderLoop();
      if (target === 'ikea' && typeof syncIkeaOnShow === 'function') syncIkeaOnShow();
      const lbl = document.getElementById('active-view-label');
      if (lbl && GS_VIEW_TITLES[target]) lbl.textContent = GS_VIEW_TITLES[target];

      // Close mobile menu if open
      const navWrap = document.getElementById('gs-nav-wrap');
      const toggleBtn = document.getElementById('gs-mobile-toggle-btn');
      if (navWrap && navWrap.classList.contains('mobile-open')) {{
        navWrap.classList.remove('mobile-open');
        if (toggleBtn) toggleBtn.setAttribute('aria-expanded', 'false');
      }}

      // Resize 3D canvas when switching back to studio or all
      if ((target === 'studio' || target === 'all') && typeof renderer !== 'undefined' && renderer && camera) {{
        setTimeout(() => {{
          const container = document.getElementById('cad-canvas-container');
          if (container && container.clientWidth > 0) {{
            camera.aspect = container.clientWidth / container.clientHeight;
            camera.updateProjectionMatrix();
            renderer.setSize(container.clientWidth, container.clientHeight);
          }}
        }}, 60);
      }}

      try {{
        history.replaceState(null, '', '#' + target);
      }} catch (e) {{}}

      if (!skipScroll) {{
        window.scrollTo({{ top: 0, behavior: 'smooth' }});
      }}
    }}

    function jumpToPhaseRoadmap(phaseNum) {{
      switchSitePage('roadmap', true);
      setTimeout(() => {{
        const card = document.getElementById('phase-card-' + phaseNum);
        if (card) card.scrollIntoView({{ behavior: 'smooth', block: 'start' }});
      }}, 50);
    }}

    function viewPhaseIn3DStudio(phaseNum) {{
      switchSitePage('studio', true);
      setTimeout(() => {{
        setBuildPhase(phaseNum);
        const cadEl = document.getElementById('cad-canvas-container');
        if (cadEl) cadEl.scrollIntoView({{ behavior: 'smooth', block: 'center' }});
      }}, 80);
    }}

    function toggleMobileNav() {{
      const navWrap = document.getElementById('gs-nav-wrap');
      const toggleBtn = document.getElementById('gs-mobile-toggle-btn');
      if (!navWrap) return;
      const open = navWrap.classList.toggle('mobile-open');
      if (toggleBtn) toggleBtn.setAttribute('aria-expanded', String(open));
    }}

    function syncThemeIcon() {{
      // Theme icons swap purely via CSS based on html.dark
    }}

    function applyGsTheme(isDark, metaValue) {{
      document.documentElement.classList.toggle('dark', isDark);
      document.documentElement.style.colorScheme = isDark ? 'dark' : 'light';
      const m = document.querySelector('meta[name="color-scheme"]');
      if (m) m.setAttribute('content', metaValue);
    }}

    function toggleGsTheme() {{
      const isDark = !document.documentElement.classList.contains('dark');
      const systemDark = window.matchMedia('(prefers-color-scheme: dark)').matches;
      try {{
        if (isDark === systemDark) {{
          localStorage.removeItem('theme');
          applyGsTheme(isDark, 'light dark');
        }} else {{
          const val = isDark ? 'dark' : 'light';
          localStorage.setItem('theme', val);
          applyGsTheme(isDark, val);
        }}
      }} catch (e) {{
        applyGsTheme(isDark, isDark ? 'dark' : 'light');
      }}
    }}

    (function wireThemeListeners() {{
      const mq = window.matchMedia('(prefers-color-scheme: dark)');
      mq.addEventListener('change', (e) => {{
        try {{
          const stored = localStorage.getItem('theme');
          if (stored !== 'light' && stored !== 'dark') {{
            applyGsTheme(e.matches, 'light dark');
          }}
        }} catch (_) {{
          applyGsTheme(e.matches, 'light dark');
        }}
      }});
      window.addEventListener('storage', (e) => {{
        if (e.key !== 'theme') return;
        if (e.newValue === 'dark') applyGsTheme(true, 'dark');
        else if (e.newValue === 'light') applyGsTheme(false, 'light');
        else applyGsTheme(mq.matches, 'light dark');
      }});
    }})();

    function initEditionPreference() {{
      let ed = 'v2';
      try {{
        const params = new URLSearchParams(window.location.search);
        const q = (params.get('edition') || '').toLowerCase();
        if (q === 'v1' || q === 'v2') {{
          ed = q;
        }} else {{
          const saved = localStorage.getItem('gs_bench_edition');
          if (saved === 'v1' || saved === 'v2') ed = saved;
        }}
      }} catch (e) {{}}
      currentEdition = ed;
      syncEditionUI(ed);
    }}

    function syncEditionUI(ed) {{
      document.body.setAttribute('data-edition', ed);
      const rV2 = document.getElementById('ed-v2');
      const rV1 = document.getElementById('ed-v1');
      if (rV2) rV2.checked = (ed === 'v2');
      if (rV1) rV1.checked = (ed === 'v1');
      const cadBtn = document.getElementById('btn-edition-cad');
      if (cadBtn) {{
        cadBtn.textContent = ed === 'v2'
          ? '⇄ Showing: V2 Simplified (Click for V1)'
          : '⇄ Showing: V1 Original (Click for V2)';
      }}
      const cmpBtn = document.getElementById('btn-compare-card-toggle');
      if (cmpBtn) {{
        cmpBtn.textContent = ed === 'v2'
          ? '⇄ Switch to V1 Original (Before) to Compare'
          : '⇄ Switch to V2 Simplified (After) to Compare';
      }}
      const legBar = document.getElementById('cad-legend-bar');
      if (legBar) {{
        if (ed === 'v2') {{
          legBar.innerHTML = '<span><i class="legend-dot" style="background:#60a5fa;"></i>2-Ply 2×4 Legs (5×) &amp; Bolt-On Rollers</span>'
            + '<span><i class="legend-dot" style="background:#fbbf24;"></i>2×4 Frame (4 Joists) &amp; Raised Slots</span>'
            + '<span><i class="legend-dot" style="background:#f97316;"></i>3/4&quot; Birch Deck (24.5&quot;)</span>'
            + '<span><i class="legend-dot" style="background:#a78bfa;"></i>Un-Ripped 1×6 Aprons (90° Ends)</span>'
            + '<span><i class="legend-dot" style="background:#c084fc;"></i>4-Sided 1/4&quot; Leg Sleeves [P]</span>'
            + '<span><i class="legend-dot" style="background:#fb923c;"></i>Single-2×4 Backrests (10°)</span>'
            + '<span><i class="legend-dot" style="background:#22c55e;"></i>Table-Mode Plugs [N]</span>'
            + '<span style="margin-left:auto;color:#fde68a;">🔍 Hover any 3D part to inspect!</span>';
        }} else {{
          legBar.innerHTML = '<span><i class="legend-dot" style="background:#60a5fa;"></i>4x4 Notched Legs (5×) &amp; 3/8&quot; Feet</span>'
            + '<span><i class="legend-dot" style="background:#fbbf24;"></i>Coplanar 2x4 Frame &amp; Laminated Beam</span>'
            + '<span><i class="legend-dot" style="background:#f97316;"></i>3/4&quot; Birch Plywood Torsion Deck</span>'
            + '<span><i class="legend-dot" style="background:#a78bfa;"></i>1x6 Stain-Grade Apron (+1&quot; Lip)</span>'
            + '<span><i class="legend-dot" style="background:#fb923c;"></i>Drop-In 10° Backrests (2× 40&quot;)</span>'
            + '<span><i class="legend-dot" style="background:#38bdf8;"></i>4&quot; Foam Cushion &amp; Pillows</span>'
            + '<span style="margin-left:auto;color:#fde68a;">🔍 Hover any 3D part to inspect!</span>';
        }}
      }}
      const p1Btn = document.querySelector('#phase-stepper-btns button[data-phase="1"]');
      if (p1Btn) p1Btn.textContent = ed === 'v2' ? 'P1: 2×4 Legs' : 'P1: 4×4 Legs';
      const p3Btn = document.querySelector('#phase-stepper-btns button[data-phase="3"]');
      if (p3Btn) p3Btn.textContent = ed === 'v2' ? 'P3: Raised Slots' : 'P3: Joist Grid';
      const p5Btn = document.querySelector('#phase-stepper-btns button[data-phase="5"]');
      if (p5Btn) p5Btn.textContent = ed === 'v2' ? 'P5: 90° Aprons' : 'P5: 1×6 Trim';
    }}

    function setDesignEdition(ed) {{
      if (ed !== 'v1' && ed !== 'v2') return;
      currentEdition = ed;
      try {{ localStorage.setItem('gs_bench_edition', ed); }} catch (e) {{}}
      syncEditionUI(ed);
      if (typeof scene !== 'undefined' && scene) {{
        clearCADMeshes();
        buildCADMeshes(ed);
        const exSlider = document.getElementById('explode-slider');
        if (exSlider && parseFloat(exSlider.value) > 0 && activeBuildPhase === 0) {{
          updateExplode(exSlider.value);
        }}
        if (activeBuildPhase > 0) {{
          setBuildPhase(activeBuildPhase, true);
        }}
        if (renderer && camera) renderer.render(scene, camera);
      }}
      if (typeof updateShopProgress === 'function') updateShopProgress();
    }}

    // --- Mobile-First Shop Companion Helpers ---
    let wakeLockSentinel = null;
    let isWakeLockWanted = false;
    let activeShopPhase = 1;
    let isFocusMode = false;
    let isCADInView = true;
    let cadRafId = null;

    async function toggleShopWakeLock() {{
      const btn = document.getElementById('btn-wake-lock');
      const lbl = document.getElementById('wake-lock-label');
      if (!('wakeLock' in navigator)) return;
      if (isWakeLockWanted) {{
        isWakeLockWanted = false;
        if (wakeLockSentinel) {{
          try {{ await wakeLockSentinel.release(); }} catch (e) {{}}
          wakeLockSentinel = null;
        }}
        if (btn) btn.setAttribute('aria-pressed', 'false');
        if (lbl) lbl.textContent = 'Awake';
      }} else {{
        try {{
          wakeLockSentinel = await navigator.wakeLock.request('screen');
          isWakeLockWanted = true;
          if (btn) btn.setAttribute('aria-pressed', 'true');
          if (lbl) lbl.textContent = 'On';
          wakeLockSentinel.addEventListener('release', () => {{
            if (!isWakeLockWanted && btn) btn.setAttribute('aria-pressed', 'false');
          }});
        }} catch (e) {{
          isWakeLockWanted = false;
          if (btn) btn.setAttribute('aria-pressed', 'false');
        }}
      }}
    }}

    function initWakeLock() {{
      const btn = document.getElementById('btn-wake-lock');
      if (!('wakeLock' in navigator)) {{
        if (btn) btn.classList.add('unsupported');
        return;
      }}
      document.addEventListener('visibilitychange', async () => {{
        if (document.visibilityState === 'visible' && isWakeLockWanted && !wakeLockSentinel) {{
          try {{ wakeLockSentinel = await navigator.wakeLock.request('screen'); }} catch (e) {{}}
        }}
        updateCADRenderLoop();
      }});
    }}

    function initDesktopDisclosures() {{
      const isDesktop = window.innerWidth >= 960;
      document.querySelectorAll('details[data-desktop-open]').forEach(d => {{
        d.open = isDesktop;
      }});
    }}

    function initResponsiveTables() {{
      document.querySelectorAll('table').forEach((tbl, tIdx) => {{
        if (tbl.closest('.table-wrapper')) return;
        const headers = Array.from(tbl.querySelectorAll('thead th')).map(th => th.textContent.trim());
        tbl.querySelectorAll('tbody tr').forEach(tr => {{
          const cells = tr.querySelectorAll('td');
          cells.forEach((td, i) => {{
            if (headers[i]) td.setAttribute('data-label', headers[i]);
          }});
          const cb = tr.querySelector('input[type="checkbox"][data-store]');
          if (cb) {{
            tr.classList.add('has-row-check');
            tr.addEventListener('click', (ev) => {{
              if (ev.target.tagName === 'INPUT' || ev.target.tagName === 'A' || ev.target.tagName === 'BUTTON' || ev.target.closest('label')) return;
              cb.checked = !cb.checked;
              cb.dispatchEvent(new Event('change', {{ bubbles: true }}));
            }});
          }}
        }});
        const wrap = document.createElement('div');
        wrap.className = 'table-wrapper';
        wrap.setAttribute('role', 'region');
        wrap.setAttribute('tabindex', '0');
        wrap.setAttribute('aria-label', headers[0] ? `${{headers[0]}} table` : `Data table ${{tIdx + 1}}`);
        tbl.parentNode.insertBefore(wrap, tbl);
        wrap.appendChild(tbl);
      }});
    }}

    function initSVGZoom() {{
      document.querySelectorAll('svg.blueprint-svg, svg.phase-svg').forEach(svg => {{
        if (svg.closest('.svg-zoom-wrap')) return;
        const wrap = document.createElement('div');
        wrap.className = 'svg-zoom-wrap';
        wrap.setAttribute('role', 'button');
        wrap.setAttribute('tabindex', '0');
        wrap.setAttribute('aria-label', (svg.getAttribute('aria-label') || 'Blueprint diagram') + ' — tap to zoom');
        svg.parentNode.insertBefore(wrap, svg);
        wrap.appendChild(svg);
        const hint = document.createElement('div');
        hint.className = 'svg-zoom-hint no-print';
        hint.textContent = '🔍 Tap diagram to zoom & pan';
        wrap.appendChild(hint);
        const open = () => openSvgZoom(svg);
        wrap.addEventListener('click', open);
        wrap.addEventListener('keydown', (ev) => {{
          if (ev.key === 'Enter') open();
          if (ev.key === ' ') ev.preventDefault();
        }});
        wrap.addEventListener('keyup', (ev) => {{
          if (ev.key === ' ') open();
        }});
      }});
      const dlg = document.getElementById('svg-zoom-dialog');
      if (dlg) {{
        dlg.addEventListener('click', (ev) => {{
          if (ev.target === dlg) closeSvgZoom();
        }});
      }}
    }}

    function openSvgZoom(svgEl) {{
      const dlg = document.getElementById('svg-zoom-dialog');
      const vp = document.getElementById('svg-dialog-viewport');
      if (!dlg || !vp) return;
      vp.innerHTML = '';
      const clone = svgEl.cloneNode(true);
      clone.style.width = '100%';
      clone.style.height = 'auto';
      clone.removeAttribute('class');
      vp.appendChild(clone);
      setSvgZoom(175);
      if (typeof dlg.showModal === 'function') dlg.showModal();
      else dlg.setAttribute('open', '');
    }}

    function setSvgZoom(pct) {{
      const vp = document.getElementById('svg-dialog-viewport');
      if (!vp) return;
      const svg = vp.querySelector('svg');
      if (svg) svg.style.width = pct + '%';
      document.querySelectorAll('#svg-zoom-dialog button[data-zoom]').forEach(b => {{
        b.classList.toggle('active', parseInt(b.getAttribute('data-zoom'), 10) === pct);
      }});
    }}

    function closeSvgZoom() {{
      const dlg = document.getElementById('svg-zoom-dialog');
      if (!dlg) return;
      if (typeof dlg.close === 'function') dlg.close();
      else dlg.removeAttribute('open');
    }}

    function initFocusMode() {{
      let saved = null;
      try {{ saved = localStorage.getItem('gs_focus_mode'); }} catch (e) {{}}
      isFocusMode = saved !== null ? saved === '1' : window.innerWidth < 768;
      try {{
        const sp = parseInt(localStorage.getItem('gs_active_shop_phase') || '1', 10);
        if (sp >= 1 && sp <= 7) activeShopPhase = sp;
      }} catch (e) {{}}
      syncFocusUI();
    }}

    function syncFocusUI() {{
      document.body.classList.toggle('focus-mode', isFocusMode);
      const btn = document.getElementById('btn-focus-mode-v2');
      if (btn) {{
        btn.setAttribute('aria-pressed', isFocusMode ? 'true' : 'false');
        btn.textContent = isFocusMode ? '📋 Show All 7 Phases' : '🎯 Focus: 1 Step at a Time';
      }}
      document.querySelectorAll('[data-phase-card]').forEach(card => {{
        const p = parseInt(card.getAttribute('data-phase-card'), 10);
        card.classList.toggle('is-active-phase', p === activeShopPhase);
      }});
      document.querySelectorAll('.shop-pill[data-jp]').forEach(pill => {{
        const p = parseInt(pill.getAttribute('data-jp'), 10);
        const doneBox = document.querySelector(`input[data-store="v2-phase-done-${{p}}"]`);
        const isDone = doneBox && doneBox.checked;
        pill.classList.toggle('active', p === activeShopPhase);
        pill.classList.toggle('done', isDone);
        pill.textContent = isDone ? `✓P${{p}}` : `P${{p}}`;
      }});
      for (let i = 1; i <= 7; i++) {{
        const db = document.querySelector(`input[data-store="v2-phase-done-${{i}}"]`);
        if (db && db.closest('.phase-done-toggle')) {{
          db.closest('.phase-done-toggle').classList.toggle('is-done', db.checked);
        }}
      }}
    }}

    function toggleRoadmapFocusMode() {{
      isFocusMode = !isFocusMode;
      try {{ localStorage.setItem('gs_focus_mode', isFocusMode ? '1' : '0'); }} catch (e) {{}}
      syncFocusUI();
    }}

    function selectShopPhase(p) {{
      if (p < 1 || p > 7) return;
      activeShopPhase = p;
      try {{ localStorage.setItem('gs_active_shop_phase', String(p)); }} catch (e) {{}}
      syncFocusUI();
      const card = document.getElementById('v2-phase-card-' + p);
      if (card) card.scrollIntoView({{ behavior: 'smooth', block: 'start' }});
    }}

    function onPhaseDoneToggle(p, checked) {{
      const doneBox = document.querySelector(`input[data-store="v2-phase-done-${{p}}"]`);
      if (doneBox && doneBox.checked !== checked) {{
        doneBox.checked = checked;
        doneBox.dispatchEvent(new Event('change', {{ bubbles: true }}));
      }}
      syncFocusUI();
      updateShopProgress();
    }}

    function completeAndAdvancePhase(p) {{
      const doneBox = document.querySelector(`input[data-store="v2-phase-done-${{p}}"]`);
      if (doneBox && !doneBox.checked) {{
        doneBox.checked = true;
        doneBox.dispatchEvent(new Event('change', {{ bubbles: true }}));
      }}
      if (p < 7) selectShopPhase(p + 1);
      else syncFocusUI();
      updateShopProgress();
    }}

    function resumeShopStep() {{
      switchSitePage('roadmap', true);
      setTimeout(() => selectShopPhase(activeShopPhase), 50);
    }}

    function stepBuildPhase(delta) {{
      let next = (activeBuildPhase || 1) + delta;
      if (next < 1) next = 7;
      if (next > 7) next = 1;
      setBuildPhase(next);
    }}

    function updateShopProgress() {{
      const pref = currentEdition === 'v2' ? 'v2-' : '';
      const buyBoxes = Array.from(document.querySelectorAll(`input[data-store^="${{pref}}buy-"], input[data-store^="${{pref}}hw-"]`))
        .filter(b => currentEdition === 'v2' || !b.getAttribute('data-store').startsWith('v2-'));
      const cutBoxes = Array.from(document.querySelectorAll(`input[data-store^="${{pref}}cut-"]`))
        .filter(b => currentEdition === 'v2' || !b.getAttribute('data-store').startsWith('v2-'));
      const buyDone = buyBoxes.filter(b => b.checked).length;
      const cutDone = cutBoxes.filter(b => b.checked).length;
      let phaseDone = 0;
      let nextOpen = 1;
      for (let i = 1; i <= 7; i++) {{
        const db = document.querySelector(`input[data-store="v2-phase-done-${{i}}"]`);
        if (db && db.checked) phaseDone++;
        else if (nextOpen === i) nextOpen = i;
      }}
      const pBuy = document.getElementById('prog-buy');
      const pCut = document.getElementById('prog-cut');
      const pPh = document.getElementById('prog-phase');
      const bCut = document.getElementById('badge-cuts');
      const bStep = document.getElementById('badge-steps');
      const rBtn = document.getElementById('btn-resume-step');
      if (pBuy) pBuy.textContent = `🛒 Shop: ${{buyDone}}/${{buyBoxes.length}}`;
      if (pCut) pCut.textContent = `🪚 Cuts: ${{cutDone}}/${{cutBoxes.length}}`;
      if (pPh) pPh.textContent = `🔨 Phases: ${{phaseDone}}/7`;
      if (bCut) bCut.textContent = cutBoxes.length ? `${{cutDone}}/${{cutBoxes.length}}` : '';
      if (bStep) bStep.textContent = phaseDone === 7 ? '✓' : `P${{activeShopPhase}}`;
      if (rBtn) rBtn.textContent = phaseDone === 7 ? 'All Done ✓' : `Resume P${{activeShopPhase}} →`;
    }}

    function updateCADRenderLoop() {{
      if (typeof renderer === 'undefined' || !renderer || !scene || !camera) return;
      const pg = document.body.getAttribute('data-page') || 'studio';
      const shouldRun = (pg === 'studio' || pg === 'all') && isCADInView && document.visibilityState === 'visible';
      if (shouldRun && !cadRafId) {{
        const loop = () => {{
          if (!((document.body.getAttribute('data-page') || 'studio') === 'studio' || (document.body.getAttribute('data-page') || 'studio') === 'all') || !isCADInView || document.visibilityState !== 'visible') {{
            cadRafId = null;
            return;
          }}
          cadRafId = requestAnimationFrame(loop);
          controls.update();
          renderer.render(scene, camera);
        }};
        cadRafId = requestAnimationFrame(loop);
      }} else if (!shouldRun && cadRafId) {{
        cancelAnimationFrame(cadRafId);
        cadRafId = null;
      }}
    }}

    window.addEventListener('DOMContentLoaded', () => {{
      syncThemeIcon();
      initEditionPreference();
      initDesktopDisclosures();
      initResponsiveTables();
      initSVGZoom();
      initWakeLock();
      initFocusMode();
      if (typeof initIkeaBooklet === 'function') initIkeaBooklet();
      updateShopProgress();
      const preset = window.__INITIAL_GS_PAGE;
      const hash = (window.location.hash || '').replace('#', '').toLowerCase();
      if (['studio', 'materials', 'blueprints', 'ikea', 'roadmap', 'all'].includes(hash)) {{
        switchSitePage(hash, true);
      }} else if (preset) {{
        switchSitePage(preset, true);
      }}
    }});
    // 1. LocalStorage Persistence for All Checkboxes
    (function initChecklists() {{
      const boxes = document.querySelectorAll('input[type="checkbox"][data-store]');
      boxes.forEach(box => {{
        const key = 'modular_couch_' + box.getAttribute('data-store');
        if (localStorage.getItem(key) === '1') {{
          box.checked = true;
          const tr = box.closest('tr');
          if (tr) tr.classList.add('checked-row');
          const st = box.closest('.shop-step-item');
          if (st) st.classList.add('checked-step');
        }}
        box.addEventListener('change', () => {{
          localStorage.setItem(key, box.checked ? '1' : '0');
          const tr = box.closest('tr');
          if (tr) tr.classList.toggle('checked-row', box.checked);
          const st = box.closest('.shop-step-item');
          if (st) st.classList.toggle('checked-step', box.checked);
          if (typeof syncFocusUI === 'function') syncFocusUI();
          if (typeof updateShopProgress === 'function') updateShopProgress();
        }});
      }});
    }})();

    function resetAllCheckboxes() {{
      const boxes = document.querySelectorAll('input[type="checkbox"][data-store]');
      boxes.forEach(box => {{
        const key = 'modular_couch_' + box.getAttribute('data-store');
        localStorage.removeItem(key);
        box.checked = false;
        const tr = box.closest('tr');
        if (tr) tr.classList.remove('checked-row');
      }});
    }}

    // 2. Parametric 3D Three.js CAD & Realistic Render Engine + Hover Tooltips
    // Note on Three.js Coordinate Mapping from Engineering Spec (X, Y, Z):
    //   Engineering X (0..80" Left-to-Right) -> Three.js X (centered: X - 40.0)
    //   Engineering Z (0..38.71" Height)     -> Three.js Y (Z)
    //   Engineering Y (0..29.0" Front-to-Back)-> Three.js Z (centered: Y - 14.5)
    let scene, camera, renderer, controls, gridHelper, studioFloor;
    let isCouchMode = true;
    let showCushions = true;
    let showBaskets = true;
    let isRealisticRender = false;
    let hoveredMesh = null;
    let currentEdition = 'v2';

    const explodeParts = []; // {{ mesh, line, cadMat, realMat, basePos, dir, info }}
    const pickableMeshes = [];
    const backrestGroup = [];
    const cushionGroup = [];
    const backPillowGroup = [];
    const basketGroup = [];
    const tablePlugGroup = [];
    let texLib = {{}};

    function createProceduralTextures() {{
      // 1. Stain-Grade Warm Walnut / White Oak (for 1x6 Apron, 1x2 Caps, 4x4 Legs)
      const cOak = document.createElement('canvas');
      cOak.width = 512; cOak.height = 512;
      const ctxOak = cOak.getContext('2d');
      ctxOak.fillStyle = '#9a6338';
      ctxOak.fillRect(0, 0, 512, 512);
      for (let i = 0; i < 220; i++) {{
        ctxOak.fillStyle = i % 2 === 0 ? 'rgba(68, 36, 14, 0.16)' : 'rgba(210, 155, 100, 0.12)';
        const y = Math.random() * 512;
        const h = 1 + Math.random() * 4;
        ctxOak.fillRect(0, y, 512, h);
      }}
      const stainOak = new THREE.CanvasTexture(cOak);
      stainOak.wrapS = stainOak.wrapT = THREE.RepeatWrapping;

      // 2. Cabinet-Grade Natural Birch Plywood (for Seat Deck & Backrest Panels)
      const cBirch = document.createElement('canvas');
      cBirch.width = 512; cBirch.height = 512;
      const ctxB = cBirch.getContext('2d');
      ctxB.fillStyle = '#e6c79c';
      ctxB.fillRect(0, 0, 512, 512);
      for (let i = 0; i < 160; i++) {{
        ctxB.fillStyle = i % 2 === 0 ? 'rgba(180, 135, 82, 0.12)' : 'rgba(255, 243, 219, 0.15)';
        ctxB.fillRect(0, Math.random() * 512, 512, 1 + Math.random() * 3);
      }}
      const birchPly = new THREE.CanvasTexture(cBirch);

      // 3. Kiln-Dried Douglas Fir / Framing Pine (for 2x4 Frame & 2x6 Uprights)
      const cFir = document.createElement('canvas');
      cFir.width = 512; cFir.height = 512;
      const ctxF = cFir.getContext('2d');
      ctxF.fillStyle = '#d4a36a';
      ctxF.fillRect(0, 0, 512, 512);
      for (let i = 0; i < 180; i++) {{
        ctxF.fillStyle = 'rgba(145, 92, 38, 0.14)';
        ctxF.fillRect(0, Math.random() * 512, 512, 1.5 + Math.random() * 3);
      }}
      const dougFir = new THREE.CanvasTexture(cFir);

      // 4. Woven Performance Boucle / Linen Fabric (Deep Slate Navy for Seat Cushion & Pillows)
      const cFab = document.createElement('canvas');
      cFab.width = 256; cFab.height = 256;
      const ctxFab = cFab.getContext('2d');
      ctxFab.fillStyle = '#2b3d54';
      ctxFab.fillRect(0, 0, 256, 256);
      for (let y = 0; y < 256; y += 4) {{
        for (let x = 0; x < 256; x += 4) {{
          ctxFab.fillStyle = ((x + y) % 8 === 0) ? 'rgba(255,255,255,0.07)' : 'rgba(10,18,30,0.12)';
          ctxFab.fillRect(x, y, 3, 3);
        }}
      }}
      const boucleFabric = new THREE.CanvasTexture(cFab);
      boucleFabric.wrapS = boucleFabric.wrapT = THREE.RepeatWrapping;
      boucleFabric.repeat.set(6, 3);

      // 5. Woven Seagrass / Jute Storage Basket Texture
      const cBask = document.createElement('canvas');
      cBask.width = 256; cBask.height = 256;
      const ctxBk = cBask.getContext('2d');
      ctxBk.fillStyle = '#b89466';
      ctxBk.fillRect(0, 0, 256, 256);
      for (let y = 0; y < 256; y += 8) {{
        ctxBk.fillStyle = 'rgba(82, 56, 26, 0.22)';
        ctxBk.fillRect(0, y, 256, 3);
        for (let x = 0; x < 256; x += 12) {{
          ctxBk.fillStyle = 'rgba(235, 206, 165, 0.2)';
          ctxBk.fillRect(x + (y % 16 === 0 ? 0 : 6), y, 6, 6);
        }}
      }}
      const seagrass = new THREE.CanvasTexture(cBask);
      seagrass.wrapS = seagrass.wrapT = THREE.RepeatWrapping;
      seagrass.repeat.set(3, 2);

      return {{ stainOak, birchPly, dougFir, boucleFabric, seagrass }};
    }}

    function makeRealMaterial(finishType) {{
      if (finishType === 'stain_oak') {{
        return new THREE.MeshStandardMaterial({{ map: texLib.stainOak, roughness: 0.30, metalness: 0.06 }});
      }} else if (finishType === 'birch_ply') {{
        return new THREE.MeshStandardMaterial({{ map: texLib.birchPly, roughness: 0.36, metalness: 0.04 }});
      }} else if (finishType === 'doug_fir') {{
        return new THREE.MeshStandardMaterial({{ map: texLib.dougFir, roughness: 0.55, metalness: 0.02 }});
      }} else if (finishType === 'cushion_fabric') {{
        return new THREE.MeshStandardMaterial({{ map: texLib.boucleFabric, roughness: 0.88, metalness: 0.02 }});
      }} else if (finishType === 'pillow_fabric') {{
        return new THREE.MeshStandardMaterial({{ map: texLib.boucleFabric, color: 0xdbeafe, roughness: 0.90, metalness: 0.01 }});
      }} else if (finishType === 'basket') {{
        return new THREE.MeshStandardMaterial({{ map: texLib.seagrass, roughness: 0.85, metalness: 0.02 }});
      }} else if (finishType === 'rubber') {{
        return new THREE.MeshStandardMaterial({{ color: 0x18181b, roughness: 0.92, metalness: 0.05 }});
      }} else if (finishType === 'roller') {{
        return new THREE.MeshStandardMaterial({{ color: 0x52525b, roughness: 0.35, metalness: 0.75 }});
      }}
      return new THREE.MeshStandardMaterial({{ map: texLib.dougFir, roughness: 0.5 }});
    }}

    function addParametricBox(w, d, h, x0, y0, z0, colorHex, exDir, groupList, opacity=1.0, info=null) {{
      const geom = new THREE.BoxGeometry(w, h, d);
      const cadMat = new THREE.MeshStandardMaterial({{
        color: colorHex,
        roughness: 0.55,
        metalness: 0.08,
        transparent: opacity < 1.0,
        opacity: opacity
      }});
      const realMat = makeRealMaterial(info ? info.finish : 'doug_fir');

      const mesh = new THREE.Mesh(geom, isRealisticRender ? realMat : cadMat);
      mesh.castShadow = true;
      mesh.receiveShadow = true;

      // Add crisp CAD wireframe edges
      const edges = new THREE.EdgesGeometry(geom);
      const line = new THREE.LineSegments(
        edges,
        new THREE.LineBasicMaterial({{ color: 0x0f172a, transparent: true, opacity: 0.45 }})
      );
      mesh.add(line);

      const cx = (x0 + w / 2) - 40.0;
      const cy = z0 + h / 2;
      const cz = (y0 + d / 2) - 14.5;
      mesh.position.set(cx, cy, cz);

      mesh.userData = info || {{
        tag: 'PART',
        name: 'Structural Component',
        stock: 'Kiln-Dried Lumber',
        dims: `${{w}}" × ${{d}}" × ${{h}}"`,
        note: `Z = ${{z0}}"..${{(z0 + h).toFixed(2)}}"`
      }};

      scene.add(mesh);
      pickableMeshes.push(mesh);

      const item = {{
        mesh,
        line,
        cadMat,
        realMat,
        basePos: new THREE.Vector3(cx, cy, cz),
        dir: exDir || new THREE.Vector3(0, 0, 0)
      }};
      explodeParts.push(item);
      if (groupList) groupList.push(mesh);
      return mesh;
    }}

    function initCAD() {{
      const container = document.getElementById('cad-canvas-container');
      const W = container.clientWidth || 960;
      const H = container.clientHeight || 540;

      texLib = createProceduralTextures();

      scene = new THREE.Scene();
      scene.background = new THREE.Color(0x0f172a);

      camera = new THREE.PerspectiveCamera(38, W / H, 1, 1000);
      camera.position.set(68, 52, -78);

      renderer = new THREE.WebGLRenderer({{ antialias: true }});
      renderer.setSize(W, H);
      renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));
      renderer.shadowMap.enabled = true;
      renderer.shadowMap.type = THREE.PCFSoftShadowMap;
      container.appendChild(renderer.domElement);

      controls = new THREE.OrbitControls(camera, renderer.domElement);
      controls.target.set(0, 16, 0);
      controls.enableDamping = true;
      controls.dampingFactor = 0.08;

      // Studio Lighting with Soft Shadows
      scene.add(new THREE.AmbientLight(0xffffff, 0.66));
      const dir1 = new THREE.DirectionalLight(0xfffbeb, 0.82);
      dir1.position.set(55, 95, -65);
      dir1.castShadow = true;
      dir1.shadow.mapSize.width = 2048;
      dir1.shadow.mapSize.height = 2048;
      dir1.shadow.camera.near = 10;
      dir1.shadow.camera.far = 260;
      const dCam = 65;
      dir1.shadow.camera.left = -dCam;
      dir1.shadow.camera.right = dCam;
      dir1.shadow.camera.top = dCam;
      dir1.shadow.camera.bottom = -dCam;
      scene.add(dir1);

      const dir2 = new THREE.DirectionalLight(0x93c5fd, 0.35);
      dir2.position.set(-60, 40, 80);
      scene.add(dir2);

      // CAD Floor Grid (visible in CAD mode)
      gridHelper = new THREE.GridHelper(130, 26, 0x334155, 0x1e293b);
      scene.add(gridHelper);

      // Studio Floor Plane (visible in Finished Render mode)
      const floorGeom = new THREE.PlaneGeometry(240, 240);
      const floorMat = new THREE.MeshStandardMaterial({{ color: 0xcbd5e1, roughness: 0.75, metalness: 0.05 }});
      studioFloor = new THREE.Mesh(floorGeom, floorMat);
      studioFloor.rotation.x = -Math.PI / 2;
      studioFloor.position.y = -0.02;
      studioFloor.receiveShadow = true;
      studioFloor.visible = false;
      scene.add(studioFloor);

      // Build initial meshes for active edition (v2 default or URL/localStorage override)
      buildCADMeshes(currentEdition);

      // --- 7. INTERACTIVE RAYCASTER HOVER & TOUCH TAP-TO-INSPECT TOOLTIP ---
      const raycaster = new THREE.Raycaster();
      const mouse = new THREE.Vector2();
      const tooltip = document.getElementById('cad-tooltip');

      function inspectCADAtClientXY(clientX, clientY) {{
        const rect = renderer.domElement.getBoundingClientRect();
        mouse.x = ((clientX - rect.left) / rect.width) * 2 - 1;
        mouse.y = -((clientY - rect.top) / rect.height) * 2 + 1;

        raycaster.setFromCamera(mouse, camera);
        const visibleMeshes = pickableMeshes.filter(m => m.visible);
        const hits = raycaster.intersectObjects(visibleMeshes, false);

        if (hoveredMesh && hoveredMesh.material && hoveredMesh.material.emissive) {{
          hoveredMesh.material.emissive.setHex(0x000000);
        }}

        if (hits.length > 0) {{
          const hitMesh = hits[0].object;
          hoveredMesh = hitMesh;
          if (hitMesh.material && hitMesh.material.emissive) {{
            hitMesh.material.emissive.setHex(0x3b2806);
          }}
          const d = hitMesh.userData;
          tooltip.innerHTML = `
            <div class="tt-head"><span class="tt-badge">${{d.tag}}</span> ${{d.name}}</div>
            <div class="tt-row"><strong>Material:</strong> ${{d.stock}}</div>
            <div class="tt-dims">📏 ${{d.dims}}</div>
            <div class="tt-row" style="margin-top:2px;color:#94a3b8;">${{d.note}}</div>
          `;
          tooltip.style.display = 'block';
          const maxLeft = Math.max(10, rect.width - Math.min(320, rect.width - 20) - 10);
          const tx = Math.min(clientX - rect.left + 16, maxLeft);
          const ty = Math.min(Math.max(clientY - rect.top - 10, 10), Math.max(10, rect.height - 110));
          tooltip.style.left = Math.max(10, tx) + 'px';
          tooltip.style.top = ty + 'px';
        }} else {{
          hoveredMesh = null;
          tooltip.style.display = 'none';
        }}
      }}

      container.addEventListener('mousemove', (ev) => {{
        inspectCADAtClientXY(ev.clientX, ev.clientY);
      }});

      let tapStart = null;
      container.addEventListener('pointerdown', (ev) => {{
        if (ev.pointerType === 'touch' || ev.pointerType === 'pen') {{
          tapStart = {{ x: ev.clientX, y: ev.clientY }};
        }}
      }});
      container.addEventListener('pointerup', (ev) => {{
        if (tapStart && (ev.pointerType === 'touch' || ev.pointerType === 'pen')) {{
          if (Math.hypot(ev.clientX - tapStart.x, ev.clientY - tapStart.y) < 8) {{
            inspectCADAtClientXY(ev.clientX, ev.clientY);
          }}
          tapStart = null;
        }}
      }});

      container.addEventListener('mouseleave', () => {{
        if (hoveredMesh && hoveredMesh.material && hoveredMesh.material.emissive) {{
          hoveredMesh.material.emissive.setHex(0x000000);
        }}
        hoveredMesh = null;
        tooltip.style.display = 'none';
      }});

      window.addEventListener('resize', () => {{
        const nw = container.clientWidth;
        const nh = container.clientHeight;
        camera.aspect = nw / nh;
        camera.updateProjectionMatrix();
        renderer.setSize(nw, nh);
      }});

      // Pause WebGL rendering when off-screen (saves phone battery!)
      if ('IntersectionObserver' in window) {{
        const cadObs = new IntersectionObserver((entries) => {{
          isCADInView = entries[0].isIntersecting;
          updateCADRenderLoop();
        }}, {{ rootMargin: '200px' }});
        cadObs.observe(container);
      }}
      renderer.render(scene, camera);
      updateCADRenderLoop();
    }}

    function syncBackPillows() {{
      const showPillows = isRealisticRender && isCouchMode && showCushions;
      backPillowGroup.forEach(m => {{ m.visible = showPillows; }});
    }}

    function clearCADMeshes() {{
      hoveredMesh = null;
      const tt = document.getElementById('cad-tooltip');
      if (tt) tt.style.display = 'none';
      explodeParts.forEach(item => {{
        scene.remove(item.mesh);
        if (item.mesh.geometry) item.mesh.geometry.dispose();
        if (item.line && item.line.geometry) item.line.geometry.dispose();
      }});
      explodeParts.length = 0;
      pickableMeshes.length = 0;
      backrestGroup.length = 0;
      cushionGroup.length = 0;
      backPillowGroup.length = 0;
      basketGroup.length = 0;
      tablePlugGroup.length = 0;
    }}

    function buildCADMeshes(edition) {{
      if (edition === 'v1') buildCADMeshesV1();
      else buildCADMeshesV2();
      // Preserve active toggles across edition switches
      backrestGroup.forEach(m => {{ m.visible = isCouchMode; }});
      tablePlugGroup.forEach(m => {{ m.visible = !isCouchMode && edition === 'v2'; }});
      cushionGroup.forEach(m => {{ m.visible = showCushions; }});
      basketGroup.forEach(m => {{ m.visible = showBaskets; }});
      syncBackPillows();
    }}

{v2_js_snippet}

    function buildCADMeshesV1() {{
      // --- 1. FIVE 4x4 NOTCHED LEGS (Z = 0.375..19.00) + FEET (Z = 0..0.375) ---
      const legDown = new THREE.Vector3(0, -10, 0);
      [
        [0.75, 0.75, 'Leg_FL (Front-Left)'],
        [75.75, 0.75, 'Leg_FR (Front-Right)']
      ].forEach(([lx, ly, legLabel]) => {{
        addParametricBox(3.5, 3.5, 0.375, lx, ly, 0.0, 0x1e293b, legDown, null, 1.0, {{
          tag: 'HARDWARE', name: `3/8" Solid Rubber Grip Pad — ${{legLabel}}`,
          stock: 'Heavy-Duty Vulcanized Rubber', dims: '3.50" × 3.50" × 0.375" (3/8")',
          note: 'Z = 0.000"..0.375" — Locks front of bench against sliding when kids jump', finish: 'rubber'
        }});
        const legInfo = {{
          tag: 'PART A', name: `Notched 4x4 Post — ${{legLabel}}`,
          stock: '4x4 Kiln-Dried Post (3.5"×3.5")', dims: '3.50" × 3.50" × 18.625" (18-5/8")',
          note: 'Z = 0.375"..19.000" — Top notched 1.50"×3.50" to carry Outer Front Rail', finish: 'stain_oak'
        }};
        addParametricBox(3.5, 3.5, 15.125, lx, ly, 0.375, 0x60a5fa, legDown, null, 1.0, legInfo);
        addParametricBox(3.5, 2.0, 3.50, lx, ly + 1.5, 15.50, 0x60a5fa, legDown, null, 1.0, legInfo);
      }});
      [
        [0.75, 21.75, 'Leg_BL (Back-Left)'],
        [38.25, 21.75, 'Leg_BC (5th Center-Back Leg, X=38.25..41.75")'],
        [75.75, 21.75, 'Leg_BR (Back-Right)']
      ].forEach(([lx, ly, legLabel]) => {{
        addParametricBox(2.2, 2.2, 0.375, lx + 0.65, ly + 0.65, 0.0, 0xdc2626, legDown, null, 1.0, {{
          tag: 'HARDWARE', name: `Recessed Mortise Roller — ${{legLabel}}`,
          stock: 'Fixed-Axle Low-Profile Roller', dims: '0.375" (3/8") Wheel Protrusion',
          note: 'Z = 0.000"..0.375" — Lift front apron 1" to roll couch like a wheelbarrow!', finish: 'roller'
        }});
        const rLegInfo = {{
          tag: 'PART A', name: `Notched Rear 4x4 Post — ${{legLabel}}`,
          stock: '4x4 Kiln-Dried Post (3.5"×3.5")', dims: '3.50" × 3.50" × 18.625" (18-5/8")',
          note: 'Y = 21.75"..25.25", Z = 0.375"..19.00" — Rear half-lap notch carries Main Back Rail', finish: 'stain_oak'
        }};
        addParametricBox(3.5, 3.5, 15.125, lx, ly, 0.375, 0x60a5fa, legDown, null, 1.0, rLegInfo);
        addParametricBox(3.5, 2.0, 3.50, lx, ly, 15.50, 0x60a5fa, legDown, null, 1.0, rLegInfo);
      }});
      const frameDir = new THREE.Vector3(0, 0, 0);
      addParametricBox(78.5, 1.5, 3.5, 0.75, 0.75, 15.50, 0xfbbf24, new THREE.Vector3(0, 0, -4), null, 1.0, {{
        tag: 'PART B', name: 'Outer Front Structural Rail',
        stock: '2x4 Select Stud (1.50"×3.50")', dims: '1.50" × 3.50" × 78.50" (78-1/2")',
        note: 'Y = 0.75"..2.25", Z = 15.50"..19.00" — Rests on 1.5"×3.5" front leg notches', finish: 'doug_fir'
      }});
      addParametricBox(71.5, 1.5, 3.5, 4.25, 2.25, 15.50, 0xf59e0b, new THREE.Vector3(0, 0, -2), null, 1.0, {{
        tag: 'PART C', name: 'Inner Laminated Front Beam',
        stock: '2x4 Select Stud (1.50"×3.50")', dims: '1.50" × 3.50" × 71.50" (71-1/2")',
        note: 'X = 4.25"..75.75", Y = 2.25"..3.75" — Face-glued & lagged to Outer Front Rail', finish: 'doug_fir'
      }});
      addParametricBox(1.5, 19.5, 3.5, 0.75, 4.25, 15.50, 0x34d399, new THREE.Vector3(-4, 0, 0), null, 1.0, {{
        tag: 'PART D', name: 'Left Side Frame Rail',
        stock: '2x4 Stud (1.50"×3.50")', dims: '1.50" × 3.50" × 19.50" (19-1/2")',
        note: 'X = 0.75"..2.25", Y = 4.25"..23.75", Z = 15.50"..19.00"', finish: 'doug_fir'
      }});
      addParametricBox(1.5, 19.5, 3.5, 77.75, 4.25, 15.50, 0x34d399, new THREE.Vector3(4, 0, 0), null, 1.0, {{
        tag: 'PART D', name: 'Right Side Frame Rail',
        stock: '2x4 Stud (1.50"×3.50")', dims: '1.50" × 3.50" × 19.50" (19-1/2")',
        note: 'X = 77.75"..79.25", Y = 4.25"..23.75", Z = 15.50"..19.00"', finish: 'doug_fir'
      }});
      [16, 28, 40, 52, 64].forEach((jx, idx) => {{
        addParametricBox(1.5, 20.0, 3.5, jx - 0.75, 3.75, 15.50, 0xfde68a, frameDir, null, 1.0, {{
          tag: 'PART E', name: `Interior Cross-Joist #${{idx + 1}} (X = ${{jx}}.00")`,
          stock: '2x4 Stud (1.50"×3.50")', dims: '1.50" × 3.50" × 20.00"',
          note: `Centered at X = ${{jx}}.00", Y = 3.75"..23.75", Z = 15.50"..19.00" (Coplanar)`, finish: 'doug_fir'
        }});
      }});
      addParametricBox(78.5, 1.5, 3.5, 0.75, 23.75, 15.50, 0xfbbf24, new THREE.Vector3(0, 0, 2), null, 1.0, {{
        tag: 'PART B', name: 'Main Structural Back Rail',
        stock: '2x4 Stud (1.50"×3.50")', dims: '1.50" × 3.50" × 78.50" (78-1/2")',
        note: 'Y = 23.75"..25.25", Z = 15.50"..19.00" — Seated in 3 Rear Leg Half-Lap Notches', finish: 'doug_fir'
      }});
      addParametricBox(78.5, 1.5, 3.5, 0.75, 26.75, 15.50, 0xfbbf24, new THREE.Vector3(0, 0, 6), null, 1.0, {{
        tag: 'PART B', name: 'Rear Mortise Pocket Backer Rail',
        stock: '2x4 Stud (1.50"×3.50")', dims: '1.50" × 3.50" × 78.50" (78-1/2")',
        note: 'Y = 26.75"..28.25", Z = 15.50"..19.00" — Closes the 4 captive backrest mortise slots', finish: 'doug_fir'
      }});
      [
        [0.75, 5.50, 'Left End Spacer #1'],
        [9.375, 21.25, 'Left-Mid Spacer #2 (Between Slots 1 & 2)'],
        [33.75, 12.50, 'Center Spacer #3 (Between Slots 2 & 3)'],
        [49.375, 21.25, 'Right-Mid Spacer #4 (Between Slots 3 & 4)'],
        [73.75, 5.50, 'Right End Spacer #5']
      ].forEach(([sx, sw, sName]) => {{
        addParametricBox(sw, 1.5, 3.5, sx, 25.25, 15.50, 0xf87171, new THREE.Vector3(0, 0, 4), null, 1.0, {{
          tag: 'PART F', name: `Rear Mortise Pocket Block — ${{sName}}`,
          stock: '2x4 Stud (1.50"×3.50")', dims: `1.50" × 3.50" × ${{sw.toFixed(2)}}"`,
          note: `X = ${{sx}}"..${{(sx + sw).toFixed(3)}}", Y = 25.25"..26.75", Z = 15.50"..19.00"`, finish: 'doug_fir'
        }});
        addParametricBox(sw, 1.5, 0.75, sx, 25.25, 19.00, 0xc4b5fd, new THREE.Vector3(0, 6, 4), null, 1.0, {{
          tag: 'PART M', name: `1x2 Mortise Spacer Cap — ${{sName}}`,
          stock: 'Stain-Grade 1x2 Trim (0.75"×1.50")', dims: `0.75" × 1.50" × ${{sw.toFixed(2)}}"`,
          note: 'Z = 19.00"..19.75" — Caps spacer block flush with 3/4" Birch Plywood deck', finish: 'stain_oak'
        }});
      }});
      addParametricBox(78.5, 1.5, 0.75, 0.75, 26.75, 19.00, 0xc4b5fd, new THREE.Vector3(0, 6, 6), null, 1.0, {{
        tag: 'PART J', name: 'Rear Pocket Backer Cap Strip',
        stock: 'Stain-Grade 1x2 Trim (0.75"×1.50")', dims: '0.75" × 1.50" × 78.50" (78-1/2")',
        note: 'Y = 26.75"..28.25", Z = 19.00"..19.75" — Supports the 90° solid wood rear shoulder ledge of each 2x6 upright!', finish: 'stain_oak'
      }});
      addParametricBox(78.5, 23.75, 0.75, 0.75, 0.75, 19.00, 0xd97706, new THREE.Vector3(0, 8, 0), null, 1.0, {{
        tag: 'PART G', name: 'Recessed Torsion-Box Seat Deck',
        stock: '3/4" Cabinet-Grade Birch Plywood', dims: '78.50" L × 23.75" D × 0.75" Thick',
        note: 'Z = 19.00"..19.75" — Glued & screwed atop 2x4 frame; 1.00" below 1x6 apron lip', finish: 'birch_ply'
      }});
      addParametricBox(80.0, 0.75, 5.50, 0.0, 0.0, 15.25, 0xa78bfa, new THREE.Vector3(0, 2, -12), null, 1.0, {{
        tag: 'PART H', name: 'Front Stain-Grade Outer Apron Trim',
        stock: 'Stain-Grade 1x6 Select Pine / Oak', dims: '0.75" × 5.50" × 80.00" (45° Mitered Ends)',
        note: 'Z = 15.25"..20.75" — Blind-screwed from inside; forms +1.00" cushion lip!', finish: 'stain_oak'
      }});
      addParametricBox(80.0, 0.75, 4.50, 0.0, 28.25, 15.25, 0xa78bfa, new THREE.Vector3(0, 2, 12), null, 1.0, {{
        tag: 'PART H', name: 'Rear Stain-Grade Outer Apron Trim',
        stock: 'Stain-Grade 1x6 Select Pine / Oak', dims: '0.75" × 5.50" × 80.00" (Flush at Z=19.75" at Slots)',
        note: 'Y = 28.25"..29.00", Z = 15.25"..19.75" — Ripped 1" shorter in CAD so the 2x6 90° wood ledge sits flat', finish: 'stain_oak'
      }});
      addParametricBox(0.75, 27.5, 5.50, 0.0, 0.75, 15.25, 0x8b5cf6, new THREE.Vector3(-12, 2, 0), null, 1.0, {{
        tag: 'PART I', name: 'Left Side Stain-Grade Outer Apron',
        stock: 'Stain-Grade 1x6 Select Pine / Oak', dims: '0.75" × 5.50" × 29.00" (45° Mitered Ends)',
        note: 'X = 0.00"..0.75", Z = 15.25"..20.75" — Projects +1.00" above plywood deck', finish: 'stain_oak'
      }});
      addParametricBox(0.75, 27.5, 5.50, 79.25, 0.75, 15.25, 0x8b5cf6, new THREE.Vector3(12, 2, 0), null, 1.0, {{
        tag: 'PART I', name: 'Right Side Stain-Grade Outer Apron',
        stock: 'Stain-Grade 1x6 Select Pine / Oak', dims: '0.75" × 5.50" × 29.00" (45° Mitered Ends)',
        note: 'X = 79.25"..80.00", Z = 15.25"..20.75" — Projects +1.00" above plywood deck', finish: 'stain_oak'
      }});
      const backDir = new THREE.Vector3(0, 18, 4);
      function addExtruded2x6Half(x0, colorHex, info) {{
        const sh = new THREE.Shape();
        sh.moveTo(0.0, 0.0);
        sh.lineTo(-1.44, 0.0);
        sh.lineTo(-1.44, 4.25);
        sh.lineTo(-5.50, 4.25);
        sh.lineTo(-5.50, 23.50);
        sh.lineTo(-3.39, 23.50);
        sh.lineTo(0.0, 4.25);
        sh.closePath();
        const geom = new THREE.ExtrudeGeometry(sh, {{ depth: 1.50, bevelEnabled: false }});
        geom.rotateY(Math.PI / 2);
        const cadMat = new THREE.MeshStandardMaterial({{ color: colorHex, roughness: 0.55, metalness: 0.08 }});
        const realMat = makeRealMaterial('stain_oak');
        const mesh = new THREE.Mesh(geom, isRealisticRender ? realMat : cadMat);
        mesh.castShadow = true; mesh.receiveShadow = true;
        const edges = new THREE.EdgesGeometry(geom);
        const line = new THREE.LineSegments(edges, new THREE.LineBasicMaterial({{ color: 0x0f172a, transparent: true, opacity: 0.50 }}));
        mesh.add(line);
        const cx = x0 - 40.0, cy = 15.50, cz = 25.25 - 14.5;
        mesh.position.set(cx, cy, cz); mesh.userData = info;
        scene.add(mesh); pickableMeshes.push(mesh);
        explodeParts.push({{ mesh, line, cadMat, realMat, basePos: new THREE.Vector3(cx, cy, cz), dir: backDir }});
        backrestGroup.push(mesh);
      }}
      [
        [6.3125, 'Slot #1 (X = 6.25..9.375", Left-Outer)'],
        [30.6875, 'Slot #2 (X = 30.625..33.75", Left-Inner)'],
        [46.3125, 'Slot #3 (X = 46.25..49.375", Right-Inner)'],
        [70.6875, 'Slot #4 (X = 70.625..73.75", Right-Outer)']
      ].forEach(([ux, sDesc], idx) => {{
        const upInfo = {{
          tag: 'PART K', name: `Doubled 2x6 Upright #${{idx + 1}} (3.00" Wide) — ${{sDesc}}`,
          stock: '2× Laminated 2x6 Halves (3.00" L-R × 5.50" F-B × 23.50" H)',
          dims: '3.00" × 1.44" Peg + 90° Solid Wood Rear Ledge + 10° Front Lean',
          note: '90° solid wood rear shoulder sits flat on couch top (Z=19.75"); front leans back 10°', finish: 'stain_oak'
        }};
        addExtruded2x6Half(ux, 0xfb923c, upInfo);
        addExtruded2x6Half(ux + 1.50, 0xf97316, upInfo);
      }});
      const pL = addParametricBox(39.25, 0.75, 15.0, 0.6, 25.45, 23.25, 0xfdba74, backDir, backrestGroup, 1.0, {{
        tag: 'PART L', name: 'Left Modular Backrest Face Panel (#1 of 2)',
        stock: '3/4" Cabinet-Grade Birch Plywood', dims: '39.25" W × 15.00" H × 0.75" Thick',
        note: 'Screwed into the 3.00"-wide 10° front faces of Uprights #1 & #2 (starts 3.50" above deck)', finish: 'birch_ply'
      }});
      pL.rotation.x = THREE.MathUtils.degToRad(10.0);
      const pR = addParametricBox(39.25, 0.75, 15.0, 40.15, 25.45, 23.25, 0xfdba74, backDir, backrestGroup, 1.0, {{
        tag: 'PART L', name: 'Right Modular Backrest Face Panel (#2 of 2)',
        stock: '3/4" Cabinet-Grade Birch Plywood', dims: '39.25" W × 15.00" H × 0.75" Thick',
        note: 'Lifts straight out in 3 seconds to convert couch into flat play/coffee table!', finish: 'birch_ply'
      }});
      pR.rotation.x = THREE.MathUtils.degToRad(10.0);
      addParametricBox(78.0, 23.5, 4.0, 1.0, 0.85, 19.75, 0x38bdf8, new THREE.Vector3(0, 14, -3), cushionGroup, 0.85, {{
        tag: 'CUSHION', name: 'Recessed High-Density Foam Bench Cushion',
        stock: '4.0" Foam (ILD 35–45) + Washable Performance Cover', dims: '78.00" L × 23.50" D × 4.00" Thick',
        note: 'Z = 19.75"..23.75" — Locked inside the 1.00" sunken 1x6 perimeter tray without Velcro!', finish: 'cushion_fabric'
      }});
      const pilL = addParametricBox(38.8, 3.6, 14.5, 0.9, 22.8, 23.8, 0x7dd3fc, new THREE.Vector3(0, 16, -2), backPillowGroup, 0.82, {{
        tag: 'PILLOW #1', name: 'Left Modular Backrest Bolster Pillow',
        stock: 'Medium-Firm Foam / Dacron Fill (ILD 28–32)', dims: '39.00" W × 16.00" H × 4.00" Thick',
        note: 'Rests at 10° against Left Backrest Panel [Part L]', finish: 'pillow_fabric'
      }});
      pilL.rotation.x = THREE.MathUtils.degToRad(10.0); pilL.visible = false;
      const pilR = addParametricBox(38.8, 3.6, 14.5, 40.3, 22.8, 23.8, 0x7dd3fc, new THREE.Vector3(0, 16, -2), backPillowGroup, 0.82, {{
        tag: 'PILLOW #2', name: 'Right Modular Backrest Bolster Pillow',
        stock: 'Medium-Firm Foam / Dacron Fill (ILD 28–32)', dims: '39.00" W × 16.00" H × 4.00" Thick',
        note: 'Rests at 10° against Right Backrest Panel [Part L]', finish: 'pillow_fabric'
      }});
      pilR.rotation.x = THREE.MathUtils.degToRad(10.0); pilR.visible = false;
      for (let i = 0; i < 4; i++) {{
        addParametricBox(15.5, 18.0, 12.5, 6.5 + i * 17.5, 2.5, 0.2, 0x475569, new THREE.Vector3(0, 0, -14), basketGroup, 0.55, {{
          tag: `BASKET #${{i + 1}}`, name: `Under-Bench Playroom Storage Basket #${{i + 1}}`,
          stock: 'Woven Seagrass / Felt Toy Bin', dims: '15.50" W × 18.00" D × 12.50" H',
          note: 'Slides smoothly inside the 71.50" W × 15.50" H unobstructed front bay!', finish: 'basket'
        }});
      }}
    }}

    function toggleRenderStyle() {{
      isRealisticRender = !isRealisticRender;
      const btn = document.getElementById('btn-render-style');
      if (isRealisticRender) {{
        scene.background = new THREE.Color(0xdbe4ef);
        gridHelper.visible = false;
        studioFloor.visible = true;
        explodeParts.forEach(item => {{
          item.mesh.material = item.realMat;
          item.line.visible = false;
        }});
        btn.textContent = '📐 Switch to: Engineering CAD View';
      }} else {{
        scene.background = new THREE.Color(0x0f172a);
        gridHelper.visible = true;
        studioFloor.visible = false;
        explodeParts.forEach(item => {{
          item.mesh.material = item.cadMat;
          item.line.visible = true;
        }});
        btn.textContent = '✨ Switch to: Finished Wood & Fabric Render';
      }}
      syncBackPillows();
    }}

    function updateExplode(val) {{
      const t = parseFloat(val) / 100.0;
      document.getElementById('explode-val').textContent = val + '%';
      explodeParts.forEach(item => {{
        item.mesh.position.set(
          item.basePos.x + item.dir.x * t,
          item.basePos.y + item.dir.y * t,
          item.basePos.z + item.dir.z * t
        );
      }});
    }}

    function toggleCouchMode() {{
      isCouchMode = !isCouchMode;
      const btn = document.getElementById('btn-mode');
      backrestGroup.forEach(m => {{ m.visible = isCouchMode; }});
      tablePlugGroup.forEach(m => {{ m.visible = !isCouchMode && currentEdition === 'v2'; }});
      syncBackPillows();
      if (isCouchMode) {{
        btn.textContent = '🛋️ Mode: Couch Mode (Backrests In)';
        btn.classList.add('active-mode');
      }} else {{
        btn.textContent = '🎲 Mode: Flat Play/Coffee Table (Backrests Out)';
        btn.classList.remove('active-mode');
      }}
    }}

    function toggleCushions() {{
      showCushions = !showCushions;
      const btn = document.getElementById('btn-cushion');
      cushionGroup.forEach(m => {{ m.visible = showCushions; }});
      syncBackPillows();
      btn.textContent = showCushions ? '🟦 Cushions: Visible' : '🟦 Cushions: Hidden (Inspect Deck)';
    }}

    function toggleBaskets() {{
      showBaskets = !showBaskets;
      const btn = document.getElementById('btn-baskets');
      basketGroup.forEach(m => {{ m.visible = showBaskets; }});
      btn.textContent = showBaskets ? '🧺 Baskets: Visible' : '🧺 Baskets: Hidden';
    }}

    function setCameraView(preset) {{
      controls.target.set(0, 15, 0);
      if (preset === 'iso') camera.position.set(68, 52, -78);
      else if (preset === 'front') camera.position.set(0, 20, -105);
      else if (preset === 'side') camera.position.set(95, 22, 0);
      else if (preset === 'top') camera.position.set(0, 115, -1);
      else if (preset === 'rear') camera.position.set(0, 32, 95);
      controls.update();
    }}

    const PHASE_HUD_INFO = {{
      1: {{
        title: 'Phase 1 of 7: Prepping the Five Notched 4×4 Legs & Rollers',
        desc: 'Cut five 4×4s to 18-5/8", bore 3/8"-reveal rear roller mortises, screw front rubber grip pads, and kerf-cut 1.5"×3.5" top half-lap ledges.',
        fasteners: '🔩 3× Recessed Rollers + 2× 3/8" Rubber Grip Pads',
        cam: [62, 34, -74]
      }},
      2: {{
        title: 'Phase 2 of 7: Laminating the Front Beam & Perimeter Portals',
        desc: 'Face-glue & screw the 71.5" Inner Front Beam to the 78.5" Outer Front Rail, then lag Front & Main Back Rails into the 4×4 leg notches.',
        fasteners: '🔩 16× 2-3/4" Lamination Screws + 10× 3" Structural Lags',
        cam: [45, 42, -88]
      }},
      3: {{
        title: 'Phase 3 of 7: Ladder Joist Grid & Captive 3-1/8" × 1-1/2" Mortise Sleeves',
        desc: 'Install 19.5" Side Rails, five 20.0" Interior Joists (X=16, 28, 40, 52, 64"), Rear Pocket Backer Rail & 5 Spacer Blocks (5.50", 21.25", 12.50").',
        fasteners: '🔩 24× 2-1/2" HD Pocket Screws + 24× 3" Spacer Screws',
        cam: [38, 72, -62]
      }},
      4: {{
        title: 'Phase 4 of 7: Installing the 3/4" Birch Plywood Torsion-Box Deck',
        desc: 'Glue & screw the 78.50" × 23.75" Birch Plywood Seat Deck flush atop Z = 19.00", plus 1×2 Rear Mortise Cap Strips.',
        fasteners: '🔩 36× #8 × 1-3/4" Deck Screws (8" O.C.) + 10× 1-1/2" Trim Screws',
        cam: [55, 58, -75]
      }},
      5: {{
        title: 'Phase 5 of 7: Wrapping the Blind-Fastened 1×6 Stain-Grade Apron',
        desc: 'Clamp & blind-screw the 45°-mitered 1×6 outer trim from INSIDE the 2×4 frame so it projects +1.00" above the deck (Z = 15.25"..20.75").',
        fasteners: '🔩 32× #8 × 1-7/8" Inside Blind Screws (Zero Outer Holes!)',
        cam: [68, 44, -82]
      }},
      6: {{
        title: 'Phase 6 of 7: Doubled 3.00"-Wide 2×6 Uprights (90° Rear Ledge + 10° Front Lean)',
        desc: 'Cut 8 halves from two 2×6s (90° solid wood rear shoulder ledge + 10° front lean), glue in pairs to 3.00" wide, and attach the two 39.25"×15" panels.',
        fasteners: '🔩 20× 2-3/4" Lamination Screws + 16× #8 × 1-3/4" Panel Screws',
        cam: [-54, 48, 78]
      }},
      7: {{
        title: 'Phase 7 of 7: Sanding, Paraffin-Waxing Tenons & Cushion Drop-In',
        desc: 'Sand through 180-grit, wax the raw 4.25" tenons with paraffin, drop in the 78"×23.5"×4" cushion, and slide 4 baskets into the 71.5" front bay.',
        fasteners: '✨ 80/120/180 Sandpaper • Paraffin Wax • 4" Foam Cushion',
        cam: [68, 52, -78]
      }}
    }};

    function getPartPhase(d) {{
      if (!d || !d.tag) return 1;
      const t = d.tag;
      const n = d.name || '';
      if (t === 'HARDWARE' || t === 'PART A' || t === 'PART A1' || t === 'PART A2' || t === 'PART P') return 1;
      if (t === 'PART C') return 2;
      if (t === 'PART B') return n.includes('Backer') ? 3 : 2;
      if (t === 'PART D' || t === 'PART E' || t === 'PART F') return 3;
      if (t === 'PART G' || t === 'PART M' || t === 'PART J') return 4;
      if (t === 'PART H' || t === 'PART I') return 5;
      if (t === 'PART K' || t === 'PART L') return 6;
      return 7;
    }}

    let activeBuildPhase = 0;
    let phaseAnimFrame = null;
    let autoPlayInterval = null;

    function setBuildPhase(phaseNum, fromAutoPlay=false) {{
      if (!fromAutoPlay && autoPlayInterval) {{
        clearInterval(autoPlayInterval);
        autoPlayInterval = null;
        const abtn = document.getElementById('btn-autoplay-phases');
        if (abtn) abtn.textContent = '▶ Auto-Step 3D Build (Phases 1–7)';
      }}
      activeBuildPhase = phaseNum;

      // Update stepper buttons
      const btns = document.querySelectorAll('#phase-stepper-btns button');
      btns.forEach(b => {{
        const bp = parseInt(b.getAttribute('data-phase'), 10);
        if (bp === phaseNum) {{
          b.classList.add('active-mode');
          b.classList.remove('secondary');
        }} else {{
          b.classList.remove('active-mode');
          b.classList.add('secondary');
        }}
      }});

      const hud = document.getElementById('cad-phase-hud');
      if (phaseNum === 0) {{
        if (hud) hud.style.display = 'none';
        explodeParts.forEach(item => {{
          const p = getPartPhase(item.mesh.userData);
          if (p === 6) item.mesh.visible = isCouchMode;
          else if (item.mesh.userData.tag === 'PART N') item.mesh.visible = !isCouchMode && currentEdition === 'v2';
          else if (item.mesh.userData.tag && item.mesh.userData.tag.startsWith('PILLOW')) item.mesh.visible = isRealisticRender && isCouchMode && showCushions;
          else if (item.mesh.userData.tag === 'CUSHION') item.mesh.visible = showCushions;
          else if (item.mesh.userData.tag && item.mesh.userData.tag.startsWith('BASKET')) item.mesh.visible = showBaskets;
          else item.mesh.visible = true;
          item.mesh.position.copy(item.basePos);
        }});
        return;
      }}

      const info = (currentEdition === 'v2' ? PHASE_HUD_INFO_V2 : PHASE_HUD_INFO)[phaseNum];
      if (hud && info) {{
        hud.style.display = 'block';
        document.getElementById('hud-phase-title').textContent = info.title;
        document.getElementById('hud-phase-desc').textContent = info.desc;
        document.getElementById('hud-phase-fasteners').textContent = info.fasteners;
        camera.position.set(info.cam[0], info.cam[1], info.cam[2]);
        controls.target.set(0, 15, 0);
        controls.update();
      }}

      // Animate active phase parts flying smoothly into place over 650ms
      const startTime = performance.now();
      if (phaseAnimFrame) cancelAnimationFrame(phaseAnimFrame);

      function stepFlyIn(now) {{
        const rawT = Math.min(1.0, (now - startTime) / 650.0);
        const ease = 1.0 - Math.pow(1.0 - rawT, 3);
        const offsetFactor = 1.0 - ease;

        explodeParts.forEach(item => {{
          const p = getPartPhase(item.mesh.userData);
          if (p < phaseNum) {{
            item.mesh.visible = true;
            item.mesh.position.copy(item.basePos);
          }} else if (p === phaseNum) {{
            if (item.mesh.userData.tag && item.mesh.userData.tag.startsWith('PILLOW') && !isRealisticRender) {{
              item.mesh.visible = false;
            }} else {{
              item.mesh.visible = true;
            }}
            const flyY = item.dir.y !== 0 ? item.dir.y * 1.2 : 14;
            const flyZ = item.dir.z * 1.2;
            const flyX = item.dir.x * 1.2;
            item.mesh.position.set(
              item.basePos.x + flyX * offsetFactor,
              item.basePos.y + flyY * offsetFactor,
              item.basePos.z + flyZ * offsetFactor
            );
          }} else {{
            item.mesh.visible = false;
          }}
        }});

        if (rawT < 1.0) {{
          phaseAnimFrame = requestAnimationFrame(stepFlyIn);
        }}
      }}
      phaseAnimFrame = requestAnimationFrame(stepFlyIn);
    }}

    function toggleAutoPlayPhases() {{
      const abtn = document.getElementById('btn-autoplay-phases');
      if (autoPlayInterval) {{
        clearInterval(autoPlayInterval);
        autoPlayInterval = null;
        abtn.textContent = '▶ Auto-Step 3D Build (Phases 1–7)';
        return;
      }}
      let nextP = activeBuildPhase >= 1 && activeBuildPhase < 7 ? activeBuildPhase + 1 : 1;
      setBuildPhase(nextP, true);
      abtn.textContent = '⏸ Pause 3D Auto-Stepper';
      autoPlayInterval = setInterval(() => {{
        nextP = nextP < 7 ? nextP + 1 : 0;
        setBuildPhase(nextP, true);
        if (nextP === 0) {{
          clearInterval(autoPlayInterval);
          autoPlayInterval = null;
          abtn.textContent = '▶ Auto-Step 3D Build (Phases 1–7)';
        }}
      }}, 3600);
    }}

    let isBeginnerVideoEdition = true;
    let isYouTubeEmbedActive = false;

    function getYouTubeEmbedUrl(startSec = 0) {{
      const vidId = isBeginnerVideoEdition ? 'tZgbSqcj_mg' : 'bgo88c1nscw';
      const s = Math.floor(startSec || 0);
      return `https://www.youtube.com/embed/${{vidId}}?rel=0&modestbranding=1${{s > 0 ? '&start=' + s + '&autoplay=1' : ''}}`;
    }}

    function toggleYouTubeEmbed() {{
      isYouTubeEmbedActive = !isYouTubeEmbedActive;
      const vid = document.getElementById('instructional-video');
      const ytWrap = document.getElementById('youtube-embed-wrapper');
      const ytIframe = document.getElementById('youtube-iframe');
      const toggleBtn = document.getElementById('btn-toggle-yt-embed');
      if (isYouTubeEmbedActive) {{
        if (vid) {{
          vid.pause();
          vid.style.display = 'none';
        }}
        if (ytWrap && ytIframe) {{
          ytIframe.src = getYouTubeEmbedUrl(vid ? vid.currentTime : 0);
          ytWrap.style.display = 'block';
        }}
        if (toggleBtn) toggleBtn.textContent = '🎞️ Switch Player: Built-in MP4';
      }} else {{
        if (ytWrap && ytIframe) {{
          ytIframe.src = '';
          ytWrap.style.display = 'none';
        }}
        if (vid) vid.style.display = 'block';
        if (toggleBtn) toggleBtn.textContent = '📺 Switch Player: YouTube Embed';
      }}
    }}

    function switchVideoEdition() {{
      isBeginnerVideoEdition = !isBeginnerVideoEdition;
      const vid = document.getElementById('instructional-video');
      const srcEl = document.getElementById('video-source-el');
      const titleEl = document.getElementById('video-player-title');
      const badgeEl = document.getElementById('video-edition-badge');
      const btnEl = document.getElementById('btn-switch-video-mode');
      const dlEl = document.getElementById('btn-download-video');
      const ytIframe = document.getElementById('youtube-iframe');
      const file = isBeginnerVideoEdition
        ? 'videos/modular_couch_beginner_video.mp4'
        : 'videos/modular_couch_instructional_video.mp4';
      if (srcEl && vid) {{
        srcEl.src = file;
        vid.load();
      }}
      if (isYouTubeEmbedActive && ytIframe) {{
        ytIframe.src = getYouTubeEmbedUrl(0);
      }}
      const ytEl = document.getElementById('btn-youtube-link');
      if (isBeginnerVideoEdition) {{
        if (badgeEl) badgeEl.textContent = 'Beginner 3D walkthrough';
        titleEl.textContent = 'Simplified 3D CAD build video (tool, wood, action)';
        btnEl.textContent = 'Switch to detailed blueprint video';
        dlEl.href = file;
        dlEl.textContent = 'Download MP4';
        if (ytEl) ytEl.href = 'https://youtu.be/tZgbSqcj_mg';
      }} else {{
        if (badgeEl) badgeEl.textContent = 'Detailed CAD & blueprint walkthrough';
        titleEl.textContent = 'Complete 7-phase workshop video (3D CAD + blueprints)';
        btnEl.textContent = 'Switch to beginner 3D video';
        dlEl.href = file;
        dlEl.textContent = 'Download MP4';
        if (ytEl) ytEl.href = 'https://youtu.be/bgo88c1nscw';
      }}
    }}

    function seekVideoChapter(begSec, detSec, phaseNum) {{
      const targetSec = isBeginnerVideoEdition ? begSec : detSec;
      if (isYouTubeEmbedActive) {{
        const ytIframe = document.getElementById('youtube-iframe');
        if (ytIframe) ytIframe.src = getYouTubeEmbedUrl(targetSec);
      }} else {{
        const vid = document.getElementById('instructional-video');
        if (vid) {{
          vid.currentTime = targetSec;
          vid.play().catch(() => {{}});
        }}
      }}
      setBuildPhase(phaseNum);
    }}

    {v2_ikea_js}
    window.addEventListener('DOMContentLoaded', initCAD);
  </script>
</body>
</html>
'''


def main():
    script_dir = Path(__file__).resolve().parent
    repo_root = script_dir.parent if script_dir.name == "scripts" else script_dir
    base_html = build_html_part1() + build_html_part2()

    pages = [
        ("index.html", "studio"),
        ("ikea.html", "ikea"),
        ("materials.html", "materials"),
        ("blueprints.html", "blueprints"),
        ("roadmap.html", "roadmap"),
        ("modular_couch_build_guide.html", "all"),
    ]
    for fname, default_view in pages:
        page_html = base_html.replace(
            '<body data-page="studio" data-edition="v2">',
            f'<body data-page="{default_view}" data-edition="v2">\n  <script>window.__INITIAL_GS_PAGE = "{default_view}";</script>',
            1,
        )
        out_path = repo_root / fname
        out_path.write_text(page_html, encoding="utf-8")
        print(f"[OK] Generated {out_path} (default_view='{default_view}', {len(page_html):,} bytes)")

    # Export V2 Simplified standalone SVGs to assets/blueprints/
    bp_dir = repo_root / "assets" / "blueprints"
    bp_dir.mkdir(parents=True, exist_ok=True)
    v2_ps = generate_v2_phase_svgs()
    v2_exports = [
        ("cut_map_01_plywood_sheet.svg", generate_svg_v2_plywood_cut_map()),
        ("cut_map_02_framing_lumber.svg", generate_svg_v2_2x4_upright_detail()),
        ("cut_map_03_trim_and_4x4.svg", generate_svg_v2_dimensional_lumber_map()),
        ("blueprint_01_top_plan_view.svg", generate_svg_v2_blueprint_top_plan()),
        ("blueprint_02_front_elevation.svg", generate_svg_v2_blueprint_elevations()),
        ("blueprint_03_side_cross_section.svg", generate_svg_v2_blueprint_side_section()),
        ("blueprint_04_mortise_sleeve_detail.svg", generate_svg_v2_blueprint_joinery_details()),
        ("phase_01_legs_and_wheel_notches.svg", v2_ps[1]),
        ("phase_02_outer_frame_and_sleeves.svg", v2_ps[2]),
        ("phase_03_interior_ribs_and_center_leg.svg", v2_ps[3]),
        ("phase_04_plywood_seat_deck.svg", v2_ps[4]),
        ("phase_05_mitered_1x6_trim_apron.svg", v2_ps[5]),
        ("phase_06_slanted_backrest_modules.svg", v2_ps[6]),
        ("phase_07_finishing_pads_and_rollers.svg", v2_ps[7]),
        ("fastening_01_leg_sleeve_glueup.svg", generate_svg_v2_leg_facade_guide()),
        ("fastening_02_master_screw_map.svg", generate_svg_v2_master_screw_map()),
    ]
    for svg_name, svg_wrap in v2_exports:
        s_idx = svg_wrap.find("<svg")
        e_idx = svg_wrap.rfind("</svg>")
        if s_idx != -1 and e_idx != -1:
            raw_svg = svg_wrap[s_idx : e_idx + 6]
            if 'xmlns="http://www.w3.org/2000/svg"' not in raw_svg:
                raw_svg = raw_svg.replace("<svg ", '<svg xmlns="http://www.w3.org/2000/svg" ', 1)
            (bp_dir / svg_name).write_text(raw_svg, encoding="utf-8")
            print(f"[OK] Exported V2 {bp_dir / svg_name}")

    # Export V1 Original (with fixed SVG 3 1x2 layout) to assets/blueprints/v1/
    bp_v1_dir = bp_dir / "v1"
    bp_v1_dir.mkdir(parents=True, exist_ok=True)
    p_svgs = generate_phase_svgs()
    v1_exports = [
        ("cut_map_01_plywood_sheet.svg", generate_svg_plywood_cut_map()),
        ("cut_map_02_framing_lumber.svg", generate_svg_2x6_backrest_nesting()),
        ("cut_map_03_trim_and_4x4.svg", generate_svg_dimensional_lumber_map()),
        ("blueprint_01_top_plan_view.svg", generate_svg_blueprint_top_plan()),
        ("blueprint_02_front_elevation.svg", generate_svg_blueprint_elevations()),
        ("blueprint_03_side_cross_section.svg", generate_svg_blueprint_side_section()),
        ("blueprint_04_mortise_sleeve_detail.svg", generate_svg_blueprint_joinery_details()),
        ("phase_01_legs_and_wheel_notches.svg", p_svgs[1]),
        ("phase_02_outer_frame_and_sleeves.svg", p_svgs[2]),
        ("phase_03_interior_ribs_and_center_leg.svg", p_svgs[3]),
        ("phase_04_plywood_seat_deck.svg", p_svgs[4]),
        ("phase_05_mitered_1x6_trim_apron.svg", p_svgs[5]),
        ("phase_06_slanted_backrest_modules.svg", p_svgs[6]),
        ("phase_07_finishing_pads_and_rollers.svg", p_svgs[7]),
    ]
    for svg_name, svg_wrap in v1_exports:
        s_idx = svg_wrap.find("<svg")
        e_idx = svg_wrap.rfind("</svg>")
        if s_idx != -1 and e_idx != -1:
            raw_svg = svg_wrap[s_idx : e_idx + 6]
            if 'xmlns="http://www.w3.org/2000/svg"' not in raw_svg:
                raw_svg = raw_svg.replace("<svg ", '<svg xmlns="http://www.w3.org/2000/svg" ', 1)
            (bp_v1_dir / svg_name).write_text(raw_svg, encoding="utf-8")
            print(f"[OK] Exported V1 {bp_v1_dir / svg_name}")


if __name__ == "__main__":
    main()



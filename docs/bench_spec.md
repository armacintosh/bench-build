# Technical Specification & Parametric Blueprint: Heavy-Duty Modular Playroom Couch / Bench / Table (V2 Simplified + V1 Archive)

> **Design Editions:** The interactive website (`index.html`, `materials.html`, `blueprints.html`, `roadmap.html`, `modular_couch_build_guide.html`) ships with an accessible **Before / After Toggle** (`V2 Simplified` default vs. `V1 Original`) powered by `localStorage` (`gs_bench_edition`) and URL param (`?edition=v1` / `?edition=v2`).

## 1. Canonical V2 Simplified Specification (Default)

- **Footprint:** `80.00" L (X) × 29.00" D (Y)` base (`31.91"` at top of `10°` backrest).
- **Ergonomic Seat Height:** **`21.25"`** (`17.25"` deck + standard `78" × 24" × 4"` foam cushion), down from `23.75"` in V1.
- **Under-Bench Storage Bay:** **`71.00" W × 13.00" H`** between wrapped legs (`71.50"` between `2x4` cores; `12.75"` clear under front `1x6` apron; fits 4× standard `15.5"` cube baskets with zero center front post).
- **Lumber Profiles (3 structural SKUs + `1/4"` leg sleeve wrap):**
  - `8× 2x4 × 8 ft` kiln-dried select studs
  - `3× 1x6 × 8 ft` stain-grade select pine / poplar / oak
  - `1× 3/4" × 4' × 8'` cabinet-grade Birch plywood
  - `3× 1/4" × 4" × 8 ft` (or `7× 4 ft`) stain-grade hardwood craft boards (oak / poplar / maple) for **20× Part P** 4-sided leg box-sleeves
- **Fasteners (2 boxes — down from 5):**
  - `#10 × 2-1/2"` structural framing screws (T-25)
  - `#8 × 1-3/4"` flat/trim-head wood screws
- **Specialty Tools Eliminated:** No chisel/mallet, no Forstner bit / plunge router, no pocket-hole jig, no long taper rips, and no `45°` miters.

### 1.1 V2 Z-Axis Stackup
| Feature | Z-Start (`in`) | Z-End (`in`) | Height (`in`) | Notes |
| :--- | :--- | :--- | :--- | :--- |
| **Pads (Front) & Bolt-On Rollers (Rear)** | `0.000` | `0.375` | `0.375` | Front `3.5"×3.0"×3/8"` rubber pads; rear inner-face fixed plate/side rollers (`150+ lb` rated) |
| **5× 2-Ply Laminated `2x4` Legs (`A1/A2`) + Sleeves (`P`)** | `0.375` | `16.500` | `16.125` | `A1`: `16-1/8"`; `A2`: `12-5/8"` (factory-square ledge @ `Z=13.00"`); **`20× 12-3/8"` `1/4"×3.5"` 4-sided hardwood box-sleeves (`Part P`)** wrap all 5 legs into clean `4.00"×3.50"` posts (zero rip cuts!); `20°` bottom-back bevel cut across rear 3 `A2` plies + sleeves |
| **Unobstructed Basket Bay** | `0.000` | `13.000` | `13.000` | Clear span `X = 4.50..75.50"` (`71.00"` between wrapped legs; `12.75"` clear under front `1x6` apron) |
| **Coplanar `2x4` Frame (`B1, B2, C, D, E`)** | `13.000` | `16.500` | `3.500` | 4 joists (`E`, `20.00"`) @ `X = 16.5, 32.0, 48.0, 63.5"` (clear of `Leg_BC` @ `X = 38.25..41.75"`) |
| **Raised Rear Slot Channel (`B3, F`)** | `13.750` | `17.250` | `3.500` | Raised `+0.75"` flush with deck (deletes all `1x2` caps `J & M`); 4 slots = `1-5/8" (L-R) × 1-1/2" (F-B)` |
| **`3/4"` Birch Plywood Deck (`G`)** | `16.500` | `17.250` | `0.750` | `78.50" × 24.50"` full coverage over `B2` (`Y = 0.75..25.25"`) |
| **Un-Ripped `1x6` Front/Side Aprons (`H1, I`)** | `12.750` | `18.250` | `5.500` | Straight `90°` butt-overlap ends; `+1.00"` recessed cushion tray lip |
| **Un-Ripped `1x6` Rear Apron (`H2`)** | `11.750` | `17.250` | `5.500` | `78.50"` tucked between sides, flush @ `Z=17.25"` for backrest shoulder ledges |
| **Seat Cushion** | `17.250` | `21.250` | `4.000` | Standard `78.00" × 24.00" × 4.00"` foam cushion |
| **4× Single-Ply `2x4` Uprights (`K`)** | `13.750` | `35.469` | `21.719` | `22.00"` blanks from `2x4 #8`, both long factory edges uncut at `10.0°` tilt, `2.11"` horizontal rear shoulder ledge |
| **2× Backrest Panels (`L`)** | `20.70` | `35.47` | `15.00` (sloped) | `39.25" × 15.00" × 0.75"` Birch ply mounted `3.50"` above deck |
| **4× Table-Mode Slot Plugs (`N`)** | `13.750` | `17.250` | `3.500` | `1.56" × 1.44" × 3.50"` offcuts from `2x4 #8` tail, flush @ `Z=17.25"` when backrests are removed |

### 1.2 V2 Exact Coordinate Bounding Boxes (`0.000 in³` Overlap Verified)
- **Front Legs (`Leg_FL` `X=[0.75,4.25]`, `Leg_FR` `X=[75.75,79.25]`):**
  - `Part A2`: `Y=[0.75, 2.25]`, `Z=[0.375, 13.00]`
  - `Part A1`: `Y=[2.25, 3.75]`, `Z=[0.375, 16.50]`
- **Rear Legs (`Leg_BL` `X=[0.75,4.25]`, `Leg_BC` `X=[38.25,41.75]`, `Leg_BR` `X=[75.75,79.25]`):**
  - `Part A1`: `Y=[22.25, 23.75]`, `Z=[0.375, 16.50]`
  - `Part A2`: `Y=[23.75, 25.25]`, `Z=[0.375, 13.00]` (with `20°` bottom-back chamfer `Y=[24.50..25.25], Z=[0.375..0.675]`)
- **Rear Spacers (`Y=[25.25, 26.75]`, `Z=[13.75, 17.25]`):**
  - `Spacer 1`: `X=[0.75, 7.75]` (`7.00"`) → **Slot 1**: `X=[7.75, 9.375]` (`1.625"`)
  - `Spacer 2`: `X=[9.375, 32.125]` (`22.75"`) → **Slot 2**: `X=[32.125, 33.75]` (`1.625"`)
  - `Spacer 3`: `X=[33.75, 46.25]` (`12.50"`) → **Slot 3**: `X=[46.25, 47.875]` (`1.625"`)
  - `Spacer 4`: `X=[47.875, 70.625]` (`22.75"`) → **Slot 4**: `X=[70.625, 72.25]` (`1.625"`)
  - `Spacer 5`: `X=[72.25, 79.25]` (`7.00"`)
- **Backrest Uprights (`Part K`, `1.50"` thick along `X`):** `X = 7.8125, 32.1875, 46.3125, 70.6875`.
  - Y–Z polygon: `(25.250, 13.750) → (26.690, 13.750) → (26.690, 17.250) → (28.804, 17.250) → (31.909, 34.861) → (28.462, 35.469) → (25.250, 17.250)`.

### 1.3 V2 Stock Cut Packing (`<= 96.00"` with `0.125"` kerfs)
- `2x4 #1`: `B1 (78.50") + 2× F (7.00")` = `92.750"` (spare `3.250"`)
- `2x4 #2`: `B2 (78.50") + A2 #1 (12.625")` = `91.250"` (spare `4.750"`)
- `2x4 #3`: `B3 (78.50") + A2 #2 (12.625")` = `91.250"` (spare `4.750"`)
- `2x4 #4`: `C (71.50") + D #1 (18.50")` = `90.125"` (spare `5.875"`)
- `2x4 #5`: `4× E (20.00") + F Ctr (12.50")` = `93.000"` (spare `3.000"`)
- `2x4 #6`: `4× A1 (16.125") + 2× A2 (12.625")` = `90.375"` (spare `5.625"`)
- `2x4 #7`: `A1 #5 (16.125") + A2 #5 (12.625") + D #2 (18.50") + 2× F Mid (22.75")` = `93.250"` (spare `2.750"`)
- `2x4 #8`: `4× K (22.00") + 4× N Plugs (1.56")` = `95.115"` (spare `0.885"`)
- `1x6 #1`: `H1 (80.00")` | `1x6 #2`: `H2 (78.50")` | `1x6 #3`: `2× I (28.25")` = `56.625"`
- `1/4"×4" Craft #1–#3 (96" each, or 7× 48")`: `20× Part P (12.375")` → `7 + 7 + 6` = `87.375"`, `87.375"`, `74.875"` used per `96"` board (`0.125"` kerfs)
- `3/4" Birch Ply (48"×96")`: `G (78.50"×24.50")` + `2× L (39.25"×15.00")`

### 1.4 V2 Fastening Schedule & 4-Sided Leg-Sleeve Assembly (`#2 Robertson`)
- **4-Sided `1/4"` Leg Facade (`Part P`, 20 pcs @ `12-3/8"`, zero rips, zero screws):**
  - Align all 4 sleeves **flush with the bottom** of each `3.50" (X) × 3.00" (Y)` 2-ply leg (leaves a `1/4"` gap below the `Z=13.00"` shoulder ledge so the `1×6` aprons seat at `Z=12.75"`).
  - **Stage 1 — Front & Back FIRST:** Glue `0.25"` pieces onto the `3.50"` front/back faces (`0.25" + 3.00" + 0.25" = 3.50"` total depth).
  - **Stage 2 — Left & Right SECOND:** Glue `0.25"` pieces onto the `3.00"` seam faces + Front/Back edges, wrap 3 tight bands of painter's tape, clamp `2` L–R + `2` F–B for `30–45 min`, and wipe squeeze-out immediately.
  - Once dry, bevel the 3 rear legs `20°` across `A2` + sleeves in one pass; screw `2"` anti-skid pads into the front `2×4` cores (sleeves float `~5/16"` off floor) and bolt vertical side-mount rollers onto inner rear sleeves.
- **Box 1 — `#10 × 2-1/2"` Flat-Head Wood Screws (`93 / 100` used, `7` spare):**
  - P1 Legs (`A1 → A2`): `20` (`4`/leg, `2×2` grid @ `Z=3", 10"`).
  - P2 Joists (`C → E`, `B2 → E`): `16` (`2`/end before `B1` & `F` cover heads).
  - P2 Front Beam (`C → B1` staggered W-pattern from inside): `10`.
  - P2 Main Rails to 5 Legs (`A1 → B1/B2`): `15` (`3`/leg).
  - P3 Side Rails (`D → Legs`, pre-drilled `45°` toe-screws): `8` (`2`/end × `4`).
  - P3 Raised Spacers (`F → B2`): `12` (`2+3+2+3+2`).
  - P3 Backer Rail (`B3 → F`): `12` (`2+3+2+3+2`).
- **Box 2 — `#8 × 1-3/4"` Black Flat-Head Wood Screws (`92 / 100` used, `8` spare):**
  - P3 Table-Plug Slot Stops (4 slots, driven into `B2` exposed bottom `3/4"` strip before `H2`, `3/4"` protruding under slot): `8`.
  - P4 Seat Deck (`G → Frame`): `36` (`9` front, `9` rear, `6` sides, `12` joists).
  - P5 `1×6` Outer Aprons (pre-drill & countersink `1/8"`, fill heads): `36` (`H2=10, I=14, H1=12`).
  - P6 Backrest Panels (`L → K`, pre-drill centered on `1.50"` edge, countersink & fill): `12` (`3`/upright × `4`).

---

## 2. Legacy V1 Original Differences (Archived in Toggle & `assets/blueprints/v1/`)
The original V1 design is retained inside the website's **Before / After Toggle** (`?edition=v1`) and standalone SVGs under `assets/blueprints/v1/` for direct comparison:
- Used notched `4x4` posts (`18-5/8"`), end-grain mortised rollers, a pocket-holed 5-joist grid (where Joist #3 at `X=40"` conflicted with `Leg_BC`), `1x2` cap strips (`Parts J & M`), `45°`-mitered blind-screwed `1x6` aprons (requiring an undocumented 1" rip on the rear apron), and 8 glue-laminated `2x6` backrest halves.
- V1's `SVG 3` (`cut_map_03_trim_and_4x4.svg`) has been corrected to show the true `66.00"` total length of `Part M` split across both `1x2 × 8 ft` boards.

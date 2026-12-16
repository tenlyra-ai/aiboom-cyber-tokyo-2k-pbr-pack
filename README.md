# 50 Seamless 2K Cyber-Tokyo Rain & Neon PBR Materials (CC0 Free Pack)

![Cyber-Tokyo 2K PBR Pack Hero](cover_1920x1080.png)

> **Free CC0 pack by aiboom.ai — generate your own custom 2K textures in 10 seconds with the free aiboom AI Studio plugin (45 free credits on sign-in, $9/mo Wholesale Club — 60–80% cheaper than Higgsfield & Runway, 100% auto-refund).**

A production-ready, **100% CC0 Public Domain** library of **50 seamless tileable 2K (`2048×2048`) PBR materials** (`150` lossless PNG maps total) crafted for night-rain Tokyo streets, cyberpunk alleys, urban architecture, racing games, and cinematic 3D environments.

- **License:** `CC0-1.0` Public Domain — free for personal, indie, studio, and commercial projects with zero attribution required.
- **Resolution:** `2048×2048` lossless PNG (`50 × Albedo` sRGB + `50 × Tangent-Space Normal (+Y OpenGL)` + `50 × Wetness-Calibrated Roughness` linear grayscale).
- **Tileability:** Illumination-flattened & phase-aligned minimum-error seam tiling across all 50 materials.
- **Zero Text / Zero Watermarks / Zero Copyrighted Brands:** Ready to ship directly in commercial games and renders.

---

## Full 50-Material Contact Sheet

![All 50 Materials Contact Sheet](contact_sheet_2560x1440.jpg)


---

## Download (`v1.0.0` Releases)

Download the pre-packaged archives directly from **[GitHub Release `v1.0.0`](https://github.com/tenlyra-ai/aiboom-cyber-tokyo-2k-pbr-pack/releases/tag/v1.0.0)**:

| File | Size | What's Included |
|------|-----:|-----------------|
| **[`aiboom_cyber_tokyo_pbr-1.0.0.zip`](https://github.com/tenlyra-ai/aiboom-cyber-tokyo-2k-pbr-pack/releases/download/v1.0.0/aiboom_cyber_tokyo_pbr-1.0.0.zip)** | `15 KB` | Validated **Blender 4.2+ / 5.x Extension** — downloads and registers all 50 materials into Blender's Asset Browser in 1 click |
| **[`aiboom-cyber-tokyo-2k-pbr-blender-unity-unreal-setup-v1.0.0.zip`](https://github.com/tenlyra-ai/aiboom-cyber-tokyo-2k-pbr-pack/releases/download/v1.0.0/aiboom-cyber-tokyo-2k-pbr-blender-unity-unreal-setup-v1.0.0.zip)** | `10.1 MB` | Native `cyber_tokyo_2k_pbr.blend` (50 marked Principled BSDF Assets + previews + `blender_assets.cats.txt` + `blender_manifest.toml`), Unity `package.json` + 1-click URP/HDRP Material Builder, and UE5 Python auto-importer |
| **[`aiboom-cyber-tokyo-2k-pbr-01_Wet_Asphalt_Roads-v1.0.0.zip`](https://github.com/tenlyra-ai/aiboom-cyber-tokyo-2k-pbr-pack/releases/download/v1.0.0/aiboom-cyber-tokyo-2k-pbr-01_Wet_Asphalt_Roads-v1.0.0.zip)** | `205.0 MB` | Category 01 · Wet Asphalt & Roads (10 materials · 30 lossless 2K PNGs) |
| **[`aiboom-cyber-tokyo-2k-pbr-02_Concrete_Walls_Alleys-v1.0.0.zip`](https://github.com/tenlyra-ai/aiboom-cyber-tokyo-2k-pbr-pack/releases/download/v1.0.0/aiboom-cyber-tokyo-2k-pbr-02_Concrete_Walls_Alleys-v1.0.0.zip)** | `190.2 MB` | Category 02 · Concrete Walls & Alleys (10 materials · 30 lossless 2K PNGs) |
| **[`aiboom-cyber-tokyo-2k-pbr-03_Neon_Glass_Signage-v1.0.0.zip`](https://github.com/tenlyra-ai/aiboom-cyber-tokyo-2k-pbr-pack/releases/download/v1.0.0/aiboom-cyber-tokyo-2k-pbr-03_Neon_Glass_Signage-v1.0.0.zip)** | `142.1 MB` | Category 03 · Neon Glass & Facades (10 materials · 30 lossless 2K PNGs) |
| **[`aiboom-cyber-tokyo-2k-pbr-04_Metal_Shutters_Industrial-v1.0.0.zip`](https://github.com/tenlyra-ai/aiboom-cyber-tokyo-2k-pbr-pack/releases/download/v1.0.0/aiboom-cyber-tokyo-2k-pbr-04_Metal_Shutters_Industrial-v1.0.0.zip)** | `155.1 MB` | Category 04 · Metal Shutters & Industrial (10 materials · 30 lossless 2K PNGs) |
| **[`aiboom-cyber-tokyo-2k-pbr-05_Roof_Tiles_Wood_Detail-v1.0.0.zip`](https://github.com/tenlyra-ai/aiboom-cyber-tokyo-2k-pbr-pack/releases/download/v1.0.0/aiboom-cyber-tokyo-2k-pbr-05_Roof_Tiles_Wood_Detail-v1.0.0.zip)** | `184.1 MB` | Category 05 · Roof Tiles, Wood & Tokyo Details (10 materials · 30 lossless 2K PNGs) |

---

## Quick Start by Engine

### Blender 4.2 / 5.x (Asset Browser)
- **Option A (1-Click Extension):** Install `aiboom_cyber_tokyo_pbr-1.0.0.zip` via *Edit → Preferences → Get Extensions → Install from Disk*, then click **Download 50 2K Materials (CC0)** in the `aiboom PBR` N-panel.
- **Option B (Manual Offline):** Download `aiboom-cyber-tokyo-2k-pbr-blender-unity-unreal-setup-v1.0.0.zip` + the category ZIPs you need, unzip them into one folder, and add that folder under **Edit → Preferences → File Paths → Asset Libraries**.

### Unity 6 / Unity 2021.3+ (URP / HDRP / Built-In)
1. Extract the setup ZIP + desired category ZIPs into `Assets/AiboomCyberTokyoPBR/` (or install via Package Manager using `package.json`).
2. In the Unity menu bar, run **`Tools → aiboom → Cyber-Tokyo PBR → Generate All 50 Materials`**.
3. The script configures Normal Map import flags and builds all 50 ready-to-use materials in `Assets/AiboomCyberTokyoPBR/Materials/`.

### Unreal Engine 5 / Fab
1. Extract the setup ZIP + category ZIPs into one folder.
2. Either drag `textures/` into your Content Browser (enable **Flip Green Channel** on `*_normal.png` for DirectX normals and uncheck **sRGB** on `*_roughness.png`), OR run `unreal_import_cyber_tokyo_pbr.py` via **Tools → Execute Python Script** to import and wire all 50 PBR Materials automatically.

### Three.js / WebGL / Godot
- Normal maps follow standard **OpenGL (`+Y` up)** tangent space — ready out of the box for Three.js `MeshStandardMaterial`, Babylon.js, and Godot 4 `StandardMaterial3D`!
- Set `albedo.colorSpace = THREE.SRGBColorSpace` and keep `normal` & `roughness` in linear color space with `RepeatWrapping`.

---

## Material Catalog (50 Materials · 150 Maps)

### 01 · Wet Asphalt & Roads (10)

| # | Material | Slug | Metallic | Roughness Range | Maps |
|--:|----------|------|---------:|-----------------|------|
| 01 | **Wet Tokyo Asphalt** | `wet_tokyo_asphalt` | `0.00` | `0.16–0.58` | Albedo · Normal · Roughness |
| 02 | **Crosswalk Stripes Rain** | `crosswalk_stripes_rain` | `0.00` | `0.18–0.62` | Albedo · Normal · Roughness |
| 03 | **Manhole Grate Asphalt** | `manhole_grate_asphalt` | `0.35` | `0.22–0.68` | Albedo · Normal · Roughness |
| 04 | **Cracked Alley Tarmac** | `cracked_alley_tarmac` | `0.00` | `0.22–0.72` | Albedo · Normal · Roughness |
| 05 | **Neon Puddle Bitumen** | `neon_puddle_bitumen` | `0.00` | `0.06–0.52` | Albedo · Normal · Roughness |
| 06 | **Cobblestone Wet Lane** | `cobblestone_wet_lane` | `0.00` | `0.18–0.65` | Albedo · Normal · Roughness |
| 07 | **Painted Yellow Curb Line** | `painted_yellow_curb_line` | `0.00` | `0.20–0.64` | Albedo · Normal · Roughness |
| 08 | **Concrete Road Seam** | `concrete_road_seam` | `0.00` | `0.24–0.70` | Albedo · Normal · Roughness |
| 09 | **Wet Gravel Shoulder** | `wet_gravel_shoulder` | `0.00` | `0.28–0.78` | Albedo · Normal · Roughness |
| 10 | **Storm Drain Channel** | `storm_drain_channel` | `0.45` | `0.20–0.68` | Albedo · Normal · Roughness |

### 02 · Concrete Walls & Alleys (10)

| # | Material | Slug | Metallic | Roughness Range | Maps |
|--:|----------|------|---------:|-----------------|------|
| 11 | **Brutalist Rain Concrete** | `brutalist_rain_concrete` | `0.00` | `0.38–0.82` | Albedo · Normal · Roughness |
| 12 | **Tiled Subway Wall** | `tiled_subway_wall` | `0.00` | `0.14–0.55` | Albedo · Normal · Roughness |
| 13 | **Mossy Retaining Wall** | `mossy_retaining_wall` | `0.00` | `0.42–0.90` | Albedo · Normal · Roughness |
| 14 | **Weathered Plaster Alley** | `weathered_plaster_alley` | `0.00` | `0.45–0.88` | Albedo · Normal · Roughness |
| 15 | **Warning Stripe Concrete** | `warning_stripe_concrete` | `0.00` | `0.34–0.78` | Albedo · Normal · Roughness |
| 16 | **Damp Brick Overpass** | `damp_brick_overpass` | `0.00` | `0.36–0.84` | Albedo · Normal · Roughness |
| 17 | **Ribbed Acoustic Concrete** | `ribbed_acoustic_concrete` | `0.00` | `0.40–0.85` | Albedo · Normal · Roughness |
| 18 | **Stained Tunnel Tile** | `stained_tunnel_tile` | `0.00` | `0.22–0.68` | Albedo · Normal · Roughness |
| 19 | **Concrete Block Wall** | `concrete_block_wall` | `0.00` | `0.48–0.90` | Albedo · Normal · Roughness |
| 20 | **Elevator Shaft Concrete** | `elevator_shaft_concrete` | `0.00` | `0.42–0.86` | Albedo · Normal · Roughness |

### 03 · Neon Glass & Facades (10)

| # | Material | Slug | Metallic | Roughness Range | Maps |
|--:|----------|------|---------:|-----------------|------|
| 21 | **Frosted Rain Glass** | `frosted_rain_glass` | `0.00` | `0.12–0.45` | Albedo · Normal · Roughness |
| 22 | **Curtain Wall Dark Glass** | `curtain_wall_dark_glass` | `0.25` | `0.05–0.35` | Albedo · Normal · Roughness |
| 23 | **Ribbed Architectural Glass** | `ribbed_architectural_glass` | `0.00` | `0.08–0.38` | Albedo · Normal · Roughness |
| 24 | **Wet Polycarbonate Awning** | `wet_polycarbonate_awning` | `0.00` | `0.12–0.46` | Albedo · Normal · Roughness |
| 25 | **Backlit Acrylic Cyan Magenta** | `backlit_acrylic_cyan_magenta` | `0.15` | `0.10–0.40` | Albedo · Normal · Roughness |
| 26 | **Hexagonal Glass Mosaic** | `hexagonal_glass_mosaic` | `0.10` | `0.08–0.42` | Albedo · Normal · Roughness |
| 27 | **Condensation Window Pane** | `condensation_window_pane` | `0.00` | `0.06–0.48` | Albedo · Normal · Roughness |
| 28 | **Metallic Louver Facade** | `metallic_louver_facade` | `0.80` | `0.18–0.56` | Albedo · Normal · Roughness |
| 29 | **Wet Dark Marble Cladding** | `wet_dark_marble_cladding` | `0.00` | `0.08–0.36` | Albedo · Normal · Roughness |
| 30 | **Glossy Ceramic Storefront** | `glossy_ceramic_storefront` | `0.00` | `0.10–0.44` | Albedo · Normal · Roughness |

### 04 · Metal Shutters & Industrial (10)

| # | Material | Slug | Metallic | Roughness Range | Maps |
|--:|----------|------|---------:|-----------------|------|
| 31 | **Corrugated Shop Shutter** | `corrugated_shop_shutter` | `0.65` | `0.24–0.65` | Albedo · Normal · Roughness |
| 32 | **Diamond Plate Catwalk** | `diamond_plate_catwalk` | `0.85` | `0.20–0.62` | Albedo · Normal · Roughness |
| 33 | **Rusted Ventilation Duct** | `rusted_ventilation_duct` | `0.55` | `0.30–0.82` | Albedo · Normal · Roughness |
| 34 | **Brushed Stainless Elevator** | `brushed_stainless_elevator` | `0.92` | `0.16–0.42` | Albedo · Normal · Roughness |
| 35 | **Riveted Steel Girder** | `riveted_steel_girder` | `0.70` | `0.26–0.74` | Albedo · Normal · Roughness |
| 36 | **Perforated Metal Screen** | `perforated_metal_screen` | `0.82` | `0.22–0.60` | Albedo · Normal · Roughness |
| 37 | **Utility Cabinet Dark Green** | `utility_cabinet_dark_green` | `0.50` | `0.25–0.66` | Albedo · Normal · Roughness |
| 38 | **Weathered Copper Patina** | `weathered_copper_patina` | `0.60` | `0.26–0.76` | Albedo · Normal · Roughness |
| 39 | **Oil Stained Garage Steel** | `oil_stained_garage_steel` | `0.78` | `0.16–0.64` | Albedo · Normal · Roughness |
| 40 | **Galvanized Roof Sheet** | `galvanized_roof_sheet` | `0.82` | `0.22–0.66` | Albedo · Normal · Roughness |

### 05 · Roof Tiles, Wood & Tokyo Details (10)

| # | Material | Slug | Metallic | Roughness Range | Maps |
|--:|----------|------|---------:|-----------------|------|
| 41 | **Wet Kawara Roof Tiles** | `wet_kawara_roof_tiles` | `0.00` | `0.16–0.56` | Albedo · Normal · Roughness |
| 42 | **Charred Yakisugi Cedar** | `charred_yakisugi_cedar` | `0.00` | `0.42–0.88` | Albedo · Normal · Roughness |
| 43 | **Rain Darkened Hinoki Deck** | `rain_darkened_hinoki_deck` | `0.00` | `0.20–0.64` | Albedo · Normal · Roughness |
| 44 | **Bamboo Privacy Fence** | `bamboo_privacy_fence` | `0.00` | `0.24–0.68` | Albedo · Normal · Roughness |
| 45 | **Mossy Garden Slate** | `mossy_garden_slate` | `0.00` | `0.24–0.84` | Albedo · Normal · Roughness |
| 46 | **Tactile Yellow Sidewalk** | `tactile_yellow_sidewalk` | `0.00` | `0.22–0.66` | Albedo · Normal · Roughness |
| 47 | **Wet Terracotta Pavers** | `wet_terracotta_pavers` | `0.00` | `0.24–0.72` | Albedo · Normal · Roughness |
| 48 | **Weathered Shopfront Timber** | `weathered_shopfront_timber` | `0.00` | `0.34–0.80` | Albedo · Normal · Roughness |
| 49 | **Pebble Wash Concrete** | `pebble_wash_concrete` | `0.00` | `0.22–0.70` | Albedo · Normal · Roughness |
| 50 | **Dark Granite Curb Stone** | `dark_granite_curb_stone` | `0.00` | `0.22–0.66` | Albedo · Normal · Roughness |

---

## Generate Unlimited Custom 2K Textures in Seconds

Need snow-covered Kyoto temples, desert sci-fi panels, medieval stonework, or matching props & skyboxes?

- **Website:** [https://aiboom.ai](https://aiboom.ai)
- **Free Plugins:** Blender 4.2+ Extension, Unity SDK, Unreal Engine 5 Plugin, ComfyUI Nodes, Figma & DaVinci Resolve — available via [https://aiboom.ai](https://aiboom.ai)
- **Free CC0 pack by aiboom.ai — generate your own custom 2K textures in 10 seconds with the free aiboom AI Studio plugin (45 free credits on sign-in, $9/mo Wholesale Club — 60–80% cheaper than Higgsfield & Runway, 100% auto-refund).**

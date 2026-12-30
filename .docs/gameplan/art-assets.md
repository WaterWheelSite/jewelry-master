# Art Direction and Asset Pipeline

Owner module: `modules/art-and-asset-pipeline.md`. This file owns art direction, the 2.5D look system, the dimension/camera contract, the asset contract/inventory summary, budgets and placeholder policy. Complete row-level inventory with every asset ID, import setting, prompt and acceptance check: `data/asset-register.csv` (236 visual outputs) and `asset-engine.md` (358 generated prompt rows + 112 source-only items). UI application/tokens: `screens-and-ui.md`. Animation/audio IDs: `animation-audio.md`.

## 1. Art direction

- **Visual pillars:** (1) *Every piece is a miniature work of art* — jewels are illustrated as objects you want to pick up, with real material logic; (2) *A workshop that remembers* — the space visibly warms, opens and blooms as the story progresses; (3) *Soft 3D depth on 2D paper* — a tactile velvet storybook diorama, never a 3D render; (4) *Luminous reward, calm base* — the base palette is quiet velvet/plum/parchment, and the brightest gem colours belong to gameplay hits and payoffs.
- **Five reference adjectives:** **tactile, luminous, velvet-warm, intricate, hopeful.**
- **Six reference images (mood board in words):** (1) A midnight-plum velvet jewellery tray seen top-down, one warm lamp glow from the top-left, tiny dust motes in the air. (2) A storybook paper diorama of a narrow lamplit workshop with a shuttered window, brass tools and a small crescent necklace under glass. (3) A macro of a faceted opal with layered inner glints in a six-prong brass setting, soft dark contact shadow on velvet. (4) A brass-and-glass music box with a candle glowing through its open lid and a gentle bokeh of dust and star glints. (5) A stylised young jeweller with a dark braid and teal apron leaning over a workbench like a layered paper puppet, warm rim light and soft cut-paper shadow. (6) A night market through a workshop window: lantern strings, striped awnings, distant warm windows, deep indigo sky and a hazy moon.
- **Palette mood:** deep velvet and aubergine night (`#17162B`, `#221F3A`, `#2E294E`, `#3A335C`), warm parchment (`#F7EAD3`, `#EADBC0`), brass and gold (`#F2C14E`, `#FFE08A`, `#C99A2E`), soft teal (`#58B6A8`), rose (`#E8738A`, `#FF9FB2`) and the seven emotion colours. Text is always ink `#2A2238` on parchment or cream `#FFF7E8` on velvet; measured contrast in `screens-and-ui.md` §5 and `accessibility-localization.md` §1.
- **Shape language:** rounded hand-cut shapes (radius 12–24 px), octagonal/rounded panels, distinct gem-cut silhouettes (round, oval, pear, marquise, emerald step-cut, heart), seven-point crown arcs, stitched brass thread, gentle paper deckle edges. Jagged shapes appear only as the deliberate cracked-groove mark and the chevron Courage symbol.
- **Material language:** velvet (soft noise, deep inner shadow, stitched brass edge), brass (warm highlight on top-left, patina in crevices), parchment (fibre grain, deckled edge, soft fold shadows), translucent gem (3–4 facet planes, inner glint, local glow), enamel (glossy highlight), paper craft (cut-paper silhouette with soft shadow).
- **Lighting:** one fixed key light from the **top-left at 45°** in every asset and every UI component; lit top-left edge highlight, shaded bottom-right; local glows only, never a full-screen white flash. No mixed light directions even in memory/ending art (aurora ribbons are translucent colour, not a second key light).
- **Scale and silhouette:** characters are stylised storybook proportions (large head 1:4.5, readable hands, clear aprons/hats/scarves); sprites 512×512 for static, 256×256 cells for sheets, readable at 128 px; gem cuts distinguishable as solid silhouettes at 32 px; sockets distinguishable by cut outline at 48 px; every emotion has a shape symbol in addition to colour.
- **Camera relationship:** gameplay is a fixed 3/4 top-down view of the velvet tray (board is never rotated or zoomed by the player); story/menu/board/Atelier use a front 3/4 storybook view of the workshop (2D layered plates). There is no free camera and no perspective 3D camera.
- **Chapter look (each world looks new; 4 layers each = far / mid / near / foreground):**
  - **CH-01 The Dust on the Bench (`AST-ENV-001..004`):** deep navy sky, moon, closed shutters, dusty shelves, one lamp, warm amber window; palette `#17162B/#221F3A/#5A4E63/#F2C14E`; atmosphere quiet, intimate.
  - **CH-02 The Unremembered Market (`AST-ENV-005..008`):** indigo rooftops, striped teal/coral awnings, string lanterns, open window with glass charms, leaves and tea steam; palette `#1D1B3A/#2E294E/#3C7E84/#C55C68/#FFD580`; atmosphere lantern-lit bustle.
  - **CH-03 The Star Makers' Archive (`AST-ENV-009..012`):** brass dome ribs, gold constellation lines, curved memory-jar shelves, orrery, glowing pool, floating constellation motes; palette `#15142E/#2E294E/#B98A3E/#4C8FA3/#6FC49A`; atmosphere hushed, reverent, wondrous.
  - **CH-04 The Celestial Forge (`AST-ENV-013..016`):** open oculus with star field and slow seven-colour aurora, star-thread looms, glass anvil on a seven-point dais, drifting star embers; palette `#11112A/#221F3A/#F2C14E/#A9E3F5/#FF7A9A`; atmosphere open, luminous, quietly brave.
  - **Gameplay tray (`AST-ENV-017`):** top-down velvet tray `#221F3A` with stitched brass edge, candle glow top-left, low-contrast clean centre; the same tray across chapters, with the surrounding chapter world/Atelier dressing changing.
  - **Restoration visible:** automatic tier blooms after C-06/C-12/C-18/C-24; 12 optional Atelier restorations (`AST-REST-001..012`) visibly layer into the workshop preview.
- **Content to avoid / age-appropriateness:** no photorealistic jewellery ads, gothic horror, neon/cyberpunk, adult/sexualised imagery, frightening faces, blood, weapons, real brands, existing IP, gambling/slot/coin-rain imagery, cluttered backgrounds behind text, or baked text in UI art. All art is 10+ family-friendly, gentle and hopeful even in sorrow.

## 2. 2.5D look system (mandatory; applies to every visual asset)

**Definition:** 2.5D here means **2D art that reads as soft 3D** — rendered 2D sprites/illustrations on layered 2D planes, with faux lighting and depth. It is **not** a 3D runtime mesh scene; no Unity 3D meshes, no perspective camera.

| Rule | Required specification (repeated in every prompt in `asset-engine.md`) |
|---|---|
| Faux lighting | One fixed key light from the **top-left at 45°**; every object has a lit top-left edge highlight and shaded bottom-right edge; contact shadows fall down-right. |
| Bevels and extrusion | UI buttons **8 px bevel**, popups **10 px**, cards **6 px**, small icons **2–4 px**, board sockets **4–8 px** at 1920×1080 reference; top highlight `#FFE08A`/cream, side/bottom lip `#C99A2E`/`#2A2238`; pressed state translates the face down by its bevel height. |
| Layered depth | Every visual asset is built from **3–4 layers**: (1) soft shadow, (2) body, (3) inner highlight/detail, (4) optional rim light; character sheets add contact shadow and rim. |
| Soft drop shadows | Offset **(8, 10) px**, blur **14 px**, colour `#120F1F`, opacity **38 %** for standard objects/cards; popups (12, 16) blur 22 px 45 %; toasts (16, 20) blur 28 px 50 %; contact shadow for gems/small objects is a soft ellipse below-right. No flat harsh black outline as the only depth cue. |
| Gradients and gloss | 2–3 stop gentle gradients on surfaces; soft specular highlight on gems/brass/glass; inner glow on interactive elements; flat solid fills only for tiny particles/glints. |
| Ink and outline | **6 px** dark plum ink `#2A2238` outline with rounded joins on illustrations/sprites (4–6 px at small sizes); 4–6 px UI outline; darker inner contour line for depth; no pure black `#000000` outlines. |
| Perspective cues | 3/4 top-down for jewels/board objects; front 3/4 for characters/workshop; cards/popups have slight top-face perspective and 3–6° pressable tilt in motion (disabled in reduced motion); no converging 3D vanishing perspective. |
| Texture and material | Subtle grain/weave on velvet, fibre on parchment, patina on brass, paper-cut edges; no photographic noise; material highlight shapes (velvet = broad soft sheen; brass = sharp warm streak; glass = thin bright edge; opal = layered colour flecks). |
| Parallax and atmosphere | Each chapter has **far / mid / near layers + a separate foreground layer** (16 layers) plus gameplay tray ambient (`ANM-AMB-017`); parallax factors **0.15 / 0.40 / 0.80 / 1.20**, fixed tray 1.00; ambient loops in `animation-audio.md` `ANM-AMB-001..017`; paused on popup/pause/focus loss. |
| Pressed / raised feel | UI buttons look raised by 8 px; press moves face down 8 px (70 ms), shadow collapses to 2 px, highlight dims; release springs back 8 px with 4 % overshoot (160 ms). Cards lift 4–8 px on hover/focus. |
| UI depth stack | **Elevation 0:** world/background (no shadow). **Elevation 1:** panels/cards/buttons (8 px bevel, shadow 8/10/14 at 38 %). **Elevation 2:** popups/dialogs (10 px bevel, shadow 12/16/22 at 45 %). **Elevation 3:** toasts/tooltips/focus chips (shadow 16/20/28 at 50 %). Focus ring 4 px `#7FD8FF` (dark) or `#2A7FA8` (parchment) sits outside the bevel with a 2 px gap. |
| Consistency guard | Every prompt in `asset-engine.md` §1–§12 repeats the five adjectives, 45° light, 3–4 depth layers, 6 px ink `#2A2238`, 2–3 stop gradient, soft shadow, bevel, palette hexes, composition, size and negative list; character prompts repeat the full identity token; chapter prompts repeat the chapter palette/motifs. |
| Accessibility guard | Depth effects never reduce contrast below the measured ratios; all colour-coded gameplay has a shape/symbol/text backup; reduced motion replaces scale/tilt/parallax/flash with static colour/outline/text; no more than 3 flashes/s and no full-screen white flash; high-contrast toggle thickens outlines to 6 px. |

**Depth build note for 9-slice/composite UI:** each 9-slice asset is exported at 2× its 1× usage where possible (e.g., 512×192 for ~420×96 buttons), with a 40–56 px border. The Unity prefab layers: shadow Image (behind, offset 8/10), body Image (9-slice), highlight overlay (top-left gradient, non-raycast), ink outline (baked into the sprite), label TMP text (above), focus-ring Image (4 px, outside), then the `TiltPress` visual root moves the whole stack by 8 px on press. Build all panels/buttons the same way; never use a flat unshaded rectangle as final art.

## 3. Dimension and camera contract

| Item | Decision |
|---|---|
| Dimension | **2.5D** (2D rendered sprites/illustrations on layered 2D planes; no runtime 3D meshes) |
| Gameplay camera | Fixed 3/4 top-down orthographic-equivalent 2D framing of the velvet tray; board grid 12×7 cells at 94 px/cell at 1920×1080; no player pan/zoom/rotation |
| Story/menu/board camera | Front 3/4 storybook view of layered 2D workshop plates; far/mid/near/foreground parallax at 0.15/0.40/0.80/1.20 |
| Movement constraints | None — board is fixed; camera only performs scripted pushes (`ANM-CAM-001..005`), disabled under reduced motion |
| Depth ordering | Sorting layers: Background → Board (grooves, sockets) → Gems → Overlays (tray/hint/tutorial) → VFX → HUD → Popup → Toast → Transition; within Board: grooves 8, sockets 5, gems 20–30, thread overlay 15; foreground env +200; UI Canvas above world |
| Lighting consistency | Baked top-left 45° light in every asset; no real-time directional 3D lights; local additive glows/VFX only, never lighting the whole scene |
| Shadow policy | Baked soft contact/drop shadows per the table in §2; runtime particles do not cast shadows; UI popups add a shadow sprite beneath |
| Resolution / silhouette | 1920×1080 reference; ENV 1920×1080 plates; JWL 1024×1024; CHAR 512×512 (sheets 256 cell); OBJ 256×256; REST 512×512; VFX 256–2048; readable at 0.25–0.5× |
| Mixed 2D/3D | No mixed mode; all 2D. Rotation is never applied to the camera or world; gem/socket/groove sprites rotate only in their 2D plane for gameplay (0/90/180/270 or path alignment) |
| Camera animation IDs | `ANM-CAM-001` intro push 6 %, `ANM-CAM-002` Wake +8 % and return, `ANM-CAM-003` chapter pull-back 5 %, `ANM-CAM-004` ending pan, `ANM-CAM-005` focus-loss freeze; all have reduced-motion static alternatives |

## 4. Asset contract and inventory

Every visual asset row in `data/asset-register.csv` records: `asset_id`, `name`, `category`, `purpose`, `dimension`, `representation`, `format`, `size`, `pivot`, `import_settings`, `variants`, `licence`, `source`, `generation_prompt`, `acceptance_check`, 3D fields (`mesh/rig/lod/collision` = empty — N/A, 2D project), `materials_or_textures`, `slicing_or_atlas`, `sorting_or_occlusion`, `status`. **2D-specific fields:** pivot, transparency (alpha), slicing/atlas/9-slice border, sorting/depth, frame/sheet layout for character sheets. 3D fields are **N/A — 2.5D rendered 2D sprites, no runtime 3D meshes**.

### 4.1 Summary counts (236 visual outputs; prompts in `asset-engine.md`; exact rows in `data/asset-register.csv`)

| Category | ID range | Rows | Sizes / formats | Key contents | Atlas / import |
|---|---|---|---|---|---|
| UI | `AST-UI-001`..`AST-UI-042` (+ state suffixes; 67 outputs) | 67 | 128–1920 px; PNG alpha components, opaque full-bleed plates for app icon (`AST-UI-001`, 1024×1024) and title logo (`AST-UI-002`, 1920×1080) | App icon, title logo, panels, popup frame, primary/secondary/icon/close/back button states, toggles, tabs, Stardust chip, crown slot, progress bar, hint bulb, settings gear, story rule card, Atlas page frame, 7 emotion symbols (`AST-UI-020..026`), action icons, settings/accessibility icons, consent glyphs, replay, Atelier card, locked page, wax seal | UI_Shared/UI_Icons/UI_Symbols; 9-slice borders 32–56 px; Bilinear; Normal compression; PPU 100; no mipmaps |
| Environment | `AST-ENV-001`..`AST-ENV-017` | 17 | 1920×1080 PNG (16 chapter layers + 1 gameplay tray) | 4 chapters × far/mid/near/foreground + `AST-ENV-017` tray backdrop | Per layer; ASTC 6×6 mobile / BC7 desktop; max 2048×1152; parallax per `ANM-AMB-*` |
| Characters & clients | `AST-CHAR-001`..`AST-CHAR-024`, `AST-CHAR-101`..`AST-CHAR-109` | 33 | 512×512 PNG alpha | Lumi 8 poses, Tobin 5, Odessa 4, Pip 4, Mira 3; 9 client portrait cards (Marisol, Old Fen, Anise, Cass, Nadia, Master Quill, Captain Brann, Wren, Orin echo) | CHAR_Static / CHAR_Portraits; pivot bottom-centre; Bilinear; Normal compression; no mipmaps |
| Jewelry pairs | `AST-JWL-001`..`AST-JWL-048` | 48 | 1024×1024 PNG alpha | 24 broken (odd) + 24 restored (even) illustrations of the same object, one pair per commission, matching angle/proportions | Chapter JWL atlases (2 per chapter, ≤ 4096²), ASTC 6×6/BC7; pivot centre; Bilinear; no mipmaps |
| Board objects & Crown Gems | `AST-OBJ-001`..`AST-OBJ-045` | 45 | 128–512 px PNG alpha | 6 cuts × loose/locked crystals (`001..012`), 12 half gems A/B (`013..024`), 6 socket frames + twin socket + clasp (`025..032`), 4 groove segments (`033..036`), cracked overlay (`037`), tray dish (`038`), 7 Crown Gem icons (`039..045`) | Board_Shared / Gems_Shared / UI illustrations; neutral crystals tinted at runtime + emotion symbol overlay; Bilinear; Normal; PPU 100 |
| Atelier restorations | `AST-REST-001`..`AST-REST-012` | 12 | 512×512 PNG alpha | Brass desk lamp, mended velvet tray, window herb box, market lantern string, glass display cabinet, clockwork cat, star-chart wall, brass orrery, reading nook, celestial oculus, glass anvil, star-thread loom | UI chapter atlases; 512×512; Bilinear; Normal |
| VFX sources | `AST-VFX-001`..`AST-VFX-012` | 12 | 256–2048 px PNG alpha; `AST-VFX-006` 4×4 flipbook 1024×1024 | Step 1–4 textures, soft refusal puffs, Wake star-fleck flipbook, memory mote, Crown aurora rays, lamp bloom, Atelier sparkles, Final Choice constellation ring, ending aurora band | VFX_Shared (≤ 2048²) except ending band separate 2048×512; alpha is transparency; no mipmaps for UI VFX |
| Store art | `AST-STORE-001`, `AST-STORE-002` | 2 | 1024×500, 1920×1080 PNG opaque | Feature graphic, cover/key art (title text allowed) | Store assets; no badges/prices/ratings |
| **Total visual outputs** | | **236** | | | Matches `data/asset-register.csv` rows |

**Non-visual / generated outputs tracked in `asset-engine.md`:** 7 generated character animation sheets (`ANM-CHAR-001..007`), 101 SFX variant outputs from 51 bases (`SFX-*`), 14 music tracks/layers (`MUS-001..014`); plus **112 source-only items** (2 OFL fonts `AST-FONT-001/002`, 103 procedural animations `ANM-*` implemented in engine, 6 captured screenshots `AST-SHOT-001..006`, 1 preview-video storyboard `AST-VIDEO-001`). **Grand total generated outputs: 358; source-only: 112; missing prompts: 0; prompt check failures: 0** (coverage audit in `asset-engine.md` §0/§14).

### 4.2 Environment layer matrix

| Chapter | Far | Mid | Near | Foreground | Ambient IDs |
|---|---|---|---|---|---|
| CH-01 The Dust on the Bench | `AST-ENV-001` rooftops + moonlit sky | `AST-ENV-002` Coppergate Lane shopfronts | `AST-ENV-003` workshop wall + shelves | `AST-ENV-004` dust motes + lamp halo | `ANM-AMB-001..004` |
| CH-02 The Unremembered Market | `AST-ENV-005` market rooftops + moon | `AST-ENV-006` awnings + lantern strings | `AST-ENV-007` window frame + hanging charms | `AST-ENV-008` drifting leaves + tea steam | `ANM-AMB-005..008` |
| CH-03 The Star Makers' Archive | `AST-ENV-009` archive dome + star charts | `AST-ENV-010` shelves + brass orrery | `AST-ENV-011` memory pool + long workbench | `AST-ENV-012` floating constellation motes | `ANM-AMB-009..012` |
| CH-04 The Celestial Forge | `AST-ENV-013` celestial oculus + stars | `AST-ENV-014` star-thread arches + looms | `AST-ENV-015` glass anvil + seven-point dais | `AST-ENV-016` drifting star embers | `ANM-AMB-013..016` |
| Gameplay tray (all) | — | — | `AST-ENV-017` tray backdrop | — | `ANM-AMB-017` |

### 4.3 Character / animation-sheet matrix
- Static sprites: Lumi `AST-CHAR-001..008`; Tobin `009..013`; Odessa `014..017`; Pip `018..021`; Mira `022..024`; clients `AST-CHAR-101..109`.
- Generated sheets: `ANM-CHAR-001` Lumi idle (8f, 8×1, 256 cells, 8 fps, 2048×256), `ANM-CHAR-002` Lumi celebrate (10f, 5×2, 10 fps, 1280×512), `ANM-CHAR-003` Lumi hint-point (8f, 8×1), `ANM-CHAR-004` Tobin laugh (8f, 8×1), `ANM-CHAR-005` Odessa appraise (8f, 8×1), `ANM-CHAR-006` Pip cheer (8f, 8×1), `ANM-CHAR-007` Mira memory glow (8f, 8×1 loop). Full prompts and identity tokens in `asset-engine.md` §1/§10.

### 4.4 Jewelry pair matrix
Every commission `CN-01-01..CN-04-24` maps to `AST-JWL-{2*index-1}` broken and `AST-JWL-{2*index}` restored: C-01 `001/002` Unfinished Hushlight Necklace, C-02 `003/004` Flour-Dusted Locket, C-03 `005/006` Broken Engagement Ring, C-04 `007/008` Child's Charm Bracelet, C-05 `009/010` Lamplighter's Cufflink, C-06 `011/012` Aurora Brooch, C-07 `013/014` Tea-Seller's Signet Ring, C-08 `015/016` Moonlit Earrings, C-09 `017/018` Music Box Pendant, C-10 `019/020` Dancer's Anklet, C-11 `021/022` Archivist's Spectacle Chain, C-12 `023/024` Captain's Garnet Ring, C-13 `025/026` Apprentice's First Pin, C-14 `027/028` Weeping Sapphire Brooch, C-15 `029/030` Twin Star Cufflinks, C-16 `031/032` Odessa's Bridal Tiara, C-17 `033/034` Star-Map Brooch, C-18 `035/036` Verdant Parure, C-19 `037/038` Gilded Court's Chain, C-20 `039/040` Sunfire Brooch, C-21 `041/042` Odessa's Lorgnette, C-22 `043/044` Minstrel's Star Pendant, C-23 `045/046` Celestial Crown Frame, C-24 `047/048` Celestial Crown / Starheart Parure. Each pair has a separate prompt with its jewel identity, palette and memory theme.

### 4.5 Assets reused/configured before new creation
No reusable art, sprites, audio or templates exist in `jewelry-master` (new repo, Gate 2). The only reuse is the **prompt/asset contract pattern** and generator approach adapted from the sibling validated package (`ORG-PKG-01`, `reuse-register.csv`). Therefore every asset is `NEW` (project-owned original; `LIC-009`/`LIC-010`); fonts are sourced under OFL (`LIC-001/002`). No third-party art/audio is assumed.

## 5. Naming, atlases, compression and import standards

- **Naming:** file names `ui_<base>_<state>` (e.g., `ui_btn_primary_default`, `ui_symbol_wonder`), `env_ch01_far`, `char_lumi_idle`, `jwl_012_aurora_restored`, `obj_gem_round_locked`, `rest_01_lamp`, `vfx_wake_flipbook`, `store_feature`; exact mapping from `AST-*` IDs in `data/asset-register.csv` (`source`/prompt rows). Audio names follow `SFX-GP-005-v1`, `MUS-003` in `animation-audio.md`.
- **Atlas plan:** UI_Shared ≤ 2048×2048 (4 px padding, no mipmaps, Max Size 2048, compression Normal); UI_Icons ≤ 1024×1024; UI_Symbols ≤ 512×512; Board_Shared ≤ 2048×2048; Gems_Shared ≤ 2048×2048; CHAR_Static ≤ 2048×2048; CHAR_Portraits ≤ 2048×2048; VFX_Shared ≤ 2048×2048; JWL per chapter 2 atlases ≤ 4096×4096 (or individual 1024 sprites if ASTC memory is lower); ENV individual 1920×1080. Padding 4 px between sprites; no rotation; tight packing; alpha-is-transparency for UI/VFX.
- **Compression/resolution targets (per platform, `ASM`):** Android — ASTC 6×6 for ENV/JWL/REST/CHAR, Normal for UI/VFX, target total texture memory ≤ 120 MB on low-end; iOS — ASTC 6×6, same atlas sizes, ≤ 120 MB; Windows/macOS — BC7 for ENV/JWL, Normal for UI, ≤ 250 MB texture allowance. PNG source retained; no crunch on UI text; never exceed 2048 texture without recorded device budget (`POL-010` verify current platform limits).
- **Source and import standard:** layered/vector source (SVG/PSD/AI or generator master) kept in `ArtSource/` outside the build; PNG 8-bit sRGB; UI sprites PPU 100, Bilinear, no mipmaps, sprite mode Single except atlases; 9-slice borders per asset (buttons 40 px, panels 48 px, popup 56 px, cards 36–40 px); pivot as specified (characters bottom-centre (256, 486); gems/sockets centre; env top-left; UI centre/9-slice); import via Addressables groups `Core`/`Chapter1..4`; atlas entries tagged; `SpriteAtlas` v2; no runtime texture compression changes.
- **Budgets (visual):** initial install ≤ 200 MB Android / ≤ 250 MB iOS / ≤ 600 MB desktop (all `ASM`, verify with `POL`); runtime working set target ≤ 300/450/600 MB low/mid/high; draw calls ≤ 60 gameplay / ≤ 25 UI; ≤ 24 active particles at Wake; texture memory ≤ 120 MB mobile. Budgets validated in `technical-plan.md` §5 and `TC-PRF-*`.
- **Placeholder policy:** prototype uses labelled **TEMP-ASSET** solid-colour shapes mapped 1:1 to final IDs (`TEMP-GEM-ROUND`, `TEMP-SOCKET-PEAR` and the rest of the map) — complete list and replacement map in `test-notes.md` §5. Placeholders may appear only in prototype builds; no `TEMP-ASSET` may ship in alpha/beta/release; `TC-ART-003` audits this. `asset-engine.md` lists no `TEMP-ASSET` as a final asset.

## 6. Asset production workflow

1. **Check reuse first** (Gate 2): search project/org for existing assets; none applicable → record `NEW` in `reuse-register.csv`.
2. **Confirm licence/source** for fonts and any commissioned/third-party item in `release-legal.md` licence register; generated art is project-owned original with AI-assisted disclosure recorded (`LIC-009/010`).
3. **Generate/create from the shared prompt pack** (`asset-engine.md`): one asset family at a time (UI, ENV, CHAR, JWL, OBJ, REST, VFX, STORE), using the consistency tokens in §1 and §2; do not accept "same as previous" prompts.
4. **Review against acceptance check:** silhouette, scale, perspective, palette hexes, light direction, outline weight, no baked text (except title logo/store art), no unwanted text/watermarks, no existing IP.
5. **Import and inspect in the actual target camera and scene** at 1920×1080 + 2340×1080 + 1280×720 and at 150 % text; never approve from generator output alone.
6. **For characters/animations**, confirm frame grid, pivot (128, 232), loop seam and identity consistency; for UI confirm 9-slice edges and state readability; for JWL confirm broken/restored pairs match angle/proportions.
7. **Record accepted/rejected work** in the asset tracker (source file, date, reviewer, result, fixes); rejected assets are regenerated from an updated prompt; no `TEMP-ASSET` may be marked final.
8. **Validate the pack** with `tools/build_assets.py` + `tools/validate_package.py` (prompt coverage, register row count, zero missing, zero prompt failures) before each milestone.

**Production rate estimate (`ASM`):** 8–12 finished visual assets/day for one artist using the prompt pack + review (small team), i.e. ~25–30 working days for 236 visuals once style is locked, overlapping with UI implementation; JWL pairs are the long pole (48 illustrations). Re-estimate after the first 10 JWL pairs in the vertical slice.

## 7. Acceptance checklist

- [x] Art direction (pillars, 5 adjectives, 6 reference images, shape/lighting/material/palette rules) is defined (§1).
- [x] Every asset in `data/asset-register.csv` has full contract fields, prompt and acceptance check (§4; `TC-ART-001`).
- [x] 3D fields marked N/A (2D project); 2D fields (pivot, slicing/atlas, import settings, sorting) specified (§4, §5).
- [x] 2.5D look rules are fully specified for all visual assets; 4 layers (far/mid/near/foreground) exist for each chapter + tray (§2, §4.2).
- [x] Naming, atlas, compression and import standards are specified (§5).
- [x] Every asset is treated as reused/configured before generating new; reuse audit records `NEW` with evidence (§4.5, `reuse-register.csv`).
- [x] Every `TEMP-ASSET` has a replacement plan and none ship in release (§5; `test-notes.md` §5).
- [x] Visual reward colours reference `references/game-feel-and-reward.md` and `reward-map.md` §1; no full-screen flash.
- [ ] Final visual quality/consistency and 2.5D look verification in a build — **HOLD** until assets are produced and reviewed (`TC-ART-002/003`; OQ-014).

**Compliance note.** This file satisfies the art and asset pipeline module at design level: complete art direction, mandatory 2.5D system, dimension/camera contract, 236-row asset contract in `data/asset-register.csv`, inventory summary by category, naming/atlas/import/budgets, placeholder policy and workflow. No generated final art file exists yet; production, review and in-engine checks remain `HOLD`.

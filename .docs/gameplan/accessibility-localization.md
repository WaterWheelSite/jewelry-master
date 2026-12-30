# Accessibility and Localization

Owner module: `modules/accessibility-and-localization.md`. This file owns the measurable accessibility and localization rules. UI layout references these rules; animation/audio/game-feel follow the motion, flash, sound-off and haptics rules here; ethics audit rows EQ-19/EQ-20 reference this file. **No build exists yet**: contrast has been measured by script; all other acceptance checks are specified and `HOLD` until build/device tests run.

Measured evidence available now: `tools/check_contrast.py` (22 UI token pairs + 7 gem glyph pairs, 0 failures) → `data/contrast-results.json`. Colourblind, sound-off, reduced-motion, keyboard, screen-reader, photosensitivity and localization checks are `HOLD` — they require a built game.

## 1. Accessibility requirements

| Area | Requirement | Measurement / acceptance |
|---|---|---|
| Colour and contrast | Normal text ≥ **4.5:1**; large text (≥ 24 px regular / ≥ 19 px bold at 1080p ≈ 1.5× body) and essential UI/graphics ≥ **3:1**; colour is never the only signal. | Contrast check on every token pair (`tools/check_contrast.py` PASS, 22 pairs + 7 gem glyphs, §3); re-run on any token change; visual spot check in build. **PASS at token level; build spot check `HOLD`.** |
| Colourblind modes | Palette variant + shape, icon or pattern backup for every colour-coded gameplay element; **emotion symbols always on** by default (not hidden behind a toggle). | Test all 7 emotion colours, 6 gem cuts, 6 socket frames, threaded/unthreaded, selected/focused, locked/unlocked, fused/unfused and reward steps under protanopia, deuteranopia and tritanopia simulation (`TC-A11Y-002`); every state distinguishable by shape/symbol/label/position. **HOLD (build simulation).** |
| Sound-off play | Whole game completable with all audio muted; every critical audio cue has a visual, text or haptic substitute. | Complete a full commission (including fuse, chain, Wake and reveal) and the tutorial with Master/Music/SFX at 0; `TC-A11Y-003`, `TC-AUD-005`, `TC-TUT-005`. Substitutes table in `animation-audio.md` §4.1. **HOLD (build).** |
| Reduced motion | Settings toggle removes screen shake, flash, zoom, rapid motion, slow-mo, particles, parallax, ambient drift and button bounce; replaces with static colour, outline, text or sound. | Compare every `ANM` row's reduced-motion column in build; `TC-ANI-005`, `TC-A11Y-004`; focus-loss freeze unaffected. **HOLD (build).** |
| Text size | Settings option for larger text at **150 %** of body size without clipping or losing actions. | Layout test every `SCR-*` at 100 % and 150 % (1280×720, 1920×1080, 2340×1080); body 26→39 px; essential buttons/labels remain visible and 48 dp; `TC-UI-006`, `TC-A11Y-005`. **HOLD (build).** |
| Screen reader and semantics | Every interactive element has a label, role and state; board state changes are announced; UI is keyboard reachable. | Screen-reader pass on menu, board, settings, consent, Atlas/Atelier and story cards (`TC-A11Y-006/007`); labels name socket ID, cut, emotion, notch/prong, locked/ready, thread status, connected counts; focus order follows reading order. **HOLD (build).** |
| Keyboard navigation | Complete play and navigation with keyboard only, visible focus, logical tab order, no focus trap; Android/iOS external keyboard works too. | Full CN-01-01 and one twin commission + menus + consent + Final Choice by keyboard only; `TC-A11Y-006`, `TC-GP-016`; focus ring 4 px; Escape/Back closes top overlay. **HOLD (build).** |
| Touch targets and one-hand play | Minimum **48×48 dp** targets; ≥ 8 dp spacing; primary actions reachable one-handed in phone landscape. | Measure every interactive bound in build (`TC-A11Y-008`); HUD Hint/Undo/Thread/Next in lower-right reach zone; board nodes 72–94 px visual with ≥ 48 dp hit area even at 1280×720 scaling; no two-finger gesture required. **HOLD (build).** |
| Haptics toggle | Independent on/off in Settings; haptics never the only feedback; invalid actions use no haptic. | Toggle test + feedback fallback check (`TC-A11Y-009`, `TC-AUD-005`); desktop has no haptics; all critical cues still visible/audible with haptics off. **HOLD (build).** |
| High contrast | Optional high-contrast mode: 6 px outlines on gameplay objects/UI, stronger fills, brass/cream dominant; never removes symbols/labels. | Visual check in bright and low light against every gameplay state; `TC-A11Y-009`; no new colour-only meaning; contrast recheck remains ≥ thresholds. **HOLD (build).** |
| Photosensitivity | **No more than 3 flashes per second**; no full-screen white flash; respect WCAG 2.2 / platform guidance; reduced-motion mode also removes any perceptible flashing. | Frame-by-frame animation review of `ANM-VFX-001..012`, `ANM-AMB-*`, ending aurora; measure luminance transitions ≤ 1 Hz for aurora; Wake glow local and ≤ 1 Hz; no full-screen white frame; `TC-A11Y-004`, `TC-ANI-003`. **HOLD (build review).** |
| Captions and text alternatives | Captions for meaningful story and character cues; no meaning carried only by sound; all story beats are text with optional character reaction sounds. | Review every `SFX-CHAR-*` and `SFX-GP-*` row for a visual/text substitute (`animation-audio.md` §4.1); `TC-A11Y-003`, `TC-A11Y-010`; story is 100 % text/captions. **HOLD (build).** |
| Accessible tutorial | Tutorial follows `mechanics.md` §6 rules and accessibility variants; verified in standard, sound-off, reduced-motion, 150 % text and keyboard modes. | `TC-TUT-005`, `TC-A11Y-003/004/005/006`; prompts are text cards with static hand/halo alternatives; skip/replay always available. **HOLD (build).** |
| Pause and exit | Pause or leave safely without losing major progress. | Navigate every screen with Back/Home/Esc; Pause saves exact board; app background/kill restores; `TC-UI-003/009`, `TC-PLT-001/002`; no state lost. **HOLD (build).** |

## 2. How each requirement is implemented

- **Settings (`SCR-SYS-02`):** independent controls: Master volume, Music volume, SFX volume, Haptics (off by default), Reduce motion (off by default), Larger text 150 % (off by default), High contrast (off by default). Symbols always on (not a toggle). All apply immediately, persist in `save_v1.json`, and survive restart; defaults are safe. Privacy/consent is separate (`SCR-SYS-03`).
- **No colour-only signals:** every gem carries (a) an emotion symbol (`AST-UI-020..026`) always visible as an overlay on the gem and in the Story Rule card, (b) a cut silhouette (6 distinct shapes, `AST-OBJ-001..012`/`025..030`), (c) an accessible label ("Pear cut, Wonder, notch North, not locked"), and (d) text in Inspect/Story Rule. Threaded vs unthreaded: line present + endpoint brass caps + `Threads t` count; locked vs unlocked: set-star stamp + rim + `settings ready k/n`; fused vs unfused: one continuous gem outline + "Fused" chip + seam pulse/static; cracked: hairline crack pattern + broken-link notch + helper text; selected/focused: outline + check/box + "Selected" label; reward hits: colour + shape/text/scale backup per `reward-map.md` §1.
- **Colourblind palette variant:** the UI uses the measured base palette; the gameplay layer never relies on hue to distinguish emotions because symbols + cuts + labels carry identity. In colourblind simulation, the 7 symbol silhouettes (four-point star, crescent, chevron, teardrop, leaf, sun, heart) and 6 cut silhouettes (round, oval, pear, marquise, emerald, heart) remain distinguishable. If any pair becomes too close in simulation, the fallback is to increase symbol size/outline, never to change gameplay meaning.
- **Board screen reader & keyboard model:** `Tab` enters the board; arrows move focus spatially by nearest node (ties broken row then column); `Enter` picks up/seats/threads; `R` rotates; `Backspace`/`Delete` lifts; `F` fuses; `T` toggles Thread mode; `H` hint; `I` inspect; `Ctrl/Cmd+Z` undo; `Shift+R` reset; `Esc`/`P` pause. Announcements: focus on gem = "Round gem, Wonder, notch North, in tray"; focus on socket = "S2, pear setting, prong South, empty"; "Seated"; "Locked"; "Unlocked"; "Thread legal / not a Story Rule pair / groove cracked"; "Threaded to S3"; "Settings ready 4 of 6, connected 3 of 6"; "Piece awake". Focus ring 4 px cyan on dark / blue on parchment; focus never trapped except in modal popups, where focus cycles inside and returns to the invoking control on close.
- **Reduced motion (`reduced_motion=true`):** disables camera push/pull/pan/zoom (`ANM-CAM-001..004`), slow-mo and zoom at Wake (`ANM-VFX-006`), all particle motion/flipbooks, parallax/ambient drift/twinkle, button bounce/hover lift, tile flips/pop transitions, aurora ribbon motion, count-up ticking (shows final number + `+N`), and scanning/pulsing halos (static halo). Keeps state changes via instant substitutions, static highlights, outlines, text changes, sound-off alternatives and haptics (if enabled). `ANM-CAM-005` freeze still applies. Every `ANM` row has its reduced-motion alternative in `animation-audio.md` §2.
- **Photosensitivity:** no full-screen white flash anywhere; Wake `ANM-VFX-006` is a local glow with slow-mo and a 4×4 star-fleck flipbook (no full-screen luminance inversion); Crown/ending aurora uses smooth gradients with luminance change ≤ 1 Hz, covers at most the top 40 % of the ending screen (text always on solid parchment), and is a static card in reduced motion. Particle counts capped (Wake 24, memory motes 12, dust 14, no photo-style flashing). No rapid blinking UI, no strobe. Frame-by-frame review and luminance measurement are required in build (`TC-A11Y-004`).
- **Sound-off:** all gameplay cues have visual/text equivalents (full table in `animation-audio.md` §4.1); story is text-first with optional wordless character sounds; music/ambience are mood-only and never carry information. Haptics are independent and optional (off by default; no punitive haptic on invalid actions).
- **Touch and reachability:** every interactive control ≥ 48×48 dp with ≥ 8 dp gap; HUD primary controls clustered bottom-right within a thumb arc on a 6-inch landscape phone; Back/Pause top-right; Scroll panels allow drag anywhere within the panel; no precision timing or two-finger gestures; gem drag has a tap-select + tap-target alternative (CTRL-01/02) that needs no dragging.
- **Text scaling:** layout uses TMP auto-size bounds with max 2 lines for labels/chips, vertical scroll for story/Atlas/Settings/Atelier, stacking for two-column layouts below the 150 % threshold, and 48 dp minimum touch bounds unaffected by text scale. No essential action is ever placed only inside an image or clipped panel.
- **Pause/exit:** Pause from any gameplay/story screen; saves immediately; Resume returns exact state; Quit to board saves in-progress board; app background/kill restores last debounced save; no timers/state lost.

## 3. Measured contrast results (`tools/check_contrast.py`, 2026-12-30, WCAG 2.2 AA, 0 failures)

| Pair (foreground on background) | Ratio | Threshold | Result |
|---|---|---|---|
| `text_primary #2A2238` on parchment `#F7EAD3` | 12.76:1 | 4.5:1 | PASS |
| `text_secondary #5A4E67` on parchment | 6.49:1 | 4.5:1 | PASS |
| `text_primary #2A2238` on parchment_deep `#EADBC0` | 11.12:1 | 4.5:1 | PASS |
| `text_on_dark #FFF7E8` on bg_deep `#17162B` | 16.63:1 | 4.5:1 | PASS |
| `text_on_dark #FFF7E8` on surface_1 `#2E294E` | 12.78:1 | 4.5:1 | PASS |
| `text_on_dark #FFF7E8` on surface_2 `#3A335C` | 10.91:1 | 4.5:1 | PASS |
| `text_on_dark_secondary #D9CFE8` on surface_1 | 9.10:1 | 4.5:1 | PASS |
| `primary #F2C14E` on bg_deep | 10.55:1 | 3:1 large/UI | PASS |
| `secondary #58B6A8` on bg_deep | 7.31:1 | 3:1 large/UI | PASS |
| `focus_ring_dark #7FD8FF` on bg_deep | 11.10:1 | 3:1 UI | PASS |
| `focus_ring_dark #7FD8FF` on surface_1 | 8.53:1 | 3:1 UI | PASS |
| `focus_ring_light #2A7FA8` on parchment | 3.76:1 | 3:1 UI | PASS |
| `selected #FFE08A` on bg_deep | 13.73:1 | 3:1 UI | PASS |
| `success #2E6B4F` on parchment | 5.30:1 | 4.5:1 | PASS |
| `warning #8A5A00` on parchment | 4.99:1 | 4.5:1 | PASS |
| `error #9E2A2B` on parchment | 6.26:1 | 4.5:1 | PASS |
| `error #FF8A85` on bg_deep | 7.78:1 | 4.5:1 | PASS |
| `disabled #6F6577` on parchment | 4.64:1 | 4.5:1 | PASS |
| ink `#2A2238` on primary `#F2C14E` | 9.04:1 | 4.5:1 | PASS |
| ink on secondary `#58B6A8` | 6.26:1 | 4.5:1 | PASS |
| ink on accent `#E8738A` | 5.24:1 | 4.5:1 | PASS |
| ink on primary_pressed `#C99A2E` | 5.88:1 | 4.5:1 | PASS |
| Gem glyphs ink `#2A2238` on Wonder `#F6D98A` / Longing `#9DB8E8` / Sorrow `#6E8BE0` / Serenity `#6FC49A` / Joy `#F2A93B` / Love `#FF7A9A` | 10.99 / 7.55 / 4.65 / 7.25 / 7.59 / 6.14:1 | 3:1 graphical | PASS |
| Gem glyph Courage cream `#FFF9EA` on `#E4573D` | 3.49:1 | 3:1 graphical | PASS |

**Limitation:** these are computed sRGB ratios for flat token pairs; real rendered sprites may have local gradients/overlays. Build spot checks (with high contrast, reduced motion and 150 % text) are required (`TC-A11Y-001`). Gem colour is not used for text; symbol tokens sit on parchment with ink glyphs.

## 4. Localization

- **Launch languages:** **English only (en)** at launch (`ASM-012`; `OQ-009`). Rationale: small-team premium scope; English is the source language of the 67 beats and all UI copy; keyed architecture keeps future localization inexpensive. No other language is claimed.
- **String keys:** every visible string uses a unique key in CSV/Unity Localization tables: `ui.*` (buttons, headings, helper messages), `story.stb_NNN.l1` / `story.stb_NNN.l2` (67 beats × 2 lines), `letter.ml_NN.title` / `.l1` / `.l2`, `atlas.atl_NN.title` / `atlas.atl_NN.beat`, `character.*`, `client.*`, `emotion.*`, `cut.*`, `board.helper.*`, `tutorial.tut_NNN.*`, `atelier.rest_NN.name` / `.desc`, `ending.endg_NN.title` / `.preview` / `.summary_*` / `.epilogue`, `ui.consent.*`, `ui.save.*`, `ui.error.*`, `ui.credits.*`. **No text is baked into images** except the exact title logo (`AST-UI-002`) and store art (`AST-STORE-001/002`), which are excluded from the runtime text table rule; all other UI icons/buttons/assets are text-free.
- **Fonts:** display **Fraunces** (SIL OFL 1.1, `AST-FONT-001`, `LIC-001`), body **Nunito Sans** (SIL OFL 1.1, `AST-FONT-002`, `LIC-002`); both have full basic Latin coverage for English; fallbacks `Georgia, serif` and `Segoe UI, system-ui, sans-serif`; TMP dynamic SDF atlases include needed glyphs with Latin subset + punctuation; fallback chain configured. Font licences recorded in `release-legal.md` licence register.
- **Text expansion:** allow **≥ 40 %** for body/button strings and **≥ 30 %** for headings; chips/buttons wrap to two lines and grow vertically; story/Atlas/Settings/Atelier panels scroll; no text is clipped at 150 % or +40 % pseudo-loc (`TC-LOC-002`, `TC-A11Y-005`). Pseudo-localization mode (dev builds) generates accented/long strings for QA.
- **Right-to-left (future only; not launched):** all layouts use start/end anchors and keyed strings; arrows/tabs/back icon frames are mirrored-ready; numbers/dates use locale formatting; if Arabic/Hebrew are added later, RTL layout mirroring, font coverage (e.g., Noto Naskh Arabic/Noto Sans Hebrew), bidi text, mirrored icons (except brand/logo) and in-context QA are required before release; no RTL claim is made now.
- **Formatting:** numbers use locale-aware grouping (e.g., 1,234) with no decimals; Stardust shows `+N`/`-N`; plural strings use ICU-style plural keys where needed (e.g., `ui.board.settings_ready_one/other`); dates/times are not displayed; no currency symbols exist (Stardust is fictional, no real-money prices in-game). Text keys are stable across save versions.
- **Workflow:** (1) extract keys from UI/content source and compare against `strings/en.csv` (CI key-coverage check); (2) run pseudo-localization (+40 %) and layout screenshots; (3) for future languages: professional translation → in-context QA in the build → store metadata localization; (4) content/age check on every language; (5) update font/glyph coverage and licence register. English copy is reviewed against `ethics-audit.md` (no guilt/urgency, plain-language consent, accurate store claims).
- **Baked-text exception:** `AST-UI-002` (title logo) and `AST-STORE-001/002` are the only allowed lettering; store metadata is localized separately if new languages are added. All other `AST-*` prompts in `asset-engine.md` carry a negative "no text/letters".
- **Key coverage target:** every key referenced in scenes/data exists in `strings/en.csv`; every key in `strings/en.csv` is referenced or documented as a deliberate store/support key; zero missing keys at release (`TC-LOC-001`).

## 5. Acceptance checklist

- [x] Every accessibility item has a measurable acceptance criterion and a test case (table §1; `TC-A11Y-001..010`, `TC-LOC-001/002`, `TC-TUT-005`, `TC-AUD-005`).
- [x] A sound-off playthrough and a reduced-motion playthrough are in the test plan (`TC-A11Y-003/004`; `TC-AUD-005`; `TC-TUT-005`).
- [x] Colourblind variants, high-contrast option and photosensitivity review are specified (§1–§2).
- [x] Keyboard-only flow and screen-reader labels are specified (§2; `TC-A11Y-006/007`).
- [x] Launch languages (English only), fonts, RTL plan, expansion rule and string-key workflow are specified (§4).
- [x] No text is baked into images except the exact title logo/store art (§4).
- [x] Settings contain independent sound, music, SFX, haptics, reduced-motion, larger-text and high-contrast toggles; consent is separate (§2).
- [x] Touch targets and focus order are specified/measured by design (≥ 48 dp; reading order; §2); one-hand play is validated by `TC-A11Y-008`.
- [x] Contrast measured by `tools/check_contrast.py` — PASS 0 failures (22 token pairs + 7 gem glyphs).
- [ ] Build-level verification: colourblind simulation, sound-off, reduced-motion, 150 %, keyboard-only, screen reader, targets/reach, photosensitivity review, pseudo-loc, missing-glyph check, consent flow with screen reader — **HOLD — no build exists** (`OQ-013`/`OQ-014`).

**Compliance note.** This file satisfies the accessibility and localization module at design level: 13 measurable requirement areas, concrete implementation rules, measured contrast results, "no colour-only" backups, full keyboard/reader model, reduced-motion/photosensitivity rules, English launch with keyed strings, OFL fonts, 40 % expansion, RTL planning and workflow. Only contrast is measured; all in-build accessibility/localization checks remain `HOLD` and are listed in `test-notes.md`.

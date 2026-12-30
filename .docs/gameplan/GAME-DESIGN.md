# GAME-DESIGN — Jewelry Master — The Crown of Forgotten Stars

> *"Every gemstone holds a secret. Every creation tells a story. And one little jeweller can bring the stars back."*

## 0. Document control

| Field | Value |
|---|---|
| Game | **Jewelry Master — The Crown of Forgotten Stars** |
| Genre / theme | Story-driven crafting adventure / fantasy mystery; jewellery, identity, family legacy, ancient secrets |
| Repository | `https://github.com/WaterWheelSite/jewelry-master` (public since 2026-12-30 at user request; created private 2026-12-30; DEC-001/DEC-023) |
| Output root | `C:\Work\Game-dev\jewelry-master\.docs\gameplan\` (absolute; **not** the workspace-root `.docs/gameplan/`, which belongs to Laser Escape and was left untouched — DEC-001/DEC-022) |
| Preset / mode | **Standard** (ASM-001; default rule; OQ-001) · **one-go**: Checkpoints 1–3 completed in this response with no `"continue"` waits |
| Package author | AI design assistant, per the user's one-go / no-approval instruction, 2026-12-30 |
| Source | User brief "Jewelry Master — The Crown of Forgotten Stars" (FACT-USER, 2026-12-30); no other source |
| Status | Gates 1–3 and 5 complete at **design level**; Gate 4 **`HOLD — awaiting prototype test results`**; Gate 6 **`HOLD — verification pending`**; no Unity project/build/test run/playtest/legal sign-off exists |
| Master-document rule | This file is the complete single master document for all work finished so far; each section names its owning file. Registers are the source for counts; if this summary and a register disagree, the register wins and this file is rebuilt. |

## 1. Executive summary

**Jewelry Master — The Crown of Forgotten Stars** is a cozy, story-driven 2.5D jewellery-crafting puzzle adventure. Lumi inherits her late mother Mira's tiny workshop on Coppergate Lane in **Aurelia**, a city where handcrafted jewellery holds people's identities and memories. She finds an unfinished seven-point necklace/crown frame with an empty central setting and a note: *"A jewel is not made beautiful by its shine, but by the story it carries."*

Each commission is a broken heirloom brought by a customer — an engagement ring that waited, a child's charm bracelet, an archivist's chain, a bride's tiara, a mysterious brooch — restored through the core **Star-Setting** puzzle: **Seat** gemstones by cut, **Turn** each notch to its prong to lock it, **Fuse** twin halves, and **Thread** legal emotion pairs from the clasp through every socket until the piece **wakes** and its memory returns. There is **no fail state, no timer and no move limit**; hints, Undo, Lift and Reset are free and unlimited.

Across **24 commissions in 4 chapters**, Lumi recovers **7 Crown Gems** (Wonder, Longing, Courage, Sorrow, Serenity, Joy, Love), reads **7 Mother's Letters**, and uncovers the truth: Mira belonged to the **Star Makers**; she broke the Crown's coercive Chorus to stop the Gilded Court from imposing one shared past, causing the Fading; she hid the seventh stone, the **Starheart Ruby** (Love), because love cannot be ordered, only offered. At the **Final Choice**, the player chooses one of **three always-available endings** — The Open Crown, The Quiet Bench or The Radiant Chorus. **67 short beats**, **24 Atlas pages**, **12 cosmetic Atelier restorations**, full accessibility, and **one premium purchase with no ads, IAP, subscriptions, live ops or notifications**.

## 2. Game Profile

*Owner: `profile.md` (+ machine-readable `data/profile.json`).*

- **Player fantasy:** You are the one jeweller in Aurelia who still listens to what a broken piece is trying to remember — and your hands can set its stars back into place.
- **Player promise:** *"Every gemstone holds a secret. Every creation tells a story."* Restore heirlooms by reading their emotional logic, setting their stones and threading their story, and bring the stars back to a city slowly forgetting itself.
- **Core action:** On a velvet workbench, seat loose gems by cut, turn them to their prongs, fuse twin halves, and thread legal Story Rule emotion pairs from the clasp through every socket until the piece wakes.
- **Core rule:** A gem fits only when cut matches (and half matches in a twin socket); it locks only when notch = prong; two adjacent locked gems may be threaded only when their emotions form an allowed Story Rule pair; threads never cross cracked grooves; the piece wakes iff every socket is ready (locked/fused) and every socket is connected to the clasp.
- **Core loop:** Read piece + Story Rule + tray → plan legal web → seat / turn / fuse → thread legal pairs → Wake → memory reveal → Atlas page + Stardust (and Crown Gem + letter at crown commissions) → next decision or clean stop.
- **Win / fail / stopping:** Win = `R ∧ C` (all ready + connected); no lose condition; every commission ends with Wake → Reveal → Complete summary and saved state; chapter closing cards; Final Choice "Not yet"; Epilogue.
- **Session:** 10–15 minutes (1–2 commissions at 2–6 minutes, plus story/afterglow; capstones 15–20 minutes) (`ASM-006`).
- **Player Needs Profile:** primary **explorer** + **builder/creator**; secondary **relaxer** + **narrative-immersed**; top needs **curiosity**, **competence/mastery**, **relatedness and self-expression**; intentionally not targeted: social comparison, leaderboards, urgency, loss aversion, streaks, spending-driven status, gambling-style rewards.
- **Experience Hypothesis (falsifiable):** *"For cozy puzzle-and-story players aged 10+ and their families who want a calm, meaningful making-game, Jewelry Master — The Crown of Forgotten Stars delivers the feeling of bringing a person's memory back to light with your own hands through the Star-Setting puzzle (seat a gem by cut, turn it to its prong, fuse twin halves, and thread legal emotion pairs from the clasp until the piece wakes) wrapped in a 24-commission mystery, and succeeds if, in a 5-player prototype playtest, at least 4 of 5 understand the goal of the first two commissions unaided, at least 4 of 5 can explain unprompted that a thread is legal only when two emotions match the Story Rule, at least 4 of 5 want to play the next commission, median enjoyment is at least 4/5, median perceived fairness is at least 4/5, and there are zero crashes or P0 blockers."*
- **Classification axes (separate):** puzzle + narrative/adventure · level session grouped by chapter · chapters (4 × 6 + prologue/finale) · **2.5D** · fixed top-down 3/4 gameplay + front 3/4 storybook screens · 2.5D rendered-2D "velvet storybook diorama" (tactile, luminous, velvet-warm, intricate, hopeful) · tap/drag/rotate/select-and-link/read/choose · character-led linear narrative with one final choice and 3 endings · layered complexity · mobile landscape first (Android 10+, iOS 16+) + desktop (Windows 10/11, macOS 12+), touch + mouse/keyboard · premium one-time purchase · small production scale · Standard preset.
- **Audience / safety:** 10+ family-friendly; rating target ESRB Everyone / PEGI 7 (verify); gentle loss/grief themes, no violence/horror, no ads/IAP/UGC/chat/external links, telemetry off by default.
- **One thing that must be fun:** the "aha" of reading a broken piece and finding the legal Star-Setting — and the click of the piece waking into a memory.
- **Largest design risk:** rules feel like homework (RSK-001/002) → 3-commission prototype, one idea per commission, simplify if Gate 4 fails.
- **Largest technical risk:** 2.5D art + tactile feedback at 60 FPS on low-end phones with deterministic rules (RSK-008) → 2D-only pipeline, pooling, budgets, replay tests.
- **Smallest prototype:** Unity 6 greybox of `CN-01-01` (Seat/Turn/Thread), `CN-01-03` (Twin/Fuse), `CN-01-04` (decoy/cracked + Undo/Lift/Reset) with real rules/hints/Wake/reveal/save and placeholder art; 5-player Gate 4 test (`test-notes.md` §5). **Current outcome `HOLD`.**

## 3. Module Activation Report

*Owner: `module-activation.md`; 19 ACTIVE / 4 NOT APPLICABLE / 0 BLOCKED.*

| Module | Status | Reason / deliverable |
|---|---|---|
| Profile, Mechanics, UI, Player experience, Prototype & validation, Reuse audit, Technical architecture, Art & asset pipeline, QA, Accessibility & localization, Ethics, Game feel & reward, Level/content, Narrative & world, Progression & economy, Animation & audio, Analytics & privacy, Release & legal, Asset prompts | **ACTIVE (19)** | Core to the Standard preset: `profile.md`, `mechanics.md`, `screens-and-ui.md`, `art-assets.md`, `technical-plan.md`, `test-notes.md`, `accessibility-localization.md`, `ethics-audit.md`, `reward-map.md`, `levels.md`, `narrative.md`, `economy.md`, `animation-audio.md`, `analytics-privacy.md`, `release-legal.md`, `asset-engine.md` |
| Simulation and systems | **NOT APPLICABLE** | Deterministic rule engine only; no autonomous agents, schedules, resource flows or physics simulation; puzzle rules in `mechanics.md`, Stardust ledger in `economy.md`. |
| AI and procedural systems | **NOT APPLICABLE** | All 24 commissions, boards and story are handcrafted and replay-validated; no procedural generation, adaptive opponent or AI. |
| Monetization and live ops | **NOT APPLICABLE** | Premium one-time purchase (ASM-003): no ads, IAP, subscriptions, events or live ops; `monetization.md` not created. |
| Retention | **NOT APPLICABLE** | No daily loop, streaks, events or notifications; closure owned by `mechanics.md`/`references/game-feel-and-reward.md`; `retention.md` not created. |

Multiplayer/network/social: not requested; no network module exists; not designed. Re-activation triggers: OQ-003 (business model → Monetization/Retention), OQ-002 (platforms → UI/technical budgets).

## 4. Narrative and world

*Owner: `narrative.md`.*

- **World:** Aurelia, the city of a thousand facets; **Star Makers** believed every person carries an invisible star (identity/memories) and crafted star-settings to preserve them. Forty years ago the **Gilded Court** tried to seize the **Chorus Crown** to end grief with one shared past; **Mira** and the guild broke it to stop them, causing **the Fading**. Mira repaired the anchor jewels quietly; the heirlooms customers bring are those anchors feeding the unfinished Crown frame. The **Starheart Ruby** (Love) is the lens that makes the Crown offer each person their own star rather than impose one story; Mira hid it in the workshop's foundation.
- **Locations:** Coppergate Lane workshop (Ch1–Ch2) → hidden **Star Makers' Archive** (Ch3) → **Celestial Forge** (Ch4).
- **Main cast (CHAR-01..05):** **Lumi** (protagonist; wants to restore the workshop and understand the necklace; flaw: rushes to fix for others; change: offers choice, not decisions), **Mira** (mother; wants to preserve stars without forcing memory; flaw: too many secrets; change: letters move to trust), **Tobin** (lamplighter friend; wants to keep the Lane lit; flaw: jokes away sadness; change: remembers his father whole), **Odessa** (royal assayer; wants to end grief with one shared "Golden Yesterday"; flaw: believes imposed story is mercy; change: helps tell the truth in every ending), **Pip** (child client; wants to remember family; flaw: blames self for forgetting; change: joy can live beside missing them). **Recurring clients CL-01..09:** Marisol, Old Fen, Anise, Cass, Nadia, Master Quill, Captain Brann, Wren, Master Orin's echo.
- **Chapters and mystery boxes:** CH-01 *The Dust on the Bench* (why the empty setting/why pieces react → anchor jewels feed the Crown; first Crown Gem + letter; hidden stair) · CH-02 *The Unremembered Market* (why names fade/what Odessa collects → Fading from shattered anchors; Court's Golden Yesterday plan; CG-02/CG-03) · CH-03 *The Star Makers' Archive* (what happened/why hide the seventh stone → Mira broke the Chorus herself; Fading is the cost; seventh stone in the foundation; CG-04/CG-05) · CH-04 *The Crown of Forgotten Stars* (will Lumi complete it/what did Mira intend → Love-as-lens; "It is a question. Answer it as yourself."; CG-06/CG-07; Final Choice).
- **Beats:** **67** (`STB-001..067`: prologue 3, intro 24, reveal 24, letters 7, chapter closings 4, final letter 1, endings 3, post-game 1), each exactly **two short lines**, skippable and replayable from the Atlas; string keys `story.stb_NNN.l1/l2`. Full exact-text delivery table in `narrative.md` §4.
- **Three endings (`ENDG-01..03`), all always available, none labelled best/bad:** **The Open Crown** (Starheart as lens; each person receives their own star and chooses), **The Quiet Bench** (seal the Crown; return memory slowly through craft), **The Radiant Chorus** (wake everyone at once; Lumi carries the weight and loses her own story for a time; Odessa helps her back). "Not yet" saves at Final Choice; endings replayable post-game.
- **World changes at milestones:** Dust-Stained Bench → Warm Atelier (C-06) → Starlit Workshop (C-12) → Star-Makers' Study (C-18) → Celestial Bench (C-24); 12 optional Atelier restorations visibly dress the room; market lights return near C-20.

## 5. Core mechanics

*Owner: `mechanics.md`; data `data/commissions.json`; replay `tools/verify_commissions.py`.*

**Board:** 12×7 logical grid; 3–10 sockets `S1..Sn` + clasp `C0`; sockets have a **cut** (round, oval, pear, marquise, emerald, heart), 1 prong (normal) or 2 prongs (twin), position, optional fixed gem; filigree **edges** with optional `cracked=true`; loose tray gems with **emotion** (Wonder, Longing, Courage, Sorrow, Serenity, Joy, Love), cut, notch, optional half A/B, optional decoy; **Story Rule** = unordered allowed emotion pairs; clasp–socket edges always legal if uncracked.

**Rules:**
1. **Seat:** matching cut; twin sockets take only matching half A/B; wrong cut/half/occupied refused softly (no cost); helper text explains.
2. **Turn/Lock:** tap rotates 90° clockwise; locked iff notch = seat prong; four turns cycle back; fixed gems always locked; unlocking removes incident threads; lock shows set-star stamp/sound/label.
3. **Lift:** drag out or Lift button/Backspace; gem returns to tray; incident threads removed; fused twin un-fuses, other half stays.
4. **Fuse:** valid iff twin both halves seated, locked and same emotion; fused acts as one ready node; rotate/lift a half un-fuses.
5. **Thread:** Thread mode (toggle button / `T`); endpoints must be ready adjacent nodes; edge exists/uncracked/not already threaded; gem–gem pair must be in Story Rule; clasp edges legal; tapping threaded edge removes it; cycles allowed; illegal pair/cracked/non-adjacent refused with exact helper.
6. **Win/Wake:** ready-all (`R`) AND every socket BFS-connected to `C0` in threaded graph (`C`); check after every state change; Wake starts ≤ 100 ms (within 200 ms), 300 ms brighten/quiet-dip lead-in, 1.8 s payoff, reveal. No lose state, no timer, no move limit, no score/stars.
7. **Hints:** free, unlimited; Nudge → Show → Story Outline; generated from canonical `solution`; if the board diverges, explains conflict + offers free undoable Reset-to-suggested then one legal step; never wrong; auto-assist chip after 3 invalid actions in 60 s, once per commission, never opens automatically.
8. **Undo/Reset/Pause:** 100-state exact undo; Reset free and itself undoable; confirm only > 4 actions; Pause/Back saves and resumes exact state; Quit to board saves in-progress board.
9. **Decoys:** shape-unusable or absent-from-rule + not adjacent to clasp; validator enforces; can never be part of a win.
10. **Controls `CTRL-01..18`:** drag/tap-select, rotate, lift, fuse, Thread mode, undo, reset, hint, Story Outline, pause/back, UI nav, story advance/skip, inspect, keyboard board focus, scroll, Final Choice. All have keyboard equivalents; touch targets ≥ 48 dp.
11. **States `SYS-001..012`:** Boot, Menu, Board, Preview, Intro, Active, Paused, Hint, Wake, Reveal, Complete, Final Choice/Epilogue.
12. **Objects `OBJ-001..018`:** normal/twin socket, clasp, plain/cracked groove, loose/locked gem, half gem, fused gem, thread, decoy, Story Rule card, hint/tutorial, Undo/Reset/Lift, tray, Crown Gem/socket, Stardust, Atlas page/letter/seal.
13. **Tutorial `TUT-001..012`:** one idea per prompt across C-01 (read/seat/turn/thread/wake), C-02 (Story Rule/decoy), C-03 (twin/fuse), C-04 (cracked + Lift/Undo/Reset), C-05 (hints), C-07 (two twins planning), C-24 (Love is the lens); skippable/replayable; sound-off, reduced-motion, 150 %, keyboard variants.
14. **Determinism:** no physics/randomness in rules; `BoardState` canonical JSON equality; Python `verify_commissions.py` **PASS 24/24** (816 canonical steps replayed); C# 100× repeat test specified (`TC-GP-001`).

## 6. Levels and content

*Owner: `levels.md`; data `data/commissions.json` (`starsetting-schema/1`); validation `tools/verify_commissions.py` PASS.*

| Chapter | Title | Commissions | Crown Gems / letters | Workshop tier |
|---|---|---|---|---|
| CH-01 | The Dust on the Bench | C-01..C-06 | CG-01 Aurora Opal (C-06), ML-01 | Dust-Stained Bench → Warm Atelier |
| CH-02 | The Unremembered Market | C-07..C-12 | CG-02 Tidal Moonstone (C-08), CG-03 Ember Garnet (C-12); ML-02, ML-03 | Warm Atelier → Starlit Workshop |
| CH-03 | The Star Makers' Archive | C-13..C-18 | CG-04 Deep Sapphire (C-14), CG-05 Verdant Jade (C-18); ML-04, ML-05 | Starlit Workshop → Star-Makers' Study |
| CH-04 | The Crown of Forgotten Stars | C-19..C-24 | CG-06 Sunfire Citrine (C-20), CG-07 Starheart Ruby (C-24); ML-06, ML-07 | Star-Makers' Study → Celestial Bench |

- **Data-validated totals:** 24 commissions; 24 Atlas pages; 7 Crown Gems; 7 letters; 55 commission-linked beats; 64 twin sockets; 68 decoys; 80 cracked grooves; 816 canonical operations; Stardust 541. **Tiers:** Tutorial 1, Easy 2, Medium 6, Hard 9, Expert 6. **Types:** tutorial 1, standard 12, relax 3 (C-05/C-15/C-22), story 7, finale 1 (C-24).
- **Difficulty sawtooth:** C-01 tutorial 3 sockets/2 pairs/95 % success/120 s → C-03 twin/fuse → C-04 cracks/decoy → C-05 relax → C-06 first crown capstone → C-07 two twins → C-09 7 sockets/Love in rule → C-12 8 sockets/3 twins → C-14 midpoint 4 decoys/4 cracks → C-15 relax → C-16 9 sockets/4 twins → C-18 9-socket capstone → C-19..C-24 Expert 9–10 sockets, up to 5 twins/5 decoys/6 cracks; C-22 relax; C-23 six fixed Crown Gems + 3 twin supports; C-24 Love-as-lens radial rule (50 % target, 480 s). All targets `ASM`.
- **8 full samples** in `levels.md` §4: C-01 (Tutorial), C-02 (Easy), C-04 (Medium, child's bracelet), C-05 (Relax), C-08 (Medium story, Odessa), C-12 (Hard story, Garnet Ring), C-20 (Expert story, Sunfire Brooch), C-24 (Expert finale, Starheart Ruby).
- **Content unit fields:** id/index/chapter/title/jewel_type/customer/place/tier/type/new_element/story_rule/story_beat_ids/atlas_page_id/memory_title/crown_gem_id/mother_letter_id/dust_reward/estimated_time_s/target_success/music_base/music_layer/board/sockets/edges/gems/solution/stats; exact validation rules in `levels.md` §3. A commission is rejected if unsolvable, ambiguous, uses a decoy, needs a cracked edge, has crossing/duplicate edges, contradicts hints or teaches a rule before its tutorial.
- **Pipeline:** author in `tools/build_commissions_data.py` (DSL) → `data/commissions.json` → `verify_commissions.py` → human play check → content playtest; versioned bundled data; schema fallback on unknown versions. Post-launch live ops `N/A`; optional Keepsake Update if greenlit (`release-legal.md` §2/§4).
- **Not yet verified:** human play check, actual first-try success/time, content playtest — `HOLD` (`OQ-013`).

## 7. Progression and economy

*Owner: `economy.md`; evidence `data/economy-sim-results.json`; simulator `tools/economy_sim.py` PASS.*

- **Currency:** `CUR-01` **Stardust** — fixed rewards only from first-time commission completion (10–40 each; **541 total**); no other source; replay gives 0. **Not currencies:** 7 Crown Gems, 24 Atlas pages, 7 Mother's Letters, 3 ending seals.
- **Sink:** 12 **cosmetic-only** Atelier restorations (`REST-01..12`), costs 12, 16, 20 (Ch1) / 24, 28, 32 (Ch2) / 36, 40, 44 (Ch3) / 48, 54, 62 (Ch4) = **416 total**. No gameplay power, hints, boosters, energy or paid currency.
- **Balance:** Ch1 earned 91 / cost 48; Ch2 126 / 84; Ch3 148 / 120; Ch4 176 / 164; whole game **541 earned / 416 cost / 125 surplus**; all 12 owned by **C-20** if buying as affordable. Story, hints, 7 Crown Gems, 3 endings and 24 Atlas pages need **0 Stardust**.
- **Simulator:** 10,000 runs, seed 20261230: 0 negative balances, 0 soft locks, 10,000/10,000 own all 12, end surplus 125 — **PASS**. Limitation: deterministic rewards mean only purchase order varies; no player-experience claim.
- **Unlock schedule:** `UNL-01..18` — chapters on capstones, Atlas/Atelier from day 1, Crown Gems at crown commissions, restorations by chapter, Final Choice after C-24, ending seals post-game; no time gates. Day 1/7/30 are player-paced descriptions, not targets. No streaks/dailies/notifications.
- **Anti-exploit:** completion flags source of truth; idempotent awards/purchases; purchase disabled when short; no clock dependency; save-tamper validated/repaired conservatively; no dominant strategy (cosmetics only).

## 8. Reward map and game feel

*Owner: `reward-map.md`; rules `references/game-feel-and-reward.md`. 24 rows `DM-001..024`; all have timing, ladder level, need+principle+evidence strength, non-colour backup and reduced-motion version.*

| Step | Trigger | Base / glow | Duration | Sound pitch | Haptic | Rows |
|---|---|---|---|---|---|---|
| 1 Set | Gem locks (notch = prong) | `#F6D98A` / `#FFE9A8` | 200 ms | C5 (`SFX-GP-005`) | HAP-002 | DM-004 |
| 2 Link | Legal thread drawn | `#FFC857` / `#FFF0B8` | 260 ms | D5 (`SFX-GP-008`) | HAP-003 | DM-005 |
| 3 Resonance chain | 3 or 5 connected threaded gems | `#FFE08A` / `#FFFBE0` | 380 ms | E5–G5–A5 / E5–G5–A5–B5–D6 (`SFX-GP-010/011`) | HAP-005 | DM-006, DM-007 |
| 4 Fuse | Twin halves fused | `#FF9FB2` / `#FFE3E8` | 440 ms | A5 + C#6 (`SFX-GP-013`) | HAP-004 | DM-008 |
| 5 Piece Wake | Win condition first true | `#FFF4D6` / local `#FFFFFF` | 1800 ms + 300 ms lead-in (200 ms audio quiet dip) | F-major add9 + music-box arpeggio (`SFX-GP-015`, fullest sound) | HAP-006 | DM-011 |
| 6 Crown / Ending | Crown Gem, chapter milestone, ending | `#FFF4D6` + seven emotion colours | 2200/2400/3200 ms | 7-note rising motif (`SFX-GP-017`) / ending swell (`SFX-UI-018`) | HAP-007/008 | DM-015, DM-017, DM-021, DM-023 |

- **Spacing:** intensity 4–6 never back-to-back: Wake (DM-011, L4) → Memory reveal (DM-012, L3) → Stardust/page (DM-013/014, L2–3); Crown Gem (DM-015, L5) → quiet Letter (DM-016, L2); chapter bloom (DM-017, L5) after closing; ending confirm (DM-021, L5) → Epilogue (DM-022, L3) → Atlas seal later (DM-023, L6).
- **Other rows:** pickup, rotate, soft refusal/comfort, lift/unthread, Story Rule insight, hints, Story Outline, Stardust count-up, Atlas page, Crown Gem, Letter, chapter bloom, Atelier purchase, Final Choice confirm, epilogue, ending seal, session closure. No reward is tied to payment or chance; previews match delivery; strongest colours reserve for hits.
- **Reduced motion / non-colour:** every row has static/text/outline substitute; no more than 3 flashes/s, no full-screen white flash; title/gem glow stays off text.

## 9. Screens and UI

*Owner: `screens-and-ui.md`; **22 screens**: `SCR-BOOT-01`, `SCR-MENU-01..04` (menu, Atlas, Atlas detail, Atelier), `SCR-MAP-01..02` (board, preview), `SCR-PLAY-01..08` (intro, Star-Setting, hint, reveal, complete, inspect, final choice, epilogue), `SCR-SYS-01..07` (pause, settings, consent, how-to, credits, save/error, confirm).*

- **Flow:** Boot → Menu → Board → Preview → Intro → Star-Setting → (Hint/Inspect overlays) → Wake → Reveal → Complete → Next/Return/Atelier; after C-24 → Final Choice → Epilogue → post-game Final Choice/Atlas; Pause overlay from any gameplay/story; Settings/Consent only from Settings; Confirm only for New Game or Reset > 4 actions. Back closes top popup, then parent; no dead ends. Rapid-tap debounce ≥ 300 ms; board rotate debounce 90 ms.
- **Not built (N/A):** shop/purchase/IAP, ads, daily rewards/daily puzzle/events, notifications, rate prompt, language picker (English only), parent gate (no purchases/links/ads/extra data), offline popup (fully offline).
- **Design system:** 2.5D "velvet storybook diorama"; 8 px button bevels, 6 px cards, 10 px popups; elevation 0–3; 6 px ink `#2A2238`; fixed 45° light; soft shadows (8,10) blur 14 at 38 % (popups 12,16,22 45 %; toasts 16,20,28 50 %); focus ring 4 px `#7FD8FF` on dark / `#2A7FA8` on parchment. Typography: **Fraunces** display (OFL; Title 64/72, Heading 40/48, H2 32/40), **Nunito Sans** body (OFL; Body 26/36, Story 28/40, Button 28/36, Caption 20/28, Number 36/44), 150 % large-text option, ≥ 40 % expansion headroom.
- **Reference layout:** 1920×1080 landscape; 8 px spacing scale; board at left x 80–1220 / y 160–980 (12×7 at 94 px cells), Story Rule + tray + controls right; safe areas 48 px sides/32 px top-bottom; supports 1280×720 to 3440×1440 and 2340×1080 notched phones; orientation locked landscape; board always fully visible (no player pan/zoom).
- **Measured contrast (`tools/check_contrast.py` PASS, 22 token pairs + 7 gem glyphs):** e.g., text_primary on parchment 12.76:1; text_secondary on parchment 6.49:1; text_on_dark on bg_deep 16.63:1; text_on_dark on surface_1 12.78:1; ink on primary 9.04:1; focus ring 11.10:1 dark / 8.53:1 panel / 3.76:1 parchment; error on parchment 6.26:1; disabled 4.64:1; all text pairs ≥ 4.5:1, UI/glyphs ≥ 3:1. Full table in `screens-and-ui.md` §5 and `accessibility-localization.md` §3.
- **Assets/components:** 42 UI base IDs / 67 outputs (`AST-UI-001..042` + state suffixes), 7 emotion symbols (`AST-UI-020..026`) always visible, 6 cut silhouettes, component table with states/dimensions/ANM/SFX. Unity plan: scenes Boot/MainMenu/CommissionBoard/StarSetting/Story/System; shared prefabs; sorting layers/HUD/popup/toast; addressables groups Core/Chapter1..4. Layout/keyboard/visual verification `HOLD`.

## 10. Art direction and assets

*Owner: `art-assets.md`; register `data/asset-register.csv` (236 rows); prompt pack `asset-engine.md`.*

- **Direction:** "velvet storybook diorama" — **tactile, luminous, velvet-warm, intricate, hopeful**. 6 reference images (velvet tray with lamp glow; paper-diorama workshop; opal macro; brass music box; Lumi paper-puppet portrait; lantern-lit market window). Palette anchors `#17162B/#221F3A/#2E294E/#3A335C/#F7EAD3/#EADBC0/#F2C14E/#FFE08A/#C99A2E/#58B6A8/#E8738A/#FF9FB2/#2A2238/#FFF7E8`. Seven emotion colours/symbols/cuts.
- **2.5D look (mandatory):** 2D art that reads as soft 3D, **not a 3D render**; fixed top-left 45° key light; 3–4 depth layers (shadow, body, inner highlight, optional rim); 6 px ink outline `#2A2238` + inner contour; 2–3 stop gradients; soft drop shadow (8,10) blur 14 px `#120F1F` 38 %; UI bevels 8/10/6/2–4 px; pressed buttons travel down by bevel height; elevation 0–3; parallax far 0.15 / mid 0.40 / near 0.80 / foreground 1.20; paused on popup/pause/focus loss.
- **Chapters × 4 layers:** CH-01 rooftops/moon, Coppergate shopfronts, dusty workshop wall, dust+lamp (`AST-ENV-001..004`); CH-02 market rooftops, awnings+lanterns, open window+charms, leaves+steam (`005..008`); CH-03 archive dome+star charts, shelves+orrery, pool+workbench, constellation motes (`009..012`); CH-04 oculus+stars, star-thread arches+looms, glass anvil+dais, star embers (`013..016`); gameplay tray `AST-ENV-017`. 17 environment outputs.
- **Inventory (236 visual outputs):** UI **67**; ENV **17**; CHAR **33** (Lumi 8, Tobin 5, Odessa 4, Pip 4, Mira 3 + 9 client portraits); JWL **48** (24 broken/restored pairs `AST-JWL-001..048`); OBJ **45** (neutral crystal cuts loose/locked, half gems, socket frames, twin socket, clasp, grooves, cracked overlay, tray dish, 7 Crown Gem icons); REST **12**; VFX **12**; STORE **2**. Plus **7** generated character sheets, **101** SFX variants, **14** music tracks = **358 generated outputs**; **112 source-only** (2 OFL fonts, 103 procedural ANMs, 6 screenshots, 1 video storyboard). Coverage **PASS — zero missing prompts**.
- **Budgets (`ASM`):** initial install ≤ 200 MB Android / ≤ 250 MB iOS / ≤ 600 MB desktop; texture memory ≤ 120/160/200/250 MB (low/mid/high/desktop); draw calls ≤ 60 gameplay / ≤ 25 UI; pooled particles (Wake 24 max); 30-min soak. Naming/atlas/compression/import standards and `TEMP-ASSET` policy in `art-assets.md` §5.
- **Not yet produced/reviewed:** all final art, visual consistency/2.5D review, in-engine checks — `HOLD`.

## 11. Animation, audio and haptics

*Owner: `animation-audio.md`; data `data/animation-audio.json`; prompts `asset-engine.md`.*

- **Counts:** **110 `ANM`** = 7 generated character sheets (`ANM-CHAR-001..007`: Lumi idle/celebrate/hint-point, Tobin laugh, Odessa appraise, Pip cheer, Mira memory glow) + 103 procedural; UI 22, MAP 8, PLAY 20, CHAR 14, VFX 12, CAM 5, AMB 17, TUT 6, END 6. **51 SFX bases → 101 variant outputs** (UI 18 bases/38 outputs; GP 20/43; CHAR 9/18; AMB 4/4). **14 `MUS`** (menu, board/Atelier, 4 chapters × base+Starlight layer, memory reveal, final choice, epilogue, credits). **8 `HAP`**.
- **Rules:** feedback ≤ 100 ms; buttons have idle/hover/focus/press (8 px travel, 70 ms)/release (160 ms spring)/disabled/success/error; every background/foreground layer has an `ANM-AMB-*` loop; chains use rising major-pentatonic notes (C5→D5→E5–G5–A5→B5/D6), 3–4 SFX variants ±2–4 %; 200 ms quiet dip before Wake; Wake/Crown are fullest sounds; chapter Starlight layers fade in 600 ms at 3+ chain/Fuse/win and out 800 ms.
- **Mix/loudness:** Music −6 dB default, SFX −3, UI −4, Characters −5, Ambience −12, Master 0; music −16 LUFS (MUS-011 −18 under text; MUS-014 −15), true peak < −1 dBTP; SFX peak ≤ −3 dBFS; ≤ 16 voices with priority steal; audio focus fade 150 ms; sound-off substitutes for every critical cue; haptics off by default, independent toggle, no haptic on invalid actions.
- **Not yet produced/tested:** all audio/animation files, trigger/timing/loudness/sound-off tests — `HOLD`.

## 12. Technical plan

*Owner: `technical-plan.md`.*

- **Baseline:** Unity **6 LTS (6000.3 LTS family; confirm exact patch at bootstrap, OQ-016)** + **URP 2D Renderer**, IL2CPP; Android 10 (API 29) min/target latest required at submission, iOS 16+, Windows 10/11 x64, macOS 12+ universal; Input System; TextMeshPro/UGUI; Addressables; Unity Localization; Unity Test Framework; JSON content validated then imported to ScriptableObjects; Git LFS for source art. Versions/licences verified at bootstrap (`POL-010`).
- **Architecture:** `Game.Domain` (BoardRules, BoardState, HintPlanner, EconomyLedger — no UnityEngine), `Game.Application` (CommissionSession, HintService, EconomyService, ProgressionService, StoryService, TutorialService), `Game.Infrastructure` (atomic save/migrations, settings, consent, analytics wrapper/queue, lifecycle, asset loader, error reporter), `Game.Presentation` (BoardView, ScreenManager/popup stack, AnimationDirector/VFX pool, AudioManager, ParallaxRig, overlays), `Game.Content` (ScriptableObjects), `Game.Editor` (importer/validators/build scripts), `Game.Tests`. 25 systems with interfaces, failure/offline behaviour and test hooks in `technical-plan.md` §2.
- **Save (`save_v1.json`, ≤ 256 KB, `.bak`):** fields: schema_version, game_version, completed_commissions, in_progress board/mode, dust, owned_restorations, atlas_pages, crown_gems, mother_letters, beats_seen/skipped, ending_seen, post_game, tutorial_flags, settings, consent, story_flags, optional stats. Autosave after every board command (debounce ≤ 500 ms), completion, purchase, settings/consent, beat, ending; temp-write + fsync + backup + atomic replace; corruption recovery; migration chain (v1→v2 fixture example); no clock dependency; offline/no cloud (uninstall clears save, stated in FAQ).
- **Determinism:** physics N/A; no `Random` in Domain; canonical JSON equality; Python replay PASS 24/24; C# repeat test specified; cosmetic RNG isolated.
- **Budgets (`ASM`):** 60 FPS target / 30 FPS floor; cold start ≤ 4.0 s low-end / ≤ 2.5 s mid; commission load ≤ 1.5 s low-end; reset/resume ≤ 0.5 s; working memory ≤ 300/450/600/900 MB (low/mid/high/desktop); 0 B/frame GC steady; texture ≤ 120–250 MB; audio ≤ 40 MB; install ≤ 200 MB Android/iOS (verify policy), ≤ 600 MB desktop; 30-min soak. No WebGL target.
- **CI/build/release:** Python validators → content import/validation → EditMode → PlayMode smoke → per-platform builds (IL2CPP; `jewelry-master-<platform>-<version>+<build>-<sha>`) → size/strip check → artifacts/tag; staged rollout 10→50→100 %; rollback previous store release/bundled content fallback. Debug menu (jump, auto-solve, grant dust, unlock, mark beats, endings, corrupt save, force focus loss, state/FPS overlay) is `#if DEVELOPMENT_BUILD/UNITY_EDITOR` only and excluded from release; strip proof `HOLD` until CI runs.
- **Not yet executed:** Unity bootstrap, builds, device profiling, soak, PlayMode/EditMode tests, strip proof — `HOLD` (`OQ-013/OQ-014/OQ-016`).

## 13. Accessibility and localization

*Owner: `accessibility-localization.md`; contrast evidence `data/contrast-results.json`.*

- **Measured contrast PASS:** 22 token pairs + 7 gem glyph pairs, 0 failures (same measured values as §9). Only contrast is measured by script; all other a11y checks are specified.
- **Requirements:** colour never sole signal (7 emotion symbols always on + 6 cut silhouettes + labels); colourblind simulation pass; sound-off full completion with substitutes for every critical cue; reduced motion removes camera moves/slow-mo/particles/parallax/ambient drift/button bounce with static substitutes; 150 % text without clipping/lost actions; keyboard-only complete flow (`Tab/arrows/Enter/R/Backspace/F/T/H/I/Ctrl+Z/Shift+R/Esc`); screen-reader labels/roles/states incl. board announcements; ≥ 48×48 dp targets, ≥ 8 dp spacing, one-hand phone landscape; high-contrast toggle; haptics toggle; photosensitivity ≤ 3 flashes/s and no full-screen white flash (aurora ≤ 1 Hz, local Wake glow); captions/text alternatives; accessible tutorial (standard, sound-off, reduced motion, 150 %, keyboard); safe pause/exit.
- **Settings:** Master/Music/SFX, Haptics (off default), Reduce motion (off), Larger text 150 % (off), High contrast (off), Symbols always on; consent separate (`SCR-SYS-03`).
- **Localization:** **English only at launch** (`ASM-012`; OQ-009), every string keyed (`ui.*`, `story.stb_NNN.l1/l2`, `letter.*`, `atlas.*`, `tutorial.*`, `atelier.*`, `ending.*`, `board.helper.*`); fonts Fraunces + Nunito Sans (OFL, Latin coverage, fallbacks); ≥ 40 % expansion headroom + pseudo-localization test; RTL-ready key/layout plan (not launched); number/plural formatting; no baked text in images except exact title logo/store art; workflow extraction → pseudo-loc → translation → in-context QA → store metadata.
- **Not yet verified in build:** colourblind sim, sound-off, reduced motion, 150 %, keyboard, screen reader, targets/reach, photosensitivity, pseudo-loc, missing glyphs — `HOLD`.

## 14. Analytics and privacy

*Owner: `analytics-privacy.md`; 25 events `ANL-001..025`.*

- **Model:** premium offline single-player; **Analytics** and **Diagnostics** are separate, **opt-in, default off**, PII-free; no ads/IAP/accounts/cloud/notifications. Entry only via Settings → Privacy & Consent (`SCR-SYS-03`); accept and "Turn both off" equally easy; no events/queue before consent; withdrawal stops events and discards unsent queue; no PII/location/contacts/camera/mic/ad ID; install-scoped random ID only for dedupe.
- **Events:** app_open, first_open, session_start, session_end, tutorial_step, tutorial_complete, commission_start, commission_complete, commission_quit, hint_opened, hint_action_shown, hint_auto_applied, reset_used, undo_used, invalid_action, story_beat_seen, story_beat_skipped, atelier_opened, restoration_purchased, crown_gem_acquired, ending_chosen, ending_epilogue_viewed, setting_changed, consent_changed, error_logged (Diagnostics only). 24 Analytics + 1 Diagnostics; no ad/purchase/notification/daily events exist.
- **Queue/transport:** per-category queue max 100, drop oldest, atomic local persistence, dedupe key, backoff retry, old events dropped; abstract wrapper/transport, **no vendor named**; sanitized error logs only (category/code/recoverable); no stack traces/paths/PII.
- **KPIs (all targets `ASM`, not measured):** tutorial completion ≥ 85 % (warn < 75 %), C-01 completion ≥ 90 % (warn < 80 %), per-commission completion ≥ 85 % Easy / 65–75 % Hard-Expert, quit-at-board ≤ 8 % (warn > 15 %), hint usage 15–40 %, auto-assist ≤ 20 %, invalid reasons, story skip ≤ 20 %, Atelier engagement 35–65 %, accessibility adoption observed, D1/D7/D30 exploratory only, session median 8–18 min, crash-free ≥ 99.5 %, Thank You Test ≥ 80 %. Warning → fix design (tutorial/hints/difficulty/copy), never add pressure/ads.
- **Not yet verified:** consent/queue/schema build tests and legal privacy review — `HOLD` (`OQ-010/OQ-015`).

## 15. QA, validation and gate outcomes

*Owner: `test-notes.md`; requirements `registers/requirements.md`; traceability `registers/traceability.csv`.*

- **99 test cases across 16 areas:** UI 10, GP 20, TUT 6, DAT 5, PRG 6, SAV 6, ANI 5, AUD 5, A11Y 10, ANL 5, PRF 5, PLT 4, ART 3, REL 3, ETH 4, LOC 2. Each has steps, expected result, REQ links, priority, platforms; ads/IAP/notifications suites N/A (absence tested by TC-ETH-001).
- **Prototype (Gate 4):** 3-commission greybox (`CN-01-01`, `CN-01-03`, `CN-01-04`) with real rules/hints/Wake/save and placeholders; 5 target players; thresholds: ≥ 4/5 understand first two commissions unaided, ≥ 4/5 explain legal thread, ≥ 4/5 want more, median enjoyment ≥ 4/5, median fairness ≥ 4/5, 0 crashes/P0, Thank You ≥ 4/5. **Outcome: `HOLD — awaiting prototype test results`** (no build/playtest; OQ-013). Placeholders mapped in `test-notes.md` §5.2; none ship.
- **Playtest protocol:** ≥ 2 rounds (prototype + content/vertical slice), 5–8 participants per round, ≥ 2 accessibility/low-skill testers, consent/guardian consent, tasks/observes/measures, privacy, re-test with ≥ 3 new/returning testers after any failed threshold.
- **Executed data-level evidence (2026-12-30, this run):** `build_commissions_data.py` → 24/541 dust; `verify_commissions.py` PASS (24/24, 24 Atlas, 7 CG, 7 ML, 55 beats, 64 twins, 68 decoys, 80 cracks, 816 steps); `build_animation_audio.py` → 110 ANM/7 sheets/103 procedural, 51 SFX bases/101 outputs, 14 MUS, 8 HAP; `build_assets.py` → 236 visual + 7 + 101 + 14 = 358 generated, 112 source-only, zero missing prompts; `economy_sim.py` PASS 10,000 runs; `check_contrast.py` PASS 22+7; `validate_package.py` PASS (final check count in `PROGRESS.md`). These validate data/specs/math/consistency only — not gameplay/build/playtest.
- **Gate 4/6 outcomes:** Gate 4 `HOLD — awaiting prototype test results`; Gate 6 **`HOLD — verification pending`** — required items: Unity bootstrap + 99 tests with 0 P0/P1; device/perf/soak; accessibility verification; consent/privacy/legal; store assets/policy live checks; IP/licence sign-off; Gate 4 PASS; content playtest Thank You ≥ 4/5 (`test-notes.md` §6.2).

## 16. Release, legal and production

*Owner: `release-legal.md`; policy register `POL-001..012`; risk register `RSK-001..015`.*

- **Business model:** premium one-time purchase, full 24-commission game, all 7 Crown Gems, 3 endings, hints, Atlas and all 12 restorations included; no ads/IAP/subscriptions/live ops/notifications/external links in app; suggested mid price $9.99–$14.99 (ASM; store sets local price).
- **Policy:** 12 entries Google Play, Apple App Store, ESRB/PEGI/IARC, GDPR/CCPA/COPPA, Unity LTS, store truthfulness, staged rollout — all with source URL, date 2026-12-30, conservative value, owner, next review; **live verification `HOLD`** ("verify current platform policy").
- **Production:** MVP = full game; cut list (cosmetics/portraits before any commission; never cut C-24/endings); optional Updates 1–3 (Keepsake 4 side commissions, localization, art/archive; no live ops/FOMO). DoD for feature/commission/screen/asset/build. RACI roles (Product/design, Unity tech lead, 2D artist/UI, contract audio, QA, producer, legal/privacy, accessibility). Milestones (ASM): M0 2-day paper spike → M1 design baseline → M2 greybox P1/Gate 4 weeks 1–3 → M3 vertical slice Ch1 weeks 4–9 → M4 content production weeks 10–21 → M5 beta/QA weeks 22–25 → M6 soft launch weeks 26–29 → M7 launch week 30 → M8 90-day post-launch weeks 31–43. Budget planning range ≈ $196k–$355k (ASM, not a quote). Risk register 15 rows (RSK-001..015); open questions OQ-001..016.
- **Store assets/copy:** app icon `AST-UI-001`, feature `AST-STORE-001` 1024×500, key art `AST-STORE-002` 1920×1080, 6 real screenshots (`AST-SHOT-001..006`), 15–30 s real-capture video storyboard (`AST-VIDEO-001`), short description "Restore heirlooms. Set their stones. Bring the stars back.", long description + 6 feature bullets + keywords + category Puzzle/Adventure + What's New template + age rating prep (E/PEGI 7 target). No badges/prices/ratings/fake gameplay.
- **Soft launch/90-day:** 2–4 weeks Android English markets, staged rollout, gates Proceed/Tune/Fix/Stop (ASM); weeks 1–2 stability, 3–4 tune from opt-in data, 5–8 optional Update 1, 9–12 Update 2 + review; rollback previous store release/local content-pack fallback; review response 3 business days; no fake urgency/guilt.
- **Legal/privacy:** age rating/descriptors; privacy policy outline; data inventory (event data optional, install ID optional, local save required-local, support correspondence optional; no PII/location/contacts/camera/mic/ad ID); consent flow; ad/IAP disclosure **none**; licence register **LIC-001..012** (Fraunces OFL, Nunito Sans OFL, Unity/Input/URP/TMP/Addressables/Test Framework, generated art, generated audio, original story/data, Python tooling); IP/trademark search owner/status **HOLD**; support/incident process; human sign-off table all **HOLD** except package author.
- **Not yet verified:** policy live checks, trademark search, privacy/legal sign-off, support/privacy URLs, final store assets — `HOLD` (`OQ-011/OQ-014/OQ-015`).

## 17. Reuse and asset engine

- **Reuse audit (`reuse-register.csv`, 24 rows):** 3 org/tooling entries — `ORG-PIPE-01` WaterWheelSite/unity-publishing-pipeline (`CONFIGURE`, later at bootstrap), `ORG-SKILLS-01` game-dev-unity-skills (`REUSE` as read-only reference), `ORG-PKG-01` sibling Python stdlib generators/validators pattern (`CONFIGURE`/adapted); 21 `NEW` — 20 game systems/components (`GAME-RULES-01`, `GAME-HINT-01`, `GAME-SESSION-01`, `GAME-SAVE-01`, `GAME-ECON-01`, `GAME-PROG-01`, `GAME-STORY-01`, `GAME-UI-01`, `GAME-BOARDVIEW-01`, `GAME-TUTORIAL-01`, `GAME-SETTINGS-01`, `GAME-AUDIO-01`, `GAME-ANIM-01`, `GAME-ANALYTICS-01`, `GAME-CONSENT-01`, `GAME-LOCALIZATION-01`, `GAME-LIFECYCLE-01`, `GAME-ERROR-01`, `GAME-ASSETLOAD-01`, `GAME-CONTENT-01`) and `ASSETS-01` (all visual/audio assets). No runtime code/art/audio existed to reuse (FACT-PROJECT); no component claimed without evidence.
- **Asset engine (`asset-engine.md`):** **358 generated prompt rows** — 236 visual (Batches 1–8: UI 67, ENV 17, CHAR 33, JWL 48, OBJ 45, REST 12, VFX 12, STORE 2) + 7 character animation sheets + 101 SFX variants + 14 music tracks/layers — plus **112 source-only items** (2 fonts, 103 procedural ANMs, 6 screenshots, 1 video storyboard). Coverage audit **PASS — zero missing prompts; zero prompt check failures**; no `TEMP-ASSET` final asset. Built by `tools/build_assets.py` from `data/commissions.json` and `data/animation-audio.json`.

## 18. Registers snapshot

*All registers are current at 2026-12-30. Counts are verified by `tools/validate_package.py`.*

| Register | Count | Status |
|---|---|---|
| Requirements `registers/requirements.md` | **33** (`REQ-001..033`) | Specified; build verification `HOLD` |
| Assumptions `registers/assumptions.md` | **23** (`ASM-001..023`) | Active — unconfirmed defaults |
| Decision log `registers/decision-log.md` | **23** (`DEC-001..023`) | Approved 2026-12-30 |
| Open questions `registers/open-questions.md` | **16** (`OQ-001..016`) | 15 open, 1 resolved (`OQ-007` repo public); OQ-013 blocks Gate 4; OQ-014/015 block release |
| Risk register `registers/risk-register.md` | **15** (`RSK-001..015`) | Open, mitigations active |
| Policy register `registers/policy-register.md` | **12** (`POL-001..012`) | Active; live verification `HOLD` |
| Ethics Audit `ethics-audit.md` | **34** rows (`ETH-001..034`), EQ-01..21 all covered | All PASS at design, 0 open FIX; build re-audit `HOLD` |
| Reward map `reward-map.md` | **24** (`DM-001..024`) | Specified |
| Analytics events `analytics-privacy.md` | **25** (`ANL-001..025`) | Specified |
| Licence register `release-legal.md` §5.6 | **12** (`LIC-001..012`) | Specified/verify at download |
| Reuse register `reuse-register.csv` | **24** (3 org/tooling + 21 NEW) | Complete for Gate 2 |
| Deliverable manifest `deliverable-manifest.md` | **30** (`DEL-001..030`: 26 Written, 4 N/A) | Complete |
| Traceability `registers/traceability.csv` | **217** rows | Generated by `tools/build_traceability.py` |
| Test cases `test-notes.md` | **99** across 16 areas | Specified; 0 executed in a build |
| Commissions `data/commissions.json` | **24** (`CN-01-01..CN-04-24`) | **Tested (data)**: replay PASS 24/24 |
| Screens `screens-and-ui.md` | **22** (`SCR-*`) | Specified |
| Story beats `narrative.md` | **67** (`STB-001..067`) + 7 letters + 3 endings | Specified (55 linked beats data-tested) |
| Assets `data/asset-register.csv` / prompts | **236** visual outputs; **358** generated rows; **112** source-only | Prompt coverage PASS (data); final art `HOLD` |
| Animation/audio/haptics | **110** ANM (7 sheets + 103 procedural), **51/101** SFX, **14** MUS, **8** HAP | Specified in prompts/docs; production `HOLD` |

**Key open `ASM` (all 23 active):** Standard preset; mobile landscape + desktop; premium one-off; 10+ rating E/PEGI 7; 24 commissions / 7 gems / 3 endings; 10–15 min sessions; no fail/timer/free hints; 2.5D rendered-2D; Star-Setting rule set; difficulty targets; story/cast/endings; English-only; small team 9–12 months; opt-in analytics; art direction; audio direction; Stardust 541/416; performance budgets; accessibility defaults; Unity 6 LTS/URP 2D; mid price/2–4 week soft launch; no voice; linear + one final choice. **Key `OQ`:** OQ-001 preset; 002 platforms; 003 business model; 004 audience; 005 scope/story; 006 art; 007 repo visibility (resolved — public); 008 team/budget; 009 languages; 010 analytics/legal; 011 price/soft launch; 012 audio route/licence; 013 Gate 4 prototype; 014 Gate 6 verification; 015 legal/IP; 016 Unity patch. **Key `RSK`:** 001 core loop not fun; 002 tutorial overload; 003 difficulty spikes; 004 hint trust; 005 narrative pacing; 006 art scope; 007 audio scope; 008 low-end performance; 009 save corruption; 010 policy/store rejection; 011 accessibility defects; 012 economy soft lock; 013 schedule/budget; 014 localization cost; 015 IP/naming. **Key `DEC`:** 001 repo; 002 Standard preset; 003 Star-Setting; 004 no fail/free hints; 005 24 commissions/7 gems; 006 emotion/gem map; 007 2.5D landscape; 008 premium; 009 3 endings; 010 Stardust cosmetic; 011 opt-in analytics; 012 English only; 013 art direction; 014 audio direction; 015 Unity baseline; 016 67 two-line beats; 017 canonical hints/divergence; 018 decoy rule; 019 tooling; 020 generated prompt pack; 021 no external links; 022 isolate workspace package; 023 public repo after review.

## 19. Traceability

- **File:** `registers/traceability.csv` — **217 rows** (Standard: core requirements + entity families), generated by `tools/build_traceability.py`; columns requirement → design → system → component → asset/data → test → status → evidence.
- **Coverage:** 33 requirement rows; 24 commission rows (`Tested (data)`, evidence `verify_commissions.py PASS`); 4 chapter rows; 5 characters; 9 clients; 8 story families; 3 endings; 22 screens; 5 mechanics/state families + controls/objects/tutorial/economy/queue families; 24 reward rows; 25 analytics rows; 9 animation families; 6 audio families; 10 asset families; policy/risk/licence/ethics families; 16 test families; 8 tools. Every `REQ-001..033` appears; every traceability `requirement_id` token resolves; every screen `SCR-*`, commission `CN-*`, reward `DM-*`, analytics `ANL-*` resolves (validated by `tools/validate_package.py`).
- **Resolution rules:** all IDs in `registers/id-registry.md`; changed IDs must update every file/data/test/traceability and be recorded in a `DEC`; missing links are defects fixed before Checkpoint 2 — validator confirms none remain at design/data level.

## 20. Deliverable manifest summary

*Owner: `deliverable-manifest.md`; 30 rows (`DEL-001..030`).*

- **Written (26):** GAME-DESIGN, PROGRESS, profile (+ JSON), module-activation, reuse-register, mechanics, reward-map, ethics-audit, test-notes, screens-and-ui, levels (+ commissions.json), narrative, economy (+ sim results), art-assets (+ register), animation-audio (+ JSON), technical-plan, accessibility-localization (+ contrast results), analytics-privacy, release-legal, asset-engine, registers, manifest, data files, tools, README/.gitignore.
- **`N/A — reason` (4):** `simulation.md` (deterministic rules only, no autonomous systems), `ai-procedural.md` (all content handcrafted), `monetization.md` (premium one-off, no ads/IAP/live ops), `retention.md` (no daily loop/streaks/events/notifications).
- **Not delivered (correctly `HOLD`):** Unity project/scripts/scenes, generated art/audio files, built apps, executed test/playtest logs, store listings, legal/IP sign-offs. These are next actions in `PROGRESS.md`, not claimed complete.

## 21. Final self-check

### 21.1 Gate status
| Gate / checkpoint | Status | Evidence |
|---|---|---|
| Gate 1 — Understand (Checkpoint 1) | **Complete (design)** | `profile.md`, `module-activation.md`, `data/profile.json`, registers; falsifiable hypothesis; 19/4/0 routing |
| Gate 2 — Reuse audit | **Complete** | `reuse-register.csv` 24 rows, evidence-based |
| Gate 3 — Design (Batches A–D; Checkpoint 2) | **Complete (design)** | 19 active module files + mandatory `asset-engine.md` + data/registers; 4 N/A omitted with reasons |
| Gate 4 — Prototype (Checkpoint 3) | **`HOLD — awaiting prototype test results`** | No build/playtest; protocol `test-notes.md` §5; OQ-013 |
| Gate 5 — Production plan & traceability | **Complete (design)** | `traceability.csv` 217 rows; production plan in `release-legal.md` §2 |
| Gate 6 — Release readiness (Checkpoint 3) | **`HOLD — verification pending`** | No builds/tests/devices/legal/IP/human sign-off; required list `test-notes.md` §6.2 |

### 21.2 "Done when" checklist (SKILL)
- [x] Output root defaulted to `C:\Work\Game-dev\jewelry-master\.docs\gameplan\` and recorded in `PROGRESS.md`; existing workspace-root package not overwritten; no save-location question asked.
- [x] Gates completed/held in at most three checkpoints; Gate 4/6 honestly `HOLD` with evidence/verification listed; one-go mode with no `"continue"` waits.
- [x] Every Deliverable Manifest item is `Written` or `N/A — reason` (26 Written, 4 N/A, 0 blank).
- [x] Every linked active module has its file; no rule/number duplicated without an owning file (owner references throughout); all 4 N/A modules omitted with reasons.
- [x] All registers current; traceability meets Standard (core requirements + entity families, 217 rows); Ethics Audit 34 rows covering EQ-01..21 all PASS at design, 0 open FIX.
- [x] `GAME-DESIGN.md` is the complete current master document; `asset-engine.md` exists with **358** generated prompt rows + **112** source-only and coverage **PASS — zero missing prompts**.
- [x] Final handoff (§22) gives output path, folder tree, open `ASM`/`POL`/`OQ`/`DEC`/`RSK` counts/owners and exact next actions.
- [x] No PII in package; no vendor names; no fabricated tests/builds/playtests/policies; no guaranteed retention/revenue/addiction claims.
- [x] Tool validation executed: data tools PASS as listed in §15; build-level verification remains `HOLD` (never claimed).

### 21.3 Open items summary (handoff)
- **ASM 23 active** (unconfirmed defaults; see `registers/assumptions.md`); **POL 12** active with live verification `HOLD`; **OQ 16 rows (15 open, 1 resolved — OQ-007)**; **DEC 23**; **RSK 15 open**; **ETH 34 PASS at design / 0 open FIX**; **TC 99 specified / 0 executed in a build**.
- **Exact next actions (owner):**
  1. Product owner: review/confirm `ASM-001..023` and answer `OQ-001..008` (scope, platforms, business model, audience, art, team); repository visibility is already resolved (public — OQ-007).
  2. Technical lead + producer: fix exact Unity 6000.3.x patch/package versions (OQ-016); bootstrap `UnityProject/`; wire CI validators + EditMode/PlayMode; adopt/adapt `ORG-PIPE-01` after inspection.
  3. Product + QA: build the 3-commission greybox prototype (C-01, C-03, C-04) and run the 5-player Gate 4 playtest; record actual result (`PASS`/`REVISE`/`HOLD`/`CANCEL`) against `test-notes.md` §5 (OQ-013). **Do not scale content before Gate 4 passes or is revised and re-tested.**
  4. Art + audio leads: produce Batch 1–11 assets from `asset-engine.md` in milestone order (UI/OBJ/JWL Ch1 first), review against `TC-ART-002`, replace all `TEMP-ASSET`s.
  5. Producer + legal: verify `POL-001..012` live, commission trademark/IP search, privacy policy/support URLs, age-rating questionnaires, licences/AI-content disclosure, human sign-offs (OQ-010/OQ-011/OQ-012/OQ-015).
  6. QA + technical: execute the 99 test cases, accessibility/performance/soak/lifecycle matrices, store asset captures and soft launch; then update Gate 4/6 statuses with evidence.
  7. Owner: any change to preset/platforms/business model/scope → update `DEC`, registers, affected files/data, re-run validators (`build_commissions_data.py`, `verify_commissions.py`, `build_animation_audio.py`, `build_assets.py`, `build_traceability.py`, `economy_sim.py`, `check_contrast.py`, `validate_package.py`).

## 22. Final compliance note and handoff

**Compliance note.** This master document, together with the owning files it indexes, is the complete **Standard-preset design and implementation plan** for *Jewelry Master — The Crown of Forgotten Stars* at design/data level. All 19 active modules have their required deliverables; the 4 N/A modules have explicit reasons; every generated asset has a prompt; data-level tools pass. **No Unity build, generated art/audio file, automated gameplay test, playtest, device performance run, store submission, legal/IP clearance or human sign-off exists; Gate 4 is `HOLD — awaiting prototype test results` and Gate 6 is `HOLD — verification pending`.** Nothing in this package should be read as a claim of release readiness, measured player response, or guaranteed retention/revenue.

**Output path:** `C:\Work\Game-dev\jewelry-master\` (repo root) → `.docs/gameplan\` (package) and `tools\` (validators).
**Repository:** `https://github.com/WaterWheelSite/jewelry-master` (public since 2026-12-30; docs committed/pushed as recorded in `PROGRESS.md`).
**Folder tree:**
```text
jewelry-master/
├── README.md
├── .gitignore
├── tools/
│   ├── build_commissions_data.py   ├── verify_commissions.py
│   ├── build_animation_audio.py    ├── build_assets.py
│   ├── build_traceability.py       ├── economy_sim.py
│   ├── check_contrast.py           └── validate_package.py
└── .docs/gameplan/
    ├── GAME-DESIGN.md  PROGRESS.md  profile.md  module-activation.md  deliverable-manifest.md  reuse-register.csv
    ├── mechanics.md  reward-map.md  ethics-audit.md  test-notes.md  levels.md  narrative.md  economy.md
    ├── screens-and-ui.md  art-assets.md  animation-audio.md  technical-plan.md  accessibility-localization.md
    ├── analytics-privacy.md  release-legal.md  asset-engine.md
    ├── data/ commissions.json  asset-register.csv  asset-prompts.json  asset-counts.json  animation-audio.json
    │         profile.json  economy-sim-results.json  contrast-results.json
    └── registers/ requirements.md  id-registry.md  assumptions.md  decision-log.md  open-questions.md
                   risk-register.md  policy-register.md  traceability.csv
```
**Final handoff:** design complete for review; next human step is to confirm the assumptions/open questions, then run the Gate 4 prototype. Everything else (vertical slice, content production, beta, launch) is scheduled in `release-legal.md` §2 and tracked in `PROGRESS.md`.

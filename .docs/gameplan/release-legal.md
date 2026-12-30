# Release, Legal and Production

Owner module: `modules/release-and-legal.md` (Standard preset = checklist-level outputs). Policy register: `registers/policy-register.md`. Risk register: `registers/risk-register.md`. Open questions: `registers/open-questions.md`. Ethics summary: `ethics-audit.md` (34 PASS at design, 0 open FIX). This file covers policy summary, MVP/cut list, backlog, RACI, milestones, budget assumptions, store/launch assets, copy, video storyboard, soft launch, 90-day plan, privacy/data inventory, licence register, IP clearance, support/incident handling. **No legal/policy live check, IP clearance or human sign-off has been executed; all are `HOLD` (OQ-014, OQ-015).**

## 1. Policy summary

- 12 policy entries (`POL-001..POL-012`) cover Google Play listing/data-safety/target API/families, Apple App Review/App Privacy/HIG, ESRB/PEGI ratings, multi-region privacy (GDPR/CCPA/COPPA), Unity/platform minimums, store asset truthfulness and staged rollout. Source URLs are official landing pages; **all rows are "not live-verified — verify current platform policy"** and must be re-checked by the owner before submission (next review dates in the register; `TC-REL-001`).
- Conservative values are used wherever a current limit is uncertain (e.g., icon/feature sizes, data-safety declarations, age rating, target API, soft-launch claims). No ad SDK, ad network, mediation tool or analytics vendor is named anywhere in the package.
- Business model (ASM-003, DEC-008): **premium one-time purchase**, full game included, **no ads, no IAP, subscriptions, live ops, notifications or external links**. All 24 commissions, 7 Crown Gems, 3 endings, 24 Atlas pages, 7 letters, free hints and 12 cosmetic restorations are included; no paid randomness or paid hints exist (ETH-001/012/013/021/025).
- Compliance sign-off owner: **Producer + legal/privacy reviewer**; sign-off is `HOLD` until OQ-015 closes.

## 2. Production plan and scope

### 2.1 MVP scope and cut list
- **MVP / launch scope (the full premium game):** 4 chapters × 6 commissions = 24 commissions; 24 Atlas pages; 7 Crown Gems; 7 Mother's Letters; 67 story beats; Final Choice + 3 endings; 12 cosmetic Atelier restorations; 12-step tutorial; free hints/Undo/Lift/Reset; Accessibility settings; opt-in analytics/diagnostics; 22 screens; 236 visual outputs (or their final produced equivalents); 7 character sheets; 51 SFX bases → 101 variants; 14 music tracks/layers; 8 haptics; Android 10+, iOS 16+, Windows 10/11, macOS 12+.
- **MVP cut list (what ships first if schedule slips; cuts are scope decisions via `DEC`):**
  - If Chapter 4 overruns, **defer C-21..C-23 polish/art** but never cut C-24 or any ending; hold launch until all 24 commissions are validated and playable (no partial story at launch). Better cuts: reduce optional Atelier restorations from 12 to 8 (drop REST-06/08/11/12; keep 3 per chapter minus 1) **before** cutting any commission; reduce client portraits from 9 to 6 (reuse silhouettes for the rest); simplify store art to 2 images; no voice acting (already none).
  - Out of MVP and never required: WebGL, gamepad, multiplayer/social, leaderboards, cloud save, accounts, localization beyond English, live ops/events, photo mode, extra languages, DLC.
- **Post-launch backlog (updates 1–3; only if greenlit; no live ops/FOMO):**
  1. **Update 1 (weeks 5–8): Keepsake Update** — 4 side commissions (new storylets, same Star-Setting DSL, 4 JWL pairs, ~+35–45 s play each) + 4 new Atelier items; no new currency, no events, no time limits; free content patch if approved.
  2. **Update 2 (weeks 9–12): Accessibility & Localization Update** — additional launch languages (e.g., Spanish, French, German, Portuguese, Japanese — `OQ-009`), full RTL if Arabic is added, new accessibility review, optional colourblind simulation improvements; content unchanged.
  3. **Update 3 (post-90 days, optional): Art & Archive Update** — concept-art gallery/Atlas zoom, additional music layer for the Archive, photo-mode not planned; no paid gameplay advantages, no gacha/ads.
  - Each update has a go/no-go gate based on opt-in telemetry/reviews and must keep the base game complete offline for existing owners. No paid-only progress; no timer/FOMO.

### 2.2 Definition of Done
- **Feature:** behaviour matches requirement(s) + acceptance criteria; EditMode/PlayMode/automated tests pass; accessibility states (focus, labels, reduced motion, sound-off) covered; analytics/consent respected if relevant; no open P0/P1; code reviewed; docs/ID register updated.
- **Commission:** `data/commissions.json` validated by `verify_commissions.py`; canonical solution and hint plan legal; human play check PASS; story beats ≤ 2 lines; reward matches preview; first-try/time within tolerance in content playtest; final JWL pair and required assets reviewed; tutorial/new-idea placement correct; no TEMP-ASSET.
- **Screen:** all states/elements/edge cases from `screens-and-ui.md` implemented; Back/pause/debounce/focus-loss tested; 5-resolution + 150 % + pseudo-loc layout PASS; accessibility labels/focus order PASS; no dead ends; real assets or approved placeholders only for pre-alpha.
- **Asset:** full contract fields; passes `asset-engine.md` acceptance check; reviewed in engine at target sizes; prompt/register/licence ID consistent; no baked text except title/store; final file in correct atlas/import setting; no `TEMP-ASSET`.
- **Build:** all Python validators PASS; Unity EditMode + PlayMode smoke PASS; 99 test cases run with evidence and 0 open P0/P1; performance/soak budgets met; debug menu stripped; store metadata/legal checklist complete; signed by producer + tech lead.

### 2.3 Roles and responsibilities (RACI-style; small-team `ASM`)
| Role | Responsibilities / deliverables | Authority / approvals |
|---|---|---|
| Product / design owner (1.0 FTE) | Vision, GDD, economy, narrative integration, playtest synthesis, store copy, requirements/ethics | Final product scope, design decisions, copy sign-off (except legal) |
| Unity developer / technical lead (1.0 FTE) | Project bootstrap, Domain rules, save, UI/presentation, input, audio/VFX integration, builds/CI, performance | Technical decisions, build sign-off, tech risk |
| 2D artist / UI designer (1.0 FTE) | Art direction, 174 illustration/sprite outputs (UI 67, ENV 17, CHAR 33, JWL 48, REST 12, VFX 12, STORE 2 minus shared) reviewed/approved; UI layouts | Visual quality/asset acceptance, 2.5D consistency |
| Audio designer (0.5 FTE contract) | 14 music tracks/layers, 51 SFX bases/101 variants, ambience, mix/loudness, haptics mapping | Audio quality/loudness sign-off |
| QA / playtest lead (0.75 FTE) | 99 test cases execution, device matrix, save/performance/a11y checks, playtest moderation, defect tracking | Test evidence completeness, release gate recommendation |
| Producer / business owner (0.5 FTE) | Schedule, budget, store submission, soft launch, policy checks, risk register, vendor/legal coordination | Budget, release/rollback, store submission, final go/no-go |
| Legal / privacy reviewer (fractional) | Privacy policy, data inventory, licences, IP/trademark search, age rating, platform policy review | Legal/privacy sign-off (blocking) |
| Accessibility/UX reviewer (fractional) | Colourblind, screen-reader, keyboard, photosensitivity and playtest accessibility checks | Accessibility sign-off (blocking) |

RACI summary: Product is **A/R** for design/copy; Tech is **A/R** for engineering/build; Art is **A/R** for visual assets; Audio **R** with Product **A**; QA **R** with Producer **A** for exit criteria; Producer **A/R** for release; Legal **A** for legal/privacy; Accessibility reviewer **A** for accessibility sign-off; all roles **C** on scope changes.

### 2.4 Milestones (all durations `ASM`; target ~10 months)
| Milestone | Timing | Deliverables | Exit criteria | Dependencies |
|---|---|---|---|---|
| M0 — 2-day paper/greybox spike | Week 0 (2 days) | Paper/clickable C-01 + C-03; rule read-through | Core rule can be explained/played on paper; team agrees on prototype scope | Design files |
| M1 — Design baseline sign-off | Week 0 | This package; answers to OQ-001..008; build-start gate | Requirements/ethics/design approved by product; `OQ-001..008` resolved or accepted; no open P0/P1 design gaps | M0 |
| M2 — Greybox prototype P1 + Gate 4 | Weeks 1–3 (3 weeks) | Unity 6 project scaffold, Domain rules, 3 commissions, placeholder assets, 5-player playtest | Gate 4 **PASS** (thresholds §5 `test-notes.md`) or REVISE + re-test; performance floor 30 FPS on low-end | M1; Unity patch OQ-016 |
| M3 — Vertical slice: Chapter 1 content-complete | Weeks 4–9 (6 weeks) | C-01..C-06 final rules/art/audio/story, tutorial, Atlas/Atelier basics, save/migrations, consent, settings/a11y, 50 % of tests | 6 commissions data+human play check PASS; 5-player content playtest PASS; no open P0/P1; Chapter 1 fully playable offline | M2 PASS; art/audio pipeline ready |
| M4 — Content production | Weeks 10–21 (12 weeks) | C-07..C-24, 48 JWL pairs, remaining ENV/CHAR/REST/VFX, 14 music, 101 SFX variants, all 67 beats/letters/endings | 24/24 data valid + human checks; all 236 visuals reviewed; no TEMP-ASSET; audio/VFX tests pass | M3; art/audio capacity; risk RSK-006/013 |
| M5 — Beta, content playtest & QA | Weeks 22–25 (4 weeks) | All 99 tests executed; 5–8 player content playtest; device matrix; mock soft-launch build; store assets/copy; privacy policy/IP search | 0 open P0/P1; performance/soak/accessibility PASS; legal/privacy/IP sign-off; store checklist complete; content playtest Thank You ≥ 4/5 | M4; OQ-010/012/014/015 |
| M6 — Soft launch | Weeks 26–29 (2–4 weeks) | Android soft launch in selected English markets; staged rollout 10 %→50 %→100 % if gates pass; support channel | Go/Tune/Fix/Stop gates met (§4.1); crash-free ≥ 99.5 %; no P0; opt-in KPIs within ranges or a fix plan | M5; store approval; policy live checks |
| M7 — Launch (Android/iOS/Windows/macOS) | Week 30 | Production releases all platforms; store metadata localized English; launch checklist signed | All platforms live; 0 open P0/P1; rollback plan ready; reviews/support monitored | M6 gates; platform approval |
| M8 — Post-launch 90 days | Weeks 31–43 | Hotfixes, tuning, review responses, optional Update 1–2, satisfaction/retention review | Monitoring/tuning cadence met; rollback/kill-switch tested; update decisions recorded | M7 |

**Build-start gate:** design baseline signed off (M1); OQ-001/002/003 answered or explicitly accepted defaults; prototype pass criteria agreed; exact Unity patch/package versions fixed (OQ-016). Any scope change after sign-off goes to the Decision Log and re-runs affected requirement/test/traceability review.

### 2.5 Work breakdown, pipelines and communication
- **Pipelines:** content (DSL → `commissions.json` → validator → Unity importer), art (prompt pack → generate → review → import/atlas → in-engine check), audio (ID spec → compose/SFX → loudness/loop QC → import → trigger test), story/localization (beat table → keyed strings → review → in-context QA), QA (test case → run → evidence → defect → fix → regression), build/release (CI validators → Unity tests → builds → strip check → artifacts → store). Owners per §2.3; all pipelines tracked in the same issue tracker.
- **Cadence:** weekly 30-min design/tech/art/audio stand-up; biweekly playable internal build; milestone reviews with go/no-go checklist; monthly risk/policy review; post-launch weekly review for 90 days.
- **Change control:** every design/content/scope change: update affected file(s)/data → log `DEC` → update registers/traceability → re-run `verify_commissions.py`/`build_*`/`validate_package.py` → update tests and `PROGRESS.md`. No undocumented changes.

### 2.6 Budget / cost assumptions (`ASM`, verify with vendors; USD, planning ranges only)
| Cost line | Basis | Low estimate | High estimate | Notes |
|---|---|---|---|---|
| Product/design (1.0 FTE × 10 months) | ~43 person-weeks at $1,000–$1,800/wk blended | $43,000 | $77,400 | Includes design, playtests, store copy |
| Unity development (1.0 FTE × 10 months) | ~43 person-weeks at $1,400–$2,400/wk | $60,200 | $103,200 | Includes CI/builds |
| 2D art/UI (1.0 FTE × 8 months) | ~35 person-weeks at $1,000–$1,800/wk or per-asset | $35,000 | $63,000 | 236 visual outputs; AI-assisted generation cost included |
| Audio (0.5 FTE contract × 6 months) | ~13 person-weeks at $1,200–$2,000/wk | $15,600 | $26,000 | 14 tracks + 101 SFX variants + mix/QC |
| QA/playtest (0.75 FTE × 5 months) | ~16 person-weeks at $700–$1,200/wk + participant incentives ($500–$1,000) | $11,700 | $20,200 | Device purchases separate |
| Legal/privacy/IP (fractional) | Privacy policy, licence audit, trademark search, review | $3,000 | $8,000 | Verify with counsel |
| Tools/infra | Git LFS, CI minutes, store fees ($25 Play one-time, $99/yr Apple, $0–$100 desktop signing/notarization), font licences $0 (OFL), Unity licence tier | $500 | $2,000 | Verify current fees (`POL`) |
| QA devices | Low/mid/high Android + 1 iPhone + test Mac/PC (or cloud device farm) | $1,500 | $4,000 | Use existing hardware/cloud where possible |
| Store/press/marketing | Optional launch art/captures; no paid UA assumed at launch | $0 | $5,000 | Soft-launch UA optional (`ASM`) |
| Contingency 15 % | — | $25,600 | $46,000 | Schedule/scope risk RSK-013 |
| **Indicative total** | | **≈ $196,000** | **≈ $355,000** | Not a quote; team may be smaller/leaner; no revenue/retention promise |

**Build-start gate** and budget are planning assumptions only; no spend is authorized by this plan.

### 2.7 Risk register and open items
- 15 active risks `RSK-001..RSK-015` in `registers/risk-register.md` (core loop, tutorial, difficulty, hint trust, narrative pacing, art scope, audio scope, performance, save, platform policy, accessibility, economy, schedule, localization, IP). Top three for the next milestone: RSK-001 (core loop), RSK-002 (tutorial), RSK-008 (low-end performance).
- Open questions `OQ-001..016` (15 open, 1 resolved: OQ-007 repo visibility public); DEC-001..023 in `registers/`.

### 2.8 Documentation handoff and sign-off
| Role | Name | Decision | Date | Exceptions with owner |
|---|---|---|---|---|
| Product / design owner | **HOLD — user sign-off required** | Pending review of this package | 2026-12-30 (drafted) | Assumptions ASM-001..023 need confirmation |
| Unity technical lead | **HOLD — not yet assigned** | Pending | — | OQ-016 Unity patch; OQ-013 prototype |
| Art lead | **HOLD — not yet assigned** | Pending | — | Art direction/prompt pack review |
| Audio lead | **HOLD — not yet assigned** | Pending | — | OQ-012 route/licensing |
| QA lead | **HOLD — not yet assigned** | Pending | — | 99 tests unexecuted; prototype protocol |
| Producer / business owner | **HOLD — user sign-off required** | Pending | — | OQ-003/011/013/014 |
| Legal / privacy reviewer | **HOLD — not yet engaged** | Pending | — | OQ-010/015; POL live verification |
| Accessibility reviewer | **HOLD — not yet engaged** | Pending | — | Build a11y verification |
| **Package author** | AI design assistant | Design package completed per user one-go instruction, 2026-12-30 | 2026-12-30 | All human/build/legal sign-offs remain `HOLD` |

## 3. Store and launch assets

### 3.1 Platform checklist (verify current requirements; POL-001/005/007/011)
| Platform | App icon | Feature/cover image | Screenshots | Video | Short/long description | Keywords/category | Age rating | Submission notes |
|---|---|---|---|---|---|---|---|---|
| Google Play (Android 10+) | 512×512 PNG 32-bit from `AST-UI-001` source; verify `POL-001` | 1024×500 PNG/JPEG `AST-STORE-001`; verify `POL-001` | 6 phone landscape screenshots (1920×1080 or device-native 16:9–20:9), real gameplay; minimum count/size verify `POL-001/011` | 15–30 s preview video storyboard `AST-VIDEO-001` (optional/verify current); real capture | Short ≤ 80 chars (verify), long description below | Puzzle (primary), Adventure (secondary if available); keywords below | ESRB E / PEGI 7 target via IARC questionnaire (`POL-008`) | Data safety form (POL-002), privacy URL, content rating, target API (POL-003), families/not child-directed (POL-004), staged rollout (POL-012) |
| Apple App Store (iOS 16+) | 1024×1024 PNG `AST-UI-001`; verify `POL-007` | Cover/key art `AST-STORE-002` for press/hero if used | 6 landscape screenshots at current required display sizes (6.7"/6.5"/5.5" or current; real captures; verify `POL-007/011`) | Optional preview 15–30 s `AST-VIDEO-001` (verify current) | Same copy, App Store length limits verify | Puzzle / Adventure; keywords below | ESRB E / PEGI 7 target (verify `POL-008`) | App Privacy answers (POL-006), age rating, no IAP, no external purchase links (POL-005), export compliance, landscape-only declared |
| Windows / macOS (direct) | Reuse `AST-UI-001` | `AST-STORE-002` cover | 6 real captures | Optional trailer | Same copy | Puzzle/Adventure | ESRB/PEGI if distributed via storefronts with ratings | Signing/notarization as required; no installer extras; privacy URL |

### 3.2 Complete store asset list
| Asset / file name | Dimensions / format | Size limit | Locale variants | Owner | Notes |
|---|---|---|---|---|---|
| `store_icon_512.png` (from `AST-UI-001`) | 512×512 PNG 32-bit | Verify Play limit (`POL-001`) | None (text-free) | Art lead | Derived from `AST-UI-001` (source 1024×1024) |
| `store_feature_1024x500.png` (`AST-STORE-001`) | 1024×500 PNG opaque | Verify Play limit | English only at launch | Art lead | Title text allowed; no badges/price/ratings |
| `store_keyart_1920x1080.png` (`AST-STORE-002`) | 1920×1080 PNG opaque | Verify store/press limits | English only | Art lead | Title/subtitle only |
| `screenshot_01_charm_bracelet.png` (`AST-SHOT-001`) | 1920×1080 or device-native 16:9–20:9 PNG | Verify store limits | English capture | Producer/QA | Real gameplay board (C-04); caption to add in listing editor only if platform allows |
| `screenshot_02_ring_fuse.png` (`AST-SHOT-002`) | 1920×1080 PNG | Verify | English | Producer/QA | Real gameplay twin fuse (C-03) |
| `screenshot_03_wake_reveal.png` (`AST-SHOT-003`) | 1920×1080 PNG | Verify | English | Producer/QA | Real Wake/reveal moment |
| `screenshot_04_atlas.png` (`AST-SHOT-004`) | 1920×1080 PNG | Verify | English | Producer/QA | Real Atlas with pages/Crown row |
| `screenshot_05_atelier.png` (`AST-SHOT-005`) | 1920×1080 PNG | Verify | English | Producer/QA | Real Atelier/room, no fake prices |
| `screenshot_06_final_choice.png` (`AST-SHOT-006`) | 1920×1080 PNG | Verify | English | Producer/QA | Real Final Choice with 3 cards, no ending spoilers |
| `preview_video_15-30s.mp4` (`AST-VIDEO-001`) | 1920×1080 16:9, H.264/AAC, 15–30 s | Verify store limits | English captions | Producer/Editor | Real capture; storyboard §3.4 |
| `app_privacy_url` / `support_url` | URLs (store metadata, outside app) | — | English | Producer + legal | Owner must supply verified URLs before submission (`OQ-015`, `HOLD`) |

### 3.3 Copy and metadata
- **Short description (target ≤ 80 characters; verify current limit `POL-001`):** `Restore heirlooms. Set their stones. Bring the stars back.` (58 characters).
- **Long description (draft; keep claims exact, ~1,300 characters; verify store limits):**
  > *Jewelry Master — The Crown of Forgotten Stars* is a complete, cozy story-driven jewellery-crafting adventure. Play as Lumi, a young apprentice who inherits her mother's tiny workshop in a city where handcrafted jewellery holds people's identities and most precious memories.
  >
  > Restore 24 broken heirlooms across four chapters. Read each piece's Story Rule, seat gemstones by cut, turn them to their prongs, fuse twin halves, and thread the memories that belong together. When every setting is ready and connected, the piece wakes and reveals the story it carries — a love that waited, a child's vanished family, a queen's forgotten history, and the secret of Lumi's mother.
  >
  > Discover the Star Makers, recover seven Crown Gems, rebuild the Celestial Crown and make one final, meaningful choice. Shape your workshop with Stardust earned through play. No timers, no fail states, free hints, no ads and no in-app purchases — just the complete story, including all three endings.
- **Feature bullets:** 24 handcrafted Star-Setting puzzle commissions with restored jewellery illustrations; 67 short story beats, 24-collection Atlas, 7 Crown Gems and 3 endings; a tactile, no-fail puzzle you can play at your own pace with free hints, Undo, Lift and Reset; a workshop that visibly evolves through 4 chapters and 12 optional restorations; full accessibility options (reduced motion, 150 % text, high contrast, colourblind-safe symbols, full sound-off play, keyboard support); one-time purchase — no ads, no in-app purchases, no timers, offline play.
- **What's New template:** `Update <version> (<date>) — Fixes: <brief list>. Changes: <brief list>. No new purchases or ads; your saves and settings are kept.` (For a content update, list new commissions/items honestly.)
- **Keywords (verify store keyword rules):** cozy puzzle, jewellery, jewelry, crafting, story game, mystery, fantasy, no ads, premium, offline, relaxing, restoration, gems, family friendly, narrative puzzle, no timers.
- **Category:** Puzzle (primary) / Adventure (secondary where available). **Age rating target:** ESRB Everyone / PEGI 7 (gentle memory-loss/grief themes; no violence, ads, IAP, UGC, data sharing; `POL-008`).
- **Competitor differentiation (no competitor names):** unlike match-3 or merge games, Star-Setting is a deterministic craft puzzle (emotion-pair Story Rules, twin fuses, cracked filigree) where each commission is a bespoke illustrated keepsake and the reward is a story, not a score; unlike free-to-play story games, it is one complete purchase with no ads, no energy, no IAP and no pressure.
- **Localized metadata:** English only at launch; store listing localization follows `OQ-009` if languages are added.
- **Trademark/similarity summary:** name search not completed — `HOLD` (`OQ-015`); see §5.6.

### 3.4 Preview video storyboard (`AST-VIDEO-001`, 15–30 s, real capture, captions)
| Time | Visual (real gameplay capture) | On-screen text | Audio / music | Purpose |
|---|---|---|---|---|
| 0:00–0:03 | Broken locket on velvet; hand sets a gem, turns it once, lock glint (C-02) | "Every gemstone holds a secret." | Soft music-box note; `SFX-GP-005` hint | Hook in first 3 s: tactile craft |
| 0:03–0:08 | Thread mode linking stones; Story Rule card visible; chain-3 pulse (C-04) | "Set the stones. Thread the story." | `MUS-003` + thread/chain SFX | Show core rule and visual reward |
| 0:08–0:14 | Twin halves fuse; final thread; Wake slow-mo 1.5 s; reveal card "I remember their hands!" (C-04) | "When a piece wakes, a memory returns." | Quiet dip → `SFX-GP-015`; `MUS-011` | Show payoff and emotional core |
| 0:14–0:20 | Atlas pages and Crown Gems; Atelier room light bloom and restored pieces; 4-chapter workshop views | "24 heirlooms. 7 Crown Gems. Your workshop, restored." | `MUS-005`/`MUS-009` warm transition | Show scope and ownership |
| 0:20–0:26 | Final Choice three cards; quick flashes of Lumi, Mira, Odessa, Pip portraits; Celestial Forge | "One crown. Three endings. Your choice." | `MUS-012` → title swell | Story stakes and autonomy, no ending spoilers |
| 0:26–0:30 | Title logo `AST-UI-002` over key art `AST-STORE-002` | "Jewelry Master — The Crown of Forgotten Stars. No ads. No in-app purchases. One complete story." | `MUS-001` resolves | Clear, honest store message |

### 3.5 Screenshot plan (6 real captures; ordered)
| # | Asset | Caption (store listing) | Feature proved | Crop / notes |
|---|---|---|---|---|
| 1 | `AST-SHOT-001` | "Restore every piece — seat, turn, fuse and thread 24 heirlooms." | Core Star-Setting board on C-04 (reader sees gems, sockets, Story Rule) | Full HUD, no debug, 1920×1080; no fake UI |
| 2 | `AST-SHOT-002` | "Read the Story Rule. Connect the memories that belong together." | Twin fuse + thread in action on C-03 | Real mid-state; readable rule card |
| 3 | `AST-SHOT-003` | "When a piece wakes, its story returns." | Wake/reveal moment with restored jewel and two-line memory | Real reveal; avoid major spoilers beyond Ch1 |
| 4 | `AST-SHOT-004` | "Collect 24 memory pages and 7 Crown Gems." | Constellation Atlas with pages and crown row | Show genuine early/mid progress |
| 5 | `AST-SHOT-005` | "Make the workshop yours." | Atelier restorations and Starlit Workshop | No fake prices; Stardust only |
| 6 | `AST-SHOT-006` | "One crown. Three endings. Your choice." | Final Choice with three plain-language options | No ending text spoiled; post-C-24 save |

## 4. Soft launch and launch/update plan

### 4.1 Soft launch (Standard checklist; `ASM`)
- **Window:** 2–4 weeks on Android in selected English-language markets (e.g., New Zealand, Canada, Australia — `OQ-011`); staged rollout 10 % → 50 % → 100 % only after gates. iOS TestFlight optional before launch.
- **Sample:** target ≥ 500–1,000 organic/install testers or until metric confidence is adequate (`ASM`; no paid UA assumed; adjust with producer).
- **Metrics:** tutorial completion, C-01/C-06 completion, commission funnel by tier, quit-at-board, hint/auto-assist usage, invalid-action reasons, story skip rate, Atelier engagement, crash-free sessions, ANR, cold start, FPS floor, store rating, review sentiment, Thank You Test where available. Only from consenting players (opt-in telemetry) plus store/QA data.
- **Go/Tune/Fix/Stop gates (`ASM`):** **Proceed** if crash-free ≥ 99.5 %, tutorial completion ≥ 80 %, C-01 completion ≥ 88 %, no open P0/P1, rating ≥ 4.2 and Thank You sentiment positive; **Tune** if metrics within 10 pp of targets with no P0 (adjust tutorial/hints/copy/difficulty and monitor another week); **Fix** if crash-free < 99 % or save errors > 1 % or store rejection (hotfix, re-test, re-submit); **Stop** if critical legal/privacy/policy breach or crash loop/corruption unresolved → halt rollout, revert to previous release.
- **Support readiness:** store support contact + FAQ (`HOLD` URLs, OQ-015); review response within 3 business days (`ASM`); incident process §5.7.
- **Exit criteria:** gates met for two consecutive weeks; no open P0/P1; fixes verified; go/no-go recorded in `DEC`.

### 4.2 Launch / update checklist
- [x]/[ ] Store assets present in every language/platform format (English only; 2 generated store art + icon + 6 captures + video storyboard; final captures/POL verification `HOLD`).
- [x]/[ ] Privacy policy URL, terms/FAQ, consent, data-safety/App Privacy answers complete (`HOLD` legal).
- [x]/[ ] Age rating questionnaire prepared (ESRB E / PEGI 7 target; verify).
- [x]/[ ] Store copy accurate, no guaranteed retention/revenue/addiction claims, no fake urgency.
- [x]/[ ] Soft-launch metrics/gates agreed; update process, review response and rollback/kill-switch readiness documented.
- [ ] All P0/P1 tests executed with evidence (99 tests `HOLD`).
- [ ] Debug menu stripped from release (`HOLD` CI proof).
- [ ] Legal/IP/licence/human sign-off recorded (`HOLD`).

### 4.3 90-day post-launch plan (with rollback/kill switches; `ASM`)
| Window | Focus | Actions | Rollback / kill switch | Review cadence |
|---|---|---|---|---|
| Weeks 1–2 | Stability | Monitor crash-free/ANR/startup/FPS/save errors; hotfix P0/P1; respond to reviews within 3 business days; confirm consent/data-safety behavior | Halt staged rollout; revert to previous store release; disable new content pack via local bundle fallback | Daily |
| Weeks 3–4 | Tune from evidence | Review opt-in funnel/hint/invalid/story-skip data and reviews; tune tutorial copy, hint wording, difficulty targets (re-validate data, re-run tests) | Ship patch only after full regression smoke; roll back via store release history | Weekly |
| Weeks 5–8 | First content update (if greenlit) | Optional Keepsake Update: 4 side commissions + 4 Atelier items (no currency/events/FOMO); validate with `verify_commissions.py`/tests; update store "What's New" honestly | Previous bundled content pack fallback; revert update release if crash/save issues | Weekly → biweekly |
| Weeks 9–12 | Second update + review | Optional localization update (OQ-009) or accessibility/QA improvements; conduct satisfaction/Thank You survey via opt-in/playtest; update risk register; decide on longer-term roadmap | Same staged rollout/rollback; any legal/policy change triggers re-audit before ship | Biweekly |

**Never:** fake urgency/countdowns, guilt notifications, paid-only progress, ads/IAP added post-launch without ethics/routing re-audit, manipulative events. Seasonal events are not planned (Retention N/A).

## 5. Legal, privacy and compliance

### 5.1 Age rating and content descriptors
- Target audience: **10+ / family-friendly** (ASM-004). Rating target: **ESRB Everyone** / **PEGI 7** (verify with IARC/platform questionnaires, `POL-008`).
- Content descriptors expected: none for violence, blood, sexual content, nudity, profanity, drugs, gambling, alcohol, tobacco, horror; themes include mild emotional themes (memory loss, grief, family separation, a courteous antagonist), no scary imagery, no ads, no IAP, no UGC, no sharing, no data collection by default. Complete questionnaires truthfully; if any platform assigns a different rating, update store copy/age gate accordingly.
- Not child-directed under COPPA (general/family audience 10+), but child-protective defaults apply: no ads/analytics before consent, no external links, no purchases in game, no social features.

### 5.2 Privacy policy outline
Sections to publish (store listing/support page, outside the app; `HOLD` owner/URLs OQ-015): (1) Who we are/contact; (2) What we collect: opt-in product analytics events and opt-in sanitized diagnostics only; local save/settings/consent stored on device and never transmitted; (3) What we do NOT collect: name, email, account, contacts, precise/coarse location, photos, microphone, camera, advertising ID, health/financial data, free text; (4) Why: improve onboarding, puzzle fairness, accessibility use, reliability; (5) Legal basis/consent: opt-in, default off, withdrawal in Settings, rejection does not affect play; (6) Sharing: no sale, no behavioural advertising, no third-party ad/analytics vendor at launch; any future transport listed here before use; (7) Retention: analytics/diagnostics events queued locally max 100 then transmitted; server retention proposed 12 months (verify with legal); local data until uninstall/clear data; (8) Rights: access/deletion/withdrawal/portability where applicable; uninstall/clear data resets random install ID and deletes queues; support contact for requests; (9) Children: no actual-knowledge collection; no ads/tracking; minimum data; parental contact; (10) International transfers/security safeguards (encrypted in transit if transport added); (11) Changes notice; (12) Third parties/service providers. Regional requirements to verify with counsel: GDPR (EU/UK), CCPA/CPRA (California), COPPA (US children), platform data-safety/App Privacy rules (`POL-002/006/009`).

### 5.3 Data inventory
| Data item | Purpose | Required? | Legal basis | Collected from | Shared with | Retention | Deletion method | Consent category | Child rule |
|---|---|---|---|---|---|---|---|---|---|
| Product analytics events (`ANL-001..024`) | Improve onboarding, difficulty, hints, accessibility | Optional (default off) | Consent | Consenting player's device | None at launch; any future processor listed in policy before use | Local queue ≤ 100 until sent; server 12 months proposed (verify) | Withdraw in Settings (stops + discards unsent queue); uninstall/clear data; support request | Analytics | Not collected from children by default; no behavioural ads |
| Sanitized diagnostics (`ANL-025`) | Fix save/load/asset/audio errors | Optional (default off) | Consent | Consenting player's device | Same as above | Local queue ≤ 100; server 12 months proposed | Same as above | Diagnostics | Same |
| Random install-scoped ID | Deduplicate events/sessions when Analytics on | Optional with Analytics | Consent | Generated locally (UUID), resettable | None at launch | Same as analytics; resets on clear data/uninstall | Clear data/uninstall/withdraw | Analytics | No link to identity |
| App version, platform, coarse session/event timings | Context for events | Optional with Analytics/Diagnostics | Consent | Device | Same | Same | Same | Analytics/Diagnostics | Same |
| Save data: progress, Stardust, items, completed commissions, in-progress board, endings, settings, consent, tutorial/story flags | Game function/persistence | Required for play | Contract/legitimate local storage; not transmitted | Local device only | Never transmitted/shared | Until uninstall/clear data | Uninstall/clear data or New Game reset | Not applicable (local) | Local only; no PII |
| Support correspondence (if player contacts support) | Resolve support request | Optional | Consent/legitimate interest | Player-provided | Support provider (if any) per policy | Only as long as needed (proposed ≤ 12 months) | Support request deletion | Not applicable | Guardian handles for minors |
No advertising ID, location, contacts, camera, microphone, photos, health, financial or biometric data; no sale of data.

### 5.4 Consent flow
`SCR-SYS-03`: both categories default off; entry only via Settings; plain language; accept and "Turn both off" equally easy; Cancel/Back discards; Save persists; withdrawal immediate and discards unsent queue; no events before consent; no re-prompt/nag; no game features blocked; choices respected offline and across restarts. Detailed rules: `analytics-privacy.md` §1/§5 (`TC-ANL-001/002`).

### 5.5 Ad and IAP disclosures
**No ads and no in-app purchases exist.** The app is a **premium one-time purchase** through the platform store; price is set by the store in local currency (suggested mid tier $9.99–$14.99, `ASM`; OQ-011). There are no subscriptions, loot boxes, consumables, battle passes, paid hints, energy or real-money currency. Store descriptions state this plainly. Refund/support path follows platform policy and the store support URL (outside app). No family payment or prompt is present in app.

### 5.6 Licence register
| Asset / Package ID | Name | Author / source | Type | Licence | Commercial use? | Attribution? | Modification? | Proof / link | Verification date |
|---|---|---|---|---|---|---|---|---|---|
| `LIC-001` | Fraunces (display font) | Undercase Type / Google Fonts (`AST-FONT-001`) | Font | SIL Open Font License 1.1 | Yes | No (OFL reserved name; keep OFL text) | Yes (embedding permitted; no selling font itself) | https://fonts.google.com/specimen/Fraunces — verify licence file at download | 2026-12-30 (planned, not downloaded) |
| `LIC-002` | Nunito Sans (body font) | Vernon Adams / Cyreal / Google Fonts (`AST-FONT-002`) | Font | SIL Open Font License 1.1 | Yes | No (OFL reserved name; keep OFL text) | Yes | https://fonts.google.com/specimen/Nunito+Sans — verify licence file at download | 2026-12-30 (planned) |
| `LIC-003` | Unity Editor / runtime | Unity Technologies | Engine/tool | Unity licence terms (tier/pricing chosen at bootstrap) | Yes per licence | Per Unity terms | No | https://unity.com/legal — verify current terms | 2026-12-30 (planned) |
| `LIC-004` | Input System package | Unity Technologies | Code package | Unity Companion License | Yes within Unity | Per Unity terms | Limited | Unity Package Manager — capture package licence at bootstrap | 2026-12-30 (planned) |
| `LIC-005` | Universal Render Pipeline (URP 2D) | Unity Technologies | Code package | Unity Companion License | Yes within Unity | Per Unity terms | Limited | Unity Package Manager | 2026-12-30 (planned) |
| `LIC-006` | TextMeshPro / UGUI | Unity Technologies | Code package | Unity Companion License | Yes within Unity | Per Unity terms | Limited | Unity Package Manager | 2026-12-30 (planned) |
| `LIC-007` | Addressables | Unity Technologies | Code package | Unity Companion License | Yes within Unity | Per Unity terms | Limited | Unity Package Manager | 2026-12-30 (planned) |
| `LIC-008` | Unity Test Framework | Unity Technologies | Code package | Unity Companion License | Yes within Unity | Per Unity terms | Limited | Unity Package Manager | 2026-12-30 (planned) |
| `LIC-009` | Generated visual art (236 outputs; 7 sheets) | Project-owned; AI-assisted generation with team review, or commissioned work with written assignment | Art | Project-owned original; AI-content disclosure per platform policy | Yes | No | Yes | `asset-engine.md`; generation logs/source masters in `ArtSource/`; verify current store AI-disclosure rules (`POL-005/009/011`) | 2026-12-30 (planned, not generated) |
| `LIC-010` | Generated music, SFX, ambience (14 music; 101 SFX variants) | Project-owned; AI-assisted generation/commissioned original | Audio | Project-owned original; AI-content disclosure per platform policy | Yes | No | Yes | `asset-engine.md` §11–12; source session files; verify store AI-disclosure rules | 2026-12-30 (planned) |
| `LIC-011` | Original story, characters, names, puzzle rules, data, docs | Project-owned original (with user's brief as source) | Content/IP | Project-owned | Yes | No | Yes | This repository; authorship/contractor assignment to be signed (`OQ-015`) | 2026-12-30 |
| `LIC-012` | Python standard-library package tooling (`tools/*.py`) | Project-owned scripts using Python stdlib | Code/tool (dev-only) | PSF License for Python; project scripts not shipped | Yes (dev) | Python licence notice | Yes | https://docs.python.org/3/license.html | 2026-12-30 |

Add every future font, package, plugin, stock/AI asset, music library or tool here before use; attach licence proof to the project; no asset enters the build without a row. **Not verified/live:** downloading fonts, package licences, AI-disclosure policy details and contractor assignments — `HOLD` (OQ-012/OQ-015).

### 5.7 IP clearance, terms, support and incident handling
- **IP/trademark search:** owner: Legal/business owner; status **`HOLD`**. Search "Jewelry Master", "The Crown of Forgotten Stars", "Starheart Ruby", "Star Setting/Star-Setting" for identical/similar marks in relevant classes (games/software/entertainment) in target markets (US/EU/UK, plus launch markets), app-store name searches, and a visual/audio similarity review against existing games. No existing IP is referenced in prompts or art; all cast/names/art/audio are original. If a conflict appears: rename title/characters/items via `DEC`, update `AST-UI-002`/store art/copy/IDs, re-run checks. **No store submission before clearance.**
- **Terms/EULA:** a short plain-language EULA/terms outline if platform requires it (licence for personal use, offline nature, no warranty beyond law, support/refund via store, no data sale, changes notice); privacy policy per §5.2. Both hosted outside the app at verified URLs supplied before submission (`HOLD` URLs/OQ-015).
- **Support:** store support contact + FAQ covering install/launch, save location and uninstall warning (no cloud restore), accessibility settings, completion of all content, consent withdrawal, bug reporting (no PII requested), refund via platform. Response target 3 business days (`ASM`). Support email/URL are required inputs from the owner before publication (`HOLD`, not invented here).
- **Security notes:** no secrets/keys in client, no PII in logs, no unnecessary permissions (offline game requests none beyond platform defaults), save file local and validated, analytics transport abstract and consent-gated; keystores in CI secrets/owner vault.
- **Incident process:** detect (store alert/review/support/telemetry) → disable or roll back affected release/content via staged rollout/previous store release/local content-pack fallback → notify producer/owner and legal/privacy reviewer if data/policy impact → fix root cause → add regression test → document in `DEC`/risk register → respond to users within 3 business days.

## 6. Acceptance checklist

- [x] Every platform policy item has a `POL` entry with source, date, owner and next review (`POL-001..012`; live verification explicitly `HOLD`).
- [x] Store assets, copy, preview video storyboard and screenshot plan are specified per platform (§3).
- [x] Soft launch plan has 2–4 week window, metrics and go/no-go decision gates (`ASM`) (§4.1).
- [x] MVP scope, cut list, roles, milestones, budget assumptions and ≥ 10-row risk register exist (§2; 15 risks).
- [x] Age rating, privacy policy outline, data inventory, consent, children's rules and disclosures specified (§5.1–5.5).
- [x] Every third-party asset/package is in the licence register (`LIC-001..012`; future items require rows).
- [x] Trademark and similarity check is specified with owner and status (`HOLD` — not completed; §5.7).
- [x] 90-day post-launch plan has rollback/kill switches and review cadence (§4.3).
- [ ] Legal/privacy sign-off owner and date recorded — **`HOLD — not yet engaged/signed`** (§2.8; OQ-015).
- [x] No store copy violates ethics rule 15 (no guaranteed retention, revenue or addiction claims; §1/§3.3).
- [ ] Platform policy live verification, trademark search, privacy policy hosting/support URL, final store assets/screenshots/video and human sign-off — **`HOLD`** (OQ-011/OQ-014/OQ-015; `TC-REL-001..003`).

**Compliance note.** This file satisfies the release and legal module at Standard checklist level: policy summary/register, MVP/cut/backlog, DoD, RACI, milestones, budget assumptions, risk/open items, sign-off table, store assets/copy/video/screenshots, soft launch/launch/90-day plans, age rating, privacy policy outline/data inventory/consent/disclosures, 12-row licence register, IP clearance, support and incident handling. All policy live checks, legal/IP clearance, URLs and human sign-offs are **`HOLD`**; release readiness is not claimed.

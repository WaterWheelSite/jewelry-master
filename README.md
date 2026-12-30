# Jewelry Master — The Crown of Forgotten Stars

A cozy, story-driven **2.5D jewellery-crafting puzzle adventure** in which Lumi, a young apprentice jeweller in the city of Aurelia, restores broken heirlooms through a tactile **Star-Setting** puzzle — seating, turning, fusing and threading gemstones — and uncovers her mother's hidden legacy as a Star Maker while rebuilding the legendary Celestial Crown.

> *"Every gemstone holds a secret. Every creation tells a story. And one little jeweller can bring the stars back."*

## Repository contents

This **public** repository under the `WaterWheelSite` organization holds the complete **Standard-preset game design and implementation plan** under [`.docs/gameplan/`](.docs/gameplan/) plus the Python tooling that generates and validates it under [`tools/`](tools/). It is a design package, **not** a Unity project or playable build yet: no Unity code, generated art/audio files, build, automated gameplay test or playtest exists (Gate 4 and Gate 6 are honestly `HOLD`).

- **Start here:** [`.docs/gameplan/GAME-DESIGN.md`](.docs/gameplan/GAME-DESIGN.md) — complete master document, register snapshots, traceability summary and final self-check.
- **Progress & next actions:** [`.docs/gameplan/PROGRESS.md`](.docs/gameplan/PROGRESS.md)
- **Deliverable manifest:** [`.docs/gameplan/deliverable-manifest.md`](.docs/gameplan/deliverable-manifest.md)
- **Asset prompt pack:** [`.docs/gameplan/asset-engine.md`](.docs/gameplan/asset-engine.md) — **358 generated-output prompts** (236 visual, 7 character sheets, 101 SFX variants, 14 music tracks/layers) + 112 source-only items; coverage PASS, zero missing prompts.
- **Data:** [`.docs/gameplan/data/commissions.json`](.docs/gameplan/data/commissions.json) (24 commissions, canonical solutions), `asset-register.csv`, `asset-prompts.json`, `animation-audio.json`, `profile.json`, `economy-sim-results.json`, `contrast-results.json`.
- **Registers:** [`.docs/gameplan/registers/`](.docs/gameplan/registers/) — requirements, ID registry, assumptions, decision log, open questions, risk register, policy register, traceability.

### Design package map

| Area | File |
|---|---|
| Game profile, hypothesis, classification | [`profile.md`](.docs/gameplan/profile.md) |
| Module activation (19 active, 4 N/A, 0 blocked) | [`module-activation.md`](.docs/gameplan/module-activation.md) |
| Core loop, 18 controls, rules, state machine, 18 objects, 12-step tutorial, hints, 15 mechanics | [`mechanics.md`](.docs/gameplan/mechanics.md) |
| 6-step colour combo + 24 reward rows | [`reward-map.md`](.docs/gameplan/reward-map.md) |
| 4 chapters, 24 commissions, difficulty curve, 8 full samples, data format | [`levels.md`](.docs/gameplan/levels.md) |
| Premise, cast, 67 two-line beats, 7 letters, 4 mystery boxes, 3 endings | [`narrative.md`](.docs/gameplan/narrative.md) |
| Stardust economy, 12 cosmetic restorations, unlocks, simulator | [`economy.md`](.docs/gameplan/economy.md) |
| 22 screens, flow/back rules, measured contrast tokens, components, Unity scene plan | [`screens-and-ui.md`](.docs/gameplan/screens-and-ui.md) |
| Art direction, 2.5D look system, 236-asset register, budgets | [`art-assets.md`](.docs/gameplan/art-assets.md) |
| 110 animations, 51 SFX bases → 101 outputs, 14 music, 8 haptics | [`animation-audio.md`](.docs/gameplan/animation-audio.md) |
| Unity 6 LTS / URP 2D architecture, save/migration, determinism, budgets, CI | [`technical-plan.md`](.docs/gameplan/technical-plan.md) |
| Measured contrast, colourblind, sound-off, reduced motion, 150 % text, English launch | [`accessibility-localization.md`](.docs/gameplan/accessibility-localization.md) |
| Consent-first analytics, 25 events, funnels, decision rules | [`analytics-privacy.md`](.docs/gameplan/analytics-privacy.md) |
| 99 test cases, device matrix, playtest protocol, Gate 4/6 `HOLD` | [`test-notes.md`](.docs/gameplan/test-notes.md) |
| Store copy/assets, soft launch, 90-day plan, privacy, licences, production | [`release-legal.md`](.docs/gameplan/release-legal.md) |
| Ethics audit (`EQ-01`..`EQ-21`, 34 rows) | [`ethics-audit.md`](.docs/gameplan/ethics-audit.md) |
| Reuse audit (24 rows) | [`reuse-register.csv`](.docs/gameplan/reuse-register.csv) |
| Machine-readable commission data | [`data/commissions.json`](.docs/gameplan/data/commissions.json) |

## At a glance

- **Genre / view:** 2.5D storybook jewellery-crafting puzzle adventure; 2D rendered sprites on layered 2D planes; fixed top-down 3/4 gameplay camera, front 3/4 storybook screens.
- **Core verbs:** read the Story Rule, seat by cut, turn to prong (lock), fuse twin halves, thread legal emotion pairs from the clasp, wake the piece.
- **Scope:** 4 chapters × 6 commissions = **24 commissions**; 24 Atlas pages; 7 Crown Gems; 7 Mother's Letters; 67 story beats; 3 endings; 12 cosmetic Atelier restorations; 12-step tutorial; 99 test cases.
- **Rules:** deterministic; **no fail state, no timers, no move limit**; free unlimited hints, Undo, Lift, Reset; decoys and cracked filigree grooves; all 24 canonical solutions replay-verified.
- **Economy:** Stardust `CUR-01` — 541 earned from play / 416 total cosmetic cost / 125 surplus; no ads, IAP, paid randomness or paid hints; free completion of the story and all collectibles.
- **Assets:** 236 visual outputs (UI 67, ENV 17, CHAR 33, JWL 48 broken/restored pairs, OBJ 45, REST 12, VFX 12, STORE 2), 7 character sheets, 51 SFX bases/101 variants, 14 music tracks, 8 haptics; 358 generated prompt rows + 112 source-only; **coverage PASS, zero missing prompts**.
- **Platform / model (assumptions):** mobile landscape first (Android 10+, iOS 16+) + desktop (Windows 10/11, macOS 12+); touch + mouse/keyboard; English at launch; premium one-time purchase; no ads, IAP, subscriptions, live ops or notifications.
- **Accessibility:** emotion symbols always on (shape + name), 6 cut silhouettes, measured contrast PASS (22 token pairs + 7 gem glyphs), 150 % text, high contrast, reduced motion, full sound-off play, keyboard-only flow, screen-reader labels, 48 dp targets, photosensitivity-safe.
- **Story:** Lumi, Mira, Tobin, Odessa the royal assayer, Pip; the Star Makers, the Fading, the Celestial Crown, the hidden Starheart Ruby; three endings at one Final Choice — The Open Crown, The Quiet Bench, The Radiant Chorus.

## Status

- **Design package:** complete at design level (Gates 1, 2, 3, 5).
- **Data/package validation:** `verify_commissions.py` **PASS 24/24**; `economy_sim.py` **PASS 10,000 runs**; `check_contrast.py` **PASS 22+7 pairs**; `validate_package.py` **PASS** (8,659 checks across 37 required files; see `PROGRESS.md`).
- **Prototype result:** `HOLD — awaiting prototype test results` (no prototype build or playtest has been run; OQ-013).
- **Release readiness:** `HOLD — verification pending` (no Unity build, automated gameplay tests, device performance/soak runs, accessibility certification, store/legal/IP sign-off; OQ-014/OQ-015).
- **Review pass (2026-12-30):** fixed stale private-visibility wording, a short-description character-count claim, explicit UI inventory rows for all 7 emotion symbols, the `TC-GP-011` traceability link, opaque UI plate formats, leftover drafting wording and author-brand labels; repository made public at the user's request (DEC-023).
- **Next steps:** confirm assumptions in `.docs/gameplan/registers/assumptions.md` and open questions, bootstrap Unity 6 LTS (confirm exact patch), build the 3-commission greybox prototype (`CN-01-01`, `CN-01-03`, `CN-01-04`) and run the 5-player Gate 4 playtest, then proceed to the M3 vertical slice (Chapter 1) per `release-legal.md` §2.4.

## Validate / regenerate the package

Requires Python 3.10+ (standard library only). Run from the repository root:

```powershell
python tools/build_commissions_data.py
python tools/verify_commissions.py
python tools/build_animation_audio.py
python tools/build_assets.py
python tools/build_traceability.py
python tools/economy_sim.py
python tools/check_contrast.py
python tools/validate_package.py
```

`verify_commissions.py` validates `data/commissions.json` and replays every canonical commission solution. `validate_package.py` checks required deliverables, register counts, ID families, 24 commissions, 99 test cases, 236 visual outputs, 358 asset prompt rows, 112 source-only items, traceability references and no-placeholder/no-forbidden-text rules. These are design-package checks, not game build tests.

## Assumptions and open items

The Standard preset, platforms, premium business model, 10+ audience, 24-commission scope, 2.5D art direction, team/budget, English-only launch, opt-in analytics and exact Unity patch are recorded as assumptions/open questions (`ASM-001..023`, `OQ-001..016`). See [`.docs/gameplan/registers/assumptions.md`](.docs/gameplan/registers/assumptions.md), [`decision-log.md`](.docs/gameplan/registers/decision-log.md), [`open-questions.md`](.docs/gameplan/registers/open-questions.md) and [`risk-register.md`](.docs/gameplan/registers/risk-register.md). No legal, trademark, store-policy or human sign-off is claimed.

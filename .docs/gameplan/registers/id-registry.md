# ID Registry

Every entity ID family used in the package, its owner file and status. Status: **Specified** (design complete) · **Tested (data)** (validated by a Python tool only, not a build) · **Tested (build)** · **Blocked**. IDs must be identical in every file; changing an ID requires updating every occurrence and re-running `tools/validate_package.py`. Last updated: 2026-12-30.

## Registers and governance
| Family | Pattern / IDs | Count | Owner file | Status |
|---|---|---|---|---|
| Requirements | `REQ-001..REQ-033` | 33 | `registers/requirements.md` | Specified |
| Assumptions | `ASM-001..ASM-023` | 23 | `registers/assumptions.md` | Active (unconfirmed defaults) |
| Decisions | `DEC-001..DEC-023` | 23 | `registers/decision-log.md` | Approved (2026-12-30; DEC-023 makes repo public) |
| Open questions | `OQ-001..OQ-016` | 16 | `registers/open-questions.md` | 15 open, 1 resolved (`OQ-007` repo public) |
| Risks | `RSK-001..RSK-015` | 15 | `registers/risk-register.md` | Open / mitigation active |
| Policy | `POL-001..POL-012` | 12 | `registers/policy-register.md` | Active; live verification `HOLD` |
| Ethics audit | `ETH-001..ETH-034` | 34 | `ethics-audit.md` | PASS at design; build re-audit `HOLD` |
| Reward map | `DM-001..DM-024` | 24 | `reward-map.md` | Specified |
| Analytics events | `ANL-001..ANL-025` | 25 | `analytics-privacy.md` | Specified |
| Licences | `LIC-001..LIC-012` | 12 | `release-legal.md` §5.6 | Specified / verify at download |
| Reuse audit | `ORG-PIPE-01`, `ORG-SKILLS-01`, `ORG-PKG-01`, `GAME-*` (20), `ASSETS-01` | 24 | `reuse-register.csv` | Specified |
| Deliverables | `DEL-001..DEL-030` | 30 | `deliverable-manifest.md` | Written / N/A (see manifest) |

## Game content and narrative
| Family | Pattern / IDs | Count | Owner file | Status |
|---|---|---|---|---|
| Chapters | `CH-01..CH-04` The Dust on the Bench, The Unremembered Market, The Star Makers' Archive, The Crown of Forgotten Stars | 4 | `levels.md`, `narrative.md` | **Tested (data)** chapter IDs |
| Characters (main cast) | `CHAR-01` Lumi, `CHAR-02` Mira, `CHAR-03` Tobin, `CHAR-04` Odessa, `CHAR-05` Pip | 5 | `narrative.md` §2.1 | Specified |
| Recurring clients | `CL-01..CL-09` | 9 | `narrative.md` §2.2 | Specified |
| Commissions | `CN-01-01..CN-04-24` (24 ordered: 6 per chapter) | 24 | `data/commissions.json`, `levels.md` | **Tested (data)** — `verify_commissions.py` |
| Atlas pages | `ATL-01..ATL-24` | 24 | `data/commissions.json`, `narrative.md` | **Tested (data)** mapping |
| Crown Gems | `CG-01` Aurora Opal (Wonder) .. `CG-07` Starheart Ruby (Love); awarded C-06/08/12/14/18/20/24 | 7 | `data/commissions.json`, `narrative.md` | **Tested (data)** mapping |
| Mother's Letters | `ML-01..ML-07` | 7 | `narrative.md`, `data/commissions.json` | **Tested (data)** mapping |
| Story beats | `STB-001..STB-067` (prologue 3, intros 24, reveals 24, letters 7, chapter closings 4, final letter 1, endings 3, post-game 1) | 67 | `narrative.md` §4 | Specified; commission-linked 55 **Tested (data)** |
| Story arcs | `ARC-01..ARC-05` | 5 | `narrative.md` §3.2 | Specified |
| Endings | `ENDG-01` The Open Crown, `ENDG-02` The Quiet Bench, `ENDG-03` The Radiant Chorus | 3 | `narrative.md` §7 | Specified |
| Music IDs | `MUS-001..MUS-014` | 14 | `animation-audio.md` | Specified (prompts in `asset-engine.md`) |
| Currency | `CUR-01` Stardust | 1 | `economy.md` | Specified; simulator **Tested (data)** |
| Restorations | `REST-01..REST-12` | 12 | `economy.md` §4 | Specified; simulator **Tested (data)** |
| Unlocks | `UNL-01..UNL-18` | 18 | `economy.md` §3 | Specified |

> **Prefix note:** chapter IDs use `CH-01..CH-04`; main-cast character IDs use `CHAR-01..CHAR-05`; client IDs use `CL-01..CL-09`. These families are distinct and never share a string.

## Mechanics, tutorial, UI and data
| Family | Pattern / IDs | Count | Owner file | Status |
|---|---|---|---|---|
| Controls | `CTRL-01..CTRL-18` | 18 | `mechanics.md` §2 | Specified |
| Mechanics | `MECH-001..MECH-015` | 15 | `mechanics.md` §9 | Specified |
| Object concepts | `OBJ-001..OBJ-018` | 18 | `mechanics.md` §4 | Specified |
| Tutorial steps | `TUT-001..TUT-012` | 12 | `mechanics.md` §6 | Specified |
| State machine states | `SYS-001..SYS-012` | 12 | `mechanics.md` §3.7 | Specified |
| Screen/popup IDs | `SCR-BOOT-01`, `SCR-MENU-01..04`, `SCR-MAP-01..02`, `SCR-PLAY-01..08`, `SCR-SYS-01..07` | 22 | `screens-and-ui.md` §1 | Specified |
| Levels/tiers/types | `Tutorial`, `Easy`, `Medium`, `Hard`, `Expert`; `tutorial`, `standard`, `relax`, `story`, `finale` | 5 / 5 | `levels.md` | **Tested (data)** enums |

### Screens (22 exact IDs)
`SCR-BOOT-01`, `SCR-MENU-01`, `SCR-MENU-02`, `SCR-MENU-03`, `SCR-MENU-04`, `SCR-MAP-01`, `SCR-MAP-02`, `SCR-PLAY-01`, `SCR-PLAY-02`, `SCR-PLAY-03`, `SCR-PLAY-04`, `SCR-PLAY-05`, `SCR-PLAY-06`, `SCR-PLAY-07`, `SCR-PLAY-08`, `SCR-SYS-01`, `SCR-SYS-02`, `SCR-SYS-03`, `SCR-SYS-04`, `SCR-SYS-05`, `SCR-SYS-06`, `SCR-SYS-07`.

## Test cases (99 total)
| Area | IDs | Count |
|---|---|---|
| UI | `TC-UI-001..010` | 10 |
| Gameplay | `TC-GP-001..020` | 20 |
| Tutorial | `TC-TUT-001..006` | 6 |
| Data | `TC-DAT-001..005` | 5 |
| Progression | `TC-PRG-001..006` | 6 |
| Save | `TC-SAV-001..006` | 6 |
| Animation | `TC-ANI-001..005` | 5 |
| Audio | `TC-AUD-001..005` | 5 |
| Accessibility | `TC-A11Y-001..010` | 10 |
| Analytics | `TC-ANL-001..005` | 5 |
| Performance | `TC-PRF-001..005` | 5 |
| Platform | `TC-PLT-001..004` | 4 |
| Art | `TC-ART-001..003` | 3 |
| Release | `TC-REL-001..003` | 3 |
| Ethics | `TC-ETH-001..004` | 4 |
| Localization | `TC-LOC-001..002` | 2 |
| **Total** | | **99** |

## Assets, animation and audio
| Family | Pattern / IDs | Count | Owner file | Status |
|---|---|---|---|---|
| Visual assets (all outputs) | `AST-UI-*` (42 base IDs / 67 outputs), `AST-ENV-001..017` (17), `AST-CHAR-001..024` + `101..109` (33), `AST-JWL-001..048` (48), `AST-OBJ-001..045` (45), `AST-REST-001..012` (12), `AST-VFX-001..012` (12), `AST-STORE-001..002` (2) | **236** outputs | `data/asset-register.csv`, `art-assets.md`, `asset-engine.md` | Specified prompts; **Tested (data)** prompt coverage |
| UI base IDs | `AST-UI-001..AST-UI-042` | 42 base / 67 outputs | `screens-and-ui.md` §9 | Specified |
| Emotion symbols | `AST-UI-020` Wonder, `021` Longing, `022` Courage, `023` Sorrow, `024` Serenity, `025` Joy, `026` Love | 7 | `screens-and-ui.md` §9 | Specified |
| Crown Gem icons | `AST-OBJ-039` CG-01 .. `AST-OBJ-045` CG-07 | 7 | `art-assets.md` §4.1 | Specified |
| Animation IDs | `ANM-UI-001..022` (22), `ANM-MAP-001..008` (8), `ANM-PLAY-001..020` (20), `ANM-CHAR-001..014` (14; `001..007` are generated sheets), `ANM-VFX-001..012` (12), `ANM-CAM-001..005` (5), `ANM-AMB-001..017` (17), `ANM-TUT-001..006` (6), `ANM-END-001..006` (6) | **110** (7 sheets + 103 procedural) | `animation-audio.md` | Specified; prompts/rows in `asset-engine.md` |
| SFX base IDs | `SFX-UI-001..018` (18), `SFX-GP-001..020` (20), `SFX-CHAR-001..009` (9), `SFX-AMB-001..004` (4) | **51** bases → **101** variant outputs | `animation-audio.md` §3.1 | Specified |
| Haptics | `HAP-001..HAP-008` | 8 | `animation-audio.md` §4.2 | Specified |
| Fonts | `AST-FONT-001` Fraunces, `AST-FONT-002` Nunito Sans | 2 | `accessibility-localization.md` §4, `asset-engine.md` §13.1 | Source-only (OFL) |
| Captured/source-only launch | `AST-SHOT-001..006`, `AST-VIDEO-001` | 7 | `asset-engine.md` §13.3 | Source-only (capture plan) |
| Procedural animations | 103 `ANM-*` rows (all non-sheet) | 103 | `asset-engine.md` §13.2 | Source-only implementation rows |
| Total source-only assets | 2 fonts + 103 procedural ANM + 6 shots + 1 video | **112** | `asset-engine.md` §0 | Specified |

## Counts summary (used by validator)
- Registers: REQ 33 · ASM 23 · DEC 23 · OQ 16 (15 open, 1 resolved) · RSK 15 · POL 12 · ETH 34 · DM 24 · ANL 25 · LIC 12 · REC 24 · DEL 30.
- Content: CN 24 · ATL 24 · CG 7 · ML 7 · STB 67 · ENDG 3 · ARC 5 · chapters 4 · characters 5 (CHAR) · clients 9 · CUR 1 · REST 12 · UNL 18.
- Mechanics/UI: MECH 15 · CTRL 18 · OBJ 18 · TUT 12 · SYS 12 · SCR 22 · TC 99.
- Assets: visual outputs 236 (UI 67, ENV 17, CHAR 33, JWL 48, OBJ 45, REST 12, VFX 12, STORE 2) · ANM 110 (7 sheets, 103 procedural) · SFX bases 51 / outputs 101 · MUS 14 · HAP 8 · generated prompt rows 358 · source-only 112.
- Data-level tool results: commissions replay 24/24 PASS · economy simulator 10,000 runs PASS · contrast 22 token pairs + 7 gem glyphs PASS · package validator result recorded in `PROGRESS.md`.

## Notes
- No placeholder IDs are used. Every planned ID resolves to a real owner file or data record.
- `ANM`/`SFX`/`MUS`/`HAP` IDs marked Specified mean "specified in `animation-audio.md` and prompt pack"; they are not produced or build-tested.
- When an ID changes: update every file, data, tests, traceability and this registry; re-run `tools/validate_package.py` and record a `DEC`.

# Game Profile — Jewelry Master — The Crown of Forgotten Stars

Schema: `schemas/game-profile.schema.json`
Profile version: 1.0 (Gate 1) · Date: 2026-12-30

## Identity
- Working title: **Jewelry Master — The Crown of Forgotten Stars**
- Tagline: *"Every gemstone holds a secret. Every creation tells a story. And one little jeweller can bring the stars back."*
- One-line concept: A 2.5D storybook crafting-adventure in which Lumi, a young apprentice jeweller in the city of Aurelia, restores broken heirlooms through a tactile **Star-Setting** puzzle — seating, turning, fusing and threading gemstones — and uncovers her mother's hidden legacy as a Star Maker while rebuilding the legendary Celestial Crown.
- Source material / reference: User brief "Jewelry Master — The Crown of Forgotten Stars" (FACT-USER, 2026-12-30). No other source material supplied.
- Repository: `https://github.com/WaterWheelSite/jewelry-master` (public since 2026-12-30 at user request; created private 2026-12-30; DEC-001/DEC-023). Local repo root: `C:\Work\Game-dev\jewelry-master`. The GitHub organization handle `waterwheel` resolves to an empty org; the active organization is `WaterWheelSite` (FACT-PROJECT, `gh api orgs/WaterWheelSite`). No existing `jewelry-master` repo was found among 92 repositories (FACT-PROJECT).
- Package location: `C:\Work\Game-dev\jewelry-master\.docs\gameplan\` (absolute). The workspace root already holds a different game's package in `C:\Work\Game-dev\.docs\gameplan\` (Laser Escape — The Last Lightkeeper); it was left untouched (DEC-001, DEC-022).
- Profile version: 1.0
- Status: Gate 1 complete; design complete at design level (Gates 1–3 and 5); prototype and build verification `HOLD` (Gates 4 and 6).

## Experience

### Player Needs Profile (owner: `references/player-experience-principles.md`)
- Primary player types: **explorer** (What happened to Mira? What does each heirloom remember? What really happened to the Star Makers?) and **builder/creator** (the satisfaction of making a broken, beautiful object whole with one's own hands).
- Secondary player types: **relaxer** (untimed, no-fail, calm atelier atmosphere) and **narrative-immersed player** (relatedness with Lumi, Tobin, Pip, Odessa and the customers).
- Top three needs served:
  1. **Curiosity** — every commission is a small mystery: whose story is this, which stone belongs, and what will the piece remember when it wakes? (ASM-011; Heuristic: narrative transportation and information-gap curiosity.)
  2. **Competence / mastery** — deterministic, fair Star-Setting puzzles where the "aha" comes from reading the story rule and planning the thread; no timers and no punishment for experimenting (Research: self-determination; Heuristic: flow and sawtooth difficulty).
  3. **Relatedness and self-expression** — restoring keepsakes for people whose memories are fading, and visibly shaping the workshop through optional atelier restorations (Research: self-determination; Limited/Heuristic: ownership and narrative transportation).
- Needs intentionally not targeted: social comparison, leaderboards, competitive urgency, loss aversion, streaks, daily-login pressure, spending-driven status, gambling-style variable rewards.
- Why this player chooses this game: the loop fuses *making a miniature work of art* with *reading a person's emotional logic*. A gemstone is not a coloured token; its emotion, cut and story-rule legality decide where it can belong. The puzzle's "win" is a memory returning, not a score climbing.
- Thank You Test sentence: *"The player will be glad tomorrow that they played because each heirloom felt worth restoring, each solution felt fair and earned, the story gave them something warm to carry, and they could stop at a clean closing moment without being hurried, nudged, or sold anything."* (Re-checked in `ethics-audit.md`, EQ-21.)

### Core experience
- Player fantasy: You are the one jeweller in Aurelia who still listens to what a broken piece is trying to remember — and your hands can set its stars back into place.
- Player promise: *"Every gemstone holds a secret. Every creation tells a story."* Restore broken heirlooms by reading their emotional logic, setting their stones and threading their story, and bring the stars back to a city that is slowly forgetting itself.
- Core action: On a velvet workbench, choose loose gemstones and set them into a broken jewelry piece — **Seat** a gem by cut, **Turn** it to its prong, **Fuse** twin halves, and **Thread** a legal path from the clasp through every stone according to the piece's Story Rule.
- Core rule: A gem fits a socket only when its cut matches (and, in a twin socket, its half matches); it locks only when its notch aligns with the socket's prong; two adjacent locked gems may be threaded only when their emotions are an allowed pair in that commission's Story Rule; threads cannot cross a cracked groove; the piece wakes only when every socket holds a locked (or fused) gem and every socket is connected to the clasp. (Full rule table owned by `mechanics.md`; machine-readable form in `data/commissions.json`.)
- Core loop: **Read** the piece, the Story Rule and the loose tray → **Plan** which stones belong and how the thread can reach every socket → **Set** gems (seat, turn, fuse) → **Thread** legal grooves from the clasp → **Piece wakes**: the memory reveals → **Afterglow**: the Atlas page, Stardust and (at crown commissions) a Crown Gem and Mira's letter → **Next decision**: return to the commission board, restore a workshop detail, or stop at a clean closing point.
- Win condition: Commission — every socket holds a locked gem (twin sockets fused) and the threaded edges connect every socket to the clasp. Chapter — all six commissions completed and the chapter's Crown Gem(s) recovered. Game — all 24 commissions completed, the Celestial Crown frame set, and one of the three endings chosen at the Final Choice. No way to "lose" a commission.
- Fail condition: **None by design (ASM-007).** There is no timer, move limit, score threshold, damage or dead-end. Invalid actions are gently refused with no cost. Undo, Lift and Reset are always free. The only "fail" state is leaving the app, and progress is saved continuously.
- Session length (target): 10–15 minutes = 1–2 commissions (2–6 minutes each) plus story and afterglow; chapter capstones may take 15–20 minutes (ASM-006).
- Intended emotional / cognitive experience: quiet curiosity → tactile focus → the "aha" of a legal thread clicking into place → warmth and release when the piece wakes and a memory returns → gentle anticipation of the next customer. Across chapters: coziness gradually opens into wonder, then a bittersweet midpoint about Mira's choice, then a hopeful, self-determined ending.
- Natural stopping point: after every commission's Wake → Memory Reveal → Commission Complete summary, the player can return to the commission board or close the game; every chapter ends with a closing beat and a clean chapter card; the Final Choice screen can be left with "Not yet" and resumed later.
- Content structure: Prologue + 4 chapters × 6 commissions = 24 commissions, 24 Atlas memory pages, 7 Crown Gems, 7 Mother's Letters, 3 endings, 12 optional atelier restorations.

## Classification (keep axes separate)
- Primary experience / genre: **puzzle** (core), with **narrative / adventure** as a co-primary influence (story-driven crafting adventure per the brief).
- Secondary genre influences: light deduction, object-restoration / cosy crafting, fantasy mystery.
- Session model: **level session** (one commission = a 2–6 minute puzzle session, grouped into chapter sessions).
- Content structure: **chapters** — 4 chapters × 6 handcrafted commissions, plus a prologue and a three-ending finale.
- Dimension: **2.5D** — 2D rendered sprites on layered 2D planes, art directed to read as a soft 3D storybook diorama; no runtime 3D meshes.
- Camera: **fixed top-down 3/4 tilt** on the jewelry tray in gameplay; **front 3/4 storybook view** for the workshop, commission board and story screens; short cinematic pushes only at Wake and chapter milestones, disabled in reduced-motion mode.
- Art style and asset representation: **2.5D rendered 2D sprites and illustrations** — "velvet storybook diorama": hand-cut paper silhouettes, rendered translucent gems, brass and enamel. Five adjectives: tactile, luminous, velvet-warm, intricate, hopeful.
- Interaction model: **tap, drag, rotate, select-and-link, scroll/list navigation, dialogue continue and a single narrative choice**. Keyboard and mouse parity; no timed input, no physics.
- Narrative model: **character-led linear narrative with a single meaningful final choice** (three endings); no mid-game branching; story delivered in short, skippable, replayable beats and collectible Atlas pages.
- Complexity: **layered** — one core rule set with a controlled cadence of new elements (Seat → Turn → Thread → Twin/Fuse → Story Rule deduction → decoys → cracked grooves → larger graphs).
- Platform and input: **mobile landscape first** (Android 10+ / iOS 16+), **desktop** (Windows 10/11, macOS 12+); touch + mouse/keyboard (gamepad not targeted) (ASM-002).
- Business model: **premium one-time purchase** — full game unlocked at purchase; **no ads, no IAP, no subscriptions, no live ops** (ASM-003).
- Production scale: **small** — 5–7 person-equivalent team, 9–12 months, 24 handcrafted commissions (ASM-013).
- Preset: **Standard** (ASM-001; default selection rule — the user did not name a preset; OQ-001).

## Audience and constraints
- Intended audience / age band: **10+ / family-friendly** cozy puzzle-and-story players, including teens and adults who enjoy restoration games, puzzles and gentle fantasy; children can play with no data collection, no ads, no purchases inside the game and no external links (ASM-004; OQ-004).
- Age / safety considerations: Themes of memory loss, family separation and grief are handled gently, with no violence, horror, death shown on-screen, romance beyond a chaste lost-love backstory, or scary imagery. No ads, no IAP, no chat/UGC, no external links, no notifications. Rating target: ESRB Everyone / PEGI 7 (to verify with platform questionnaires; POL-008).
- Accessibility needs: colour is never the only signal (every emotion has a symbol and every cut has a silhouette; symbols visible by default); contrast ≥ 4.5:1 normal text; full sound-off play; reduced-motion mode; 150% text; keyboard-only play; screen-reader labels; 48×48 dp touch targets; haptics toggle; high-contrast outlines; safe flash limits. Rules owned by `accessibility-localization.md`.
- Team / skills: small team — designer/product owner, Unity developer, 2D artist/UI designer, audio designer (contract), QA, producer/business owner, legal/privacy reviewer as needed (ASM-013; `release-legal.md` §2).
- Time / budget constraints: 9–12 months from prototype to launch; budget assumptions and person-week estimates in `release-legal.md` §2 (ASM-013; OQ-008).
- Technical constraints: offline single-player; target 60 FPS, never below 30 FPS; no network dependency; save data ≤ 256 KB; deterministic puzzle rules (no physics); all content data-driven and validated before build; opt-in analytics/diagnostics default off.
- Reuse opportunities (project/library components): no reusable runtime game code, puzzle data or art exists in the new repository (FACT-PROJECT). Organization-level `WaterWheelSite/unity-publishing-pipeline` is reusable as release/build tooling via CONFIGURE and `WaterWheelSite/game-dev-unity-skills` as reference knowledge; the validated package tooling pattern from sibling repositories (Python standard-library generators and validators for asset prompts, traceability and content replay) is reused as an architectural pattern and adapted (see `reuse-register.csv`, Gate 2).

## Experience Hypothesis
> **For** cozy puzzle-and-story players aged 10+ and their families **who** want a calm, meaningful making-game, **Jewelry Master — The Crown of Forgotten Stars delivers** the feeling of bringing a person's memory back to light with your own hands **through** the Star-Setting puzzle (seat a gem by cut, turn it to its prong, fuse twin halves, and thread legal emotion pairs from the clasp until the piece wakes) wrapped in a 24-commission mystery, **and succeeds if**, in a 5-player prototype playtest, at least 4 of 5 understand the goal of the first two commissions unaided, at least 4 of 5 can explain unprompted that a thread is legal only when two emotions match the Story Rule, at least 4 of 5 want to play the next commission, median enjoyment is at least 4/5, median perceived fairness is at least 4/5, and there are zero crashes or P0 blockers.

## Risks and unknowns
- The one thing that must be fun: **the "aha" of reading a broken piece and finding the legal Star-Setting** — choosing which stone belongs where and how the thread can reach every socket — and feeling the click of the piece waking into a memory.
- Largest design risk: the rule set (cut + prong + Story Rule + twin/fuse + cracked grooves) could feel like homework rather than a tactile craft. Mitigation: teach one idea per commission, keep boards small early, validate with the 5-player prototype, and cut/soften any element that does not earn its place (OQ-013; RSK-001/RSK-002).
- Largest technical risk: delivering a consistent 2.5D luminous art look and fluid tactile feedback at 60 FPS on low-end phones while keeping the data-driven puzzle engine deterministic and testable. Mitigation: 2D sprites/layers only, no runtime 3D, pooled VFX, strict budgets, ADR for data/ScriptableObject import, automated replay validation (RSK-008).
- Assumptions (`ASM`): 23 active assumptions, `ASM-001..ASM-023` in `registers/assumptions.md`; key ones: Standard preset, mobile landscape + desktop, premium one-off, 10+ audience, 24 commissions, no fail state, 2.5D rendered 2D, English-only launch, small team, opt-in analytics.
- Open questions (`OQ`): 16 questions (15 open, 1 resolved — `OQ-007` repository public), `OQ-001..OQ-016` in `registers/open-questions.md`; `OQ-013` blocks Gate 4, `OQ-014`/`OQ-015` block release, `OQ-001`/`OQ-002`/`OQ-003` could change scope/routing.

## Smallest prototype
- Smallest prototype that tests the fun and the two risks: a **Unity 6 greybox / paper-diorama prototype of 3 commissions** — `CN-01-01` The Unfinished Setting (Seat, Turn, Thread), `CN-01-03` The Ring That Waited (Twin/Fuse + Story Rule), and **`CN-01-04` The Charm Bracelet** (decoys + cracked groove) — with placeholder art, the real Story Rule card, real hint flow, real Wake sequence, and a timer-free session ending. It tests tactile satisfaction, rule clarity, hint trust and whether the memory reveal feels earned. Full scope, protocol, tasks, measures and thresholds are in `test-notes.md` §5; the current Gate 4 outcome is `HOLD — awaiting prototype test results` (OQ-013).
- Success criteria (Gate 4, owned by `references/quality-gates-and-validation.md`): 5 target players; ≥ 4/5 understand the goal unaided; ≥ 4/5 want to play more; median enjoyment ≥ 4/5; median perceived fairness ≥ 4/5; zero crashes or P0 blockers; plus the comprehension check that ≥ 4/5 can explain a legal thread.
- Test method: moderated in-person or remote 20–30 minute sessions with think-aloud, observation notes, post-session 1–5 ratings and a short interview; adult consent / guardian consent for minors; notes stored without personal data. If no prototype build has been run, record `HOLD` — never claim `PASS` (`test-notes.md` §5).

## Data note
Machine-readable profile validation: `data/profile.json` mirrors the required schema fields for `tools/validate_package.py`; this file is the human-readable owner.

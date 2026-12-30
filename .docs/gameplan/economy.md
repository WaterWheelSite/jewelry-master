# Progression and Economy

Owner module: `modules/progression-and-economy.md`. This is a **simpler, pressure-free progression plan with one cosmetic soft currency** (`CUR-01` Stardust). No real-money purchases, ads, random rewards, consumables, energy, lives, timers or power upgrades exist (ASM-003, DEC-008, DEC-010). Data: commission rewards in `data/commissions.json`; simulator in `tools/economy_sim.py`; results in `data/economy-sim-results.json`.

## 1. Currencies and collectibles

| Currency ID | Name | Purpose | Sources | Sinks | Starting balance | Cap | Psych rationale |
|---|---|---|---|---|---|---|---|
| `CUR-01` | **Stardust** | Cosmetic-only currency for the 12 optional Atelier restorations | Fixed commission rewards (24 fixed amounts, 10–40 each); **no other source** | 12 Atelier restorations (416 total); **no other sink** | 0 | Soft cap 9,999 (UI displays max 4 digits; balance cannot exceed 541 in normal play) | Ownership and self-expression; visible reward for a completed piece; low-stakes choice (Heuristic: ownership; Research: autonomy) |

**Collectibles that are NOT currencies** (cannot be spent, traded or lost): 7 **Crown Gems** (`CG-01..CG-07`), 24 **Atlas pages** (`ATL-01..ATL-24`), 7 **Mother's Letters** (`ML-01..ML-07`), 3 **ending seals** (one per ending). They have no economy sink and no random source.

## 2. Full-game balance

### 2.1 Sources (every Stardust source)
| Source | When | Amount | Notes |
|---|---|---|---|
| Commission reward C-01..C-24 | First completion of each commission (on Commission Complete) | 10, 12, 14, 15, 16, 24 · 16, 25, 18, 19, 20, 28 · 20, 30, 21, 22, 23, 32 · 24, 34, 25, 26, 27, 40 | Fixed, shown in the commission preview before play; delivered exactly once per commission; derived from the completion flag, not re-added on load |
| Replay of a completed commission (read-only Atlas replay) | Any time | **0** | No board replay for reward, no farming, no double claim |
| Chapters, Crown Gems, Atlas pages, letters, endings | Milestones only | **0 Stardust** | They are collectibles/story, not currency sources |
| **Total available in the full game** | All 24 commissions | **541** | Android/iOS/desktop identical; offline identical |

### 2.2 Sinks (every Stardust sink)
| Sink ID | Item | Chapter availability | Cost | Effect | Total |
|---|---|---|---|---|---|
| `REST-01` | Brass desk lamp | CH-01 (after C-01) | 12 | Cosmetic room detail | 12 |
| `REST-02` | Mended velvet tray | CH-01 | 16 | Cosmetic room detail | 16 |
| `REST-03` | Window herb box | CH-01 | 20 | Cosmetic room detail | 20 |
| `REST-04` | Market lantern string | CH-02 (after C-06) | 24 | Cosmetic room detail | 24 |
| `REST-05` | Glass display cabinet | CH-02 | 28 | Cosmetic room detail | 28 |
| `REST-06` | Clockwork cat figurine | CH-02 | 32 | Cosmetic room detail (tiny idle tail tick; reduced-motion static) | 32 |
| `REST-07` | Star-chart wall | CH-03 (after C-12) | 36 | Cosmetic room detail | 36 |
| `REST-08` | Brass orrery | CH-03 | 40 | Cosmetic room detail (slow rings; reduced-motion static) | 40 |
| `REST-09` | Reading nook | CH-03 | 44 | Cosmetic room detail | 44 |
| `REST-10` | Celestial oculus | CH-04 (after C-18) | 48 | Cosmetic room detail | 48 |
| `REST-11` | Glass anvil | CH-04 | 54 | Cosmetic room detail | 54 |
| `REST-12` | Star-thread loom | CH-04 | 62 | Cosmetic room detail | 62 |
| **Total cost of all 12** | | | | | **416** |

There is no other sink (no hints, continues, energy, boosters, cosmetics currency packs, gifts or repair costs). Hints, Lift, Undo and Reset are free and cost 0 Stardust.

### 2.3 Chapter and whole-game balance (through launch end)
| Chapter | Commissions | Stardust earned in chapter | Cumulative earned | Restorations unlocked (cost) | Cumulative cost available | End-of-chapter surplus if all available bought | Free-player can finish story? |
|---|---|---|---|---|---|---|---|
| `CH-01` The Dust on the Bench | C-01..C-06 (6) | 91 | 91 | REST-01..03 (48) | 48 | 43 | Yes — story never checks Stardust |
| `CH-02` The Unremembered Market | C-07..C-12 (6) | 126 | 217 | REST-04..06 (84) | 132 | 85 | Yes |
| `CH-03` The Star Makers' Archive | C-13..C-18 (6) | 148 | 365 | REST-07..09 (120) | 252 | 113 | Yes |
| `CH-04` The Crown of Forgotten Stars | C-19..C-24 (6) | 176 | 541 | REST-10..12 (164) | 416 | **125** | Yes |
| **Whole game** | **24** | **541** | **541** | **12 (416)** | **416** | **125** | **Yes — all 24 commissions, 7 Crown Gems, 3 endings, 24 Atlas pages without spending anything** |

**Free-player completion and fairness (ethics rules 4–5).** The story path, every commission, every hint, all 7 Crown Gems, all 3 endings and 24 Atlas pages require **0 Stardust**. Stardust can only buy room cosmetics; a player who never opens the Atelier still finishes the whole game. A player who buys every restoration as soon as affordable owns all 12 by commission **C-20** (simulator: all 10,000 runs) and ends with exactly **125** Stardust. There is no forced grind, no dead end, no negative balance and no purchase of any kind.

### 2.4 Economy simulator results (Standard preset requires 10,000 runs when economy exists)
- Command: `python tools/economy_sim.py` (seed `20261230`, 10,000 simulated players, each with a random stable taste order for the 12 restorations; the player buys any affordable, chapter-unlocked item after each commission; rewards are fixed; replays yield 0).
- Result: **PASS** — `negative_balance_runs = 0`, `soft_lock_runs = 0`, `all_items_owned_runs = 10,000`, `runs_not_owning_all_items = 0`, end balance **125** in every run, all 12 items owned by commission **C-20** in every run.
- Per-chapter earned/cost: `{'CH-01': 91, 'CH-02': 126, 'CH-03': 148, 'CH-04': 176}` / `{'CH-01': 48, 'CH-02': 84, 'CH-03': 120, 'CH-04': 164}`.
- **Limitation:** because rewards and prices are fixed and deterministic, the end surplus is mathematically 541 − 416 = 125 in every run; the simulation's variation is purchase order, which proves that no ordering causes a negative balance or prevents owning all 12. It does not claim external validity or player enjoyment; those are playtest questions (`OQ-013`). Results file: `data/economy-sim-results.json`.

## 3. Unlock schedule

| Unlock ID | Feature / world / character / mode | Unlock condition | Exact level or currency cost | What the player sees before unlock | Psych purpose |
|---|---|---|---|---|---|
| `UNL-01` | Prologue + Chapter 1 (C-01..C-06) | New Game | Free (included in purchase) | Main menu "Play"; no locked cards | Immediate entry into the story |
| `UNL-02` | Seated/turn/thread + hints | Start of C-01 | Free | Tutorial steps TUT-001..010; Hint bulb always visible | Scaffolded onboarding |
| `UNL-03` | Atlas (`SCR-MENU-02/03`) | From main menu day 1 | Free | 24 locked silhouettes with chapter labels; progress `0/24` shown from the start | Partial progress visible from the start (goal gradient) |
| `UNL-04` | Atelier (`SCR-MENU-04`) | From main menu day 1 | Free entry; items cost Stardust | 12 items shown; chapter-locked items show lock + unlock chapter; cheap Ch1 items visible as goals | Ownership and choice; visible next reward |
| `UNL-05` | Chapter 2 — The Unremembered Market | Complete C-06 (Aurora Brooch) | Free | C-06 preview shows "Chapter 2 unlocks after this piece"; locked Ch2 tab shows its title and cover | Chapter goal gradient and curiosity |
| `UNL-06` | Chapter 3 — The Star Makers' Archive | Complete C-12 (Garnet Ring) | Free | Same pattern; hidden stair teaser after Ch2 closing beat | Midpoint pull and mystery |
| `UNL-07` | Chapter 4 — The Crown of Forgotten Stars | Complete C-18 (Verdant Parure) | Free | Forge teaser after Ch3 closing beat; Crown row shows 5/7 gems | Finale anticipation |
| `UNL-08` | Crown Gem `CG-01`..`CG-07` | Complete C-06, C-08, C-12, C-14, C-18, C-20, C-24 | Free | Crown row silhouettes in Atlas; each preview names the chapter capstone | Milestone collection |
| `UNL-09` | Atlas page `ATL-01`..`ATL-24` | Complete the matching commission | Free | Locked page silhouette; preview shows "Atlas page: locked" | Visible completion set |
| `UNL-10` | Mother's Letter `ML-01`..`ML-07` | After the matching Crown Gem | Free | Letter count `0/7` in Atlas | Story collectible |
| `UNL-11` | Restorations `REST-01..03` | CH-01 open (start) | 12 / 16 / 20 Stardust | Cards show preview art, cost, "Restore" / "Not enough Stardust" | Early autonomy; first purchase after C-01 (10 dust) is not yet enough; after C-02 (22 dust) can buy REST-01 |
| `UNL-12` | Restorations `REST-04..06` | Complete C-06 | 24 / 28 / 32 Stardust | Locked cards show "Unlocks after Chapter 1" | Chapter-linked reward |
| `UNL-13` | Restorations `REST-07..09` | Complete C-12 | 36 / 40 / 44 Stardust | Locked cards show "Unlocks after Chapter 2" | Mid-game goal |
| `UNL-14` | Restorations `REST-10..12` | Complete C-18 | 48 / 54 / 62 Stardust | Locked cards show "Unlocks after Chapter 3" | Late-game completion goal |
| `UNL-15` | Final Choice (`SCR-PLAY-07`) | Complete C-24 | Free | C-24 preview: "The last setting"; C-23/24 previews name the final choice | Autonomy at the climax |
| `UNL-16` | Endings + Epilogue + ending replays | Choose one ending at Final Choice | Free | Final Choice shows all three options and plain-language outcomes; "Not yet" available | Non-judged autonomy, closure |
| `UNL-17` | Ending seals on Atlas (max 3) | See each ending | Free | Three faint seal outlines on the Atlas cover | Collection without pressure |
| `UNL-18` | Automatic workshop tiers | Complete C-06 / C-12 / C-18 / C-24 | Free | Tier labels before/after: Dust-Stained Bench → Warm Atelier → Starlit Workshop → Star-Makers' Study → Celestial Bench | Visible story/world change |

**Timing:** there are no time-gated unlocks, daily resets, clocks, streaks or events. Day 1 / Day 7 / Day 30 are player-paced descriptions, not gates.

| Day (player-paced, ASM) | What the player likely does | What they feel | What they see | Need served | KPI to watch (if analytics consented) |
|---|---|---|---|---|---|
| Day 1 | Plays C-01..C-05 (and likely C-06), 2–3 sessions of 10–15 min; buys first Atelier items | Curiosity, tactile confidence, warmth; "one more piece" only if they choose | Tutorial → first Wake → first Crown Gem + letter → Warm Atelier bloom → Atlas 6/24 | Competence, curiosity, ownership | Tutorial completion, first commission completion, session length distribution, hint usage |
| Day 7 | Reaches Chapter 2–3, rough 10–15 commissions, 4–6 Crown Gems, 6–9 restorations | Investment in the mystery and the workshop | Midpoint reveal (Mira broke the Chorus), Starlit/Archive workshop, Atlas pages | Curiosity, relatedness, self-expression | Commission funnel (start→win), quit-at-board rate, Atelier purchase rate |
| Day 30 | Finishes 24/24 (or has finished and is replaying endings / browsing Atlas), 12/12 restorations if desired | Closure, ownership, "glad I played" | Final Choice, epilogue(s), 24/24 Atlas, full Atelier, 3 seals possible | Autonomy, closure | 24/24 completion, ending distribution (no "best" target), Thank You Test in playtest/store reviews |

## 4. Upgrades, collection and restoration tree

The Atelier is a flat set of 12 independent one-time cosmetic items (max level 1 each), grouped by chapter. There are no tiers, prerequisites between items, or gameplay upgrades. The real choice is **which detail to restore first** with a limited shared Stardust pool; all 12 are affordable by C-20 if the player buys as they go. Nothing sells power, convenience, hints or progress.

| REST ID | Name | Chapter / availability | Cost | Prerequisite | Max level | Effect | Visible world change | Approx. earliest free player (commission, ASM) | Trade-off / choice |
|---|---|---|---|---|---|---|---|---|---|
| `REST-01` | Brass desk lamp | CH-01 open | 12 | None | 1 | Cosmetic | Warm brass lamp with green-glass shade lights the bench corner | After C-02 (22 earned) | Spend now vs save for tray/herb box |
| `REST-02` | Mended velvet tray | CH-01 open | 16 | None | 1 | Cosmetic | Deep teal velvet tray with brass corner stitching | After C-02 (22) or C-03 (36) | Cheapest three total 48 vs 91 earned in Ch1 |
| `REST-03` | Window herb box | CH-01 open | 20 | None | 1 | Cosmetic | Rosemary + white flowers on the sill | After C-03 (36) | Saves nothing mechanically; pure room beauty |
| `REST-04` | Market lantern string | CH-02 after C-06 | 24 | C-06 complete | 1 | Cosmetic | Five glowing lanterns across the window | After C-07 (107 cumulative) | Ch2 items compete with saving for Ch3 |
| `REST-05` | Glass display cabinet | CH-02 after C-06 | 28 | C-06 complete | 1 | Cosmetic | Glass-and-brass cabinet with three restored pieces | After C-07 (107) | No power; visual showcase |
| `REST-06` | Clockwork cat figurine | CH-02 after C-06 | 32 | C-06 complete | 1 | Cosmetic | Brass cat on a book with gentle tail tick (static in reduced motion) | After C-07 (107) | Tobin's-gift flavour; optional |
| `REST-07` | Star-chart wall | CH-03 after C-12 | 36 | C-12 complete | 1 | Cosmetic | Indigo star-chart mural with a crown constellation | After C-13 (233 cumulative) | Ch3 items total 120 vs 148 earned in Ch3 |
| `REST-08` | Brass orrery | CH-03 after C-12 | 40 | C-12 complete | 1 | Cosmetic | Slow brass orrery on a walnut stand (static in reduced motion) | After C-13 (233) | Ambient beauty vs saving for Ch4 |
| `REST-09` | Reading nook | CH-03 after C-12 | 44 | C-12 complete | 1 | Cosmetic | Cushion, book, teacup and knitted throw by the window | After C-14 (263) | Cosy corner; no mechanics |
| `REST-10` | Celestial oculus | CH-04 after C-18 | 48 | C-18 complete | 1 | Cosmetic | Ceiling opening to stars and an aurora ribbon | After C-18 (365 cumulative) | Ch4 items total 164 vs 176 earned in Ch4 |
| `REST-11` | Glass anvil | CH-04 after C-18 | 54 | C-18 complete | 1 | Cosmetic | Translucent glass-and-brass anvil on the seven-point dais | After C-19 (389) | Endgame room centrepiece |
| `REST-12` | Star-thread loom | CH-04 after C-18 | 62 | C-18 complete | 1 | Cosmetic | Brass loom with seven glowing emotion-coloured threads | After C-20 (423; all 12 affordable) | Most expensive; all 12 still affordable by C-20 |

## 5. Anti-exploit and integrity

- **Device clock changed:** no unlock, reward, price, cooldown or event depends on the device clock. Changing the date/time forward or backward affects nothing (there are no daily rewards, streaks, timers or offline earnings).
- **Double-reward prevention / idempotent claims:** each commission has a persisted completion flag; Stardust is awarded only on the transition `uncompleted → completed`. Loading a save recomputes/validates derived totals from completion flags rather than blindly adding; replaying a completed commission is read-only and grants 0 Stardust, 0 Atlas pages and 0 Crown Gems. Atelier purchase checks ownership and balance, deducts once, sets the item flag and writes atomically; a repeated tap/claim is rejected after the first.
- **Negative balance / overflow:** purchase is disabled when `balance < cost`; each purchase is validated before deduction; balance is clamped to ≥ 0 and capped at 9,999 for display safety; normal maximum is 541. No integer overflow is possible (small ints).
- **Offline / interrupted claim / app killed during claim:** all changes are local and atomic (temp file + replace + `.bak`); a kill before replace leaves the previous save; a kill after replace keeps the new save. On load, mismatched derived state (e.g., item owned but Stardust not deducted) is repaired conservatively from completion/item flags (grant no extra Stardust; keep owned items).
- **Save-tamper handling:** single-player offline game with no leaderboards, trading, ads or purchases, so there is little incentive; loader validates ranges/types and recomputes derived totals, rejects negative/NaN values, and never crashes on tampered JSON. Item ownership flags are checked against chapter availability; if a save claims an item before its unlock condition, it is kept owned (no punitive removal) but no refund/duplicate reward is generated.
- **No dominant strategy / inflation:** every item is cosmetic and priced once; there is no grind loop, no resale, no crafting economy, no market. Total reward (541) and total cost (416) are fixed; surplus (125) is the same for every purchasing path.
- **Simulation evidence:** 10,000 runs, seed 20261230, PASS (see §2.4 and `data/economy-sim-results.json`).

## 6. Psych rationale (progression mechanics)

| Progression mechanic | Need served | Principle | Evidence strength | Design consequence |
|---|---|---|---|---|
| Linear chapter unlocks on capstones | Competence, curiosity | Goal gradient / clear next goal | Limited / Heuristic | Next chapter is previewed as locked with title/cover; no time gates |
| Crown Gems (7) | Competence, ownership | Milestone / goal gradient | Limited | One gem at each story capstone; full Crown row visible from the start with silhouettes |
| Atlas pages (24/24) | Ownership, closure | Collection / Zeigarnik closure | Heuristic | Partial progress `0/24` visible from day 1; every commission guarantees its own page; never missable |
| Stardust fixed reward | Competence, ownership | Visible progress / reward prediction | Heuristic | Reward shown in preview equals reward delivered; no random or payment variation |
| Atelier restorations (cosmetic choice) | Autonomy, self-expression | Ownership / autonomy | Heuristic / Research (autonomy) | 12 independent items, no power, shared limited pool creates real choice; all affordable by C-20 |
| Final Choice (3 endings) | Autonomy, relatedness | Autonomy support / narrative transportation | Research / Heuristic | All three options always visible with plain-language outcomes; "Not yet" allowed; all endings replayable |
| No streaks / dailies / notifications | Calm, autonomy | (absence of pressure) | — | N/A — no return-hook mechanics exist; stopping point after every commission |

## 7. Acceptance checklist

- [x] Every currency/source/sink has an ID and a test (`TC-PRG-004/005/006`, `TC-UI-008`).
- [x] Whole-game balance table is complete through launch end (24 commissions, 12 items, 541/416).
- [x] Free-player completion is verified: story/hints/endings/Atlas require 0 Stardust; all cosmetic items are optional.
- [x] Negative balances, double claims, clock cheating and interrupted claims are handled (§5).
- [x] Unlock schedule shows Day 1, Day 7 and Day 30 (player-paced, no time gates).
- [x] Simulator run count and pass criteria meet Standard preset: 10,000 runs, PASS, results saved.
- [x] Every progression mechanic has a Psych Rationale and evidence strength (§6).
- [x] No progression rule violates ethics rules 1–5: fixed rewards from play only, no random paid rewards, no pay-to-win, no paywall, no pressure.

**Compliance note.** This file satisfies the progression and economy module at design level: 1 soft currency, 12 cosmetic sinks, complete sources/sinks and chapter/whole-game balance, 18 unlock rows, 12-item restoration table, anti-exploit rules and a 10,000-run simulator PASS. Player-experience effects (whether the Atelier feels meaningful, whether the reward pacing feels good) remain `HOLD` until Gate 4/content playtests; no player data exists yet.

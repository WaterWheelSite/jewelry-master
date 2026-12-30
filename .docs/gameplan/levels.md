# Levels and Content — 24 Commissions

Owner module: `modules/level-content-design.md`. Machine-readable content: `data/commissions.json` (`starsetting-schema/1`); authored by `tools/build_commissions_data.py`; replayed by `tools/verify_commissions.py` (**PASS 24/24**). Rules live in `mechanics.md`; story beats in `narrative.md`; rewards/costs in `economy.md`.

## 1. Structure and content types

- **Launch content:** Prologue + **4 chapters × 6 commissions = 24 commissions** (`CN-01-01`..`CN-04-24`) + chapter closing cards + Final Choice + 3 endings. Each commission has one Atlas page (`ATL-01..24`). Seven commissions are **crown commissions** (`CN-01-06`, `CN-02-08`, `CN-02-12`, `CN-03-14`, `CN-03-18`, `CN-04-20`, `CN-04-24`), each awarding one Crown Gem (`CG-01..07`) and one Mother's Letter (`ML-01..07`).
- **Tiers:** Tutorial 1 · Easy 2 · Medium 6 · Hard 9 · Expert 6.
- **Types:** `tutorial` 1 (`CN-01-01`) · `standard` 12 · `relax` 3 (`CN-01-05`, `CN-03-15`, `CN-04-22`) · `story` 7 (the crown commissions) · `finale` 1 (`CN-04-24`). Every commission is no-fail and untimed; “relax” means a lower cognitive load and target-success step in the sawtooth, not a different fail rule. There is no separate bonus/daily/endless type. `CN-04-24` is the spectacle/finale.
- **Relief levels:** `CN-01-05` (after Fuse/decoy/cracks), `CN-03-15` (after the midpoint), `CN-04-22` (before the Crown frame and Starheart finale).
- **New-idea cadence:** major new rule ideas appear at C-01 (Seat/Turn/Thread basics), C-02 (Story Rule + decoy), C-03 (Twin/Fuse), C-04 (cracked groove + Lift/Undo/Reset practice), C-07 (two twins), C-09 (7 sockets; Love joins the rule), C-10 (4-way star graph), C-14 (4 decoys + midpoint), C-16 (9 sockets, 4 twins), C-21 (10 sockets, 5 twins), C-23 (fixed Crown Gems + twin supports), C-24 (Love-as-lens rule). Every 5–10 commissions introduces a structural step, while each commission adds at most one new idea to learn.
- **Decision (no range):** 24 commissions, 24 Atlas pages, 7 Crown Gems, 7 Mother's Letters, 3 endings, 12 Atelier restorations. No DLC, events or daily content at launch.

## 2. Difficulty curve (sawtooth; all targets `ASM` until measured)

| Level range | Tier / type | New element | Target first-try success | Avg. time (est. s) | Moves / time limit | Psych target | Notes |
|---|---|---|---|---|---|---|---|
| `CN-01-01` | Tutorial / tutorial | Seat, Turn, Thread | 95 % | 120 | None (no limit) | Curiosity + safe first mastery | 3-socket linear chain; 3 turns, 3 threads; guided TUT-001..005 |
| `CN-01-02` | Easy / standard | Branching thread + first decoy + Story Rule reading | 90 % | 150 | None | Reading before acting | 4 sockets; 1 decoy; one branch |
| `CN-01-03` | Easy / standard | Twin socket + Fuse | 86 % | 180 | None | New tactile merge | 5 sockets, 1 twin (2 halves); 7 turns, 5 threads |
| `CN-01-04` | Medium / standard | Cracked grooves (2) + Lift/Undo/Reset practice | 80 % | 200 | None | Routing and safe experimentation | 5 sockets, 1 twin, 2 cracks, 1 decoy |
| `CN-01-05` | Medium / relax | Combination relief (all Ch1 ideas, no new rule) | 85 % | 210 | None | Consolidation | 6 sockets, 1 twin, 2 cracks, 1 decoy; lower target step |
| `CN-01-06` | Medium / story | Chapter capstone: first crown commission | 78 % | 240 | None | Milestone + closure | 6 sockets, 1 twin, 2 cracks, 6 rule pairs; Crown Gem + letter |
| `CN-02-07` | Medium / standard | Two twin sockets | 72 % | 260 | None | Planning | 6 sockets, 2 twins, 2 cracks, 1 decoy |
| `CN-02-08` | Medium / story | Two decoys, longer rule; crown commission | 70 % | 270 | None | Story pull + reading | 6 sockets, 2 twins, 3 cracks, 2 decoys; Crown Gem + letter |
| `CN-02-09` | Hard / standard | 7 sockets; Love joins the thread | 65 % | 300 | None | First Hard ramp | 7 sockets, 2 twins, 2 cracks, 2 decoys, 7 pairs |
| `CN-02-10` | Hard / standard | 4-way star graph | 62 % | 330 | None | Spatial planning | 7 sockets, 2 twins, 3 cracks, 2 decoys |
| `CN-02-11` | Hard / standard | Archive clue (no new rule; 7-pair rule) | 60 % | 330 | None | Story deduction | 7 sockets, 2 twins, 2 cracks, 2 decoys |
| `CN-02-12` | Hard / story | 3 twins; crown capstone | 57 % | 360 | None | Hard ramp peak then chapter close | 8 sockets, 3 twins, 3 cracks, 3 decoys; Crown Gem + letter |
| `CN-03-13` | Hard / standard | 8 sockets, 4 cracks, archive opens | 60 % | 300 | None | Recovery after capstone; curiosity | 8 sockets, 3 twins, 4 cracks, 3 decoys |
| `CN-03-14` | Hard / story | Midpoint: 4 decoys, 4 cracks, Sorrow crown | 55 % | 390 | None | Hardest narrative beat; insight | 8 sockets, 3 twins, 4 cracks, 4 decoys; Crown Gem + letter |
| `CN-03-15` | Medium / relax | Relief after midpoint; all mechanics together | 72 % | 300 | None | Relief, relatedness | 8 sockets, 3 twins, 4 cracks, 4 decoys; lower target step |
| `CN-03-16` | Hard / standard | 9 sockets, 4 twins | 57 % | 360 | None | Renewed challenge | 9 sockets, 4 twins, 5 cracks, 4 decoys |
| `CN-03-17` | Hard / standard | Five cracked grooves; star-map clue | 55 % | 390 | None | Planning around obstacles | 9 sockets, 4 twins, 5 cracks, 4 decoys |
| `CN-03-18` | Hard / story | Chapter capstone: 9 sockets, 5 cracks | 52 % | 420 | None | Peak of Chapter 3 + Crown Gem | 9 sockets, 4 twins, 5 cracks, 4 decoys, 8 pairs |
| `CN-04-19` | Expert / standard | 9 sockets; Golden Yesterday plan | 55 % | 360 | None | Expert entry | 9 sockets, 4 twins, 5 cracks, 5 decoys |
| `CN-04-20` | Expert / story | Crown Gem of Joy; every idea | 50 % | 420 | None | High skill + narrative lift | 9 sockets, 4 twins, 5 cracks, 5 decoys, 8 pairs |
| `CN-04-21` | Expert / standard | 10 sockets, 5 twins | 52 % | 420 | None | Peak structural load | 10 sockets, 5 twins, 6 cracks, 5 decoys, 9 pairs |
| `CN-04-22` | Expert / relax | Relief before the Crown; 10 sockets but lower target step | 62 % | 420 | None | Calm before finale | 10 sockets, 5 twins, 6 cracks, 5 decoys, 8 pairs |
| `CN-04-23` | Expert / story | Six Crown Gems fixed; only 3 twin support settings remain | 55 % | 420 | None | Focused, story-forward puzzle | 9 sockets, 6 fixed gems, 3 twins, 5 cracks, 4 shape-decoys |
| `CN-04-24` | Expert / finale | Love is the lens: every legal thread is a Love pair | 50 % | 480 | None | Final mastery + decision | 10 sockets, 5 twins, 6 cracks, 5 shape-decoys, 6 pairs |

**Sawtooth notes.** Ramps build across ~3 commissions, then a relax or story relief step; target success declines from 95 % to ~50–60 % with hints always available. C-13 (60 % after C-12's 57 %) is an intentional recovery step. Content playtest must record actual first-try success and time; if measured values differ by more than ~15 percentage points or 60 seconds from these estimates, tune `target_success`, decoy counts or Story Rule length and re-run `verify_commissions.py`.

## 3. Content-unit specification: `starsetting-schema/1`

| Field | Rule |
|---|---|
| `id` | `CN-<CC>-<NN>` (stable, unique); index 1–24 maps to chapter `CH-01`..`CH-04`; builder/validator enforce `CN-01-01`..`CN-04-24` order |
| `index`, `chapter` | Integer 1–24 and existing chapter ID; six per chapter |
| `title`, `jewel_type`, `customer_id`, `customer_name`, `place` | Non-empty strings; customer IDs exist in `narrative.md` cast/client list |
| `tier`, `type` | `Tutorial` / `Easy` / `Medium` / `Hard` / `Expert`; `tutorial` / `standard` / `relax` / `story` / `finale` |
| `new_element` | Non-empty short string; matches the one-idea table / tutorial plan |
| `story_rule` | Array of ≥ 2 unordered emotion pairs (lowercase emotion IDs, no self-pair, no duplicate pair); every solution thread between sockets must be an allowed pair; decoy rule enforced |
| `story_beat_ids` | 2 IDs `[intro, reveal]` for non-crown commissions; 3 `[intro, reveal, letter]` for crown commissions; exact ID mapping (`STB-004+index-1`, `STB-028+index-1`, letter `STB-052..058`) |
| `atlas_page_id`, `memory_title` | `ATL-01..24`, unique, matches index; non-empty memory title |
| `crown_gem_id`, `mother_letter_id` | `null` for non-crown; exactly `CG-01/02/03/04/05/06/07` + `ML-01..07` at indices 6, 8, 12, 14, 18, 20, 24 |
| `dust_reward` | Positive integer; sum across 24 = 541 |
| `estimated_time_s`, `target_success` | 60–600 s; 0.45–0.98; `ASM` |
| `music_base`, `music_layer` | Chapter base/layer IDs `MUS-003/004` (CH-01), `005/006` (CH-02), `007/008` (CH-03), `009/010` (CH-04) |
| `board` | `cols=12`, `rows=7`, clasp `{id:"C0", pos:[0,3]}` |
| `sockets` | 3–10; unique `S1..Sn`; `cut` in 6 cuts; `prongs` 1 or 2 unique N/E/S/W; `pos` in bounds and unique with clasp; `fixed_gem` null or `{emotion, notch=prong}` (fixed sockets are never twin) |
| `edges` | Non-empty; endpoints in sockets ∪ `{C0}`; no self/duplicate edge; edges do not cross geometrically; `cracked` boolean |
| `gems` | Unique `G*`; `emotion` in 7, `cut` in 6, `notch` N/E/S/W, `half` null/A/B, `decoy` boolean; real loose gems + fixed gems = total seats (twin = 2) |
| `solution` | Ordered operations `seat`, `turn` (one quarter-turn per op), `fuse`, `thread`; must replay to a win under the exact rules; uses every real gem once and no decoy; every thread legal at the moment applied |
| `stats` | Must equal computed counts (sockets, seats, fixed, twins, decoys, cracked, tray real/total, rule pairs, turns, threads, steps) |
| Validation rules | Unique IDs; allowed enums; in-bounds; no overlapping positions; no crossing edges; goal reachable; canonical solution valid; hint plan legal; decoys structurally unable to win; schema version present; story/Atlas/Crown mappings resolve. A content unit is **rejected** if it is unsolvable, ambiguous, uses a decoy in the solution, has a cracked edge needed for connectivity, has a crossing/duplicate edge, has a hint that contradicts rules, or introduces a mechanic before its tutorial. |

**Small valid excerpt (shape only; full file is `data/commissions.json`):**

```json
{
  "id": "CN-01-01",
  "index": 1,
  "chapter": "CH-01",
  "title": "The Unfinished Setting",
  "tier": "Tutorial",
  "type": "tutorial",
  "story_rule": [["longing", "serenity"], ["longing", "wonder"]],
  "story_beat_ids": ["STB-004", "STB-028"],
  "atlas_page_id": "ATL-01",
  "crown_gem_id": null,
  "mother_letter_id": null,
  "dust_reward": 10,
  "estimated_time_s": 120,
  "target_success": 0.95,
  "music_base": "MUS-003",
  "music_layer": "MUS-004",
  "board": {"cols": 12, "rows": 7, "clasp": {"id": "C0", "pos": [0, 3]}},
  "sockets": [
    {"id": "S1", "cut": "round", "prongs": ["E"], "pos": [2, 3], "fixed_gem": null},
    {"id": "S2", "cut": "pear", "prongs": ["S"], "pos": [4, 3], "fixed_gem": null},
    {"id": "S3", "cut": "emerald", "prongs": ["N"], "pos": [6, 3], "fixed_gem": null}
  ],
  "edges": [{"a": "C0", "b": "S1", "cracked": false}, {"a": "S1", "b": "S2", "cracked": false}, {"a": "S2", "b": "S3", "cracked": false}],
  "gems": [
    {"id": "G1", "emotion": "wonder", "cut": "round", "notch": "N", "half": null, "decoy": false},
    {"id": "G2", "emotion": "longing", "cut": "pear", "notch": "N", "half": null, "decoy": false},
    {"id": "G3", "emotion": "serenity", "cut": "emerald", "notch": "N", "half": null, "decoy": false}
  ],
  "solution": [
    {"op": "seat", "gem": "G1", "socket": "S1"}, {"op": "turn", "gem": "G1"},
    {"op": "seat", "gem": "G2", "socket": "S2"}, {"op": "turn", "gem": "G2"}, {"op": "turn", "gem": "G2"},
    {"op": "seat", "gem": "G3", "socket": "S3"},
    {"op": "thread", "a": "C0", "b": "S1"}, {"op": "thread", "a": "S1", "b": "S2"}, {"op": "thread", "a": "S2", "b": "S3"}
  ]
}
```

(Fields omitted above are present in the real file: `new_element`, `customer_*`, `place`, `jewel_type`, `memory_title`, `atlas_page_title`, `crown_gem_name`, `stats`.)

### 3.1 All 24 commissions — summary table

| # | ID | Title | Jewel / customer | Ch | Tier | Type | Sockets (twins) | Fixed | Tray real + decoys | Cracks | Rule pairs | Canonical steps (turns/threads) | Dust | Est. s | Target first-try | New element |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | `CN-01-01` | The Unfinished Setting | Unfinished Hushlight Necklace / Lumi | CH-01 | Tutorial | tutorial | 3 (0) | 0 | 3 + 0 | 0 | 2 | 9 (3/3) | 10 | 120 | 95% | Seat, Turn, Thread |
| 2 | `CN-01-02` | The Baker's Locket | Flour-Dusted Locket / Marisol the baker | CH-01 | Easy | standard | 4 (0) | 0 | 4 + 1 | 0 | 3 | 12 (4/4) | 12 | 150 | 90% | Branching thread + first decoy |
| 3 | `CN-01-03` | The Ring That Waited | Broken Engagement Ring / Old Fen the clockmaker | CH-01 | Easy | standard | 5 (1) | 0 | 6 + 0 | 0 | 4 | 19 (7/5) | 14 | 180 | 86% | Twin socket + Fuse |
| 4 | `CN-01-04` | The Charm Bracelet | Child's Charm Bracelet / Pip | CH-01 | Medium | standard | 5 (1) | 0 | 6 + 1 | 2 | 4 | 19 (7/5) | 15 | 200 | 80% | Cracked grooves + second decoy |
| 5 | `CN-01-05` | The Lamplighter's Cufflink | Lamplighter's Cufflink / Tobin | CH-01 | Medium | relax | 6 (1) | 0 | 7 + 1 | 2 | 4 | 24 (10/6) | 16 | 210 | 85% | Combined twin, decoy and cracked grooves |
| 6 | `CN-01-06` | The Aurora Brooch | Aurora Brooch / Mira's sealed letter | CH-01 | Medium | story | 6 (1) | 0 | 7 + 1 | 2 | 6 | 24 (10/6) | 24 | 240 | 78% | Chapter capstone: every Chapter 1 idea |
| 7 | `CN-02-07` | The Tea-Seller's Signet | Tea-Seller's Signet Ring / Anise the tea seller | CH-02 | Medium | standard | 6 (2) | 0 | 8 + 1 | 2 | 6 | 28 (12/6) | 16 | 260 | 72% | Two twin sockets |
| 8 | `CN-02-08` | The Moonlit Earrings | Pair of Moonlit Earrings / Madame Odessa Vane | CH-02 | Medium | story | 6 (2) | 0 | 8 + 2 | 3 | 6 | 27 (11/6) | 25 | 270 | 70% | Two decoys; Odessa's first visit |
| 9 | `CN-02-09` | The Music Box Pendant | Music Box Pendant / Cass the violinist | CH-02 | Hard | standard | 7 (2) | 0 | 9 + 2 | 2 | 7 | 31 (13/7) | 18 | 300 | 65% | 7 sockets; Love joins the thread |
| 10 | `CN-02-10` | The Dancer's Anklet | Dancer's Anklet / Nadia the dancer | CH-02 | Hard | standard | 7 (2) | 0 | 9 + 2 | 3 | 6 | 31 (13/7) | 19 | 330 | 62% | 4-way star graph |
| 11 | `CN-02-11` | The Archivist's Spectacle Chain | Archivist's Spectacle Chain / Master Quill the archivist | CH-02 | Hard | standard | 7 (2) | 0 | 9 + 2 | 2 | 7 | 31 (13/7) | 20 | 330 | 60% | A jewel that contradicts the official history |
| 12 | `CN-02-12` | The Garnet Ring | Captain's Garnet Ring / Captain Brann | CH-02 | Hard | story | 8 (3) | 0 | 11 + 3 | 3 | 8 | 38 (16/8) | 28 | 360 | 57% | 3 twin sockets; Odessa's true aim surfaces |
| 13 | `CN-03-13` | The Apprentice's First Pin | Star Maker Apprentice Pin / Lumi | CH-03 | Hard | standard | 8 (3) | 0 | 11 + 3 | 3 | 7 | 38 (16/8) | 20 | 300 | 60% | 8 sockets; four cracked grooves; archive opens |
| 14 | `CN-03-14` | The Weeping Sapphire | Weeping Sapphire Brooch / Mira's memory echo | CH-03 | Hard | story | 8 (3) | 0 | 11 + 4 | 4 | 7 | 38 (16/8) | 30 | 390 | 55% | Midpoint: 4 decoys and 4 cracked grooves |
| 15 | `CN-03-15` | The Twin Star Cufflinks | Twin Star Cufflinks / Tobin | CH-03 | Medium | relax | 8 (3) | 0 | 11 + 4 | 4 | 7 | 38 (16/8) | 21 | 300 | 72% | Relief after the midpoint; all mechanics together |
| 16 | `CN-03-16` | The Bridal Tiara | Odessa's Bridal Tiara / Wren, Odessa's assistant | CH-03 | Hard | standard | 9 (4) | 0 | 13 + 4 | 5 | 8 | 45 (19/9) | 22 | 360 | 57% | 9 sockets; 4 twin sockets |
| 17 | `CN-03-17` | The Star-Map Brooch | Star-Map Brooch / Master Orin's memory echo | CH-03 | Hard | standard | 9 (4) | 0 | 13 + 4 | 5 | 7 | 45 (19/9) | 23 | 390 | 55% | Five cracked grooves; where the seventh stone hides |
| 18 | `CN-03-18` | The Verdant Parure | Verdant Parure / Mira's third letter | CH-03 | Hard | story | 9 (4) | 0 | 13 + 4 | 5 | 8 | 45 (19/9) | 32 | 420 | 52% | Chapter capstone: 9 sockets and 5 cracked grooves |
| 19 | `CN-04-19` | The Gilded Court's Chain | Gilded Court Ceremonial Chain / Wren, Odessa's assistant | CH-04 | Expert | standard | 9 (4) | 0 | 13 + 5 | 5 | 7 | 45 (19/9) | 24 | 360 | 55% | 9 sockets; the Court's Golden Yesterday plan |
| 20 | `CN-04-20` | The Sunfire Brooch | Sunfire Brooch / Pip, remembering | CH-04 | Expert | story | 9 (4) | 0 | 13 + 5 | 5 | 8 | 45 (19/9) | 34 | 420 | 50% | Chapter capstone: every idea; Crown Gem of Joy |
| 21 | `CN-04-21` | The Court Assayer's Lorgnette | Odessa's Lorgnette / Madame Odessa Vane | CH-04 | Expert | standard | 10 (5) | 0 | 15 + 5 | 6 | 9 | 52 (22/10) | 25 | 420 | 52% | 10 sockets; 5 twin sockets |
| 22 | `CN-04-22` | The Minstrel's Star Pendant | Minstrel's Star Pendant / Cass the violinist | CH-04 | Expert | relax | 10 (5) | 0 | 15 + 5 | 6 | 8 | 52 (22/10) | 26 | 420 | 62% | Relief before the Crown; the market remembers |
| 23 | `CN-04-23` | The Crown Frame | The Celestial Crown Frame / Lumi | CH-04 | Expert | story | 9 (3) | 6 | 6 + 4 | 5 | 8 | 28 (10/9) | 27 | 420 | 55% | Six Crown Gems fixed; only the twin support settings remain |
| 24 | `CN-04-24` | The Starheart Ruby | The Starheart Parure / Mira's last letter | CH-04 | Expert | finale | 10 (5) | 0 | 15 + 5 | 6 | 6 | 52 (22/10) | 40 | 480 | 50% | Love is the lens: every legal thread is a Love pair |

**Data-level totals (from `verify_commissions.py`):** 24 commissions; 24 Atlas pages; 7 Crown Gems; 7 Mother's Letters; 55 commission-linked story beats; 541 Stardust; 64 twin sockets; 68 decoys; 80 cracked grooves; 816 canonical operations (all replayed to win). Tier counts: Tutorial 1, Easy 2, Medium 6, Hard 9, Expert 6. Type counts: tutorial 1, standard 12, relax 3, story 7, finale 1.

## 4. Full sample commissions (8 of 24; required 5–10)

Each sample records: ID, goal, layout, objects, limits, reward, intended solution, teaching purpose, expected difficulty, expected time, Psych Rationale and data-format compliance. The exact canonical op list is in `data/commissions.json` and replayed by `tools/verify_commissions.py`; below is the human-readable equivalent. There is no star threshold or move limit — the only goal is the Wake condition `R ∧ C` (`mechanics.md` §3.6).

### 4.1 `CN-01-01` — The Unfinished Setting (Tutorial; required tutorial sample)
- **Goal:** wake Mira's unfinished necklace (3 sockets, all ready + connected to clasp).
- **Layout / objects:** chain `C0(0,3)–S1(2,3)–S2(4,3)–S3(6,3)`; S1 round prong E, S2 pear prong S, S3 emerald prong N; 3 real gems G1 Wonder round (1 turn), G2 Longing pear (2 turns), G3 Serenity emerald (0 turns); no twins, decoys or cracks; Story Rule = {Wonder–Longing, Longing–Serenity}.
- **Limits / thresholds:** none; hints from HUD; Stardust reward 10 (shown in preview).
- **Intended solution:** seat G1→S1, turn G1 once (locks); seat G2→S2, turn twice (locks); seat G3→S3 (already aligned); thread C0–S1, S1–S2, S2–S3 → Wake (9 canonical steps: 3 turns, 3 threads).
- **Teaching purpose / tutorial:** TUT-001..005 — read the board, seat by cut, turn to prong, thread from clasp, wake. **Expected time:** 120 s; **target first-try success:** 95 %.
- **Psych rationale:** first safe competence win; the player's first thread produces an immediate audible/visible link (Heuristic: scaffolding; Research: self-determination). **Data compliance:** all schema fields valid; `story_beat_ids = [STB-004, STB-028]`; `ATL-01`; 9-step solution replayed.

### 4.2 `CN-01-02` — The Baker's Locket (Easy; required Easy sample)
- **Goal:** wake the locket (4 sockets; introduce a branch and a decoy).
- **Layout / objects:** `C0(0,3)–S1(2,3)`; S1 branches to S2(4,2) and S3(4,4); S2→S4(6,2). S1 oval E, S2 round S, S3 heart N, S4 pear E. Real gems: Wonder oval (1), Joy round (2), Serenity heart (1), Longing pear (0). Decoy: Courage round (fits S2's cut, but Courage is absent from the rule and S2 is not beside the clasp, so it can never be threaded). Rule: Wonder–Joy, Wonder–Serenity, Joy–Longing. No cracks.
- **Limits / thresholds:** none; reward 12 Stardust. **Intended solution:** Wonder→S1 (1 turn), Joy→S2 (2), Serenity→S3 (1), Longing→S4 (0); threads C0–S1, S1–S2, S1–S3, S2–S4 (12 steps: 4 turns, 4 threads). S4 connects via S2 (Joy–Longing).
- **Teaching purpose / tutorial:** TUT-006 — read the Story Rule and spot that not every stone belongs. **Expected time:** 150 s; **target first-try success:** 90 %.
- **Psych rationale:** reading-before-acting; a branch makes connectivity visible; the decoy is always solvable from visible info (Limited: productive struggle with safe practice). **Data compliance:** 4 sockets, 5 tray gems (4 real + 1 decoy), 4 rule pairs? Rule pairs = 3; `story_beat_ids = [STB-005, STB-029]`, `ATL-02`; solution replayed.

### 4.3 `CN-01-04` — The Charm Bracelet (Medium; required Medium sample; the brief's child's bracelet)
- **Goal:** recreate Pip's charm bracelet (5 sockets, 1 twin, 2 cracks, 1 decoy).
- **Layout / objects:** `C0(0,3)–S1(2,3)`; S1→S2(4,2), S1→S3(4,4); S2→S4 twin(6,2, prongs W/E); S3→S5(6,4); cracked edges S4–S5 and S2–S5 (cannot be used). Cuts: S1 oval E, S2 round S, S3 heart N, S4 twin pear W/E, S5 marquise E. Real gems: Love oval (1), Joy round (2), Longing heart (1), Serenity halves A (2 turns)/B (1 turn) for S4, Wonder marquise (0). Decoy: Courage heart (fits S3's cut; Courage absent from rule; S3 not beside clasp). Rule: Love–Joy, Love–Longing, Joy–Serenity, Longing–Wonder.
- **Limits / thresholds:** none; reward 15 Stardust. **Intended solution:** Love→S1 (1 turn); Joy→S2 (2); Longing→S3 (1); two Serenity halves→S4, each turned to its prong, then Fuse; Wonder→S5 (0); threads C0–S1, S1–S2, S1–S3, S2–S4, S3–S5 (19 steps: 7 turns, 5 threads). Cracks force S4 through S2 and S5 through S3.
- **Teaching purpose / tutorial:** TUT-008 (cracked groove) and TUT-009 (Lift/Undo/Reset free). **Expected time:** 200 s; **target first-try success:** 80 %.
- **Psych rationale:** first routing puzzle; cracks make the plan a real choice without a fail state (Heuristic: flow/sawtooth). **Data compliance:** `story_beat_ids = [STB-007, STB-031]`, `ATL-04`; 6 real + 1 decoy gems, 1 twin, 2 cracked, 4 rule pairs; solution replayed.

### 4.4 `CN-01-05` — The Lamplighter's Cufflink (Medium, relax; required Relax sample)
- **Goal:** wake Tobin's cufflink (6 sockets, 1 twin, 2 cracks, 1 decoy; consolidation, no new rule).
- **Layout / objects:** `C0–S1(round E)–{S2(oval S), S3(pear N)}`; S2→S4(emerald S) and S2→S5 twin(round W/E); S3→S5 and S3→S6(marquise N); S4–S5 and S5–S6 are cracked. Real gems: Courage round (1), Sorrow oval (3), Joy pear (2), Wonder emerald (1), Wonder halves A (1)/B (2), Serenity marquise (0). Decoy: Love oval (rule lacks Love; S2 not beside clasp). Rule: Courage–Sorrow, Courage–Joy, Sorrow–Wonder, Joy–Serenity. Solution: courage→S1, sorrow→S2, joy→S3, wonder→S4, wonder halves→S5 + Fuse, serenity→S6; threads C0–S1, S1–S2, S1–S3, S2–S4, S2–S5, S3–S6 (24 steps: 10 turns, 6 threads).
- **Limits / thresholds:** none; reward 16 Stardust. **Teaching purpose / tutorial:** TUT-010 (hints). **Expected time:** 210 s; **target first-try success:** 85 % (relax step: higher than C-04’s 80 %, lower structural load).
- **Psych rationale:** consolidation builds competence and relief after two new ideas; Tobin’s personal story supports relatedness. **Data compliance:** `story_beat_ids = [STB-008, STB-032]`, `ATL-05`; type `relax`, 4 rule pairs; all stats in data; replayed.

### 4.5 `CN-02-08` — The Moonlit Earrings (Medium, story; Odessa's first visit, Crown Gem #2)
- **Goal:** wake the pair of moonlit earrings (6 sockets, 2 twins, 3 cracks, 2 decoys).
- **Layout / objects:** `C0–S1(oval E)–{S2(pear S), S3(round N)}`; S2→S4 twin(heart W/E); S3→S5 twin(emerald W/E); S4→S6(marquise W); S5→S6; cracks S4–S5, S2–S5, S2–S3. Real gems: Longing oval (1), Sorrow pear (2), Wonder round (1), Courage heart halves (2,1), Serenity emerald halves (1,3), Joy marquise (0). Decoys: Love pear and Love round (Love absent from rule; no clasp-adjacent fit). Rule: Longing–Sorrow, Longing–Wonder, Sorrow–Courage, Wonder–Serenity, Courage–Joy, Serenity–Joy. Solution: S1 longing (1), S2 sorrow (2), S3 wonder (1), S4 courage halves + Fuse, S5 serenity halves + Fuse, S6 joy; threads C0–S1, S1–S2, S1–S3, S2–S4, S3–S5, S4–S6 (27 steps: 11 turns, 6 threads).
- **Limits / thresholds:** none; reward 25 Stardust + `CG-02 Tidal Moonstone` + `ML-02`. **Teaching purpose:** story capstone; two twins + two decoys; Odessa as a courteous, complicated figure. **Expected time:** 270 s; **target first-try success:** 70 %.
- **Psych rationale:** mastery consolidation with narrative curiosity (Heuristic: narrative transportation; Limited: goal gradient). **Data compliance:** `story_beat_ids = [STB-011, STB-035, STB-053]`, `ATL-08`, crown `CG-02`, letter `ML-02`; replayed.

### 4.6 `CN-02-12` — The Garnet Ring (Hard, story; Crown Gem #3, end of Chapter 2)
- **Goal:** wake Captain Brann's garnet ring (8 sockets, 3 twins, 3 cracks, 3 decoys, 8 rule pairs).
- **Layout / objects:** `C0–S1(oval E)–{S2(round S), S3(pear N)}`; S2→S4 twin(heart W/E); S3→S5 twin(emerald W/E); S4→S6(marquise E); S5→S6, S5→S7 twin(round W/E), S6→S7, S7→S8(oval W); cracks S2–S3, S4–S5, S2–S5. Real gems: Courage oval (1), Sorrow round (2), Longing pear (1), Longing heart halves (2,1), Joy emerald halves (2,1), Wonder marquise (2), Love round halves (1,2), Wonder oval (0). Decoys: 3 Serenity gems (round, pear, marquise) — Serenity absent from rule and none fits a clasp-adjacent socket. Rule: Courage–Longing, Courage–Sorrow, Joy–Longing, Joy–Love, Joy–Wonder, Longing–Sorrow, Longing–Wonder, Love–Wonder. Solution: S1–S8 seats/locks as above, S4/S5/S7 fused; threads C0–S1, S1–S2, S1–S3, S2–S4, S3–S5, S4–S6, S5–S7, S7–S8 (38 steps: 16 turns, 8 threads).
- **Limits / thresholds:** none; reward 28 Stardust + `CG-03 Ember Garnet` + `ML-03`. **Teaching purpose:** ramp peak before the chapter close; player uses all Chapter 2 mechanics with three twins and three decoys. **Expected time:** 360 s; **target first-try success:** 57 %.
- **Psych rationale:** competence under load, followed by a strong milestone/closure; Odessa’s plan surfaces (Heuristic: flow, peak-end). **Data compliance:** `story_beat_ids = [STB-015, STB-039, STB-054]`, `ATL-12`, crown `CG-03`, letter `ML-03`; replayed.

### 4.7 `CN-04-20` — The Sunfire Brooch (Expert, story; Crown Gem #6, Pip returns)
- **Goal:** wake the Sunfire Brooch (9 sockets, 4 twins, 5 cracks, 5 decoys, 8 rule pairs).
- **Layout / objects:** `C0–S1(oval E)–{S2(round S), S3(pear N)}`; S2→S4 twin(heart W/E); S3→S5 twin(emerald W/E), S3→S6 twin(marquise W/E); S4→S7 twin(round W/E); S5→S7, S5→S8(heart E), S6→S8; S7→S9(marquise W); cracks S7–S8, S4–S5, S5–S6, S2–S5, S8–S9. Real gems: Joy oval (1), Wonder round (2), Courage pear (1), Serenity heart halves (2,1), Love emerald halves (1,3), Longing marquise halves (2,1), Joy round halves (1,2), Wonder heart (0), Love marquise (2). Decoys: 5 Sorrow gems (round ×2, pear ×2, heart ×1) — Sorrow absent from rule; all compatible seats (S2, S3/S8, S8) are not beside the clasp. Rule: Joy–Wonder, Joy–Courage, Wonder–Serenity, Courage–Love, Courage–Longing, Serenity–Joy, Love–Wonder, Joy–Love. Solution: G1→S1 (1); G2→S2 (2); G3→S3 (1); G4/G5→S4 + Fuse; G6/G7→S5 + Fuse; G8/G9→S6 + Fuse; G10/G11→S7 + Fuse; G12→S8; G13→S9 (2 turns); threads C0–S1, S1–S2, S1–S3, S2–S4, S3–S5, S3–S6, S4–S7, S5–S8, S7–S9 (45 steps: 19 turns, 9 threads).
- **Limits / thresholds:** none; reward 34 Stardust + `CG-06 Sunfire Citrine` + `ML-06`. **Teaching purpose:** Expert capstone before the 10-socket endgame; Pip’s “joy with room for rain” mirrors the rule mix. **Expected time:** 420 s; **target first-try success:** 50 %.
- **Psych rationale:** high competence challenge paired with a warm relatedness payoff; milestone within the sawtooth (Heuristic: flow, narrative transportation). **Data compliance:** `story_beat_ids = [STB-023, STB-047, STB-057]`, `ATL-20`, crown `CG-06`, letter `ML-06`; replayed.

### 4.8 `CN-04-24` — The Starheart Ruby (Expert, finale/spectacle; Crown Gem #7, Final Choice)
- **Goal:** wake the Starheart Parure (10 sockets, 5 twins, 6 cracks, 5 shape-decoys) — the final, largest setting; then make the Final Choice.
- **Layout / objects:** `C0–S1(oval E)–{S2(round S), S3(pear N)}`; S2→S4 twin(heart W/E); S3→S5 twin(emerald W/E), S3→S6 twin(marquise W/E); S5→S7 twin(round W/E), S5→S8 twin(heart W/E); S6→S8; S7→S9(oval W); S9→S10(oval W); cracks S2–S5, S4–S7, S8–S10, S7–S8, S4–S5, S5–S6. Real gems: S1 Love oval (1), S2 Wonder round (2), S3 Joy pear (1), S4 Love heart halves (2,1), S5 Love emerald halves (1,3), S6 Love marquise halves (2,1), S7 Courage round halves (1,2), S8 Serenity heart halves (2,1), S9 Love oval (0), S10 Sorrow oval (2). Decoys: 5 full gems of cuts that exist only in twin sockets or fixed seats (Wonder heart, Longing heart, Joy emerald, Courage emerald, Serenity marquise) — none can be seated in any empty socket. **Rule:** all six Love–X pairs (Love–Wonder, Love–Longing, Love–Courage, Love–Sorrow, Love–Serenity, Love–Joy). Solution: seats/locks + Fuse S4, S5, S6, S7, S8; threads C0–S1, S1–S2, S1–S3, S2–S4, S3–S5, S3–S6, S5–S7, S5–S8, S7–S9, S9–S10 (52 steps: 22 turns, 10 threads). Love gems act as hubs: every thread is a Love pair, hence “Love is the lens”.
- **Limits / thresholds:** none; reward 40 Stardust + `CG-07 Starheart Ruby` + `ML-07`, then Final Choice (`SCR-PLAY-07`) with three endings; "Not yet" saves and returns. **Teaching purpose:** final mastery and thematic climax; TUT-012 warns “every allowed pair includes Love”. **Expected time:** 480 s; **target first-try success:** 50 %.
- **Psych rationale:** autonomy at the climax (three endings, no “best” label), relatedness (Mira’s last letter), competence (the largest board using every mechanic). (Research: autonomy; Heuristic: narrative transportation, peak-end.) **Data compliance:** `story_beat_ids = [STB-027, STB-051, STB-058]`, `ATL-24`, crown `CG-07`, letter `ML-07`; 15 real + 5 decoys; replayed; decoys are shape-unusable so they can never be part of a win.

## 5. Content pipeline

1. **Authoring:** add or edit a commission in `tools/build_commissions_data.py` (sockets with cuts/prongs/positions, edges with optional cracks, Story Rule pairs, per-socket emotion + turn count, decoys). The builder derives each gem's initial notch from the target prong and turn count, generates the canonical seat/turn/fuse sequence and a legal BFS thread tree, and checks planarity, decoy usability and seat counts. Run `python tools/build_commissions_data.py` → `data/commissions.json`.
2. **Automated validation:** run `python tools/verify_commissions.py` (independent replay, schema/ID/enum/bounds, solution reachability, stats consistency, decoy checks, negative cases). **Reject** any commission that fails, has a crossing/duplicate edge, needs a cracked edge for connectivity, uses a decoy, or cannot reach all sockets through legal pairs.
3. **Human play check:** play the commission on target hardware using only on-screen information; confirm the Story Rule is readable, the intended insight is discoverable in ≤ 2 hint stages for a target player, hint copy matches the board, and no soft lock occurs. A commission is rejected if the human play check contradicts the data validator (fix data, re-run).
4. **Acceptance criteria per commission:** validator PASS; human play check PASS; no new rule before its tutorial; reward matches preview; estimated time within 50–150 % in content playtest (else adjust and re-test); hint plan legal; story beats present and ≤ 2 short lines; Atlas/Crown/letter IDs resolve.
5. **Production rate estimate (`ASM`):** 2–3 commissions per week for a small team once the authoring DSL, art pair pipeline and tutorial patterns are stable (24 commissions ≈ 10–12 content weeks, overlapping with art/audio), plus a vertical-slice buffer. Validate actual throughput after Chapter 1.
6. **Versioning and rollback:** `schema = starsetting-schema/1`, `version = 1`; content data ships with the game build and is validated before build. Any future content pack is a versioned data package with its own validator run; rollback = ship the previous validated data pack (the game refuses a data pack whose schema/version it does not know and falls back to the bundled pack with a non-blocking message). No remote live configuration is required at launch (offline premium game).
7. **Quality bar for release:** all 24 commissions PASS `verify_commissions.py`; all 24 human play checks signed; zero P0/P1 data defects; 99 test cases executed with evidence (`test-notes.md`); tutorial comprehension threshold met in Gate 4.

## 6. Post-launch content

**N/A for live operations at launch** — the business model is premium one-off (Monetization and live ops NOT APPLICABLE; Retention NOT APPLICABLE). No events, seasons, dailies or live content are planned. If a post-launch content pack is greenlit, it follows `release-legal.md` §4's 90-day plan: a free or paid **Keepsake Update** of 4 side commissions would be authored in the same DSL, validated with `verify_commissions.py`, given its own story beats, art pairs and prompts, and released without timers, FOMO, paid-only progress or new currencies; approval and legal review required before production.

## 7. Acceptance checklist

- [x] Every commission has an ID, tier, type, intended solution and no star/move thresholds (N/A — no scoring; goal is Wake).
- [x] Every launch commission passes the automated replay (`verify_commissions.py` PASS 24/24).
- [x] Required sample count (Standard 5–10) met with **8 full samples** covering Tutorial, Easy, Medium, Hard, Expert, Relax, Story and Finale.
- [x] Every hint solution matches the canonical data (`solution`; `TC-DAT-005`).
- [x] Difficulty curve shows sawtooth ramps and relief levels (C-05, C-15, C-22).
- [x] No commission requires a paid hint or purchase; hints free/unlimited.
- [x] Relax commissions have no fail state (all commissions are no-fail).
- [ ] Every commission's target duration validated in playtest within tolerance — **HOLD** (no playtest yet; `OQ-013`; content playtest plan in `test-notes.md` §4).
- [x] All content units checked for solvability, soft locks and broken data by `tools/verify_commissions.py`.

**Compliance note.** This file satisfies the level and content module at design level: 4 chapters × 6 commissions, full difficulty curve, schema and validation rules, 24-row content table, 8 fully described samples, content pipeline and acceptance criteria. All 24 canonical solutions are machine-replayed; player-facing time/success targets and the human play check remain `HOLD` until prototype/content playtests.

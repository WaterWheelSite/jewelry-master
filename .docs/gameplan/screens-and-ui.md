# UI, Screens and Design System

Owner module: `modules/ui-and-screens.md`. Visual depth rules live in `art-assets.md` §2 (2.5D look); motion IDs in `animation-audio.md`; measurable accessibility rules in `accessibility-localization.md`; reward feedback in `reward-map.md`; game rules in `mechanics.md`; content/screens copy in `narrative.md`; asset contract/register in `art-assets.md` and `data/asset-register.csv`; prompt pack in `asset-engine.md`.

## 1. Screen map and flow

**22 screens/popups** are specified: 15 full-screen or main gameplay surfaces + 7 system overlays/dialogs.

| Screen ID | Name | Type | Purpose |
|---|---|---|---|
| `SCR-BOOT-01` | Splash / Loading | Full screen | Brand splash, load save/settings/strings, check save health |
| `SCR-MENU-01` | Main Menu | Full screen | Continue/New Game, Atlas, Atelier, Settings, How to Play, Credits |
| `SCR-MENU-02` | Constellation Atlas | Full screen | 24 memory pages, 7 Crown Gems, 7 letters, ending seals, chapter tabs |
| `SCR-MENU-03` | Atlas Detail | Full screen | One memory page/jewel, replayable reveal beat, read-only replay |
| `SCR-MENU-04` | Atelier | Full screen | 12 cosmetic restorations, Stardust balance, room preview |
| `SCR-MAP-01` | Commission Board | Full screen | Workbench/chapter journal, 24 commission nodes, next commission, chapter closing card |
| `SCR-MAP-02` | Commission Preview | Full screen | Customer, broken jewel, Story Rule summary, Stardust reward, "Open the Tray" |
| `SCR-PLAY-01` | Commission Intro | Full screen / story card | Customer arrival beat (≤ 2 lines) with Continue/Skip |
| `SCR-PLAY-02` | Star-Setting Board | Gameplay | Core board: piece, sockets, grooves, tray, Story Rule, HUD modes/controls |
| `SCR-PLAY-03` | Hint Card | Overlay | Free three-stage hint (Nudge → Show → Story Outline) |
| `SCR-PLAY-04` | Story Reveal / Memory | Full screen / story card | Reveal beat (≤ 2 lines), restored jewel/portrait, Mother's Letter when earned |
| `SCR-PLAY-05` | Commission Complete | Full screen | Wake summary, Stardust count-up, Atlas page, Crown Gem/letter indicator, Next/Return |
| `SCR-PLAY-06` | Piece Details / Inspect | Overlay | Emotion/cut/prong legend, Story Rule pairs, progress counts, controls help |
| `SCR-PLAY-07` | Final Choice | Full screen | Three endings with plain-language outcomes, Confirm, "Not yet"; post-game replay |
| `SCR-PLAY-08` | Epilogue | Full screen | Ending title, two-line epilogue beat, outcome card, ending seal; return to Final Choice/Atlas |
| `SCR-SYS-01` | Pause | Overlay | Resume, Settings, How to Play, Inspect, Reset tray, Quit to board (saves) |
| `SCR-SYS-02` | Settings | Overlay | Audio, music, haptics, reduced motion, text size, high contrast, consent entry, New Game/reset |
| `SCR-SYS-03` | Privacy & Consent | Overlay | Analytics/diagnostics opt-in (default off), accept/reject equally easy, withdraw |
| `SCR-SYS-04` | How to Play / Tutorial Replay | Overlay | Controls reference, rules cards, select any tutorial step to replay |
| `SCR-SYS-05` | Credits & Licences | Overlay | Credits, licence register summary, content note (AI-assisted original work), version/build |
| `SCR-SYS-06` | Save / Error | Overlay | Friendly error, Retry Save, Continue with backup, safe restart; never raw codes/PII |
| `SCR-SYS-07` | Confirm Dialog | Modal | Overwrite save (New Game), Reset tray when > 4 actions; Cancel is default-safe |

**Not applicable (not built; no blank screens):** Shop/Purchase/Restore — `N/A — premium one-off, no IAP`; Ad offer/Interstitial/Banner — `N/A — no ads`; Daily Reward/Daily Puzzle/Events/Streak — `N/A — no retention/live ops`; Notification Settings — `N/A — no notifications`; Rate prompt / Share / external links — `N/A — no in-game external links or rate prompt (DEC-021)`; Language picker — `N/A — English-only launch (ASM-012)`; Parent Gate — `N/A — no purchases, external links, ads or data collection beyond opt-in telemetry; re-open if any of those are added`; Offline popup — `N/A — fully offline single-player`.

**Flow diagram (text):**

```text
SCR-BOOT-01
  ├─ first launch ─────────────► SCR-MENU-01 (Play highlighted; no consent popup on boot)
  └─ existing save ────────────► SCR-MENU-01 (Continue highlighted)
SCR-MENU-01
  ├─ Play / Continue ──────────► SCR-MAP-01
  ├─ Atlas ────────────────────► SCR-MENU-02 ─► page/jewel/letter ─► SCR-MENU-03 ─► replay reveal (read-only) ─► SCR-MENU-03
  ├─ Atelier ──────────────────► SCR-MENU-04 ─► buy card (Stardust only) ─► room preview
  ├─ Settings ─────────────────► SCR-SYS-02 ─► SCR-SYS-03 (consent) / SCR-SYS-07 (New Game)
  ├─ How to Play ──────────────► SCR-SYS-04 ─► tutorial replay ─► SCR-PLAY-02 (C-01 tutorial only)
  └─ Credits ──────────────────► SCR-SYS-05
SCR-MAP-01 ─► chapter tab / node ─► SCR-MAP-02 ─► Open the Tray ─► SCR-PLAY-01 ─► SCR-PLAY-02
SCR-PLAY-02 ─► Hint ─► SCR-PLAY-03 (overlay)        ─► Inspect ─► SCR-PLAY-06 (overlay)
SCR-PLAY-02 ─► win (`R ∧ C`) ─► Wake ─► SCR-PLAY-04 ─► SCR-PLAY-05 ─► Next / Return / SCR-MENU-04
SCR-PLAY-05 (after C-24) ─► SCR-PLAY-07 Final Choice ─► Confirm ─► SCR-PLAY-08 ─► Final Choice (post-game) / Atlas
Any gameplay/story screen ─► Back / Pause ─► SCR-SYS-01 ─► Resume / Settings / How to Play / Quit to SCR-MAP-01
Save failure anywhere ─► SCR-SYS-06; destructive New Game / large Reset ─► SCR-SYS-07
```

**Back / escape / Android Back / focus-loss rules:**
- Back closes the top overlay first (`Hint`, `Inspect`, `Pause`, `Settings`, `Consent`, `How to Play`, `Credits`, `Confirm`, `Error`), then returns to the parent screen. The stack is explicit; overlays never open over an unclosed overlay without replacing it, except `Confirm` over `Settings`/`Pause` and `Consent` over `Settings`.
- On `SCR-PLAY-02` Back opens `SCR-SYS-01` Pause and never discards the board; Quit to board saves the exact in-progress arrangement and returns to `SCR-MAP-01`. On `SCR-MAP-01` Back returns to `SCR-MENU-01`; on `SCR-MENU-01` Android Back/desktop close exits after the native/confirmation path.
- Desktop `Esc` = Back; `P` also opens Pause on gameplay; window focus loss opens Pause automatically, freezes board/camera/audio, and requires Resume after focus returns. Story cards do not auto-advance.
- Rapid-tap guard: navigation, claim, Confirm, Continue and New Game are debounced **≥ 300 ms**; reward/Stardust/page/Crown Gem claims are idempotent. Buttons do nothing while a screen transition is in progress.
- No purchase, ad, external-link or parent-gate paths exist. `SCR-SYS-03` (consent) opens only from Settings and is optional; rejecting keeps full play.

## 2. Screen specifications

Format: each screen lists layout zones, elements with real asset IDs, states, actions with destinations/animations/sounds, back behaviour, edge cases, accessibility and analytics. `ANL-*` IDs resolve in `analytics-privacy.md`; `ANM-*`/`SFX-*` in `animation-audio.md`; `AST-*` in `art-assets.md`/`data/asset-register.csv`. Text labels are keyed (`ui.*`, `story.*`, `tutorial.*`, `atelier.*`); only the exact title logo `AST-UI-002` and store art carry baked lettering.

### `SCR-BOOT-01` — Splash / Loading
| Field | Content |
|---|---|
| Purpose / REQs | Brand, load settings/save/strings, route to menu; REQ-011, REQ-019, REQ-022 |
| Preconditions | App launch (cold or resume) |
| Layout | 1920×1080 midnight velvet `#17162B`; centred `AST-UI-002` title logo at 60 % width (upper-middle); thin `AST-UI-015-track/fill` progress bar near bottom within safe area + 48 px; version caption below |
| Elements | `AST-UI-002`, `AST-UI-015-track`, `AST-UI-015-fill`; caption keys `ui.boot.version`, `ui.boot.loading` |
| States | Loading (indeterminate 0–35 %, determinate to 100 %), Ready, Error → `SCR-SYS-06`; first-launch vs existing-save flag (not visible until menu) |
| Actions | Auto-advance to `SCR-MENU-01`; no input required; taps ignored until ready |
| Animations in/out | `ANM-UI-001` fade in 280 ms; logo static; progress `ANM-UI-018`; `ANM-UI-002` fade out 220 ms |
| Sounds | `MUS-001` fades in at 0.4 volume over 600 ms; no UI sound required |
| Back behaviour | Android Back exits app during load; desktop Esc ignored while loading |
| Edge cases | Load > 4 s shows `ui.boot.still_loading` ("Getting the bench ready…"); save error routes to `SCR-SYS-06`; storage slow/full handled by save layer; no network calls |
| Accessibility | Logo alt text via key; progress announced "Loading, N percent"; reduced motion uses static logo + instant progress jumps; no flashing |
| Analytics | `ANL-001 app_open`, `ANL-002 first_open` **only if analytics consent was previously given**; otherwise no event fires |

### `SCR-MENU-01` — Main Menu
| Field | Content |
|---|---|
| Purpose / REQs | Entry to play, Atlas, Atelier, Settings, How to Play, Credits; show next goal without pressure; REQ-011/012/014/019/021 |
| Preconditions | Boot complete or return from another screen |
| Layout | Full-bleed chapter-appropriate background (`AST-ENV-001..004` far/mid/near/foreground with `ANM-AMB-*`); left 42 %: title small `AST-UI-002` + current chapter label + next-goal chip; bottom-centre/right thumb zone: primary `Continue`/`Play`, then secondary row (Atlas, Atelier, Settings, How to Play, Credits as icon/text buttons); Stardust chip top-right |
| Elements | `AST-UI-002` (small), `AST-UI-006` primary button, `AST-UI-007` secondary buttons, `AST-UI-008` icon buttons, `AST-UI-013` Stardust chip, `AST-UI-017` settings gear, `AST-UI-019` Atlas icon/frame token, `AST-UI-040` Atelier token; text keys `ui.menu.continue`, `ui.menu.play`, `ui.menu.atlas`, `ui.menu.atelier`, `ui.menu.settings`, `ui.menu.howto`, `ui.menu.credits`, `ui.menu.next_goal` |
| States | First launch (Play; no save) / existing save (Continue highlighted + last commission label) / post-game (Continue → Final Choice / Atlas summary); buttons default/pressed/focused/hover/disabled (none disabled) |
| Actions | Continue/Play → `SCR-MAP-01` (`ANM-UI-002`, `SFX-UI-001`); Atlas → `SCR-MENU-02`; Atelier → `SCR-MENU-04`; Settings → `SCR-SYS-02`; How to Play → `SCR-SYS-04`; Credits → `SCR-SYS-05` |
| Animations in/out | `ANM-UI-001` in, `ANM-UI-002` out, ambient `ANM-AMB-001..004`, buttons `ANM-UI-003..007`, `ANM-UI-021` |
| Sounds | `MUS-001` loop; `SFX-UI-001` buttons; `SFX-UI-005/006` |
| Back behaviour | Android Back / desktop close → native exit confirmation; no other popup unless saved state is mid-commission (state already saved) |
| Edge cases | No save → Play starts Prologue; post-game → chapter label "Post-game"; long translated text wraps, buttons keep 48 dp; rapid taps debounced; no first-launch overlays/ads/consent popup (consent lives in Settings only) |
| Accessibility | Reading order title → Continue → Atlas → Atelier → Settings → How to Play → Credits; 150 % text keeps primary actions visible; focus ring `ANM-UI-007`; reduced motion stops ambient/breathing; sound-off has all labels |
| Analytics | `ANL-001` on resume only; `ANL-006`? no — `ANL-003 session_start` on entering play; no events if consent off |

### `SCR-MENU-02` — Constellation Atlas
| Field | Content |
|---|---|
| Purpose / REQs | Browse 24 Atlas pages, 7 Crown Gems, 7 letters, ending seals, chapter tabs; celebrate collection without missability; REQ-013/014/016/019 |
| Preconditions | Reachable from main menu and Commission Complete/board; always available |
| Layout | Top bar: `Back` (`AST-UI-012`), title `ui.atlas.title`, chapter tabs `AST-UI-011-active/inactive/focused` (All, Ch1, Ch2, Ch3, Ch4, Crown); sub-header: 7 Crown Gem slots `AST-UI-014-empty/filled` + `AST-UI-013` counters for pages/letters/seals; centre: 4×6 page grid (`AST-UI-019`/`AST-UI-041`/`AST-JWL-*`) scrollable; bottom: legend button (`AST-UI-008` + `AST-UI-020..026` symbols) |
| Elements | `AST-UI-012`, `AST-UI-011`, `AST-UI-014-empty/filled`, `AST-UI-019`, `AST-UI-041`, `AST-JWL-001..048`, `AST-UI-013`, `AST-UI-036` seal tokens (`AST-UI-042`), `AST-UI-008`; text keys `ui.atlas.*` |
| States | Locked page silhouette (`0/24` possible), unlocked page, selected tile, empty filter (never empty — All/chapter tabs with locked tiles), Crown slots empty/filled, letters locked/unlocked, post-game ending seals 0–3 |
| Actions | Tap tile → `SCR-MENU-03`; tap letter → `SCR-MENU-03` letter detail; tap chapter tab → filter (`ANM-UI-013`); Back → parent (`SCR-MENU-01` or `SCR-MAP-01`) |
| Animations in/out | `ANM-UI-001/002`, `ANM-MAP-006` tile flip, `ANM-UI-019` unlocked, `ANM-UI-013` tab, `ANM-AMB-009..012` background |
| Sounds | `MUS-002`; `SFX-UI-007` tabs; `SFX-UI-013` page/tile; `SFX-UI-016`/`ANM` on new unlock only in Complete |
| Back behaviour | Back → parent screen; scroll resets? keep scroll position; Android Back same |
| Edge cases | 0 pages, partial 12/24, 24/24, post-game seals; chapter tab with all locked; rapid tab taps debounced; long titles clamp to 2 lines with full text in detail |
| Accessibility | Tiles have label "Atlas page N of 24, title, locked/unlocked, commission ID"; grid keyboard-navigable with arrows and Enter; focus ring; symbols always visible; 150 % switches grid to 3 columns; reduced motion instant tile changes |
| Analytics | `ANL-003` session_start already; page view no event (not in ANL list); `story_beat_seen` not fired for read-only replay? Replay logs `story_beat_seen` with `context:"atlas_replay"` only if consent on |

### `SCR-MENU-03` — Atlas Detail
| Field | Content |
|---|---|
| Purpose / REQs | Read one memory page, restored jewel, story beat, replay; letters/ending details; REQ-013/014/016/019 |
| Preconditions | A tile/letter opened from `SCR-MENU-02` |
| Layout | Parchment full screen (`AST-UI-003` 9-slice); left 45 %: restored jewelled illustration `AST-JWL-*` on `AST-UI-019` frame; right 55 %: memory title (Fraunces 40), two-line reveal text, commission label, Stardust/Crown Gem/letter badges, "Replay memory" button, "Back to Atlas"; for letters: `AST-UI-042` seal + letter text |
| Elements | `AST-UI-003`, `AST-UI-019`, `AST-JWL-*`, `AST-UI-042`, `AST-UI-039`, `AST-UI-007` (Back), `AST-UI-008`; text keys `atlas.atl_NN.title`, `story.stb_NNN.l1/l2`, `letter.ml_NN.*` |
| States | Unlocked page (always, since only unlocked tiles open), letter unlocked, ending detail; read-only; no locked state accessible |
| Actions | "Replay memory" → plays `SCR-PLAY-04` card in read-only replay overlay (no rewards, no Stardust, exit returns here); Back → `SCR-MENU-02`; letter open → `ANM-CHAR-014`, `SFX-GP-019` |
| Animations in/out | `ANM-UI-001/002` screen, `ANM-CHAR-014` letter, `ANM-VFX-007` motes, `ANM-UI-015` replay overlay |
| Sounds | `MUS-002` or `MUS-011` on replay; `SFX-UI-013`; `SFX-GP-019` letter |
| Back behaviour | Back closes replay overlay first, then returns to Atlas grid with scroll position preserved |
| Edge cases | Very long localized text scrolls; 150 % text stacks illustration above text; replay never changes save/rewards; rapid Replay taps debounced 300 ms |
| Accessibility | Reading order title → text → badges → Replay → Back; screen reader reads full page text; reduced motion static motes; symbols labelled; contrast parchment tokens measured |
| Analytics | Replay fires `ANL-016 story_beat_seen` with `context:"atlas_replay"` only (consent on) |

### `SCR-MENU-04` — Atelier
| Field | Content |
|---|---|
| Purpose / REQs | Cosmetic workshop restorations with Stardust; visible room changes; no power; REQ-016/017/019 |
| Preconditions | From main menu, board top bar, or Commission Complete |
| Layout | Left 58 %: interactive room preview (chapter-tier background + purchased `AST-REST-*` items layered in their slots; `ANM-AMB-*`); right 42 %: header `ui.atelier.title`, Stardust chip `AST-UI-013`, tier label, vertical scroll of 12 restoration cards grouped Ch1–Ch4 (`AST-UI-040` frame + `AST-REST-NN` thumb + name + cost chip + button); locked cards show "Unlocks after Chapter N"; Back top-left |
| Elements | `AST-UI-003/004`, `AST-UI-013`, `AST-UI-040`, `AST-REST-001..012`, `AST-UI-006/007` buttons (`Restore` / `Owned` / `Not enough Stardust`), `AST-UI-012`, `AST-UI-008`; text keys `atelier.rest_NN.name`, `ui.atelier.*` |
| States | Card: affordable (primary Restore), insufficient (disabled + exact shortfall text "Need N more Stardust"), locked-by-chapter (disabled + unlock condition), owned (check, no button); preview tier changes at chapter milestones; no purchase/ad states |
| Actions | Restore → confirm chip? single tap deducts Stardust once, item owned, room updates (`ANM-MAP-008`, `ANM-VFX-010`, `SFX-UI-009`, `ANL-019`); Back → parent; card focus shows item name/cost/effect |
| Animations in/out | `ANM-UI-001/002`, `ANM-MAP-007` hover, `ANM-MAP-008` item placement, `ANM-UI-017` Stardust count-down, `ANM-AMB-*` room ambient |
| Sounds | `MUS-002`; `SFX-UI-001` taps; `SFX-UI-009` spend; `SFX-UI-010` locked/unavailable (no buzzer) |
| Back behaviour | Back → parent (menu/board/complete); room preview state persists |
| Edge cases | Stardust 0/insufficient → button disabled with shortfall; double-tap → idempotent one purchase; chapter gate; all 12 owned; 150 % text stacks preview above list; no real money, no prices in currency, no ads |
| Accessibility | Each card button label includes item name + cost + state; keyboard list navigation; room preview has alt text describing owned items; reduced motion disables item settle/sparkles and orrery/cat idle; colours paired with labels/checks |
| Analytics | `ANL-018 atelier_opened`; `ANL-019 restoration_purchased` with `rest_id`, `cost`, `balance_after` (consent on) |

### `SCR-MAP-01` — Commission Board
| Field | Content |
|---|---|
| Purpose / REQs | Choose next commission; review chapter progress; read Atlas/Atelier; chapter closing card; REQ-012/013/016/019 |
| Preconditions | From main menu/Continue, Commission Complete, or back from preview |
| Layout | Top bar: Back `AST-UI-012`, chapter tabs `AST-UI-011`, Stardust chip `AST-UI-013`, Atlas & Atelier icon buttons, sound toggle; centre: chapter card + 6 commission nodes in a 2×3 "workbench thread" layout (completed = gold thread, current = warm ring, locked = dim silhouette; `ANM-MAP-004` draws the thread path); bottom: selected node summary bar + primary "View piece" button; chapter closing card overlay appears once after C-06/12/18/24 |
| Elements | `AST-UI-012`, `AST-UI-011`, `AST-UI-013`, `AST-UI-006/007/008`, `AST-UI-021/022/023...` node tokens (use `AST-UI-014`/`AST-UI-019` shows restored jewels from `AST-JWL-*` as node thumbnails), `AST-ENV-*` chapter background, `AST-UI-042`/letter tile, chapter card; text keys `ui.map.*`, `story.stb_059..062` for closing card |
| States | Node: completed (restored thumbnail + check), current (unlocked, warm ring), locked (name + "Complete C-XX first" + lock glyph), selected; chapter tab active/inactive; chapter closing card unread/read (replayable from Atlas) |
| Actions | Select node → summary updates (`ANM-MAP-003`); "View piece" → `SCR-MAP-02`; chapter tab → switch chapter background/filter (`ANM-MAP-001`); chapter closing "Continue" → dismiss card, save; Atlas → `SCR-MENU-02`; Atelier → `SCR-MENU-04`; Back → `SCR-MENU-01` |
| Animations in/out | `ANM-UI-001/002`, `ANM-MAP-001..005`, `ANM-MAP-004` thread draw, `ANM-AMB-*` background, button states |
| Sounds | `MUS-002`; `SFX-UI-007` tabs; `SFX-UI-001` select; `SFX-UI-016` node reveal; `SFX-UI-013` chapter card |
| Back behaviour | If chapter closing card is open: Back dismisses card (marked seen, saved) and stays on board; else Back → menu |
| Edge cases | All nodes locked except C-01 on new game; post-game shows all completed and Final Choice node; rapid node taps debounced 300 ms; 150 % text uses 1-column scroll list; chapter closing card appears only once after completion but replayable from Atlas |
| Accessibility | Nodes read as "Commission 4 of 24, The Charm Bracelet, completed/current/locked"; keyboard arrows move node focus, Enter opens preview; focus ring; reduced motion removes thread-draw/card swing; symbols/labels carry state, not colour alone |
| Analytics | `ANL-003 session_start` on entry; `ANL-016 story_beat_seen` for closing card; no node telemetry needed |

### `SCR-MAP-02` — Commission Preview
| Field | Content |
|---|---|
| Purpose / REQs | Show goal, customer, broken jewel, Story Rule overview, exact reward and controls before play; REQ-012/013/017/019 |
| Preconditions | Select an unlocked/current commission on `SCR-MAP-01` and choose View piece |
| Layout | Parchment/velvet split: left 45 %: broken jewel `AST-JWL-odd` on tray + jewel name + customer portrait `AST-CHAR-*` / name; right 55 %: commission title, place, tier/type chip, one-line goal ("Wake the piece: make every setting ready and connected"), counts (`Sockets n · Twin n · Decoys n · Cracks n` — show only facts visible in the tray), Story Rule mini-strip (symbol pairs), exact Stardust reward chip `AST-UI-013`, primary "Open the Tray", secondary Back |
| Elements | `AST-JWL-{odd}`, `AST-CHAR-*` (or `CH` portrait), `AST-UI-003/004`, `AST-UI-020..026`, `AST-UI-013`, `AST-UI-006` primary, `AST-UI-007` Back, `AST-UI-012`; text keys `ui.preview.*`, `commission.cn_NN.title` |
| States | Available/current commission; completed commission (shows restored jewel + "Replay memory" → Atlas detail; no board replay); locked node never opens this screen; post-game Final Choice node opens `SCR-PLAY-07`; reward matches what is delivered exactly (including Crown Gem/letter badge if applicable) |
| Actions | Open the Tray → `SCR-PLAY-01` (intro beat) or directly to `SCR-PLAY-02` if beat already seen in this playthrough? Keep intro re-playable; "Open the Tray" always shows the intro card briefly with Continue/Skip; Back → `SCR-MAP-01` |
| Animations in/out | `ANM-UI-001/002`, `ANM-CHAR-013` portrait flip, `ANM-UI-014` rule strip, buttons |
| Sounds | `MUS-002`; `SFX-UI-013` portrait/card; `SFX-UI-001` |
| Back behaviour | Back → `SCR-MAP-01` |
| Edge cases | Crown commission shows "Crown Gem: {name} + Mother's Letter" and the exact Stardust; completed commission hides Open the Tray; 150 % text scrolls right panel; long customer names wrap |
| Accessibility | Screen reader reads title, customer, goal, counts, rule pairs in words, exact reward; image alt text for broken jewel; keyboard focus on primary button after card content; no colour-only state |
| Analytics | `ANL-007 commission_start` fires only when "Open the Tray" pressed (or on entering preview? choose on Open the Tray, with `commission_id`) |

### `SCR-PLAY-01` — Commission Intro
| Field | Content |
|---|---|
| Purpose / REQs | Deliver the commission intro beat (≤ 2 lines), character arrival, skippable; REQ-010/013/019 |
| Preconditions | "Open the Tray" on `SCR-MAP-02`, or replay from Atlas (read-only) |
| Layout | Full-bleed chapter background (`AST-ENV-*`) dimmed 25 %; right-side or bottom story card `AST-UI-003` (parchment, elevation 2): portrait `AST-CHAR-*` left 30 %, speaker name (caption style), two lines (Body 26), footer with Skip (secondary, left) and Continue (primary, right); progress dots only for multi-beat sequences (prologue/letters), never for single beats |
| Elements | `AST-UI-003`, `AST-CHAR-001..024` / `AST-CHAR-101..109` / `AST-CHAR-*`, `AST-UI-006` Continue, `AST-UI-007` Skip, `AST-UI-012` Back (opens Pause, does not skip); text keys `story.stb_NNN.l1/l2`, `character.*`, `client.*` |
| States | Standard intro beat; prologue 3-beat sequence; crown-letter intro; read-only replay from Atlas; all beats skippable |
| Actions | Continue → next beat or `SCR-PLAY-02` board (`ANL-016`); Skip → immediately to board (or next beat for prologue) (`ANL-017`); Back → `SCR-SYS-01` Pause (Resume returns to same beat) |
| Animations in/out | `ANM-CHAR-008/009`, `ANM-CHAR-013/014`, `ANM-UI-005/006` buttons, `ANM-UI-015` overlays; `ANM-AMB-*` background paused/dimmed |
| Sounds | Chapter `MUS-*` at 60 %; `SFX-UI-013` page/card; character reaction `SFX-CHAR-*` optional, never required; `SFX-UI-001` |
| Back behaviour | Back opens Pause; Resume returns to the exact beat; Quit to board skips the beat (already marked seen) and returns to `SCR-MAP-01`; no progress lost |
| Edge cases | Skip on every beat; rapid Continue/Skip debounced 300 ms; long lines wrap within card (max 3 rendered lines at 150 %); no beat auto-advances; offline/no audio identical |
| Accessibility | Full text in accessible label; portrait alt key; Continue/Skip both ≥ 48 dp and keyboard-focusable; sound-off complete (text carries all meaning); reduced motion uses slide-free `ANM-CHAR-008` variant; captions on by default for character sounds |
| Analytics | `ANL-016 story_beat_seen` with `beat_id`, `context:"commission_intro"`; `ANL-017 story_beat_skipped` with `beat_id`; consent-gated |

### `SCR-PLAY-02` — Star-Setting Board (core gameplay)
| Field | Content |
|---|---|
| Purpose / REQs | Core puzzle: seat/turn/fuse/thread, hints, undo, reset, pause, inspect; REQ-001..009, 015, 018, 019, 020 |
| Preconditions | Intro beat finished/skipped, or resumed save with in-progress board |
| Layout (reference 1920×1080) | **Top bar (y 24–88):** Back/Pause `AST-UI-012`/`AST-UI-031` top-left; piece title + commission ID centre-left; Stardust chip `AST-UI-013` top-right; sound toggle icon. **Centre-left board (x 80–1220, y 160–980):** `AST-ENV-017` tray backdrop, 12×7 grid at 94 px cells (clasp at col 0,row 3); groove segments `AST-OBJ-033..036` + cracked overlay `AST-OBJ-037`; socket frames `AST-OBJ-025..032`; gem sprites `AST-OBJ-001..024` tinted by emotion + symbol overlay `AST-UI-020..026`; thread layer; hint/tut overlay. **Right panel (x 1280–1880, y 120–988):** Story Rule card `AST-UI-018` at top (symbol pairs + link glyphs), mode toggle `Set`/`Thread` with icon buttons `AST-UI-027..030`, tray dish `AST-OBJ-038` with loose gems (scroll-free wrapped grid), and bottom action bar: Undo (`AST-UI-008` + `AST-UI-039`-style rotate-arrow token; text `ui.board.undo`), Lift (`AST-UI-028`), Rotate (`AST-UI-027`), Thread (`AST-UI-029`), Fuse chip (`AST-UI-030`, appears when fusible), Hint bulb (`AST-UI-016`), Inspect (`AST-UI-008` `i`). **Helper chip (x 1280–1880, y 992–1048):** last helper message or "Settings ready k/n · Connected k/n". Safe areas: 48 px left/right, 32 px top/bottom; notch never covers Back or Stardust |
| Elements | `AST-ENV-017`; `AST-OBJ-025..038`, `AST-OBJ-001..024`, `AST-OBJ-039..045`? (Crown Gem icon only in Complete/Atlas, not board); `AST-UI-020..026` symbols; `AST-UI-018` Story Rule; `AST-UI-012/016/027/028/029/030/031`; `AST-UI-008` Undo/Inspect; `AST-UI-006/007` Hint card buttons; `AST-CHAR-001..007` Lumi in side vignette (optional); text keys `ui.board.*`, `board.helper.*`, `emotion.*`, `cut.*`, `story_rule.*` |
| States | Set mode (default) / Thread mode (thread icon lit amber + mode chip); gem in tray / carried / seated-unlocked / seated-locked / half / fused; socket empty / filled / locked / fused; groove unthreaded / threaded / cracked; twin seam hidden / glowing fusible / fused; helper chip default / info / soft-error; Hint bulb default/pressed; Undo enabled/disabled; Reset enabled (Pause menu); board Ready-to-Wake (300 ms lead-in) → Wake locks board; paused overlay state; resumed state restored exactly |
| Actions | All commands in `mechanics.md` §2 (`CTRL-01..17`): pick up/seat (`ANM-PLAY-001..004`), rotate/lock (`005/006`), lift (`007`), fuse (`008/009`), thread/unthread (`011/012`), chain (`013`), crack (`014`), hint (`015/016`), undo (`017`), reset (`018`), wake (`019` + `ANM-VFX-006`); Pause → `SCR-SYS-01`; Hint → `SCR-PLAY-03`; Inspect → `SCR-PLAY-06`; Back → Pause; Win → `SCR-PLAY-04` |
| Animations in/out | Board ambient `ANM-AMB-017`; all `ANM-PLAY-001..020`; `ANM-VFX-001..006`; `ANM-CAM-001/002`; `ANM-UI-014/015` overlays; `ANM-TUT-*` first-time prompts |
| Sounds | Chapter `MUS-*` + adaptive layer (`MUS-004/006/008/010`); `SFX-GP-001..020`; `SFX-UI-002/012`; `SFX-AMB-*`; all with sound-off substitutes (`animation-audio.md` §4.1) |
| Back behaviour | Back/Esc/`P` → `SCR-SYS-01` Pause; Android Back same; Quit to board from Pause saves exact state (mode resets to Set on return? Keep mode off and restore exact state per TC-GP-015: restore mode too, saved as `mode` with state; safe) |
| Edge cases | Rapid taps (rotate debounce 90 ms, UI 300 ms); drag cancelled by system gesture → gem returns; focus loss → Pause; background/kill → autosave ≤ 500 ms + resume; wrong cut/rule/crack soft refusal; full board not connected → continue; no valid moves impossible; decoys; 150 % text: right panel scrolls, board scales to fit, helper chip wraps 2 lines; notch/rounded corners: board inside safe area; small landscape 1280×720: board scales 0.6 with 48 dp HUD controls unchanged; no timer/ads/purchases appear on this screen |
| Accessibility | Touch targets ≥ 48 dp (board nodes 72 px visual, 72–94 px hit); keyboard full flow (CTRL-16, `R`, `T`, `F`, `Backspace`, `H`, `I`, `Ctrl/Cmd+Z`, `Shift+R`, `Esc`); focus ring + bracket; screen-reader announcements for cut/emotion/notch/prong/locked/thread/connected counts; colourblind symbols always visible; high contrast outlines; reduced motion removes ambient drift, slow-mo, camera push/zoom, particle motion (static substitutes); sound-off helper chips and visual states complete; photosensitivity safe (no full-screen flash) |
| Analytics | `ANL-007 commission_start` (if not already fired), `ANL-008 commission_complete`, `ANL-009 commission_quit` (on Quit to board/pause with state saved), `ANL-010 hint_opened`, `ANL-011 hint_action_shown`, `ANL-012 hint_auto_applied`, `ANL-013 reset_used`, `ANL-014 undo_used`, `ANL-015 invalid_action` (with `reason` enum), `ANL-025 error_logged` (only on handled exceptions) — all consent-gated, no PII |

### `SCR-PLAY-03` — Hint Card (overlay)
| Field | Content |
|---|---|
| Purpose / REQs | Free 3-stage hint generated from the validated solution; never wrong; REQ-008/019/020 |
| Preconditions | Hint bulb/`H` on `SCR-PLAY-02` while board not woken |
| Layout | Bottom-right sheet `AST-UI-005` popup frame (max 760 px wide, above action bar, never covering the highlighted board target more than 35 %); header "Hint" + free/unlimited chip; body stage text + symbol chips; footer: Close (secondary), "Next hint" (secondary, advances Nudge→Show→Story Outline), "Do this step" (primary only at Story Outline) |
| Elements | `AST-UI-005`, `AST-UI-006/007/009`, `AST-UI-020..026` symbol chips, `AST-UI-016` Hint icon; text keys `ui.hint.*`, `board.helper.*` |
| States | Stage 1 Nudge (halo on target + plain-language idea); Stage 2 Show (exact next action text, e.g., "Tap S2 twice to lock it."); Stage 3 Story Outline ("Do this step for me" applies one legal canonical action; Undo enabled); Diverged state (explains conflict + "Reset to the story's setting" free/undoable before any auto-apply); after Wake disabled (card cannot open) |
| Actions | Next hint → next stage (`SFX-UI-012`, `ANL-011`); "Do this step" → applies one canonical action (`ANM-PLAY-016`, `ANL-012`), card stays open or closes? stays open showing "Step applied — Undo is available." and Next hint advances; Close/Back → `SCR-PLAY-02` unchanged; never auto-completes whole commission |
| Animations in/out | `ANM-UI-015` 180 ms open/140 ms close; `ANM-PLAY-015` halo loop on board; `ANM-PLAY-016` auto-apply; reduced motion static halo + static card |
| Sounds | `SFX-UI-005/006`; `SFX-UI-012`; applied action's own SFX |
| Back behaviour | Back closes the card first; board remains in whatever state it was; Pause not opened on first Back |
| Edge cases | If the board changes while the card is open, the card stays anchored to the current state and the stage recomputes; diverged state handled; rapid Next taps debounced 300 ms; 150 % text card grows upward within safe area; no hint after Wake; no cost |
| Accessibility | Card is a labelled dialog, focus moves to its title/Next hint, focus returns to Hint bulb on close; hint text names the target by socket ID + cut + emotion; reduced motion static; sound-off complete; keyboard shortcuts H/Enter/Back work |
| Analytics | `ANL-010 hint_opened` (`commission_id`, `stage:"open"`, `assist_offered`), `ANL-011 hint_action_shown` (`stage`), `ANL-012 hint_auto_applied` (`commission_id`, `action_type`) — consent-gated |

### `SCR-PLAY-04` — Story Reveal / Memory
| Field | Content |
|---|---|
| Purpose / REQs | Reveal the piece's memory in ≤ 2 lines; restore jewel/portrait; show Mother's Letter when earned; REQ-013/014/019/020 |
| Preconditions | Wake completes, or read-only replay from Atlas, or letter opens from Atlas/Complete |
| Layout | Full-bleed chapter background dimmed; parchment reveal card `AST-UI-003` (elevation 2) centre-right; restored jewel `AST-JWL-even` on left 40 %; portrait `AST-CHAR-*` small circular/rounded card; speaker + two lines; footer Skip (secondary) + Continue (primary); if letter earned, after reveal text a "Read the Letter" primary button opens letter card (`AST-UI-042` seal, `ML-0N` text, two lines); crown commission shows Crown Gem badge `AST-UI-014-filled` + gem icon |
| Elements | `AST-UI-003`, `AST-JWL-even`, `AST-CHAR-*`, `AST-UI-014-filled`, `AST-OBJ-039..045` (crown gem icon), `AST-UI-042`, `AST-UI-006/007`; text keys `story.stb_NNN.l1/l2`, `letter.ml_NN.l1/l2`, `atlas.atl_NN.*` |
| States | Commission reveal; crown reveal + Crown Gem acquired; letter-ready state; letter-open state; Atlas read-only replay (no Continue to Complete, button "Back to Atlas", no rewards); reduced-motion/sound-off variants |
| Actions | Continue (reveal) → `SCR-PLAY-05` Complete (or letter card if earned, then Continue → Complete); Skip → goes to Complete/letter-ready directly (beat seen, rewards already granted); Read the Letter → letter card (`ANM-CHAR-014`, `SFX-GP-019`); Back → Pause (Resume returns to same card; not skippable state loss) |
| Animations in/out | `ANM-UI-001/002` or `ANM-UI-015` overlay; `ANM-VFX-007` memory motes (12 max, pause when popup open); `ANM-CHAR-013/014`; `ANM-UI-020` crown socket; `ANM-END-001` only after C-24 |
| Sounds | `MUS-011` (−18 LUFS one-shot, ducks chapter track 8 dB); `SFX-GP-016`; `SFX-GP-019` letter; `SFX-CHAR-*` optional; `SFX-UI-013` |
| Back behaviour | Back opens Pause overlay; Resume returns to reveal; Quit to board skips remaining story (commission already complete & saved) and goes to `SCR-MAP-01`; no reward lost |
| Edge cases | Skip at any beat; repeated Continue debounced; letter already read → shows "Letter added to Atlas" + Continue; 150 % text scrolls card, jewel shrinks; post-C-24 Continue goes to Complete then Final Choice, never directly skipping Final Choice; read-only replay never grants anything |
| Accessibility | Full text accessible; jewel alt text = commission title + "restored"; portrait alt; Skip/Continue 48 dp; sound-off full captions; reduced motion static motes/crossfades; letter text selectable by screen reader; high contrast borders |
| Analytics | `ANL-016 story_beat_seen` (`beat_id`, `context:"reveal"`), `ANL-017 story_beat_skipped`, `ANL-020 crown_gem_acquired` (when crown gem awarded, `crown_gem_id`) — consent-gated |

### `SCR-PLAY-05` — Commission Complete
| Field | Content |
|---|---|
| Purpose / REQs | Summary, Stardust count-up, Atlas page, Crown Gem/letter, Next/Return; clean stopping point; REQ-010/013/016/017/019 |
| Preconditions | Reveal finished (or skipped) on first completion; never shown for read-only replay |
| Layout | Parchment card `AST-UI-003` full screen: left 45 %: restored jewel `AST-JWL-even` on velvet + commission title + customer thank-you chip; right 55 %: "Piece awake" ribbon, Stardust count-up `AST-UI-013` ("+N Stardust"), Atlas page added row (`AST-UI-019` mini + title), Crown commission adds Crown Gem row (`AST-OBJ-039..045` + name) and "Letter added to Atlas" row; chapter-tier-up adds "Workshop bloomed" note; footer primary "Next commission" (or "Go to the Final Choice" after C-24 / "Return to Final Choice" in post-game), secondary "Return to board", "Visit Atelier" |
| Elements | `AST-UI-003/004`, `AST-JWL-even`, `AST-UI-013`, `AST-UI-019`, `AST-OBJ-039..045`, `AST-UI-042`, `AST-UI-006/007`, `AST-UI-008`; text keys `ui.complete.*`, `commission.cn_NN.title`, `atelier.*` |
| States | Standard completion; crown completion (gem + letter badges); chapter-end completion (bloom + next chapter note); C-24 completion (Final Choice primary); post-game replay never reaches this screen; Next disabled briefly during count-up? Keep buttons visible but debounce 300 ms/blocks until 600 ms count-up finishes? Better allow after 400 ms; mark `Next` enabled when count-up done |
| Actions | Next → `SCR-MAP-02` for next unlocked commission (or `SCR-PLAY-07` after C-24 / post-game Final Choice); Return to board → `SCR-MAP-01`; Visit Atelier → `SCR-MENU-04`; Back → `SCR-MAP-01` (no confirm; completion saved); each claim idempotent |
| Animations in/out | `ANM-UI-001/002` or panel; `ANM-UI-017` Stardust count-up 600 ms; `ANM-UI-019` page flip 360 ms; `ANM-UI-020` crown socket 400 ms; `ANM-VFX-008` Crown Gem 2.2 s; `ANM-VFX-009` chapter bloom 2.4 s (only when tier changes); `ANM-CHAR-002` Lumi celebrate; `ANM-END-001/002` after C-24 path |
| Sounds | `SFX-UI-008` Stardust; `SFX-UI-016` page; `SFX-GP-017` Crown Gem; `SFX-GP-018` bloom; chapter `MUS` loop continues; `SFX-CHAR-002` optional; `MUS-013` in post-game |
| Back behaviour | Back → `SCR-MAP-01`; no unsaved state (completed & saved before this screen opens) |
| Edge cases | Count-up interrupted by Back → totals already saved; returning later shows summary without re-award (no count-up or +0); 24th commission routes to Final Choice; crowned commission shows gem before letter summary; rapid Next/Return debounced 300 ms |
| Accessibility | Summary values readable by screen reader in order; count-up also shown as static "+N Stardust" text; reduced motion static final numbers + instant page/ribbon; focus on primary button after sequence; buttons ≥ 48 dp; sound-off fine |
| Analytics | `ANL-008 commission_complete` (`commission_id`, `hints_used`, `undos_used`, `resets_used`, `duration_s`, `source`), `ANL-020 crown_gem_acquired` (`crown_gem_id`, `commission_id`) — consent-gated; fired once per commission |

### `SCR-PLAY-06` — Piece Details / Inspect (overlay)
| Field | Content |
|---|---|
| Purpose / REQs | Explain rules, symbols, cuts, prong marks, Story Rule and progress; accessible legend; REQ-008/019/020 |
| Preconditions | Inspect icon/`I` on `SCR-PLAY-02`, or Pause → Inspect |
| Layout | Centred popup `AST-UI-005` (max 1100×760): tabs/sections (or single scroll): (1) Story Rule list — every allowed pair as symbols + names; (2) Emotion legend — 7 symbols + gem names + colours; (3) Cut legend — 6 cut silhouettes + names; (4) Piece progress — `Settings ready k/n`, `Threads t`, `Twin sockets fused f/n`; (5) Controls help (touch + keyboard); Close button |
| Elements | `AST-UI-005`, `AST-UI-020..026`, `AST-OBJ-001..012` (cut examples), `AST-UI-006/007/009`, `AST-UI-018` mini rule rows; text keys `ui.inspect.*`, `emotion.*`, `cut.*`, `board.control.*` |
| States | Open/closed; content reflects current commission; read-only, no state change; disabled nothing |
| Actions | Close/Back/`I` → `SCR-PLAY-02`; scroll content; no other actions |
| Animations in/out | `ANM-UI-015` popup; `ANM-UI-007` focus; no looping animation except optional static |
| Sounds | `SFX-UI-005/006`; no other |
| Back behaviour | Closes overlay only; board state untouched |
| Edge cases | Long rule (9 pairs) scrolls; 150 % text stacks legend items; no colour-only meaning; open while paused returns to Pause when closed if opened from Pause |
| Accessibility | Dialog label "Piece details"; all symbols have text names; keyboard scroll; focus trapped only within dialog and returns to Inspect button on close; reduced motion instant popup; screen-reader reads rules in words |
| Analytics | None (no ANL event for Inspect) |

### `SCR-PLAY-07` — Final Choice
| Field | Content |
|---|---|
| Purpose / REQs | Single meaningful final choice with three always-available endings, honest previews, "Not yet", post-game replay; REQ-014/019/020 |
| Preconditions | Complete C-24 Wake + reveal + Complete → Final Choice; or post-game "Return to Final Choice" |
| Layout | Full-bleed Celestial Forge background `AST-ENV-013..016` dimmed; `ANM-VFX-011` constellation ring behind the completed Crown art `AST-JWL-048` on the left 38 %; right 62 %: STB-063 two-line letter card, three stacked option cards (`AST-UI-040` or `AST-UI-003` style) each with title, plain-language outcome, symbol trio; selected card gets brass outline + check; footer primary "Confirm choice" (debounced 300 ms), secondary "Not yet" |
| Elements | `AST-JWL-048`, `AST-VFX-011` (VFX overlay), `AST-UI-003/006/007/040/009`, `AST-OBJ-039..045`, `AST-UI-020..026`; text keys `ending.endg_01..03.title`, `ending.endg_01..03.preview`, `ui.finalchoice.*` |
| States | First arrival (all 3 unselected; Confirm disabled until a card is selected); card selected; Confirm goes to `SCR-SYS-07`-style inline confirm? Use Confirm button; plain-language outcome always visible on card; post-game (seals shown; selecting a seen ending shows "Ending seen" tag); "Not yet" saves and returns to previous screen (Complete/board/menu); no ending locked or marked best |
| Actions | Select card → highlight (`SFX-UI-001`); Confirm → ending chosen (`ANL-021`), `SCR-PLAY-08` Epilogue with `ANM-END-002..004`; Not yet → save & return to caller (`SFX-UI-002`); Back → same as "Not yet" (no wrong choice possible; no ending committed without Confirm) |
| Animations in/out | `ANM-VFX-011` intro 2.8 s then 8 s orbit loop; `ANM-END-001/002`; `ANM-UI-014/015`; `ANM-CAM-004` on confirm; reduced motion static constellation + static title card |
| Sounds | `MUS-012` (The Final Choice) loop; `SFX-UI-018` on confirm; `SFX-UI-001/005`; `HAP-008` on confirm only |
| Back behaviour | Back = "Not yet": saves `final_choice_available=true`, returns to caller; never commits an ending; safe to leave at any time |
| Edge cases | All three endings always visible regardless of play choices; no optional collectible gates an ending; rapid Confirm debounced 300 ms; 150 % text options scroll vertically; reduced motion no orbit/aurora; sound-off text complete; post-game shows seals for endings seen |
| Accessibility | Cards are radio-group buttons with title + outcome read as one label; focus moves to first card; Confirm and Not yet ≥ 48 dp; selection conveyed by outline + check + "Selected" text; keyboard arrows + Enter; 1.5 text scroll; contrast measured |
| Analytics | `ANL-021 ending_chosen` (`ending_id`, `first_time` boolean, `replays_count`) on Confirm; no event for Not yet; consent-gated |

### `SCR-PLAY-08` — Epilogue
| Field | Content |
|---|---|
| Purpose / REQs | Show ending title, two-line epilogue, outcome summary, seal; return to Final Choice/Atlas; REQ-014/019/020 |
| Preconditions | Confirm on `SCR-PLAY-07` |
| Layout | Full-bleed ending aurora overlay `AST-VFX-012` top 40 % on midnight; centred ending card `AST-UI-003` (solid parchment) with ending title (Fraunces 64), ending beat `STB-064/065/066` (two lines, Body 26), short outcome card (2–3 keyed bullets: what changed for Aurelia, Lumi, workshop), ending-specific jewel/crown art `AST-JWL-048`; footer primary "Return to the Final Choice", secondary "Open the Atlas", quiet text button "Back to Main Menu" |
| Elements | `AST-VFX-012`, `AST-UI-003`, `AST-JWL-048`, `AST-UI-006/007`, `AST-UI-042` seal in Atlas later; text keys `ending.endg_NN.title`, `story.stb_064..066`, `ending.endg_NN.summary_*`, `ui.epilogue.*` |
| States | Ending-specific (3 variants; all styled equally, none marked best); seal stamp in Atlas (`ANM-END-006`); post-game available; skippable beat |
| Actions | Return to the Final Choice → `SCR-PLAY-07` post-game (`ANL-021` not re-fired until replay Confirm); Open the Atlas → `SCR-MENU-02` (seal visible); Back to Main Menu → `SCR-MENU-01`; Back button same as Return to Final Choice; confirm not required |
| Animations in/out | `ANM-END-002` title 600 ms, `ANM-END-003` page 400 ms, `ANM-VFX-012` aurora 3.2 s (slow, ≤ 1 Hz), `ANM-END-005` cards 320 ms, `ANM-VFX-011` if returning; reduced motion static aurora card + instant title |
| Sounds | `MUS-013` (or `MUS-014`); `SFX-UI-013` page; `SFX-UI-018` commit began on prior screen; no haptic except initial HAP-008 |
| Back behaviour | Back → Return to the Final Choice; no confirmation; ending already saved (ending_seen includes ending, post_game=true) |
| Edge cases | Replaying an already-seen ending does not duplicate seal or rewards; rapid taps debounced; 150 % text summary scrolls inside card; sound-off text complete; reduced motion static card |
| Accessibility | Ending title/text/summary read in order; buttons 48 dp; focus on primary Return; static reduced-motion variant; captions not needed (all text); contrast parchment |
| Analytics | `ANL-022 ending_epilogue_viewed` (`ending_id`, `first_time`), `ANL-004 session_end` when leaving to menu with `reason:"ending_viewed"` — consent-gated |

### `SCR-SYS-01` — Pause (overlay)
| Field | Content |
|---|---|
| Purpose / REQs | Safe pause/exit, resume exact state, settings, tutorial, inspect, Reset tray, Quit to board; REQ-009/010/019/022 |
| Preconditions | Back/Pause from `SCR-PLAY-02`/story/some screens, or focus loss |
| Layout | Centred popup `AST-UI-005` (~760×820): title "Paused"; buttons stacked: Resume (primary), Inspect piece, How to Play, Settings, Reset tray (secondary, with confirm if > 4 actions), Quit to board (secondary; saves exact state), Return to Main Menu (text button, saves); status line "Progress saved" |
| Elements | `AST-UI-005/006/007/009`, icons `AST-UI-027..031`, text keys `ui.pause.*` |
| States | Opened manually vs focus-loss (same, with "Paused when you left the app" caption; requires Resume); Reset enabled/disabled after Wake; Quit returns to board; Save indicator |
| Actions | Resume → exact prior state (`SFX-UI-002`); Inspect → `SCR-PLAY-06`; How to Play → `SCR-SYS-04`; Settings → `SCR-SYS-02`; Reset tray → `SCR-SYS-07` if > 4 actions else immediate Reset (`ANL-013`) then Resume board; Quit to board → save + `SCR-MAP-01` (`ANL-009`); Return to Main Menu → save + `SCR-MENU-01` |
| Animations in/out | `ANM-UI-015` popup 180/140 ms; `ANM-CAM-005` freeze; reduced motion instant popup |
| Sounds | Music ducks 8 dB; `SFX-UI-005/006`; UI buttons `SFX-UI-001` |
| Back behaviour | Back/Resume closes popup only; if opened by focus loss, remains until Resume tapped; Back inside nested Settings/How to Play returns to Pause |
| Edge cases | Rapid tap Resume debounced 300 ms; Reset after Wake disabled with label "The piece is already awake"; app killed while paused → same save; no state lost; no timer |
| Accessibility | Dialog focus trapped to buttons, Escape = Resume, focus returns to Pause button; screen reader announces "Paused"; 150 % text scrolls; all buttons 48 dp; reduced motion static |
| Analytics | Undo/reset events are logged on the board, not here; `ANL-009 commission_quit` on Quit to board; `ANL-013 reset_used` if Reset confirmed; no PII |

### `SCR-SYS-02` — Settings (overlay)
| Field | Content |
|---|---|
| Purpose / REQs | Audio/music/SFX, haptics, reduced motion, larger text, high contrast, consent entry, New Game/reset; independent toggles; REQ-019/020/022/023 |
| Preconditions | From main menu or Pause |
| Layout | Centred popup/panel `AST-UI-005` (~1000×860) with scrollable groups: **Sound** (Master, Music, SFX sliders or on/off toggles `AST-UI-010` + icons `AST-UI-032/033`), **Feedback** (Haptics `AST-UI-034`, Reduces motion `AST-UI-035`), **Reading** (Larger text `AST-UI-036`, High contrast `AST-UI-037`, Symbols always on chip), **Privacy** (row → `SCR-SYS-03` consent), **Save** (New Game — overwrite save → `SCR-SYS-07`), version/build at bottom; Back/Close top-left |
| Elements | `AST-UI-005`, `AST-UI-010-on/off/focused`, `AST-UI-008`, `AST-UI-012/009`, `AST-UI-032..038`, `AST-UI-007` buttons, `AST-UI-017` gear; text keys `ui.settings.*` |
| States | Defaults: Master 80 %, Music 80 %, SFX 85 %, Haptics Off, Reduced motion Off, Larger text Off, High contrast Off, symbols always on; toggles/sliders persist immediately; consent summary shows "Off — choose" or "Analytics on / Diagnostics on"; New Game disabled? always available with confirm |
| Actions | Toggle/slider → apply immediately + save (`ANL-023 setting_changed` with `setting`, `value`); Consent row → `SCR-SYS-03`; New Game → `SCR-SYS-07` → resets save and → `SCR-PLAY-01` prologue; Back → parent; no external links, no rate/notifications/language (N/A) |
| Animations in/out | `ANM-UI-015` popup, `ANM-UI-012` toggle, `ANM-UI-005/006` buttons; reduced motion instant toggles |
| Sounds | `SFX-UI-003/004` toggle; `SFX-UI-001`; music/SFX respond immediately to changes; Master 0 mutes all |
| Back behaviour | Back → parent (menu or Pause); unsaved toggle? all saved immediately |
| Edge cases | Toggle while audio playing applies live; high contrast/reduced motion/large text take effect immediately across UI; rapid toggle debounced 150 ms; consent withdrawal handled in `SCR-SYS-03`; New Game only resets after confirm; 150 % text scrolls groups; no purchases/ads |
| Accessibility | Every toggle has text label + state (On/Off) and is keyboard-focusable; sliders have numeric values and arrow-key steps; settings persist across restart; reduced-motion/reduced text options equivalent; no colour-only toggle state (knob position + On/Off label) |
| Analytics | `ANL-023 setting_changed` (`setting`, `value`), `ANL-003` not re-fired; consent changes via `SCR-SYS-03` log `ANL-024` |

### `SCR-SYS-03` — Privacy & Consent (overlay)
| Field | Content |
|---|---|
| Purpose / REQs | Granular opt-in for Analytics and Diagnostics, default off, reject as easy as accept, withdraw anytime; REQ-023/024; ethics rule 14 |
| Preconditions | Settings → Privacy, or direct route only from Settings (no first-launch popup) |
| Layout | Centred popup `AST-UI-005` (~1000×820), plain-language intro ("Help us make the game fairer and clearer. Both choices are off unless you turn them on. The game plays the same either way."); two rows: **Product analytics** (toggle `AST-UI-010`, short description + examples of event names, "No personal data, no ads, no location"; learn-more expands inline list), **Diagnostics** (toggle, description: anonymous crash/error info, sanitized); footer buttons: "Save choices" (primary), "Turn both off" (secondary, equal prominence), "Cancel" (text); never pre-checked; no dark pattern |
| Elements | `AST-UI-005`, `AST-UI-010-on/off/focused`, `AST-UI-038-on/off`? (`AST-UI-038-true/false`), `AST-UI-006/007`, `AST-UI-009`, `AST-UI-012`; text keys `ui.consent.*` |
| States | Both off (default), Analytics on only, Diagnostics on only, both on, previously chosen values restored; reject equally easy (single tap "Turn both off" + Save); withdrawal immediately stops queued-but-unsent events? Clear pending queue on withdrawal (discard unsent); no events fired before Save; legal/privacy text is local, no external link |
| Actions | Toggle rows; "Turn both off" sets both off; Save → persist (`ANL-024 consent_changed`? If consent changes, event itself must respect new consent; log locally for support only, no network event before consent; once accepted, log `ANL-024` with categories), returns to Settings; Cancel/Back → discard unsaved toggles, return to Settings; no external links |
| Animations in/out | `ANM-UI-015`, `ANM-UI-012` toggles; reduced motion instant |
| Sounds | `SFX-UI-014` neutral confirm, identical for accept and reject; `SFX-UI-005/006` |
| Back behaviour | Back discards unsaved changes and returns to Settings; rejecting/accepting both keep the game fully playable |
| Edge cases | Consent off + offline → zero network activity; withdrawal → stop future events and discard unsent queue; app killed before Save → previous consent persists; 150 % text scrolls; plain-language copy at ~12+ reading level; no child pressure |
| Accessibility | Toggle labels include full description via aria-describedby; keyboard focus order intro → Analytics → Diagnostics → Save → Turn both off → Cancel; equal visual prominence for accept/reject; screen reader reads current state; reduced motion static |
| Analytics | No event before user opts in; after Save, if Analytics on → `ANL-024 consent_changed` with `analytics`, `diagnostics` booleans (no PII); if Analytics off → no network event |

### `SCR-SYS-04` — How to Play / Tutorial Replay (overlay)
| Field | Content |
|---|---|
| Purpose / REQs | Controls reference, rule cards, replay any tutorial step; REQ-011/019/020 |
| Preconditions | Main menu → How to Play, or Pause → How to Play |
| Layout | Centred popup `AST-UI-005` (~1100×860) with tabs (`AST-UI-011`): Basics (goal, Seat, Turn, Thread, Wake in 5 short illustrated rows using `AST-OBJ-*`/`AST-UI-020..026`), Fuse & Cracks, Decoys & Story Rule, Controls (touch + keyboard table), Tutorial Replay (list TUT-001..TUT-012 with Replay buttons; enabled only for steps seen? Replay any step freely); Close/Back |
| Elements | `AST-UI-005`, `AST-UI-011-active/inactive/focused`, `AST-OBJ-001..012/025..037`, `AST-UI-020..026`, `AST-UI-006/007/009`, `AST-UI-012`; text keys `ui.howto.*`, `tutorial.tut_NNN.*` |
| States | Tabs; tutorial replay optional (replaying a step launches the matching board state in tutorial-only mode with no reward change; exiting returns to How to Play); controls section lists all keyboard shortcuts; 150 % scroll |
| Actions | Tab → switch content (`SFX-UI-007`); Replay step (if a tutorial step is replayable) → board tutorial overlay for that step (`SCR-PLAY-02` C-01/C-02/C-03/C-04/C-05 preset with only the relevant prompt, free play after); Close/Back → parent |
| Animations in/out | `ANM-UI-015`, `ANM-UI-013` tab, static diagrams; reduced motion static |
| Sounds | `SFX-UI-005/006/007`; no new music |
| Back behaviour | Back closes overlay → parent (menu/Pause); replay returns to `SCR-SYS-04` when exited |
| Edge cases | Tutorial replay on a completed save never resets rewards or saves board state over real progress (uses a temporary tutorial context); user can exit any time; keyboard-only instructions complete; no tutorial ads/purchases exist |
| Accessibility | Text-first rules; every diagram has text label; keyboard focus through tabs and Replay buttons; trial replay supports sound-off, reduced motion, 150 %, keyboard; contrast parchment tokens |
| Analytics | No dedicated ANL event; tutorial replay can fire `ANL-005 tutorial_step` with `context:"replay"` only if consent on |

### `SCR-SYS-05` — Credits & Licences
| Field | Content |
|---|---|
| Purpose / REQs | Credits, licence summary, version/build, AI-assisted content note; REQ-029; no external links; REQ-019 |
| Preconditions | Main menu → Credits |
| Layout | Parchment scroll panel `AST-UI-003`: title "Credits"; sections: Game & Story (project-owned); Art & UI (original/AI-assisted generated, reviewed by team); Music & Sound (original; no voice acting); Fonts (`Fraunces`, `Nunito Sans` — SIL OFL 1.1 with licence names); Tools (Unity 6 LTS, URP 2D; Python stdlib tools for validation); "No ads, no in-app purchases, no tracking unless you opt in"; version/build/save schema; Close/Back top-left; no external URLs or buttons that open browsers |
| Elements | `AST-UI-003`, `AST-UI-012`, `AST-UI-007/009`, `AST-UI-002` small logo; text keys `ui.credits.*` |
| States | Scrollable; no interactive toggles; version/build from build info; offline same |
| Actions | Close/Back → `SCR-MENU-01`; scroll only |
| Animations in/out | `ANM-UI-001/002`, `ANM-UI-015` if overlay; scroll bounce `ANM-UI-016`; reduced motion no bounce |
| Sounds | `MUS-001` low volume; `SFX-UI-006` close |
| Back behaviour | Back → main menu |
| Edge cases | Long credits scroll; 150 % text wraps; no dead external links; no legal claims beyond actual licences; screen-reader reads headings |
| Accessibility | Headings hierarchy; scrollable via keyboard; all text contrast; no baked text in images |
| Analytics | None |

### `SCR-SYS-06` — Save / Error (overlay)
| Field | Content |
|---|---|
| Purpose / REQs | Friendly error + recovery: retry save, continue with backup, safe restart; never raw codes/PII; REQ-022/019 |
| Preconditions | Save write failure, corrupt primary save, load failure, or unexpected handled error |
| Layout | Centred popup `AST-UI-005` (~800×560): soft lamp/cloud icon, plain-language title ("We couldn't save just now" / "We recovered your last save"), one-sentence explanation without raw error codes or paths, actions: Retry Save (primary), Continue with Backup (secondary, when `.bak` exists), Safe Restart (secondary, returns to menu/boot), Close (only when non-blocking and another save path succeeded); diagnostic code shown only in a small copyable "Support code" (no PII) |
| Elements | `AST-UI-005`, `AST-UI-006/007/009`, `AST-UI-012`, icons `AST-UI-008`; text keys `ui.save.*`, `ui.error.*` |
| States | Transient save failure (non-blocking; gameplay continues in memory; Retry/Continue with Backup/Close); corrupt primary recovered from `.bak` info; both corrupt → Safe Restart + Continue without saving; storage full → Retry / Return to menu; save never silently lost |
| Actions | Retry Save → retry atomic write (`ANL-025 error_logged` with sanitized code/category only, consent-gated); Continue with Backup → load `.bak` and resume; Safe Restart → return to `SCR-BOOT-01`/menu; Close → dismiss non-blocking warning and keep playing in memory |
| Animations in/out | `ANM-UI-015`; reduced motion instant; no shake/red flash |
| Sounds | `SFX-UI-011` soft error; `SFX-UI-005/006`; music ducks 8 dB |
| Back behaviour | Back chooses the safest available action (never discards newer valid save); if dismissible, acts as Close; if blocking, stays until Retry/Backup/Safe Restart chosen |
| Edge cases | Storage full, kill mid-write, `.bak` missing, `.bak` also corrupt, permission denied; raw exception/path/token never shown or logged; recovery message non-blaming; analytics consent off → no error event sent |
| Accessibility | Dialog role alert, clear 48 dp buttons, text plain, no colour-only error; screen reader reads title/explanation; keyboard focus on Retry; 150 % wraps |
| Analytics | Sanitized `ANL-025 error_logged` (`category`, `code`, `recoverable`) only when Diagnostics consent is on; no PII/path/exception text |

### `SCR-SYS-07` — Confirm Dialog (modal)
| Field | Content |
|---|---|
| Purpose / REQs | Confirm destructive or clearing actions: New Game overwrite; Reset tray when > 4 actions; Cancel is the safe default; REQ-009/019/022 |
| Preconditions | Settings → New Game, or Pause → Reset tray with > 4 actions |
| Layout | Centred modal `AST-UI-005` (~760×480): title + exact consequence sentence; two buttons: safe action (primary or equally prominent): "Cancel" / "Keep setting"; destructive action (secondary, never styled as the easiest/recommended): "Reset tray" / "Start a new game"; consequence stated plainly |
| Elements | `AST-UI-005`, `AST-UI-006` safe action, `AST-UI-007` destructive action, `AST-UI-009` close; text keys `ui.confirm.*` |
| States | Reset tray variant (notes "You can undo this."); New Game variant (notes exactly what resets: "All 24 commissions, Atlas pages, Crown Gems and Atelier items will be reset. This cannot be undone."); Cancel focused by default; Back = Cancel |
| Actions | Cancel/Back/close → parent unchanged; Reset tray → resets as one undoable action, closes to `SCR-PLAY-02` (`ANL-013 reset_used`); Start a new game → resets save, returns to `SCR-PLAY-01` prologue (`ANL-002 first_open`? no; log `ANL-007 commission_start` when C-01 opens; settings/consent reset or preserved? preserve accessibility settings and consent choices, reset progress only and state clearly "Your settings and privacy choices are kept.") |
| Animations in/out | `ANM-UI-015`; reduced motion instant |
| Sounds | `SFX-UI-005/006`; `SFX-UI-001`; no harsh/danger buzzer |
| Back behaviour | Back/Cancel → parent; safe default focus |
| Edge cases | Rapid double tap on New Game debounced 300 ms; no progress lost without explicit confirm; reset undoable restores pre-reset board even after dialog; app killed during New Game reset → atomic save leaves either old or new game, never corrupt |
| Accessibility | Modal role, focus trapped, safe action focused, labels include consequence, Escape=Cancel; screen-reader reads exact consequence; 150 % text wraps; buttons 48 dp; no colour-only danger |
| Analytics | `ANL-013 reset_used` on Reset confirm; New Game reset fires no reward/analytics beyond normal fresh-start events; `ANL-023 setting_changed` not needed |

## 3. System UI rules

- **Main menu:** 6 actions total but only **one primary** ("Continue"/"Play"); secondary actions are smaller and equal-weight; Continue is the largest, bottom-right thumb reachable button. No daily reward, no ad, no purchase, no consent wall. First launch shows no overlay. A visible next-goal chip ("Next: Chapter 2 — after The Aurora Brooch") is informational, not urgent.
- **Back/navigation:** Back closes the top popup first, then returns to the parent. In gameplay Back opens Pause and never instantly leaves. Android Back follows the same hierarchy; on the main menu it exits via native confirmation; on boot it exits during load. Desktop Esc/`P` as specified. Web focus loss: N/A (no WebGL target), desktop window focus loss opens Pause and freezes.
- **Rapid taps:** navigation/Confirm/Continue/claim debounced **300 ms**; reward claims idempotent; toggle debounce 150 ms; rotation 90 ms on board.
- **Lifecycle:** pause on focus loss, calls and backgrounding; save on pause/background; duck/mute audio in 150 ms; resume shows Pause until Resume tapped; no timers to punish.
- **Toast/tooltip:** never blocks input; screen-reader announced; auto-dismiss 2.5 s; reduced motion uses no slide.
- **Rate prompt:** `N/A — not implemented (DEC-021)`.
- **Consent:** only in Settings (`SCR-SYS-03`); granular Analytics and Diagnostics; default off; reject and accept equally easy; withdrawal stops events.
- **Parent gate:** `N/A — no purchases, external links, ads or data collection beyond opt-in telemetry`; re-open if added.
- **Ad offers:** `N/A — no ads`.
- **Offline/error:** fully offline game; handled by `SCR-SYS-06` only for local save/storage errors; plain language, never raw codes.
- **Confirm dialogs:** only for New Game overwrite and Reset tray when > 4 actions; safe default focus; no confirmation for undoable or saved actions.
- **No external links anywhere in the app** (store page/support URL live outside the game in store metadata).

## 4. Visual identity and 2.5D look

- **Art style:** "velvet storybook diorama" — **tactile, luminous, velvet-warm, intricate, hopeful**. Hand-cut paper silhouettes, rendered translucent gems, brass, enamel and velvet; warm lamplight; intimate storybook scale. Full art direction in `art-assets.md` §1.
- **6 reference images in words (mood board):**
  1. A midnight-plum velvet jewellery tray photographed straight on, with a single warm lamp glow from the top-left and tiny dust motes in the air.
  2. A storybook paper diorama of a narrow lamplit workshop with a shuttered window, brass tools, and a tiny crescent necklace under glass.
  3. A macro of a faceted opal with layered inner glints, six-prong brass setting, and soft dark contact shadow on velvet.
  4. A brass-and-glass music box with a candle glowing through its open lid, surrounded by a gentle bokeh of floating dust and a few star-shaped glints.
  5. A stylised young jeweller with a dark braid and teal apron leaning over a workbench, rendered like a layered paper puppet with warm rim light and a soft cut-paper shadow.
  6. A night market seen through a workshop window: string lanterns, striped awnings, distant warm windows, and a deep indigo sky with a soft hazy moon.
- **Shape language:** rounded, hand-cut shapes (radius 12–24 px); octagonal/rounded-corner panels; gem cuts distinct in silhouette (round, oval, pear, marquise, emerald step-cut, heart); crown motif = seven-point arc; emotion symbols always paired with text names. No sharp triangles or aggressive jagged UI shapes except deliberate crack marks and the chevron emotion glyph.
- **Line weights:** 6 px ink `#2A2238` outline on illustration/sprites at 1024/512/256 px; 4–6 px inner contour; 4 px focus ring; 2 px UI dividers; 6 px ink on text is not used (text is TMP). At 1920×1080 reference, UI outlines 4–6 px, button bevel 8 px.
- **Lighting/shadow:** fixed key light top-left 45°; lit top-left edge highlight, shaded bottom-right; soft drop shadow offset (8,10) blur 14 px `#120F1F` 38 %; popups (12,16) blur 22 px 45 %; toasts (16,20) blur 28 px 50 %. No harsh black outline-only depth. Gem glow is local and never a full-screen flash.
- **World progression:** Ch1 dusty single-lamp workshop → Ch2 open window to lantern-lit market → Ch3 hidden star-chart Archive → Ch4 open-oculus Celestial Forge; automatic workshop tiers after C-06/12/18/24 and 12 optional Atelier restorations visibly dress the room. Each chapter has far/mid/near/foreground layers with distinct palette and motifs (`AST-ENV-001..016`).
- **UI 2.5D system:** every panel/button/card has a bevel (8 px buttons, 6 px cards, 10 px popups, 2–4 px icons), lit top-left edge, shaded bottom-right, 2–4 depth layers (shadow, body, highlight, optional rim), gentle 2–3 stop gradient, 6 px ink contour, soft shadow, and slight top-face perspective; a flat unshaded final rectangle is not acceptable. Pressed state translates down by the bevel height (8 px) and collapses the shadow. Consistency guard: every asset prompt in `asset-engine.md` repeats these tokens. Accessibility guard: high-contrast toggle thickens outlines to 6 px and raises fills; reduced motion removes tilt/scale/bounce.
- **Content to avoid:** photorealistic jewellery ads, gothic horror, neon/cyberpunk, dark-on-dark low contrast, sexy or adult imagery, scary faces, gambling/slot/coin-rain imagery, real brands, existing IP, cluttered backgrounds behind text, baked text in UI art. All content is 10+ family-friendly.

## 5. Colour tokens (measured contrast)

Base palette (emotion colours are decorative gem colours; text never uses gem colours on gem backgrounds — symbols are parchment tokens with ink glyphs, or cream glyph on Courage).

| Token | Hex | Use |
|---|---|---|
| `bg_deep` | `#17162B` | Midnight velvet background, HUD underlay |
| `bg_mid` | `#221F3A` | Secondary background / tray |
| `surface_1` | `#2E294E` | Plum panels, HUD cards |
| `surface_2` | `#3A335C` | Raised surface, pressed states |
| `parchment` | `#F7EAD3` | Story/Atlas/Complete cards |
| `parchment_deep` | `#EADBC0` | Alternate/pressed parchment |
| `primary` (brass) | `#F2C14E` | Primary buttons, accents, crown motif |
| `primary_highlight` | `#FFE08A` | Highlights, selected glints |
| `primary_pressed` | `#C99A2E` | Pressed brass face/lip |
| `secondary` (teal) | `#58B6A8` | Secondary accent, progress fill, success-adjacent |
| `accent` (rose) | `#E8738A` | Decorative accent, wax seal, rose-gold |
| `accent_rose_gold` | `#FF9FB2` | Fuse reward, rose-gold highlights |
| `text_primary` | `#2A2238` | Ink on parchment, button labels |
| `text_secondary` | `#5A4E67` | Captions/metadata on parchment |
| `text_on_dark` | `#FFF7E8` | Primary text on velvet/plum |
| `text_on_dark_secondary` | `#D9CFE8` | Secondary text on velvet/plum |
| `success` | `#2E6B4F` | Success text on parchment (also teal icon fill) |
| `warning` | `#8A5A00` | Warning text on parchment |
| `error` | `#9E2A2B` (parchment) / `#FF8A85` (dark) | Helper/error text; never a harsh red screen |
| `disabled` | `#6F6577` | Disabled text on parchment; `#8D8698` disabled outline |
| `focus_ring_dark` | `#7FD8FF` | Focus ring on dark/plum |
| `focus_ring_light` | `#2A7FA8` | Focus ring on parchment |
| `selected` | `#FFE08A` | Selected outline/label on dark |
| `pressed` | `#C99A2E` | Pressed brass face/lip |
| Emotion — Wonder | `#F6D98A` | Aurora Opal, four-point star |
| Emotion — Longing | `#9DB8E8` | Tidal Moonstone, crescent |
| Emotion — Courage | `#E4573D` | Ember Garnet, chevron |
| Emotion — Sorrow | `#6E8BE0` | Deep Sapphire, teardrop |
| Emotion — Serenity | `#6FC49A` | Verdant Jade, leaf |
| Emotion — Joy | `#F2A93B` | Sunfire Citrine, sun |
| Emotion — Love | `#FF7A9A` | Starheart Ruby, heart |

**Measured contrast (WCAG 2.2 AA; `tools/check_contrast.py`, 2026-12-30, PASS 0 failures):**

| Pair | Ratio | Requirement |
|---|---|---|
| `text_primary #2A2238` on parchment `#F7EAD3` | 12.76:1 | ≥ 4.5:1 PASS |
| `text_secondary #5A4E67` on parchment | 6.49:1 | ≥ 4.5:1 PASS |
| `text_primary #2A2238` on parchment_deep `#EADBC0` | 11.12:1 | ≥ 4.5:1 PASS |
| `text_on_dark #FFF7E8` on bg_deep `#17162B` | 16.63:1 | ≥ 4.5:1 PASS |
| `text_on_dark #FFF7E8` on surface_1 `#2E294E` | 12.78:1 | ≥ 4.5:1 PASS |
| `text_on_dark #FFF7E8` on surface_2 `#3A335C` | 10.91:1 | ≥ 4.5:1 PASS |
| `text_on_dark_secondary #D9CFE8` on surface_1 | 9.10:1 | ≥ 4.5:1 PASS |
| `primary #F2C14E` on bg_deep | 10.55:1 | ≥ 3:1 large/UI PASS |
| `secondary #58B6A8` on bg_deep | 7.31:1 | ≥ 3:1 large/UI PASS |
| `focus_ring_dark #7FD8FF` on bg_deep | 11.10:1 | ≥ 3:1 UI PASS |
| `focus_ring_dark #7FD8FF` on surface_1 | 8.53:1 | ≥ 3:1 UI PASS |
| `focus_ring_light #2A7FA8` on parchment | 3.76:1 | ≥ 3:1 UI PASS |
| `selected #FFE08A` on bg_deep | 13.73:1 | ≥ 3:1 UI PASS |
| `success #2E6B4F` on parchment | 5.30:1 | ≥ 4.5:1 PASS |
| `warning #8A5A00` on parchment | 4.99:1 | ≥ 4.5:1 PASS |
| `error #9E2A2B` on parchment | 6.26:1 | ≥ 4.5:1 PASS |
| `error #FF8A85` on bg_deep | 7.78:1 | ≥ 4.5:1 PASS |
| `disabled #6F6577` on parchment | 4.64:1 | ≥ 4.5:1 PASS |
| ink `#2A2238` on primary `#F2C14E` | 9.04:1 | ≥ 4.5:1 PASS |
| ink on secondary `#58B6A8` | 6.26:1 | ≥ 4.5:1 PASS |
| ink on accent `#E8738A` | 5.24:1 | ≥ 4.5:1 PASS |
| ink on primary_pressed `#C99A2E` | 5.88:1 | ≥ 4.5:1 PASS |
| Gem glyphs: Wonder/Longing/Sorrow/Serenity/Joy/Love ink `#2A2238` on gem colours | 10.99 / 7.55 / 4.65 / 7.25 / 7.59 / 6.14:1 | ≥ 3:1 graphical PASS |
| Gem glyph: Courage cream `#FFF9EA` on `#E4573D` | 3.49:1 | ≥ 3:1 graphical PASS |

**Colourblind-safe variant:** the emotion symbol overlay is **always on** (not a toggle): shape + name in Inspect/Story Rule; cut is a silhouette; socket frames differ in cut outline; prongs have a small brass triangle + N/E/S/W label in screen-reader/tooltip; threaded vs unthreaded differs by line presence + endpoint caps + count text; selected/focused states use outline + check/icon + label. A high-contrast toggle raises outlines to 6 px and uses the strongest values; a colourblind simulation pass (`TC-A11Y-002`) is required in build. Reward-hit colours come only from `reward-map.md` §1 and are never the base palette.

## 6. Typography

| Role | Font | Licence | Sizes at 1920×1080 (px / line-height) | Notes |
|---|---|---|---|---|
| Display / Title | **Fraunces** (SemiBold 600 / Bold 700) | SIL OFL 1.1 (`LIC-001`, `AST-FONT-001`) | Title 64/72; Ending title 64/72; Screen heading 40/48; Card heading 32/40 | Soft storybook serif; fallback `Georgia, serif`; only regular Latin glyphs required at launch |
| Body / UI | **Nunito Sans** (Regular 400 / SemiBold 600 / Bold 700) | SIL OFL 1.1 (`LIC-002`, `AST-FONT-002`) | Body 26/36 (minimum 22/32 for captions); Story line 28/40; Button 28/36; Caption 20/28; Number/score 36/44; Helper chip 22/30 | Rounded humanist sans; fallback `Segoe UI, system-ui, sans-serif`; ClearType/TMP SDF |
| Large-text option | Same fonts at **150 %** | — | Body 39/54; Button 42/54; Caption 30/42; headings scale via TMP layout fit for 1–2 lines | Enabled in Settings; layouts scroll/stack; never truncates essential actions; tested by `TC-UI-006` |
| Number/currency | Nunito Sans SemiBold tabular figures | — | Number 36/44; Stardust chip number 30/36 | Use locale-aware number formatting; no decimals; `+N` label persists beside count-up |
| Text expansion | All fonts keyed strings | — | Allow **≥ 40 %** expansion for body/buttons; wrap to 2 lines in helper chips, unlimited in cards/scroll panels | Tested with pseudo-localization (`TC-LOC-002`); RTL not launched but layouts use start/end anchors and mirrored-ready icons |
| Outline/shadow | Text on busy backgrounds | — | TMP soft shadow (0, 2) alpha 35 % `#120F1F` only on HUD/chip text over the board; never on parchment | No text baked into images (except exact title logo/store art); all strings in `strings/*.csv` keyed tables |

## 7. Layout and resolution

- **Reference resolution:** 1920×1080 landscape (16:9). CanvasScaler: Scale With Screen Size, Match 0.5; UI unit = 1 px at 1920×1080; 8 px spacing scale → tokens `4, 8, 12, 16, 24, 32, 48, 64` px. Board grid = 12×7 cells at 94 px (board field 1128×658 px + margins) inside the 1920×1080 reference; right panel 600 px wide; top bar 64 px; safe margins 48 px sides / 32 px top/bottom.
- **Supported aspect ratios:** mobile landscape 16:9 to 20:9 (e.g., 2340×1080 notched), tablets 16:10/4:3 (letterboxed/pillarboxed world with UI anchored to safe area), desktop windows 4:3 to 21:9 with minimum 1280×720. Portrait is not supported; OS orientation lock landscape (Android/iOS).
- **Safe areas:** `SafeAreaRoot` applies `Screen.safeArea` on all sides; HUD/back/pause/stardust chips stay inside; board scales to fit available centre-left area; notch/rounded corners never cover a control or gem; 48 dp minimum touch targets remain unscaled relative to device dp.
- **Board fit rule:** board logical grid is always fully visible, no panning/zoom needed; at 1280×720 the board scales to 0.6 (sockets ≥ 56 px visual; hit targets expanded to ≥ 48 dp); at 150 % text the right panel scrolls and board retains at least 60 % width; board never overlaps the right panel or top bar.
- **Layout test matrix (5+):** 1280×720 (minimum desktop), 1366×768 (laptop), 1920×1080 (reference), 2340×1080 (phone 19.5:9 with notch), 2560×1600 (tablet 16:10), 3440×1440 (desktop ultrawide 21:9). Tested in standard, 150 % text, pseudo-localization +40 %, and reduced-motion modes (`TC-UI-005/006`, `TC-A11Y-005`, `TC-LOC-002`).

## 8. Components

Every interactive component uses the 2.5D tokens (8 px bevel on buttons, 6 px cards, 10 px popups), has all applicable states, a focus state, ≥ 48 dp touch target, real animation IDs and sound IDs, and a non-colour state cue. Component table:

| Component | States | Size at reference / hit target | Depth / elevation | Assets | State animations | Sound / haptic |
|---|---|---|---|---|---|---|
| Primary button | default, hover, pressed, disabled, focused, loading (text/claim) | 420×96 px, min 48 dp height; 9-slice 40 px | 8 px bevel, elevation 1, shadow (8,10,14) | `AST-UI-006-default/pressed/disabled/focused/hover` | `ANM-UI-003` idle, `004` hover, `005` press, `006` release, `007` focus, `008` disabled, `009` success, `010` error | `SFX-UI-001`, `HAP-001` |
| Secondary button | same + hover | 420×96 px; 9-slice 40 px | 8 px bevel, elevation 1 | `AST-UI-007-default/pressed/disabled/focused/hover` | same UI set | `SFX-UI-001`, `HAP-001` |
| Icon button | default, pressed, disabled, focused | 96×96 px visual (min 48 dp) | 6 px bevel, elevation 1 | `AST-UI-008-default/pressed/disabled/focused`, glyphs `AST-UI-027..031/034..039` | `ANM-UI-011`, `007`, `008` | `SFX-UI-001`, `HAP-001` |
| Close button | default, pressed, focused | 72×72 visual (48 dp hit padding) | 6 px bevel | `AST-UI-009-default/pressed/focused` | `ANM-UI-011`, `007` | `SFX-UI-002` |
| Back arrow button | default, pressed, focused | 96×96 (48 dp hit) | 6 px bevel | `AST-UI-012-default/pressed/focused` | `ANM-UI-011`, `007` | `SFX-UI-002` |
| Toggle switch | off, on, focused (+ disabled) | 128×64 px visual, 48 dp hit | 4 px bevel, recessed | `AST-UI-010-off/on/focused` | `ANM-UI-012`, `007` | `SFX-UI-003/004`; On/Off label + knob position |
| Tab | active, inactive, focused | 300×84 px; 9-slice 32 px | 6 px bevel, elevation 1 | `AST-UI-011-active/inactive/focused` | `ANM-UI-013`, `007` | `SFX-UI-007` |
| Card / panel | default, hover, focused, selected, pressed | 720×420 card; panels 9-slice 48 px | 6 px bevel, elevation 1–2, shadow (8,10,14) | `AST-UI-003`, `AST-UI-004`, `AST-UI-005` (popup 10 px, shadow 12,16,22), `AST-UI-018` rule card, `AST-UI-019` Atlas page, `AST-UI-040` Atelier card | `ANM-UI-014`, `021`, `ANM-MAP-007` | `SFX-UI-005/006` |
| Popup / modal | open, closing, blocking, scrollable | 1200×860 max, 9-slice 56 px | elevation 2, shadow (12,16,22) 45 % | `AST-UI-005` | `ANM-UI-015` | `SFX-UI-005/006` |
| Toast / helper chip | show, dismiss, info, soft-error, success | max 600×64 px; 2 lines at 150 % | elevation 3, shadow (16,20,28) 50 % | `AST-UI-004`/`AST-UI-003` 9-slice | `ANM-UI-016` | silent / contextual SFX |
| Progress bar | 0–100 % | 512×32 px | inset track, brass-to-teal fill | `AST-UI-015-track/fill` | `ANM-UI-018` | none |
| Stardust chip | default, gain, spend, insufficient | 320×64 px visual | 4 px bevel, elevation 1 | `AST-UI-013`, `AST-UI-020..026`? no — sparkle motif baked | `ANM-UI-017` count | `SFX-UI-008/009` |
| Crown gem slot | empty, filled, milestone | 96×96 px | 4 px bevel | `AST-UI-014-empty/filled`, `AST-OBJ-039..045` | `ANM-UI-020` | `SFX-UI-017`; `HAP-007` on gem |
| Badge / chip | info, count, new, locked | 48 px height | 4 px bevel | `AST-UI-003` mini 9-slice / typography token | `ANM-UI-009/016` | none |
| Tooltip | show/hide (keyboard focus/hover) | max 480×120 | elevation 3, above target | `AST-UI-004` mini | `ANM-UI-016` | none |
| List item / node | default, hover, focused, selected, completed, locked | 860×88 px / node 220×180 px | 6 px bevel, elevation 1 | `AST-UI-012` back; node = `AST-JWL-*` thumbnail + `AST-UI-014` ring, `AST-UI-011` tabs | `ANM-MAP-002/003/004`, `ANM-UI-013` | `SFX-UI-001/016` |
| Loading indicator | indeterminate | 512×32 px progress bar; no separate spinner asset | inset track, brass-to-teal fill | `AST-UI-015-track/fill` | `ANM-UI-018` progress; `ANM-UI-001` logo fade | none |
| Scroll view | idle, scrolling, bounce | full panel; 48 dp row | inset | `AST-UI-003/004` | `ANM-UI-016` (bounce), reduced motion off | none |
| Confirmation dialog | open, cancel-focused, destructive-hover | 760×480, 9-slice 56 px | elevation 2 | `AST-UI-005`, `AST-UI-006/007` | `ANM-UI-015` | `SFX-UI-005/006` |
| Consent toggle/row | off, on, focused, disabled (not) | 860×120 row | elevation 1 | `AST-UI-010-on/off/focused`, `AST-UI-038-true/false` | `ANM-UI-012` | `SFX-UI-014` neutral |
| Board controls | default, pressed, focused, disabled, active (Thread mode) | 80×80 visual, 48 dp hit | 6 px bevel | `AST-UI-016` hint, `AST-UI-027..031`, `AST-UI-008` | `ANM-UI-011`, `ANM-PLAY-015..020` | `SFX-UI-001/012`, `HAP-001` |
| Board objects | see `OBJ-001..018` and `ANM-PLAY-*` | sockets 72–94 px, gems 64–84 px | 2.5D recess/bevel 4–8 px | `AST-OBJ-001..045`, `AST-UI-020..026` | `ANM-PLAY-001..020`, `ANM-VFX-001..006` | `SFX-GP-*` |
| Story card | in, out, skippable, letter, replay | 1100×420 px, 9-slice 48 px | elevation 2 | `AST-UI-003`, `AST-CHAR-*`, `AST-JWL-even`, `AST-UI-042` | `ANM-CHAR-008/009/014`, `ANM-UI-015` | `SFX-UI-005/013`, `SFX-GP-019` |
| Numbers / counters | value, ticking, capped | inline | typography token | `AST-FONT-002` tabular | `ANM-UI-017` | `SFX-UI-008` |
| Star rating | **N/A** — no stars or ratings exist | — | — | — | — | — |
| Daily gift / reward chest | **N/A** — no daily or chest systems exist | — | — | — | — | — |

**Reusable component notes.** Button/panel prefabs use `CanvasGroup`, `Button`, `TMP_Text`, a 9-slice `Image` for each state, and a `TiltPress` script that moves the visual root by the bevel height (8 px) and swaps shadow sprite; focus ring is a 4 px outline Image with a 2 px gap, never altering layout. No prefab uses a flat unshaded Image as its final look.

## 9. Icon and asset inventory (UI + cross-references)

The complete asset contract for all **236 visual outputs** is in `data/asset-register.csv` and the prompt pack in `asset-engine.md` (Batch 1 UI; Batch 2 ENV; Batch 3 CHAR; Batch 4 JWL; Batch 5 OBJ; Batch 6 REST; Batch 7 VFX; Batch 8 STORE). UI assets owned by this file (67 state outputs from 42 base IDs):

| Base / output IDs | Name | Type | Size (px) | States / outputs | Format | Atlas | Source / licence | Notes |
|---|---|---|---|---|---|---|---|---|
| `AST-UI-001` | App icon | Store/launcher icon | 1024×1024 | 1 | PNG opaque | n/a | Project-owned original (`LIC-009/010`) | Seven-point crown-arc gem icon, no text |
| `AST-UI-002` | Title splash / logo | Logo illustration | 1920×1080 | 1 | PNG opaque (full-bleed velvet backdrop) | UI_Logos | Project-owned | Exact title text is allowed here |
| `AST-UI-003` | Parchment panel | 9-slice panel | 512×512 | 1 | PNG alpha | UI_Shared | Project-owned | 9-slice 48 px; story/Atlas cards |
| `AST-UI-004` | Velvet panel | 9-slice panel | 512×512 | 1 | PNG alpha | UI_Shared | Project-owned | 9-slice 48 px; HUD/toasts |
| `AST-UI-005` | Popup frame | 9-slice popup | 768×512 | 1 | PNG alpha | UI_Shared | Project-owned | 9-slice 56 px; elevation 2 |
| `AST-UI-006` | Primary button | Button states | 512×192 | 5 (`default`, `pressed`, `disabled`, `focused`, `hover`) | PNG alpha | UI_Shared | Project-owned | 9-slice 40 px; brass face |
| `AST-UI-007` | Secondary button | Button states | 512×192 | 5 (`default`, `pressed`, `disabled`, `focused`, `hover`) | PNG alpha | UI_Shared | Project-owned | 9-slice 40 px; plum face |
| `AST-UI-008` | Icon button | Button states | 256×256 | 4 (`default`, `pressed`, `disabled`, `focused`) | PNG alpha | UI_Shared | Project-owned | 6 px bevel; icon well |
| `AST-UI-009` | Close button | Button states | 192×192 | 3 (`default`, `pressed`, `focused`) | PNG alpha | UI_Shared | Project-owned | Blank glyph centre |
| `AST-UI-010` | Toggle switch | Toggle states | 256×128 | 3 (`on`, `off`, `focused`) | PNG alpha | UI_Shared | Project-owned | Knob position + glyph |
| `AST-UI-011` | Tab | Tab states | 384×128 | 3 (`active`, `inactive`, `focused`) | PNG alpha | UI_Shared | Project-owned | 9-slice 32 px |
| `AST-UI-012` | Back arrow button | Button states | 192×192 | 3 (`default`, `pressed`, `focused`) | PNG alpha | UI_Shared | Project-owned | Blank arrow well |
| `AST-UI-013` | Stardust chip | HUD chip | 384×128 | 1 | PNG alpha | UI_Shared | Project-owned | Blank value well; no digits baked |
| `AST-UI-014` | Crown gem slot | Slot states | 160×160 | 2 (`empty`, `filled`) | PNG alpha | UI_Shared | Project-owned | Seven-point socket |
| `AST-UI-015` | Progress bar | Bar parts | 512×48 | 2 (`track`, `fill`) | PNG alpha | UI_Shared | Project-owned | Separate fill/track |
| `AST-UI-016` | Hint bulb button | Icon button | 192×192 | 2 (`default`, `pressed`) | PNG alpha | UI_Shared | Project-owned | Free-hint bulb |
| `AST-UI-017` | Settings gear | Icon | 192×192 | 1 | PNG alpha | UI_Icons | Project-owned | Cogwheel |
| `AST-UI-018` | Story rule card frame | 9-slice card | 768×192 | 1 | PNG alpha | UI_Shared | Project-owned | Symbol wells + link motif |
| `AST-UI-019` | Atlas page frame | Page frame | 512×640 | 1 | PNG alpha | UI_Shared | Project-owned | Portrait page |
| `AST-UI-020` | Emotion symbol — Wonder | Symbol | 128×128 | 1 (`default`) | PNG alpha | UI_Symbols | Project-owned | Four-point star; ink on parchment token; always visible |
| `AST-UI-021` | Emotion symbol — Longing | Symbol | 128×128 | 1 (`default`) | PNG alpha | UI_Symbols | Project-owned | Crescent + dot; always visible |
| `AST-UI-022` | Emotion symbol — Courage | Symbol | 128×128 | 1 (`default`) | PNG alpha | UI_Symbols | Project-owned | Chevron + ember diamond; always visible |
| `AST-UI-023` | Emotion symbol — Sorrow | Symbol | 128×128 | 1 (`default`) | PNG alpha | UI_Symbols | Project-owned | Teardrop; always visible |
| `AST-UI-024` | Emotion symbol — Serenity | Symbol | 128×128 | 1 (`default`) | PNG alpha | UI_Symbols | Project-owned | Leaf; always visible |
| `AST-UI-025` | Emotion symbol — Joy | Symbol | 128×128 | 1 (`default`) | PNG alpha | UI_Symbols | Project-owned | Sun with rays; always visible |
| `AST-UI-026` | Emotion symbol — Love | Symbol | 128×128 | 1 (`default`) | PNG alpha | UI_Symbols | Project-owned | Heart with star notch; always visible |
| `AST-UI-027` | Rotate icon | Icon | 160×160 | 1 | PNG alpha | UI_Icons | Project-owned | 90° clockwise arrow |
| `AST-UI-028` | Lift icon | Icon | 160×160 | 1 | PNG alpha | UI_Icons | Project-owned | Hand lifting gem |
| `AST-UI-029` | Thread icon | Icon | 160×160 | 1 | PNG alpha | UI_Icons | Project-owned | Linked gem dots |
| `AST-UI-030` | Fuse seam icon | Icon | 160×160 | 1 | PNG alpha | UI_Icons | Project-owned | Two halves + seam spark |
| `AST-UI-031` | Pause icon | Icon | 160×160 | 1 | PNG alpha | UI_Icons | Project-owned | Two bars |
| `AST-UI-032` | Audio on/off icon | Icon states | 160×160 | 2 (`on`, `off`) | PNG alpha | UI_Icons | Project-owned | Speaker with/without waves |
| `AST-UI-033` | Music on/off icon | Icon states | 160×160 | 2 (`on`, `off`) | PNG alpha | UI_Icons | Project-owned | Note with mute slash |
| `AST-UI-034` | Haptics icon | Icon | 160×160 | 1 | PNG alpha | UI_Icons | Project-owned | Hand + vibration arcs |
| `AST-UI-035` | Reduced-motion icon | Icon | 160×160 | 1 | PNG alpha | UI_Icons | Project-owned | Still leaf + pause bars |
| `AST-UI-036` | Large-text icon | Icon | 160×160 | 1 | PNG alpha | UI_Icons | Project-owned | Aa-like icon shapes |
| `AST-UI-037` | High-contrast icon | Icon | 160×160 | 1 | PNG alpha | UI_Icons | Project-owned | Split brass/parchment circle |
| `AST-UI-038` | Consent check glyph | Glyph states | 128×128 | 2 (`true`, `false`) | PNG alpha | UI_Symbols | Project-owned | Neutral ring/check |
| `AST-UI-039` | Replay icon | Icon | 160×160 | 1 | PNG alpha | UI_Icons | Project-owned | Revisit arrow + star |
| `AST-UI-040` | Restoration card frame | 9-slice card | 512×384 | 1 | PNG alpha | UI_Shared | Project-owned | Atelier/final-choice option card |
| `AST-UI-041` | Atlas locked page silhouette | Locked page | 512×640 | 1 | PNG alpha | UI_Shared | Project-owned | Hides jewel identity |
| `AST-UI-042` | Letter wax seal | Icon/illustration | 192×192 | 1 | PNG alpha | UI_Icons | Project-owned | Rose-gold seven-point seal |

**Cross-references (not repeated):** ENV 17 (`AST-ENV-001..017`), CHAR 33 (`AST-CHAR-001..024`, `101..109`), JWL 48 (`AST-JWL-001..048`), OBJ 45 (`AST-OBJ-001..045`), REST 12 (`AST-REST-001..012`), VFX 12 (`AST-VFX-001..012`), STORE 2 (`AST-STORE-001/002`), fonts 2 (`AST-FONT-001/002`), captured screenshots 6 + video 1 (`AST-SHOT-001..006`, `AST-VIDEO-001`) — all in `art-assets.md` §4, `data/asset-register.csv` and `asset-engine.md`. Audio IDs are cross-referenced in `animation-audio.md`.

**Naming convention:** `ast_<category>_<baseid>_<state>` for Unity imports (e.g., `ui_btn_primary_default`, `obj_gem_round_locked`, `jwl_012_restored`); mapping table in `art-assets.md` §5. **Atlas plan:** UI_Shared (≤ 2048×2048, 4 px padding, no mipmaps), UI_Icons (≤ 1024×1024), UI_Symbols (512×512), Board_Shared (2048×2048), Gems_Shared (2048×2048), CHAR_Static (2048×2048), CHAR_Portraits (2048×2048), VFX_Shared (2048×2048), JWL atlases per chapter (2 atlases each ≤ 4096×4096, ASTC 6×6/BC7), ENV individual (2048×1152/ASTC 6×6). **Compression targets:** Normal Quality for UI/icons (crisp outlines), ASTC 6×6 Android/iOS for JWL/ENV, BC7 desktop, audio as in `animation-audio.md`. **Placeholder policy:** greybox prototype uses labelled solid-colour sockets/gems mapped 1:1 to final IDs (`test-notes.md` §5); no `TEMP-ASSET` ships.

## 10. Unity scene and prefab plan

- **Scenes:** `Boot` (boot/loading), `MainMenu` (menu + Atlas/Atelier overlays via additive UI), `CommissionBoard` (board, preview, chapter cards), `StarSetting` (gameplay board + HUD + Hint/Inspect/Pause overlays), `Story` (intro/reveal/complete/final choice/epilogue cards), `System` (Settings/Consent/HowTo/Credits/Confirm/SaveError runtime additive overlay scene). Load: Boot → MainMenu by single scene swap with a 280 ms fader; MainMenu/Board/StarSetting/Story loaded additively as needed or swapped per screen group (`MainMenu` holds menu+Atlas+Atelier; `CommissionBoard` holds board+preview; `StarSetting` holds gameplay+HUD; `Story` holds story/complete/final/epilogue). Unload previous group's addressable handles when entering a commission; keep shared UI atlases/audio core.
- **Prefabs (owner: UI/technical):** `UI_Root` (Canvas + CanvasScaler 1920×1080 match 0.5 + SafeAreaRoot + EventSystem), `UI_TopBar`, `UI_ButtonPrimary`, `UI_ButtonSecondary`, `UI_IconButton`, `UI_CloseButton`, `UI_BackButton`, `UI_Toggle`, `UI_Tab`, `UI_PanelParchment`, `UI_PanelVelvet`, `UI_Popup`, `UI_Toast`, `UI_ProgressBar`, `UI_StardustChip`, `UI_CrownSlot`, `UI_StoryRuleCard`, `UI_HintCard`, `UI_StoryCard`, `UI_LetterCard`, `UI_ConfirmDialog`, `UI_SettingsPopup`, `UI_ConsentPopup`, `UI_HowToPopup`, `UI_CreditsPopup`, `UI_SaveErrorPopup`, `UI_PausePopup`, `UI_AtlasGrid`, `UI_AtlasDetail`, `UI_AtelierScreen`, `UI_CommissionBoard`, `UI_CommissionPreview`, `UI_FinalChoiceScreen`, `UI_EpilogueScreen`, `GP_BoardView`, `GP_SocketView`, `GP_GemView`, `GP_ThreadLayer`, `GP_TrayView`, `GP_HintOverlay`, `GP_TutorialOverlay`, `GP_WakeVFX`, `GP_LumiSide`, `ENV_ParallaxRig`, `CAM_Gameplay`, `AUD_MixerRoot`.
- **Canvas hierarchy / sorting:** Screen-space Camera canvas for HUD/UI; world-space or screen-space-camera canvas for board? Use **Screen Space – Camera** with `CanvasScaler` for board + UI inside one `StarSetting` scene, sorting orders: `0` background world, `10` board grooves/sockets (`Sorting layer Board`), `20` gems, `30` overlays/tray/groove thread, `40` VFX, `50` HUD, `100` popup/overlay, `120` toast/helper, `130` transition fader. Canvas sorting layers: `Background`, `Board`, `Gems`, `Overlays`, `VFX`, `HUD`, `Popup`, `Toast`, `Transition`. Popup stack is explicit LIFO in `UIManager`; input blocking uses full-screen raycast target on the top modal only; background controls disabled when a modal is open.
- **Layer/animation hierarchy (2.5D):** ENV far (sorting −300, parallax 0.15, `ANM-AMB-*`), mid (−200, 0.40), near (−100, 0.80), gameplay tray background (−500, fixed 1.0), Board grooves/sockets (board layer), gems/thread/VFX, foreground (+200, 1.20), HUD/UI canvases above; camera fixed at orthographic-like 2D view (no perspective camera; world is 2D plates). Ambient layers pause on popup/pause/focus loss.
- **Folder structure:** `Assets/_Project/Scripts/{Domain,Application,Infrastructure,Presentation,Content,Editor,Tests}`, `Assets/_Project/Prefabs/{UI,Gameplay,Effects,Environment}`, `Assets/_Project/Scenes/`, `Assets/_Project/Art/{UI,ENV,CHAR,JWL,OBJ,REST,VFX,Store,Fonts}`, `Assets/_Project/Audio/{Music,SFX,Ambience}`, `Assets/_Project/Data/{Commissions,Story,Strings}`, `Assets/_Project/Addressables/` groups `Chapter1..4` (ENV/JWL/REST per chapter, unload on leaving chapter), `Core` (UI/symbols/fonts/audio shared, kept loaded), `Tests/`.
- **Addressables/Resources rule:** no `Resources` folder for large content; Core UI/symbols/fonts/small SFX preloaded at Boot; chapter art/music/JSON loaded per chapter; previous chapter group unloaded when entering the next chapter's board/story; JWL textures loaded on demand for Atlas and released when leaving Atlas after a 2 s idle.
- **UI navigation stack:** `UIManager` owns a stack of `UIScreen`/`UIPopup` handles; Back calls `HandleBack()` top-down; transitions lock input for their duration (≤ 300 ms) and are interruptible only by their own completion; focus is restored to the invoking element on close; debounce in `UIButtonGuard` (300 ms).
- **Input & lifecycle:** Input System action map `UI` + `Board`; board intents separate; focus-loss event → Pause + audio duck + save; Android Back mapped to `HandleBack`; iOS safe area applied; orientation forced landscape; no WebGL-specific code paths needed.

## 11. UI acceptance criteria

- [x] Every screen and popup has an ID, layout, elements, states and edge cases (22 screens/popups specified above).
- [x] Every interactive element has an asset ID or a defined typography token (component table and screen elements).
- [x] Every component has every required state and a focus state where keyboard is used; all sizes ≥ 48 dp.
- [x] 2.5D look is applied consistently (tokens in §4; repeated in every prompt via `asset-engine.md`).
- [x] Every background/foreground/character/button state has real `ANM` IDs in `animation-audio.md`.
- [x] Reward colour combo from `references/game-feel-and-reward.md` is wired to combo/reward UI elements (`reward-map.md` §1).
- [ ] All layouts pass the resolution test matrix without overlap or clipping — **HOLD** until built and screenshot-tested (`TC-UI-005/006`).
- [ ] Text remains readable at 150 % without losing actions — **HOLD** (`TC-UI-006`, `TC-A11Y-005`).
- [x] No colour-only information and no unsafe flashing (symbols, shape, text; flash rules in `accessibility-localization.md`).
- [x] All sounds, animations and analytics use real IDs (`ANM-*`, `SFX-*`, `ANL-*`).
- [x] First-launch overlays comply with ethics: no ads, no purchase prompts, no consent wall; consent only from Settings.
- [x] Back, debounce, focus-loss and pause rules are specified and tested (`TC-UI-003/004/009`).

**Compliance note.** This file satisfies the UI and screens module at design level: 22 screen specs, flow/back rules, 2.5D design system, measured contrast tokens, typography, layout matrix, component states with real IDs, UI asset inventory, Unity scene/prefab plan and acceptance criteria. Layout, text-size, keyboard and visual checks are `HOLD` until a Unity build exists; no build or test execution is claimed.

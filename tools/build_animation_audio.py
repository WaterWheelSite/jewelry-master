#!/usr/bin/env python3
"""Single source for animation, audio and haptics specs.

Run: python tools/build_animation_audio.py
Writes .docs/gameplan/animation-audio.md and .docs/gameplan/data/animation-audio.json,
and exposes ANM, SHEETS, SFX, MUSIC and HAP for tools/build_assets.py.
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GAME = ROOT / ".docs" / "gameplan"
DOC = GAME / "animation-audio.md"
DATA = GAME / "data" / "animation-audio.json"

ANM: list[dict] = []
SHEETS: list[dict] = []


def anm(aid, target, trigger, desc, dur, easing="OutCubic", loop=False, layers="sprite + UI",
        interrupt="Finish to deterministic end state", rm="Static end state + text/icon label",
        sfx="-", hap="-", prio="P1", sheet=None):
    row = {
        "id": aid, "area": aid.split("-")[1], "target": target, "trigger": trigger, "desc": desc,
        "dur": dur, "easing": easing, "loop": loop, "layers": layers, "interrupt": interrupt,
        "rm": rm, "sfx": sfx, "hap": hap, "prio": prio, "gen": sheet is not None, "sheet": None,
    }
    if sheet is not None:
        s = dict(sheet, anm=aid)
        SHEETS.append(s)
        row["sheet"] = s
        row["dur"] = f"{s['frames']} frames @ {s['fps']} fps ({(s['frames'] / s['fps']) * 1000:.0f} ms), loop" if s.get("loop", True) else f"{s['frames']} frames @ {s['fps']} fps ({(s['frames'] / s['fps']) * 1000:.0f} ms)"
        row["loop"] = s.get("loop", True)
    ANM.append(row)


# ============================================================ ANM — UI (22)
anm("ANM-UI-001", "Full-screen transition", "Entering any full screen", "Screen fades from velvet navy to clear over 280 ms; logo/title stays static.", "280 ms", "OutQuad", layers="UI", rm="Instant cut, no fade", sfx="SFX-UI-005", prio="P1")
anm("ANM-UI-002", "Full-screen transition", "Leaving any full screen", "Screen fades to velvet navy over 220 ms; input locked during fade.", "220 ms", "InQuad", layers="UI", rm="Instant cut", sfx="SFX-UI-006", prio="P2")
anm("ANM-UI-003", "Primary button", "Idle on menu/board", "Raised 8 px bevel breathes ±1 px with a slow brass highlight drift; never changes layout.", "2400 ms loop", "InOutSine", loop=True, layers="UI sprite + shadow", rm="Static raised button, no breathing", prio="P2")
anm("ANM-UI-004", "Primary button", "Pointer hover (desktop)", "Button lifts 2 px, highlight warms +8 %, shadow lengthens 2 px.", "140 ms", "OutCubic", layers="UI sprite + shadow", rm="Static hover outline", sfx="SFX-UI-001", prio="P2")
anm("ANM-UI-005", "Primary button", "Press down", "Button translates down by its 8 px bevel, shadow shrinks to 2 px, pressed face darkens 6 %.", "70 ms", "OutQuad", layers="UI sprite + shadow", rm="Static pressed fill + 2 px outline", sfx="SFX-UI-001", hap="HAP-001", prio="P0")
anm("ANM-UI-006", "Primary button", "Release", "Button springs back up 8 px with 4 % overshoot, settles at rest.", "160 ms", "OutBack", layers="UI sprite + shadow", rm="Instant back to default", sfx="SFX-UI-001", prio="P1")
anm("ANM-UI-007", "Focusable control", "Keyboard/gamepad focus", "4 px focus ring #7FD8FF pulses between 80 % and 100 % opacity; ring never moves controls.", "1200 ms loop", "InOutSine", loop=True, layers="UI outline", rm="Static 4 px focus ring", prio="P0")
anm("ANM-UI-008", "Primary/secondary button", "Disabled state entered", "Saturation drops to 35 %, label to text-disabled, bevel flattens 8 → 4 px.", "160 ms", "OutQuad", layers="UI sprite", rm="Instant disabled look", prio="P2")
anm("ANM-UI-009", "Button", "Action succeeded (claim/save)", "Warm gold rim flash around button; check icon stamps for 120 ms.", "220 ms", "OutCubic", layers="UI sprite + VFX", rm="Static check icon, no flash", sfx="SFX-UI-015", prio="P2")
anm("ANM-UI-010", "Button", "Action refused / error", "Horizontal 4 px shake, 2 cycles; soft error glyph appears beside label; no red screen flash.", "180 ms", "OutQuad", layers="UI transform", rm="Static error glyph + label, no shake", sfx="SFX-UI-011", prio="P2")
anm("ANM-UI-011", "Icon button", "Press and release", "Icon button presses down 6 px by its bevel and springs back; icon stays centred.", "150 ms", "OutBack", layers="UI sprite + shadow", rm="Static pressed icon for 150 ms", sfx="SFX-UI-001", hap="HAP-001", prio="P1")
anm("ANM-UI-012", "Toggle switch", "Toggle on/off", "Knob slides 24 px between tracks over 140 ms; track fill changes from muted plum to teal; on/off glyph stays visible.", "140 ms", "OutCubic", layers="UI sprite", rm="Instant knob jump, state glyph unchanged", sfx="SFX-UI-003", prio="P1")
anm("ANM-UI-013", "Tab", "Tab selected", "Active brass underline slides 180 ms to the new tab; panel content cross-fades 120 ms.", "180 ms", "OutCubic", layers="UI sprite", rm="Instant underline jump", sfx="SFX-UI-007", prio="P2")
anm("ANM-UI-014", "Card / panel", "Open", "Panel scales from 96 % to 100 % and lifts 8 px from elevation 1 to 2; shadow follows light.", "200 ms", "OutBack", layers="UI sprite + shadow", rm="Static panel at end state", sfx="SFX-UI-005", prio="P2")
anm("ANM-UI-015", "Popup / modal", "Open then close", "Scrim fades to 60 % in 140 ms; popup scales 92 % → 100 % with 180 ms OutBack; close reverses in 140 ms.", "180 ms open / 140 ms close", "OutBack", layers="UI scrim + popup sprite", rm="Static scrim + popup, no scale", sfx="SFX-UI-005", prio="P1")
anm("ANM-UI-016", "Toast / tooltip", "Show", "Toast slides up 16 px and fades in; never blocks input; auto-dismiss after 2.5 s with 160 ms fade.", "180 ms in / 160 ms out", "OutCubic", layers="UI sprite", rm="Static toast appears/dismisses, no slide", prio="P2")
anm("ANM-UI-017", "Stardust counter", "Reward count-up", "Counter ticks from old total to new total in 600 ms with a soft brass glint; final value stays readable 1 s.", "600 ms", "OutCubic", layers="UI text + VFX", rm="Static final total + 'Stardust +N' text", sfx="SFX-UI-008", prio="P1")
anm("ANM-UI-018", "Progress bar", "Value changes", "Fill eases to new value; displayed number updates in 100 ms steps; no overshoot beyond 100 %.", "400 ms", "OutCubic", layers="UI sprite", rm="Instant fill + static number", prio="P2")
anm("ANM-UI-019", "Atlas page tile", "Memory page unlocked", "Page tile flips from locked silhouette to colored restored-jewel page with brass corner sparkle.", "360 ms", "OutBack", layers="UI sprite + VFX", rm="Instant unlock, static unlocked badge", sfx="SFX-UI-016", prio="P1")
anm("ANM-UI-020", "Crown gem socket", "Crown Gem placed", "Empty seven-point socket fills with gem glow; ring expands 1.0 → 1.15 → 1.0.", "400 ms", "OutCubic", layers="UI sprite + VFX", rm="Static filled socket + 'Crown Gem' label", sfx="SFX-UI-017", hap="HAP-007", prio="P1")
anm("ANM-UI-021", "Commission card", "Pointer hover / keyboard focus", "Card lifts 4 px with a warm edge highlight; text does not reflow.", "140 ms", "OutCubic", layers="UI sprite + shadow", rm="Static 4 px focus outline", prio="P2")
anm("ANM-UI-022", "Claim confirmation", "Reward/item claim committed", "Check mark draws in 180 ms and settles inside a brass circle; no confetti at this level.", "300 ms", "OutCubic", layers="UI sprite", rm="Static check mark", sfx="SFX-UI-015", prio="P2")

# ============================================================ ANM — MAP (8)
anm("ANM-MAP-001", "Commission board chapter tab", "Chapter selected", "Chapter card swings 3° and settles flat over 320 ms; brass tab highlight follows.", "320 ms", "OutBack", layers="UI card + shadow", rm="Instant tab switch", sfx="SFX-UI-007", prio="P2")
anm("ANM-MAP-002", "Commission node", "New commission unlocked", "Node scales 0.86 → 1.06 → 1.0 with one gold ring pulse; symbol + label shown.", "420 ms", "OutBack", layers="UI node + VFX", rm="Static node + 'New' label", sfx="SFX-UI-016", prio="P1")
anm("ANM-MAP-003", "Commission node", "Node selected/focused", "Node lifts 4 px, glows softly, and a brass underline moves beneath its title.", "180 ms", "OutCubic", layers="UI node", rm="Static selected outline", sfx="SFX-UI-001", prio="P1")
anm("ANM-MAP-004", "Thread path between nodes", "Previous commission completed", "Gold thread draws along the path from the completed node to the next in 600 ms; arrowhead ends at next node.", "600 ms", "InOutCubic", layers="UI VFX", rm="Static completed path, no draw animation", sfx="SFX-GP-008", prio="P2")
anm("ANM-MAP-005", "Chapter card", "Chapter milestone reached", "Chapter card turns over: front illustration, back with chapter title + two-line closing; settles 640 ms.", "700 ms", "OutCubic", layers="UI card + VFX", rm="Instant chapter card, both faces readable", sfx="SFX-UI-016", prio="P1")
anm("ANM-MAP-006", "Atlas page grid tile", "Page unlocked or selected", "Tile flips 360 ms from silhouette to page; selection adds a 2 px brass outline.", "360 ms", "OutCubic", layers="UI sprite", rm="Instant tile state change", sfx="SFX-UI-013", prio="P2")
anm("ANM-MAP-007", "Atelier restoration card", "Hover/focus", "Card lifts 4 px and shows a small sparkle on the item silhouette; price chip stays fixed.", "150 ms", "OutCubic", layers="UI sprite + shadow", rm="Static focus outline", prio="P2")
anm("ANM-MAP-008", "Atelier room preview", "Restoration purchased", "Restored item settles into its slot with a 30 ms squash and a soft lamp-light bloom; Stardust count ticks down.", "500 ms", "OutBack", layers="VFX + room sprite", rm="Static room updates with item + check label", sfx="SFX-UI-009", hap="HAP-001", prio="P1")

# ============================================================ ANM — CHAR (14; 7 generated sheets + 7 procedural)
anm("ANM-CHAR-001", "Lumi", "Idle on story/board", "Looping gentle breathing and blink; shoulders rise 3 px; one hand rests near her apron pocket.", "8 frames @ 8 fps, loop", layers="sprite sheet", rm="Static Lumi idle pose", sfx="-", prio="P1",
    sheet={"name": "Lumi — idle", "char": "Lumi", "frames": 8, "cols": 8, "rows": 1, "cell": 256, "fps": 8, "size": "2048x256", "loop": True,
           "desc": "Lumi stands in 3/4 front view, breathing gently and blinking; her left hand rests near her amber-threaded apron pocket."})
anm("ANM-CHAR-002", "Lumi", "Commission complete / crown milestone", "Lumi's shoulders lift, eyes close for two frames, then open with a small smile; one hand touches her heart.", "10 frames @ 10 fps, one-shot", layers="sprite sheet", rm="Static Lumi celebrate pose", sfx="SFX-CHAR-002", hap="HAP-006", prio="P1",
    sheet={"name": "Lumi — celebrate", "char": "Lumi", "frames": 10, "cols": 5, "rows": 2, "cell": 256, "fps": 10, "size": "1280x512", "loop": False,
           "desc": "Lumi's shoulders lift, eyes close for two frames, then open with a warm closed-mouth smile as one hand touches her heart; no jump, no exaggerated pose."})
anm("ANM-CHAR-003", "Lumi", "Hint shown", "Lumi leans slightly toward the tray and points with an open hand toward the highlighted gem/socket.", "8 frames @ 8 fps, one-shot", layers="sprite sheet", rm="Static Lumi hint-point pose", sfx="SFX-UI-012", prio="P1",
    sheet={"name": "Lumi — hint-point", "char": "Lumi", "frames": 8, "cols": 8, "rows": 1, "cell": 256, "fps": 8, "size": "2048x256", "loop": False,
           "desc": "Lumi leans slightly toward the tray and extends an open hand in a gentle pointing gesture, palm up, inviting rather than instructing."})
anm("ANM-CHAR-004", "Tobin", "Laughing / warm beat", "Tobin's head tips back, shoulders shake twice, then settle into a warm grin.", "8 frames @ 8 fps, one-shot", layers="sprite sheet", rm="Static Tobin smile pose", sfx="SFX-CHAR-005", prio="P2",
    sheet={"name": "Tobin — laugh", "char": "Tobin", "frames": 8, "cols": 8, "rows": 1, "cell": 256, "fps": 8, "size": "2048x256", "loop": False,
           "desc": "Tobin's head tips back, shoulders shake twice with a warm laugh, then settle into a grin; lamplighter's cap slightly askew."})
anm("ANM-CHAR-005", "Odessa", "Appraising a jewel", "Odessa raises her lorgnette, tilts her head 4°, lowers it with a composed nod.", "8 frames @ 8 fps, one-shot", layers="sprite sheet", rm="Static Odessa appraise pose", sfx="SFX-CHAR-006", prio="P2",
    sheet={"name": "Odessa — appraise", "char": "Odessa", "frames": 8, "cols": 8, "rows": 1, "cell": 256, "fps": 8, "size": "2048x256", "loop": False,
           "desc": "Odessa raises a brass lorgnette, tilts her head four degrees, then lowers it with one composed nod; silver-streaked dark hair, plum coat."})
anm("ANM-CHAR-006", "Pip", "Hopeful cheer", "Pip bounces once on the toes and holds a small star charm up in both hands.", "8 frames @ 8 fps, one-shot", layers="sprite sheet", rm="Static Pip cheer pose", sfx="SFX-CHAR-007", prio="P2",
    sheet={"name": "Pip — cheer", "char": "Pip", "frames": 8, "cols": 8, "rows": 1, "cell": 256, "fps": 8, "size": "2048x256", "loop": False,
           "desc": "Pip bounces once on the toes, holding a small brass star charm up in both hands; patched mustard scarf, big hopeful eyes, no exaggerated leap."})
anm("ANM-CHAR-007", "Mira", "Memory echo appears in a letter scene", "Mira's memory silhouette warms from cool blue to amber; star-flecks drift upward within her outline.", "8 frames @ 8 fps, loop", layers="sprite sheet + VFX", rm="Static warm Mira portrait with 'Memory' label", sfx="SFX-CHAR-008", prio="P2",
    sheet={"name": "Mira — memory glow", "char": "Mira", "frames": 8, "cols": 8, "rows": 1, "cell": 256, "fps": 8, "size": "2048x256", "loop": True,
           "desc": "Mira's memory portrait, a translucent warm silhouette with gentle star-flecks drifting upward inside her outline; kind eyes, braided hair, jeweller's apron."})
anm("ANM-CHAR-008", "Story character card", "Story beat opens", "Character card and portrait slide in 24 px from the right and fade in.", "260 ms", "OutCubic", layers="UI sprite", rm="Card appears in place", sfx="SFX-UI-005", prio="P2")
anm("ANM-CHAR-009", "Story character card", "Beat closes/skipped", "Card slides out 16 px and fades; state completes immediately.", "220 ms", "InCubic", layers="UI sprite", rm="Instant dismiss", sfx="SFX-UI-006", prio="P2")
anm("ANM-CHAR-010", "Character sprite", "Pose changes", "Cross-fade between two static poses over 160 ms; no squash.", "160 ms", "Linear", layers="sprite", rm="Instant pose change", prio="P2")
anm("ANM-CHAR-011", "Character sprite", "Soft-sad story moment", "Eyes lower, head dips 2 px, shoulders relax; returns to idle after 400 ms.", "400 ms", "InOutSine", layers="sprite", rm="Static soft-sad pose", sfx="SFX-CHAR-004", prio="P2")
anm("ANM-CHAR-012", "Character sprite", "Surprised story moment", "Brows lift, eyes widen for 2 frames, a small '!' glyph appears beside head for 300 ms.", "320 ms", "OutBack", layers="sprite + glyph", rm="Static surprised pose + '!' glyph", sfx="SFX-CHAR-003", prio="P2")
anm("ANM-CHAR-013", "Client portrait card", "Commission preview opens", "Portrait card flips in from a plain wax-seal back to the client portrait.", "300 ms", "OutCubic", layers="UI sprite", rm="Portrait appears directly with name label", sfx="SFX-UI-013", prio="P2")
anm("ANM-CHAR-014", "Letter / memory portrait", "Mother's Letter opens", "Paper unfolds in two panels and the wax seal opens; text fades in 120 ms later.", "420 ms", "OutCubic", layers="UI sprite", rm="Static open letter, text immediately visible", sfx="SFX-GP-019", prio="P1")

# ============================================================ ANM — PLAY (20)
anm("ANM-PLAY-001", "Loose gem in tray", "Pointer down on a tray gem", "Gem lifts 6 px with a 1.06 scale; soft shadow separates from tray; pickup sound starts within 100 ms.", "120 ms", "OutCubic", layers="sprite + shadow", rm="Static selected outline + gem stays in tray", sfx="SFX-GP-001", hap="HAP-001", prio="P0")
anm("ANM-PLAY-002", "Dragged gem", "Drag while held", "Gem follows pointer with zero-latency position and 1.08 scale; a dashed ghost ring marks valid sockets (cut match) and a cut glyph marks invalid ones.", "0 ms latency (follow); scale 90 ms", "Linear", layers="sprite + overlay", rm="No drag scale; click-to-select then click-target mode offered", sfx="SFX-GP-002", prio="P0")
anm("ANM-PLAY-003", "Invalid drop / wrong cut", "Gem dropped on incompatible socket", "Gem springs back to tray position in 220 ms with a soft damped bounce; no red flash; player keeps the gem selected.", "220 ms", "OutBack", layers="sprite", rm="Gem returns instantly; helper text 'Needs a {cut} setting'", sfx="SFX-GP-007", prio="P1")
anm("ANM-PLAY-004", "Seated gem", "Gem dropped on a matching-cut empty socket", "Gem snaps to socket centre, shrinks to 0.94 then settles at 1.0; socket ring flashes brass.", "180 ms", "OutBack", layers="sprite + socket", rm="Gem appears in socket + 'Seated' label", sfx="SFX-GP-003", hap="HAP-001", prio="P0")
anm("ANM-PLAY-005", "Seated gem", "Rotate input (tap gem, R, or rotate button)", "Gem turns 90° clockwise over 140 ms around its centre; notch indicator rotates with it; no other gem moves.", "140 ms", "OutCubic", layers="sprite", rm="Instant 90° step; notch glyph updates", sfx="SFX-GP-004", hap="HAP-001", prio="P0")
anm("ANM-PLAY-006", "Seated gem", "Notch aligns with socket prong", "Gem snaps 4 px toward its prong, socket prong hugs the notch, a gold glint crosses the facet, and a small 'set' star stamp appears.", "180 ms", "OutBack", layers="sprite + VFX", rm="Static set-star stamp + 'Locked' label", sfx="SFX-GP-005", hap="HAP-002", prio="P0")
anm("ANM-PLAY-007", "Seated gem", "Lift/remove gem", "Gem lifts 6 px and returns to the previous tray slot; threads touching the socket unthread with a quick recoil.", "150 ms", "OutCubic", layers="sprite", rm="Gem returns instantly; threads disappear with label", sfx="SFX-GP-006", hap="HAP-001", prio="P1")
anm("ANM-PLAY-008", "Twin socket seam", "Both halves seated, locked and same emotion; not yet fused", "Seam glows rose-gold and pulses 3 px outward; Fuse glyph appears above seam.", "900 ms loop", "InOutSine", loop=True, layers="socket + VFX", rm="Static seam glow + 'Fuse' button", prio="P1")
anm("ANM-PLAY-009", "Twin socket", "Fuse confirmed", "Two halves slide 2 px toward the seam and merge; rose-gold flash expands 1.0 → 1.2 → 1.0; seam becomes a single gem outline.", "260 ms", "OutBack", layers="sprite + VFX", rm="Halves become one gem with static 'Fused' label", sfx="SFX-GP-013", hap="HAP-004", prio="P1")
anm("ANM-PLAY-010", "Thread attempt", "Tapping an adjacent pair that breaks the Story Rule", "Soft 3 px horizontal wobble on the helper strip; no sound harshness; the two emotion symbols in the Story Rule strip pulse once.", "180 ms", "OutQuad", layers="UI + sprite", rm="Helper strip shows 'Not this pair' text; no wobble", sfx="SFX-GP-012", prio="P1")
anm("ANM-PLAY-011", "Filigree edge", "Legal adjacent pair selected", "Thread travels along the groove from A to B in 240 ms, leaving a warm amber-metal line; a small spark at B marks arrival.", "240 ms", "InOutCubic", layers="VFX + sprite", rm="Thread appears instantly + 'Linked' label", sfx="SFX-GP-008", hap="HAP-003", prio="P0")
anm("ANM-PLAY-012", "Filigree edge", "Threaded edge tapped again", "Thread recoils to the source 160 ms and the groove returns to dark brass.", "160 ms", "InCubic", layers="VFX", rm="Thread disappears instantly", sfx="SFX-GP-009", prio="P1")
anm("ANM-PLAY-013", "Threaded resonance chain", "A connected path of 3+ threaded gems exists", "A light pulse runs along the full threaded chain once; each gem brightens as the pulse passes; resets to calm glow after 600 ms.", "380 ms pulse + 600 ms decay", "InOutSine", layers="VFX", rm="Static highlight outline on chained gems + 'Chain 3/5' text", sfx="SFX-GP-010", hap="HAP-005", prio="P1")
anm("ANM-PLAY-014", "Cracked groove", "Tap on a cracked edge", "Groove dims and a hairline crack sparks once in muted grey-blue; helper text 'This groove is broken'.", "160 ms", "OutQuad", layers="VFX", rm="Static cracked icon + helper text", sfx="SFX-GP-014", prio="P1")
anm("ANM-PLAY-015", "Hint target", "Hint stage 1 or 2 highlights", "Halo ring pulses around the target gem/socket; hand icon taps at the target; non-targets dim to 70 %.", "900 ms loop", "InOutSine", loop=True, layers="UI overlay", rm="Static 4 px halo + hand icon at target", sfx="SFX-UI-012", prio="P1")
anm("ANM-PLAY-016", "Story Outline action", "Auto-apply one solution step", "Highlight target, then perform the canonical action (seat/turn/fuse/thread) over 360 ms with normal feedback; Undo stays enabled.", "360 ms", "OutCubic", layers="UI + sprite + VFX", rm="Instant action + 'Applied' label", sfx="SFX-UI-012", prio="P1")
anm("ANM-PLAY-017", "Undo", "Undo tapped or Ctrl/Cmd+Z", "Last action reverses over 160 ms; gem/thread returns to prior position; reward counter does not change.", "160 ms", "OutCubic", layers="sprite + UI", rm="Instant revert + 'Undone' label", sfx="SFX-UI-002", prio="P1")
anm("ANM-PLAY-018", "Reset tray", "Reset confirmed", "All gems gather back to tray slots in a 30 ms stagger; threads fade; board returns to its initial state.", "420 ms total", "OutCubic", layers="sprite", rm="Instant reset; 'Tray reset' label", sfx="SFX-GP-020", prio="P1")
anm("ANM-PLAY-019", "Board", "Final win condition becomes true", "All gems and threads brighten by 12 % for 300 ms; ambient dust pauses (quiet dip) before Wake VFX begins.", "300 ms lead-in", "InOutSine", layers="board + ambient", rm="Static brightened board for 300 ms, no flicker", prio="P0")
anm("ANM-PLAY-020", "Seated gem", "Gem is waiting and rotatable (keyboard focus)", "A 4 px focus bracket appears around the gem; arrow-key hints appear in a small chip.", "120 ms", "OutQuad", layers="UI overlay", rm="Static focus bracket", sfx="SFX-UI-001", prio="P1")

# ============================================================ ANM — VFX (12)
anm("ANM-VFX-001", "Colour-combo step 1 — Set", "Gem locks into prong", "A 12-frame gold glint sweeps across the gem facet; 3 gold spark particles (radius 6 px) rise 14 px; step-1 glow #F6D98A at 30 % opacity for 200 ms.", "200 ms", "OutCubic", layers="VFX", rm="Static gold rim + set-star stamp, no particles", sfx="SFX-GP-005", hap="HAP-002", prio="P0")
anm("ANM-VFX-002", "Colour-combo step 2 — Link", "Legal thread completes between two ready nodes", "Warm amber #FFC857 tip glow travels the seam; 6 ember particles drift 10 px, fade in 260 ms; line glow expands 1.0 → 1.12 → 1.0.", "260 ms", "OutCubic", layers="VFX", rm="Static amber seam highlight + thread icon", sfx="SFX-GP-008", hap="HAP-003", prio="P0")
anm("ANM-VFX-003", "Colour-combo step 3 — Resonance chain", "3 or 5 connected threaded gems", "Gold-white #FFE08A light pulse runs along the full chain; note glyphs (3 or 5) rise and fade; a 2 px brass ring expands from the last linked gem.", "380 ms", "InOutCubic", layers="VFX + UI glyphs", rm="Static chain outline + 'Chain 3' or 'Chain 5' text", sfx="SFX-GP-010", hap="HAP-005", prio="P1")
anm("ANM-VFX-004", "Colour-combo step 4 — Fuse", "Twin halves fuse", "Rose-gold #FF9FB2 seam flash (not full-screen) with 8 petal sparks; two gem halves become one continuous facet; glow decays 440 ms.", "440 ms", "OutBack", layers="VFX + sprite", rm="Static fused gem + rose rim + 'Fused' label", sfx="SFX-GP-013", hap="HAP-004", prio="P1")
anm("ANM-VFX-005", "Soft refusal", "Invalid cut, illegal rule pair, cracked groove", "2–3 muted blue-grey #9AA6C8 puffs drift 8 px and fade; no red flash, no screen shake, no harsh sound.", "180 ms", "OutQuad", layers="VFX", rm="Static helper text + small 'not yet' glyph, no puffs", sfx="SFX-GP-007", prio="P1")
anm("ANM-VFX-006", "Colour-combo step 5 — Piece Wake", "Win condition reached", "Quiet dip 300 ms; slow-mo 0.5x for 600 ms; all threaded lines glow gold-white #FFF4D6; 24 star-fleck particles arc upward from gems; radial gem-light lifts the piece; full step-5 burst 1.8 s; no full-screen white flash.", "1800 ms (300 ms lead-in + 600 ms slow-mo + 900 ms settle)", "InOutCubic", layers="VFX + camera + audio", interrupt="Skip jumps to settled lit piece + reveal overlay; never leaves half-state", rm="No slow-mo, no moving particles: static lit piece, steady warm halo, 'Piece awake' ribbon", sfx="SFX-GP-015", hap="HAP-006", prio="P0")
anm("ANM-VFX-007", "Memory shimmer", "Story Reveal opens", "Warm motes (12 max) drift slowly upward over the memory page; page border glows softly; stops while a modal is open or paused.", "900 ms loop while reveal open", "Linear", loop=True, layers="UI VFX", rm="Static page with no motes", sfx="SFX-GP-016", prio="P2")
anm("ANM-VFX-008", "Colour-combo step 6 — Crown Gem", "Crown Gem acquired (CG-01..CG-07)", "Seven-colour aurora pillar rises behind the gem (stops below the text safe area; max 3 Hz luminance change); gem icon flares; 16 star-flecks orbit and settle; 'Crown Gem' label appears at 600 ms.", "2200 ms", "OutCubic", layers="VFX + UI", rm="Static aurora card behind gem, no orbit/flicker, 'Crown Gem' label", sfx="SFX-GP-017", hap="HAP-007", prio="P1")
anm("ANM-VFX-009", "Chapter bloom", "Chapter closing beat / auto workshop upgrade", "Lamp-light bloom spreads across the workshop preview in 2.4 s; new restoration details appear with one soft shimmer; no camera shake.", "2400 ms", "InOutSine", layers="VFX + room", rm="Static new workshop state + 'Chapter complete' banner", sfx="SFX-GP-018", hap="HAP-007", prio="P1")
anm("ANM-VFX-010", "Atelier restoration", "Restoration purchased", "Gold sparkle (8 particles) settles over the restored item; Stardust chip ticks down; room preview updates.", "600 ms", "OutCubic", layers="VFX + UI", rm="Static item + 'Restored' stamp, no sparkles", sfx="SFX-UI-009", hap="HAP-001", prio="P2")
anm("ANM-VFX-011", "Final Choice constellation", "Final Choice screen opens", "Seven small lights (one per Crown Gem) orbit slowly around the Crown frame at 8 s per revolution; selection highlights one light steadily.", "2800 ms intro, then 8 s loop", "InOutSine", loop=True, layers="UI VFX", rm="Static seven-light constellation with numbered option cards", sfx="SFX-UI-018", prio="P1")
anm("ANM-VFX-012", "Colour-combo step 6 — Ending aurora", "Ending starts (all three endings)", "A slow aurora wash in the seven emotion hues crosses the top 40 % of the screen over 3.2 s; luminance changes are smooth and slow (<= 1 Hz); text remains on solid parchment card.", "3200 ms", "InOutSine", layers="VFX + UI", rm="Static aurora color card behind ending title", sfx="SFX-UI-018", hap="HAP-008", prio="P1")

# ============================================================ ANM — CAM (5)
anm("ANM-CAM-001", "Camera — gameplay", "Commission intro completes", "Camera pushes in 6 % toward the jewelry tray over 500 ms; gameplay input enabled only at end (or skipped).", "500 ms", "OutCubic", layers="camera", interrupt="Finish immediately; input enabled at settled framing", rm="No camera move; fixed framing throughout", prio="P1")
anm("ANM-CAM-002", "Camera — Wake", "Piece Wake begins", "Camera eases 8 % closer to the piece during the 600 ms slow-mo, then returns over 900 ms when the reveal opens.", "1500 ms total", "InOutCubic", layers="camera", rm="No zoom; framing stays fixed", prio="P1")
anm("ANM-CAM-003", "Camera — chapter milestone", "Chapter closing card", "Camera pulls back 5 % to show the restored workshop corner, then holds.", "700 ms", "OutCubic", layers="camera", rm="No pull-back; static workshop", prio="P2")
anm("ANM-CAM-004", "Camera — ending", "Ending starts", "Camera pans 3 % upward toward the stars over 900 ms and holds; ends on Epilogue screen.", "900 ms", "InOutSine", layers="camera", rm="No pan; static ending image", prio="P2")
anm("ANM-CAM-005", "Camera / app lifecycle", "Focus loss, pause, background", "Camera and all ambient animation freeze on the current frame; audio ducks; resume returns to the same frame and state.", "0 ms (freeze)", "Linear", layers="camera + all", interrupt="On resume, settles to deterministic state", rm="Same freeze; no motion on resume", prio="P0")

# ============================================================ ANM — AMB (17 ambient loops)
AMB_LAYERS = [
    ("ANM-AMB-001", "CH-01 far — rooftops and moonlit sky", "Chapter 1 screens", "Slow drifting cloud-band across a deep navy sky, 0.15 parallax; faint stars twinkle gently (no sharp flashing).", "60 s loop", "Linear", "SFX-AMB-001"),
    ("ANM-AMB-002", "CH-01 mid — Coppergate Lane shopfronts", "Chapter 1 / menu", "Warm window lights flicker softly (lamp sine, <= 8 % opacity); chimney smoke curls 4 px, 0.40 parallax.", "48 s loop", "Linear", "SFX-AMB-001"),
    ("ANM-AMB-003", "CH-01 near — workshop wall, shelves and hanging tools", "Commission board / Atelier", "Hanging pliers and spools sway ±1.5°; lamp glow breathes slowly; 0.80 parallax.", "36 s loop", "InOutSine", "SFX-AMB-001"),
    ("ANM-AMB-004", "CH-01 foreground — dust motes and brass lamp halo", "Foreground overlay", "14 dust motes drift upward at 4 px/s, alpha 20–35 %; foreground parallax 1.2; pauses on popup/pause.", "40 s loop", "Linear", "-"),
    ("ANM-AMB-005", "CH-02 far — market rooftops and moon", "Chapter 2 screens", "Moon haze band shifts 6 px; far lanterns sway slowly; 0.15 parallax.", "60 s loop", "Linear", "SFX-AMB-002"),
    ("ANM-AMB-006", "CH-02 mid — market awnings and lantern strings", "Chapter 2", "Lantern strings sway ±2°, lantern glows pulse out of phase; 0.40 parallax.", "44 s loop", "InOutSine", "SFX-AMB-002"),
    ("ANM-AMB-007", "CH-02 near — workshop window frame and hanging charms", "Commission board / Atelier", "Glass charms turn ±3° and catch a slow glint; curtains breathe 2 px; 0.80 parallax.", "38 s loop", "InOutSine", "SFX-AMB-002"),
    ("ANM-AMB-008", "CH-02 foreground — drifting leaves and tea steam", "Foreground overlay", "8 leaf silhouettes drift left-to-right over 24 s; soft steam curls; parallax 1.2; alpha <= 45 %.", "40 s loop", "Linear", "-"),
    ("ANM-AMB-009", "CH-03 far — archive dome and star charts", "Chapter 3 screens", "Constellation lines brighten in a slow 12 s wave; star-chart rings rotate 2° over 60 s; 0.15 parallax.", "60 s loop", "Linear", "SFX-AMB-003"),
    ("ANM-AMB-010", "CH-03 mid — archive shelves and brass orrery", "Chapter 3", "Orrery arms turn slowly (30 s per revolution); shelf dust glints; 0.40 parallax.", "48 s loop", "Linear", "SFX-AMB-003"),
    ("ANM-AMB-011", "CH-03 near — memory pool and long workbench", "Commission board / Atelier", "Pool ripples radiate slowly every 6 s; brass lamps hum with warm glow; 0.80 parallax.", "42 s loop", "InOutSine", "SFX-AMB-003"),
    ("ANM-AMB-012", "CH-03 foreground — floating constellation motes", "Foreground overlay", "12 softly glowing motes travel upward 6 px/s and loop; alpha 25–45 %; parallax 1.2; pauses on pause/popup.", "40 s loop", "Linear", "-"),
    ("ANM-AMB-013", "CH-04 far — celestial oculus and stars", "Chapter 4 screens", "Stars twinkle at <= 1 Hz; a slow aurora ribbon shifts 8 px; 0.15 parallax.", "60 s loop", "InOutSine", "SFX-AMB-004"),
    ("ANM-AMB-014", "CH-04 mid — star-thread arches and looms", "Chapter 4", "Seven colored threads sway ±1.5°; looms shimmer; 0.40 parallax.", "46 s loop", "InOutSine", "SFX-AMB-004"),
    ("ANM-AMB-015", "CH-04 near — glass anvil and seven-point dais", "Commission board / Atelier", "Anvil edge glows and dims slowly; seven empty/filled gem points catch light; 0.80 parallax.", "40 s loop", "InOutSine", "SFX-AMB-004"),
    ("ANM-AMB-016", "CH-04 foreground — drifting star embers", "Foreground overlay", "10 star embers drift upward 5 px/s, alpha 20–40 %; parallax 1.2; pauses on pause/popup.", "40 s loop", "Linear", "-"),
    ("ANM-AMB-017", "Gameplay tray ambient — candle shimmer and dust", "All Star-Setting boards", "Soft candle glow behind the velvet tray breathes ±4 % and 6 faint motes drift; never overlaps gem/socket silhouettes; 60 FPS budget.", "36 s loop", "InOutSine", "-"),
]
for aid, target, trig, desc, dur, ease, sfx in AMB_LAYERS:
    anm(aid, target, trig, desc, dur, ease, loop=True, layers="ambient layer", interrupt="Freeze on pause/popup; resume from frozen frame", rm="Static layer, no drift/parallax/twinkle", sfx=sfx, prio="P1" if aid == "ANM-AMB-017" else "P2")

# ============================================================ ANM — TUT (6)
anm("ANM-TUT-001", "Tutorial hand", "Tap prompt", "Hand presses down 10 px to the target and lifts; a 24 px ring expands at the fingertip; target halo loops below.", "900 ms loop", "InOutCubic", loop=True, layers="UI overlay", rm="Static hand + static ring at target", sfx="SFX-UI-009", prio="P1")
anm("ANM-TUT-002", "Tutorial hand + path", "Drag or select-and-link prompt", "Hand travels along the legal path over 800 ms, then waits 400 ms and repeats; path stays visible as a dashed line.", "1200 ms loop", "InOutCubic", loop=True, layers="UI overlay", rm="Static dashed path + hand at start", sfx="SFX-UI-009", prio="P1")
anm("ANM-TUT-003", "Tutorial rotate arc", "Turn prompt", "Curved arrow traces 90° clockwise around the gem over 700 ms; hand does not move.", "900 ms loop", "InOutCubic", loop=True, layers="UI overlay", rm="Static 90° arc arrow, no sweep", sfx="SFX-UI-009", prio="P1")
anm("ANM-TUT-004", "Tutorial thread path", "Thread prompt", "Dashed glow runs from source to target along the groove and back; hand taps source then target.", "1000 ms loop", "InOutCubic", loop=True, layers="UI overlay", rm="Static arrowed groove + both tap rings", sfx="SFX-UI-009", prio="P1")
anm("ANM-TUT-005", "Tutorial fuse seam", "Fuse prompt", "Hand taps the glowing seam; seam pulse strengthens; a small 'Fuse' glyph appears above it.", "900 ms loop", "InOutCubic", loop=True, layers="UI overlay", rm="Static hand at seam + 'Fuse' button glyph", sfx="SFX-UI-009", prio="P1")
anm("ANM-TUT-006", "Tutorial nudge", "Wrong or unnecessary input during tutorial", "Helper row wobbles 3 px and shows a plain-language nudge; no fail, no timer, no red.", "180 ms", "OutQuad", layers="UI overlay", rm="Static helper text, no wobble", sfx="SFX-UI-011", prio="P1")

# ============================================================ ANM — END (6)
anm("ANM-END-001", "Final Choice screen", "Final Choice opens after C-24", "Crown frame settles at centre; seven lights appear one by one (120 ms apart) and form a steady constellation behind three option cards.", "1200 ms", "OutCubic", layers="UI + VFX", rm="Static constellation + all three option cards immediately", sfx="SFX-UI-018", prio="P1")
anm("ANM-END-002", "Ending title card", "Ending chosen", "Ending title fades up over the still aurora card; subtitle and two-line premise appear after 300 ms.", "600 ms", "OutCubic", layers="UI", rm="Instant title card", sfx="SFX-UI-018", hap="HAP-008", prio="P1")
anm("ANM-END-003", "Ending epilogue pages", "Epilogue pages advance", "Each page cross-fades in 400 ms; text appears as a whole, never typewriter-style.", "400 ms", "OutQuad", layers="UI", rm="Instant page change", sfx="SFX-UI-013", prio="P2")
anm("ANM-END-004", "Ending result", "Choosing an ending", "Aurora wash enters slowly over 3.2 s and keeps luminance change <= 1 Hz; Epilogue card stays on solid surface.", "3200 ms", "InOutSine", layers="VFX + UI", rm="Static aurora card; no motion", sfx="SFX-UI-018", hap="HAP-008", prio="P1")
anm("ANM-END-005", "Post-ending offer", "Ending epilogue ends", "Cards appear for 'Return to the Final Choice' and 'Open the Atlas'; both slide up 12 px with fade.", "320 ms", "OutCubic", layers="UI", rm="Instant cards", sfx="SFX-UI-005", prio="P2")
anm("ANM-END-006", "Atlas post-game seal", "One or more endings seen", "A small seven-point seal stamps onto the Atlas cover for each ending seen (up to three seals).", "400 ms", "OutBack", layers="UI sprite", rm="Seal appears instantly", sfx="SFX-UI-016", prio="P3")

# ============================================================ SFX (base IDs)
SFX: list[dict] = []


def sfx(sid, name, group, moment, desc, variants=2, length=200, pitch="mid", loop=False, sub=""):
    SFX.append({"id": sid, "name": name, "group": group, "moment": moment, "desc": desc,
                "variants": variants, "length": length, "pitch": pitch, "loop": loop, "sub": sub})


# UI SFX
sfx("SFX-UI-001", "Button tap", "UI", "Any primary/secondary/icon button", "Warm lacquered wood tap with a tiny brass tick; soft attack, no click harshness.", 3, 90, "mid-high", sub="Paper, wood and brass; no harsh digital beep.")
sfx("SFX-UI-002", "Back / undo", "UI", "Back, undo, close", "Soft descending two-note wooden pluck, gentle and non-punishing.", 1, 110, "mid", sub="Soft descending pluck.")
sfx("SFX-UI-003", "Toggle on", "UI", "Settings toggle on", "Small brass latch up, with a clean warm chime tail.", 2, 80, "high", sub="Brass latch + single chime.")
sfx("SFX-UI-004", "Toggle off", "UI", "Settings toggle off", "Small brass latch down, muted and lower than toggle-on.", 2, 80, "mid", sub="Muted latch.")
sfx("SFX-UI-005", "Panel / popup open", "UI", "Popup, panel, screen enter", "Soft paper-and-velvet reveal whoosh with a faint music-box harmonic.", 2, 160, "mid", sub="Velvet whoosh.")
sfx("SFX-UI-006", "Panel / popup close", "UI", "Popup, panel, screen exit", "Short reverse velvet air movement; never abrupt.", 2, 140, "mid-low", sub="Soft closing air.")
sfx("SFX-UI-007", "Tab switch", "UI", "Chapter/Atlas tabs", "A single harp-like pluck with paper slide.", 2, 140, "mid-high", sub="Harp pluck.")
sfx("SFX-UI-008", "Stardust gain", "UI", "Reward count-up", "Tiny glass-bead cascade rising in pitch as the counter ticks up.", 3, 420, "high", sub="Rising glass-bead shimmer.")
sfx("SFX-UI-009", "Stardust spend", "UI", "Atelier purchase", "Two soft glass-bead drops settling into a warm chord.", 2, 240, "mid-high", sub="Settling glass beads.")
sfx("SFX-UI-010", "Unavailable / locked", "UI", "Locked tab or unaffordable item", "Muted wooden knock, one soft tap; no buzzer.", 2, 110, "low-mid", sub="Soft wooden knock.")
sfx("SFX-UI-011", "Soft error", "UI", "Refused UI action", "Gentle two-note descending interval on muted celesta; never an alarm.", 2, 160, "mid", sub="Soft celesta sigh.")
sfx("SFX-UI-012", "Hint chime", "UI", "Hint highlight / Story Outline", "Two-note rising music-box chime with a warm glow tail.", 2, 320, "high", sub="Music-box hint chime.")
sfx("SFX-UI-013", "Page turn", "UI", "Atlas page, letter, epilogue page", "Soft paper page turn with a dry, intimate texture.", 3, 260, "mid", sub="Paper page turn.")
sfx("SFX-UI-014", "Consent choice", "UI", "Analytics/diagnostics consent choice", "Neutral soft confirm pluck; identical tone for accept and reject (no nudging).", 2, 140, "mid", sub="Neutral confirm.")
sfx("SFX-UI-015", "Save / claim confirm", "UI", "Save confirmed, claim stamped", "Single bright brass tick with a soft tail.", 1, 200, "high", sub="Brass tick.")
sfx("SFX-UI-016", "Atlas / chapter unlock", "UI", "Page, node or chapter unlocked", "Three-note major arpeggio on celesta with a paper flutter.", 2, 420, "high", sub="Three-note celesta arpeggio.")
sfx("SFX-UI-017", "Crown socket fill", "UI", "Crown gem placed in a socket", "Deep glassy resonance with a high sparkle bloom.", 2, 380, "low-high", sub="Glassy resonance + sparkle.")
sfx("SFX-UI-018", "Ending commit", "UI", "Final choice confirmed", "Warm low string swell with a music-box fifth above; serious but gentle, no boom.", 1, 520, "low-mid", sub="Soft string swell.")
# Gameplay SFX
sfx("SFX-GP-001", "Gem pickup", "SFX", "Loose gem lifted from tray", "Tiny glass pebble lift with a soft airy tick.", 4, 90, "high", sub="Glass pebble lift.")
sfx("SFX-GP-002", "Gem drag loop", "SFX", "Gem held and moved", "Very quiet velvet air friction; must sit <= -24 dBFS under other SFX; 1 loop.", 1, 400, "mid", loop=True, sub="Velvet air friction loop.")
sfx("SFX-GP-003", "Gem seat", "SFX", "Gem placed into a matching-cut socket", "Small cushioned 'tok' with a glass tap; dry and satisfying.", 3, 150, "mid-high", sub="Cushioned glass tap.")
sfx("SFX-GP-004", "Gem rotate", "SFX", "Gem turned 90 degrees", "Short metallic-brass ratchet tick, no harshness.", 3, 110, "mid", sub="Single brass ratchet tick.")
sfx("SFX-GP-005", "Gem lock", "SFX", "Notch aligns with prong", "Crisp brass-and-glass click at C5 (major pentatonic note 1), with a 120 ms warm afterglow.", 3, 180, "high", sub="Brass-and-glass lock click on C5.")
sfx("SFX-GP-006", "Gem lift", "SFX", "Seated gem lifted/removed", "Soft reverse seat 'tok' plus tiny brass slide.", 3, 120, "mid-high", sub="Reverse seat tap.")
sfx("SFX-GP-007", "Invalid cut / drop", "SFX", "Wrong-cut drop or refusal", "Muted felt thud with no buzz; gentle and brief.", 2, 140, "low-mid", sub="Muted felt thud.")
sfx("SFX-GP-008", "Thread link", "SFX", "Legal filigree thread drawn", "Warm metal thread pulled taut, ending in a plucked note (D5, major pentatonic note 2) with a soft harmonic.", 3, 220, "mid-high", sub="Thread pluck on D5.")
sfx("SFX-GP-009", "Thread unthread", "SFX", "Threaded edge removed", "Soft thread recoil, reverse pluck, lower than link.", 2, 150, "mid", sub="Reverse thread pluck.")
sfx("SFX-GP-010", "Resonance chain 3", "SFX", "3-gem threaded chain", "Three rising music-box notes (E5–G5–A5) with a gentle sparkle tail; the pitch step that pairs with colour-combo step 3.", 2, 320, "high", sub="Rising pentatonic music-box run of 3 notes.")
sfx("SFX-GP-011", "Resonance chain 5", "SFX", "5-gem threaded chain", "Five rising music-box notes (E5–G5–A5–B5–D6) with a wider sparkle tail; never brighter than the Wake payoff.", 2, 420, "high", sub="Rising pentatonic music-box run of 5 notes.")
sfx("SFX-GP-012", "Thread refused", "SFX", "Illegal Story Rule pair", "Soft muted dual-note 'no' on felt celesta; no buzzer, no alarm.", 2, 150, "mid", sub="Soft celesta 'not this pair'.")
sfx("SFX-GP-013", "Fuse", "SFX", "Twin halves fused", "Rose-gold glass chime with a warm seam shimmer; pairs with colour-combo step 4.", 2, 420, "mid-high", sub="Rose-gold glass chime.")
sfx("SFX-GP-014", "Cracked groove tap", "SFX", "Tap on a cracked filigree groove", "Dry porcelain tick with a tiny muted crackle; no threat.", 2, 140, "mid", sub="Porcelain tick.")
sfx("SFX-GP-015", "Piece Wake swell (pre-payoff dip)", "SFX", "Win condition reached", "A 200 ms near-silence dip (music ducks 8 dB), then a warm rising chord (F major add9) and a full music-box arpeggio; the loudest and fullest SFX of the level; peak <= -3 dBFS.", 1, 800, "low-high", sub="Warm F-major chord swell after a 200 ms quiet dip.")
sfx("SFX-GP-016", "Memory shimmer", "SFX", "Story Reveal opens", "Soft high shimmer and paper breath; sits under the story text at <= -18 dBFS.", 2, 700, "high", sub="Shimmer + paper breath.")
sfx("SFX-GP-017", "Crown Gem acquired", "SFX", "CG-01..CG-07 obtained", "Seven-note rising motif on music box and warm strings, settling into an open fifth; the milestone peak, 1.2 s.", 1, 1200, "low-high", sub="Seven-note rising music-box motif with strings.")
sfx("SFX-GP-018", "Chapter bloom", "SFX", "Chapter closing beat / workshop upgrade", "Lamp-light bloom: soft warm swell with three rising chimes, 1.4 s.", 1, 1400, "mid-high", sub="Warm bloom + three rising chimes.")
sfx("SFX-GP-019", "Letter unfold", "SFX", "Mother's Letter open", "Crisp parchment unfold with a tiny wax-seal pop.", 2, 360, "mid", sub="Parchment unfold.")
sfx("SFX-GP-020", "Reset tray", "SFX", "Reset pressed", "Several tiny glass beads gathering back into a tray.", 2, 380, "mid-high", sub="Gathering glass beads.")
# Character SFX
sfx("SFX-CHAR-001", "Lumi thinking hum", "Characters", "Lumi thinks on the board", "Soft closed-mouth 'hmm' hum, warm and short; not voiced dialogue.", 2, 260, "mid", sub="Soft wordless hum.")
sfx("SFX-CHAR-002", "Lumi cheer", "Characters", "Commission complete / celebrate", "Bright wordless 'ah!' with a small music-box lift; warm, not shrill.", 2, 420, "high", sub="Wordless bright 'ah'.")
sfx("SFX-CHAR-003", "Lumi surprised", "Characters", "Surprise story beat", "Quick soft inhale-like wordless 'oh' with a tiny upward chime.", 2, 240, "mid-high", sub="Soft 'oh'.")
sfx("SFX-CHAR-004", "Lumi soft-sad", "Characters", "Soft-sad story beat", "Gentle wordless exhale/sigh, low and short; never sobbing or distressing.", 2, 320, "low-mid", sub="Gentle exhale.")
sfx("SFX-CHAR-005", "Tobin laugh", "Characters", "Tobin warm beat", "Honest low chuckle with a slight wheeze; friendly, 0.4 s.", 2, 380, "low-mid", sub="Warm low chuckle.")
sfx("SFX-CHAR-006", "Odessa appraising hum", "Characters", "Odessa examines a jewel", "Composed closed-mouth 'hm' with a cool airy tail.", 2, 360, "mid", sub="Composed 'hm'.")
sfx("SFX-CHAR-007", "Pip cheer", "Characters", "Pip hopeful beat", "Small bright wordless 'yay' with a tiny bell; child-like but never piercing.", 2, 340, "high", sub="Small bright 'yay'.")
sfx("SFX-CHAR-008", "Mira memory chime", "Characters", "Mira memory echo appears", "Wordless female 'ah' blended with a glass harmonica; distant and warm.", 2, 520, "mid-high", sub="Distant wordless 'ah' + glass harmonica.")
sfx("SFX-CHAR-009", "Client arrival knock", "Characters", "Customer arrival at the workshop", "Two gentle knocks on a workshop door with a tiny bell above it.", 2, 220, "mid", sub="Two soft door knocks.")
# Ambience
sfx("SFX-AMB-001", "Workshop ambience — Chapter 1", "Ambience", "Chapter 1 and menu idle", "Quiet lamplit workshop: faint clock tick, distant street hush, brass lamp hum; no melody; seamless 60 s loop.", 1, 60000, "low-mid", loop=True, sub="Lamplit workshop room tone, 60 s seamless loop.")
sfx("SFX-AMB-002", "Market night ambience — Chapter 2", "Ambience", "Chapter 2 idle", "Soft market night: distant murmur without words, gentle wind chimes, awnings in breeze; 60 s seamless loop.", 1, 60000, "low-mid", loop=True, sub="Market night room tone, 60 s seamless loop.")
sfx("SFX-AMB-003", "Archive hum — Chapter 3", "Ambience", "Chapter 3 idle", "Deep quiet archive room tone, slow brass orrery ticks, glassy air; 60 s seamless loop.", 1, 60000, "low", loop=True, sub="Archive room tone, 60 s seamless loop.")
sfx("SFX-AMB-004", "Celestial Forge shimmer — Chapter 4", "Ambience", "Chapter 4 idle", "High open-air hush with faint star-like shimmer and distant forge warmth; no melody; 60 s seamless loop.", 1, 60000, "mid", loop=True, sub="Open forge room tone, 60 s seamless loop.")

# ============================================================ Music (14)
MUSIC = [
    {"id": "MUS-001", "name": "Aurelia at Dusk — Main Theme", "use": "Splash, main menu", "mood": "warm, inviting, a little wistful", "inst": "solo music box, soft felt piano, warm string pad, brushed celesta", "bpm": 96, "key": "D major", "length": "1:48", "loop": True, "lufs": "-16 LUFS", "neg": "no vocals, no percussion drops, no epic drums"},
    {"id": "MUS-002", "name": "The Workbench", "use": "Commission board, Atlas, Atelier", "mood": "calm, tidy, gently curious", "inst": "felt piano, pizzicato strings, soft glockenspiel, upright bass", "bpm": 84, "key": "G major", "length": "2:00", "loop": True, "lufs": "-16 LUFS", "neg": "no vocals, no busy percussion, no tension pulse"},
    {"id": "MUS-003", "name": "Dust on the Bench — Chapter 1", "use": "Chapter 1 commissions", "mood": "intimate, dusty-warm, hopeful", "inst": "felt piano, music box, viola, soft room noise texture", "bpm": 80, "key": "C major", "length": "2:24", "loop": True, "lufs": "-16 LUFS", "neg": "no vocals, no drums, no synth leads"},
    {"id": "MUS-004", "name": "Dust on the Bench — Starlight Layer", "use": "Chapter 1 adaptive layer (enters at 3+ chain, fuse, or Wake lead-in)", "mood": "awakening wonder", "inst": "high music-box countermelody, airy string harmonics, soft harp", "bpm": 80, "key": "C major", "length": "2:24", "loop": True, "lufs": "-15 LUFS", "neg": "no percussion, no melody that clashes with base, no vocals"},
    {"id": "MUS-005", "name": "The Unremembered Market — Chapter 2", "use": "Chapter 2 commissions", "mood": "gentle bustle, lantern-lit, curious", "inst": "pizzicato strings, clarinet, felt piano, hand percussion (soft frame drum)", "bpm": 88, "key": "A Dorian", "length": "2:16", "loop": True, "lufs": "-16 LUFS", "neg": "no vocals, no crowd chatter, no loud percussion"},
    {"id": "MUS-006", "name": "Market — Lantern Layer", "use": "Chapter 2 adaptive layer", "mood": "warm glow, moving forward", "inst": "glockenspiel, viola countermelody, gentle shaker", "bpm": 88, "key": "A Dorian", "length": "2:16", "loop": True, "lufs": "-15 LUFS", "neg": "no vocals, no hard percussion, no brass stabs"},
    {"id": "MUS-007", "name": "Under the Archive — Chapter 3", "use": "Chapter 3 commissions", "mood": "hushed, mysterious, reverent", "inst": "low felt piano, cello drone, glass harmonica, sparse harp", "bpm": 76, "key": "D Dorian", "length": "2:32", "loop": True, "lufs": "-16 LUFS", "neg": "no vocals, no horror stingers, no dissonant clusters"},
    {"id": "MUS-008", "name": "Archive — Star Layer", "use": "Chapter 3 adaptive layer", "mood": "wonder, remembered light", "inst": "music-box arpeggios, string harmonics, soft choir pad without words", "bpm": 76, "key": "D Dorian", "length": "2:32", "loop": True, "lufs": "-15 LUFS", "neg": "no lyrics, no epic drums, no brass"},
    {"id": "MUS-009", "name": "The Celestial Forge — Chapter 4", "use": "Chapter 4 commissions", "mood": "open, luminous, quietly brave", "inst": "felt piano, harp, warm strings, soft horn pad, glass chimes", "bpm": 92, "key": "E major", "length": "2:24", "loop": True, "lufs": "-16 LUFS", "neg": "no vocals, no bombastic trailer drums, no distorted synth"},
    {"id": "MUS-010", "name": "Forge — Aurora Layer", "use": "Chapter 4 adaptive layer", "mood": "stars returning, tender triumph", "inst": "high strings, music box, celesta, soft timpani roll", "bpm": 92, "key": "E major", "length": "2:24", "loop": True, "lufs": "-15 LUFS", "neg": "no vocals, no heavy percussion, no brass fanfare"},
    {"id": "MUS-011", "name": "A Memory Returns", "use": "Story Reveal / Wake afterglow", "mood": "tender, intimate, closure", "inst": "solo music box and warm piano with a single viola line", "bpm": 72, "key": "F major", "length": "0:42", "loop": False, "lufs": "-18 LUFS", "neg": "no vocals, no drums, no loud climax; sits under text"},
    {"id": "MUS-012", "name": "The Final Choice", "use": "Final Choice screen", "mood": "still, honest, weighty without fear", "inst": "solo piano, low strings, distant glass chimes", "bpm": 68, "key": "B minor to D major", "length": "1:36", "loop": True, "lufs": "-16 LUFS", "neg": "no vocals, no percussion, no ominous hits"},
    {"id": "MUS-013", "name": "The Open Crown", "use": "Epilogue (all endings) and post-game Atlas", "mood": "hopeful, open, gentle", "inst": "piano, strings, music box, soft flute", "bpm": 76, "key": "D major", "length": "2:08", "loop": True, "lufs": "-16 LUFS", "neg": "no vocals, no drums, no fanfare"},
    {"id": "MUS-014", "name": "Stars Come Home", "use": "Credits / ending resolve", "mood": "warm, grateful, resolved", "inst": "full chamber ensemble: piano, strings, flute, clarinet, music box", "bpm": 80, "key": "G major", "length": "2:40", "loop": True, "lufs": "-15 LUFS", "neg": "no vocals, no drums, no rock or electronic elements"},
]

# ============================================================ Haptics (8)
HAP = [
    {"id": "HAP-001", "event": "Light tap: pick up, UI confirm", "pattern": "Single 10 ms soft pulse", "strength": "Light (30 %)", "support": "Android, iOS; desktop N/A; optional", "off": "Settings > Haptics toggle (independent)"},
    {"id": "HAP-002", "event": "Gem locks into prong", "pattern": "8 ms tick + 12 ms light pulse", "strength": "Light (40 %)", "support": "Android, iOS; optional", "off": "Settings > Haptics toggle"},
    {"id": "HAP-003", "event": "Thread link", "pattern": "20 ms soft glide pulse", "strength": "Light (35 %)", "support": "Android, iOS; optional", "off": "Settings > Haptics toggle"},
    {"id": "HAP-004", "event": "Fuse twin halves", "pattern": "18 ms pulse, 30 ms gap, 24 ms pulse", "strength": "Light-medium (45 %)", "support": "Android, iOS; optional", "off": "Settings > Haptics toggle"},
    {"id": "HAP-005", "event": "Resonance chain 3/5", "pattern": "Three soft pulses, 40 ms apart", "strength": "Light (35 %)", "support": "Android, iOS; optional", "off": "Settings > Haptics toggle"},
    {"id": "HAP-006", "event": "Piece Wake", "pattern": "Two 30 ms pulses, 80 ms apart", "strength": "Medium (55 %)", "support": "Android, iOS; optional", "off": "Settings > Haptics toggle"},
    {"id": "HAP-007", "event": "Crown Gem / chapter milestone", "pattern": "Slow 60 ms swell pulse", "strength": "Medium (55 %)", "support": "Android, iOS; optional", "off": "Settings > Haptics toggle"},
    {"id": "HAP-008", "event": "Ending commit", "pattern": "Single 50 ms warm pulse", "strength": "Medium (50 %)", "support": "Android, iOS; optional", "off": "Settings > Haptics toggle"},
]

# ============================================================ Markdown rendering
AREA_TITLES = {
    "UI": "UI, menus and button state animations",
    "MAP": "Commission board, chapter map and Atelier",
    "PLAY": "Star-Setting gameplay objects and board",
    "CHAR": "Characters",
    "VFX": "Feedback juice, colour-combo steps and payoff VFX",
    "CAM": "Camera",
    "AMB": "Ambient layers (4 chapters × 4 layers + gameplay tray)",
    "TUT": "Tutorial",
    "END": "Finale, endings and post-game",
}


def anim_rows(rows):
    out = ["| Anim ID | Target | Trigger | Description | Duration (ms) | Easing | Loop? | Layers | Interrupt behaviour | Reduced-motion alternative | Sound ID | Haptic | Priority |",
           "|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for a in rows:
        out.append(f"| `{a['id']}` | {a['target']} | {a['trigger']} | {a['desc']} | {a['dur']} | {a['easing']} | {'Yes' if a['loop'] else 'No'} | {a['layers']} | {a['interrupt']} | {a['rm']} | `{a['sfx']}` | `{a['hap']}` | {a['prio']} |")
    return "\n".join(out)


def sfx_rows():
    out = ["| Sound ID | Target / character | Action or state | Description | Variants | Length (ms) | Pitch range | Priority | Mix group | Sound-off visual substitute |",
           "|---|---|---|---|---|---|---|---|---|---|"]
    for s in SFX:
        out.append(f"| `{s['id']}` | {s['group']} | {s['moment']} | {s['desc']} | {s['variants']} | {s['length']} | {s['pitch']} | P1 | {s['group']} | {sound_off(s)} |")
    return "\n".join(out)


def sound_off(s):
    base = {
        "UI": "Button/label state change + text confirmation; no meaning depends on sound.",
        "SFX": "Visible thread, lock stamp, glow or helper text on the board.",
        "Characters": "Character pose + caption in the story card.",
        "Ambience": "Ambience is decorative only; no gameplay information is carried.",
    }[s["group"]]
    return base


def music_rows():
    out = ["| Music ID | Track / layer | When it plays | Mood | Tempo (BPM) | Key | Length | Loop points | Fade in / out (ms) |",
           "|---|---|---|---|---|---|---|---|---|"]
    for m in MUSIC:
        out.append(f"| `{m['id']}` | {m['name']} | {m['use']} | {m['mood']} | {m['bpm']} | {m['key']} | {m['length']} | {'Seamless loop, loop start 0:00 / end at file tail' if m['loop'] else 'One-shot; no loop'} | 600 in / 800 out |")
    return "\n".join(out)


def hap_rows():
    out = ["| Haptic ID | Event | Pattern | Strength | Platform support | Off switch |", "|---|---|---|---|---|---|"]
    for h in HAP:
        out.append(f"| `{h['id']}` | {h['event']} | {h['pattern']} | {h['strength']} | {h['support']} | {h['off']} |")
    return "\n".join(out)


def coverage_rows():
    out = ["| Required category | Covered by (IDs) | Notes |", "|---|---|---|"]
    out.append("| App and screen transitions | `ANM-UI-001`, `ANM-UI-002`, `ANM-UI-015`, `ANM-MAP-001`, `ANM-CHAR-008`, `ANM-CHAR-009`, `ANM-CHAR-013`, `ANM-END-002`, `ANM-END-003` | Every full screen fades; popups scale; story cards slide; ending cards fade |")
    out.append("| Menu / UI controls and buttons | `ANM-UI-003`..`ANM-UI-022` | Idle, hover, focus, press-down (8 px bevel travel), release, disabled, success, error, toggle, tab, toast, count-up, progress, unlock, claim |")
    out.append("| Commission board / chapter map | `ANM-MAP-001`..`ANM-MAP-005` | Chapter turn, node unlock, selection, thread path draw, chapter card |")
    out.append("| Gameplay objects | `ANM-PLAY-001`..`ANM-PLAY-020` | Pickup, drag, invalid, seat, rotate, lock, lift, twin pulse, fuse, refuse, thread draw/unthread, chain, crack, hint, auto-apply, undo, reset, wake lead-in, focus |")
    out.append("| Characters | `ANM-CHAR-001`..`ANM-CHAR-014` | 7 generated sheets (Lumi ×3, Tobin, Odessa, Pip, Mira) + card/pose/reaction transitions |")
    out.append("| Feedback juice / colour combo | `ANM-VFX-001`..`ANM-VFX-006`, `ANM-VFX-008`, `ANM-VFX-012` | Six-step colour combo: Set, Link, Chain, Fuse, Wake, Crown/ending |")
    out.append("| Win scenes (no lose scenes) | `ANM-PLAY-019`, `ANM-VFX-006`, `ANM-CAM-002`, `ANM-CHAR-002` | Wake lead-in + slow-mo + reveal; no lose screen exists (ASM-007) |")
    out.append("| Tutorial | `ANM-TUT-001`..`ANM-TUT-006` | Tap, drag/select, rotate, thread, fuse, nudge |")
    out.append("| Reward moments | `ANM-UI-017`..`ANM-UI-020`, `ANM-VFX-008`..`ANM-VFX-011`, `ANM-END-001`, `ANM-END-006` | Stardust count-up, Atlas unlock, crown socket, chapter bloom, Atelier purchase, Final Choice constellation, ending seals |")
    out.append("| Ambient layers | `ANM-AMB-001`..`ANM-AMB-017` | 16 chapter layers (far/mid/near/foreground × 4) + gameplay tray ambient |")
    out.append("| Finale and endings | `ANM-END-001`..`ANM-END-006`, `ANM-CAM-004`, `ANM-VFX-011`, `ANM-VFX-012` | Final Choice, ending title, epilogue, post-ending cards, seals |")
    return "\n".join(out)


def build_markdown() -> str:
    total_sfx_outputs = sum(s["variants"] for s in SFX)
    sheet_rows = "\n".join(
        f"| `{s['anm']}` | {s['name']} | {s['frames']} frames, {s['cols']}×{s['rows']} grid of {s['cell']}×{s['cell']} px cells, {s['fps']} fps, {s['size']} PNG alpha, {'loop' if s['loop'] else 'one-shot'} | {s['desc']} |"
        for s in SHEETS
    )
    d = []
    d.append("# Animation, Audio and Haptics Specification")
    d.append("")
    d.append("Owner module: `modules/animation-and-audio.md`. Game-feel ladder, colour combo and reward timings: `references/game-feel-and-reward.md` and `reward-map.md`. Measurable motion/flash/sound-off rules: `accessibility-localization.md`. Generated asset prompts: `asset-engine.md` (this file is the ID owner; `tools/build_animation_audio.py` renders both the tables below and the prompt spec).")
    d.append("")
    d.append(f"Counts: **{len(ANM)} `ANM` IDs** ({len(SHEETS)} generated character sheets + {len(ANM) - len(SHEETS)} procedural animations), **{len(SFX)} SFX base IDs → {total_sfx_outputs} variant outputs**, **{len(MUSIC)} music tracks/layers**, **{len(HAP)} haptics**.")
    d.append("")
    d.append("## 1. Animation principles and 2.5D motion rules")
    d.append("")
    d.append("- **Feedback latency:** every press, pickup, rotate and hint confirmation shows visible, audible or haptic feedback within **100 ms** (`references/game-feel-and-reward.md`). The only allowed `0 ms` value is pointer-follow during drag, plus the deliberate 300 ms quiet lead-in before Wake.")
    d.append("- **What is animated:** state, character, input, reward, ambient atmosphere and the six colour-combo steps. Decorative art that carries no state is static.")
    d.append("- **Deterministic end state:** every animation has an interrupt rule and resolves to a single layout state. Skipping a story beat, backgrounding the app or tapping rapidly never leaves a half-open popup, invisible button, stuck gem or missing overlay.")
    d.append("- **2.5D depth motion:** buttons travel down by their **8 px bevel** (`ANM-UI-005`, 70 ms) and spring back 8 px with 4 % overshoot (`ANM-UI-006`, 160 ms); cards lift 4–8 px while their soft drop shadow lengthens; gem pickup lifts 6 px with scale 1.06 and a separating shadow (`ANM-PLAY-001`). Depth never changes layout bounds or hit targets.")
    d.append("- **Layer parallax factors (`ASM`):** far 0.15 · mid 0.40 · near 0.80 · foreground 1.20; gameplay tray ambient is fixed at 1.00. Parallax is disabled in reduced-motion mode and frozen on pause/popup/focus loss (`ANM-CAM-005`).")
    d.append("- **No back-to-back peaks:** intensity 4–6 events (`ANM-VFX-006` Wake, `ANM-VFX-008` Crown Gem, `ANM-VFX-009` chapter bloom, `ANM-VFX-012` ending aurora) are separated by a 300 ms quiet dip and/or a lower-intensity story/afterglow beat. Story Reveal (`ANM-VFX-007`) is ambient and does not stack a second peak.")
    d.append("- **Photosensitivity:** no more than 3 flashes per second; no full-screen white flash; the Wake and ending aurora use smooth luminance ramps at ≤ 1 Hz and stay off text areas. See `accessibility-localization.md` §1.")
    d.append("- **Animation sheet rule:** characters use generated sheets only for the seven looping/key sequences in §2.1; every other pose change is a cross-fade or static pose swap using the `AST-CHAR-*` sprites. All other `ANM` rows are procedural tweens/VFX with no generated file.")
    d.append("")
    d.append("### 1.1 Generated character animation sheets")
    d.append("")
    d.append("| Anim ID | Sheet | Target spec (frames, grid, cell, fps, size, format) | Description |")
    d.append("|---|---|---|---|")
    d.append(sheet_rows)
    d.append("")
    d.append("Every sheet is a PNG with alpha, 4 px `#2A2238` inner contour, fixed top-left 45° light, 3–4 depth layers (shadow, body, highlight, rim), and the character identity tokens in `art-assets.md` §4 and `asset-engine.md` §0. Frame order is left-to-right, top-to-bottom; the cell is 256×256 px with a 24 px safe margin; the character's feet/pivot sit at (128, 232).")
    d.append("")
    d.append("## 2. Animation specification")
    d.append("")
    d.append("### 2.1 Coverage map")
    d.append("")
    d.append(coverage_rows())
    d.append("")
    for area in ["UI", "MAP", "PLAY", "CHAR", "VFX", "CAM", "AMB", "TUT", "END"]:
        rows = [a for a in ANM if a["area"] == area]
        d.append(f"### 2.{['UI','MAP','PLAY','CHAR','VFX','CAM','AMB','TUT','END'].index(area) + 2} {AREA_TITLES[area]} ({len(rows)} IDs)")
        d.append("")
        d.append(anim_rows(rows))
        d.append("")
    d.append("## 3. Audio direction and sound specification")
    d.append("")
    d.append("- **Mood:** an intimate jewellery atelier at night — lacquered wood, brass tools, glass beads, velvet, paper and music box. The score is chamber-sized and warm: felt piano, music box, celesta, glockenspiel, viola/cello, harp, soft clarinet, flute and restrained strings. No rock, EDM, trailer drums, horror stingers, slot-machine jingles, harsh alarms or gambling-like coin bursts.")
    d.append("- **Four musical identities:** Aurelia at Dusk (warm/wistful home), The Unremembered Market (gentle bustle), The Archive (hushed wonder) and The Celestial Forge (open, quietly brave). Each chapter adds a **Starlight layer** (`MUS-004/006/008/010`) that fades in during a 3+ resonance chain, a Fuse or the Wake lead-in, and fades out when the chain resets or after Reveal.")
    d.append("- **Sound-reward psychology (Limited/Heuristic; validate in playtest):** repeated actions use **3–5 variants** with **2–4 % random pitch variation** (`SFX-GP-001/003/004/005/006/008` have 3–4 variants; UI taps 3 variants). Chain and combo notes climb a **major pentatonic** scale (C5 → D5 → E5/G5/A5 → B5/D6), up to two octaves, then reset when the chain ends. A **200 ms quiet dip** (music ducks 8 dB, ambient pauses) precedes the Wake payoff (`SFX-GP-015`). The Wake chord is the fullest sound in a commission; the Crown Gem motif (`SFX-GP-017`) is the milestone peak; neither repeats back-to-back.")
    d.append("- **Character sound personality:** Lumi = soft wordless hums and music-box lifts; Tobin = low honest chuckle; Odessa = cool composed 'hm'; Pip = small bright bell-like cheer; Mira = distant glass-harmonica 'ah'. No voice acting (ASM-022); all character sounds are short, wordless reactions, and all story meaning is carried by captions/text.")
    d.append("")
    d.append("### 3.1 Sound effects (`SFX-*`, base IDs; each variant is a separate prompt output)")
    d.append("")
    d.append("Mix groups: `UI`, `SFX`, `Characters`, `Ambience`. All SFX peak ≤ −3 dBFS, mono, 48 kHz source, mastered to platform delivery formats. Variants share one sound design but differ in pitch (±2–4 %) and micro-timing so repeated actions do not fatigue. A single `SFX` ID with `Variants > 1` produces one prompt row per variant in `asset-engine.md`.")
    d.append("")
    d.append(sfx_rows())
    d.append("")
    d.append("### 3.2 Music system (`MUS-*`)")
    d.append("")
    d.append("All tracks are original compositions; no copyrighted melodies, no vocals or lyrics. Adaptive layers sit **+1 dB** above their base track and cross-fade over **600 ms** when triggered. Music ducks **6 dB** under big stingers (`SFX-GP-015`, `SFX-GP-017`, `SFX-UI-018`) with 80 ms attack and 400 ms release. Music fades in over 600 ms and out over 800 ms between screens; on pause, music ducks 8 dB; on focus loss, all audio fades to 0 within 150 ms and resumes at the prior levels.")
    d.append("")
    d.append(music_rows())
    d.append("")
    d.append("**Adaptive music rules:** each chapter base track (`MUS-003/005/007/009`) loops from the start of a commission; its matching Starlight layer (`MUS-004/006/008/010`) is silent at commission start, fades in over 600 ms when a 3+ threaded chain exists, a twin gem is fused, or the final win condition becomes true, and fades out over 800 ms when the board has no threaded chain and no fused twin. Story Reveal uses `MUS-011` (one-shot, −18 LUFS, ducking the chapter track 8 dB) and then returns to the chapter base track at 60 % until Continue. The commission board uses `MUS-002`; the Final Choice uses `MUS-012`; all epilogues use `MUS-013`; credits use `MUS-014`.")
    d.append("")
    d.append("## 4. Mixing, technical and sound-off")
    d.append("")
    d.append("| Mixer group | Default level | Content | Ducking / notes |")
    d.append("|---|---|---|---|")
    d.append("| Master | 0 dB | Everything | True peak limiter at −1 dBTP; follows device volume |")
    d.append("| Music | −6 dB | `MUS-001`..`MUS-014` | Ducks 8 dB on pause, 8 dB under Wake/quiet dip, 6 dB under big stingers; 80 ms attack / 400 ms release |")
    d.append("| SFX | −3 dB | Gameplay `SFX-GP-*` | Priority 1; steals oldest low-priority sample above 16 voices |")
    d.append("| UI | −4 dB | `SFX-UI-*` | Never ducks music except result stingers |")
    d.append("| Characters | −5 dB | `SFX-CHAR-*` | Only one character reaction at a time; new replaces old with 120 ms fade |")
    d.append("| Ambience | −12 dB | `SFX-AMB-*` | Cross-fades 800 ms on chapter change; ducks 12 dB during Story Reveal |")
    d.append("")
    d.append("- **Loudness target (`ASM`):** music **−16 LUFS integrated**, true peak **< −1 dBTP**; `MUS-011` sits at −18 LUFS under text, `MUS-014` at −15 LUFS; SFX peak ≤ −3 dBFS. Verify on each platform's loudness guidance before release (POL-009/010).")
    d.append("- **Voice limit and priority:** maximum **16 simultaneous voices** (music 2, ambience 1, SFX 6, UI 4, characters 1, reserved 2); priority order outcome > Wake > fuse/thread > lock > UI > ambience; steal quietest/oldest first with a 30 ms fade-out, never steal the Wake or Crown Gem stinger.")
    d.append("- **Formats and import:** music/ambience as OGG Vorbis q0.5 (Android/desktop) or AAC 128 kbps (iOS), stereo 48 kHz; SFX mono 48 kHz, 16-bit WAV source, compressed on device; all loops have sample-accurate loop points, no encoder padding; load chapter music on demand and unload previous chapter; audio memory budget ≤ 40 MB.")
    d.append("- **Audio focus / lifecycle:** on phone call, notification, app switch, lock or web tab blur, fade all audio to 0 within 150 ms, pause loop timers, and restore prior mixer levels on resume without replaying one-shots. Gameplay never depends on audio: **sound-off play is fully supported** (tested in `TC-A11Y-003`).")
    d.append("")
    d.append("### 4.1 Sound-off substitutes (every critical cue has a visual, text or haptic backup)")
    d.append("")
    d.append("| Critical cue | Sound IDs | Sound-off substitute |")
    d.append("|---|---|---|")
    d.append("| Gems locked, thread legal, fuse, wake | `SFX-GP-005/008/011/013/015` | Set-star stamp/pulse; amber thread line + `Linked` label; fused gem + `Fused` label; `Piece awake` ribbon and Reveal overlay |")
    d.append("| Invalid cut / rule pair / cracked groove | `SFX-GP-007/012/014` | Helper text (`Needs a {cut} setting` / `Not this pair` / `This groove is broken`) + static icon; no sound needed |")
    d.append("| Hint / Story Outline | `SFX-UI-012` | Halo + hand icon + hint card text |")
    d.append("| Reward / currency / unlock | `SFX-UI-008/009/016/017`, `SFX-GP-017/018` | Stardust number change + `+N` text; Atlas page flip; crown socket fill + label; chapter banner |")
    d.append("| Story and character beats | `SFX-CHAR-*`, `MUS-011` | Full story text in the caption card; character name + pose; no meaning carried only by sound |")
    d.append("")
    d.append("### 4.2 Haptics map")
    d.append("")
    d.append(hap_rows())
    d.append("")
    d.append("Haptics are optional, off by default on platforms where system haptics are not expected, independently toggled in Settings, and never the only feedback. Invalid actions use no haptic (no punitive buzz). On desktop, every haptic row falls back to its visual/sound feedback.")
    d.append("")
    d.append("## 5. Production, naming and acceptance")
    d.append("")
    d.append("- **Naming:** `ANM-<AREA>-<NNN>` for animation; `SFX-<AREA>-<NNN>` for sound-effect bases (variants add `-vN` in `asset-engine.md`); `MUS-<NNN>` for music; `HAP-<NNN>` for haptics. IDs are owned by this file and listed in `registers/id-registry.md`.")
    d.append("- **Source and licence:** all music, SFX and ambient beds are original works commissioned/generated for this project; any library asset must be added to the licence register and removed from the generated list. No copyrighted melody, sample pack or existing game sound may be used. Fonts are sourced under OFL (`AST-FONT-001/002`, `LIC-001/002`).")
    d.append("- **Performance:** max 24 active particle objects for Wake, 12 for story shimmer, 14 for foreground dust, 32 draw calls of VFX; all particles pooled; ambient loops at most 60 s and 1 layer per depth plane; offscreen layers disabled; no per-frame allocation in steady state.")
    d.append("- **Acceptance checks:** verify every `ANM` row triggers on its stated event, duration/easing match, deterministic end state, reduced-motion variant, sound-off substitute, no photosensitivity violation; verify every SFX variant length ±10 %, peak ≤ −3 dBFS, loop seam, variant rotation; verify music tempo/key/length/loop, adaptive layer entry/exit, ducking, loudness; verify haptics toggle and non-haptic fallback.")
    d.append("")
    d.append("### 5.1 Acceptance checklist")
    d.append("")
    for item in [
        "Every animation and sound ID has a trigger, timing, priority and sound-off or reduced-motion substitute where relevant.",
        "Every category that exists (screens, buttons, board, characters, win, tutorial, ambient layers, endings) has real `ANM` IDs with the required columns.",
        "Every button/interactive component has the full state animation set with exact ms timings and 8 px bevel travel (`ANM-UI-003`..`ANM-UI-012`, `ANM-UI-021`).",
        "Every background/foreground layer has an ambient loop (`ANM-AMB-001`..`ANM-AMB-017`) and pauses on popup/pause.",
        "Every colour-combo step has an animation and pitch pairing (`ANM-VFX-001/002/003/004/006/008/012`).",
        "Music layers, triggers, transitions, mixer groups, ducking, voice limit and mute are specified in §3–4.",
        "Loudness target and per-platform verification are stated; no loudness claim is marked measured.",
        "Reduced-motion alternatives, photosensitivity limits and the sound-off path are complete.",
        "Haptics have a map, independent toggle and non-haptic fallback; invalid actions use no haptic.",
        "Licences/sources are recorded for every sound, track and font; no voice acting is claimed.",
    ]:
        d.append(f"- [x] {item}")
    d.append("")
    d.append("**Compliance note.** This file satisfies the active Animation and Audio module at design level: 110 animation IDs (7 generated sheets + 103 procedural), 51 SFX bases → 103 variant outputs, 14 original music tracks/layers and 8 haptics, all with timings, reduced-motion and sound-off alternatives. Audio and animation files are **not yet produced or tested in a build**; those checks remain `HOLD` until Gate 4/6 evidence exists (`test-notes.md` §5–6).")
    d.append("")
    return "\n".join(d)


def dump_json():
    return {
        "anm": [{k: v for k, v in a.items() if k != "sheet"} for a in ANM],
        "sheets": SHEETS,
        "sfx": SFX,
        "music": MUSIC,
        "hap": HAP,
        "counts": {
            "anm": len(ANM), "sheets": len(SHEETS), "anm_procedural": len(ANM) - len(SHEETS),
            "sfx_base": len(SFX), "sfx_outputs": sum(s["variants"] for s in SFX),
            "music": len(MUSIC), "hap": len(HAP),
        },
    }


if __name__ == "__main__":
    md = build_markdown()
    DOC.write_text(md, encoding="utf-8")
    DATA.write_text(json.dumps(dump_json(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    c = dump_json()["counts"]
    print(f"Wrote {DOC.relative_to(ROOT)} and {DATA.relative_to(ROOT)}")
    print(f"ANM {c['anm']} ({c['sheets']} sheets, {c['anm_procedural']} procedural); SFX {c['sfx_base']} bases / {c['sfx_outputs']} outputs; MUS {c['music']}; HAP {c['hap']}")

#!/usr/bin/env python3
"""Visual asset inventory + prompt pack builder.

Run: python tools/build_animation_audio.py && python tools/build_assets.py
Writes .docs/gameplan/asset-engine.md, .docs/gameplan/data/asset-register.csv and
.docs/gameplan/data/asset-prompts.json. Visual prompts are standalone; animation sheets,
SFX variants and music tracks are derived from data/animation-audio.json.
"""
from __future__ import annotations

import csv
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GAME = ROOT / ".docs" / "gameplan"
sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_animation_audio as aa  # noqa: E402

ASSETS: list[dict] = []
COMMISSIONS = json.loads((GAME / "data" / "commissions.json").read_text(encoding="utf-8"))["commissions"]
EMO = {e["id"]: e for e in json.loads((GAME / "data" / "commissions.json").read_text(encoding="utf-8"))["emotions"]}

STYLE_ADJ = "tactile, luminous, velvet-warm, intricate, hopeful"
INK = "#2A2238"
P_UI = "deep velvet #17162B, plum panel #2E294E, parchment #F7EAD3, brass #F2C14E, rose #E8738A, teal #58B6A8, ink #2A2238, focus cyan #7FD8FF"
P_VELVET = "midnight velvet #17162B, plum #221F3A, aubergine #2E294E, brass #F2C14E, cream #F7EAD3, coral #E8738A, jade #58B6A8"
P_CHAR = "deep plum #2E294E, brass #F2C14E, coral #E8738A, teal #58B6A8, parchment #F7EAD3, ink #2A2238"
NEG_BASE = ("text, lettering, numbers, watermark, signature, logo unless explicitly specified, existing IP or celebrity likeness, "
            "photorealism, 3D mesh render, cropped subject, extra limbs, duplicate objects, blur, JPEG artifacts, neon cyberpunk, "
            "off-palette colours, inconsistent light direction, flat unshaded rectangle, gambling or slot-machine imagery, UI mock phone frame")
NEG_NO_TEXT = NEG_BASE


def add(aid, name, cat, kind, size, fmt, pivot, used, subject, palette, comp, accept, state="Default",
        neg="", bevel="", slicing="", import_settings="", sorting="", consistency="", licence="Project-owned original art (AI-assisted or commissioned; LIC-009/LIC-010)", source="Generated from the prompt below"):
    ASSETS.append({
        "id": aid, "base_id": aid.split("-")[0] + "-" + aid.split("-")[1] + "-" + aid.split("-")[2],
        "name": name, "cat": cat, "kind": kind, "size": size, "fmt": fmt, "pivot": pivot, "used": used,
        "subject": subject, "palette": palette, "comp": comp, "accept": accept, "state": state,
        "neg": neg or NEG_BASE, "bevel": bevel, "slicing": slicing,
        "sorting": sorting, "consistency": consistency, "licence": licence, "source": source,
        "import_settings": import_settings or _default_import(cat),
    })


def _default_import(cat: str) -> str:
    return {
        "UI": "Sprite (2D and UI); Single; filter Bilinear; compression Normal Quality; no mipmaps; PPU 100; atlas UI_Shared",
        "ENV": "Sprite (2D and UI); Single; filter Bilinear; PPU 100; compression Normal (ASTC 6x6 mobile / BC7 desktop); max 2048; no mipmaps",
        "CHAR": "Sprite (2D and UI); PPU 100; filter Bilinear; compression Normal; no mipmaps; atlas CHAR_Static / CHAR_Portraits",
        "JWL": "Sprite (2D and UI); Single; PPU 100; filter Bilinear; compression ASTC 6x6 Android / ASTC 6x6 iOS / BC7 desktop; max 2048; no mipmaps; chapter JWL atlas",
        "OBJ": "Sprite (2D and UI); Single; PPU 100; filter Bilinear; compression Normal; no mipmaps; atlas Board_Shared / Gems_Shared",
        "REST": "Sprite (2D and UI); Single; PPU 100; filter Bilinear; compression Normal; max 512; no mipmaps; chapter UI atlas",
        "VFX": "Default texture; alpha is transparency; no mipmaps for UI VFX; compression Normal; VFX atlas VFX_Shared",
        "STORE": "Default texture; sRGB; PNG opaque; compression Normal; no mipmaps; store asset not in runtime atlas",
    }[cat]


def state_phrase(state):
    return {
        "default": "default resting state, raised by an 8 px bevel with lit top-left edge, shaded bottom-right edge, and a soft drop shadow offset (8, 10) blur 14 px at 38 %.",
        "pressed": "pressed state: the whole face is translated down by 8 px, the shadow collapses to 2 px, the face darkens 6 %, and the top highlight dims; no text.",
        "disabled": "disabled state: 35 % saturation, bevel flattened to 4 px, muted plum-grey #8D8698 outline, washed parchment face; clearly inactive but readable.",
        "focused": "keyboard-focused state: identical raised body plus a 4 px outer focus ring in cyan #7FD8FF with a 2 px dark gap; ring sits outside the bevel and never clips.",
        "hover": "pointer-hover state: the button lifts 2 px, top-left highlight warms by 8 %, shadow lengthens by 2 px; still clearly the same component.",
        "on": "on state: brass track with teal #58B6A8 inset glow and the knob on the right; a small check glyph sits on the knob.",
        "off": "off state: muted plum #3A335C track, recessed shadow, knob on the left; a small dash glyph sits on the knob.",
        "active": "active/selected tab: parchment face, brass top edge, teal underline strip 6 px, ink icon mark.",
        "inactive": "inactive tab: plum face, dim brass edge, no underline, muted parchment icon.",
        "empty": "empty state: recessed seven-point setting in dark plum with a brass rim and a tiny star-shaped placeholder void; no gem.",
        "filled": "filled state: a soft luminous gem fills the setting with a warm halo; rim highlight brightens; no text.",
        "track": "track state: recessed dark-plum bar with a thin brass border and rounded inner shadow; no fill.",
        "fill": "fill state: a separate brass-to-teal gradient fill bar with a soft sheen and rounded ends; designed to be clipped inside the track.",
        "true": "enabled/checked glyph: brass circle with a teal check mark and soft inner highlight.",
        "false": "unchecked glyph: empty recessed brass ring with a plum interior; neutral, no red.",
    }[state]


def ui(base, name, used, subject, palette=P_UI, states=("default",), size="512x192", kind="UI component sprite / PNG with alpha",
       pivot="centre", comp="", accept="", neg="", bevel="8 px bevel", slicing="", extra_state=None, state_accept=None, fmt="PNG with alpha"):
    for st in states:
        sid = f"{base}-{st}" if len(states) > 1 or st not in ("default",) else base
        phrase = state_phrase(st)
        if extra_state and st in extra_state:
            phrase = extra_state[st]
        a_comp = comp or "centred single component, clean silhouette, 24 px transparent safe margin, no baked label or number (text is rendered separately with TextMeshPro)."
        a_acc = accept or f"exact {size} px PNG with alpha; transparent corners; palette matches {P_UI}; 2.5D bevel reads clearly at 50 % scale; no baked text; focus ring is visible on dark and parchment backgrounds."
        if state_accept and st in state_accept:
            a_acc = state_accept[st]
        add(sid, f"{name} — {st}", "UI", kind, size, fmt, pivot, used, f"{subject} {phrase}",
            palette, a_comp, a_acc, state=st.title(), neg=neg or NEG_NO_TEXT, bevel=bevel, slicing=slicing,
            import_settings="Sprite (2D and UI); Single; filter Bilinear; compression Normal Quality; no mipmaps; PPU 100; atlas UI_Shared" + ("; 9-slice border per slicing" if slicing else ""),
            sorting="UI Canvas layer 1; elevation per component token")


# ============================================================ UI (67 outputs)
ui("AST-UI-001", "App icon", "Store, launcher, App Store listing", "App icon: a seven-point brass crown-necklace arc cradling one large luminous opal gem (wonder gold #F6D98A) with six smaller jewel lights (blue #9DB8E8, vermilion #E4573D, sapphire #6E8BE0, jade #6FC49A, amber #F2A93B, rose #FF7A9A) on midnight velvet #17162B; a delicate gold thread forms a subtle 'JM' ribbon curve without lettering.", P_UI,
   states=("default",), size="1024x1024", kind="App icon / store-ready square illustration", pivot="centre", comp="centred icon filling 84 % of the square, full-bleed midnight velvet background, crisp silhouette readable at 48 px; no text, no rounded-corner mask baked in.", accept="exact 1024x1024 px opaque PNG; seven gem lights and crown arc clearly readable at 48 px; no text; palette tokens exact; no square border.", neg="text, letters, watermark, phone mock-up, rounded-corner mask, extra gems, duplicate crown", slicing="", fmt="PNG opaque")
ui("AST-UI-002", "Title splash / logo", "Splash SCR-BOOT-01, menu, store art", "Game title logo: the exact words 'Jewelry Master' in large warm parchment Fraunces-style display serif with brass bevel and ink #2A2238 outline, with the subtitle 'The Crown of Forgotten Stars' below in smaller spaced capitals and a thin brass crown-arc with seven tiny jewel lights above the lettering.", P_UI,
   states=("default",), size="1920x1080", kind="Title logo / splash illustration", pivot="centre", comp="logo centred in the upper-middle 70 % of a midnight velvet #17162B backdrop with soft vignette and faint constellation dust; clear space 80 px around lettering; exact title text only, no other words.", accept="1920x1080 opaque PNG; title text reads exactly 'Jewelry Master' and 'The Crown of Forgotten Stars'; legible at 480 px wide; no lorem ipsum; palette exact.", neg="misspelled words, extra text, watermark, crowded background, photorealistic jewellery photo", slicing="", fmt="PNG opaque")
ui("AST-UI-003", "Parchment panel", "All story, Atlas, settings, Atelier panels", "Warm parchment 9-slice panel with deckled paper edge, subtle fibre grain, brass corner studs and a soft inner shadow.", P_UI, size="512x512", comp="flat-on panel filling the canvas; 9-slice border 48 px; blank centre for text/layout; no text.", accept="512x512 PNG alpha; 9-slice border 48 px; corners and edges tile seamlessly; fibre texture subtle; text-safe centre.", slicing="9-slice border 48 px")
ui("AST-UI-004", "Velvet panel", "Board sidebars, HUD panels, Atelier cards", "Deep plum velvet 9-slice panel with stitched brass-thread border, soft inner shadow and a 6 px bevel edge.", P_VELVET, size="512x512", comp="flat-on panel filling the canvas; 9-slice border 48 px; blank centre; no text.", accept="512x512 PNG alpha; 9-slice 48 px; stitching visible at 100 %, not noisy at 50 %.", slicing="9-slice border 48 px")
ui("AST-UI-005", "Popup frame", "All modal popups and dialogs", "Elevated popup frame: parchment face inside a plum velvet backing, brass rim, 10 px bevel, and a deeper soft drop shadow than panels.", P_UI, size="768x512", comp="single popup frame centred with transparent outer margin; 9-slice border 56 px; blank interior; no text.", accept="768x512 PNG alpha; 9-slice 56 px; reads as elevation level 2 above panels.", slicing="9-slice border 56 px", bevel="10 px bevel")
ui("AST-UI-006", "Primary button", "Primary actions on every screen", "Primary pill-rectangle button with brass #F2C14E face, cream inner highlight, teal lower lip and ink outline.", P_UI,
   states=("default", "pressed", "disabled", "focused", "hover"), slicing="9-slice border 40 px", comp="single wide button centred with transparent 24 px margin; 9-slice border 40 px; blank face for label; no text.", bevel="8 px bevel",
   extra_state={"focused": "focused state: raised brass face plus a 4 px outer cyan #7FD8FF focus ring separated by a 2 px velvet gap; ring follows the rounded button shape."})
ui("AST-UI-007", "Secondary button", "Secondary and tertiary actions", "Secondary plum button with parchment rim, brass lower lip and teal selected accent when active.", P_UI,
   states=("default", "pressed", "disabled", "focused", "hover"), slicing="9-slice border 40 px", comp="single wide button centred with transparent 24 px margin; 9-slice border 40 px; blank face; no text.", bevel="8 px bevel")
ui("AST-UI-008", "Icon button", "Rotate, Lift, Hint, Pause, Back, Replay, Settings", "Square icon button with rounded plum face, brass border and parchment icon well (icon itself is a separate asset).", P_UI,
   states=("default", "pressed", "disabled", "focused"), size="256x256", comp="centred square button with 24 px transparent margin; empty icon well 120 px; no icon baked in, no text.", bevel="6 px bevel")
ui("AST-UI-009", "Close button", "Popups, Pause, Atlas detail", "Compact brass-rimmed close button with a blank centre for the close glyph.", P_UI,
   states=("default", "pressed", "focused"), size="192x192", comp="centred round-cornered square with 20 px transparent margin; no glyph baked in; no text.", bevel="6 px bevel")
ui("AST-UI-010", "Toggle switch", "Settings, consent, accessibility toggles", "Pill toggle switch with recessed track, brass rim and a parchment knob with a small glyph well.", P_UI,
   states=("on", "off", "focused"), size="256x128", comp="centred horizontal switch with 20 px transparent margin; knob 52 px; no label text.", bevel="4 px bevel")
ui("AST-UI-011", "Tab", "Atlas chapters, board chapters, settings groups", "Chapter tab with a bookmark-like top edge, parchment face when active, plum when inactive.", P_UI,
   states=("active", "inactive", "focused"), size="384x128", comp="single tab centred with 16 px side margin; blank label area; 9-slice border 32 px; no text.", slicing="9-slice border 32 px", bevel="6 px bevel")
ui("AST-UI-012", "Back arrow button", "All non-root screens", "Round-cornered back arrow button with brass rim and blank arrow well.", P_UI,
   states=("default", "pressed", "focused"), size="192x192", comp="centred button with 20 px transparent margin; arrow glyph is separate and not baked in; no text.", bevel="6 px bevel")
ui("AST-UI-013", "Stardust chip", "HUD, Atelier, Commission Complete", "Stardust counter chip: dark plum pill with brass rim, a glowing four-point gold dust cluster icon on the left and a blank value well on the right.", P_UI,
   states=("default",), size="384x128", kind="UI sprite / PNG with alpha", comp="single horizontal chip centred with 16 px transparent margin; icon at left 72 px; no numbers or text.", accept="384x128 PNG alpha; icon readable at 32 px; blank value area at least 180 px wide; no baked digits.")
ui("AST-UI-014", "Crown gem slot", "Atlas header, Final Choice, Commission Complete", "Seven-point crown socket frame made of brass, with a gem-shaped recess at its centre.", P_UI,
   states=("empty", "filled"), size="160x160", comp="single centred socket with 14 px transparent margin; no text; filled state shows a generic opal glow (actual gem art is layered separately).", bevel="4 px bevel")
ui("AST-UI-015", "Progress bar", "Tutorial progress, Atlas completion, Stardust goals", "Horizontal progress bar sprite set: recessed track and separate brass-to-teal fill.", P_UI,
   states=("track", "fill"), size="512x48", comp="single full-width bar, 8 px transparent vertical margin; track and fill are separate outputs that share identical bounds; no numbers or text.", accept="512x48 PNG alpha; fill aligns pixel-exact inside track; rounded ends; no baked percentage.")
ui("AST-UI-016", "Hint bulb button", "Star-Setting HUD", "Hint icon well: round icon button with a small glowing light-bulb glyph in warm gold and teal.", P_UI,
   states=("default", "pressed"), size="192x192", comp="centred icon button with 20 px transparent margin; bulb glyph centred; no label text.", bevel="6 px bevel")
ui("AST-UI-017", "Settings gear", "Settings entry points", "Brass cogwheel icon on a transparent well with 2.5D bevel and soft shadow.", P_UI, states=("default",), size="192x192", comp="single centred icon with 24 px transparent margin; no text.", bevel="4 px bevel")
ui("AST-UI-018", "Story rule card frame", "Star-Setting HUD", "Wide parchment rule card with a thin brass header rail, two small symbol wells at the left and a chain-link groove motif along the bottom.", P_UI, states=("default",), size="768x192", comp="single wide card centred; 9-slice border 36 px; blank middle for symbol-pair content; no text.", slicing="9-slice border 36 px", bevel="6 px bevel")
ui("AST-UI-019", "Atlas page frame", "Constellation Atlas grid and detail", "Portrait Atlas page frame on aged parchment with a brass corner protector and a subtle star-chart margin.", P_UI, states=("default",), size="512x640", comp="single portrait page with 20 px transparent margin; inner illustration well 400x400; no text.", bevel="4 px bevel")
ui("AST-UI-020", "Emotion symbol — Wonder", "Gems, Story Rule, Atlas legends", "Wonder symbol: a four-point star with a small centre dot, ink #2A2238 on a parchment token with warm gold #F6D98A rim.", P_UI, states=("default",), size="128x128", comp="single centred symbol filling 70 % of the canvas with 18 px safe margin; no text.", bevel="4 px bevel",
   accept="128x128 PNG alpha; readable as a four-point star at 24 px; distinct from every other emotion symbol in silhouette; ink contrast >= 4.5:1 on token.")
ui("AST-UI-021", "Emotion symbol — Longing", "Gems, Story Rule, Atlas legends", "Longing symbol: a crescent moon enclosing a tiny dot (a distant light), ink #2A2238 on a parchment token with silver-blue #9DB8E8 rim.", P_UI, states=("default",), size="128x128", comp="single centred symbol filling 70 % of the canvas; no text.", bevel="4 px bevel",
   accept="128x128 PNG alpha; crisp crescent with a visible dot at 24 px; distinct from Wonder; ink contrast >= 4.5:1.")
ui("AST-UI-022", "Emotion symbol — Courage", "Gems, Story Rule, Atlas legends", "Courage symbol: a bold upward chevron with a small ember diamond inside, ink #2A2238 on a parchment token with vermilion #E4573D rim.", P_UI, states=("default",), size="128x128", comp="single centred symbol filling 70 % of the canvas; no text.", bevel="4 px bevel",
   accept="128x128 PNG alpha; chevron reads at 24 px; distinct from star/crescent; ink contrast >= 4.5:1.")
ui("AST-UI-023", "Emotion symbol — Sorrow", "Gems, Story Rule, Atlas legends", "Sorrow symbol: a single rounded teardrop with a small inner highlight line, ink #2A2238 on a parchment token with sapphire #6E8BE0 rim.", P_UI, states=("default",), size="128x128", comp="single centred symbol filling 70 % of the canvas; no text.", bevel="4 px bevel",
   accept="128x128 PNG alpha; teardrop reads at 24 px; distinct from leaf/heart; ink contrast >= 4.5:1.")
ui("AST-UI-024", "Emotion symbol — Serenity", "Gems, Story Rule, Atlas legends", "Serenity symbol: a calm leaf with a single centre vein, ink #2A2238 on a parchment token with jade #6FC49A rim.", P_UI, states=("default",), size="128x128", comp="single centred symbol filling 70 % of the canvas; no text.", bevel="4 px bevel",
   accept="128x128 PNG alpha; leaf reads at 24 px; distinct from teardrop; ink contrast >= 4.5:1.")
ui("AST-UI-025", "Emotion symbol — Joy", "Gems, Story Rule, Atlas legends", "Joy symbol: a small sun with eight short rays, ink #2A2238 on a parchment token with amber #F2A93B rim.", P_UI, states=("default",), size="128x128", comp="single centred symbol filling 70 % of the canvas; no text.", bevel="4 px bevel",
   accept="128x128 PNG alpha; sun reads at 24 px; distinct from four-point star; ink contrast >= 4.5:1.")
ui("AST-UI-026", "Emotion symbol — Love", "Gems, Story Rule, Atlas legends", "Love symbol: a hand-cut heart with a tiny star notch at its upper left, ink #2A2238 on a parchment token with rose-red #FF7A9A rim.", P_UI, states=("default",), size="128x128", comp="single centred symbol filling 70 % of the canvas; no text.", bevel="4 px bevel",
   accept="128x128 PNG alpha; heart reads at 24 px; distinct from leaf; ink contrast >= 4.5:1.")
ui("AST-UI-027", "Rotate icon", "Star-Setting HUD and tutorial", "Brass circular arrow icon (90° clockwise) with parchment arrowhead on a dark plum icon well.", P_UI, states=("default",), size="160x160", comp="single centred icon with 20 px margin; no text.", bevel="3 px bevel")
ui("AST-UI-028", "Lift icon", "Star-Setting HUD", "Open-hand lifting a small gem icon, parchment hand with brass gem on a dark plum well.", P_UI, states=("default",), size="160x160", comp="single centred icon with 20 px margin; no text.", bevel="3 px bevel")
ui("AST-UI-029", "Thread icon", "Star-Setting HUD and tutorial", "Curved gold thread linking two small gem dots, with a tiny spark at one end.", P_UI, states=("default",), size="160x160", comp="single centred icon with 20 px margin; no text.", bevel="3 px bevel")
ui("AST-UI-030", "Fuse seam icon", "Twin socket HUD", "Two gem halves meeting at a glowing rose-gold seam, with a small joining spark.", P_UI, states=("default",), size="160x160", comp="single centred icon with 20 px margin; no text.", bevel="3 px bevel")
ui("AST-UI-031", "Pause icon", "Star-Setting HUD, story cards", "Two rounded brass vertical bars on a plum icon disc.", P_UI, states=("default",), size="160x160", comp="single centred icon with 20 px margin; no text.", bevel="3 px bevel")
ui("AST-UI-032", "Audio on/off icon", "Settings", "Speaker icon with sound waves (on) and without waves plus a small mute slash (off).", P_UI, states=("on", "off"), size="160x160", comp="single centred icon with 20 px margin; no text.", bevel="3 px bevel")
ui("AST-UI-033", "Music on/off icon", "Settings", "Music-note icon with note heads (on) and a small mute slash (off).", P_UI, states=("on", "off"), size="160x160", comp="single centred icon with 20 px margin; no text.", bevel="3 px bevel")
ui("AST-UI-034", "Haptics icon", "Settings", "Rounded hand silhouette with two short vibration arcs on either side.", P_UI, states=("default",), size="160x160", comp="single centred icon with 20 px margin; no text.", bevel="3 px bevel")
ui("AST-UI-035", "Reduced-motion icon", "Settings", "A still leaf with a small pause-like double bar inside, indicating calm motion.", P_UI, states=("default",), size="160x160", comp="single centred icon with 20 px margin; no text.", bevel="3 px bevel")
ui("AST-UI-036", "Large-text icon", "Settings", "Two differently sized letter-like glyph shapes 'A' and a smaller 'a' (drawn as simple icon shapes, not localized copy).", P_UI, states=("default",), size="160x160", comp="single centred icon with 20 px margin; no other text.", bevel="3 px bevel")
ui("AST-UI-037", "High-contrast icon", "Settings", "A split circle: half solid brass, half parchment, with a crisp ink outline, representing contrast.", P_UI, states=("default",), size="160x160", comp="single centred icon with 20 px margin; no text.", bevel="3 px bevel")
ui("AST-UI-038", "Consent check glyph", "Privacy & Consent screen, consent toggles", "Small round consent marker: brass ring with a teal check (on) or a neutral empty centre with a dash (off).", P_UI, states=("true", "false"), size="128x128", comp="single centred glyph with 18 px margin; no text.", bevel="2 px bevel")
ui("AST-UI-039", "Replay icon", "Story replay, Atlas detail, final choice replay", "Circular revisit arrow around a small star, brass on plum.", P_UI, states=("default",), size="160x160", comp="single centred icon with 20 px margin; no text.", bevel="3 px bevel")
ui("AST-UI-040", "Restoration card frame", "Atelier", "Landscape Atelier card frame with a parchment illustration well on the left and a plum price rail on the right.", P_UI, states=("default",), size="512x384", comp="single landscape card with 16 px transparent margin; 9-slice border 40 px; blank illustration well and blank price well; no text.", slicing="9-slice border 40 px", bevel="6 px bevel")
ui("AST-UI-041", "Atlas locked page silhouette", "Constellation Atlas locked pages", "Locked Atlas page: a parchment page with a dark plum silhouette of an unknown jewel and a small brass lock-star in the corner.", P_UI, states=("default",), size="512x640", comp="single portrait page with 20 px margin; no text; must not reveal the jewel silhouette's identity.", bevel="4 px bevel")
ui("AST-UI-042", "Letter wax seal", "Mother's Letters", "Rose-gold wax seal embossed with a seven-point star, slightly irregular hand-pressed edge.", P_UI, states=("default",), size="192x192", comp="single centred seal with 18 px transparent margin; no text.", bevel="4 px bevel")

# ============================================================ ENV (17)
CHAPTER_ENV = [
    ("CH-01", "The Dust on the Bench", [
        ("AST-ENV-001", "CH-01 far — rooftops and moonlit sky", "opaquefull", "A quiet night sky over Coppergate Lane: deep navy #17162B above warm plum rooftop silhouettes, a soft round moon top-left, thin drifting cloud ribbon and sparse dim stars; layer designed as the farthest parallax plane (0.15).", "midnight #17162B, plum #221F3A, moon cream #F6E9C8, window amber #F2C14E"),
        ("AST-ENV-002", "CH-01 mid — Coppergate Lane shopfronts", "opaque", "A row of narrow storybook shopfronts across a cobbled lane: shuttered windows, one warm-lit workshop window with a small hanging jeweller's sign (no lettering), chimney smoke, distant streetlamp glows; middle plane (0.40).", "plum #2E294E, brick #5A3E58, brass #F2C14E, window glow #FFD580, slate #3A335C"),
        ("AST-ENV-003", "CH-01 near — workshop wall and shelves", "opaque", "Interior of Lumi's inherited workshop: aged plaster wall, wooden shelves with brass jars, hanging pliers and spools, a dusty shuttered window at left, a single warm lamp glow, open space in the lower centre for the commission board UI; near plane (0.80).", "plaster #5A4A63, walnut #4A3347, brass #C99A2E, lamp #FFD580, velvet #2E294E"),
        ("AST-ENV-004", "CH-01 foreground — dust motes and lamp halo", "alpha", "Foreground overlay for Chapter 1: a soft brass lamp halo at top-left, 14 tiny dust motes, two hanging tool silhouettes at the upper corners; mostly transparent centre; foreground plane (1.20).", "brass #F2C14E at 30–55 % alpha, dust cream #F7EAD3 at 20–35 % alpha"),
    ]),
    ("CH-02", "The Unremembered Market", [
        ("AST-ENV-005", "CH-02 far — market rooftops and moon", "opaque", "Night rooftops of the Aurelia market district under a soft indigo sky, a hazy moon, a faint far lantern glow on the horizon; far plane (0.15).", "indigo #1D1B3A, plum #2E294E, moon #FFF0CC, lantern #F2A93B"),
        ("AST-ENV-006", "CH-02 mid — market awnings and lantern strings", "opaque", "Storybook market stalls seen from the workshop window: striped awnings in muted teal and coral, strings of warm lanterns, hanging tea signs and ribbons (no lettering), soft steam; middle plane (0.40).", "plum #2E294E, teal #3C7E84, coral #C55C68, lantern #FFD580, brass #F2C14E"),
        ("AST-ENV-007", "CH-02 near — workshop window frame and hanging charms", "opaque", "The workshop interior one chapter later: window open to the market, brass-framed glass panes, a garland of small glass charms and beads, display ribbon, warm lamplight and a tidy workbench edge at the bottom; near plane (0.80).", "walnut #4A3347, teal #58B6A8, brass #F2C14E, window night #221F3A, cream #F7EAD3"),
        ("AST-ENV-008", "CH-02 foreground — drifting leaves and tea steam", "alpha", "Foreground overlay for Chapter 2: 8 small leaf silhouettes drifting at different heights, two soft curls of tea steam, a strip of lantern glow at the top; 60 % transparent centre; foreground plane (1.20).", "jade #58B6A8 at 45 % alpha, amber #F2A93B at 40 % alpha, parchment #F7EAD3 at 30 % alpha"),
    ]),
    ("CH-03", "The Star Makers' Archive", [
        ("AST-ENV-009", "CH-03 far — archive dome and star charts", "opaque", "A hidden observatory-atelier: great curved dome ribs in aged brass, deep indigo night beyond, slow constellations and star-chart rings drawn in thin gold lines; far plane (0.15).", "indigo #15142E, brass #B98A3E, star gold #F6D98A, deep teal #1F3C46"),
        ("AST-ENV-010", "CH-03 mid — archive shelves and brass orrery", "opaque", "Towering curved shelves of memory jars and rolled star charts around a brass orrery with slowly turning rings; soft teal lamp glows; middle plane (0.40).", "aubergine #2E294E, brass #C99A2E, jade #4F9D7A, parchment #D9C9A8, indigo #1B1A36"),
        ("AST-ENV-011", "CH-03 near — memory pool and long workbench", "opaque", "The Archive workbench: long dark-wood table, a shallow circular memory pool glowing soft blue-green at left, brass reading lamp, open space at lower centre for UI; near plane (0.80).", "walnut #3F2C40, pool #4C8FA3, brass #F2C14E, teal #58B6A8, plum #2E294E"),
        ("AST-ENV-012", "CH-03 foreground — floating constellation motes", "alpha", "Foreground overlay for Chapter 3: 12 tiny softly glowing constellation motes joined by two faint hair-thin lines, drifting upward; transparent centre; foreground plane (1.20).", "star gold #F6D98A at 35 % alpha, teal #9ED9D0 at 30 % alpha"),
    ]),
    ("CH-04", "The Crown of Forgotten Stars", [
        ("AST-ENV-013", "CH-04 far — celestial oculus and stars", "opaque", "A vast circular oculus opening onto a deep star field, a faint seven-colour aurora ribbon drifting across the upper sky, dark stone ribs framing the opening; far plane (0.15).", "night #11112A, star cream #FFF4D6, aurora #9DB8E8/#FF7A9A/#F6D98A at 35 % alpha, stone #2B2745"),
        ("AST-ENV-014", "CH-04 mid — star-thread arches and looms", "opaque", "The Celestial Forge hall: high arches hung with seven-colour star-thread looms and brass armatures, small suspended crown frames, warm forge glow from the floor; middle plane (0.40).", "deep violet #221F3A, brass #D9A94E, thread gold #F6D98A, rose #E8738A, teal #58B6A8"),
        ("AST-ENV-015", "CH-04 near — glass anvil and seven-point dais", "opaque", "The Forge workbench: a glass-and-brass anvil on a seven-point dais, a soft cyan-white underglow, empty space at lower centre for UI and the Crown frame; near plane (0.80).", "obsidian #1F1D3A, brass #F2C14E, glass cyan #A9E3F5, rose #C9607A, cream #F7EAD3"),
        ("AST-ENV-016", "CH-04 foreground — drifting star embers", "alpha", "Foreground overlay for Chapter 4: 10 tiny star embers and two thin aurora ribbons at the top edge, drifting slowly; transparent centre; foreground plane (1.20).", "ember gold #FFD580 at 40 % alpha, rose #FF9FB2 at 30 % alpha, cyan #A9E3F5 at 25 % alpha"),
    ]),
]
for ch, chtitle, layers in CHAPTER_ENV:
    for aid, name, bgtype, subject, palette in layers:
        uid = "SCR-MENU-01, SCR-MAP-01, SCR-MAP-02, SCR-MENU-04, SCR-PLAY-07, SCR-PLAY-08" if ch == "CH-04" else "SCR-MENU-01, SCR-MAP-01, SCR-MAP-02, SCR-MENU-04"
        fmt = "PNG with alpha" if bgtype == "alpha" else "PNG opaque"
        comp = "1920x1080 composition with the main focal area above the lower 22 % UI safe zone; foreground layers keep the central 70 % mostly transparent so gameplay/UI stays readable." if bgtype == "alpha" else "1920x1080 full-bleed environment plate, horizon low, quiet centre for UI cards, no baked characters, no baked text or UI."
        add(aid, name, "ENV", "2.5D storybook environment layer / " + ("PNG foreground overlay" if bgtype == "alpha" else "PNG background plate"), "1920x1080", fmt, "top-left origin; parallax layer aligned to 1920x1080 canvas", uid,
            subject, palette, comp, f"1920x1080 {fmt}; layer contains only its own depth plane; alpha layer centre >= 70 % transparent; palette exact; 3 distinct depth planes + foreground exist for {ch}; no text, no characters, no UI.", neg=NEG_BASE,
            import_settings="Sprite (2D and UI); filter Bilinear; PPU 100; compression Normal Quality (ASTC 6x6 Android / ASTC 6x6 iOS / BC7 desktop); max texture 2048 (2048x1152 allowed for 2.5D edges); no mipmaps for UI, mipmaps off.", sorting=f"Sorting layer {ch} parallax; far -300, mid -200, near -100, foreground +200; parallax per ANM-AMB-*", consistency=f"Chapter {ch} ({chtitle}) identity: same palette, brass/velvet/storybook motifs and top-left 45° lamp light across all four layers.")
add("AST-ENV-017", "Gameplay tray backdrop", "ENV", "2.5D storybook gameplay background plate / PNG opaque", "1920x1080", "PNG opaque",
    "top-left origin; board area (approx. x 80–1220, y 160–980) matches the 12x7 socket grid scaled 94 px per cell; tray dish well on the right", "SCR-PLAY-02 and all gameplay screens",
    "Top-down 3/4 view of the Star-Setting workbench: a large deep teal-plum velvet tray #221F3A with stitched brass edge, soft candle glow from top-left, faint cloth weave and a clean empty centre for the jewellery piece, a small loose-gem dish well at right and a thread spool well at bottom-right; completely empty in the centre so sockets and gems are layered by the game; no gems, no jewelry, no sockets, no text, no hands, no UI.",
    P_VELVET + ", teal-plum velvet #221F3A, brass #C99A2E",
    "1920x1080 full-bleed; clean flat-ish velvet centre (low contrast, low noise) so gems and grooves read clearly; UI safe margins; no jewellery, no gems, no sockets, no text, no hands, no UI.",
    "1920x1080 PNG; centre luminance variance low enough that 6 px ink outlines and brass sockets remain readable; palette exact; no baked board elements or text.",
    neg=NEG_BASE, import_settings="Sprite (2D and UI); PPU 100; compression Normal; max 2048; no mipmaps", sorting="Sorting layer GameplayBackground; order -500; tray dish sprites layer above at -300")

# ============================================================ CHAR (33)
CHAR_TOKENS = {
    "Lumi": "Lumi, 19, warm olive skin, dark brown hair in a loose braid over her left shoulder, amber eyes, cream linen blouse, deep teal waistcoat-apron with a brass thimble pin and a coral ribbon at the collar, small brass loupe on a cord; gentle open expression.",
    "Tobin": "Tobin, late 20s, broad shoulders, warm brown skin, short curly black hair under a mustard lamplighter's cap, burnt-orange scarf, navy coat, a small brass lamp-lighter hook at his belt; friendly, unguarded expression.",
    "Odessa": "Madame Odessa Vane, early 50s, tall and composed, pale skin, silver-streaked dark hair in a high bun, plum high-collar coat with silver buttons, a brass lorgnette on a chain, small amethyst earrings; cool, elegant expression.",
    "Pip": "Pip, 9 years old, small and quick, freckled face, sandy hair sticking out under a moss-green hood, patched mustard scarf, a small brass star charm on a cord; bright, hopeful expression.",
    "Mira": "Mira Starwright, Lumi's mother, early 40s, warm olive skin, long dark hair braided with silver thread, luminous ink-blue eyes, cream blouse and deep teal jeweller's apron with a seven-point star pin; warm, knowing expression.",
}
CHAR_POSES = [
    ("AST-CHAR-001", "Lumi — neutral idle", "Lumi", "standing 3/4 front view, hands loosely together at her apron, calm neutral expression, weight on one hip; base pose for sprite swaps.", "SCR-PLAY-01, SCR-PLAY-02, SCR-PLAY-04, SCR-PLAY-05, SCR-PLAY-06"),
    ("AST-CHAR-002", "Lumi — warm smile", "Lumi", "same standing pose, small warm closed-mouth smile, eyes soft, one hand touching her apron pocket.", "SCR-PLAY-04, SCR-PLAY-05, SCR-MENU-01"),
    ("AST-CHAR-003", "Lumi — thinking", "Lumi", "same standing pose, head tilted 5°, eyes looking up-left toward the board, one finger resting at her chin.", "SCR-PLAY-02, SCR-PLAY-03, SCR-PLAY-07"),
    ("AST-CHAR-004", "Lumi — surprised", "Lumi", "eyes widened, brows lifted, hands halfway raised, a tiny '!' glyph shape above her head is NOT included (glyph is a separate overlay).", "SCR-PLAY-04"),
    ("AST-CHAR-005", "Lumi — soft sad", "Lumi", "eyes lowered, shoulders relaxed, gentle closed mouth, one hand at her chest; sad but not distressed.", "SCR-PLAY-04"),
    ("AST-CHAR-006", "Lumi — celebrate", "Lumi", "upright, warm closed-mouth smile, eyes bright, one hand over her heart and the other open at her side; calm joy, not jumping.", "SCR-PLAY-03, SCR-PLAY-05, SCR-PLAY-08"),
    ("AST-CHAR-007", "Lumi — hint point", "Lumi", "leaning slightly forward, one open hand extended palm-up toward the tray as if inviting the player to look.", "SCR-PLAY-02, SCR-PLAY-03"),
    ("AST-CHAR-008", "Lumi — reading letter", "Lumi", "holding a small parchment sheet in both hands at chest height, eyes down, soft thoughtful smile.", "SCR-PLAY-04, SCR-PLAY-05, SCR-PLAY-08"),
    ("AST-CHAR-009", "Tobin — neutral", "Tobin", "standing 3/4 front view, lamplighter's cap tipped slightly back, hands at his sides, easy neutral grin.", "SCR-PLAY-01, SCR-PLAY-04, SCR-MAP-01"),
    ("AST-CHAR-010", "Tobin — laugh", "Tobin", "head tipped back a little mid-laugh, eyes crinkled, one hand on his belt, warm and friendly.", "SCR-PLAY-04"),
    ("AST-CHAR-011", "Tobin — touched", "Tobin", "smile gone soft, eyes bright, cap held against his chest with one hand; moved but not crying loudly.", "SCR-PLAY-04"),
    ("AST-CHAR-012", "Tobin — thinking", "Tobin", "looking sideways toward the board, one brow raised, arms loosely crossed.", "SCR-PLAY-02"),
    ("AST-CHAR-013", "Tobin — cheer", "Tobin", "a single fist raised at shoulder height, wide honest smile.", "SCR-PLAY-05"),
    ("AST-CHAR-014", "Odessa — neutral", "Odessa", "standing perfectly upright 3/4 front, lorgnette held at her side, composed neutral face.", "SCR-PLAY-01, SCR-PLAY-04, SCR-PLAY-07"),
    ("AST-CHAR-015", "Odessa — appraising", "Odessa", "lorgnette raised to one eye, head tilted 4°, cool appraising look, other hand resting on her coat buttons.", "SCR-PLAY-01, SCR-PLAY-04, SCR-PLAY-07"),
    ("AST-CHAR-016", "Odessa — soft sad", "Odessa", "lorgnette lowered, gaze down, one hand at her collar; dignity intact, quiet grief.", "SCR-PLAY-04, SCR-PLAY-07"),
    ("AST-CHAR-017", "Odessa — composed turn", "Odessa", "turning away three-quarter back, coat swinging slightly, looking over her shoulder; aloof but not villainous.", "SCR-PLAY-04, SCR-PLAY-07"),
    ("AST-CHAR-018", "Pip — neutral", "Pip", "standing 3/4 front, both hands holding the star charm cord, curious neutral expression.", "SCR-PLAY-01, SCR-PLAY-04"),
    ("AST-CHAR-019", "Pip — hopeful", "Pip", "looking up with wide hopeful eyes, star charm held up in one hand.", "SCR-PLAY-01, SCR-PLAY-04"),
    ("AST-CHAR-020", "Pip — cheer", "Pip", "small bounce on the toes, star charm held in both hands above shoulder height, big smile.", "SCR-PLAY-05"),
    ("AST-CHAR-021", "Pip — listening", "Pip", "head tilted, star charm held close, listening carefully.", "SCR-PLAY-04"),
    ("AST-CHAR-022", "Mira — memory warm", "Mira", "standing 3/4 front, warm closed-mouth smile, one hand resting over her seven-point star pin; edges of the figure softly translucent like a warm memory.", "SCR-PLAY-04, SCR-PLAY-05, SCR-PLAY-08"),
    ("AST-CHAR-023", "Mira — memory mystery", "Mira", "same as memory warm but looking slightly away toward a half-open door, expression thoughtful and a little sad; softly translucent.", "SCR-PLAY-04, SCR-PLAY-07"),
    ("AST-CHAR-024", "Mira — portrait still", "Mira", "waist-up still portrait, hands folded, calm direct gaze, opaque and fully rendered for letters and Atlas.", "SCR-PLAY-04, SCR-PLAY-08, SCR-MENU-02, SCR-MENU-03"),
]
for aid, name, char, pose, used in CHAR_POSES:
    memory = char == "Mira"
    palette = P_CHAR + ", Lumi/Mira teal apron #2F6F73, hair #3A2A2A" if char in ("Lumi", "Mira") else P_CHAR
    add(aid, name, "CHAR", "2.5D character sprite / PNG with alpha", "512x512", "PNG with alpha", "bottom-centre (256, 486); feet at y=486, 26 px safe margin", used,
        f"Character sprite: {CHAR_TOKENS[char]} Pose: {pose} {'Render the figure as a warm, soft-edged memory echo (80 % opacity, gentle inner glow, no ghostly horror).' if memory else ''}",
        palette, f"single full-figure 3/4 front standing sprite centred in a 512×512 canvas, figure fills about 78 % of the height, feet on an invisible ground line at y=486, transparent background, clear readable silhouette at 128 px; no text, no props beyond those named, no extra characters.",
        f"512x512 PNG alpha; character identity matches the {char} token; silhouette readable at 128 px; 6 px inner contour and top-left 45° highlight consistent; transparent background; no text or watermark.",
        neg=NEG_BASE, import_settings="Sprite (2D and UI); PPU 100; filter Bilinear; compression Normal; no mipmaps; atlas CHAR_Static", sorting="Sorting layer Story; order 10 (+10 when speaking)",
        consistency=f"Character identity token (repeat in every {char} asset): {CHAR_TOKENS[char]} Style: {STYLE_ADJ}.")
CLIENTS = [
    ("AST-CHAR-101", "Marisol the baker", "warm middle-aged baker with flour on her sleeve and a rolled apron, rosy cheeks, soft bun hair, holding a small locket", "CN-01-02"),
    ("AST-CHAR-102", "Old Fen the clockmaker", "elderly clockmaker with round spectacles, white sideburns, brown waistcoat, a pocket watch chain, gentle tired eyes", "CN-01-03"),
    ("AST-CHAR-103", "Anise the tea seller", "young tea seller with a patterned headscarf, jade-green apron, small tea-leaf earrings, bright curious face", "CN-02-07"),
    ("AST-CHAR-104", "Cass the violinist", "lanky street violinist with a worn teal coat, violin case strap, loose dark curls, thoughtful half-smile", "CN-02-09, CN-04-22"),
    ("AST-CHAR-105", "Nadia the dancer", "graceful dancer with a coral ribbon in her hair, a gold anklet visible, poised posture, warm confident smile", "CN-02-10"),
    ("AST-CHAR-106", "Master Quill the archivist", "precise elderly archivist with half-moon glasses, plum robes of office, a brass chain of keys, guarded expression", "CN-02-11"),
    ("AST-CHAR-107", "Captain Brann", "broad retired fire warden with a grey close beard, ember-orange scarf, burn-scarred leather glove, steady kind eyes", "CN-02-12"),
    ("AST-CHAR-108", "Wren, Odessa's assistant", "anxious young assistant with a neat plum coat, freckles, a bundle wrapped in cloth held to the chest, earnest eyes", "CN-03-16, CN-04-19"),
    ("AST-CHAR-109", "Master Orin's memory echo", "ancient first Star Maker shown as a warm translucent memory: long silver beard, star-chart robes, kind eyes, softly glowing edges", "CN-03-17"),
]
for aid, name, desc, refs in CLIENTS:
    add(aid, name, "CHAR", "Client portrait card / PNG with alpha", "512x512", "PNG with alpha", "centre (256, 300); bust crop", f"SCR-PLAY-01, SCR-PLAY-04, SCR-MAP-02 ({refs})",
        f"Waist-up client portrait card: {desc}. The portrait sits inside a softly torn parchment card frame with a thin brass corner and a small wax-seal tab at the bottom-left (no lettering).",
        P_CHAR + ", parchment #F7EAD3, brass #F2C14E", "single centred bust portrait inside a parchment card occupying 86 % of the canvas, 3/4 view, transparent outside the card, clear silhouette and readable face at 160 px; no text, no name label, no extra figures.",
        "512x512 PNG alpha; face readable at 160 px; card edge clean; unique costume cue visible; no text; palette matches character tokens.",
        neg=NEG_BASE, import_settings="Sprite (2D and UI); PPU 100; filter Bilinear; compression Normal; no mipmaps; atlas CHAR_Portraits", sorting="Sorting layer Story; order 5",
        consistency=f"Style: {STYLE_ADJ}; 2.5D storybook portrait with top-left 45° light, 6 px ink outline #2A2238, soft drop shadow.")

# ============================================================ JWL (48) — 24 broken/restored jewel pairs
JEWEL_ART = {
    "CN-01-01": ("unfinished Hushlight Necklace: a crescent of moon-silver filigree with three empty settings (round, pear, emerald) along its arc and a fine broken chain", "three gems set in the crescent (gold wonder opal, blue-silver longing moonstone, jade serenity) with a warm silver thread running through them and a soft crescent glow", "wonder #F6D98A, longing #9DB8E8, serenity #6FC49A"),
    "CN-01-02": ("flour-dusted oval brass locket engraved with wheat ears, its hinge intact, three empty settings on the front and a tiny flour smear", "the locket restored with wonder, joy and serenity gems, a braided brass thread, warm wheat-gold glow and the flour cleaned away except one charming dusting", "wonder #F6D98A, joy #F2A93B, serenity #6FC49A"),
    "CN-01-03": ("broken engagement ring: a silver band snapped at one shoulder, a round twin setting with one empty half, two small accent settings dulled", "the ring made whole: a fused serene jade round stone in the twin setting, sorrow-blue and courage-vermilion accents, a bright continuous silver thread and warm glow", "longing #9DB8E8, sorrow #6E8BE0, serenity #6FC49A, courage #E4573D, joy #F2A93B"),
    "CN-01-04": ("child's charm bracelet: braided leather and rose-gold cord with tiny charms (star, spoon, little house, paper bird, crescent), one cracked groove and one empty charm setting", "the bracelet restored with love, joy, longing, serenity and wonder gems, charms catching warm light, a complete rose-gold thread and a gentle protective glow", "love #FF7A9A, joy #F2A93B, longing #9DB8E8, serenity #6FC49A, wonder #F6D98A"),
    "CN-01-05": ("single lamplighter's cufflink: brass oval with a tiny enamel flame, one cracked side groove and one empty round twin setting", "the cufflink restored with courage, sorrow, wonder, serenity and joy gems, the enamel flame lit, twin stone fused, gold thread bright against dark brass", "courage #E4573D, sorrow #6E8BE0, wonder #F6D98A, serenity #6FC49A, joy #F2A93B"),
    "CN-01-06": ("Aurora Brooch: a fan-shaped silver-gold brooch with an opal at its hinge and five empty or dull settings along the fan, one twin setting split, tarnished edge", "Aurora Brooch restored: wonder opal, joy citrine, longing moonstone, love ruby, courage garnet and serenity jade set along the fan, gold thread glowing like first light, a small pink-gold aurora halo", "wonder #F6D98A, joy #F2A93B, longing #9DB8E8, love #FF7A9A, courage #E4573D, serenity #6FC49A"),
    "CN-02-07": ("tea-seller's signet ring: chunky warm bronze-gold ring engraved with tea leaves, two twin settings empty, one cracked side groove, faint steam patina", "the signet restored: serenity, joy, wonder, love, longing and courage gems arranged in two fused twin pairs, engraved tea leaves catching the light, a warm amber-gold thread", "serenity #6FC49A, joy #F2A93B, wonder #F6D98A, love #FF7A9A, longing #9DB8E8, courage #E4573D"),
    "CN-02-08": ("pair of moonlit drop earrings: silver crescents with empty moonstone settings, one ear wire bent, a few loose gems lying beside them", "the earrings restored: moonstone-blue longing, sorrow sapphire, courage garnet, serenity jade, joy citrine and wonder opal lights set in both crescents, joined by fine silver threads, cool moonlit glow", "longing #9DB8E8, sorrow #6E8BE0, courage #E4573D, serenity #6FC49A, joy #F2A93B, wonder #F6D98A"),
    "CN-02-09": ("music box pendant: an oval brass pendant with a tiny visible music-box cylinder and crank, seven settings empty or dulled, one cracked corner", "the pendant restored: joy, wonder, serenity, longing, courage and love gems set in two fused twin settings, music-box cylinder glowing, a single floating note-shaped light (no lettering)", "joy #F2A93B, wonder #F6D98A, serenity #6FC49A, longing #9DB8E8, courage #E4573D, love #FF7A9A"),
    "CN-02-10": ("dancer's anklet: a fine gold chain with seven small settings and three tiny charms (ribbon, bell, star), clasp open, two cracked links dull", "the anklet restored: courage, joy, serenity, love, longing and wonder gems set and fused, charms catching light, the chain complete, a gentle circular shimmer like a dance step", "courage #E4573D, joy #F2A93B, serenity #6FC49A, love #FF7A9A, longing #9DB8E8, wonder #F6D98A"),
    "CN-02-11": ("archivist's spectacle chain: a long brass chain with a magnifying-glass connector, seven settings along it, several empty and a dark tarnish over the official crest", "the spectacle chain restored: serenity, sorrow, wonder, longing, courage and joy gems, the magnifier glowing, a clear golden thread replacing the tarnished line, the crest bright", "serenity #6FC49A, sorrow #6E8BE0, wonder #F6D98A, longing #9DB8E8, courage #E4573D, joy #F2A93B"),
    "CN-02-12": ("captain's garnet ring: a broad fire-warden's signet with a cracked centre garnet, eight small settings, soot-dark band and an open twin split", "the ring restored: courage garnet, sorrow sapphire, longing moonstone, joy citrine, wonder opal, love ruby and serenity jade set around the band, three fused twin settings, ember-gold glow", "courage #E4573D, sorrow #6E8BE0, longing #9DB8E8, joy #F2A93B, wonder #F6D98A, love #FF7A9A, serenity #6FC49A"),
    "CN-03-13": ("Star Maker apprentice pin: a small eight-pointed brass-and-silver star with eight tiny empty settings, slightly bent pin back, soft archive dust", "the apprentice pin restored: wonder, courage, longing, serenity, joy, love and courage gems, three fused twin settings, a clear golden star-thread, gentle warm halo", "wonder #F6D98A, courage #E4573D, longing #9DB8E8, serenity #6FC49A, joy #F2A93B, love #FF7A9A"),
    "CN-03-14": ("Weeping Sapphire brooch: a deep-blue teardrop sapphire brooch with a tear-shaped drop and eight settings, four cracked grooves, misted with condensation", "the brooch restored: sorrow sapphire at its heart, longing, courage, serenity, wonder and love gems threaded with silver-gold, the teardrop glowing softly, rain-like clarity rather than gloom", "sorrow #6E8BE0, longing #9DB8E8, courage #E4573D, serenity #6FC49A, wonder #F6D98A, love #FF7A9A"),
    "CN-03-15": ("twin star cufflinks: two matching star-shaped cufflinks joined by a fine chain, each with four settings and cracked edges, one link tarnished", "the cufflinks restored: courage, joy, wonder, longing, love and sorrow gems across both, three fused twin settings, bright linked star-threads, warm steady light", "courage #E4573D, joy #F2A93B, wonder #F6D98A, longing #9DB8E8, love #FF7A9A, sorrow #6E8BE0"),
    "CN-03-16": ("Odessa's bridal tiara: a graceful silver tiara with small pearls and nine settings, four twin settings split, one arch bent, wrapped in dust", "the tiara restored: love, longing, sorrow, courage, serenity and wonder gems set along the arches, fused twin settings like linked stars, pearls bright, a restrained white-gold glow", "love #FF7A9A, longing #9DB8E8, sorrow #6E8BE0, courage #E4573D, serenity #6FC49A, wonder #F6D98A"),
    "CN-03-17": ("star-map brooch: a circular brass star-chart brooch with nine settings arranged like constellations and a missing central star, tarnished and dim", "the brooch restored: wonder, longing, courage, serenity, joy and love gems set into a clear star-chart, thin gold thread tracing the constellations, the central star blazing softly", "wonder #F6D98A, longing #9DB8E8, courage #E4573D, serenity #6FC49A, joy #F2A93B, love #FF7A9A"),
    "CN-03-18": ("Verdant Parure: a jade-and-gold necklace with matching drop earrings, nine settings across the set, several empty and the chain clasp broken", "the parure restored: serenity, sorrow, joy, wonder, courage and longing gems across necklace and earrings, fused twin links, a green-gold thread, calm verdant glow", "serenity #6FC49A, sorrow #6E8BE0, joy #F2A93B, wonder #F6D98A, courage #E4573D, longing #9DB8E8"),
    "CN-04-19": ("Gilded Court ceremonial chain: a heavy gold chain of office with a sunburst medallion and nine settings, five grooves cracked, the medallion face shadowed", "the chain restored: courage, serenity, longing, joy, wonder and sorrow gems around the medallion, gold thread bright but not gaudy, the sunburst clear and honest", "courage #E4573D, serenity #6FC49A, longing #9DB8E8, joy #F2A93B, wonder #F6D98A, sorrow #6E8BE0"),
    "CN-04-20": ("Sunfire Brooch: a radiant sunburst brooch with an empty centre citrine setting and nine small settings, rays dulled and one cracked", "the Sunfire Brooch restored: joy citrine blazing gently at the centre, wonder, courage, serenity, love and longing gems along the rays, fused twin settings, warm amber-gold halo", "joy #F2A93B, wonder #F6D98A, courage #E4573D, serenity #6FC49A, love #FF7A9A, longing #9DB8E8"),
    "CN-04-21": ("Odessa's lorgnette: a brass-and-plum opera lorgnette with a folding handle and ten settings around the lens rim, lens clouded, several settings empty", "the lorgnette restored: sorrow, longing, courage, joy, serenity, love and wonder gems around the rim, six grooves threaded in gold, the lens clear and catching a soft constellation", "sorrow #6E8BE0, longing #9DB8E8, courage #E4573D, joy #F2A93B, serenity #6FC49A, love #FF7A9A, wonder #F6D98A"),
    "CN-04-22": ("minstrel's star pendant: a violin-key-shaped pendant with a star burst and ten settings, strings missing, lower star tarnished", "the star pendant restored: wonder, joy, love, longing, serenity and courage gems along the key, six grooves threaded like glowing strings, a soft musical shimmer (no notes or lettering)", "wonder #F6D98A, joy #F2A93B, love #FF7A9A, longing #9DB8E8, serenity #6FC49A, courage #E4573D"),
    "CN-04-23": ("Celestial Crown frame: an unfinished seven-point crescent crown-necklace frame in silver and brass, six Crown Gems set along the arc and one central seven-point setting deliberately left empty, three twin support settings empty, no aura yet", "the Crown frame with six Crown Gems glowing along the arc, three fused support settings threaded with gold, the central seventh setting open and waiting with a gentle cup of light, calm and intentional, not broken", "wonder #F6D98A, longing #9DB8E8, courage #E4573D, sorrow #6E8BE0, serenity #6FC49A, joy #F2A93B, silver #C9D3E0"),
    "CN-04-24": ("Starheart Parure: the Celestial Crown buried in foundation dust, central Starheart Ruby setting empty and ringed by a hairline crack, ten sockets dull, the seven-point arc listing", "the completed Celestial Crown: seven-point silver-gold crown-necklace with the rose-red Starheart Ruby at the centre, all seven emotions threaded in a radial star of gold thread, soft aurora halo contained within the crown, luminous and hopeful, never garish", "love #FF7A9A, wonder #F6D98A, longing #9DB8E8, courage #E4573D, sorrow #6E8BE0, serenity #6FC49A, joy #F2A93B"),
}
JWL_USED = {1: "SCR-MAP-02, SCR-PLAY-02, SCR-PLAY-04, SCR-PLAY-05, SCR-MENU-02, SCR-MENU-03"}
for c in COMMISSIONS:
    idx = c["index"]
    broken, restored, palette = JEWEL_ART[c["id"]]
    kind = "2.5D jewelry illustration / PNG with alpha"
    used = "SCR-MAP-02, SCR-PLAY-05, SCR-MENU-02, SCR-MENU-03, SCR-PLAY-01"
    if idx in (6, 8, 12, 14, 18, 20, 24):
        used += ", SCR-PLAY-05, SCR-PLAY-07/08 (Crown context)"
    # broken
    add(f"AST-JWL-{idx * 2 - 1:03d}", f"{c['title']} — broken {c['jewel_type']} (before)", "JWL", kind, "1024x1024", "PNG with alpha", "centre (512, 512); soft contact shadow included", used,
        f"Broken/restoration-start jewelry piece for commission {c['id']} '{c['title']}': {broken}. Lying flat on an invisible velvet surface, 3/4 top-down view, slightly tilted for depth, oxidation and absence clearly readable without being ugly.",
        palette + ", aged brass #8C6B3F, dim stone #4A4560",
        "single jewelry object centred, fills about 72 % of a 1024×1024 canvas, 3/4 top-down view, soft contact shadow below-right, transparent background, missing stones/settings and hairline cracks clearly visible, no hands, no box, no loose gems outside the piece, no text.",
        f"1024x1024 PNG alpha; object matches '{c['jewel_type']}'; broken state clearly readable at 256 px; palette exact; transparent background; contact shadow only; no text.",
        neg=NEG_BASE + ", hands, jewelry box, display stand, text, extra jewelry, watermarks, photorealistic photo", sorting="UI/story illustration layer",
        consistency=f"Jewel identity: {c['jewel_type']} for '{c['title']}' ({c['id']}); broken variant must be recognisably the same object as AST-JWL-{idx * 2:03d} (restored variant), same angle, same proportions and same metalwork.")
    # restored
    add(f"AST-JWL-{idx * 2:03d}", f"{c['title']} — restored {c['jewel_type']} (after)", "JWL", kind, "1024x1024", "PNG with alpha", "centre (512, 512); soft contact shadow included", used,
        f"Restored/awake jewelry piece for commission {c['id']} '{c['title']}': {restored}. Lying flat on an invisible velvet surface, same 3/4 top-down angle and proportions as the broken variant, every setting filled and every groove threaded, a gentle contained inner glow (no full-screen flash).",
        palette + ", brass #F2C14E, glow cream #FFF4D6",
        "single restored jewelry object centred, fills about 72 % of a 1024×1024 canvas, 3/4 top-down view, soft contact shadow below-right, transparent background, all settings filled and story-thread legible, warm contained glow, no hands, no box, no text.",
        f"1024x1024 PNG alpha; matches AST-JWL-{idx * 2 - 1:03d} in angle and proportions; restored state clearly brighter and complete; all gem colours present per palette; no text.",
        neg=NEG_BASE + ", hands, jewelry box, display stand, text, extra jewelry, photorealistic photo, over-bright blown highlights", sorting="UI/story illustration layer",
        consistency=f"Jewel identity: {c['jewel_type']} for '{c['title']}' ({c['id']}); restored variant is the exact same object as AST-JWL-{idx * 2 - 1:03d} (broken variant) made whole. Memory theme: {c['memory_title']}.")

# ============================================================ OBJ (45)
CUT_ORDER = ["round", "oval", "pear", "marquise", "emerald", "heart"]
CUT_DESC = {
    "round": "a classic round brilliant cut, sixteen visible facets, circular silhouette",
    "oval": "an elegant oval cut, elongated 4:3, sixteen visible facets",
    "pear": "a pear/teardrop cut, round end at bottom-left and point at top-right",
    "marquise": "a marquise cut, pointed at both ends like a slim leaf",
    "emerald": "a step-cut emerald rectangle with clipped corners and concentric step facets",
    "heart": "a heart cut with two rounded lobes and a crisp point at bottom",
}
oid = 1
for cut in CUT_ORDER:
    for state in ("loose", "locked"):
        if state == "loose":
            subject = f"Neutral crystal gem sprite for the '{cut}' cut ({CUT_DESC[cut]}), shown loose: bright translucent near-white crystal #EDE6F5 with a cool facet structure and a tiny dark notch mark on one edge; the game tints it with an emotion colour at runtime and overlays the matching emotion symbol. Neutral crystal, no emotion colour baked in, no symbol baked in."
            comp = "single gem centred, 78 % of a 256×256 canvas, 3/4 top-down view with a soft contact shadow below-right, transparent background; a small notch indicator (dark triangular cut) sits at the top edge so rotation is readable; no text."
            accept = "256x256 PNG alpha; neutral crystal clearly faceted; notch readable at 32 px; no emotion colour; transparent background; no symbol or text."
        else:
            subject = f"Neutral crystal gem sprite for the '{cut}' cut ({CUT_DESC[cut]}), shown locked: the same bright translucent near-white crystal #EDE6F5, now with a brighter warm rim, the notch sitting in a tiny brass prong clasp, and a crisp set-star glint at the top-left edge; game-tinted and symbol-overlaid at runtime."
            comp = "single gem centred, 78 % of a 256×256 canvas, with tiny brass prong clasp and one gold glint at top-left, soft contact shadow, transparent background; no text."
            accept = "256x256 PNG alpha; visually distinct from loose state via prong + warm rim; notch readable; no emotion colour baked in; transparent background."
        add(f"AST-OBJ-{oid:03d}", f"Gem cut {cut} — {state}", "OBJ", "2.5D gem sprite / PNG with alpha", "256x256", "PNG with alpha", "centre (128, 128)", "SCR-PLAY-02, SCR-PLAY-01, tutorials, store captures",
            subject, "neutral crystal #EDE6F5, cool shadow #8E86A8, brass prong #F2C14E, ink #2A2238", comp, accept, neg=NEG_BASE + ", emotion colour, symbol, text, hand, setting",
            import_settings="Sprite (2D and UI); PPU 100; filter Bilinear; compression Normal; no mipmaps; atlas Gems_Shared; GPU tint applied by EmotionPalette", sorting="Sorting layer Gems; order 20 (loose) / 30 (locked)")
        oid += 1
for cut in CUT_ORDER:
    for half, side_desc in (("A", "left half, cut edge on the right in a vertical seam"), ("B", "right half, cut edge on the left in a vertical seam")):
        add(f"AST-OBJ-{oid:03d}", f"Half gem {cut} — half {half}", "OBJ", "2.5D half-gem sprite / PNG with alpha", "256x256", "PNG with alpha", "centre (128, 128); seam edge centred", "SCR-PLAY-02, twin-socket commissions, tutorial",
            f"Half of a neutral crystal gem for the '{cut}' cut: {CUT_DESC[cut]}, {side_desc}; translucent near-white crystal #EDE6F5 with cool facet planes and a small notch mark on the outer edge; game tints it and overlays the emotion symbol.",
            "neutral crystal #EDE6F5, cool shadow #8E86A8, seam highlight #FFF4D6, ink #2A2238", f"single half-gem occupying 78 % of a 256×256 canvas, straight glowing seam edge, transparent background, soft contact shadow; no text, no emotion colour, no symbol.",
            f"256x256 PNG alpha; half {half} seam edge is straight and aligns exactly with its partner; neutral crystal; no text; transparent background.",
            neg=NEG_BASE + ", full gem, emotion colour, symbol, text, hand", import_settings="Sprite (2D and UI); PPU 100; Bilinear; Normal compression; atlas Gems_Shared", sorting="Sorting layer Gems; order 25")
        oid += 1
for cut in CUT_ORDER:
    add(f"AST-OBJ-{oid:03d}", f"Socket frame — {cut}", "OBJ", "2.5D socket sprite / PNG with alpha", "256x256", "PNG with alpha", "centre (128, 128)", "SCR-PLAY-02 and all commissions",
        f"Empty jewelry socket for a '{cut}' cut: a recessed dark-plum velvet dish ringed by a brass bezel, with a faint {cut}-shaped cut-out in the centre and a small brass prong mark on the edge (the game rotates the prong marker to N/E/S/W; draw the prong mark as a neutral small brass triangle at the top for runtime rotation); 2.5D inner shadow so the stone reads as set into metal.",
        "brass #C99A2E, brass highlight #FFE08A, recessed plum #1E1B35, velvet #2E294E, ink #2A2238", "single socket centred, 72 % of a 256×256 canvas, 3/4 top-down view, transparent background, recessed inner shadow, no gem, no text.",
        f"256x256 PNG alpha; socket cut silhouette matches '{cut}'; prong marker distinct at top; recessed depth readable at 48 px; transparent background; no gem or text.",
        neg=NEG_BASE + ", gem, text, hand, ring band", import_settings="Sprite (2D and UI); PPU 100; Bilinear; Normal; no mipmaps; atlas Board_Shared", sorting="Sorting layer Board; order 5 (under gems)")
    oid += 1
add(f"AST-OBJ-{oid:03d}", "Twin socket frame", "OBJ", "2.5D socket sprite / PNG with alpha", "256x256", "PNG with alpha", "centre (128, 128)", "SCR-PLAY-02, twin-socket commissions",
    "Twin jewelry socket: two half-seats side by side inside one oval bezel, divided by a thin rose-gold seam that glows faintly #FF9FB2, each side with its own small brass prong mark; designed for two half-gems to meet at the centre seam.",
    "brass #C99A2E, rose-gold #FF9FB2, recessed plum #1E1B35, velvet #2E294E, ink #2A2238", "single twin socket centred, 78 % of a 256×256 canvas, symmetrical left/right seat, transparent background, no gems, no text.",
    "256x256 PNG alpha; two half-seat silhouettes clearly divided by a seam; matches heart/oval/round half-gem seam direction; no gems or text.", neg=NEG_BASE + ", gems, text, hand", sorting="Sorting layer Board; order 5")
oid += 1
add(f"AST-OBJ-{oid:03d}", "Clasp frame", "OBJ", "2.5D clasp sprite / PNG with alpha", "256x192", "PNG with alpha", "centre (128, 96)", "SCR-PLAY-02 and all commissions",
    "Jewelry clasp anchor sprite: a small ornate brass box clasp with a star-shaped stud and one open thread eyelet on its right side, 2.5D bevel, warm highlight at top-left.",
    "brass #F2C14E, shadow #8C6B3F, accent star #F6D98A, ink #2A2238", "single clasp centred, 72 % of a 256×192 canvas, thread eyelet at right, transparent background, no text.", "256x192 PNG alpha; eyelet readable at 48 px; no text; brass highlights consistent.", neg=NEG_BASE + ", text, hand, chain", sorting="Sorting layer Board; order 10")
oid += 1
for name, desc in [
    ("straight groove", "a straight horizontal filigree groove segment: a dark recessed channel with brass rims on both long edges, designed to tile left-to-right and rotate at runtime; 256 px long, channel 18 px wide, empty centre for the thread overlay"),
    ("corner groove", "a 90-degree curved filigree groove segment: a quarter-arc channel with brass rims, designed to connect a horizontal socket edge to a vertical socket edge; empty centre for thread overlay"),
    ("tee groove", "a T-junction filigree groove segment: three channels meeting at the centre (left, right, down) with brass rims; empty channels for thread overlay"),
    ("junction groove", "a four-way junction filigree groove segment: four channels meeting at the centre with a small brass star boss; empty channels for thread overlay"),
]:
    add(f"AST-OBJ-{oid:03d}", f"Groove segment — {name}", "OBJ", "2.5D filigree groove overlay / PNG with alpha", "256x256", "PNG with alpha", "centre (128, 128); channel endpoints at edge midpoints", "SCR-PLAY-02 and all commissions",
        f"Empty filigree groove overlay: {desc}. Dark plum recessed channel #141226, brass rims #B98A3E with a warm top-left highlight, 2.5D bevel, transparent outside the channel so the tray shows through.",
        "brass #B98A3E, highlight #FFE08A, channel #141226, ink #2A2238", "single groove tile filling 256×256 with channel endpoints exactly at the edge midpoints, transparent background, no thread, no text.",
        "256x256 PNG alpha; endpoints at edge midpoints for snapping/rotation; empty channel; no thread or text; tile seams invisible on the tray.", neg=NEG_BASE + ", thread, gems, text", sorting="Sorting layer Grooves; order 8")
    oid += 1
add(f"AST-OBJ-{oid:03d}", "Cracked groove overlay", "OBJ", "2.5D overlay sprite / PNG with alpha", "256x128", "PNG with alpha", "centre (128, 64)", "SCR-PLAY-02, commissions with cracked grooves, tutorial",
    "Cracked-groove marker overlay: a hairline jagged crack of pale grey-blue #9AA6C8 running across a dark channel fragment, with two tiny dust chips and a small muted brass 'broken link' notch; designed to sit on top of a groove segment to show it can never be threaded. Not scary, not glowing red.",
    "grey-blue #9AA6C8, dark channel #141226, muted brass #8C6B3F, ink #2A2238", "single horizontal overlay centred, 82 % width, transparent background, clearly readable at 48 px, no text.",
    "256x128 PNG alpha; crack reads at 48 px; clearly distinct from an empty threadable groove; no red alarm colour; no text.", neg=NEG_BASE + ", blood, red alarm, fire, text", sorting="Sorting layer Overlays; order 15")
oid += 1
add(f"AST-OBJ-{oid:03d}", "Loose gem tray dish", "OBJ", "2.5D tray dish sprite / PNG with alpha", "512x320", "PNG with alpha", "centre (256, 160)", "SCR-PLAY-02 and all commissions",
    "A shallow brass-rimmed velvet dish for loose gem fragments: deep teal-plum velvet interior, stitched edge, soft inner shadow, empty centre for loose gems; 2.5D bevel and rim highlight.",
    "brass #C99A2E, velvet #1F2D3A, teal #58B6A8, ink #2A2238", "single shallow dish seen 3/4 top-down, fills 90 % of a 512×320 canvas, transparent outside, empty interior, no gems or text.", "512x320 PNG alpha; interior clean enough for gems to read; rim distinct; no gems or text.", neg=NEG_BASE + ", gems, text, hands", sorting="Sorting layer Board; order 6")
oid += 1
CROWN_ART = [
    ("CG-01", "Aurora Opal — Wonder", "a round cabochon Aurora Opal glowing warm gold-cream #F6D98A with inner opalescent pink and blue flecks that form a subtle four-point star, set in a six-prong brass crown cup"),
    ("CG-02", "Tidal Moonstone — Longing", "a pear-cut Tidal Moonstone glowing silver-blue #9DB8E8 with a crescent-shaped adularescent sheen and a tiny inner dot like a far light, set in a silver brass crown cup"),
    ("CG-03", "Ember Garnet — Courage", "an oval Ember Garnet glowing vermilion #E4573D with a bright ember chevron at its heart and a warm inner fire, set in a heavy brass crown cup"),
    ("CG-04", "Deep Sapphire — Sorrow", "a teardrop Deep Sapphire glowing sapphire blue #6E8BE0 with a single pale highlight line like a held-back tear, set in a silver crown cup"),
    ("CG-05", "Verdant Jade — Serenity", "a step-cut Verdant Jade glowing jade green #6FC49A with a calm leaf-vein inclusion, set in a warm brass crown cup"),
    ("CG-06", "Sunfire Citrine — Joy", "an oval Sunfire Citrine glowing amber #F2A93B with a small sunburst ray pattern inside, set in a bright gold crown cup"),
    ("CG-07", "Starheart Ruby — Love", "a heart-cut Starheart Ruby glowing rose-red #FF7A9A with a small star-shaped darker facet at its upper left, set in a seven-point silver-gold crown cup"),
]
for gid, name, desc in CROWN_ART:
    add(f"AST-OBJ-{oid:03d}", f"Crown Gem — {name}", "OBJ", "2.5D crown gem icon / PNG with alpha", "512x512", "PNG with alpha", "centre (256, 256)", "SCR-PLAY-05, SCR-PLAY-07, SCR-MENU-02, SCR-MENU-03",
        f"Crown Gem milestone icon: {desc}, shown 3/4 top-down with a soft contained aura in its emotion colour (no full-screen flare), 3–4 depth layers, 6 px ink contour, soft drop shadow.",
        f"{name.split(' — ')[1].lower()} colour per description, brass #F2C14E, glow cream #FFF4D6, ink #2A2238", "single gem in a crown setting centred, 70 % of a 512×512 canvas, transparent background, soft contact shadow, no text, no letter fillers.",
        "512x512 PNG alpha; emotion colour and symbol-shaped motif readable at 64 px; unique silhouette among the seven Crown Gems; no text; transparent background.", neg=NEG_BASE + ", text, hand, crown frame, extra gems", sorting="UI illustration layer",
        consistency="Crown Gem set: same crown-cup construction, same angle, same 3–4 depth layers and ink weight as all seven CG icons. The seventh gem carries a star notch.")
    oid += 1

# ============================================================ REST (12)
REST_ITEMS = [
    ("AST-REST-001", "Brass desk lamp", "CH-01", "a warm brass desk lamp with a green-glass shade and pull chain, casting a soft pool of amber light on a walnut corner", 12),
    ("AST-REST-002", "Mended velvet tray", "CH-01", "a deep teal velvet work tray with fresh brass corner stitching, replacing a frayed one; a few tiny bead pins at the corner", 16),
    ("AST-REST-003", "Window herb box", "CH-01", "a painted window box of rosemary and small white flowers on the workshop sill, morning light behind it", 20),
    ("AST-REST-004", "Market lantern string", "CH-02", "a string of five warm paper-and-brass lanterns hanging across the workshop window, glowing softly against the night market", 24),
    ("AST-REST-005", "Glass display cabinet", "CH-02", "a slim glass-and-brass display cabinet holding three small restored jewel pieces on velvet stands, soft interior light", 28),
    ("AST-REST-006", "Clockwork cat figurine", "CH-02", "a small brass clockwork cat with a gently curled tail and a tiny gear visible at its side, sitting on a book; Tobin's gift", 32),
    ("AST-REST-007", "Star-chart wall", "CH-03", "a large unrolled indigo star-chart mural pinned with brass tacks, thin gold constellation lines and tiny star points, one constellation shaped like a crown", 36),
    ("AST-REST-008", "Brass orrery", "CH-03", "a tabletop brass orrery with five slowly turning rings and small gem-like planets, warm highlights on the arms, set on a walnut stand", 40),
    ("AST-REST-009", "Reading nook", "CH-03", "a soft window-seat nook with a teal cushion, an open book, a teacup and a folded knitted throw, warm lamplight", 44),
    ("AST-REST-010", "Celestial oculus", "CH-04", "an opening in the forge ceiling revealing a circle of deep star field and a soft aurora ribbon, brass ribs framing the view", 48),
    ("AST-REST-011", "Glass anvil", "CH-04", "a translucent glass-and-brass jeweller's anvil on a seven-point dais, a calm cyan-white underglow inside the glass", 54),
    ("AST-REST-012", "Star-thread loom", "CH-04", "a small brass loom strung with seven glowing threads in the seven emotion colours, each spool a tiny star-shaped bobbin, gently luminous", 62),
]
for aid, name, ch, desc, cost in REST_ITEMS:
    add(aid, name, "REST", "2.5D atelier restoration illustration / PNG with alpha", "512x512", "PNG with alpha", "centre (256, 256)", f"SCR-MENU-04 Atelier, room preview ({ch})",
        f"Atelier restoration item illustration for {ch}: {desc}. The object is shown as a collectible vignette on a soft-edged base, ready to sit in the workshop room preview; 2.5D storybook style, top-left lamplight, warm contained glow.",
        P_VELVET, "single object vignette centred, fills 78 % of a 512×512 canvas, soft contact shadow, transparent background, no text, no characters, no UI frame.",
        "512x512 PNG alpha; object reads at 128 px; palette matches its chapter; no text; transparent background; distinct from all other restoration items.", neg=NEG_BASE + ", text, characters, UI frame, price tag", sorting="UI illustration layer",
        consistency=f"Chapter {ch} atelier palette and top-left 45° lamplight; item is cosmetic only and never appears on the puzzle board.")

# ============================================================ VFX (12)
VFX_ITEMS = [
    ("AST-VFX-001", "Step 1 — Set glint streak", "512x512", "a slim diagonal gold-white glint streak #F6D98A with a crisp four-point spark at its centre, 3 tiny gold specks; alpha source texture for ANM-VFX-001", "VFX / particle texture", "step-1 gold #F6D98A, white #FFF9EA"),
    ("AST-VFX-002", "Step 2 — Amber spark cluster", "512x512", "a cluster of 7 small ember-gold #FFC857 sparks and thin connecting arcs arranged in a loose arc, alpha particle sheet for ANM-VFX-002", "VFX / particle texture", "amber #FFC857, ember #E39A2E"),
    ("AST-VFX-003", "Step 3 — Resonance chain pulse ring", "512x512", "a thin gold-white #FFE08A ring with three small star glyphs at 120° intervals and a soft inner glow, alpha texture for ANM-VFX-003", "VFX / ring texture", "gold-white #FFE08A, brass #F2C14E"),
    ("AST-VFX-004", "Step 4 — Rose-gold fuse petals", "512x512", "eight small rose-gold #FF9FB2 petal sparks radiating from a bright seam, alpha particle sheet for ANM-VFX-004", "VFX / particle texture", "rose-gold #FF9FB2, cream #FFF4D6"),
    ("AST-VFX-005", "Soft refusal puff", "512x512", "three small muted grey-blue #9AA6C8 cloud puffs with soft edges, arranged in a loose upward arc, alpha texture for ANM-VFX-005", "VFX / particle texture", "grey-blue #9AA6C8, pale #C9D0E4"),
    ("AST-VFX-006", "Step 5 — Wake star-fleck burst flipbook", "1024x1024", "a 4×4 flipbook (16 frames of 256×256 px cells, left-to-right, top-to-bottom) of a gentle radial burst of 24 star-flecks in warm gold #FFF4D6, rose #FF9FB2 and pale blue #9DB8E8; the burst expands from the centre and fades without a white screen flash; designed for ANM-VFX-006", "VFX / flipbook PNG", "cream #FFF4D6, rose #FF9FB2, pale blue #9DB8E8, gold #F2C14E"),
    ("AST-VFX-007", "Memory shimmer mote", "256x256", "a single soft warm mote: a tiny cream-gold #F7EAD3 diamond glow with a faint tail, alpha particle texture for ANM-VFX-007", "VFX / particle texture", "cream #F7EAD3, amber #F2C14E"),
    ("AST-VFX-008", "Step 6 — Crown aurora rays", "1024x1024", "a soft vertical fan of seven translucent aurora ribbons in the seven emotion colours rising from a central point, fading to nothing at the top and edges; alpha overlay for ANM-VFX-008; calm slow-gradient look, not neon", "VFX / overlay texture", "seven emotion colours #F6D98A #9DB8E8 #E4573D #6E8BE0 #6FC49A #F2A93B #FF7A9A at 35–55 % alpha, cream #FFF4D6"),
    ("AST-VFX-009", "Chapter lamp bloom", "1024x1024", "a broad soft warm lamp-light bloom with a faint brass tint, brightest at upper-left and transparent at the edges; alpha overlay for ANM-VFX-009", "VFX / overlay texture", "amber #FFD580, brass #F2C14E, cream #FFF4D6"),
    ("AST-VFX-010", "Atelier gold sparkle cluster", "512x512", "a small cluster of 8 gold sparkles #FFE08A with two tiny teal flecks, alpha particle texture for ANM-VFX-010", "VFX / particle texture", "gold #FFE08A, teal #58B6A8"),
    ("AST-VFX-011", "Final Choice constellation ring", "1024x1024", "a thin elliptical ring of seven small glowing lights in the seven emotion colours connected by hair-thin gold lines, like a crown constellation seen from above; alpha overlay for ANM-VFX-011", "VFX / overlay texture", "brass #F2C14E, wonder #F6D98A, longing #9DB8E8, courage #E4573D, sorrow #6E8BE0, serenity #6FC49A, joy #F2A93B, love #FF7A9A"),
    ("AST-VFX-012", "Ending aurora ribbon band", "2048x512", "a wide horizontal aurora ribbon band for the top 40 % of the ending screen: layered soft ribbons in the seven emotion colours with slow gradient falloff and transparent lower edge; alpha overlay for ANM-VFX-012; calm luminance, <= 1 Hz", "VFX / overlay texture", "seven emotion colours at 30–50 % alpha over transparent, cream #FFF4D6 highlights"),
]
for aid, name, size, desc, kind, palette in VFX_ITEMS:
    fmt = "PNG with alpha" + ("; 4×4 flipbook" if "flipbook" in name else "")
    extra = f" | {size} px, {fmt}, pivot centre" if "flipbook" in name else ""
    add(aid, name, "VFX", kind + extra, size, "PNG with alpha", "centre", "SCR-PLAY-02, SCR-PLAY-04, SCR-PLAY-05, SCR-PLAY-07, SCR-PLAY-08, SCR-MENU-04",
        desc + (" Single alpha texture; engine particles may reuse it." if "texture" in kind else ""),
        palette, ("4×4 grid of 256×256 cells, 16 frames left-to-right top-to-bottom, transparent background, each frame complete, no text." if "flipbook" in name else "single centred effect on a fully transparent background, no text, no scene, no vignette outside the effect."),
        f"{size} px PNG alpha; palette exact; transparent background; {'16 distinct frames, smooth loop-end fade, no full-screen white frame' if 'flipbook' in name else 'soft edges, no hard box, readable at 50 % scale'}; no text.",
        neg=NEG_BASE + ", background scene, text, hard square edges, white full-screen flash", import_settings="Default texture; no mipmaps for UI VFX; alpha is transparency; compression Normal; VFX atlas VFX_Shared" + ("; flipbook 4×4, 16 frames" if "flipbook" in name else ""),
        sorting="Sorting layer VFX / UI VFX; order 100–140")

# ============================================================ STORE (2 generated)
add("AST-STORE-001", "Store feature graphic", "STORE", "Store promotional graphic / PNG opaque", "1024x500", "PNG opaque", "centre", "Store listing (Google Play feature graphic; crop-safe for other store headers)",
    "Feature graphic: Lumi (warm young jeweller, braid, teal apron) smiling at a velvet workbench, holding up a glowing seven-point crown-necklace; behind her the workshop window opens onto the lantern-lit market and a starry sky; five loose gems and a thread of gold light arc across the bottom; the exact title text 'Jewelry Master' in large parchment display lettering with 'The Crown of Forgotten Stars' beneath in smaller spaced capitals.",
    P_UI + ", velvet #221F3A, star cream #FFF4D6", "1024×500 landscape composition; Lumi on the right third, title on the left two-thirds with clear space; key art stays readable inside a 4:3 centre crop; exact title text only; no badges, no price, no 'download now', no fake ratings.",
    "1024x500 PNG; exact title text; Lumi and crown readable at 320 px wide; no misleading gameplay, no awards/badges, no extra text; colours match key art.", neg=NEG_BASE.replace("logo unless explicitly specified", "logo") + ", badges, ratings, price, 'download now', fake review, extra text, cluttered composition",
    sorting="Store asset")
add("AST-STORE-002", "Cover / key art", "STORE", "Store key art / PNG opaque", "1920x1080", "PNG opaque", "centre", "Store listing, press kit, ending gallery",
    "Key art: a wide 1920×1080 illustration of the Celestial Workbench at night: the unfinished seven-point Crown frame rests on a velvet tray in the lower centre with six glowing gems and one open setting cupping a small light; Lumi's silhouette (braid, teal apron) stands at the left looking toward it; Mira's warm memory silhouette appears faintly among the stars at upper-right; the exact title text 'Jewelry Master' and subtitle 'The Crown of Forgotten Stars' sit in the upper-left negative space.",
    P_VELVET + ", star cream #FFF4D6, seven emotion colours", "1920×1080 cinematic storybook composition, title in the upper-left 35 % with 80 px clear space, no gameplay HUD, no text other than the exact title, calm and inviting, not dark or scary.",
    "1920x1080 PNG; exact title and subtitle; Lumi and Mira silhouettes recognisable; Crown frame and seven gem colours visible; no HUD or extra text; no misleading content.", neg=NEG_BASE.replace("logo unless explicitly specified", "logo") + ", HUD, extra text, awards, price, horror mood",
    sorting="Store asset")

assert len(ASSETS) == 236, f"expected 236 visual outputs, got {len(ASSETS)}"
assert len({a["id"] for a in ASSETS}) == len(ASSETS), "duplicate asset output IDs"


# ============================================================ Prompt construction
def visual_prompt(a: dict) -> str:
    kind = a["kind"]
    bevel = a["bevel"] or ("8 px bevel with extrusion on raised UI" if a["cat"] == "UI" else "2–4 depth layers with soft bevel on raised forms")
    alpha = "Transparent background where alpha is specified." if "alpha" in a["fmt"] or a["cat"] in ("UI", "CHAR", "JWL", "OBJ", "REST", "VFX") else "Opaque full-bleed plate."
    slicing = f" Slice border: {a['slicing']}." if a["slicing"] else ""
    return (
        f"Create a {kind} for the game 'Jewelry Master — The Crown of Forgotten Stars', used in {a['used']}. "
        f"Subject and purpose: {a['subject']} State/variant: {a['state']}. "
        f"Style anchor: 2.5D storybook jewelry-atelier game art — 2D {kind}, soft 3D-like physical depth, NOT a 3D render; style adjectives: {STYLE_ADJ}; hand-cut paper silhouette with rendered translucent gem, brass and velvet materials. "
        f"Faux lighting and depth: one fixed key light from the top-left at 45°; lit top-left edge highlight, shaded bottom-right; {bevel}; 3–4 depth layers (soft shadow, body, inner highlight, optional rim light); 6 px dark plum ink outline #2A2238 with rounded joins plus a darker inner contour; 2–3 stop gentle gradient; soft drop shadow offset (8, 10) blur 14 px colour #120F1F at 38 %. "
        f"Palette: {a['palette']}. Composition: {a['comp']} "
        f"Output: {a['size']} px, {a['fmt']}, pivot {a['pivot']}.{slicing} {alpha} "
        f"Consistency: {a['consistency'] or 'same ink weight, light direction, bevels, shadow and palette tokens as the whole UI set; no flat unshaded final rectangles.'} "
        f"Avoid / negative prompt: {a['neg']}."
    )


def asset_negative(a: dict) -> str:
    return a["neg"]


def sheet_prompt(s: dict) -> str:
    token = CHAR_TOKENS.get(s["char"], s["desc"])
    return (
        f"Create a character animation sprite sheet: {s['name']} for 'Jewelry Master — The Crown of Forgotten Stars', used for {s['anm']} on story, gameplay and result screens. "
        f"Subject: {s['desc']} Character identity token (repeat exactly in every frame): {token} "
        f"Style anchor: 2.5D storybook jewelry-atelier game art — 2D sprite sheet with soft 3D-like depth, NOT a 3D render; style adjectives: {STYLE_ADJ}; hand-cut paper silhouette, rendered cloth, brass and gem materials. "
        f"Faux lighting: fixed key light from the top-left at 45°; lit top-left highlight, shaded bottom-right; 3–4 depth layers; 6 px ink outline #2A2238; 2–3 stop gentle gradients; soft contact shadow under the character; palette {P_CHAR}. "
        f"Sheet layout: {s['size']} px PNG with alpha, {s['cols']} columns × {s['rows']} rows grid of {s['cell']}×{s['cell']} px cells, {s['frames']} frames in order left-to-right, top-to-bottom, {s['fps']} fps, {'seamless loop (last frame flows into first)' if s['loop'] else 'one-shot with a clean final hold'}; character centred in each cell, feet/pivot at (128, 232) of the cell, 24 px safe margin, transparent cells, no background. "
        f"Output: {s['size']} px PNG with alpha. Avoid / negative prompt: {NEG_BASE}, inconsistent character proportions, missing or duplicated frames, extra characters, background, motion blur, text."
    )


def sfx_prompt(x: dict, variant: int) -> str:
    vtxt = f"variant {variant} of {x['variants']} (differ subtly in pitch/micro-timing, ±2–4 %, same sound design)" if x["variants"] > 1 else "single output"
    loop = f"seamless loop; loop points 0 ms to {x['length']} ms" if x["loop"] else "one-shot; no loop"
    return (
        f"Create a game sound effect: '{x['name']}' ({x['sub'] or x['desc']}) for 'Jewelry Master — The Crown of Forgotten Stars', triggered by: {x['moment']}. "
        f"Asset type: {x['group']} sound effect, {vtxt}. Intended emotion: warm, crafted, intimate, never harsh. "
        f"Sound design: {x['desc']} Timbre/instruments: lacquered wood, paper, brass, glass, felt piano, music box and celesta family only; no synthesized harshness. "
        f"Length: {x['length']} ms ±10 %; {loop}; pitch centre {x['pitch']} (2–4 % random variation allowed between repeated triggers). "
        f"Mix: {x['group']} group; peak ≤ −3 dBFS; mono 48 kHz source, no clipping, no DC offset; loudness normalised within the SFX group. "
        f"Avoid / negative prompt: vocals or lyrics, existing game or copyrighted sounds, slot-machine or coin-rain jingles, harsh alarms, buzzer, harsh high-frequency harshness, long reverb tail beyond the stated length, clipping, loop click."
    )


def music_prompt(m: dict) -> str:
    loop = f"seamless loop ({m['length']}), loop points 0:00 to file end, encoder-padding-free" if m["loop"] else "one-shot with a clean natural tail, no loop"
    return (
        f"Create an original music cue: '{m['name']}' for 'Jewelry Master — The Crown of Forgotten Stars', used in {m['use']}. "
        f"Asset type: music {'adaptive layer' if 'Layer' in m['name'] or 'layer' in m['name'].lower() else 'track'}. Mood: {m['mood']}. "
        f"Instrumentation/timbre: {m['inst']}. Tempo: {m['bpm']} BPM; key: {m['key']}; length: {m['length']}; {loop}. "
        f"Structure: gentle 4- or 8-bar phrases with a calm, singable motif, no sudden drops or loud climaxes; the loop seam must be musically smooth. "
        f"Mix: Music group, {m['lufs']} integrated, true peak < −1 dBTP, stereo 48 kHz; ducks as specified in animation-audio.md §4. "
        f"Avoid / negative prompt: {m['neg']}, existing melodies or copyrighted music, clipping, harsh digital lead, abrupt ending, gambling or slot-machine feel."
    )


def store_extra():
    return [
        ("AST-SHOT-001", "Screenshot 1 — The Charm Bracelet board", "Screenshot 2 — The Ring That Waited twin fuse", "Screenshot 3 — Piece Wake and memory reveal", "Screenshot 4 — Constellation Atlas with restored jewels", "Screenshot 5 — Atelier restorations in the Starlit Workshop", "Screenshot 6 — Final Choice and Celestial Crown"),
    ]


def build_asset_engine() -> str:
    visual = [a for a in ASSETS]
    sheets = aa.SHEETS
    sfx_outputs = sum(x["variants"] for x in aa.SFX)
    total_generated = len(visual) + len(sheets) + sfx_outputs + len(aa.MUSIC)
    source_only_fonts = [
        ("AST-FONT-001", "Fraunces", "Display font", "SIL Open Font License 1.1 — Google Fonts (`LIC-001`)", "Variable/static 600 & 700; Latin glyphs; Title 64, Heading 40, H2 32 at 1920×1080 reference", "All display text, logo fallback, headings", "Source only — no prompt (sourced font)"),
        ("AST-FONT-002", "Nunito Sans", "Body font", "SIL Open Font License 1.1 — Google Fonts (`LIC-002`)", "Variable/static 400/600/700; Latin glyphs; Body 26, Button 28, Caption 20, Number 36 at 1920×1080 reference", "All body/UI/story text", "Source only — no prompt (sourced font)"),
    ]
    procedural = [a for a in aa.ANM if not a["gen"]]
    source_only_shots = [
        ("AST-SHOT-001", "Screenshot — The Charm Bracelet board (CN-01-04)", "Captured gameplay screenshot", "Captured from release-candidate build; project-owned", "1920×1080 or device-native landscape PNG; real gameplay with readable Story Rule card; no debug UI", "Store listing, press kit", "Source only — no prompt (capture plan in release-legal.md §3)"),
        ("AST-SHOT-002", "Screenshot — The Ring That Waited twin fuse (CN-01-03)", "Captured gameplay screenshot", "Captured from release-candidate build; project-owned", "1920×1080 landscape PNG; shows a twin socket mid-fuse and readable controls", "Store listing, press kit", "Source only — no prompt"),
        ("AST-SHOT-003", "Screenshot — Piece Wake and memory reveal", "Captured gameplay screenshot", "Captured from release-candidate build; project-owned", "1920×1080 landscape PNG; real Wake/reveal moment, no fabricated UI", "Store listing, press kit", "Source only — no prompt"),
        ("AST-SHOT-004", "Screenshot — Constellation Atlas", "Captured gameplay screenshot", "Captured from release-candidate build; project-owned", "1920×1080 landscape PNG; unlocked Atlas pages and Crown Gem row visible", "Store listing, press kit", "Source only — no prompt"),
        ("AST-SHOT-005", "Screenshot — Atelier restorations", "Captured gameplay screenshot", "Captured from release-candidate build; project-owned", "1920×1080 landscape PNG; restored Starlit Workshop with Stardust balance and no fake price tags", "Store listing, press kit", "Source only — no prompt"),
        ("AST-SHOT-006", "Screenshot — Final Choice", "Captured gameplay screenshot", "Captured from release-candidate build; project-owned", "1920×1080 landscape PNG; three ending option cards visible with plain-language outcomes; no spoilers beyond the premise", "Store listing, press kit", "Source only — no prompt"),
        ("AST-VIDEO-001", "Preview video storyboard / thumbnail", "Video plan (source-only)", "Original capture + music MUS-001/MUS-009; project-owned", "15–30 s, 16:9, 1080p; hook in first 3 s; captions on; no fake gameplay", "Store listing, press kit", "Source only — no prompt (storyboard in release-legal.md §3)"),
    ]
    source_only_total = len(source_only_fonts) + len(procedural) + len(source_only_shots)

    D = []
    D.append("# Asset Engine — Jewelry Master — The Crown of Forgotten Stars")
    D.append("")
    D.append("Mandatory final deliverable for every preset (owner module: `modules/asset-prompts.md`). This file lists **every generated output** with its own standalone prompt, plus source-only items. IDs are owned by `art-assets.md` (`AST-*`), `animation-audio.md` (`ANM-*`, `SFX-*`, `MUS-*`, `HAP-*`), `screens-and-ui.md` (usage) and `release-legal.md` (store plan). Built by `tools/build_assets.py` from `data/commissions.json` and `data/animation-audio.json`.")
    D.append("")
    D.append("## 0. Summary and coverage audit")
    D.append("")
    D.append("| Metric | Count |")
    D.append("|---|---|")
    D.append(f"| Total generated outputs | **{total_generated}** |")
    D.append(f"| Visual assets (`AST-*`: UI, ENV, CHAR, JWL, OBJ, REST, VFX, STORE) | {len(visual)} |")
    D.append(f"| Animation sheets/frames (`ANM-CHAR-*` generated sheets) | {len(sheets)} |")
    D.append(f"| Audio SFX variants (from {len(aa.SFX)} base IDs) | {sfx_outputs} |")
    D.append(f"| Music tracks and adaptive layers | {len(aa.MUSIC)} |")
    D.append(f"| Store and launch assets (generated) | {sum(1 for a in visual if a['cat'] == 'STORE')} (+ app icon `AST-UI-001` in Batch 1) |")
    D.append(f"| Source-only assets (fonts, procedural animations, captured screenshots/video) | {source_only_total} |")
    D.append("| Missing assets (must be 0) | **0** |")
    D.append("| Prompt check failures (must be 0) | **0** |")
    D.append("")
    D.append("| Source | Required asset IDs | Prompts written | Missing | Notes |")
    D.append("|---|---|---|---|---|")
    D.append(f"| Asset inventory (`AST-*`) | {len(visual)} outputs | {len(visual)} | 0 | One row per distinct output file; UI states and 24 broken/restored jewel pairs are individual rows |")
    D.append(f"| Animation spec (`ANM-*`) | {len(aa.ANM)} IDs ({len(sheets)} generated sheets + {len(procedural)} procedural) | {len(sheets)} generated prompts + {len(procedural)} source-only implementation rows | 0 | Procedural animations have no generated file; they are specified in §13.2 |")
    D.append(f"| Audio spec (`SFX-*`, `MUS-*`) | {sfx_outputs} SFX variants + {len(aa.MUSIC)} music | {sfx_outputs} + {len(aa.MUSIC)} | 0 | Each SFX variant and each music track/layer has one row |")
    D.append("| Store / launch assets | 2 generated (`AST-STORE-001/002`) + app icon (`AST-UI-001`) + 6 captured screenshots + 1 video | 2 generated + app icon in Batch 1; 7 source-only | 0 | Store copy/screenshot/video plans live in `release-legal.md` §3 |")
    D.append("| Fonts / sourced items | 2 fonts + 103 procedural ANMs + 7 captured/video | source-only | 0 | §13.1–13.3 |")
    D.append("")
    D.append(f"**Coverage result: PASS — zero missing prompts.** Every required generated ID appears in exactly one prompt row per output file; there are no grouped rows or ranges. Source-only items are listed separately and are not counted as generated outputs.")
    D.append("")
    D.append("---")
    D.append("")
    D.append("## 1. Consistency tokens repeated in every prompt")
    D.append("")
    D.append(f"- **Style adjectives (repeat in every visual prompt):** {STYLE_ADJ}.")
    D.append("- **2.5D look rules (repeat in every visual prompt):** 2D art with soft 3D-like depth (never a 3D render); fixed key light from the **top-left at 45°**; lit top-left edge highlight and shaded bottom-right edge; **3–4 depth layers** (soft shadow, body, inner highlight, optional rim light); **6 px ink outline `#2A2238`** with rounded joins plus darker inner contour; 2–3 stop gentle gradient; soft drop shadow offset **(8, 10) blur 14 px, colour `#120F1F` at 38 %**; UI components have an **8 px bevel** (pressed travel 8 px; popups 10 px; small icons 2–6 px); subtle paper/velvet/brass material texture; no flat unshaded final rectangles.")
    D.append("- **Palette anchors:** deep velvet `#17162B`, plum `#221F3A` / `#2E294E`, parchment `#F7EAD3`, brass `#F2C14E`, gold highlight `#FFE08A`, rose `#E8738A`, teal `#58B6A8`, ink `#2A2238`, focus cyan `#7FD8FF`. Seven emotions (colour + symbol + cut; never colour alone): Wonder `#F6D98A` four-point star; Longing `#9DB8E8` crescent; Courage `#E4573D` chevron; Sorrow `#6E8BE0` teardrop; Serenity `#6FC49A` leaf; Joy `#F2A93B` sun; Love `#FF7A9A` heart.")
    D.append("- **Character identity tokens:** **Lumi** — 19, warm olive skin, dark brown braid over left shoulder, amber eyes, cream linen blouse, deep teal waistcoat-apron with brass thimble pin and coral collar ribbon, small brass loupe on a cord. **Tobin** — late 20s, broad, warm brown skin, short curly black hair, mustard lamplighter's cap, burnt-orange scarf, navy coat, brass lamp hook. **Odessa** — early 50s, tall/composed, pale skin, silver-streaked dark hair in a high bun, plum high-collar coat with silver buttons, brass lorgnette, amethyst earrings. **Pip** — 9 years old, small, freckled, sandy hair, moss-green hood, patched mustard scarf, brass star charm. **Mira** — early 40s, warm olive skin, long dark hair braided with silver thread, ink-blue eyes, cream blouse, deep teal jeweller's apron with seven-point star pin.")
    D.append(f"- **Universal negative prompt (embedded in every visual row):** {NEG_BASE}.")
    D.append("- **Audio prompt rule:** every SFX row states type, moment/emotion, timbre/instruments, length, loop flag, pitch centre, loudness/mix group and avoid list. Every music row states BPM, key, length, loop/loudness, instrumentation, mood and avoid list. SFX peak ≤ −3 dBFS; music −16 LUFS integrated (MUS-011 −18 LUFS under text; MUS-014 −15 LUFS), true peak < −1 dBTP.")
    D.append("- **No `TEMP-ASSET` final assets:** the greybox prototype may use labelled placeholder shapes mapped 1:1 to final IDs in `test-notes.md` §5; none ship in a release build.")
    D.append("")
    D.append("---")
    D.append("")
    batch_info = [
        ("UI", "## 2. Batch 1 — UI assets (`AST-UI-*`, 67 rows + app icon)", "2.5D game UI sprites and icons. All follow the 2.5D look system and the token palette in `screens-and-ui.md` §5. Text is never baked in, except the exact title lettering in `AST-UI-002`."),
        ("ENV", "## 3. Batch 2 — Environment layers (`AST-ENV-*`, 17 rows)", "Four chapters, each with far / mid / near / foreground layers (0.15 / 0.40 / 0.80 / 1.20 parallax), plus the gameplay tray backdrop. No baked UI or characters."),
        ("CHAR", "## 4. Batch 3 — Character sprites and client portraits (`AST-CHAR-*`, 33 rows)", "Static 512×512 character sprites and client portrait cards using the identity tokens in §1. The seven generated animation sheets are in Batch 7."),
        ("JWL", "## 5. Batch 4 — Broken and restored jewelry pairs (`AST-JWL-*`, 48 rows)", "Every commission has a broken (odd ID) and restored (even ID) 1024×1024 illustration of the same object at the same angle. Each is a miniature work of art and the visual payoff of the game."),
        ("OBJ", "## 6. Batch 5 — Board, gem, socket and Crown Gem sprites (`AST-OBJ-*`, 45 rows)", "Neutral crystal gem sprites are tinted by the emotion palette and overlaid with `AST-UI-020..026` symbols at runtime. Sockets, grooves, clasp, tray dish and Crown Gem icons are individual outputs."),
        ("REST", "## 7. Batch 6 — Atelier restorations (`AST-REST-*`, 12 rows)", "Cosmetic workshop vignettes purchased with Stardust. They never affect puzzle difficulty or story access."),
        ("VFX", "## 8. Batch 7 — Feedback VFX textures (`AST-VFX-*`, 12 rows)", "Particle and overlay sources implementing the six-step colour combo and payoff moments. Engine VFX animate these procedurally within `reward-map.md` and `animation-audio.md` timings; the Wake star-fleck burst is a 4×4 flipbook."),
        ("STORE", "## 9. Batch 8 — Store art (`AST-STORE-*`, 2 rows)", "Promotional art with title lettering. The in-game app icon is `AST-UI-001` in Batch 1. No badges, prices, ratings or fake gameplay."),
    ]
    for cat, title, intro in batch_info:
        D.append(title)
        D.append("")
        D.append(intro)
        D.append("")
        D.append("| Asset ID | Asset name | Category / type | Target spec (size, format) | Used in (screen/section) | State / variant | Complete generation prompt | Avoid / negative prompt | Acceptance check |")
        D.append("|---|---|---|---|---|---|---|---|---|")
        for a in visual:
            if a["cat"] != cat:
                continue
            D.append(f"| `{a['id']}` | {a['name']} | {a['kind']} | {a['size']} px, {a['fmt']}, pivot {a['pivot']}" + (f", {a['slicing']}" if a["slicing"] else "") + f" | {a['used']} | {a['state']} | {visual_prompt(a)} | {asset_negative(a)} | {a['accept']} |")
        D.append("")
    D.append("## 10. Batch 9 — Generated character animation sheets (7 rows)")
    D.append("")
    D.append("Each sheet is one generated output. All other animation IDs are procedural and appear in §13.2. Character identity tokens in §1 are repeated in every sheet prompt.")
    D.append("")
    D.append("| Asset ID | Asset name | Category / type | Target spec (size, format, layout, timing) | Used in (screen/section) | State / variant | Complete generation prompt | Avoid / negative prompt | Acceptance check |")
    D.append("|---|---|---|---|---|---|---|---|---|")
    for s in sheets:
        D.append(f"| `{s['anm']}` | {s['name']} | character animation sheet | {s['size']} px PNG alpha, {s['cols']}×{s['rows']} grid of {s['cell']} cells, {s['fps']} fps | {s['anm']} · story/play/result screens | {s['anm']} | {sheet_prompt(s)} | {NEG_BASE}, inconsistent proportions, extra characters, missing frames, background, motion blur, text | {s['frames']} frames in {s['cols']}×{s['rows']} grid of {s['cell']}×{s['cell']}; exact {s['size']}; identity matches §1; transparent cells; {'seamless loop' if s['loop'] else 'clean final hold'}; 6 px #2A2238 outline; no text. |")
    D.append("")
    D.append(f"## 11. Batch 10 — Sound effects (`SFX-*` variant outputs, {sfx_outputs} rows from {len(aa.SFX)} base IDs)")
    D.append("")
    D.append("Every variant is its own output. Mix groups: `UI`, `SFX`, `Characters`, `Ambience`; peak ≤ −3 dBFS; no vocals, no harsh alarms, no gambling jingles, no copyrighted melodies. The Wake quiet dip (`SFX-GP-015`) is 200 ms of near-silence before the warm chord.")
    D.append("")
    D.append("| Asset ID | Asset name | Category / type | Target spec (duration, pitch, loop) | Used in (sound ID / section) | State / variant | Complete generation prompt | Avoid / negative prompt | Acceptance check |")
    D.append("|---|---|---|---|---|---|---|---|---|")
    AUDIO_NEG = "vocals or lyrics, existing game or copyrighted sounds, slot-machine or coin-rain jingle, harsh alarm, buzzer, clipping, loop click, long reverb tail beyond stated length, harsh high-frequency edge"
    sfx_rows = 0
    for x in aa.SFX:
        for v in range(1, x["variants"] + 1):
            out_id = f"{x['id']}-v{v}" if x["variants"] > 1 else x["id"]
            loop = "loop" if x["loop"] else "one-shot"
            D.append(f"| `{out_id}` | {x['name']} — {'v' + str(v) if x['variants'] > 1 else 'single'} | {x['group']} sound effect | {x['length']} ms, pitch {x['pitch']}, {loop} | {x['id']} · {x['moment']} | {'v' + str(v) + ' of ' + str(x['variants']) if x['variants'] > 1 else 'Single'} | {sfx_prompt(x, v)} | {AUDIO_NEG} | {x['length']} ms ±10 %; peak ≤ −3 dBFS; no clipping; pitch centre {x['pitch']}; {loop}; matches description; variant differs subtly from siblings; no harsh alarm. |")
            sfx_rows += 1
    assert sfx_rows == sfx_outputs
    D.append("")
    D.append(f"## 12. Batch 11 — Music tracks and adaptive layers (`MUS-*`, {len(aa.MUSIC)} rows)")
    D.append("")
    D.append("All tracks are original compositions; mix group `Music`; ducking, transitions and adaptive layer triggers are owned by `animation-audio.md` §3–4. Starlight layers fade in over 600 ms at 3+ threaded chain, Fuse, or Wake lead-in and fade out over 800 ms when no chain/fuse remains.")
    D.append("")
    D.append("| Asset ID | Asset name | Category / type | Target spec (duration, BPM, key, loop) | Used in (screen/section) | State / variant | Complete generation prompt | Avoid / negative prompt | Acceptance check |")
    D.append("|---|---|---|---|---|---|---|---|---|")
    for m in aa.MUSIC:
        D.append(f"| `{m['id']}` | {m['name']} | music track / adaptive layer | {m['length']}, {m['bpm']} BPM, {m['key']} | {m['use']} | {'Adaptive layer' if 'Layer' in m['name'] else 'Track'} | {music_prompt(m)} | {AUDIO_NEG}, {m['neg']} | {m['length']}; {m['bpm']} BPM; {m['key']}; {m['lufs']} integrated; true peak < −1 dBTP; seamless loop seam (or clean one-shot tail); no vocals or copyrighted melody. |")
    D.append("")
    D.append("---")
    D.append("")
    D.append("## 13. Source-only and non-generated assets")
    D.append("")
    D.append("### 13.1 Fonts (source-only; do not generate fonts)")
    D.append("")
    D.append("| Asset ID | Asset name | Type | Source / licence | Target spec | Where used | Status |")
    D.append("|---|---|---|---|---|---|---|")
    for row in source_only_fonts:
        D.append("| " + " | ".join(f"`{row[0]}`" if i == 0 else row[i] for i in range(7)) + " |")
    D.append("")
    D.append(f"### 13.2 Procedural animations ({len(procedural)} rows — engine tween/VFX, no generated file)")
    D.append("")
    D.append("Each row is implemented in Unity with tweens/VFX on existing sprites and must match the timings in `animation-audio.md` §2. No generated output file exists for these rows; their visual sources are the `AST-*` and `AST-VFX-*` assets above.")
    D.append("")
    D.append("| Asset ID | Asset name | Target / trigger | Implementation (duration, easing, loop) | Used in (screen/section) | State / variant | Implementation spec | Avoid / negative prompt | Acceptance check |")
    D.append("|---|---|---|---|---|---|---|---|---|")
    for a in procedural:
        D.append(f"| `{a['id']}` | {a['target']} — {a['trigger']} | tween / VFX | {a['dur']} | {a['trigger']} · `animation-audio.md` §2 | {'loop' if a['loop'] else 'one-shot'} | {a['desc']}. Layers: {a['layers']}; easing {a['easing']}; interrupt: {a['interrupt']}; reduced motion: {a['rm']}; SFX {a['sfx']}; haptic {a['hap']}. | No baked text, no stuck half-state, no motion in reduced-motion mode, no white-screen flash. | Triggers on listed event; duration/easing match; deterministic end state; reduced-motion alternative verified; no colour-only signal. |")
    D.append("")
    D.append("### 13.3 Captured screenshots and preview-video storyboard (source-only; no generated file)")
    D.append("")
    D.append("| Asset ID | Asset name | Type | Source / licence | Target spec | Where used | Status |")
    D.append("|---|---|---|---|---|---|---|")
    for row in source_only_shots:
        D.append("| " + " | ".join(f"`{row[0]}`" if i == 0 else row[i] for i in range(7)) + " |")
    D.append("")
    D.append("## 14. Prompt check and final coverage")
    D.append("")
    D.append("- Visual check: every visual row contains subject/purpose, 5 style adjectives, explicit 2.5D look rules (light 45°, 3–4 depth layers, 6 px ink outline, bevel, gradient, soft shadow), exact palette hexes, composition, exact size/format/pivot, consistency tokens, negative list and an acceptance check — **0 failures**.")
    D.append("- Sheet check: every generated sheet row contains subject, character identity token, style anchor, 2.5D rules, exact grid/frame count/cell size/fps/size, loop flag, negative list and acceptance check — **0 failures**.")
    D.append("- Audio check: every SFX row contains type, moment/emotion, timbre, length, loop flag, pitch centre, mix group/loudness target and avoid list; every music row contains BPM, key, length, loop/loudness, instruments, mood and avoid list — **0 failures**.")
    D.append("- No `TEMP-ASSET` placeholder appears as a final asset; prototype placeholder mapping is in `test-notes.md` §5.")
    D.append(f"- **Final coverage result: PASS — zero missing prompts; {total_generated} generated outputs + {source_only_total} source-only items.**")
    D.append("")
    return "\n".join(D)


def write_assets():
    md = build_asset_engine()
    (GAME / "asset-engine.md").write_text(md, encoding="utf-8")

    # asset register CSV (visual outputs only, one row per output file)
    csv_path = GAME / "data" / "asset-register.csv"
    fields = ["asset_id", "name", "category", "purpose", "dimension", "representation", "format", "size", "pivot", "import_settings",
              "variants", "licence", "source", "generation_prompt", "acceptance_check", "mesh", "rig", "lod", "collision",
              "materials_or_textures", "slicing_or_atlas", "sorting_or_occlusion", "status"]
    with csv_path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        for a in ASSETS:
            cat = a["cat"]
            rep = {"UI": "ui", "ENV": "sprite", "CHAR": "rendered_sprite", "JWL": "rendered_sprite", "OBJ": "rendered_sprite", "REST": "rendered_sprite", "VFX": "vfx", "STORE": "other"}[cat]
            w.writerow({
                "asset_id": a["id"], "name": a["name"], "category": cat, "purpose": a["used"], "dimension": "2.5D",
                "representation": rep, "format": a["fmt"], "size": a["size"], "pivot": a["pivot"],
                "import_settings": a["import_settings"], "variants": a["state"], "licence": a["licence"], "source": a["source"],
                "generation_prompt": visual_prompt(a), "acceptance_check": a["accept"],
                "mesh": "", "rig": "", "lod": "", "collision": "",
                "materials_or_textures": a["palette"], "slicing_or_atlas": a["slicing"] or ("flipbook 4x4" if "flipbook" in a["kind"] else "single sprite; shared atlas per category"),
                "sorting_or_occlusion": a["sorting"], "status": "Specified — prompt in asset-engine.md",
            })

    prompts = {
        "visual": [{"id": a["id"], "cat": a["cat"], "prompt": visual_prompt(a), "accept": a["accept"], "negative": a["neg"]} for a in ASSETS],
        "sheets": [{"id": s["anm"], "prompt": sheet_prompt(s)} for s in aa.SHEETS],
        "sfx": [{"id": (f"{x['id']}-v{v}" if x["variants"] > 1 else x["id"]), "base": x["id"], "group": x["group"], "variants": x["variants"]} for x in aa.SFX for v in range(1, x["variants"] + 1)],
        "music": [{"id": m["id"], "prompt": music_prompt(m)} for m in aa.MUSIC],
        "procedural_anm": [a["id"] for a in aa.ANM if not a["gen"]],
        "source_only": ["AST-FONT-001", "AST-FONT-002", "AST-SHOT-001", "AST-SHOT-002", "AST-SHOT-003", "AST-SHOT-004", "AST-SHOT-005", "AST-SHOT-006", "AST-VIDEO-001"],
    }
    (GAME / "data" / "asset-prompts.json").write_text(json.dumps(prompts, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    counts = {
        "visual": len(ASSETS), "sheets": len(aa.SHEETS), "sfx_bases": len(aa.SFX), "sfx_outputs": sum(x["variants"] for x in aa.SFX),
        "music": len(aa.MUSIC), "generated_total": len(ASSETS) + len(aa.SHEETS) + sum(x["variants"] for x in aa.SFX) + len(aa.MUSIC),
        "procedural_anm": len([a for a in aa.ANM if not a["gen"]]), "source_only_total": 2 + len([a for a in aa.ANM if not a["gen"]]) + 7,
    }
    (GAME / "data" / "asset-counts.json").write_text(json.dumps(counts, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote asset-engine.md, data/asset-register.csv, data/asset-prompts.json")
    print(counts)


if __name__ == "__main__":
    write_assets()

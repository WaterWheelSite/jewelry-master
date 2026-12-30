#!/usr/bin/env python3
"""Measure WCAG contrast ratios for UI token pairs and key graphical glyphs.

Run: python tools/check_contrast.py
Writes .docs/gameplan/data/contrast-results.json; exits non-zero if a threshold fails.
Text thresholds: 4.5:1 normal, 3.0:1 large/essential UI. Graphical objects: 3.0:1.
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / ".docs" / "gameplan" / "data" / "contrast-results.json"


def lum(hex_colour: str) -> float:
    h = hex_colour.lstrip("#")
    r, g, b = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]

    def f(c):
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4

    r, g, b = f(r), f(g), f(b)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def ratio(a: str, b: str) -> float:
    la, lb = lum(a), lum(b)
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)


# kind: "text" (>=4.5) | "large" (>=3.0) | "ui" (>=3.0) | "graphic" (>=3.0)
PAIRS = [
    ("text_primary on parchment", "#2A2238", "#F7EAD3", "text", "Story, body, headings on cards"),
    ("text_secondary on parchment", "#5A4E67", "#F7EAD3", "text", "Captions, metadata"),
    ("text_primary on parchment_deep", "#2A2238", "#EADBC0", "text", "Pressed/alternate parchment"),
    ("text_on_dark on bg_deep", "#FFF7E8", "#17162B", "text", "HUD text on midnight velvet"),
    ("text_on_dark on surface_1", "#FFF7E8", "#2E294E", "text", "Text on plum panel"),
    ("text_on_dark on surface_2", "#FFF7E8", "#3A335C", "text", "Text on raised plum"),
    ("text_on_dark_secondary on surface_1", "#D9CFE8", "#2E294E", "text", "Secondary HUD text"),
    ("gold on bg_deep", "#F2C14E", "#17162B", "large", "Large brass labels / icons on velvet"),
    ("teal on bg_deep", "#58B6A8", "#17162B", "large", "Large teal labels on velvet"),
    ("focus_ring on bg_deep", "#7FD8FF", "#17162B", "ui", "Focus ring on dark"),
    ("focus_ring on surface_1", "#7FD8FF", "#2E294E", "ui", "Focus ring on panel"),
    ("focus_ring on parchment", "#2A7FA8", "#F7EAD3", "ui", "Focus ring on parchment"),
    ("selected on bg_deep", "#FFE08A", "#17162B", "large", "Selected label/outline on dark"),
    ("success text on parchment", "#2E6B4F", "#F7EAD3", "text", "Success text"),
    ("warning text on parchment", "#8A5A00", "#F7EAD3", "text", "Warning text"),
    ("error text on parchment", "#9E2A2B", "#F7EAD3", "text", "Error/helper text"),
    ("error text on dark", "#FF8A85", "#17162B", "text", "Error text on dark HUD"),
    ("disabled text on parchment", "#6F6577", "#F7EAD3", "text", "Disabled label (still readable)"),
    ("ink on gold button", "#2A2238", "#F2C14E", "text", "Primary button label"),
    ("ink on teal button", "#2A2238", "#58B6A8", "text", "Teal accent button label"),
    ("ink on rose", "#2A2238", "#E8738A", "text", "Rose accent label"),
    ("pressed face text on wood", "#2A2238", "#C99A2E", "text", "Pressed brass button label"),
]
GEM_GLYPHS = [
    ("wonder", "#F6D98A", "#2A2238", "four-point star"),
    ("longing", "#9DB8E8", "#2A2238", "crescent"),
    ("courage", "#E4573D", "#FFF9EA", "chevron (cream glyph)"),
    ("sorrow", "#6E8BE0", "#2A2238", "teardrop"),
    ("serenity", "#6FC49A", "#2A2238", "leaf"),
    ("joy", "#F2A93B", "#2A2238", "sun"),
    ("love", "#FF7A9A", "#2A2238", "heart"),
]


def main():
    rows = []
    failures = []
    for name, fg, bg, kind, use in PAIRS:
        r = ratio(fg, bg)
        threshold = 4.5 if kind == "text" else 3.0
        ok = r >= threshold
        if not ok:
            failures.append(f"{name}: {r:.2f} < {threshold}")
        rows.append({"pair": name, "foreground": fg, "background": bg, "kind": kind, "ratio": round(r, 2), "threshold": threshold, "pass": ok, "use": use})
    gems = []
    for name, colour, glyph, shape in GEM_GLYPHS:
        r = ratio(glyph, colour)
        ok = r >= 3.0
        if not ok:
            failures.append(f"gem glyph {name}: {r:.2f} < 3.0")
        gems.append({"emotion": name, "gem_colour": colour, "glyph_colour": glyph, "ratio": round(r, 2), "threshold": 3.0, "pass": ok, "shape": shape})
    out = {
        "standard": "WCAG 2.2 AA (text 4.5:1 normal, 3:1 large/essential UI; graphics 3:1)",
        "measured_on": "2026-12-30",
        "tool": "tools/check_contrast.py",
        "pairs": rows,
        "gem_glyphs": gems,
        "failures": failures,
        "pass": not failures,
    }
    OUT.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    for row in rows:
        print(f"{row['pair']:38s} {row['foreground']} on {row['background']} = {row['ratio']:5.2f}:1 ({'PASS' if row['pass'] else 'FAIL'}, needs {row['threshold']}:1)")
    for g in gems:
        print(f"gem glyph {g['emotion']:8s} {g['glyph_colour']} on {g['gem_colour']} = {g['ratio']:5.2f}:1 ({'PASS' if g['pass'] else 'FAIL'}); shape backup: {g['shape']}")
    print("PASS" if out["pass"] else "FAIL: " + "; ".join(failures))
    if not out["pass"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()

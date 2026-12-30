#!/usr/bin/env python3
"""Generate registers/traceability.csv (Standard preset: core requirements + entity families).

Run: python tools/build_traceability.py
Columns: entity_type,entity_id,requirement_id,design_id,system_id,component_id,asset_or_data_id,test_id,status,evidence
"""
from __future__ import annotations

import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GAME = ROOT / ".docs" / "gameplan"
OUT = GAME / "registers" / "traceability.csv"
FIELDS = ["entity_type", "entity_id", "requirement_id", "design_id", "system_id", "component_id", "asset_or_data_id", "test_id", "status", "evidence"]
ROWS: list[dict] = []
COMM = json.loads((GAME / "data" / "commissions.json").read_text(encoding="utf-8"))
COUNTS = json.loads((GAME / "data" / "asset-prompts.json").read_text(encoding="utf-8"))
ANIM = json.loads((GAME / "data" / "animation-audio.json").read_text(encoding="utf-8"))


def add(etype, eid, reqs, design, systems, comps, assets, tests, status="Specified", evidence="design package"):
    ROWS.append({"entity_type": etype, "entity_id": eid, "requirement_id": reqs, "design_id": design,
                 "system_id": systems, "component_id": comps, "asset_or_data_id": assets,
                 "test_id": tests, "status": status, "evidence": evidence or "design package"})


# ---------------------------------------------------------------- requirements (33)
REQS = [
    ("REQ-001", "mechanics.md §3/§5", "GAME-RULES-01", "GAME-RULES-01", "data/commissions.json;BoardRules", "TC-GP-001;TC-GP-017;TC-DAT-002"),
    ("REQ-002", "mechanics.md §3.2, §2", "GAME-RULES-01;GAME-UI-01", "GAME-RULES-01;GAME-BOARDVIEW-01", "AST-OBJ-001..032;data/commissions.json", "TC-GP-002;TC-GP-003"),
    ("REQ-003", "mechanics.md §3.3, §2", "GAME-RULES-01;GAME-UI-01", "GAME-RULES-01;GAME-BOARDVIEW-01", "AST-OBJ-001..012;ANM-PLAY-005/006;SFX-GP-004/005", "TC-GP-004;TC-GP-005"),
    ("REQ-004", "mechanics.md §3.5, §2", "GAME-SESSION-01;GAME-RULES-01", "GAME-RULES-01;GAME-BOARDVIEW-01", "ANM-PLAY-007/012;SFX-GP-006/009", "TC-GP-006"),
    ("REQ-005", "mechanics.md §3.4", "GAME-RULES-01;GAME-UI-01", "GAME-RULES-01;GAME-BOARDVIEW-01", "AST-OBJ-031;ANM-PLAY-008/009;ANM-VFX-004;SFX-GP-013", "TC-GP-003;TC-GP-007"),
    ("REQ-006", "mechanics.md §3.5", "GAME-RULES-01;GAME-UI-01", "GAME-RULES-01;GAME-BOARDVIEW-01", "AST-OBJ-033..037;ANM-PLAY-011..014;data/commissions.json", "TC-GP-008;TC-GP-009;TC-DAT-004"),
    ("REQ-007", "mechanics.md §3.6, §3.8", "GAME-RULES-01;GAME-SESSION-01", "GAME-RULES-01;GAME-ANIM-01", "ANM-PLAY-019;ANM-VFX-006;SFX-GP-015;data/commissions.json", "TC-GP-010;TC-GP-011;TC-GP-018"),
    ("REQ-008", "mechanics.md §7", "GAME-HINT-01;GAME-UI-01", "GAME-HINT-01;GAME-UI-01", "SCR-PLAY-03;ANM-PLAY-015/016;SFX-UI-012;data/commissions.json#solution", "TC-GP-012;TC-GP-013;TC-DAT-005"),
    ("REQ-009", "mechanics.md §3.9, §7; screens-and-ui.md §1", "GAME-SESSION-01;GAME-UI-01;GAME-SAVE-01", "GAME-SESSION-01;GAME-UI-01", "SCR-SYS-01;SCR-SYS-07;ANM-PLAY-017/018;SFX-UI-002;SFX-GP-020", "TC-GP-014;TC-GP-015;TC-UI-003;TC-UI-009"),
    ("REQ-010", "mechanics.md §1, §3.7, §8", "GAME-SESSION-01;GAME-UI-01", "GAME-UI-01;GAME-STORY-01", "SCR-PLAY-04;SCR-PLAY-05;STB-001..067", "TC-GP-018;TC-UI-002"),
    ("REQ-011", "mechanics.md §6; screens-and-ui.md SCR-SYS-04", "GAME-TUTORIAL-01", "GAME-TUTORIAL-01;GAME-UI-01", "TUT-001..012;SCR-PLAY-01;SCR-SYS-04;ANM-TUT-001..006", "TC-TUT-001;TC-TUT-002;TC-TUT-003;TC-TUT-004;TC-TUT-005;TC-TUT-006"),
    ("REQ-012", "levels.md §1–4; data/commissions.json", "GAME-RULES-01;GAME-CONTENT-01", "GAME-CONTENT-01;GAME-RULES-01", "CN-01-01..CN-04-24;data/commissions.json", "TC-DAT-001;TC-DAT-002;TC-GP-017"),
    ("REQ-013", "narrative.md §4, §6; levels.md §3", "GAME-STORY-01;GAME-UI-01", "GAME-STORY-01;GAME-UI-01", "STB-001..067;ATL-01..24;SCR-PLAY-01;SCR-PLAY-04;SCR-MENU-02/03", "TC-DAT-003;TC-UI-010;TC-A11Y-007;TC-ETH-002"),
    ("REQ-014", "narrative.md §2–4, §7", "GAME-STORY-01;GAME-PROG-01", "GAME-STORY-01;GAME-UI-01", "CHAR-01..05;CL-01..09;ENDG-01..03;STB-014;STB-063..067", "TC-GP-019;TC-DAT-003;TC-ETH-003"),
    ("REQ-015", "levels.md §3; data/commissions.json", "GAME-CONTENT-01;GAME-RULES-01", "GAME-CONTENT-01;GAME-RULES-01", "data/commissions.json;tools/verify_commissions.py", "TC-DAT-001;TC-DAT-002;TC-DAT-003;TC-DAT-004;TC-DAT-005"),
    ("REQ-016", "economy.md §3–4; levels.md §1", "GAME-PROG-01;GAME-ECON-01", "GAME-PROG-01;GAME-UI-01", "UNL-01..18;ATL-01..24;CG-01..07;REST-01..12", "TC-PRG-001;TC-PRG-002;TC-PRG-003;TC-PRG-004;TC-UI-010"),
    ("REQ-017", "economy.md §1–2, §5–6", "GAME-ECON-01;GAME-PROG-01", "GAME-ECON-01;GAME-UI-01", "CUR-01;REST-01..12;data/economy-sim-results.json", "TC-PRG-004;TC-PRG-005;TC-PRG-006;TC-UI-008"),
    ("REQ-018", "reward-map.md §1–3; references/game-feel-and-reward.md", "GAME-ANIM-01;GAME-AUDIO-01", "GAME-ANIM-01;GAME-AUDIO-01", "DM-001..DM-024;ANM-VFX-001..012;SFX-GP-005..018", "TC-GP-020;TC-ANI-003;TC-AUD-002;TC-A11Y-004"),
    ("REQ-019", "screens-and-ui.md §1–11", "GAME-UI-01;GAME-ANIM-01", "GAME-UI-01;GAME-BOARDVIEW-01", "SCR-* (22 screens);AST-UI-001..042;ANM-UI-001..022", "TC-UI-001;TC-UI-002;TC-UI-003;TC-UI-004;TC-UI-005;TC-UI-006;TC-UI-007;TC-UI-010;TC-ART-002"),
    ("REQ-020", "accessibility-localization.md §1–4", "GAME-SETTINGS-01;GAME-UI-01;GAME-BOARDVIEW-01", "GAME-SETTINGS-01;GAME-UI-01", "SCR-SYS-02;AST-UI-020..026;AST-UI-006..012;HAP-001..008;ANM-UI-007", "TC-A11Y-001;TC-A11Y-002;TC-A11Y-003;TC-A11Y-004;TC-A11Y-005;TC-A11Y-006;TC-A11Y-007;TC-A11Y-008;TC-A11Y-009;TC-A11Y-010"),
    ("REQ-021", "accessibility-localization.md §4", "GAME-LOCALIZATION-01", "GAME-LOCALIZATION-01;GAME-UI-01", "AST-FONT-001;AST-FONT-002;strings/en.csv;story.stb_*", "TC-LOC-001;TC-LOC-002;TC-A11Y-005"),
    ("REQ-022", "technical-plan.md §3; mechanics.md §3.9", "GAME-SAVE-01;GAME-ERROR-01", "GAME-SAVE-01;GAME-ERROR-01", "save_v1.json;save_v1.bak;SCR-SYS-06", "TC-SAV-001;TC-SAV-002;TC-SAV-003;TC-SAV-004;TC-SAV-005;TC-SAV-006;TC-UI-003;TC-UI-009"),
    ("REQ-023", "analytics-privacy.md §1, §5", "GAME-CONSENT-01;GAME-ANALYTICS-01", "GAME-CONSENT-01;GAME-UI-01", "SCR-SYS-03;ANL-001..025", "TC-ANL-001;TC-ANL-002;TC-ANL-004"),
    ("REQ-024", "analytics-privacy.md §2–4", "GAME-ANALYTICS-01", "GAME-ANALYTICS-01", "ANL-001..025;analytics-privacy.md §2 (event schema)", "TC-ANL-003;TC-ANL-005"),
    ("REQ-025", "technical-plan.md §1–6", "GAME-LIFECYCLE-01;GAME-ASSETLOAD-01;GAME-ANIM-01", "GAME-PRESENTATION (Unity 6/URP 2D)", "Android/iOS/Windows/macOS builds;budgets technical-plan §5", "TC-PRF-001;TC-PRF-002;TC-PRF-003;TC-PRF-004;TC-PRF-005;TC-PLT-001;TC-PLT-002;TC-PLT-003;TC-PLT-004"),
    ("REQ-026", "art-assets.md §1–6; asset-engine.md", "ASSETS-01;GAME-CONTENT-01", "GAME-ANIM-01;GAME-ASSETLOAD-01", "AST-UI/ENV/CHAR/JWL/OBJ/REST/VFX/STORE (236);data/asset-register.csv", "TC-ART-001;TC-ART-002;TC-ART-003"),
    ("REQ-027", "animation-audio.md §1–5; reward-map.md", "GAME-ANIM-01;GAME-AUDIO-01", "GAME-ANIM-01;GAME-AUDIO-01", "ANM-* (110);SFX-* (51/101);MUS-001..014;HAP-001..008;asset-engine.md", "TC-ANI-001;TC-ANI-002;TC-ANI-003;TC-ANI-004;TC-ANI-005;TC-AUD-001;TC-AUD-002;TC-AUD-003;TC-AUD-004;TC-AUD-005"),
    ("REQ-028", "ethics-audit.md ETH-001..034; profile.md", "GAME-UI-01;GAME-ECON-01;GAME-STORY-01", "GAME-UI-01;GAME-ECON-01", "ETH-001..034;ENDG-01..03;STB-001..067;REST-01..12", "TC-ETH-001;TC-ETH-002;TC-ETH-003;TC-ETH-004"),
    ("REQ-029", "release-legal.md §1–5", "GAME-SAVE-01;GAME-CONSENT-01", "RELEASE", "POL-001..012;LIC-001..012;AST-STORE-001..002;AST-SHOT-001..006;AST-VIDEO-001", "TC-REL-001;TC-REL-002;TC-REL-003;TC-UI-008"),
    ("REQ-030", "asset-engine.md §0–14; art-assets.md §4", "ASSETS-01", "GAME-CONTENT-01", "asset-engine.md (358 generated rows + 112 source-only);data/asset-prompts.json", "TC-ART-001;TC-ART-003"),
    ("REQ-031", "profile.md ASM-003; economy.md; release-legal.md §5.5", "GAME-ECON-01;GAME-STORY-01", "GAME-UI-01", "CUR-01;REST-01..12;ENDG-01..03;no ad/IAP assets", "TC-ETH-001;TC-UI-008;TC-PRG-006"),
    ("REQ-032", "test-notes.md §1–6", "QA", "QA", "TC-* (99);test-notes.md;tools/validate_package.py", "TC-ETH-003;TC-UI-002;TC-GP-017"),
    ("REQ-033", "technical-plan.md §2–3, §7; reuse-register.csv", "GAME-SAVE-01;GAME-ANALYTICS-01;GAME-CONTENT-01", "GAME-SAVE-01;GAME-ANALYTICS-01", "reuse-register.csv (24 rows);technical-plan.md", "TC-SAV-004;TC-ANL-003;TC-PRF-003"),
]
for rid, design, sys, comp, asset, tests in REQS:
    add("requirement", rid, rid, design, sys, comp, asset, tests, "Specified", "registers/requirements.md")

# ---------------------------------------------------------------- commissions (24)
for c in COMM["commissions"]:
    cid = c["id"]
    idx = c["index"]
    design = "levels.md §4 (full sample)" if idx in (1, 2, 4, 5, 8, 12, 20, 24) else "levels.md §3.1"
    add("commission", cid, "REQ-001;REQ-006;REQ-012;REQ-013;REQ-015;REQ-016;REQ-017;REQ-025",
        design, "GAME-RULES-01;GAME-HINT-01;GAME-SESSION-01", "GAME-BOARDVIEW-01;GAME-CONTENT-01",
        f"data/commissions.json#{cid};AST-JWL-{idx*2-1:03d};AST-JWL-{idx*2:03d};{'/'.join(c['story_beat_ids'])};{c['atlas_page_id']}",
        "TC-DAT-001;TC-DAT-002;TC-GP-017", "Tested (data)", f"tools/verify_commissions.py PASS; {c['tier']}/{c['type']}")

# ---------------------------------------------------------------- chapters (4)
for ch, title in [("CH-01", "The Dust on the Bench"), ("CH-02", "The Unremembered Market"), ("CH-03", "The Star Makers' Archive"), ("CH-04", "The Crown of Forgotten Stars")]:
    add("chapter", ch, "REQ-012;REQ-013;REQ-014;REQ-016", "levels.md §1–2; narrative.md §3", "GAME-PROG-01;GAME-STORY-01", "GAME-UI-01",
        f"{ch} commissions;AST-ENV-{int(ch[-2:])*4-3:03d}..{int(ch[-2:])*4:03d};ANM-AMB-{int(ch[-2:])*4-3:03d}..{int(ch[-2:])*4:03d};MUS-{int(ch[-2:])*2+1:03d}/MUS-{int(ch[-2:])*2+2:03d}",
        "TC-PRG-001;TC-UI-010", "Tested (data)" if ch in ("CH-01", "CH-02", "CH-03", "CH-04") else "Specified", f"{title}; levels.json chapter count")

# ---------------------------------------------------------------- characters (5) + clients (9)
CAST = [("CHAR-01", "Lumi", "AST-CHAR-001..008", "SFX-CHAR-001..004"), ("CHAR-02", "Mira", "AST-CHAR-022..024", "SFX-CHAR-008"),
        ("CHAR-03", "Tobin", "AST-CHAR-009..013", "SFX-CHAR-005"), ("CHAR-04", "Odessa", "AST-CHAR-014..017", "SFX-CHAR-006"),
        ("CHAR-05", "Pip", "AST-CHAR-018..021", "SFX-CHAR-007")]
for cid, name, assets, sfx in CAST:
    add("character", cid, "REQ-013;REQ-014;REQ-027", "narrative.md §2.1", "GAME-STORY-01;GAME-UI-01", "GAME-ANIM-01;GAME-AUDIO-01",
        f"{assets};{sfx};ANM-CHAR-001..007", "TC-DAT-003;TC-ANI-001;TC-AUD-001", "Specified", f"{name} in narrative/art/audio")
for i, (name, refs) in enumerate([("Marisol", "CN-01-02"), ("Old Fen", "CN-01-03"), ("Anise", "CN-02-07"), ("Cass", "CN-02-09/CN-04-22"), ("Nadia", "CN-02-10"), ("Master Quill", "CN-02-11"), ("Captain Brann", "CN-02-12"), ("Wren", "CN-03-16/CN-04-19"), ("Master Orin echo", "CN-03-17")], 1):
    cl = f"CL-{i:02d}"
    add("client", cl, "REQ-013;REQ-014;REQ-026;REQ-027", "narrative.md §2.2", "GAME-STORY-01;GAME-UI-01", "GAME-UI-01",
        f"AST-CHAR-{100+i};SFX-CHAR-009;{refs}", "TC-DAT-003;TC-UI-002", "Specified", f"{name} portrait + intro/reveal")

# ---------------------------------------------------------------- story families + endings
for eid, note in [("STB-001..003", "prologue"), ("STB-004..027", "24 commission intros"), ("STB-028..051", "24 commission reveals"),
                  ("STB-052..058", "7 Mother's Letters"), ("STB-059..062", "4 chapter closings"), ("STB-063", "Mira's final letter / Final Choice opening"),
                  ("STB-064..066", "3 endings"), ("STB-067", "post-game return")]:
    add("story_family", eid, "REQ-013;REQ-014;REQ-021", "narrative.md §4, §6", "GAME-STORY-01", "GAME-UI-01",
        f"{eid};ANM-CHAR-008/009/014;SFX-UI-013;MUS-011", "TC-DAT-003;TC-UI-010;TC-ETH-002", "Specified", note)
for eid, title in [("ENDG-01", "The Open Crown"), ("ENDG-02", "The Quiet Bench"), ("ENDG-03", "The Radiant Chorus")]:
    add("ending", eid, "REQ-014;REQ-028", "narrative.md §7; screens-and-ui.md SCR-PLAY-07/08", "GAME-STORY-01;GAME-UI-01", "GAME-UI-01",
        f"{eid};SCR-PLAY-07;SCR-PLAY-08;" + ("STB-064" if eid == "ENDG-01" else "STB-065" if eid == "ENDG-02" else "STB-066") + ";ANM-END-001..006;ANM-VFX-012",
        "TC-GP-019;TC-ETH-002", "Specified", title)

# ---------------------------------------------------------------- screens (22)
SCREENS = [
    ("SCR-BOOT-01", "REQ-019;REQ-022", "GAME-ASSETLOAD-01;GAME-UI-01", "AST-UI-002;AST-UI-015-track/fill;ANM-UI-001/002/018", "TC-UI-001"),
    ("SCR-MENU-01", "REQ-011;REQ-014;REQ-019", "GAME-UI-01", "AST-UI-002;AST-UI-006/007/008/013/017;AST-ENV-001..004;ANM-AMB-001..004", "TC-UI-001;TC-UI-004;TC-UI-007"),
    ("SCR-MENU-02", "REQ-013;REQ-016;REQ-019", "GAME-UI-01;GAME-PROG-01", "AST-UI-011/012/014/019/041;AST-JWL-001..048;ANM-MAP-006;ANM-UI-019", "TC-UI-010;TC-PRG-002"),
    ("SCR-MENU-03", "REQ-013;REQ-019;REQ-021", "GAME-UI-01;GAME-STORY-01", "AST-UI-003/019/039/042;AST-JWL-even;ANM-CHAR-014;ANM-VFX-007", "TC-UI-010;TC-GP-019"),
    ("SCR-MENU-04", "REQ-016;REQ-017;REQ-019", "GAME-UI-01;GAME-ECON-01", "AST-UI-013/040;AST-REST-001..012;ANM-MAP-007/008;ANM-VFX-010", "TC-UI-008;TC-PRG-004;TC-PRG-005"),
    ("SCR-MAP-01", "REQ-012;REQ-013;REQ-016;REQ-019", "GAME-UI-01;GAME-PROG-01", "AST-UI-011/012/013;AST-ENV-*;AST-JWL-*;ANM-MAP-001..005", "TC-UI-002;TC-PRG-001;TC-UI-010"),
    ("SCR-MAP-02", "REQ-012;REQ-013;REQ-017;REQ-019", "GAME-UI-01", "AST-UI-003/004/006/007/013/020..026;AST-JWL-odd;AST-CHAR-*;ANM-CHAR-013", "TC-UI-002;TC-UI-010;TC-PRG-004"),
    ("SCR-PLAY-01", "REQ-010;REQ-011;REQ-013;REQ-019", "GAME-UI-01;GAME-STORY-01", "AST-UI-003/006/007;AST-CHAR-*;STB-*;ANM-CHAR-008/009", "TC-TUT-001;TC-UI-002;TC-UI-004"),
    ("SCR-PLAY-02", "REQ-001..009;REQ-015;REQ-018;REQ-019;REQ-020", "GAME-UI-01;GAME-BOARDVIEW-01;GAME-RULES-01;GAME-HINT-01", "AST-ENV-017;AST-OBJ-001..038;AST-UI-016/018/020..031;ANM-PLAY-001..020;ANM-VFX-001..006", "TC-GP-001..020;TC-UI-002;TC-ANI-002;TC-A11Y-002/006"),
    ("SCR-PLAY-03", "REQ-008;REQ-019;REQ-020", "GAME-HINT-01;GAME-UI-01", "AST-UI-005/006/007/009/016/020..026;ANM-PLAY-015/016", "TC-GP-012;TC-GP-013;TC-A11Y-006"),
    ("SCR-PLAY-04", "REQ-010;REQ-013;REQ-014;REQ-019", "GAME-UI-01;GAME-STORY-01", "AST-UI-003/006/007/014/042;AST-JWL-even;AST-CHAR-*;ANM-VFX-007;ANM-CHAR-014;MUS-011", "TC-UI-002;TC-UI-010;TC-A11Y-003"),
    ("SCR-PLAY-05", "REQ-010;REQ-013;REQ-016;REQ-017;REQ-019", "GAME-UI-01;GAME-ECON-01;GAME-PROG-01", "AST-UI-003/004/006/007/013/019;AST-JWL-even;AST-OBJ-039..045;ANM-UI-017/019/020;ANM-VFX-008", "TC-UI-002;TC-UI-004;TC-ANI-003;TC-PRG-003"),
    ("SCR-PLAY-06", "REQ-008;REQ-019;REQ-020", "GAME-UI-01", "AST-UI-005/006/007/009/018/020..026;AST-OBJ-001..012", "TC-A11Y-002;TC-A11Y-007"),
    ("SCR-PLAY-07", "REQ-014;REQ-019;REQ-020", "GAME-UI-01;GAME-STORY-01", "AST-UI-003/006/007/040;AST-JWL-048;AST-OBJ-039..045;ANM-VFX-011;ANM-END-001/002", "TC-GP-019;TC-UI-010;TC-A11Y-006"),
    ("SCR-PLAY-08", "REQ-014;REQ-019;REQ-020", "GAME-UI-01;GAME-STORY-01", "AST-UI-003/006/007;AST-JWL-048;ANM-END-002..005;ANM-VFX-012;STB-064..066", "TC-GP-019;TC-UI-010;TC-ANI-003"),
    ("SCR-SYS-01", "REQ-009;REQ-010;REQ-019;REQ-022", "GAME-UI-01;GAME-SESSION-01", "AST-UI-005/006/007/009/027..031;ANM-UI-015;ANM-CAM-005", "TC-UI-003;TC-UI-009;TC-GP-015"),
    ("SCR-SYS-02", "REQ-019;REQ-020;REQ-022;REQ-023", "GAME-SETTINGS-01;GAME-UI-01", "AST-UI-005/006/008/010-on/off/focused/032..038;ANM-UI-012", "TC-A11Y-004;TC-A11Y-005;TC-A11Y-009;TC-UI-006"),
    ("SCR-SYS-03", "REQ-023;REQ-024;REQ-028", "GAME-CONSENT-01;GAME-UI-01", "AST-UI-005/006/007/010-on/off/focused/038-true/false;ANM-UI-012", "TC-ANL-001;TC-ANL-002;TC-ETH-004"),
    ("SCR-SYS-04", "REQ-011;REQ-019;REQ-020", "GAME-TUTORIAL-01;GAME-UI-01", "AST-UI-005/006/007/009/011;AST-OBJ-001..037;AST-UI-020..026;TUT-001..012", "TC-TUT-002;TC-TUT-005;TC-A11Y-006"),
    ("SCR-SYS-05", "REQ-019;REQ-029", "GAME-UI-01", "AST-UI-002/003/007/009/012;LIC-001..012", "TC-REL-002;TC-REL-003"),
    ("SCR-SYS-06", "REQ-019;REQ-022;REQ-033", "GAME-ERROR-01;GAME-UI-01", "AST-UI-005/006/007/008/009/012;ANM-UI-015;ANL-025", "TC-SAV-002;TC-SAV-003;TC-UI-002"),
    ("SCR-SYS-07", "REQ-009;REQ-019;REQ-022", "GAME-UI-01", "AST-UI-005/006/007/009;ANM-UI-015", "TC-UI-003;TC-UI-004;TC-UI-010"),
]
for sid, reqs, sys, assets, tests in SCREENS:
    add("screen", sid, reqs, "screens-and-ui.md §2", sys, "GAME-UI-01", assets, tests, "Specified", "22-screen map")

# ---------------------------------------------------------------- mechanics/tutorial/state families
for etype, eid, reqs, assets, tests in [
    ("controls_family", "CTRL-01..18", "REQ-002;REQ-003;REQ-004;REQ-005;REQ-006;REQ-008;REQ-009;REQ-019;REQ-020", "ANM-PLAY-001..020;AST-UI-027..031", "TC-GP-016;TC-A11Y-006"),
    ("mechanics_family", "MECH-001..015", "REQ-001..011;REQ-018", "mechanics.md §9;ANM-PLAY-*;ANM-VFX-*", "TC-GP-001..020;TC-TUT-001..006"),
    ("object_family", "OBJ-001..018", "REQ-002..008;REQ-018", "AST-OBJ-001..045;ANM-PLAY-*;SFX-GP-*", "TC-GP-002..011;TC-ANI-002"),
    ("tutorial_family", "TUT-001..012", "REQ-011;REQ-020", "ANM-TUT-001..006;SCR-SYS-04;AST-OBJ-*", "TC-TUT-001..006"),
    ("state_family", "SYS-001..012", "REQ-007;REQ-009;REQ-010;REQ-019", "SCR-*;UIManager state stack", "TC-UI-002;TC-UI-003;TC-GP-015"),
    ("economy_family", "CUR-01;REST-01..12;UNL-01..18", "REQ-016;REQ-017;REQ-031", "AST-REST-001..012;AST-UI-040;data/economy-sim-results.json", "TC-PRG-001..006;TC-UI-008"),
    ("queue_family", "ATL-01..24;CG-01..07;ML-01..07", "REQ-013;REQ-016", "data/commissions.json;AST-JWL-*;AST-OBJ-039..045;AST-UI-042", "TC-PRG-002;TC-PRG-003;TC-DAT-003"),
]:
    add(etype, eid, reqs, "mechanics.md; levels.md; economy.md; narrative.md", "GAME-RULES-01;GAME-SESSION-01", "GAME-BOARDVIEW-01;GAME-UI-01", assets, tests, "Specified", eid)

# ---------------------------------------------------------------- rewards (24) & analytics (25)
reward_text = (GAME / "reward-map.md").read_text(encoding="utf-8")
for dm in re.findall(r"^\| `(DM-\d{3})` \|", reward_text, re.M):
    add("reward", dm, "REQ-018;REQ-028", "reward-map.md §1–2", "GAME-ANIM-01;GAME-AUDIO-01", "GAME-ANIM-01;GAME-AUDIO-01",
        f"{dm};ANM-VFX-*;SFX-GP-*", "TC-ANI-002;TC-ANI-003;TC-AUD-002;TC-A11Y-004", "Specified", "reward-map row")

analytics_text = (GAME / "analytics-privacy.md").read_text(encoding="utf-8")
ANL_ROWS = re.findall(r"^\| `(ANL-\d{3})` \| `([a-z0-9_]+)` \| 1 \| .*? \| (Analytics|Diagnostics) \|", analytics_text, re.M)
for anl, name, cat in ANL_ROWS:
    add("analytics_event", anl, "REQ-023;REQ-024", "analytics-privacy.md §2", "GAME-ANALYTICS-01;GAME-CONSENT-01", "GAME-ANALYTICS-01",
        f"{anl} {name} ({cat})", "TC-ANL-001;TC-ANL-002;TC-ANL-003;TC-ANL-004;TC-ANL-005", "Specified", f"{name} [{cat}]")

# ---------------------------------------------------------------- animation/audio/asset families
for eid, note in [("ANM-UI-001..022", "UI/buttons"), ("ANM-MAP-001..008", "board/Atlas/Atelier"), ("ANM-PLAY-001..020", "Star-Setting board"),
                  ("ANM-CHAR-001..014", "characters (7 generated sheets)"), ("ANM-VFX-001..012", "colour combo/payoff VFX"), ("ANM-CAM-001..005", "camera"),
                  ("ANM-AMB-001..017", "17 ambient loops"), ("ANM-TUT-001..006", "tutorial"), ("ANM-END-001..006", "finale/endings")]:
    add("animation_family", eid, "REQ-018;REQ-019;REQ-027", "animation-audio.md §2", "GAME-ANIM-01", "GAME-ANIM-01", f"{eid};asset-engine.md prompt rows", "TC-ANI-001;TC-ANI-002;TC-ANI-003;TC-ANI-004;TC-ANI-005", "Specified", note)
for eid, note in [("SFX-UI-001..018", "UI SFX bases (38 outputs)"), ("SFX-GP-001..020", "gameplay SFX bases (43 outputs)"), ("SFX-CHAR-001..009", "character SFX (18 outputs)"),
                  ("SFX-AMB-001..004", "ambience loops"), ("MUS-001..014", "music tracks/layers"), ("HAP-001..008", "haptics")]:
    add("audio_family", eid, "REQ-020;REQ-027", "animation-audio.md §3–4", "GAME-AUDIO-01", "GAME-AUDIO-01", f"{eid};asset-engine.md prompt rows", "TC-AUD-001;TC-AUD-002;TC-AUD-003;TC-AUD-004;TC-AUD-005", "Specified", note)
for eid, note in [("AST-UI-001..042", "67 UI outputs"), ("AST-ENV-001..017", "17 env/tray outputs"), ("AST-CHAR-001..024;AST-CHAR-101..109", "33 character/client sprites"),
                  ("AST-JWL-001..048", "48 broken/restored jewel pairs"), ("AST-OBJ-001..045", "45 board/Crown objects"), ("AST-REST-001..012", "12 Atelier restorations"),
                  ("AST-VFX-001..012", "12 VFX textures"), ("AST-STORE-001..002", "2 store art outputs"), ("AST-FONT-001..002", "2 source-only OFL fonts"),
                  ("AST-SHOT-001..006;AST-VIDEO-001", "6 captures + 1 video source-only")]:
    add("asset_family", eid, "REQ-026;REQ-027;REQ-030", "art-assets.md §4; asset-engine.md §2–13", "ASSETS-01", "ASSETS-01", f"{eid};asset-engine.md;data/asset-register.csv", "TC-ART-001;TC-ART-002;TC-ART-003", "Specified", note)

# ---------------------------------------------------------------- policy/risk/licence/ethics families
for etype, eid, count, owner, tests in [("policy_family", "POL-001..012", 12, "registers/policy-register.md", "TC-REL-001"),
                                         ("risk_family", "RSK-001..015", 15, "registers/risk-register.md", "TC-REL-001;TC-ETH-003;TC-PRF-001"),
                                         ("licence_family", "LIC-001..012", 12, "release-legal.md §5.6", "TC-REL-003"),
                                         ("ethics_family", "ETH-001..034", 34, "ethics-audit.md", "TC-ETH-001;TC-ETH-002;TC-ETH-003;TC-ETH-004")]:
    add(etype, eid, "REQ-028;REQ-029", owner, "RELEASE;GAME-CONSENT-01", "RELEASE", f"{eid} ({count} rows)", tests, "Specified", owner)

# ---------------------------------------------------------------- test families (16 areas)
TEST_FAMILIES = [("UI", 10), ("GP", 20), ("TUT", 6), ("DAT", 5), ("PRG", 6), ("SAV", 6), ("ANI", 5), ("AUD", 5), ("A11Y", 10), ("ANL", 5), ("PRF", 5), ("PLT", 4), ("ART", 3), ("REL", 3), ("ETH", 4), ("LOC", 2)]
for area, n in TEST_FAMILIES:
    add("test_family", f"TC-{area}-001..{n:03d}", "REQ-032", "test-notes.md §1–2", "QA", "QA", f"test-notes.md {area} ({n} cases)", f"TC-{area}-001..{n:03d}", "Specified", f"{n} test cases; not executed")

# ---------------------------------------------------------------- tools
for tool, note, tests in [
    ("tools/build_commissions_data.py", "commission authoring builder -> data/commissions.json", "TC-DAT-001;TC-GP-017"),
    ("tools/verify_commissions.py", "independent replay/schema validator", "TC-GP-017;TC-DAT-002;TC-DAT-004;TC-DAT-005"),
    ("tools/build_animation_audio.py", "ANM/SFX/MUS/HAP spec and animation-audio.md generator", "TC-ART-001;TC-ANI-001;TC-AUD-001"),
    ("tools/build_assets.py", "asset register + prompt pack generator", "TC-ART-001;TC-ART-003"),
    ("tools/economy_sim.py", "10,000-run Stardust simulator", "TC-PRG-006"),
    ("tools/check_contrast.py", "WCAG contrast measurement", "TC-A11Y-001"),
    ("tools/build_traceability.py", "traceability.csv generator", "TC-DAT-001;TC-UI-002"),
    ("tools/validate_package.py", "package/ID/coverage/consistency validator", "TC-GP-017;TC-ART-001;TC-DAT-001"),
]:
    add("tool", tool, "REQ-032;REQ-033", "tools/", "TOOLING", "TOOLING", note, tests, "Tested (data)", "executed in this package run")

# ---------------------------------------------------------------- write CSV
OUT.parent.mkdir(parents=True, exist_ok=True)
with OUT.open("w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=FIELDS)
    w.writeheader()
    for r in ROWS:
        w.writerow(r)

print(f"Wrote {OUT.relative_to(ROOT)}: {len(ROWS)} rows")
from collections import Counter
c = Counter(r["entity_type"] for r in ROWS)
print(dict(c))
print(f"REQ rows: {c['requirement']}; screens: {c['screen']}; commissions: {c['commission']}; rewards: {c['reward']}; analytics: {c['analytics_event']}")

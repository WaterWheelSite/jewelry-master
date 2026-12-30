#!/usr/bin/env python3
"""Validate the complete Jewelry Master design package (standard library only).

Run: python tools/validate_package.py
Exits non-zero on any failed check. This validates the design package/data only — not a game build.
"""
from __future__ import annotations

import csv
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / ".docs" / "gameplan"
sys.path.insert(0, str(Path(__file__).resolve().parent))
import verify_commissions  # noqa: E402

ERRORS: list[str] = []
CHECKS = 0


def ok(cond: bool, msg: str) -> None:
    global CHECKS
    CHECKS += 1
    if not cond:
        ERRORS.append(msg)


def read(rel: str) -> str:
    return (BASE / rel).read_text(encoding="utf-8")


REQUIRED_FILES = [
    "GAME-DESIGN.md", "PROGRESS.md", "profile.md", "module-activation.md", "reuse-register.csv",
    "mechanics.md", "reward-map.md", "ethics-audit.md", "test-notes.md", "screens-and-ui.md", "levels.md",
    "narrative.md", "economy.md", "art-assets.md", "animation-audio.md", "technical-plan.md",
    "accessibility-localization.md", "analytics-privacy.md", "release-legal.md", "asset-engine.md",
    "deliverable-manifest.md",
    "data/commissions.json", "data/asset-register.csv", "data/asset-prompts.json", "data/asset-counts.json",
    "data/animation-audio.json", "data/profile.json", "data/economy-sim-results.json", "data/contrast-results.json",
    "registers/requirements.md", "registers/id-registry.md", "registers/assumptions.md", "registers/decision-log.md",
    "registers/open-questions.md", "registers/risk-register.md", "registers/policy-register.md", "registers/traceability.csv",
]
for rel in REQUIRED_FILES:
    ok((BASE / rel).is_file() and (BASE / rel).stat().st_size > 0, f"missing or empty required file: {rel}")

# N/A deliverables must not exist as empty placeholder files
for rel in ["simulation.md", "ai-procedural.md", "monetization.md", "retention.md"]:
    ok(not (BASE / rel).exists(), f"N/A deliverable should not exist: {rel}")

# ---------------------------------------------------------------- register counts
req_md = read("registers/requirements.md")
reqs = re.findall(r"^\| (REQ-\d{3}) \|", req_md, re.M)
ok(len(reqs) == 33 and len(set(reqs)) == 33, f"REQ count expected 33 unique, got {len(reqs)}/{len(set(reqs))}")
ok(reqs == [f"REQ-{i:03d}" for i in range(1, 34)], "REQ IDs are not REQ-001..REQ-033 in order")

asm_md = read("registers/assumptions.md")
asm = re.findall(r"^\| (ASM-\d{3}) \|", asm_md, re.M)
ok(len(asm) == 23 and len(set(asm)) == 23, f"ASM count expected 23, got {len(asm)}")

dec_md = read("registers/decision-log.md")
dec = re.findall(r"^\| (DEC-\d{3}) \|", dec_md, re.M)
ok(len(dec) == 23 and len(set(dec)) == 23, f"DEC count expected 23, got {len(dec)}")

oq_md = read("registers/open-questions.md")
oq = re.findall(r"^\| (OQ-\d{3}) \|", oq_md, re.M)
ok(len(oq) == 16 and len(set(oq)) == 16, f"OQ count expected 16, got {len(oq)}")

rsk_md = read("registers/risk-register.md")
rsk = re.findall(r"^\| (RSK-\d{3}) \|", rsk_md, re.M)
ok(len(rsk) == 15 and len(set(rsk)) == 15, f"RSK count expected 15, got {len(rsk)}")

pol_md = read("registers/policy-register.md")
pol = re.findall(r"^\| (POL-\d{3}) \|", pol_md, re.M)
ok(len(pol) == 12 and len(set(pol)) == 12, f"POL count expected 12, got {len(pol)}")

eth_md = read("ethics-audit.md")
eth = re.findall(r"^\| `(ETH-\d{3})` \|", eth_md, re.M)
ok(len(eth) == 34 and len(set(eth)) == 34, f"ETH count expected 34, got {len(eth)}")
eth_lines = [line for line in eth_md.splitlines() if re.match(r"^\| `ETH-\d{3}` \|", line)]
ok(all("| PASS |" in line for line in eth_lines), "some ETH row is not PASS")
eqs_seen = set(re.findall(r"EQ-(\d{2})", "\n".join(eth_lines)))
ok(eqs_seen == {f"{i:02d}" for i in range(1, 22)}, f"ethics audit does not cover EQ-01..EQ-21: missing {sorted(set(f'{i:02d}' for i in range(1, 22)) - eqs_seen)}")
ok("34 rows, all PASS at design level, 0 open FIX" in eth_md, "ethics audit summary line missing/incorrect")

dm_md = read("reward-map.md")
dm_rows = re.findall(r"^\| `(DM-\d{3})` \|", dm_md, re.M)
ok(len(dm_rows) == 24 and len(set(dm_rows)) == 24, f"DM count expected 24, got {len(dm_rows)}")

# ---------------------------------------------------------------- tests
test_md = read("test-notes.md")
test_rows = re.findall(r"^\| `(TC-[A-Z0-9]+-\d{3})` \|", test_md, re.M)
ok(len(test_rows) == 99, f"TC count expected 99, got {len(test_rows)}")
ok(len(set(test_rows)) == 99, "duplicate TC IDs")
test_set = set(test_rows)
for area, expected in {"UI": 10, "GP": 20, "TUT": 6, "DAT": 5, "PRG": 6, "SAV": 6, "ANI": 5, "AUD": 5, "A11Y": 10,
                       "ANL": 5, "PRF": 5, "PLT": 4, "ART": 3, "REL": 3, "ETH": 4, "LOC": 2}.items():
    got = len([t for t in test_rows if t.startswith(f"TC-{area}-")])
    ok(got == expected, f"TC-{area} count expected {expected}, got {got}")


def expand_test_refs(text: str) -> set[str]:
    found = set(re.findall(r"TC-[A-Z0-9]+-\d{3}", text))
    for area, start, end in re.findall(r"TC-([A-Z0-9]+)-(\d{3})\.\.(?:TC-[A-Z0-9]+-)?(\d{3})", text):
        for n in range(int(start), int(end) + 1):
            found.add(f"TC-{area}-{n:03d}")
    for a, b in re.findall(r"TC-([A-Z0-9]+)-(\d{3})/(\d{3})", text):
        found.add(f"TC-{a}-{b}")
    return found


req_refs = expand_test_refs(req_md)
ok(not (req_refs - test_set), f"requirements.md references unknown tests: {sorted(req_refs - test_set)}")
test_req_refs = set(re.findall(r"REQ-\d{3}", test_md))
ok(test_req_refs <= set(reqs), f"test-notes.md references unknown REQs: {sorted(test_req_refs - set(reqs))}")
# every TC row must reference at least one REQ
for line in test_md.splitlines():
    m = re.match(r"^\| `(TC-[A-Z0-9]+-\d{3})` \|", line)
    if m:
        ok(bool(re.search(r"REQ-\d{3}", line)), f"{m.group(1)} has no REQ link")

# ---------------------------------------------------------------- screens / mechanics / narrative
scr_md = read("screens-and-ui.md")
scr_ids = set(re.findall(r"SCR-[A-Z]+-\d{2}", scr_md))
required_screens = {"SCR-BOOT-01", "SCR-MENU-01", "SCR-MENU-02", "SCR-MENU-03", "SCR-MENU-04", "SCR-MAP-01", "SCR-MAP-02",
                    "SCR-PLAY-01", "SCR-PLAY-02", "SCR-PLAY-03", "SCR-PLAY-04", "SCR-PLAY-05", "SCR-PLAY-06", "SCR-PLAY-07", "SCR-PLAY-08",
                    "SCR-SYS-01", "SCR-SYS-02", "SCR-SYS-03", "SCR-SYS-04", "SCR-SYS-05", "SCR-SYS-06", "SCR-SYS-07"}
ok(scr_ids == required_screens, f"screen ID set mismatch: extra {sorted(scr_ids - required_screens)}, missing {sorted(required_screens - scr_ids)}")

mech_md = read("mechanics.md")
for pref, count in [("CTRL", 18), ("MECH", 15), ("OBJ", 18), ("TUT", 12), ("SYS", 12)]:
    ids = re.findall(rf"`?{pref}-(\d{{2,3}})`?", mech_md)
    digits = 3 if pref in ("MECH", "TUT", "SYS", "OBJ") else 2
    uniq = sorted({f"{pref}-{int(n):0{digits}d}" for n in ids})
    ok(len(uniq) == count, f"{pref} unique count expected {count}, got {len(uniq)}")
    ok(f"{pref}-{1:0{digits}d}" in mech_md and f"{pref}-{count:0{digits}d}" in mech_md, f"{pref} range endpoints missing")

narr_md = read("narrative.md")
narr_delivery = narr_md.split("## 4. Story delivery table")[1].split("## 5.")[0]
story_rows = [line for line in narr_delivery.splitlines() if re.match(r"^\| `STB-\d{3}` \|", line)]
ok(len(story_rows) == 67, f"narrative delivery table rows expected 67, got {len(story_rows)}")
stb_ids = [re.match(r"^\| `(STB-\d{3})` \|", l).group(1) for l in story_rows]
ok(stb_ids == [f"STB-{i:03d}" for i in range(1, 68)], "STB IDs are not STB-001..STB-067 in order")
for line in story_rows:
    cells = [c.strip() for c in line.strip("|").split("|")]
    ok(len(cells) >= 7, f"STB row malformed: {line[:40]}")
    # exact text cell (index 3) must have exactly two quoted lines separated by " / "
    text_cell = cells[3]
    ok(text_cell.count(" / ") == 1, f"{cells[0]} does not have exactly two lines: {text_cell[:80]}")
    ok(cells[4] == "Yes", f"{cells[0]} is not skippable")
for cid in ["CHAR-01", "CHAR-02", "CHAR-03", "CHAR-04", "CHAR-05", "CL-01", "CL-02", "CL-03", "CL-04", "CL-05", "CL-06", "CL-07", "CL-08", "CL-09"]:
    ok(cid in narr_md, f"narrative.md missing {cid}")
for eid in ["ENDG-01", "ENDG-02", "ENDG-03"]:
    ok(eid in narr_md, f"narrative.md missing {eid}")
ok(len(re.findall(r"^\| `ML-0[1-7]`", narr_md, re.M)) == 0, "unexpected ML table rows")  # letter beats are STB, ML IDs referenced in text

# ---------------------------------------------------------------- data / commissions
levels_md = read("levels.md")
for cid in ["CN-01-01", "CN-01-06", "CN-02-08", "CN-03-14", "CN-04-20", "CN-04-24"]:
    ok(cid in levels_md, f"levels.md missing {cid}")
summary = verify_commissions.verify(verbose=False)
ok(summary["commissions"] == 24 and summary["atlas_pages"] == 24 and summary["story_beats_linked"] == 55, "commission summary mismatch")
ok(summary["crown_gems"] == 7 and summary["letters"] == 7 and summary["total_dust"] == 541, "crown/letters/dust mismatch")
ok(summary["tiers"] == {"Tutorial": 1, "Easy": 2, "Medium": 6, "Hard": 9, "Expert": 6}, f"tier counts mismatch: {summary['tiers']}")
ok(summary["types"] == {"tutorial": 1, "standard": 12, "relax": 3, "story": 7, "finale": 1}, f"type counts mismatch: {summary['types']}")
comm_data = json.loads(read("data/commissions.json"))
comm = {c["id"]: c for c in comm_data["commissions"]}
ok(set(c["customer_id"] for c in comm_data["commissions"]) <= {f"CHAR-{i:02d}" for i in range(1, 6)} | {f"CL-{i:02d}" for i in range(1, 10)}, "commission customer_id outside CHAR/CL registry")
ok(len([c for c in comm_data["commissions"] if c.get("crown_gem_id")]) == 7, "crown commission count")
# every commission story_beat_ids exist in narrative delivery table
for c in comm_data["commissions"]:
    for b in c["story_beat_ids"]:
        ok(b in stb_ids, f"{c['id']} references story beat {b} not in narrative.md")
    ok(c["atlas_page_id"] in [f"ATL-{i:02d}" for i in range(1, 25)], f"{c['id']} bad atlas id")
# story beats linked only by correct IDs (intro/reveal/letter mapping)
for c in comm_data["commissions"]:
    i = c["index"]
    ok(c["story_beat_ids"][0] == f"STB-{i+3:03d}" and c["story_beat_ids"][1] == f"STB-{i+27:03d}", f"{c['id']} beat mapping")
    if c.get("crown_gem_id"):
        ok(c["story_beat_ids"][2] == "STB-052" or c["story_beat_ids"][2] == f"STB-{51+int(c['crown_gem_id'][-2:]):03d}", f"{c['id']} letter beat mapping")

# ---------------------------------------------------------------- assets, animation, audio
reg_rows = list(csv.DictReader(read("data/asset-register.csv").splitlines()))
ok(len(reg_rows) == 236, f"asset register rows expected 236, got {len(reg_rows)}")
ok(len({r["asset_id"] for r in reg_rows}) == 236, "duplicate asset IDs in register")
required_cols = ["asset_id", "name", "category", "purpose", "dimension", "representation", "format", "size", "pivot", "import_settings", "variants", "licence", "source", "generation_prompt", "acceptance_check", "materials_or_textures", "slicing_or_atlas", "sorting_or_occlusion", "status"]
for r in reg_rows:
    for col in required_cols:
        ok(bool(r.get(col, "").strip()), f"asset register row {r.get('asset_id')} missing {col}")
    prompt = r["generation_prompt"]
    ok("tactile, luminous, velvet-warm, intricate, hopeful" in prompt, f"{r['asset_id']} prompt missing style adjectives")
    ok("45°" in prompt and "6 px" in prompt and "#2A2238" in prompt, f"{r['asset_id']} prompt missing 2.5D tokens")
    ok("Avoid / negative prompt:" in prompt and "Output:" in prompt, f"{r['asset_id']} prompt missing output/negative")
    ok("TEMP-ASSET" not in prompt, f"{r['asset_id']} prompt contains TEMP-ASSET")
    ok(r["dimension"] == "2.5D", f"{r['asset_id']} dimension must be 2.5D")
    ok(r["mesh"] == "" and r["rig"] == "" and r["lod"] == "" and r["collision"] == "", f"{r['asset_id']} 3D fields must be empty (N/A)")

prompts = json.loads(read("data/asset-prompts.json"))
counts = json.loads(read("data/asset-counts.json"))
ok(len(prompts["visual"]) == 236, "prompt pack visual count")
ok(len(prompts["sheets"]) == 7, "prompt pack sheet count")
ok(len(prompts["sfx"]) == 101, f"prompt pack SFX output count expected 101, got {len(prompts['sfx'])}")
ok(len(prompts["music"]) == 14, "prompt pack music count")
ok(len(prompts["procedural_anm"]) == 103, "procedural ANM count")
ok(len(prompts["source_only"]) == 9, "source-only list count (2 fonts + 6 shots + 1 video)")
ok(counts["generated_total"] == 358 and counts["source_only_total"] == 112, f"asset counts summary: {counts}")
ok(not any("TEMP-ASSET" in p["prompt"] for p in prompts["visual"]), "TEMP-ASSET in visual prompts")

anim = json.loads(read("data/animation-audio.json"))
ok(anim["counts"]["anm"] == 110 and anim["counts"]["sheets"] == 7 and anim["counts"]["anm_procedural"] == 103, "ANM counts")
ok(anim["counts"]["sfx_base"] == 51 and anim["counts"]["sfx_outputs"] == 101, "SFX counts")
ok(anim["counts"]["music"] == 14 and anim["counts"]["hap"] == 8, "MUS/HAP counts")
anm_ids = [a["id"] for a in anim["anm"]]
ok(len(set(anm_ids)) == 110, "duplicate ANM IDs")
for area, expected in {"UI": 22, "MAP": 8, "PLAY": 20, "CHAR": 14, "VFX": 12, "CAM": 5, "AMB": 17, "TUT": 6, "END": 6}.items():
    ok(len([x for x in anm_ids if x.startswith(f"ANM-{area}-")]) == expected, f"ANM-{area} count")
for a in anim["anm"]:
    ok(bool(a["rm"]) and a["rm"] != "-", f"{a['id']} missing reduced-motion alternative")
    for sid in re.findall(r"SFX-[A-Z]+-\d{3}", a["sfx"]):
        ok(any(s["id"] == sid for s in anim["sfx"]), f"{a['id']} references unknown SFX {sid}")
    for hid in re.findall(r"HAP-\d{3}", a["hap"]):
        ok(any(h["id"] == hid for h in anim["hap"]), f"{a['id']} references unknown HAP {hid}")
sfx_ids = [s["id"] for s in anim["sfx"]]
ok(len(set(sfx_ids)) == 51, "duplicate/missing SFX base IDs")
for area, expected in {"UI": 18, "GP": 20, "CHAR": 9, "AMB": 4}.items():
    ok(len([x for x in sfx_ids if x.startswith(f"SFX-{area}-")]) == expected, f"SFX-{area} base count")
for s in anim["sfx"]:
    ok(s["variants"] >= 1, f"{s['id']} variants")
    if s["group"] in ("SFX", "UI"):
        ok(s["variants"] in (1, 2, 3, 4), f"{s['id']} variants out of 1-4")
ok([m["id"] for m in anim["music"]] == [f"MUS-{i:03d}" for i in range(1, 15)], "MUS IDs not MUS-001..014")
for m in anim["music"]:
    ok(m["lufs"] in ("-16 LUFS", "-15 LUFS", "-18 LUFS"), f"{m['id']} loudness")
    ok(isinstance(m["bpm"], int) and m["bpm"] > 0, f"{m['id']} BPM")
ok([h["id"] for h in anim["hap"]] == [f"HAP-{i:03d}" for i in range(1, 9)], "HAP IDs not HAP-001..008")

# asset-engine coverage of every output ID
ae = read("asset-engine.md")
for r in reg_rows:
    ok(f"`{r['asset_id']}`" in ae, f"asset-engine.md missing visual row {r['asset_id']}")
for s in anim["sheets"]:
    ok(f"`{s['anm']}`" in ae, f"asset-engine.md missing sheet {s['anm']}")
for x in prompts["sfx"]:
    ok(f"`{x['id']}`" in ae, f"asset-engine.md missing SFX output {x['id']}")
for m in anim["music"]:
    ok(f"`{m['id']}`" in ae, f"asset-engine.md missing music {m['id']}")
for aid in prompts["procedural_anm"]:
    ok(f"`{aid}`" in ae, f"asset-engine.md missing procedural ANM {aid}")
for aid in prompts["source_only"]:
    ok(f"`{aid}`" in ae, f"asset-engine.md missing source-only {aid}")
ok("PASS — zero missing prompts" in ae, "asset-engine.md coverage PASS line missing")
ok("TEMP-ASSET" not in re.sub(r"[^\n]*TEMP-ASSET[^\n]*", "", "\n".join(l for l in ae.splitlines() if l.startswith("| `TEMP-"))), "placeholder rows in asset-engine")
ok(not re.search(r"^\| `TEMP-ASSET", ae, re.M), "TEMP-ASSET prompt row in asset-engine")

# ---------------------------------------------------------------- animation-audio.md consistency
aa_md = read("animation-audio.md")
for aid in anm_ids:
    ok(f"`{aid}`" in aa_md, f"animation-audio.md missing ANM {aid}")
for sid in sfx_ids:
    ok(f"`{sid}`" in aa_md, f"animation-audio.md missing SFX {sid}")
for m in anim["music"]:
    ok(f"`{m['id']}`" in aa_md, f"animation-audio.md missing MUS {m['id']}")
for h in anim["hap"]:
    ok(f"`{h['id']}`" in aa_md, f"animation-audio.md missing HAP {h['id']}")

# ---------------------------------------------------------------- profile.json
prof = json.loads(read("data/profile.json"))
for key in ["title", "experience", "classification", "experience_hypothesis", "preset", "modules"]:
    ok(key in prof, f"profile.json missing {key}")
ok(prof["preset"] == "Standard", "profile.json preset must be Standard")
for key in ["player_fantasy", "player_promise", "core_action", "core_rule", "core_loop"]:
    ok(bool(prof["experience"].get(key)), f"profile.json experience missing {key}")
ok(prof["classification"]["dimension"] == "2.5D", "profile.json dimension")
ok(len(prof["modules"]) == 23, "profile.json modules should be 23")
ok(sum(1 for m in prof["modules"] if m["status"] == "ACTIVE") == 19 and sum(1 for m in prof["modules"] if m["status"] == "NOT APPLICABLE") == 4, "profile.json module status counts")

# ---------------------------------------------------------------- economy / contrast
econ = json.loads(read("data/economy-sim-results.json"))
ok(econ["runs"] == 10000 and econ["pass"] is True, "economy simulator not PASS")
ok(econ["total_reward"] == 541 and econ["total_cost"] == 416 and econ["end_surplus"] == 125, "economy totals")
ok(econ["negative_balance_runs"] == 0 and econ["soft_lock_runs"] == 0 and econ["all_items_owned_runs"] == 10000, "economy pass stats")
contrast = json.loads(read("data/contrast-results.json"))
ok(contrast["pass"] is True and len(contrast["pairs"]) == 22 and len(contrast["gem_glyphs"]) == 7, "contrast results incomplete/failed")
ok("12.76:1" in read("screens-and-ui.md") and "12.76:1" in read("accessibility-localization.md"), "measured contrast ratios not recorded in docs")
econ_md = read("economy.md")
ok("10,000" in econ_md and "541" in econ_md and "416" in econ_md and "125" in econ_md, "economy.md missing simulator totals")

# ---------------------------------------------------------------- reuse / manifest / licences / traceability
with (BASE / "registers" / "traceability.csv").open(encoding="utf-8") as f:
    trace = list(csv.DictReader(f))
ok(len(trace) == 217, f"traceability rows expected 217, got {len(trace)}")
for col in ["entity_type", "entity_id", "requirement_id", "design_id", "system_id", "component_id", "asset_or_data_id", "test_id", "status", "evidence"]:
    ok(col in trace[0], f"traceability missing column {col}")
req_rows = [r for r in trace if r["entity_type"] == "requirement"]
ok(len(req_rows) == 33 and [r["entity_id"] for r in req_rows] == [f"REQ-{i:03d}" for i in range(1, 34)], "traceability requirement rows mismatch")
for r in trace:
    for rid in re.findall(r"REQ-\d{3}", r["requirement_id"]):
        ok(rid in reqs, f"traceability {r['entity_id']} references unknown {rid}")
ok(len([r for r in trace if r["entity_type"] == "screen"]) == 22, "traceability screens != 22")
ok(len([r for r in trace if r["entity_type"] == "commission"]) == 24, "traceability commissions != 24")
ok(len([r for r in trace if r["entity_type"] == "reward"]) == 24, "traceability rewards != 24")
ok(len([r for r in trace if r["entity_type"] == "analytics_event"]) == 25, "traceability analytics != 25")
trace_md = read("registers/traceability.csv")
ok("DM-024" in trace_md and "ANL-025" in trace_md, "traceability missing last DM/ANL")

with (BASE / "reuse-register.csv").open(encoding="utf-8", newline="") as f:
    reuse = list(csv.DictReader(f))
ok(len(reuse) == 24, f"reuse rows expected 24, got {len(reuse)}")
ok(sum(1 for r in reuse if r["decision"] == "NEW") == 21, "reuse NEW count expected 21")
ok(all(r["rationale"].strip() for r in reuse), "reuse row missing rationale")
ok(all(r["decision"] in {"REUSE", "CONFIGURE", "COMPOSE", "EXTEND", "NEW", "REBUILD"} for r in reuse), "bad reuse decision")

manifest_md = read("deliverable-manifest.md")
manifest_rows = re.findall(r"^\| (DEL-\d{3}) \|", manifest_md, re.M)
ok(manifest_rows == [f"DEL-{i:03d}" for i in range(1, 31)], f"manifest rows mismatch: {len(manifest_rows)}")
ok(manifest_md.count("Written") >= 20 and "N/A —" in manifest_md, "manifest statuses incomplete")
for rel in ["DEL-014", "DEL-015", "DEL-018", "DEL-019"]:
    line = next(l for l in manifest_md.splitlines() if l.startswith(f"| {rel} |"))
    ok("N/A —" in line, f"{rel} must be N/A — reason")

lic_block = read("release-legal.md").split("### 5.6 Licence register")[1].split("### 5.7")[0]
lic_ids = re.findall(r"^\| `(LIC-\d{3})` \|", lic_block, re.M)
ok(lic_ids == [f"LIC-{i:03d}" for i in range(1, 13)], f"licence register expected LIC-001..012, got {lic_ids}")
ok(read("release-legal.md").count("HOLD") >= 10, "release-legal.md should mark HOLD verifications")

pol_md_text = read("registers/policy-register.md")
pol_lines = [l for l in pol_md_text.splitlines() if re.match(r"^\| POL-\d{3} \|", l)]
ok(all("verify current platform policy" in l for l in pol_lines), "some POL row lacks 'verify current platform policy'")
ok(all("http" in l for l in pol_lines), "some POL row lacks source URL")

# ---------------------------------------------------------------- modules / master / progress / readme
act_md = read("module-activation.md")
ok("Active module count: **19**" in act_md and "NOT APPLICABLE count: **4**" in act_md and "BLOCKED count: **0**" in act_md, "module activation summary counts")
for mod in ["Mechanics and interaction", "UI and screens", "Narrative and world", "Progression and economy", "Simulation and systems", "AI and procedural systems", "Monetization and live ops", "Retention", "Analytics and privacy", "Release and legal", "Asset prompts"]:
    ok(mod in act_md, f"module activation missing row {mod}")

master = read("GAME-DESIGN.md")
for needle in ["## 0. Document control", "## 2. Game Profile", "## 5. Core mechanics", "## 18. Registers snapshot", "## 19. Traceability", "## 21. Final self-check", "HOLD — awaiting prototype test results", "HOLD — verification pending"]:
    ok(needle in master, f"GAME-DESIGN.md missing {needle}")
progress = read("PROGRESS.md")
for needle in ["Gate 1", "Gate 2", "Gate 3", "Gate 4", "Gate 5", "Gate 6", "HOLD", "Next action", "Output root"]:
    ok(needle.lower() in progress.lower(), f"PROGRESS.md missing {needle}")
readme = (ROOT / "README.md")
ok(readme.is_file() and "Jewelry Master" in readme.read_text(encoding="utf-8"), "root README.md missing/empty")
ok((ROOT / ".gitignore").is_file(), "root .gitignore missing")

# ---------------------------------------------------------------- placeholder / forbidden text checks (docs excluding generated prompt pack/registers of IDs)
placeholder_re = re.compile(r"\bTBD\b|\bTODO\b|lorem ipsum|and so on", re.I)
for rel in REQUIRED_FILES:
    if rel.endswith(".md") and rel not in ("asset-engine.md",):
        text = read(rel)
        ok(not placeholder_re.search(text), f"placeholder text found in {rel}: {placeholder_re.search(text).group(0) if placeholder_re.search(text) else ''}")
for rel in REQUIRED_FILES:
    if rel.endswith(".md"):
        ok(not re.search(r"\betc\.", read(rel)), f"'etc.' found in {rel}")
# no ad vendor names (simple list of common ad/analytics SDK names; package says none named)
forbidden_vendors = ["AdMob", "Google Mobile Ads", "ironSource", "AppLovin", "Unity Ads", "Vungle", "AdColony", "Facebook Audience", "Firebase Analytics", "GameAnalytics", "AppsFlyer", "Adjust GmbH"]
for rel in REQUIRED_FILES:
    txt = read(rel) if rel.endswith((".md", ".csv")) else ""
    for v in forbidden_vendors:
        ok(v.lower() not in txt.lower(), f"vendor name {v} found in {rel}")

# ---------------------------------------------------------------- report
print(f"{'PASS' if not ERRORS else 'FAIL'} — {CHECKS} checks across {len(REQUIRED_FILES)} required files")
print(f"Counts: REQ {len(reqs)} · ASM {len(asm)} · DEC {len(dec)} · OQ {len(oq)} · RSK {len(rsk)} · POL {len(pol)} · ETH {len(eth)} · DM {len(dm_rows)} · TC {len(test_rows)} · SCR {len(scr_ids)} · STB {len(story_rows)}")
print(f"Content/data: commissions {summary['commissions']} · Atlas {summary['atlas_pages']} · Crown Gems {summary['crown_gems']} · Letters {summary['letters']} · twins {summary['total_twins']} · decoys {summary['total_decoys']} · cracked {summary['total_cracked']} · steps {summary['total_steps']} · dust {summary['total_dust']}")
print(f"Assets: visual {len(reg_rows)} · sheets {len(anim['sheets'])} · SFX {anim['counts']['sfx_base']} bases/{anim['counts']['sfx_outputs']} outputs · MUS {anim['counts']['music']} · HAP {anim['counts']['hap']} · generated {counts['generated_total']} · source-only {counts['source_only_total']}")
print(f"Traceability rows {len(trace)} · reuse rows {len(reuse)} · manifest rows {len(manifest_rows)} · contrast pairs {len(contrast['pairs'])}+{len(contrast['gem_glyphs'])}")
if ERRORS:
    print("\nFAILURES:")
    for e in ERRORS[:80]:
        print(" -", e)
    print(f"... {len(ERRORS)} total failures")
    sys.exit(1)
print("PASS — package is internally consistent at design/data level. Build, playtest, legal and release evidence remain HOLD.")

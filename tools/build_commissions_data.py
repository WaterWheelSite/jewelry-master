#!/usr/bin/env python3
"""Authoring builder for the 24 Star-Setting commissions (starsetting-schema/1).

Run: python tools/build_commissions_data.py
Writes .docs/gameplan/data/commissions.json. Canonical solutions are generated from
target placements and a legal breadth-first thread tree, then replayed by
tools/verify_commissions.py.
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / ".docs" / "gameplan" / "data" / "commissions.json"

EMOTIONS = [
    {"id": "wonder", "name": "Wonder", "gem": "Aurora Opal", "symbol": "four-point star", "glyph": "star4", "color": "#F6D98A"},
    {"id": "longing", "name": "Longing", "gem": "Tidal Moonstone", "symbol": "crescent moon", "glyph": "crescent", "color": "#9DB8E8"},
    {"id": "courage", "name": "Courage", "gem": "Ember Garnet", "symbol": "chevron", "glyph": "chevron", "color": "#E4573D"},
    {"id": "sorrow", "name": "Sorrow", "gem": "Deep Sapphire", "symbol": "teardrop", "glyph": "teardrop", "color": "#6E8BE0"},
    {"id": "serenity", "name": "Serenity", "gem": "Verdant Jade", "symbol": "leaf", "glyph": "leaf", "color": "#6FC49A"},
    {"id": "joy", "name": "Joy", "gem": "Sunfire Citrine", "symbol": "sun", "glyph": "sun", "color": "#F2A93B"},
    {"id": "love", "name": "Love", "gem": "Starheart Ruby", "symbol": "heart", "glyph": "heart", "color": "#FF7A9A"},
]
EMO = [e["id"] for e in EMOTIONS]
CUTS = ["round", "oval", "pear", "marquise", "emerald", "heart"]
CLOCK = ["N", "E", "S", "W"]
COLS, ROWS = 12, 7

CROWN_GEMS = {
    "CG-01": ("Aurora Opal", "wonder"),
    "CG-02": ("Tidal Moonstone", "longing"),
    "CG-03": ("Ember Garnet", "courage"),
    "CG-04": ("Deep Sapphire", "sorrow"),
    "CG-05": ("Verdant Jade", "serenity"),
    "CG-06": ("Sunfire Citrine", "joy"),
    "CG-07": ("Starheart Ruby", "love"),
}


def S(sid, cut, prongs, pos, fixed=None):
    return {
        "id": sid,
        "cut": cut,
        "prongs": prongs if isinstance(prongs, list) else [prongs],
        "pos": list(pos),
        "fixed_gem": fixed,
    }


def E(a, b, cracked=False):
    return {"a": a, "b": b, "cracked": cracked}


def pair(a, b):
    return tuple(sorted((a, b)))


def rot_back(prong: str, turns: int) -> str:
    return CLOCK[(CLOCK.index(prong) - turns) % 4]


def segments_cross(p1, p2, p3, p4):
    """True when closed segments p1-p2 and p3-p4 intersect other than at a shared endpoint."""
    def orient(a, b, c):
        return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])

    def on_seg(a, b, c):
        return min(a[0], b[0]) - 1e-9 <= c[0] <= max(a[0], b[0]) + 1e-9 and min(a[1], b[1]) - 1e-9 <= c[1] <= max(a[1], b[1]) + 1e-9

    o1, o2 = orient(p1, p2, p3), orient(p1, p2, p4)
    o3, o4 = orient(p3, p4, p1), orient(p3, p4, p2)
    if ((o1 > 0 and o2 < 0) or (o1 < 0 and o2 > 0)) and ((o3 > 0 and o4 < 0) or (o3 < 0 and o4 > 0)):
        return True
    if abs(o1) < 1e-9 and on_seg(p1, p2, p3):
        return True
    if abs(o2) < 1e-9 and on_seg(p1, p2, p4):
        return True
    if abs(o3) < 1e-9 and on_seg(p3, p4, p1):
        return True
    if abs(o4) < 1e-9 and on_seg(p3, p4, p2):
        return True
    return False


def make_commission(spec: dict, index: int) -> dict:
    cid = spec["id"]
    sockets = spec["sockets"]
    clasp = {"id": "C0", "pos": list(spec.get("clasp_pos", [0, 3]))}
    edges = spec["edges"]
    rule = sorted({pair(a, b) for a, b in spec["story_rule"]})
    if len(rule) < 2:
        raise ValueError(f"{cid}: rule needs at least 2 pairs")
    rule_set = set(rule)
    for a, b in rule:
        if a not in EMO or b not in EMO or a == b:
            raise ValueError(f"{cid}: bad rule pair {(a, b)}")
    rule_emotions = {x for p in rule for x in p}

    # Validate sockets
    socket_ids = []
    for s in sockets:
        sid = s["id"]
        if sid in socket_ids or sid == "C0":
            raise ValueError(f"{cid}: duplicate socket id {sid}")
        socket_ids.append(sid)
        if s["cut"] not in CUTS:
            raise ValueError(f"{cid}/{sid}: bad cut {s['cut']}")
        if len(s["prongs"]) not in (1, 2) or any(p not in CLOCK for p in s["prongs"]):
            raise ValueError(f"{cid}/{sid}: bad prongs {s['prongs']}")
        if len(set(s["prongs"])) != len(s["prongs"]):
            raise ValueError(f"{cid}/{sid}: duplicate prongs")
        if not (0 <= s["pos"][0] < COLS and 0 <= s["pos"][1] < ROWS):
            raise ValueError(f"{cid}/{sid}: pos out of bounds")
        if s["fixed_gem"]:
            if len(s["prongs"]) != 1:
                raise ValueError(f"{cid}/{sid}: fixed gem cannot be in a twin socket")
            if s["fixed_gem"]["emotion"] not in EMO:
                raise ValueError(f"{cid}/{sid}: bad fixed emotion")
            if s["fixed_gem"].get("notch", s["prongs"][0]) != s["prongs"][0]:
                raise ValueError(f"{cid}/{sid}: fixed gem notch must equal prong")
            s["fixed_gem"]["notch"] = s["prongs"][0]
    positions = [clasp["pos"]] + [s["pos"] for s in sockets]
    if len(set(map(tuple, positions))) != len(positions):
        raise ValueError(f"{cid}: duplicate board positions")
    by_id = {s["id"]: s for s in sockets}
    nodes = set(socket_ids) | {"C0"}

    # Validate edges + planarity
    seen_edges = set()
    for e in edges:
        key = tuple(sorted((e["a"], e["b"])))
        if e["a"] == e["b"] or e["a"] not in nodes or e["b"] not in nodes:
            raise ValueError(f"{cid}: bad edge {e}")
        if key in seen_edges:
            raise ValueError(f"{cid}: duplicate edge {key}")
        seen_edges.add(key)
    pos = {n: tuple(p) for n, p in [(clasp["id"], clasp["pos"])] + [(s["id"], s["pos"]) for s in sockets]}
    for i, e1 in enumerate(edges):
        for e2 in edges[i + 1:]:
            if {e1["a"], e1["b"]} & {e2["a"], e2["b"]}:
                continue
            if segments_cross(pos[e1["a"]], pos[e1["b"]], pos[e2["a"]], pos[e2["b"]]):
                raise ValueError(f"{cid}: edges cross {e1} and {e2}")

    assign = spec["assign"]
    if set(assign) - set(socket_ids):
        raise ValueError(f"{cid}: assign references unknown socket {set(assign) - set(socket_ids)}")

    gems = []
    gem_by_socket = {}
    next_gem = 1

    def new_gem(emotion, cut, notch, half=None, decoy=False):
        nonlocal next_gem
        gid = f"G{next_gem}"
        next_gem += 1
        g = {"id": gid, "emotion": emotion, "cut": cut, "notch": notch, "half": half, "decoy": decoy}
        gems.append(g)
        return g

    # Real gems in socket order
    for s in sockets:
        sid = s["id"]
        if s["fixed_gem"]:
            if sid in assign:
                raise ValueError(f"{cid}/{sid}: fixed socket must not be assigned a loose gem")
            gem_by_socket[sid] = {"fixed": True, "emotion": s["fixed_gem"]["emotion"]}
            continue
        if sid not in assign:
            raise ValueError(f"{cid}/{sid}: missing assignment")
        a = assign[sid]
        if len(s["prongs"]) == 2:
            turns = a["turns"]
            if not isinstance(turns, list) or len(turns) != 2:
                raise ValueError(f"{cid}/{sid}: twin assignment needs two turn counts")
            g_a = new_gem(a["emotion"], s["cut"], rot_back(s["prongs"][0], turns[0]), "A")
            g_b = new_gem(a["emotion"], s["cut"], rot_back(s["prongs"][1], turns[1]), "B")
            gem_by_socket[sid] = {"fixed": False, "twin": True, "emotion": a["emotion"], "gems": [g_a, g_b], "turns": turns}
        else:
            if isinstance(a["turns"], list):
                raise ValueError(f"{cid}/{sid}: single socket needs one turn count")
            g = new_gem(a["emotion"], s["cut"], rot_back(s["prongs"][0], a["turns"]), None)
            gem_by_socket[sid] = {"fixed": False, "twin": False, "emotion": a["emotion"], "gems": [g], "turns": a["turns"]}

    # Decoys
    for d in spec["decoys"]:
        emotion, cut = d["emotion"], d["cut"]
        g = new_gem(emotion, cut, "N", None, decoy=True)
        accepted = []
        for s in sockets:
            if s["fixed_gem"] or s["cut"] != cut:
                continue
            if len(s["prongs"]) == 2:
                continue  # full decoy cannot enter a twin socket
            accepted.append(s["id"])
        clasp_neighbors = {e["a"] if e["b"] == "C0" else e["b"] for e in edges if "C0" in (e["a"], e["b"])}
        if accepted:
            if emotion in rule_emotions:
                raise ValueError(f"{cid}: decoy {emotion} appears in rule; use an absent emotion or make it shape-unusable")
            if set(accepted) & clasp_neighbors:
                raise ValueError(f"{cid}: decoy {cut} can be seated next to clasp; change cut or position")
        g["_accepted"] = accepted  # stripped before output

    # Build canonical operations
    solution = []
    for s in sockets:
        info = gem_by_socket[s["id"]]
        if info["fixed"]:
            continue
        if info.get("twin"):
            ga, gb = info["gems"]
            solution.append({"op": "seat", "gem": ga["id"], "socket": s["id"]})
            solution.append({"op": "seat", "gem": gb["id"], "socket": s["id"]})
            for g, turns in zip((ga, gb), info["turns"]):
                for _ in range(turns):
                    solution.append({"op": "turn", "gem": g["id"]})
            solution.append({"op": "fuse", "socket": s["id"]})
        else:
            g = info["gems"][0]
            solution.append({"op": "seat", "gem": g["id"], "socket": s["id"]})
            for _ in range(info["turns"]):
                solution.append({"op": "turn", "gem": g["id"]})

    # Legal BFS thread tree from the clasp
    def ready_emotion(node):
        if node == "C0":
            return None
        return gem_by_socket[node]["emotion"]

    adj = {n: [] for n in nodes}
    for e in edges:
        if e["cracked"]:
            continue
        adj[e["a"]].append(e["b"])
        adj[e["b"]].append(e["a"])
    for n in adj:
        adj[n].sort()

    def edge_legal(a, b):
        if a == "C0" or b == "C0":
            return True
        return pair(ready_emotion(a), ready_emotion(b)) in rule_set

    parent = {"C0": None}
    queue = ["C0"]
    order = []
    while queue:
        cur = queue.pop(0)
        for nb in adj[cur]:
            if nb in parent or not edge_legal(cur, nb):
                continue
            parent[nb] = cur
            order.append((cur, nb))
            queue.append(nb)
    if set(parent) != nodes:
        raise ValueError(f"{cid}: no legal thread tree; reached {sorted(parent)}, missing {sorted(nodes - set(parent))}")
    for a, b in order:
        solution.append({"op": "thread", "a": a, "b": b})

    # Strip helper key
    for g in gems:
        g.pop("_accepted", None)

    seats = sum(2 if len(s["prongs"]) == 2 else 1 for s in sockets)
    loose_real = sum(1 for g in gems if not g["decoy"])
    twins = sum(1 for s in sockets if len(s["prongs"]) == 2)
    stats = {
        "sockets": len(sockets),
        "seats": seats,
        "fixed_gems": sum(1 for s in sockets if s["fixed_gem"]),
        "twins": twins,
        "decoys": sum(1 for g in gems if g["decoy"]),
        "cracked": sum(1 for e in edges if e["cracked"]),
        "tray_real": loose_real,
        "tray_total": len(gems),
        "rule_pairs": len(rule),
        "turns": sum(1 for op in solution if op["op"] == "turn"),
        "threads": sum(1 for op in solution if op["op"] == "thread"),
        "steps": len(solution),
    }
    if loose_real + stats["fixed_gems"] != seats:
        raise ValueError(f"{cid}: gem/seat mismatch ({loose_real}+{stats['fixed_gems']} vs {seats})")

    out = {
        "id": cid,
        "index": index,
        "chapter": spec["chapter"],
        "title": spec["title"],
        "jewel_type": spec["jewel_type"],
        "customer_id": spec["customer_id"],
        "customer_name": spec["customer_name"],
        "place": spec["place"],
        "tier": spec["tier"],
        "type": spec["type"],
        "new_element": spec["new_element"],
        "story_rule": [list(p) for p in rule],
        "story_beat_ids": spec["story_beat_ids"],
        "atlas_page_id": f"ATL-{index:02d}",
        "atlas_page_title": spec["memory_title"],
        "memory_title": spec["memory_title"],
        "crown_gem_id": spec.get("crown_gem_id"),
        "crown_gem_name": CROWN_GEMS[spec["crown_gem_id"]][0] if spec.get("crown_gem_id") else None,
        "mother_letter_id": spec.get("mother_letter_id"),
        "dust_reward": spec["dust_reward"],
        "estimated_time_s": spec["estimated_time_s"],
        "target_success": spec["target_success"],
        "music_base": spec["music_base"],
        "music_layer": spec["music_layer"],
        "board": {"cols": COLS, "rows": ROWS, "clasp": clasp},
        "sockets": sockets,
        "edges": edges,
        "gems": gems,
        "solution": solution,
        "stats": stats,
    }
    return out


CHAPTERS = [
    {
        "id": "CH-01",
        "title": "The Dust on the Bench",
        "location": "Mira's workshop, Coppergate Lane",
        "mystery": "Why is the inherited necklace's central setting empty, and why does the workshop react to every repaired piece?",
        "workshop_tier": "Dust-Stained Bench → Warm Atelier",
        "music_base": "MUS-003",
        "music_layer": "MUS-004",
    },
    {
        "id": "CH-02",
        "title": "The Unremembered Market",
        "location": "Coppergate Market, Aurelia",
        "mystery": "Why are names fading in the market, and what is the elegant assayer Odessa really collecting?",
        "workshop_tier": "Warm Atelier → Starlit Workshop",
        "music_base": "MUS-005",
        "music_layer": "MUS-006",
    },
    {
        "id": "CH-03",
        "title": "The Star Makers' Archive",
        "location": "The hidden atelier beneath the workshop",
        "mystery": "What really happened to the Star Makers, and why did Mira hide the seventh stone?",
        "workshop_tier": "Starlit Workshop → Star-Makers' Study",
        "music_base": "MUS-007",
        "music_layer": "MUS-008",
    },
    {
        "id": "CH-04",
        "title": "The Crown of Forgotten Stars",
        "location": "The Celestial Forge beneath Aurelia",
        "mystery": "Will Lumi complete the Crown, and what did Mira truly intend for the Starheart Ruby?",
        "workshop_tier": "Star-Makers' Study → Celestial Bench",
        "music_base": "MUS-009",
        "music_layer": "MUS-010",
    },
]

# Reusable graph topologies (positions and edges are hand-authored; crossing is checked by the builder).
G8 = [
    S("S1", "round", "E", (2,3)), S("S2", "oval", "S", (4,2)), S("S3", "pear", "N", (4,4)),
    S("S4", "heart", ["W","E"], (6,2)), S("S5", "emerald", ["W","E"], (6,4)), S("S6", "marquise", "E", (8,3)),
]
G8B = [
    S("S1", "round", "E", (2,3)), S("S2", "oval", "S", (4,2)), S("S3", "pear", "N", (4,4)),
    S("S4", "heart", ["W","E"], (6,2)), S("S5", "marquise", "E", (6,4)), S("S6", "emerald", ["W","E"], (8,2)),
    S("S7", "round", ["W","E"], (8,4)), S("S8", "oval", "W", (10,3)),
]
G9 = [
    S("S1", "oval", "E", (2,3)), S("S2", "round", "S", (4,2)), S("S3", "pear", "N", (4,4)),
    S("S4", "heart", ["W","E"], (6,1)), S("S5", "emerald", ["W","E"], (6,3)), S("S6", "marquise", ["W","E"], (6,5)),
    S("S7", "round", ["W","E"], (8,2)), S("S8", "heart", "E", (8,4)), S("S9", "marquise", "W", (10,3)),
]
G10 = [
    S("S1", "oval", "E", (2,3)), S("S2", "round", "S", (4,2)), S("S3", "pear", "N", (4,4)),
    S("S4", "heart", ["W","E"], (6,1)), S("S5", "emerald", ["W","E"], (6,3)), S("S6", "marquise", ["W","E"], (6,5)),
    S("S7", "round", ["W","E"], (8,2)), S("S8", "heart", ["W","E"], (8,4)), S("S9", "oval", "W", (10,2)),
    S("S10", "oval", "W", (10,4)),
]

E_G8 = [E("C0","S1"), E("S1","S2"), E("S1","S3"), E("S2","S4"), E("S3","S5"), E("S4","S6"), E("S5","S6"),
        E("S2","S3"), E("S4","S5",True), E("S2","S5",True), E("S2","S3",True)]
E_G8_TWOTWIN = [E("C0","S1"), E("S1","S2"), E("S1","S3"), E("S2","S4"), E("S3","S5"), E("S4","S6"), E("S5","S6"),
                E("S2","S3"), E("S4","S5",True), E("S2","S5",True)]
E_G8B = [E("C0","S1"), E("S1","S2"), E("S1","S3"), E("S2","S4"), E("S3","S5"), E("S4","S6"), E("S5","S6"),
         E("S5","S7"), E("S6","S7"), E("S7","S8"), E("S2","S3"), E("S4","S5",True), E("S2","S5",True),
         E("S2","S3",True), E("S6","S8",True)]
E_G9 = [E("C0","S1"), E("S1","S2"), E("S1","S3"), E("S2","S4"), E("S2","S5"), E("S3","S5"), E("S3","S6"),
        E("S4","S7"), E("S5","S7"), E("S5","S8"), E("S6","S8"), E("S7","S9"), E("S8","S9"),
        E("S7","S8"), E("S4","S5"), E("S5","S6")]
E_G9_CRACK5 = [E("C0","S1"), E("S1","S2"), E("S1","S3"), E("S2","S4"), E("S3","S5"), E("S3","S6"),
               E("S4","S7"), E("S5","S7"), E("S5","S8"), E("S6","S8"), E("S7","S9"),
               E("S7","S8",True), E("S4","S5",True), E("S5","S6",True), E("S2","S5",True), E("S8","S9",True)]
# Six cracked grooves on the 10-socket graph; S4 still reaches the clasp through S2, S10 through S9.
E_G10_CRACK6 = [
    E("C0","S1"), E("S1","S2"), E("S1","S3"), E("S2","S4"), E("S2","S5",True), E("S3","S5"), E("S3","S6"),
    E("S4","S7",True), E("S5","S7"), E("S5","S8"), E("S6","S8"), E("S7","S9"), E("S8","S10",True),
    E("S7","S8",True), E("S9","S10"), E("S4","S5",True), E("S5","S6",True),
]
# Add a fifth/sixth crack on a chord that is not used: S4-S5, S5-S6, S7-S8, S2-S5, S4-S7, S8-S10.
# We still need six cracks total; add S2-S5 as cracked above and S8-S10. Ensure S4's only path is C0-S1-S2-S4.

SPECS = []

def add(**kw):
    SPECS.append(kw)

# ---------------- Chapter 1 — The Dust on the Bench ----------------
add(
    id="CN-01-01", chapter="CH-01", title="The Unfinished Setting", jewel_type="Unfinished Hushlight Necklace",
    customer_id="CHAR-01", customer_name="Lumi", place="Mira's workshop — the velvet bench",
    tier="Tutorial", type="tutorial", new_element="Seat, Turn, Thread",
    memory_title="The Setting That Waited", dust_reward=10, estimated_time_s=120, target_success=0.95,
    music_base="MUS-003", music_layer="MUS-004", story_beat_ids=["STB-004", "STB-028"],
    story_rule=[("wonder", "longing"), ("longing", "serenity")],
    sockets=[S("S1","round","E",(2,3)), S("S2","pear","S",(4,3)), S("S3","emerald","N",(6,3))],
    edges=[E("C0","S1"), E("S1","S2"), E("S2","S3")],
    assign={"S1":{"emotion":"wonder","turns":1}, "S2":{"emotion":"longing","turns":2}, "S3":{"emotion":"serenity","turns":0}},
    decoys=[],
)
add(
    id="CN-01-02", chapter="CH-01", title="The Baker's Locket", jewel_type="Flour-Dusted Locket",
    customer_id="CL-01", customer_name="Marisol the baker", place="Mira's workshop — morning counter",
    tier="Easy", type="standard", new_element="Branching thread + first decoy",
    memory_title="The Recipe Behind the Smell", dust_reward=12, estimated_time_s=150, target_success=0.90,
    music_base="MUS-003", music_layer="MUS-004", story_beat_ids=["STB-005", "STB-029"],
    story_rule=[("wonder", "joy"), ("wonder", "serenity"), ("joy", "longing")],
    sockets=[S("S1","oval","E",(2,3)), S("S2","round","S",(4,2)), S("S3","heart","N",(4,4)), S("S4","pear","E",(6,2))],
    edges=[E("C0","S1"), E("S1","S2"), E("S1","S3"), E("S2","S4")],
    assign={"S1":{"emotion":"wonder","turns":1}, "S2":{"emotion":"joy","turns":2}, "S3":{"emotion":"serenity","turns":1}, "S4":{"emotion":"longing","turns":0}},
    decoys=[{"emotion":"courage","cut":"round"}],
)
add(
    id="CN-01-03", chapter="CH-01", title="The Ring That Waited", jewel_type="Broken Engagement Ring",
    customer_id="CL-02", customer_name="Old Fen the clockmaker", place="Mira's workshop — rainy afternoon",
    tier="Easy", type="standard", new_element="Twin socket + Fuse",
    memory_title="The Hour She Chose to Keep", dust_reward=14, estimated_time_s=180, target_success=0.86,
    music_base="MUS-003", music_layer="MUS-004", story_beat_ids=["STB-006", "STB-030"],
    story_rule=[("longing","sorrow"), ("longing","courage"), ("sorrow","serenity"), ("courage","joy")],
    sockets=[S("S1","oval","E",(2,3)), S("S2","round","S",(4,2)), S("S3","pear","N",(4,4)), S("S4","round",["W","E"],(6,2)), S("S5","marquise","E",(6,4))],
    edges=[E("C0","S1"), E("S1","S2"), E("S1","S3"), E("S2","S4"), E("S3","S5")],
    assign={"S1":{"emotion":"longing","turns":1}, "S2":{"emotion":"sorrow","turns":2}, "S3":{"emotion":"courage","turns":1}, "S4":{"emotion":"serenity","turns":[1,2]}, "S5":{"emotion":"joy","turns":0}},
    decoys=[],
)
add(
    id="CN-01-04", chapter="CH-01", title="The Charm Bracelet", jewel_type="Child's Charm Bracelet",
    customer_id="CHAR-05", customer_name="Pip", place="Mira's workshop — doorstep",
    tier="Medium", type="standard", new_element="Cracked grooves + second decoy",
    memory_title="The Family at the Long Table", dust_reward=15, estimated_time_s=200, target_success=0.80,
    music_base="MUS-003", music_layer="MUS-004", story_beat_ids=["STB-007", "STB-031"],
    story_rule=[("love","joy"), ("love","longing"), ("joy","serenity"), ("longing","wonder")],
    sockets=[S("S1","oval","E",(2,3)), S("S2","round","S",(4,2)), S("S3","heart","N",(4,4)), S("S4","pear",["W","E"],(6,2)), S("S5","marquise","E",(6,4))],
    edges=[E("C0","S1"), E("S1","S2"), E("S1","S3"), E("S2","S4"), E("S3","S5"), E("S4","S5",True), E("S2","S5",True)],
    assign={"S1":{"emotion":"love","turns":1}, "S2":{"emotion":"joy","turns":2}, "S3":{"emotion":"longing","turns":1}, "S4":{"emotion":"serenity","turns":[2,1]}, "S5":{"emotion":"wonder","turns":0}},
    decoys=[{"emotion":"courage","cut":"heart"}],
)
add(
    id="CN-01-05", chapter="CH-01", title="The Lamplighter's Cufflink", jewel_type="Lamplighter's Cufflink",
    customer_id="CHAR-03", customer_name="Tobin", place="Mira's workshop — dusk",
    tier="Medium", type="relax", new_element="Combined twin, decoy and cracked grooves",
    memory_title="Laughing in the Rain", dust_reward=16, estimated_time_s=210, target_success=0.85,
    music_base="MUS-003", music_layer="MUS-004", story_beat_ids=["STB-008", "STB-032"],
    story_rule=[("courage","sorrow"), ("courage","joy"), ("sorrow","wonder"), ("joy","serenity")],
    sockets=[S("S1","round","E",(2,3)), S("S2","oval","S",(4,2)), S("S3","pear","N",(4,4)), S("S4","emerald","S",(6,1)), S("S5","round",["W","E"],(6,3)), S("S6","marquise","N",(6,5))],
    edges=[E("C0","S1"), E("S1","S2"), E("S1","S3"), E("S2","S4"), E("S2","S5"), E("S3","S5"), E("S3","S6"), E("S4","S5",True), E("S5","S6",True)],
    assign={"S1":{"emotion":"courage","turns":1}, "S2":{"emotion":"sorrow","turns":3}, "S3":{"emotion":"joy","turns":2}, "S4":{"emotion":"wonder","turns":1}, "S5":{"emotion":"wonder","turns":[1,2]}, "S6":{"emotion":"serenity","turns":0}},
    decoys=[{"emotion":"love","cut":"oval"}],
)
add(
    id="CN-01-06", chapter="CH-01", title="The Aurora Brooch", jewel_type="Aurora Brooch",
    customer_id="CHAR-02", customer_name="Mira's sealed letter", place="Mira's workshop — hidden stair awakens",
    tier="Medium", type="story", new_element="Chapter capstone: every Chapter 1 idea",
    memory_title="The First Letter", dust_reward=24, estimated_time_s=240, target_success=0.78,
    music_base="MUS-003", music_layer="MUS-004", story_beat_ids=["STB-009", "STB-033", "STB-052"],
    crown_gem_id="CG-01", mother_letter_id="ML-01",
    story_rule=[("wonder","joy"), ("wonder","longing"), ("joy","love"), ("joy","courage"), ("courage","serenity"), ("longing","courage")],
    sockets=[S("S1","round","E",(2,3)), S("S2","oval","S",(4,2)), S("S3","pear","N",(4,4)), S("S4","heart","E",(6,2)), S("S5","marquise",["W","E"],(6,4)), S("S6","emerald","W",(8,3))],
    edges=[E("C0","S1"), E("S1","S2"), E("S1","S3"), E("S2","S4"), E("S3","S5"), E("S4","S6"), E("S5","S6"), E("S4","S5",True), E("S2","S5",True)],
    assign={"S1":{"emotion":"wonder","turns":1}, "S2":{"emotion":"joy","turns":2}, "S3":{"emotion":"longing","turns":1}, "S4":{"emotion":"love","turns":3}, "S5":{"emotion":"courage","turns":[1,2]}, "S6":{"emotion":"serenity","turns":0}},
    decoys=[{"emotion":"sorrow","cut":"oval"}],
)

# ---------------- Chapter 2 — The Unremembered Market ----------------
add(
    id="CN-02-07", chapter="CH-02", title="The Tea-Seller's Signet", jewel_type="Tea-Seller's Signet Ring",
    customer_id="CL-03", customer_name="Anise the tea seller", place="Coppergate Market — open stall",
    tier="Medium", type="standard", new_element="Two twin sockets",
    memory_title="The Name in the Tea Leaves", dust_reward=16, estimated_time_s=260, target_success=0.72,
    music_base="MUS-005", music_layer="MUS-006", story_beat_ids=["STB-010", "STB-034"],
    story_rule=[("serenity","joy"), ("serenity","wonder"), ("joy","love"), ("wonder","longing"), ("love","courage"), ("longing","courage")],
    sockets=[S("S1","round","E",(2,3)), S("S2","oval","S",(4,2)), S("S3","pear","N",(4,4)), S("S4","heart",["W","E"],(6,2)), S("S5","emerald",["W","E"],(6,4)), S("S6","marquise","W",(8,3))],
    edges=[E("C0","S1"), E("S1","S2"), E("S1","S3"), E("S2","S4"), E("S3","S5"), E("S4","S6"), E("S5","S6"), E("S2","S3"), E("S4","S5",True), E("S2","S5",True)],
    assign={"S1":{"emotion":"serenity","turns":1}, "S2":{"emotion":"joy","turns":2}, "S3":{"emotion":"wonder","turns":3}, "S4":{"emotion":"love","turns":[1,2]}, "S5":{"emotion":"longing","turns":[2,1]}, "S6":{"emotion":"courage","turns":0}},
    decoys=[{"emotion":"sorrow","cut":"oval"}],
)
add(
    id="CN-02-08", chapter="CH-02", title="The Moonlit Earrings", jewel_type="Pair of Moonlit Earrings",
    customer_id="CHAR-04", customer_name="Madame Odessa Vane", place="Mira's workshop — a fine carriage at the door",
    tier="Medium", type="story", new_element="Two decoys; Odessa's first visit",
    memory_title="The Assayer's Courtesy", dust_reward=25, estimated_time_s=270, target_success=0.70,
    music_base="MUS-005", music_layer="MUS-006", story_beat_ids=["STB-011", "STB-035", "STB-053"],
    crown_gem_id="CG-02", mother_letter_id="ML-02",
    story_rule=[("longing","sorrow"), ("longing","wonder"), ("sorrow","courage"), ("wonder","serenity"), ("courage","joy"), ("serenity","joy")],
    sockets=[S("S1","oval","E",(2,3)), S("S2","pear","S",(4,2)), S("S3","round","N",(4,4)), S("S4","heart",["W","E"],(6,2)), S("S5","emerald",["W","E"],(6,4)), S("S6","marquise","W",(8,3))],
    edges=[E("C0","S1"), E("S1","S2"), E("S1","S3"), E("S2","S4"), E("S3","S5"), E("S4","S6"), E("S5","S6"), E("S4","S5",True), E("S2","S5",True), E("S2","S3",True)],
    assign={"S1":{"emotion":"longing","turns":1}, "S2":{"emotion":"sorrow","turns":2}, "S3":{"emotion":"wonder","turns":1}, "S4":{"emotion":"courage","turns":[2,1]}, "S5":{"emotion":"serenity","turns":[1,3]}, "S6":{"emotion":"joy","turns":0}},
    decoys=[{"emotion":"love","cut":"pear"}, {"emotion":"love","cut":"round"}],
)
add(
    id="CN-02-09", chapter="CH-02", title="The Music Box Pendant", jewel_type="Music Box Pendant",
    customer_id="CL-04", customer_name="Cass the violinist", place="Mira's workshop — a tune half-remembered",
    tier="Hard", type="standard", new_element="7 sockets; Love joins the thread",
    memory_title="The Tune Her Mother Sang", dust_reward=18, estimated_time_s=300, target_success=0.65,
    music_base="MUS-005", music_layer="MUS-006", story_beat_ids=["STB-012", "STB-036"],
    story_rule=[("joy","wonder"), ("joy","serenity"), ("wonder","longing"), ("serenity","courage"), ("longing","love"), ("courage","love"), ("love","wonder")],
    sockets=[S("S1","round","E",(2,3)), S("S2","oval","S",(4,2)), S("S3","pear","N",(4,4)), S("S4","heart",["W","E"],(6,2)), S("S5","emerald",["W","E"],(6,4)), S("S6","marquise","E",(8,3)), S("S7","round","W",(10,3))],
    edges=[E("C0","S1"), E("S1","S2"), E("S1","S3"), E("S2","S4"), E("S3","S5"), E("S4","S6"), E("S5","S6"), E("S6","S7"), E("S2","S3"), E("S4","S5",True), E("S2","S5",True)],
    assign={"S1":{"emotion":"joy","turns":1}, "S2":{"emotion":"wonder","turns":2}, "S3":{"emotion":"serenity","turns":1}, "S4":{"emotion":"longing","turns":[2,1]}, "S5":{"emotion":"courage","turns":[1,2]}, "S6":{"emotion":"love","turns":3}, "S7":{"emotion":"wonder","turns":0}},
    decoys=[{"emotion":"sorrow","cut":"pear"}, {"emotion":"sorrow","cut":"marquise"}],
)
add(
    id="CN-02-10", chapter="CH-02", title="The Dancer's Anklet", jewel_type="Dancer's Anklet",
    customer_id="CL-05", customer_name="Nadia the dancer", place="Coppergate Market — after the rain",
    tier="Hard", type="standard", new_element="4-way star graph",
    memory_title="The Steps at Her Sister's Wedding", dust_reward=19, estimated_time_s=330, target_success=0.62,
    music_base="MUS-005", music_layer="MUS-006", story_beat_ids=["STB-013", "STB-037"],
    story_rule=[("courage","joy"), ("courage","serenity"), ("joy","love"), ("serenity","longing"), ("love","wonder"), ("longing","wonder")],
    sockets=[S("S1","oval","E",(2,3)), S("S2","round","S",(4,2)), S("S3","pear","N",(4,4)), S("S4","emerald",["W","E"],(6,2)), S("S5","heart",["W","E"],(6,4)), S("S6","marquise","E",(8,2)), S("S7","round","W",(8,4))],
    edges=[E("C0","S1"), E("S1","S2"), E("S1","S3"), E("S2","S4"), E("S3","S5"), E("S4","S6"), E("S5","S7"), E("S4","S5",True), E("S2","S5",True), E("S6","S7",True), E("S2","S3")],
    assign={"S1":{"emotion":"courage","turns":1}, "S2":{"emotion":"joy","turns":2}, "S3":{"emotion":"serenity","turns":1}, "S4":{"emotion":"love","turns":[2,1]}, "S5":{"emotion":"longing","turns":[1,3]}, "S6":{"emotion":"wonder","turns":2}, "S7":{"emotion":"wonder","turns":0}},
    decoys=[{"emotion":"sorrow","cut":"round"}, {"emotion":"sorrow","cut":"pear"}],
)
add(
    id="CN-02-11", chapter="CH-02", title="The Archivist's Spectacle Chain", jewel_type="Archivist's Spectacle Chain",
    customer_id="CL-06", customer_name="Master Quill the archivist", place="Mira's workshop — an official order",
    tier="Hard", type="standard", new_element="A jewel that contradicts the official history",
    memory_title="The Page That Was Cut Out", dust_reward=20, estimated_time_s=330, target_success=0.60,
    music_base="MUS-005", music_layer="MUS-006", story_beat_ids=["STB-014", "STB-038"],
    story_rule=[("serenity","sorrow"), ("serenity","wonder"), ("sorrow","longing"), ("wonder","courage"), ("longing","joy"), ("courage","joy"), ("joy","wonder")],
    sockets=[S("S1","round","E",(2,3)), S("S2","pear","S",(4,2)), S("S3","oval","N",(4,4)), S("S4","heart",["W","E"],(6,2)), S("S5","emerald",["W","E"],(6,4)), S("S6","marquise","E",(8,3)), S("S7","round","W",(10,3))],
    edges=[E("C0","S1"), E("S1","S2"), E("S1","S3"), E("S2","S4"), E("S3","S5"), E("S4","S6"), E("S5","S6"), E("S6","S7"), E("S2","S3"), E("S2","S5",True), E("S4","S5",True)],
    assign={"S1":{"emotion":"serenity","turns":1}, "S2":{"emotion":"sorrow","turns":2}, "S3":{"emotion":"wonder","turns":1}, "S4":{"emotion":"longing","turns":[2,1]}, "S5":{"emotion":"courage","turns":[1,2]}, "S6":{"emotion":"joy","turns":3}, "S7":{"emotion":"wonder","turns":0}},
    decoys=[{"emotion":"love","cut":"pear"}, {"emotion":"love","cut":"oval"}],
)
add(
    id="CN-02-12", chapter="CH-02", title="The Garnet Ring", jewel_type="Captain's Garnet Ring",
    customer_id="CL-07", customer_name="Captain Brann", place="Mira's workshop — closing time",
    tier="Hard", type="story", new_element="3 twin sockets; Odessa's true aim surfaces",
    memory_title="The Night the Chorus Broke", dust_reward=28, estimated_time_s=360, target_success=0.58,
    music_base="MUS-005", music_layer="MUS-006", story_beat_ids=["STB-015", "STB-039", "STB-054"],
    crown_gem_id="CG-03", mother_letter_id="ML-03",
    story_rule=[("courage","sorrow"), ("courage","longing"), ("sorrow","longing"), ("longing","joy"), ("longing","wonder"), ("joy","wonder"), ("joy","love"), ("wonder","love")],
    sockets=[S("S1","oval","E",(2,3)), S("S2","round","S",(4,2)), S("S3","pear","N",(4,4)), S("S4","heart",["W","E"],(6,2)), S("S5","emerald",["W","E"],(6,4)), S("S6","marquise","E",(8,2)), S("S7","round",["W","E"],(8,4)), S("S8","oval","W",(10,3))],
    edges=[E("C0","S1"), E("S1","S2"), E("S1","S3"), E("S2","S4"), E("S3","S5"), E("S4","S6"), E("S5","S6"), E("S5","S7"), E("S6","S7"), E("S7","S8"), E("S2","S3",True), E("S4","S5",True), E("S2","S5",True)],
    assign={"S1":{"emotion":"courage","turns":1}, "S2":{"emotion":"sorrow","turns":2}, "S3":{"emotion":"longing","turns":1}, "S4":{"emotion":"longing","turns":[3,1]}, "S5":{"emotion":"joy","turns":[2,1]}, "S6":{"emotion":"wonder","turns":2}, "S7":{"emotion":"love","turns":[1,2]}, "S8":{"emotion":"wonder","turns":0}},
    decoys=[{"emotion":"serenity","cut":"round"}, {"emotion":"serenity","cut":"pear"}, {"emotion":"serenity","cut":"marquise"}],
)

# ---------------- Chapter 3 — The Star Makers' Archive ----------------
add(
    id="CN-03-13", chapter="CH-03", title="The Apprentice's First Pin", jewel_type="Star Maker Apprentice Pin",
    customer_id="CHAR-01", customer_name="Lumi", place="The Star Makers' Archive — first light",
    tier="Hard", type="standard", new_element="8 sockets; four cracked grooves; archive opens",
    memory_title="Mira at Fifteen", dust_reward=20, estimated_time_s=300, target_success=0.60,
    music_base="MUS-007", music_layer="MUS-008", story_beat_ids=["STB-016", "STB-040"],
    story_rule=[("wonder","courage"), ("wonder","longing"), ("courage","serenity"), ("longing","joy"), ("serenity","joy"), ("joy","love"), ("love","wonder")],
    sockets=[S("S1","round","E",(2,3)), S("S2","oval","S",(4,2)), S("S3","pear","N",(4,4)), S("S4","heart",["W","E"],(6,2)), S("S5","marquise","E",(6,4)), S("S6","emerald",["W","E"],(8,2)), S("S7","round",["W","E"],(8,4)), S("S8","oval","W",(10,3))],
    edges=[E("C0","S1"), E("S1","S2"), E("S1","S3"), E("S2","S4"), E("S3","S5"), E("S4","S6"), E("S5","S6"), E("S5","S7"), E("S6","S7"), E("S7","S8"), E("S2","S3",True), E("S4","S5",True), E("S2","S5",True)],
    assign={"S1":{"emotion":"wonder","turns":1}, "S2":{"emotion":"courage","turns":2}, "S3":{"emotion":"longing","turns":1}, "S4":{"emotion":"serenity","turns":[2,1]}, "S5":{"emotion":"joy","turns":2}, "S6":{"emotion":"joy","turns":[1,3]}, "S7":{"emotion":"love","turns":[2,1]}, "S8":{"emotion":"wonder","turns":0}},
    decoys=[{"emotion":"sorrow","cut":"marquise"}, {"emotion":"sorrow","cut":"oval"}, {"emotion":"sorrow","cut":"pear"}],
)
add(
    id="CN-03-14", chapter="CH-03", title="The Weeping Sapphire", jewel_type="Weeping Sapphire Brooch",
    customer_id="CHAR-02", customer_name="Mira's memory echo", place="The Archive — the memory pool",
    tier="Hard", type="story", new_element="Midpoint: 4 decoys and 4 cracked grooves",
    memory_title="What Mira Broke, and Why", dust_reward=30, estimated_time_s=390, target_success=0.55,
    music_base="MUS-007", music_layer="MUS-008", story_beat_ids=["STB-017", "STB-041", "STB-055"],
    crown_gem_id="CG-04", mother_letter_id="ML-04",
    story_rule=[("sorrow","longing"), ("sorrow","courage"), ("longing","serenity"), ("courage","wonder"), ("serenity","courage"), ("courage","love"), ("love","wonder")],
    sockets=[S("S1","round","E",(2,3)), S("S2","oval","S",(4,2)), S("S3","pear","N",(4,4)), S("S4","heart",["W","E"],(6,2)), S("S5","marquise","E",(6,4)), S("S6","emerald",["W","E"],(8,2)), S("S7","round",["W","E"],(8,4)), S("S8","oval","W",(10,3))],
    edges=[E("C0","S1"), E("S1","S2"), E("S1","S3"), E("S2","S4"), E("S3","S5"), E("S4","S6"), E("S5","S6"), E("S5","S7"), E("S6","S7"), E("S7","S8"), E("S6","S8",True), E("S2","S3",True), E("S4","S5",True), E("S2","S5",True)],
    assign={"S1":{"emotion":"sorrow","turns":1}, "S2":{"emotion":"longing","turns":2}, "S3":{"emotion":"courage","turns":1}, "S4":{"emotion":"serenity","turns":[2,1]}, "S5":{"emotion":"wonder","turns":2}, "S6":{"emotion":"courage","turns":[1,3]}, "S7":{"emotion":"love","turns":[2,1]}, "S8":{"emotion":"wonder","turns":0}},
    decoys=[{"emotion":"joy","cut":"oval"}, {"emotion":"joy","cut":"oval"}, {"emotion":"joy","cut":"pear"}, {"emotion":"joy","cut":"marquise"}],
)
add(
    id="CN-03-15", chapter="CH-03", title="The Twin Star Cufflinks", jewel_type="Twin Star Cufflinks",
    customer_id="CHAR-03", customer_name="Tobin", place="The Archive — Tobin finally sits down",
    tier="Medium", type="relax", new_element="Relief after the midpoint; all mechanics together",
    memory_title="The Hard Years Too", dust_reward=21, estimated_time_s=300, target_success=0.72,
    music_base="MUS-007", music_layer="MUS-008", story_beat_ids=["STB-018", "STB-042"],
    story_rule=[("courage","joy"), ("courage","wonder"), ("joy","wonder"), ("wonder","longing"), ("wonder","love"), ("love","sorrow"), ("sorrow","courage")],
    sockets=[S("S1","round","E",(2,3)), S("S2","oval","S",(4,2)), S("S3","pear","N",(4,4)), S("S4","heart",["W","E"],(6,2)), S("S5","marquise","E",(6,4)), S("S6","emerald",["W","E"],(8,2)), S("S7","round",["W","E"],(8,4)), S("S8","oval","W",(10,3))],
    edges=[E("C0","S1"), E("S1","S2"), E("S1","S3"), E("S2","S4"), E("S3","S5"), E("S4","S6"), E("S5","S6"), E("S5","S7"), E("S6","S7"), E("S7","S8"), E("S6","S8",True), E("S2","S3",True), E("S4","S5",True), E("S2","S5",True)],
    assign={"S1":{"emotion":"courage","turns":1}, "S2":{"emotion":"joy","turns":2}, "S3":{"emotion":"wonder","turns":1}, "S4":{"emotion":"wonder","turns":[2,1]}, "S5":{"emotion":"longing","turns":2}, "S6":{"emotion":"love","turns":[1,3]}, "S7":{"emotion":"sorrow","turns":[2,1]}, "S8":{"emotion":"courage","turns":0}},
    decoys=[{"emotion":"serenity","cut":"oval"}, {"emotion":"serenity","cut":"oval"}, {"emotion":"serenity","cut":"pear"}, {"emotion":"serenity","cut":"marquise"}],
)
add(
    id="CN-03-16", chapter="CH-03", title="The Bridal Tiara", jewel_type="Odessa's Bridal Tiara",
    customer_id="CL-08", customer_name="Wren, Odessa's assistant", place="The Archive — a secret brought in cloth",
    tier="Hard", type="standard", new_element="9 sockets; 4 twin sockets",
    memory_title="The Day the Music Stopped", dust_reward=22, estimated_time_s=360, target_success=0.58,
    music_base="MUS-007", music_layer="MUS-008", story_beat_ids=["STB-019", "STB-043"],
    story_rule=[("love","longing"), ("love","sorrow"), ("longing","courage"), ("sorrow","serenity"), ("sorrow","wonder"), ("courage","wonder"), ("courage","love"), ("wonder","love")],
    sockets=[dict(s) for s in G9],
    edges=[dict(e) for e in E_G9_CRACK5],
    assign={"S1":{"emotion":"love","turns":1}, "S2":{"emotion":"longing","turns":2}, "S3":{"emotion":"sorrow","turns":1}, "S4":{"emotion":"courage","turns":[2,1]}, "S5":{"emotion":"serenity","turns":[1,3]}, "S6":{"emotion":"wonder","turns":[2,1]}, "S7":{"emotion":"wonder","turns":[1,2]}, "S8":{"emotion":"sorrow","turns":0}, "S9":{"emotion":"love","turns":2}},
    decoys=[{"emotion":"joy","cut":"round"}, {"emotion":"joy","cut":"pear"}, {"emotion":"joy","cut":"pear"}, {"emotion":"joy","cut":"heart"}],
)
add(
    id="CN-03-17", chapter="CH-03", title="The Star-Map Brooch", jewel_type="Star-Map Brooch",
    customer_id="CL-09", customer_name="Master Orin's memory echo", place="The Archive — the star-chart room",
    tier="Hard", type="standard", new_element="Five cracked grooves; where the seventh stone hides",
    memory_title="The Map of Seven Lights", dust_reward=23, estimated_time_s=390, target_success=0.55,
    music_base="MUS-007", music_layer="MUS-008", story_beat_ids=["STB-020", "STB-044"],
    story_rule=[("wonder","longing"), ("wonder","courage"), ("longing","serenity"), ("courage","joy"), ("courage","love"), ("serenity","wonder"), ("joy","love")],
    sockets=[dict(s) for s in G9],
    edges=[dict(e) for e in E_G9_CRACK5],
    assign={"S1":{"emotion":"wonder","turns":1}, "S2":{"emotion":"longing","turns":2}, "S3":{"emotion":"courage","turns":1}, "S4":{"emotion":"serenity","turns":[2,1]}, "S5":{"emotion":"joy","turns":[1,3]}, "S6":{"emotion":"love","turns":[2,1]}, "S7":{"emotion":"wonder","turns":[1,2]}, "S8":{"emotion":"love","turns":0}, "S9":{"emotion":"courage","turns":2}},
    decoys=[{"emotion":"sorrow","cut":"round"}, {"emotion":"sorrow","cut":"pear"}, {"emotion":"sorrow","cut":"pear"}, {"emotion":"sorrow","cut":"heart"}],
)
add(
    id="CN-03-18", chapter="CH-03", title="The Verdant Parure", jewel_type="Verdant Parure",
    customer_id="CHAR-02", customer_name="Mira's third letter", place="The Archive — the shelves settle",
    tier="Hard", type="story", new_element="Chapter capstone: 9 sockets and 5 cracked grooves",
    memory_title="The Archive Remembers", dust_reward=32, estimated_time_s=420, target_success=0.52,
    music_base="MUS-007", music_layer="MUS-008", story_beat_ids=["STB-021", "STB-045", "STB-056"],
    crown_gem_id="CG-05", mother_letter_id="ML-05",
    story_rule=[("serenity","sorrow"), ("serenity","joy"), ("sorrow","wonder"), ("joy","wonder"), ("joy","courage"), ("wonder","courage"), ("wonder","longing"), ("courage","serenity")],
    sockets=[dict(s) for s in G9],
    edges=[dict(e) for e in E_G9_CRACK5],
    assign={"S1":{"emotion":"serenity","turns":1}, "S2":{"emotion":"sorrow","turns":2}, "S3":{"emotion":"joy","turns":1}, "S4":{"emotion":"wonder","turns":[2,1]}, "S5":{"emotion":"wonder","turns":[1,3]}, "S6":{"emotion":"courage","turns":[2,1]}, "S7":{"emotion":"courage","turns":[1,2]}, "S8":{"emotion":"longing","turns":0}, "S9":{"emotion":"serenity","turns":2}},
    decoys=[{"emotion":"love","cut":"round"}, {"emotion":"love","cut":"pear"}, {"emotion":"love","cut":"pear"}, {"emotion":"love","cut":"heart"}],
)

# ---------------- Chapter 4 — The Crown of Forgotten Stars ----------------
add(
    id="CN-04-19", chapter="CH-04", title="The Gilded Court's Chain", jewel_type="Gilded Court Ceremonial Chain",
    customer_id="CL-08", customer_name="Wren, Odessa's assistant", place="The Celestial Forge — first descent",
    tier="Expert", type="standard", new_element="9 sockets; the Court's Golden Yesterday plan",
    memory_title="The Chain That Would Bind", dust_reward=24, estimated_time_s=360, target_success=0.55,
    music_base="MUS-009", music_layer="MUS-010", story_beat_ids=["STB-022", "STB-046"],
    story_rule=[("courage","serenity"), ("courage","longing"), ("serenity","joy"), ("longing","wonder"), ("longing","sorrow"), ("joy","wonder"), ("wonder","sorrow"), ("wonder","longing")],
    sockets=[dict(s) for s in G9],
    edges=[dict(e) for e in E_G9_CRACK5],
    assign={"S1":{"emotion":"courage","turns":1}, "S2":{"emotion":"serenity","turns":2}, "S3":{"emotion":"longing","turns":1}, "S4":{"emotion":"joy","turns":[2,1]}, "S5":{"emotion":"wonder","turns":[1,3]}, "S6":{"emotion":"sorrow","turns":[2,1]}, "S7":{"emotion":"wonder","turns":[1,2]}, "S8":{"emotion":"sorrow","turns":0}, "S9":{"emotion":"longing","turns":2}},
    decoys=[{"emotion":"love","cut":"round"}, {"emotion":"love","cut":"round"}, {"emotion":"love","cut":"pear"}, {"emotion":"love","cut":"pear"}, {"emotion":"love","cut":"heart"}],
)
add(
    id="CN-04-20", chapter="CH-04", title="The Sunfire Brooch", jewel_type="Sunfire Brooch",
    customer_id="CHAR-05", customer_name="Pip, remembering", place="The Celestial Forge — a small warm light",
    tier="Expert", type="story", new_element="Chapter capstone: every idea; Crown Gem of Joy",
    memory_title="Joy Is What Makes Remembering Bearable", dust_reward=34, estimated_time_s=420, target_success=0.50,
    music_base="MUS-009", music_layer="MUS-010", story_beat_ids=["STB-023", "STB-047", "STB-057"],
    crown_gem_id="CG-06", mother_letter_id="ML-06",
    story_rule=[("joy","wonder"), ("joy","courage"), ("wonder","serenity"), ("courage","love"), ("courage","longing"), ("serenity","joy"), ("love","wonder"), ("joy","love")],
    sockets=[dict(s) for s in G9],
    edges=[dict(e) for e in E_G9_CRACK5],
    assign={"S1":{"emotion":"joy","turns":1}, "S2":{"emotion":"wonder","turns":2}, "S3":{"emotion":"courage","turns":1}, "S4":{"emotion":"serenity","turns":[2,1]}, "S5":{"emotion":"love","turns":[1,3]}, "S6":{"emotion":"longing","turns":[2,1]}, "S7":{"emotion":"joy","turns":[1,2]}, "S8":{"emotion":"wonder","turns":0}, "S9":{"emotion":"love","turns":2}},
    decoys=[{"emotion":"sorrow","cut":"round"}, {"emotion":"sorrow","cut":"round"}, {"emotion":"sorrow","cut":"pear"}, {"emotion":"sorrow","cut":"pear"}, {"emotion":"sorrow","cut":"heart"}],
)
add(
    id="CN-04-21", chapter="CH-04", title="The Court Assayer's Lorgnette", jewel_type="Odessa's Lorgnette",
    customer_id="CHAR-04", customer_name="Madame Odessa Vane", place="The Celestial Forge — a table for two",
    tier="Expert", type="standard", new_element="10 sockets; 5 twin sockets",
    memory_title="What Odessa Lost", dust_reward=25, estimated_time_s=420, target_success=0.52,
    music_base="MUS-009", music_layer="MUS-010", story_beat_ids=["STB-024", "STB-048"],
    story_rule=[("sorrow","longing"), ("sorrow","courage"), ("longing","love"), ("courage","joy"), ("courage","serenity"), ("joy","longing"), ("joy","love"), ("longing","serenity"), ("serenity","love")],
    sockets=[dict(s) for s in G10],
    edges=[dict(e) for e in E_G10_CRACK6],
    assign={"S1":{"emotion":"sorrow","turns":1}, "S2":{"emotion":"longing","turns":2}, "S3":{"emotion":"courage","turns":1}, "S4":{"emotion":"love","turns":[2,1]}, "S5":{"emotion":"joy","turns":[1,3]}, "S6":{"emotion":"serenity","turns":[2,1]}, "S7":{"emotion":"longing","turns":[1,2]}, "S8":{"emotion":"love","turns":[2,1]}, "S9":{"emotion":"serenity","turns":0}, "S10":{"emotion":"love","turns":2}},
    decoys=[{"emotion":"wonder","cut":"round"}, {"emotion":"wonder","cut":"round"}, {"emotion":"wonder","cut":"pear"}, {"emotion":"wonder","cut":"pear"}, {"emotion":"wonder","cut":"pear"}],
)
add(
    id="CN-04-22", chapter="CH-04", title="The Minstrel's Star Pendant", jewel_type="Minstrel's Star Pendant",
    customer_id="CL-04", customer_name="Cass the violinist", place="The Celestial Forge — a song from above",
    tier="Expert", type="relax", new_element="Relief before the Crown; the market remembers",
    memory_title="A Song for the Whole Street", dust_reward=26, estimated_time_s=420, target_success=0.62,
    music_base="MUS-009", music_layer="MUS-010", story_beat_ids=["STB-025", "STB-049"],
    story_rule=[("wonder","joy"), ("wonder","love"), ("joy","love"), ("love","longing"), ("love","serenity"), ("longing","courage"), ("longing","wonder"), ("courage","joy")],
    sockets=[dict(s) for s in G10],
    edges=[dict(e) for e in E_G10_CRACK6],
    assign={"S1":{"emotion":"wonder","turns":1}, "S2":{"emotion":"joy","turns":2}, "S3":{"emotion":"love","turns":1}, "S4":{"emotion":"love","turns":[2,1]}, "S5":{"emotion":"longing","turns":[1,3]}, "S6":{"emotion":"serenity","turns":[2,1]}, "S7":{"emotion":"courage","turns":[1,2]}, "S8":{"emotion":"wonder","turns":[2,1]}, "S9":{"emotion":"joy","turns":0}, "S10":{"emotion":"wonder","turns":2}},
    decoys=[{"emotion":"sorrow","cut":"round"}, {"emotion":"sorrow","cut":"round"}, {"emotion":"sorrow","cut":"pear"}, {"emotion":"sorrow","cut":"pear"}, {"emotion":"sorrow","cut":"pear"}],
)

# C-23 Crown Frame: 9 sockets, six fixed Crown Gems, three twin support settings, 4 shape-unusable decoys.
C23_SOCKETS = [
    S("S1","oval","E",(2,3),{"emotion":"wonder","notch":"E"}),
    S("S2","round","S",(4,2),{"emotion":"longing","notch":"S"}),
    S("S3","pear","N",(4,4),{"emotion":"courage","notch":"N"}),
    S("S4","heart",["W","E"],(6,1)),
    S("S5","emerald","N",(6,3),{"emotion":"sorrow","notch":"N"}),
    S("S6","marquise","N",(6,5),{"emotion":"serenity","notch":"N"}),
    S("S7","round",["W","E"],(8,2)),
    S("S8","heart","E",(8,4),{"emotion":"joy","notch":"E"}),
    S("S9","marquise",["W","E"],(10,3)),
]
C23_EDGES = [
    E("C0","S1"), E("S1","S2"), E("S1","S3"), E("S2","S4"), E("S2","S5",True), E("S3","S5"), E("S3","S6"),
    E("S4","S7"), E("S5","S7"), E("S5","S8"), E("S6","S8"), E("S7","S9"), E("S8","S9",True),
    E("S7","S8",True), E("S4","S5",True), E("S5","S6",True),
]
add(
    id="CN-04-23", chapter="CH-04", title="The Crown Frame", jewel_type="The Celestial Crown Frame",
    customer_id="CHAR-01", customer_name="Lumi", place="The Celestial Forge — the seven-point dais",
    tier="Expert", type="story", new_element="Six Crown Gems fixed; only the twin support settings remain",
    memory_title="The Setting That Waits", dust_reward=27, estimated_time_s=420, target_success=0.55,
    music_base="MUS-009", music_layer="MUS-010", story_beat_ids=["STB-026", "STB-050"],
    story_rule=[("wonder","longing"), ("wonder","courage"), ("longing","love"), ("courage","sorrow"), ("courage","serenity"), ("love","wonder"), ("sorrow","joy"), ("wonder","serenity")],
    sockets=[dict(s) for s in C23_SOCKETS],
    edges=[dict(e) for e in C23_EDGES],
    assign={"S4":{"emotion":"love","turns":[2,1]}, "S7":{"emotion":"wonder","turns":[1,3]}, "S9":{"emotion":"serenity","turns":[2,1]}},
    decoys=[{"emotion":"joy","cut":"heart"}, {"emotion":"joy","cut":"round"}, {"emotion":"joy","cut":"marquise"}, {"emotion":"joy","cut":"heart"}],
)
add(
    id="CN-04-24", chapter="CH-04", title="The Starheart Ruby", jewel_type="The Starheart Parure",
    customer_id="CHAR-02", customer_name="Mira's last letter", place="The Celestial Forge — the seventh setting",
    tier="Expert", type="finale", new_element="Love is the lens: every legal thread is a Love pair",
    memory_title="Love Cannot Be Commanded", dust_reward=40, estimated_time_s=480, target_success=0.50,
    music_base="MUS-009", music_layer="MUS-010", story_beat_ids=["STB-027", "STB-051", "STB-058"],
    crown_gem_id="CG-07", mother_letter_id="ML-07",
    story_rule=[("love","wonder"), ("love","longing"), ("love","courage"), ("love","sorrow"), ("love","serenity"), ("love","joy")],
    sockets=[dict(s) for s in G10],
    edges=[dict(e) for e in E_G10_CRACK6],
    assign={"S1":{"emotion":"love","turns":1}, "S2":{"emotion":"wonder","turns":2}, "S3":{"emotion":"joy","turns":1}, "S4":{"emotion":"love","turns":[2,1]}, "S5":{"emotion":"love","turns":[1,3]}, "S6":{"emotion":"love","turns":[2,1]}, "S7":{"emotion":"courage","turns":[1,2]}, "S8":{"emotion":"serenity","turns":[2,1]}, "S9":{"emotion":"love","turns":0}, "S10":{"emotion":"sorrow","turns":2}},
    decoys=[{"emotion":"wonder","cut":"heart"}, {"emotion":"longing","cut":"heart"}, {"emotion":"joy","cut":"emerald"}, {"emotion":"courage","cut":"emerald"}, {"emotion":"serenity","cut":"marquise"}],
)

if __name__ == "__main__":
    if len(SPECS) != 24:
        raise SystemExit(f"expected 24 commissions, found {len(SPECS)}")
    commissions = []
    for i, spec in enumerate(SPECS, 1):
        c = make_commission(spec, i)
        c["chapter"] = spec["chapter"]
        commissions.append(c)
    # chapter consistency
    for c in commissions:
        ch = next(x for x in CHAPTERS if x["id"] == c["chapter"])
        if c["music_base"] != ch["music_base"] or c["music_layer"] != ch["music_layer"]:
            raise SystemExit(f"{c['id']}: music does not match chapter")
    data = {
        "schema": "starsetting-schema/1",
        "version": 1,
        "date": "2026-12-30",
        "title": "Jewelry Master — The Crown of Forgotten Stars",
        "board": {"cols": COLS, "rows": ROWS},
        "emotions": EMOTIONS,
        "cuts": CUTS,
        "prongs": CLOCK,
        "crown_gems": [{"id": k, "name": v[0], "emotion": v[1]} for k, v in CROWN_GEMS.items()],
        "chapters": CHAPTERS,
        "commissions": commissions,
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    total_dust = sum(c["dust_reward"] for c in commissions)
    print(f"Wrote {OUT.relative_to(ROOT)}: {len(commissions)} commissions, total Stardust {total_dust}")
    for c in commissions:
        s = c["stats"]
        print(f"{c['id']} {c['tier']:8s} {c['type']:8s} sockets={s['sockets']:2d} twins={s['twins']} decoys={s['decoys']} cracked={s['cracked']} steps={s['steps']:2d} dust={c['dust_reward']:2d} {c['title']}")

#!/usr/bin/env python3
"""Independent validator and canonical-solution replay for starsetting-schema/1.

Run: python tools/verify_commissions.py
"""
from __future__ import annotations

import json
import sys
from collections import deque
from copy import deepcopy
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / ".docs" / "gameplan" / "data" / "commissions.json"
EMOTIONS = {"wonder", "longing", "courage", "sorrow", "serenity", "joy", "love"}
CUTS = {"round", "oval", "pear", "marquise", "emerald", "heart"}
CLOCK = ["N", "E", "S", "W"]
TIERS = {"Tutorial", "Easy", "Medium", "Hard", "Expert"}
TYPES = {"tutorial", "standard", "relax", "story", "finale"}
PRONGS = set(CLOCK)
EXPECTED_CROWN = {
    6: ("CG-01", "wonder"), 8: ("CG-02", "longing"), 12: ("CG-03", "courage"),
    14: ("CG-04", "sorrow"), 18: ("CG-05", "serenity"), 20: ("CG-06", "joy"), 24: ("CG-07", "love"),
}
EXPECTED_COUNTS = {"CH-01": 6, "CH-02": 6, "CH-03": 6, "CH-04": 6}
DUST_TOTAL = 541


class CommissionError(ValueError):
    pass


def require(cond: bool, msg: str) -> None:
    if not cond:
        raise CommissionError(msg)


def ekey(a: str, b: str) -> tuple[str, str]:
    return tuple(sorted((a, b)))


def pair_key(a: str, b: str) -> tuple[str, str]:
    return tuple(sorted((a, b)))


class Board:
    """Deterministic implementation of the Star-Setting rules for replay and negative tests."""

    def __init__(self, commission: dict):
        self.c = commission
        self.cid = commission["id"]
        self.sockets = {s["id"]: s for s in commission["sockets"]}
        self.clasp = commission["board"]["clasp"]["id"]
        self.nodes = set(self.sockets) | {self.clasp}
        self.edges = {ekey(e["a"], e["b"]): e for e in commission["edges"]}
        self.rule = {pair_key(a, b) for a, b in commission["story_rule"]}
        self.gems = {}
        for g in commission["gems"]:
            self.gems[g["id"]] = {
                "id": g["id"], "emotion": g["emotion"], "cut": g["cut"], "notch": g["notch"],
                "half": g["half"], "decoy": g["decoy"], "location": None, "socket": None,
            }
        self.seats = {}
        for sid, s in self.sockets.items():
            if s["fixed_gem"]:
                self.seats[sid] = {"fixed": True, "gem": {"emotion": s["fixed_gem"]["emotion"], "notch": s["fixed_gem"]["notch"]}}
            elif len(s["prongs"]) == 2:
                self.seats[sid] = {"fixed": False, "twin": True, "A": None, "B": None, "fused": False}
            else:
                self.seats[sid] = {"fixed": False, "twin": False, "gem": None}
        self.threads: set[tuple[str, str]] = set()
        self.history: list[str] = []

    # --- helpers ---------------------------------------------------------
    def locate(self, gid: str):
        g = self.gems[gid]
        return g["socket"], g["half"]

    def socket_gem_ids(self, sid: str) -> list[str]:
        st = self.seats[sid]
        if st["fixed"]:
            return []
        if st["twin"]:
            return [x for x in (st["A"], st["B"]) if x]
        return [st["gem"]] if st["gem"] else []

    def gem_locked(self, gid: str) -> bool:
        g = self.gems[gid]
        sid = g["socket"]
        if sid is None:
            return False
        s = self.sockets[sid]
        idx = 0
        if len(s["prongs"]) == 2:
            idx = 0 if g["half"] == "A" else 1 if g["half"] == "B" else -1
            if idx < 0:
                return False
        return g["notch"] == s["prongs"][idx]

    def socket_ready(self, sid: str) -> bool:
        if sid == self.clasp:
            return True
        require(sid in self.seats, f"{self.cid}: unknown socket {sid}")
        st = self.seats[sid]
        if st["fixed"]:
            return True
        if st["twin"]:
            a, b = st["A"], st["B"]
            if not a or not b or not st["fused"]:
                return False
            ga, gb = self.gems[a], self.gems[b]
            if ga["half"] != "A" or gb["half"] != "B":
                return False
            if ga["emotion"] != gb["emotion"]:
                return False
            return self.gem_locked(a) and self.gem_locked(b)
        return bool(st["gem"]) and self.gem_locked(st["gem"])

    def socket_emotion(self, sid: str):
        if sid == self.clasp:
            return None
        require(self.socket_ready(sid), f"{self.cid}/{sid}: socket not ready")
        st = self.seats[sid]
        if st["fixed"]:
            return st["gem"]["emotion"]
        if st["twin"]:
            return self.gems[st["A"]]["emotion"]
        return self.gems[st["gem"]]["emotion"]

    def clear_threads_for(self, sid: str) -> None:
        for edge in list(self.threads):
            if sid in edge:
                self.threads.remove(edge)

    # --- player commands (canonical solution ops) ------------------------
    def seat(self, gid: str, sid: str) -> None:
        require(gid in self.gems, f"{self.cid}: unknown gem {gid}")
        require(sid in self.sockets, f"{self.cid}: unknown socket {sid}")
        g, s, st = self.gems[gid], self.sockets[sid], self.seats[sid]
        require(g["location"] is None, f"{self.cid}: gem {gid} already seated")
        require(sid not in {e[0] for e in self.threads if e[1] == sid} or True, "unreachable")
        require(not st["fixed"], f"{self.cid}: socket {sid} is fixed")
        require(g["cut"] == s["cut"], f"{self.cid}: cut mismatch {g['cut']} -> {sid} ({s['cut']})")
        if st["twin"]:
            require(g["half"] in ("A", "B"), f"{self.cid}: twin socket needs half gem")
            require(st[g["half"]] is None, f"{self.cid}: half seat {sid}/{g['half']} occupied")
            st[g["half"]] = gid
            st["fused"] = False
        else:
            require(g["half"] is None, f"{self.cid}: half gem cannot enter a single socket")
            require(st["gem"] is None, f"{self.cid}: socket {sid} occupied")
            st["gem"] = gid
        g["socket"] = sid
        g["location"] = sid
        self.history.append(f"seat {gid}->{sid}")

    def turn(self, gid: str) -> None:
        g = self.gems[gid]
        require(g["location"] is not None, f"{self.cid}: cannot turn a tray gem {gid}")
        g["notch"] = CLOCK[(CLOCK.index(g["notch"]) + 1) % 4]
        sid = g["socket"]
        if self.seats[sid]["twin"] and self.seats[sid]["fused"]:
            self.seats[sid]["fused"] = False
        self.history.append(f"turn {gid}->{g['notch']}")

    def fuse(self, sid: str) -> None:
        require(sid in self.seats and self.seats[sid]["twin"], f"{self.cid}: socket {sid} is not twin")
        st = self.seats[sid]
        a, b = st["A"], st["B"]
        require(a and b, f"{self.cid}: twin {sid} is not full")
        require(self.gem_locked(a) and self.gem_locked(b), f"{self.cid}: twin {sid} halves are not locked")
        require(self.gems[a]["emotion"] == self.gems[b]["emotion"], f"{self.cid}: twin {sid} emotions differ")
        st["fused"] = True
        self.history.append(f"fuse {sid}")

    def edge_allowed(self, a: str, b: str) -> bool:
        if a not in self.nodes or b not in self.nodes or a == b:
            return False
        e = self.edges.get(ekey(a, b))
        if e is None or e.get("cracked"):
            return False
        if not self.socket_ready(a) or not self.socket_ready(b):
            return False
        if a == self.clasp or b == self.clasp:
            return True
        return pair_key(self.socket_emotion(a), self.socket_emotion(b)) in self.rule

    def thread(self, a: str, b: str) -> None:
        require(self.edge_allowed(a, b), f"{self.cid}: illegal thread {a}-{b}")
        k = ekey(a, b)
        require(k not in self.threads, f"{self.cid}: thread {a}-{b} already exists")
        self.threads.add(k)
        self.history.append(f"thread {a}-{b}")

    # --- recovery helpers used by tests ---------------------------------
    def lift(self, gid: str) -> None:
        g = self.gems[gid]
        require(g["location"] is not None, f"{self.cid}: gem {gid} is in the tray")
        sid = g["socket"]
        st = self.seats[sid]
        self.clear_threads_for(sid)
        if st["twin"]:
            st[g["half"]] = None
            st["fused"] = False
            if st["A"] and st["B"]:
                # the remaining half stays, still locked to its own prong
                pass
        else:
            st["gem"] = None
        g["socket"] = None
        g["location"] = None
        self.history.append(f"lift {gid}")

    def reset(self) -> None:
        self.__init__(deepcopy(self.c))

    def win(self) -> bool:
        if not all(self.socket_ready(sid) for sid in self.sockets):
            return False
        seen = {self.clasp}
        q = deque([self.clasp])
        while q:
            cur = q.popleft()
            for a, b in self.threads:
                nxt = None
                if a == cur:
                    nxt = b
                elif b == cur:
                    nxt = a
                if nxt is not None and nxt not in seen:
                    seen.add(nxt)
                    q.append(nxt)
        return set(self.sockets) <= seen

    def apply(self, op: dict) -> None:
        kind = op.get("op")
        if kind == "seat":
            self.seat(op["gem"], op["socket"])
        elif kind == "turn":
            self.turn(op["gem"])
        elif kind == "fuse":
            self.fuse(op["socket"])
        elif kind == "thread":
            self.thread(op["a"], op["b"])
        else:
            raise CommissionError(f"{self.cid}: unknown op {kind}")


def validate_commission(c: dict, index: int, story_ids: set[str], atlas_ids: set[str]) -> dict:
    cid = c.get("id", f"<index {index}>")
    require(cid == f"CN-{((index - 1) // 6) + 1:02d}-{index:02d}", f"{cid}: id/index mismatch")
    require(c.get("index") == index, f"{cid}: index mismatch")
    require(c.get("chapter") == f"CH-{((index - 1) // 6) + 1:02d}", f"{cid}: chapter mismatch")
    require(c.get("tier") in TIERS, f"{cid}: bad tier")
    require(c.get("type") in TYPES, f"{cid}: bad type")
    require(isinstance(c.get("title"), str) and c["title"], f"{cid}: missing title")
    require(isinstance(c.get("jewel_type"), str) and c["jewel_type"], f"{cid}: missing jewel type")
    require(isinstance(c.get("customer_name"), str) and c["customer_name"], f"{cid}: missing customer")
    require(isinstance(c.get("estimated_time_s"), int) and 60 <= c["estimated_time_s"] <= 600, f"{cid}: bad time")
    require(isinstance(c.get("target_success"), (int, float)) and 0.45 <= c["target_success"] <= 0.98, f"{cid}: bad target success")
    require(isinstance(c.get("dust_reward"), int) and c["dust_reward"] > 0, f"{cid}: bad dust")
    require(c.get("music_base") == f"MUS-{((index - 1) // 6) * 2 + 3:03d}", f"{cid}: music base mismatch")
    require(c.get("music_layer") == f"MUS-{((index - 1) // 6) * 2 + 4:03d}", f"{cid}: music layer mismatch")

    # Story / atlas / crown mappings
    beat_ids = c.get("story_beat_ids")
    require(isinstance(beat_ids, list) and len(beat_ids) in (2, 3), f"{cid}: story_beat_ids length")
    require(all(isinstance(b, str) and b.startswith("STB-") for b in beat_ids), f"{cid}: bad story beat id")
    require(beat_ids[0] == f"STB-{index + 3:03d}", f"{cid}: intro beat expected STB-{index + 3:03d}, got {beat_ids[0]}")
    require(beat_ids[1] == f"STB-{index + 27:03d}", f"{cid}: reveal beat expected STB-{index + 27:03d}, got {beat_ids[1]}")
    require(c.get("atlas_page_id") == f"ATL-{index:02d}" and c["atlas_page_id"] not in atlas_ids, f"{cid}: atlas id")
    atlas_ids.add(c["atlas_page_id"])
    require(isinstance(c.get("memory_title"), str) and c["memory_title"], f"{cid}: memory title")
    for b in beat_ids:
        require(b not in story_ids, f"{cid}: duplicate story beat {b}")
        story_ids.add(b)
    expected_crown = EXPECTED_CROWN.get(index)
    if expected_crown:
        require(c.get("crown_gem_id") == expected_crown[0], f"{cid}: crown gem id mismatch")
        require(c["crown_gem_id"] in {"CG-01", "CG-02", "CG-03", "CG-04", "CG-05", "CG-06", "CG-07"}, f"{cid}: bad crown gem")
        require(c.get("mother_letter_id") == f"ML-{int(expected_crown[0][-2:]):02d}", f"{cid}: mother letter mismatch")
        require(len(beat_ids) == 3, f"{cid}: crown commission must carry the letter beat")
        require(beat_ids[2] == f"STB-{int(expected_crown[0][-2:]) + 51:03d}", f"{cid}: letter beat mismatch")
    else:
        require(c.get("crown_gem_id") is None and c.get("mother_letter_id") is None, f"{cid}: unexpected crown/letter")
        require(len(beat_ids) == 2, f"{cid}: non-crown commission should have 2 beats")

    board = c.get("board", {})
    require(board.get("cols") == 12 and board.get("rows") == 7, f"{cid}: board size")
    require(board.get("clasp", {}).get("id") == "C0", f"{cid}: clasp")
    require(board["clasp"].get("pos") == [0, 3], f"{cid}: clasp pos")

    sockets = c.get("sockets", [])
    require(3 <= len(sockets) <= 10, f"{cid}: socket count")
    sids = set()
    occupied_pos = {tuple(board["clasp"]["pos"])}
    for s in sockets:
        sid = s.get("id")
        require(isinstance(sid, str) and sid.startswith("S") and sid not in sids, f"{cid}: duplicate/bad socket id {sid}")
        sids.add(sid)
        require(s.get("cut") in CUTS, f"{cid}/{sid}: cut")
        prongs = s.get("prongs")
        require(isinstance(prongs, list) and len(prongs) in (1, 2) and all(p in PRONGS for p in prongs), f"{cid}/{sid}: prongs")
        require(len(set(prongs)) == len(prongs), f"{cid}/{sid}: duplicate prongs")
        pos = s.get("pos")
        require(isinstance(pos, list) and len(pos) == 2 and 0 <= pos[0] < 12 and 0 <= pos[1] < 7, f"{cid}/{sid}: pos bounds")
        require(tuple(pos) not in occupied_pos, f"{cid}/{sid}: overlapping pos")
        occupied_pos.add(tuple(pos))
        if s.get("fixed_gem"):
            require(len(prongs) == 1, f"{cid}/{sid}: fixed gem in twin socket")
            fg = s["fixed_gem"]
            require(fg.get("emotion") in EMOTIONS, f"{cid}/{sid}: fixed emotion")
            require(fg.get("notch") == prongs[0], f"{cid}/{sid}: fixed notch must equal prong")
        else:
            require("fixed_gem" in s and s["fixed_gem"] is None, f"{cid}/{sid}: fixed_gem key")

    edges = c.get("edges", [])
    require(edges, f"{cid}: no edges")
    edge_map = {}
    for e in edges:
        a, b = e.get("a"), e.get("b")
        require(a in sids | {"C0"} and b in sids | {"C0"} and a != b, f"{cid}: bad edge {a}-{b}")
        k = ekey(a, b)
        require(k not in edge_map, f"{cid}: duplicate edge {k}")
        require(isinstance(e.get("cracked"), bool), f"{cid}: cracked must be bool")
        edge_map[k] = e

    rule = c.get("story_rule", [])
    require(isinstance(rule, list) and len(rule) >= 2, f"{cid}: need at least 2 rule pairs")
    rule_keys = set()
    for r in rule:
        require(isinstance(r, list) and len(r) == 2 and all(x in EMOTIONS for x in r), f"{cid}: bad rule pair {r}")
        require(r[0] != r[1], f"{cid}: rule self-pair {r}")
        k = pair_key(*r)
        require(k not in rule_keys, f"{cid}: duplicate rule pair {r}")
        rule_keys.add(k)
    rule_emotions = {x for r in rule for x in r}

    gems = c.get("gems", [])
    gids = set()
    for g in gems:
        gid = g.get("id")
        require(isinstance(gid, str) and gid.startswith("G") and gid not in gids, f"{cid}: duplicate/bad gem id {gid}")
        gids.add(gid)
        require(g.get("emotion") in EMOTIONS, f"{cid}/{gid}: emotion")
        require(g.get("cut") in CUTS, f"{cid}/{gid}: cut")
        require(g.get("notch") in PRONGS, f"{cid}/{gid}: notch")
        require(g.get("half") in (None, "A", "B"), f"{cid}/{gid}: half")
        require(isinstance(g.get("decoy"), bool), f"{cid}/{gid}: decoy flag")
        if g["half"]:
            require(len(g["half"]) == 1 and g["half"] in ("A", "B"), f"{cid}/{gid}: half value")

    real_gems = [g for g in gems if not g["decoy"]]
    decoys = [g for g in gems if g["decoy"]]
    seats = sum(2 if len(s["prongs"]) == 2 else 1 for s in sockets)
    fixed = sum(1 for s in sockets if s.get("fixed_gem"))
    require(len(real_gems) + fixed == seats, f"{cid}: seats {seats} != fixed {fixed} + real gems {len(real_gems)}")
    require(len({(g["emotion"], g["cut"]) for g in decoys}) >= 1 or not decoys, f"{cid}: decoy list")

    # Static decoy usability check (independent of builder)
    clasp_neighbors = {e["b"] if e["a"] == "C0" else e["a"] for e in edges if "C0" in (e["a"], e["b"])}
    for d in decoys:
        accepted = []
        for s in sockets:
            if s.get("fixed_gem") or s["cut"] != d["cut"]:
                continue
            if len(s["prongs"]) == 2:
                continue
            accepted.append(s["id"])
        if accepted:
            require(d["emotion"] not in rule_emotions, f"{cid}/{d['id']}: usable decoy emotion {d['emotion']} appears in rule")
            require(not (set(accepted) & clasp_neighbors), f"{cid}/{d['id']}: decoy can sit beside clasp")

    # Replay the canonical solution
    b = Board(c)
    solution = c.get("solution")
    require(isinstance(solution, list) and solution, f"{cid}: missing solution")
    used_gems = set()
    for op in solution:
        if op.get("op") == "seat":
            used_gems.add(op.get("gem"))
        b.apply(op)
    require(b.win(), f"{cid}: canonical solution does not reach a win")
    require(len(used_gems) == len(real_gems), f"{cid}: solution uses {len(used_gems)} gems, expected {len(real_gems)}")
    require(used_gems <= {g["id"] for g in real_gems}, f"{cid}: solution uses a decoy or unknown gem")
    require(not (set(g["id"] for g in decoys) & used_gems), f"{cid}: decoy used in solution")
    for s in sockets:
        require(b.socket_ready(s["id"]), f"{cid}/{s['id']}: not ready after solution")
    require(set(b.threads) <= set(edge_map), f"{cid}: thread not in edge list")

    # Stats consistency
    st = c.get("stats", {})
    expected_stats = {
        "sockets": len(sockets),
        "seats": seats,
        "fixed_gems": fixed,
        "twins": sum(1 for s in sockets if len(s["prongs"]) == 2),
        "decoys": len(decoys),
        "cracked": sum(1 for e in edges if e["cracked"]),
        "tray_real": len(real_gems),
        "tray_total": len(gems),
        "rule_pairs": len(rule),
        "turns": sum(1 for op in solution if op["op"] == "turn"),
        "threads": sum(1 for op in solution if op["op"] == "thread"),
        "steps": len(solution),
    }
    require(st == expected_stats, f"{cid}: stats mismatch {st} vs {expected_stats}")

    # Negative checks: the rules must refuse wrong inputs (run on a fresh board)
    nb = Board(c)
    # an empty (non-fixed, unfilled) socket cannot be threaded
    empty_socket = next(s for s in sockets if not s.get("fixed_gem"))
    try:
        nb.thread("C0", empty_socket["id"])
        raise CommissionError(f"{cid}: empty socket was threadable")
    except CommissionError as exc:
        if str(exc).startswith(f"{cid}: empty socket was threadable"):
            raise
    # wrong cut is refused
    for g in real_gems:
        wrong = [s for s in sockets if s["cut"] != g["cut"] and not s.get("fixed_gem")]
        if wrong:
            try:
                nb.seat(g["id"], wrong[0]["id"])
                raise CommissionError(f"{cid}: wrong cut accepted")
            except CommissionError as exc:
                if "wrong cut accepted" in str(exc):
                    raise
            break

    return {
        "id": cid,
        "tier": c["tier"],
        "type": c["type"],
        "sockets": expected_stats["sockets"],
        "twins": expected_stats["twins"],
        "decoys": expected_stats["decoys"],
        "cracked": expected_stats["cracked"],
        "steps": expected_stats["steps"],
        "dust": c["dust_reward"],
        "crown": c.get("crown_gem_id"),
        "atlas": c.get("atlas_page_id"),
    }


def verify(verbose: bool = True) -> dict:
    data = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    require(data.get("schema") == "starsetting-schema/1", "schema must be starsetting-schema/1")
    require(data.get("version") == 1, "version must be 1")
    require([e["id"] for e in data.get("emotions", [])] == ["wonder", "longing", "courage", "sorrow", "serenity", "joy", "love"], "emotion set")
    require(data.get("cuts") == ["round", "oval", "pear", "marquise", "emerald", "heart"], "cuts")
    require(data.get("crown_gems") and len(data["crown_gems"]) == 7, "crown gems")
    commissions = data.get("commissions", [])
    require(len(commissions) == 24, f"expected 24 commissions, got {len(commissions)}")
    chapters = data.get("chapters", [])
    require([ch["id"] for ch in chapters] == ["CH-01", "CH-02", "CH-03", "CH-04"], "chapters")
    require(EXPECTED_COUNTS == {ch["id"]: sum(1 for c in commissions if c["chapter"] == ch["id"]) for ch in chapters}, "chapter counts")

    story_ids: set[str] = set()
    atlas_ids: set[str] = set()
    summaries = []
    for i, c in enumerate(commissions, 1):
        summaries.append(validate_commission(c, i, story_ids, atlas_ids))
    # 24 intro + 24 reveal + 7 letter beats = 55 commission-linked story beats.
    require(len(story_ids) == 55, f"expected 55 commission-linked story beats, got {len(story_ids)}")
    require(len(atlas_ids) == 24, "24 atlas pages")
    require(sum(c["dust_reward"] for c in commissions) == DUST_TOTAL, "dust total")
    crowns = [c["crown_gem_id"] for c in commissions if c.get("crown_gem_id")]
    require(crowns == ["CG-01", "CG-02", "CG-03", "CG-04", "CG-05", "CG-06", "CG-07"], "crown gem order")
    letters = [c["mother_letter_id"] for c in commissions if c.get("mother_letter_id")]
    require(letters == [f"ML-{i:02d}" for i in range(1, 8)], "mother letters")

    tiers = {}
    for s in summaries:
        tiers[s["tier"]] = tiers.get(s["tier"], 0) + 1
    types = {}
    for s in summaries:
        types[s["type"]] = types.get(s["type"], 0) + 1
    result = {
        "commissions": 24,
        "atlas_pages": 24,
        "story_beats_linked": 55,
        "crown_gems": 7,
        "letters": 7,
        "tiers": tiers,
        "types": types,
        "total_dust": DUST_TOTAL,
        "total_twins": sum(s["twins"] for s in summaries),
        "total_decoys": sum(s["decoys"] for s in summaries),
        "total_cracked": sum(s["cracked"] for s in summaries),
        "total_steps": sum(s["steps"] for s in summaries),
        "summaries": summaries,
    }
    if verbose:
        print(f"PASS: 24 commissions replayed to win; 24 Atlas pages; 7 Crown Gems; 7 letters; 55 linked story beats; Stardust {DUST_TOTAL}")
        print(f"Tiers: {tiers}; Types: {types}")
        print(f"Totals: twins={result['total_twins']} decoys={result['total_decoys']} cracked={result['total_cracked']} canonical steps={result['total_steps']}")
    return result


if __name__ == "__main__":
    try:
        verify(True)
    except CommissionError as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        sys.exit(1)

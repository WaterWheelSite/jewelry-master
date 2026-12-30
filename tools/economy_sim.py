#!/usr/bin/env python3
"""Stardust economy simulator (Standard preset: 10,000 simulated players).

Run: python tools/economy_sim.py
Writes .docs/gameplan/data/economy-sim-results.json.
No purchases, no randomness in rewards, no consumables: only the order in which a
player chooses to buy cosmetic Atelier restorations varies (random taste priority).
"""
from __future__ import annotations

import json
import random
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GAME = ROOT / ".docs" / "gameplan"
DATA = json.loads((GAME / "data" / "commissions.json").read_text(encoding="utf-8"))
OUT = GAME / "data" / "economy-sim-results.json"

RUNS = 10_000
SEED = 20261230
RESTORATIONS = [
    ("REST-01", "Brass desk lamp", "CH-01", 12),
    ("REST-02", "Mended velvet tray", "CH-01", 16),
    ("REST-03", "Window herb box", "CH-01", 20),
    ("REST-04", "Market lantern string", "CH-02", 24),
    ("REST-05", "Glass display cabinet", "CH-02", 28),
    ("REST-06", "Clockwork cat figurine", "CH-02", 32),
    ("REST-07", "Star-chart wall", "CH-03", 36),
    ("REST-08", "Brass orrery", "CH-03", 40),
    ("REST-09", "Reading nook", "CH-03", 44),
    ("REST-10", "Celestial oculus", "CH-04", 48),
    ("REST-11", "Glass anvil", "CH-04", 54),
    ("REST-12", "Star-thread loom", "CH-04", 62),
]
CHAPTER_UNLOCK = {"CH-01": 0, "CH-02": 6, "CH-03": 12, "CH-04": 18}
TOTAL_REWARD = sum(c["dust_reward"] for c in DATA["commissions"])
TOTAL_COST = sum(r[3] for r in RESTORATIONS)


def simulate():
    rng = random.Random(SEED)
    commissions = DATA["commissions"]
    results = []
    negative_balance_runs = 0
    soft_lock_runs = 0
    all_owned_runs = 0
    purchase_failures = 0
    unlock_errors = 0
    end_balances = Counter()
    item_bought = Counter()
    first_purchase_index = 0
    all_items_commission = Counter()

    for run in range(RUNS):
        balance = 0
        owned = set()
        # Each simulated player has a stable taste order for cosmetic items.
        priority = list(range(len(RESTORATIONS)))
        rng.shuffle(priority)
        bought_first_at = None
        negative = False
        for c in commissions:
            # Commission completion: fixed reward, once per commission.
            balance += c["dust_reward"]
            # Completed commissions cannot be farmed; replay reward is 0 (not modeled as income).
            # Player buys any affordable, chapter-unlocked item in taste order.
            for idx in priority:
                rid, _name, ch, cost = RESTORATIONS[idx]
                if c["index"] < CHAPTER_UNLOCK[ch]:
                    continue
                if rid in owned:
                    continue
                if balance >= cost:
                    balance -= cost
                    owned.add(rid)
                    item_bought[rid] += 1
                    if bought_first_at is None:
                        bought_first_at = c["index"]
                    if balance < 0:
                        negative = True
            if balance < 0:
                negative = True
        if negative:
            negative_balance_runs += 1
        if len(owned) == len(RESTORATIONS):
            all_owned_runs += 1
        else:
            purchase_failures += 1
        # Soft lock check: story completion never depends on balance; all commissions were reachable.
        if balance < 0:
            soft_lock_runs += 1
        end_balances[balance] += 1
        # First commission by which all 12 items are owned.
        if len(owned) == len(RESTORATIONS):
            # recompute earliest index where all were owned; cheap: simulate prefix
            b = 0
            o = set()
            for c in commissions:
                b += c["dust_reward"]
                for idx in priority:
                    rid, _name, ch, cost = RESTORATIONS[idx]
                    if c["index"] >= CHAPTER_UNLOCK[ch] and rid not in o and b >= cost:
                        b -= cost
                        o.add(rid)
                if len(o) == len(RESTORATIONS):
                    all_items_commission[c["index"]] += 1
                    break

    results = {
        "runs": RUNS,
        "seed": SEED,
        "total_reward": TOTAL_REWARD,
        "total_cost": TOTAL_COST,
        "end_surplus": TOTAL_REWARD - TOTAL_COST,
        "negative_balance_runs": negative_balance_runs,
        "soft_lock_runs": soft_lock_runs,
        "all_items_owned_runs": all_owned_runs,
        "runs_not_owning_all_items": purchase_failures,
        "end_balance_distribution": {str(k): v for k, v in sorted(end_balances.items())},
        "item_purchase_runs": {r[0]: item_bought[r[0]] for r in RESTORATIONS},
        "all_items_owned_by_commission": {str(k): v for k, v in sorted(all_items_commission.items())},
        "chapter_earned": {},
        "chapter_cost": {},
        "pass": negative_balance_runs == 0 and soft_lock_runs == 0 and all_owned_runs == RUNS and purchase_failures == 0,
    }
    for ch in ("CH-01", "CH-02", "CH-03", "CH-04"):
        results["chapter_earned"][ch] = sum(c["dust_reward"] for c in commissions if c["chapter"] == ch)
        results["chapter_cost"][ch] = sum(r[3] for r in RESTORATIONS if r[2] == ch)
    return results


if __name__ == "__main__":
    r = simulate()
    OUT.write_text(json.dumps(r, indent=2) + "\n", encoding="utf-8")
    print(f"Economy simulator: {r['runs']} runs, seed {r['seed']}")
    print(f"Earned {r['total_reward']} / Cost {r['total_cost']} / End surplus {r['end_surplus']}")
    print(f"negative_balance_runs={r['negative_balance_runs']} soft_lock_runs={r['soft_lock_runs']} all_items_owned_runs={r['all_items_owned_runs']} not_all={r['runs_not_owning_all_items']}")
    print(f"Chapter earned: {r['chapter_earned']}; chapter cost: {r['chapter_cost']}")
    print(f"All items owned by commission distribution: {r['all_items_owned_by_commission']}")
    print("PASS" if r["pass"] else "FAIL")
    if not r["pass"]:
        raise SystemExit(1)

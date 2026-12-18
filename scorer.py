#!/usr/bin/env python3
"""DealProof scorer (H-GB-02, final formula).

Deterministic scoring only. Input: candidate records (JSON).
Output: scored records (JSON) with V, D, U, A, S_total.

Formula:
  S_total = 100 * G * A_gated * (0.40*V + 0.35*D + 0.25*U)
  G = 1 only if sk02 verdict is pass AND stock != out_of_stock
      AND deadline not passed, else 0.
  A_gated = A if A >= 0.50 else 0
  V = 0.50*min(1, ln(1+r)/ln(1+R_cap)) + 0.30*min(1, ln(1+q)/ln(1+Q_cap)) + 0.20*e
  D = min(1.0, d_eff/0.50 + b_low); b_low = 0.15 if historical-low class else 0.
      If d_eff is null, D and S_total are null (never guessed).
  U = 1 / (1 + delta_h/48.0); deadline unknown -> U = 0.30
  A = c_store * max(0.0, 1.0 - sum(penalties))
"""
import json
import math
import sys
from datetime import datetime, timezone

CAPS = {
    "soft_tech": (15, 20),
    "daily_goods": (40, 30),
    "appliances": (25, 25),
}

PENALTIES = {
    "affiliate_push": 0.40,
    "template_hype": 0.50,
    "no_organic_dialogue": 0.40,
    "fake_reference_price": 0.60,
    "bot_burst_pattern": 0.60,
    "harsh_hidden_condition": 0.25,
    "single_source_unconfirmed": 0.15,
}


def score(c, now=None):
    now = now or datetime.now(timezone.utc)
    r_cap, q_cap = CAPS[c["category"]]
    r, q, e = c["replies"], c["quotes"], c["e"]
    v = (0.50 * min(1.0, math.log(1 + r) / math.log(1 + r_cap))
         + 0.30 * min(1.0, math.log(1 + q) / math.log(1 + q_cap))
         + 0.20 * e)
    if c.get("d_eff") is None:
        d = None
    else:
        b_low = 0.15 if c.get("historical_low") else 0.0
        d = min(1.0, c["d_eff"] / 0.50 + b_low)
    deadline = c.get("deadline_jst")
    if deadline:
        dt = datetime.fromisoformat(deadline).replace(
            tzinfo=timezone.utc) if "+" not in deadline else datetime.fromisoformat(deadline)
        delta_h = (dt - now).total_seconds() / 3600.0
        u = 1.0 / (1.0 + delta_h / 48.0) if delta_h >= 0 else 0.0
        deadline_passed = delta_h < 0
    elif c.get("delta_h") is not None:
        delta_h = c["delta_h"]
        u = 1.0 / (1.0 + delta_h / 48.0)
        deadline_passed = False
    else:
        u = 0.30
        deadline_passed = False
    penalties = [PENALTIES[f] for f in c.get("spam_flags", []) if f != "none"]
    a = c["c_store"] * max(0.0, 1.0 - sum(penalties))
    g = 1 if (c.get("verdict") == "pass" and c.get("stock") != "out_of_stock"
              and not deadline_passed) else 0
    a_gated = a if a >= 0.50 else 0.0
    s_total = None
    if d is not None:
        s_total = round(100 * g * a_gated * (0.40 * v + 0.35 * d + 0.25 * u), 2)
    return {
        "name": c["name"], "category": c["category"],
        "V": round(v, 4), "D": (round(d, 4) if d is not None else None),
        "U": round(u, 4), "A": round(a, 4), "G": g, "S_total": s_total,
    }


def main():
    src = sys.argv[1] if len(sys.argv) > 1 else "data/candidates.json"
    dst = sys.argv[2] if len(sys.argv) > 2 else "out/scored.json"
    with open(src, encoding="utf-8") as f:
        candidates = json.load(f)
    scored = [score(c) for c in candidates]
    scored.sort(key=lambda x: (x["S_total"] is not None, x["S_total"] or 0),
                reverse=True)
    with open(dst, "w", encoding="utf-8") as f:
        json.dump(scored, f, ensure_ascii=False, indent=2)
    for s in scored:
        print(s)


if __name__ == "__main__":
    main()

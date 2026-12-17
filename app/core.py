"""The core of the reject-or-pass app: temperature scaling learned on last month's 400 checked pictures (your Level 2
calibration, plain Python), then the cheapest threshold from what a miss and a wasted part cost. No web code here."""
import math

import vis2_data as DD

from app.my_set import SET   # Day 1 writes app/my_set.py with your set number;      # your set number: the line the app learns from
TITLE = "Reject or pass"
FIELDS = {"score": {"type": "float", "min": 0.0, "max": 1.0}}
_M = {}


def _logit(p):
    p = min(max(p, 1e-12), 1 - 1e-12)
    return math.log(p / (1 - p))


def model():
    """Temperature T: the one number that makes the scores honest (lowest log loss on the log pictures).
    Threshold: reject when chance x miss cost > (1 - chance) x reject cost."""
    if _M:
        return _M
    rows = DD.scores(SET, "log"); A = DD.shop(SET)

    def loss(T):
        out = 0.0
        for r in rows:
            p = 1 / (1 + math.exp(-_logit(r["p"]) / T)); p = min(max(p, 1e-9), 1 - 1e-9)
            out -= math.log(p if r["defect"] else 1 - p)
        return out / len(rows)
    T = min((t / 10 for t in range(5, 81)), key=loss)
    _M.update(T=T, cut=A["reject_cost"] / (A["miss_cost"] + A["reject_cost"]), A=A, loss_raw=round(loss(1.0), 3), loss_cal=round(loss(T), 3))
    return _M


def honest(p):
    return 1 / (1 + math.exp(-_logit(p) / model()["T"]))


def predict(x):
    """x = {"score": raw model score 0-1}. Returns label (reject part / check by hand / pass), score (honest chance %) and why."""
    m = model(); p = honest(x["score"]); A = m["A"]
    why = [f"raw {x['score']} -> honest {100 * p:.1f}% (T = {m['T']})", f"reject from {100 * m['cut']:.1f}% (miss Rs {A['miss_cost']}, part Rs {A['reject_cost']})"]
    label = "reject part" if p >= m["cut"] else "check by hand" if p >= 0.75 * m["cut"] else "pass"
    return {"label": label, "score": int(round(100 * p)), "why": why}


def sample(s, k):
    """A raw score the model gave a real test picture of set s."""
    rows = DD.scores(s, "test")
    return {"score": rows[(7 * k + 2) % len(rows)]["p"]}


CASES = [   # 8 scores a senior quality engineer checked (the model rounds to 4 decimals: 0.0 means below 0.00005)
    ({"score": 0.999}, "reject part"), ({"score": 0.99}, "reject part"), ({"score": 0.9}, "reject part"), ({"score": 0.5}, "reject part"),
    ({"score": 0.0}, "pass"), ({"score": 1e-13}, "pass"), ({"score": 1e-15}, "pass"), ({"score": 1e-20}, "pass"),
]

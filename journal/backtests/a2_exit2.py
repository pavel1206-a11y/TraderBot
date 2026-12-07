"""A2 exit replay (proposed 2026-12-02; run 2026-12-07). Signals and option model = a2_v2.py variant 5
(new rules: $1.25-1.75 band, entries by 10:15, cross + swoop). Only the exit changes:
  D  current: half at +50%, stop to entry, trail rest one 5-min bar, out at 11:00 (10:55 bar close)
  E  first scale at +30% instead of +50% (rest as D)
  F  stop to entry once the option is +25% (half still at +50%)
  G  as D, but the 11:00 time stop becomes 11:30 when the trade is above entry at 11:00
  H  as D, but no stop-to-entry after the half (the trail alone moves the stop)
  I  E + G (+30% scale, 11:30 time stop if green)
"""
import math, sys
from collections import defaultdict
from a2_exits import load, bs, mins_left, YEAR, realized_iv
from a2_v2 import signal

def run(bars, days, i, scale=1.5, be_at=None, late=False, be_after_half=True):
    b = bars[days[i]]
    if len(b) < 70: return None
    iv = realized_iv(bars, days, i)
    if iv is None: return None
    s = signal(b, "10:10", True)
    if not s: return None
    j0, call, stop = s["i"], s["call"], s["stop"]; S0 = b[j0]["c"]; dr = 1 if call else -1
    if (S0 - stop) * dr <= 0: return None
    lo, hi = 1.25, 1.75; tgt = 1.5; T0 = mins_left(b[j0]["t"]) / YEAR; best = None
    for k in range(0, 20):
        K = (math.ceil(S0) + k) if call else (math.floor(S0) - k)
        p = bs(S0, K, T0, iv, call)
        if lo <= p <= hi and (best is None or abs(p - tgt) < abs(best[1] - tgt)): best = (K, p)
    if not best: return None
    K, p0 = best; cost = p0 + 0.03
    val = lambda S, t: bs(S, K, mins_left(t) / YEAR, iv, call)
    tp = scale * cost; half, booked, size = False, 0.0, 1.0
    for j in range(j0 + 1, len(b)):
        y = b[j]; adv = y["l"] if call else y["h"]; fav = y["h"] if call else y["l"]
        if (adv - stop) * dr <= 0:
            return booked + size * (val(stop, y["t"]) - 0.03 - cost) * 100, s["kind"]
        if be_at and val(fav, y["t"]) >= be_at * cost and (S0 - stop) * dr > 0:
            stop = S0
        if not half and val(fav, y["t"]) >= tp:
            booked += 0.5 * (tp - 0.03 - cost) * 100; size = 0.5; half = True
            if be_after_half and (S0 - stop) * dr > 0: stop = S0
        if half:
            ns = y["l"] if call else y["h"]
            if (ns - stop) * dr > 0: stop = ns
        end = "10:55"
        if late and y["t"] >= "10:55" and (y["c"] - S0) * dr > 0: end = "11:25"
        if y["t"] >= end and (not late or y["t"] >= "11:25" or (y["c"] - S0) * dr <= 0):
            return booked + size * (val(y["c"], y["t"]) - 0.03 - cost) * 100, s["kind"]
    return None

V = [("D current", {}), ("E +30% scale", {"scale": 1.3}), ("F BE at +25%", {"be_at": 1.25}),
     ("G 11:30 if green", {"late": True}), ("H no BE after half", {"be_after_half": False}),
     ("I E+G", {"scale": 1.3, "late": True})]

if __name__ == "__main__":
    bars = load(sys.argv[1:]); days = sorted(d for d in bars if len(bars[d]) >= 70)
    print(f"sessions {len(days)} ({days[0]}..{days[-1]})")
    halves = [("first half", days[0], days[len(days)//2 - 1]), ("second half", days[len(days)//2], days[-1])]
    for name, kw in V:
        rows = [(days[i],) + r for i in range(len(days)) if (r := run(bars, days, i, **kw))]
        pl = [r[1] for r in rows]; w = [p for p in pl if p > 0]
        eq = pk = dd = 0
        for p in pl: eq += p; pk = max(pk, eq); dd = min(dd, eq - pk)
        parts = " ".join(f"{h}=${sum(r[1] for r in rows if a <= r[0] <= z):6.0f}" for h, a, z in halves)
        cr = sum(r[1] for r in rows if r[2] == "cross"); sw = sum(r[1] for r in rows if r[2] == "swoop")
        print(f"{name:20s} n={len(pl)} win={len(w)/len(pl)*100:3.0f}% total=${sum(pl):6.0f} maxDD=${dd:5.0f} "
              f"ex-top3=${sum(pl)-sum(sorted(pl)[-3:]):6.0f} {parts} cross=${cr:5.0f} swoop=${sw:5.0f}")

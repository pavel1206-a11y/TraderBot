# Playbook changelog

Every playbook change: date, what changed, why, evidence, and the later
verdict (keep or revert after 10 signals or 2 weeks). Owner-approved changes
are marked; the rest are Claude's under the CLAUDE.md tuning rule.

| Date | Change | Approved by | Evidence | Verdict |
|---|---|---|---|---|
| 2026-11-02 | 1. E/F close band: $0.31–0.75 past the level also fires on ≥ 1.2× volume and a same-bar QQQ break (section 10) | Owner | 10/22–10/30 band-skips: some real moves, some reversals (journal/missed-moves.md) | Pending |
| 2026-11-02 | 2. Swing stop: farther of breakout bar + $0.10 and last 5-min swing + $0.05, minimum $0.40 (setup E, section 10) | Owner | Fixed $0.40 stops hit by noise 10/21 ×2, 10/23, 10/30 (#48 by $0.07) | Pending |
| 2026-11-02 | 3. Trail 1.5R behind the best price instead of 1R (section 7, section 9) | Owner | 10/16–10/20 trails did better at 1.5R; 10/27 did better at 1R | Pending |
| 2026-11-02 | 4. Setup D: next level within 0.5R → measure to the level after it, enter on the close through the first | Owner | 10/23 D long skipped at 0.4R ran +$4.3 | Pending |
| 2026-11-02 | 5. SPY/QQQ: same direction allowed when the setups differ, within the 3-position and 20% caps | Owner | 10/27 QQQ ORB-flag winner blocked (+0.74R shadow) | Pending |
| 2026-11-02 | 6. ORB flag: reference target = next mapped level, else 2× pole; 2-bar counter-drift flags count | Owner | 0 ORB entries 10/27–10/30 under the 1× pole gate | Pending |

## Observations (not verdicts yet)

- **2026-11-02 (day 1 of the six changes):**
  - Change 1 (extended band): not tested; the 10:15 SPY close was $0.90 past, beyond $0.75.
  - Change 2 (swing stop): **one signal against.** The 2:00 E short passed every trigger condition but failed R/R with the swing stop (0.47R); with the old $0.40 stop it was 2.0R and SPY fell $3.55 more. Track: count E/F signals the swing stop blocks vs the losses it prevents.
  - Change 3 (1.5R trail): #51 exited at its target before the trail mattered (a 1R trail would have exited at $757.725, the target at $757.13). Neutral.
  - Change 4 (D reward to the next level): the 10:55 D short was still skipped (0.76R); price fell $4. Neutral to slightly against (the old rule skipped it too).
  - Change 5 (different setups per direction): QQQ's A long was the same setup as SPY's, so not tested.
  - Change 6 (ORB reference target): #50 passed under both the old and new rule; the 10:00 flag break failed under both. Neutral.
- **2026-11-03 (day 2):**
  - Change 1 (extended band): one near-miss; the 10:55 SPY close was $0.35 past (band $0.30) on 1.01× (extended band needs 1.2×). The next bar fired inside the normal band. Neutral.
  - Change 2 (swing stop): #53/#54 used a $2.38 swing stop; the trade was time-stopped, not stopped. The option lost $42 (−52%); a $0.40 stop would have cut it at about −$25. **One signal against** (stop width hurt the option leg). Running tally: 2 against, 0 for.
  - Change 3 (1.5R trail): not reached. Change 4 (D): no signal. Change 5: not tested (QQQ's E long was the same setup). Change 6 (ORB target): the SPY ORB long cancelled before any flag. Neutral.
- **2026-11-04 (day 3):**
  - Change 2 (swing stop): the 11:58 E long above the day high was gated (0.4R with the swing stop). With the old $0.40 stop it would have fired at 1:00 (close $768.85) and been stopped at 1:05 (low $768.44 < $768.45): **one signal for** (the swing stop avoided a loss). Running tally: 2 against, 1 for.
  - Change 4 (D): the 10:15 D short at the 20-day failed R/R under both the old and new measurement. Neutral.
  - Change 6 (ORB): both ORB long breaks cancelled before a flag break (SPY 10:02, QQQ 10:23). Neutral.
  - Changes 1, 3, 5: not tested.
- **2026-11-05 (day 4):**
  - Change 3 (1.5R trail): **one signal against.** #55 trailed out at +1.32R (QQQ $660.82). A 1R trail would have exited at $659.21 (+1.82R), and holding to the reference target $653.32 would have made +3.66R (hit at 10:46). Running tally: 1 against, 0 for.
  - Change 6 (ORB reference target, 2× pole): the QQQ target $653.32 (2× pole) was reached: **one signal for** (the old 1×-pole target $659.22 would have capped it). The SPY flag failed R/R under both rules (0.35R to $750.36). Running tally: 1 for.
  - Change 2 (swing stop): no E/F signal reached the stop question (every close was outside the band). Neutral.
  - Changes 1, 4, 5: change 1 (extended band) gated two near-misses on volume (11:40 at 0.8×, 2:00 at 1.11×), both of which fell further and then reversed; neutral. Change 4: no D signal. Change 5: not tested.
  - **No playbook changes today** (no change has 10 signals yet; the trail evidence is one trade).
- **2026-11-06 (day 5, Friday; weekly summary in journal/paper-trades.md):**
  - Change 1 (extended band): the 1:30 F long closed $1.14 past (beyond $0.75); not tested. Neutral.
  - Change 6 (ORB target): no ORB break on volume; not tested.
  - Changes 2–5: no signals.
  - Running tallies: change 2: 2 against / 1 for; change 3: 1 against; change 6: 1 for. **No verdicts yet** (none has 10 signals; 2-week mark 11/16). No playbook changes this week.
- **2026-11-09 (day 6):**
  - Change 3 (1.5R trail): #56 exited at +3.34R; a 1R trail would have exited on the same 11:04 bar (both trails were above the 11:04 close). Neutral. Tally: 1 against.
  - Change 6 (ORB 2× pole target): #56's $680.94 target wasn't reached (high $678.85); the trail exited first. Neutral. Tally: 1 for.
  - Change 5 (different setups same direction): not tested (no second setup fired).
  - Change 1 (extended band): the 12:05 SPY E close $0.33 past didn't qualify (0.8× volume, no QQQ break). Neutral.
  - **No playbook changes** (no change has 10 signals; 2-week mark 11/16).
- **2026-11-10 (day 7):**
  - Change 1 (extended $0.75 band): the 12:35 SPY F/E short closed $0.53 past on 2.3× with QQQ the same bar, which would have qualified for the band. It was blocked by F range age (35 < 45 min) and E's bar-range limit. The shadow would have been stopped (−1R), so the band was not the deciding rule. Neutral.
  - Change 3 (1.5R trail): the C-grade F long shadow trailed out at +0.96R. A 1R trail exits at the 2:12 1-min close $748.05, under $748.31 (+1.19R); the target $750.90 was never reached. **Weak signal against** (C-grade shadow; not counted in the tally). Tally stays 1 against.
  - Change 6 (ORB 2× pole): all four ORB sides cancelled before a flag break. Neutral.
  - Changes 2, 4, 5: no signals.
  - **No playbook changes** (no change has 10 signals; 2-week mark 11/16).
- **2026-11-11 (day 8):**
  - Change 1 (extended $0.75 band with ≥ 1.2×):
    - 1:20 F long, $0.43 past on 0.89×: it would have been stopped (reversed to $759.72), so the gate helped.
    - 2:00 F short, $0.32 past on 1.04×: it would have reached its $760.38 target, so the gate cost.
    - Net neutral (one each).
  - Change 6 (ORB 2× pole target): #57/#58's $695.03 target was reached later (QQQ $695.57 at 1:45), after the time-stop exit. **Weak signal for** (the target was right; the trade was gone). Tally: 2 for (weak).
  - Change 3 (1.5R trail): not armed (best close $692.005 vs $692.02). Neutral.
  - Change 2 (swing stop): the 12:13 E long shadow used a $0.64 swing stop and made +2.97R; it was gated by the target R/R rule, not the stop. Neutral.
  - Changes 4, 5: no signals.
  - **Observation (not a change):** the setup-A 30-min time stop cut #57/#58 at +0.57R; QQQ then ran +4.2R. One signal; it needs a replay of past A trades before any proposal. The time stop is an A trade-management rule, so a change to it would be under the standing rule, but it waits on evidence.
  - **No playbook changes** (no change has 10 signals; 2-week mark 11/16).
- **2026-11-12 (day 9):**
  - Change 1 (extended $0.75 band): the 1:45 F short qualified only via the extended band ($0.73 past, 2.56×, QQQ the same bar). It was graded C, so not taken; the shadow made +2.7R. **Signal for** the band (it identified a working entry). Tally: 1 for / 1 against / 1 neutral (11/11).
  - Change 6 (ORB 2× pole target): no A trade. Neutral.
  - Change 3 (1.5R trail): the shadow F short never got a 1-min close at +1.5R before running (wick only), so the trail was irrelevant. Neutral.
  - Changes 2, 4, 5: no signals.
  - **Observation (not a change; needs a replay):** F breakouts come out of chop, so the score card's required ADX ≥ 20 will usually fail on F triggers. The two C-graded F shadows (11/10, 11/12) both won. Before proposing "for F, ADX is measured after the break, or replaced by the range-age condition", replay the F triggers in the journal (≥ 20 sessions). The score-card required factors are in the playbook (section 3); the A/B-only rule is in CLAUDE.md, so a change to which trades qualify will go to the owner.
  - **No playbook changes** (no change has 10 signals; 2-week mark 11/16).
- **2026-11-13 (day 10): new setup A2, the owner's ORB direct read (owner direction, not a Claude tuning change).**
  - The rule: mark 9:30–9:45; on 1-min bars, a break that holds → trade with it; a swoop past a mark that closes back inside → trade the other way; stop behind the confirming mark or the swoop extreme; exit by 11:00 at the latest.
  - It is paper-tracked alongside A (not replacing it). Every signal is logged with its result.
  - Defaults pending the owner: "comes back" = a 1-min close back inside; the break stop = the broken mark.
  - First read (11/13, from the journal): the SPY break-and-hold short at 10:00 (≈ $753.85, stop ≈ $755.98) → the 11:00 exit ≈ $750.5 ≈ **+1.5R**. On the same move, A missed its flag entry by $0.01. One day is not evidence; a replay of ≥ 20 sessions of A vs A2 is queued.
- **2026-11-13: A2 entry clarified by the owner:** enter at the break (first 1-min close beyond the high or low after 9:45), not after a hold bar. The 5-min re-run (23 days): the mark stop goes 5 W / 18 L, the range-midpoint stop 9 W / 14 L. The stop choice is pending the owner; a 1-min replay is queued.
- **2026-11-13: A2 stop set to the range midpoint ∓ $0.10** (owner OK). A 1-min replay of the 23 sessions is scheduled for 11/14.
- **2026-11-13 (day 10, EOD):**
  - Change 3 (1.5R trail): F shadow #2 (C) trailed out at +0.59R from a +2.4R best; a 1R trail exits ≈ +1.0R. **Weak against** (C shadow; not counted). Tally: 1 against + 2 weak against.
  - Change 1: today's F trigger closed inside the normal $0.30 band → neutral.
  - Changes 2, 4, 5, 6: no signals.
  - A2 entry/stop/exit set by the owner (see the entries above).
  - **No standing-rule playbook changes today.** Verdicts are due 11/16.
- **2026-11-16 (day 11): two-week verdicts for the six owner-approved changes of 11/02** (none reached 10 signals):
  - **1. Extended $0.75 band: KEEP.** 2 for (11/12 F short +2.7R shadow; 11/16 F short +1.46R shadow), 1 against (11/11 1:20 gate helped / 2:00 cost), 3 neutral.
  - **2. E swing stop: RECOMMEND REVERT (owner's call).** 2 against (11/02 R/R gate blocked a 2R winner; 11/03 the stop width cost the option leg), 1 for (11/04), rest neutral. It underperformed at 2 weeks. The previous rule was a fixed $0.40 stop.
  - **3. 1.5R trail: RECOMMEND REVERT to 1R (owner's call).** 1 against (#55: 1R +1.82R vs 1.5R +1.32R), 2 weak against (C shadows 11/10, 11/13), 0 for.
  - **4. D next-level measure: KEEP** (no deciding signal; neutral).
  - **5. Same direction with different setups: KEEP.** 1 against today (A2 #59 + A #60/#61 together hit the daily limit). The owner's A2-vs-A comparison depends on it, so the decision is the owner's.
  - **6. ORB 2× pole / next-level target: KEEP.** 1 for (#55), 2 weak for, rest neutral.
  - Because all six were owner-approved, the two reverts are proposed, not applied. **No playbook edits today.**
  - New observation: F-break shadows are now 5/5 winners (11/10, 11/12, 11/13 ×2, 11/16).

## 2026-11-17 — Owner: stop fractional trades; options only, A2 first

- **Owner instruction (not a tuning change):** "Stop the fractional share
  trades going forward. And focus on options trading and my rules."
- CLAUDE.md trade rule 8 now reads "options only"; rule 1 no longer mentions
  alert stops for fractional shares; the Strategy section names A2 as the
  primary setup.
- Playbook: section 9 (fractional) marked retired; A2 marked primary and
  checked first each morning; SPY/QQQ notes and scoreboard are options-only.
- Fractional track closed at 30 trades, +$6.17.
- Effect this week: the weekly loss budget left is $34.04, below an A2
  contract's $75–125 premium, so A2 and other option signals are logged as
  shadows until Monday 11/23 unless the owner says otherwise.

## 2026-11-17 — Owner: combine SPX, SPY and QQQ for A2

- Owner: "Can we combine SPY SPX QQQ" (and confirmed the 9:47 SPX
  opening-range alert task is theirs).
- A2 is now read on SPX, SPY and QQQ as one signal: the trade is SPXW when
  SPX crosses and holds (stop the SPX midpoint ∓ 1.0 point); SPY/QQQ crosses the
  same way are logged as confirmation, not required; one A2 trade per day per
  direction across all three.
- The 9:47 alert task now reports all three ranges in one push.
- To measure: whether the trades where SPY/QQQ confirmed did better than the
  ones where they didn't (decide after 10 signals).

## 2026-11-17 EOD — observations (no tuning change today)

- **A2:** 2nd straight day the owner's read caught the morning move (11/17 put +50% shadow; the owner's SPXW 7270P likely +50%). The A2 track is still at 1 counted trade; keep collecting.
- **A R/R gate:** skipped another winner (10:18 flag, R/R 1.20 → target hit, +1.2R). Now 2 skips that would have won, 0 that would have lost. Watch this; a change needs ≥ 10 signals.
- **Armed-line hygiene (process, not a setup rule):** every armed line now carries a VWAP-side condition and an R/R ≥ 1.5 check, and the no-chase band is ≤ 25% of the stop distance. The 12:05 and 1:25 fires showed the gap.
- **Flat-VWAP chop:** the only afternoon shadow (the QQQ F long against a flat VWAP) lost −1R. Supports the existing checklist item 1; no change.
- Pending owner decisions unchanged: revert change 2 (E swing stop) and change 3 (1.5R trail); the F-break ADX gate; A2 half-off at +50% with a breakeven stop; this week's weekly-budget override.

## 2026-11-17 — A2 exit: half at +50%, trail the rest 1 bar, out by 11:00 (owner-requested test)

- **Change:** A2 step 4. Old: take everything at +50%, else out at 11:00. New: sell half at +50%, trail the other half one 5-min bar behind (never looser than entry), out by 11:00.
- **Evidence:** `journal/backtests/2026-11-17-a2-exits-9mo.md`, 125 modeled trades over 187 sessions. New exit −$83 vs old −$725. It won in all four periods (Feb–Jun −$317 vs −$427; Jul–Oct −$1 vs −$107; Oct 9–Nov 17 +$235 vs −$190) and had the smallest drawdown (−$741 vs −$1,029).
- **Not chosen:** hold everything to 11:00 (+$816). It lost Feb–Oct; all of its profit came from the last 6 weeks, mostly from 11/5.
- **Caveat:** no exit makes the mechanical A2 entry clearly profitable over 9 months. The exit change cuts losses; the edge question is about entries and the owner's discretion.
- **Review:** after 10 A2 signals or 2 weeks (by 12/1), compare against the old rule on the same signals.

## 2026-11-18 EOD — observations (no tuning change)

- **A2 swoop rule:** the first live test. The 9:47–9:52 poke-and-return flipped to a call that ran to the opposite mark (shadow +$55.50; the owner +$118). Keep it.
- **A2 exit (new, half +50% + 1-bar trail):** on the call, the trail exited the 2nd half at $1.83. The owner's "sell at the opposite mark" got $2.73 on the whole contract. Queued for the next backtest as variant f: "after a swoop reversal, target the opposite mark". No change yet (1 signal).
- **E/F volume bar (1.5×):** missed today's 11:55–12:30 rally (0.88× at the trigger) and fell short at 1:30 (1.44×). 2 signals; no change. Track whether midday triggers should use 1.25× (needs ≥ 10 signals or a replay).
- **Process:** 3 armed lines today lacked the VWAP-side condition; the 2:00 fire was rejected for it. Every line now states its VWAP side.
- **High-IV day:** $0.75–1.25 SPXW contracts were 100–170 points out of the money (the 7260P was $15.40). The bot priced the put shadow on SPY instead. Worth asking the owner whether A2 should allow up to the $125 cap closer to the money on IV > 40% days.
- Pending owner decisions unchanged (change 2/3 reverts, the F ADX gate, the weekly-budget override).

## 2026-11-19 EOD — observations; proposals for the owner (no tuning change)

- **A2 put:** a big winner (shadow +$252.50; SPX −73). The trail kept most of it. 3rd day running that A2 caught the main morning move.
- **For the owner (A2 is the owner's rule, not tunable by me):**
  1. **Swoop stop:** A2 has no stop for swoop entries (the midpoint is on the wrong side). Proposal: stop = beyond the swoop's extreme ± 1.0 SPX / ± $0.10 SPY.
  2. **Entry timing:** the owner enters on the cross bar; the written rule waits for the next close (the hold). Today the hold cost the in-band contract (7200P $1.30 → $2.53 by the hold close). Keep the hold, or allow the cross bar?
  3. **Contract on high-IV days:** SPY 0DTE puts were in the $0.75–1.25 band about $5 out of the money (730P $1.12 at 10:14:30 → $6.17 high); SPXW in-band strikes were about 150 points out. Use SPY contracts when SPXW in-band strikes are further than ≈ 1% OTM?
- **E/F close bands:** 4 impulse moves this week skipped because the close ran past a $0.25–0.30 band. Queued for a replay (≥ 20 sessions) of a band = 0.25 × ATR(5-min) vs fixed. No change without it.
- **Volume bar after a flush:** the 10-bar average stays inflated for ~10 bars after a 2–3× flush. Queued for the same replay: exclude bars > 2× the session median from the average.
- Pending owner decisions unchanged (change 2/3 reverts, the F ADX gate, the weekly-budget override).

## 2026-11-20 EOD — observations; weekly review (no tuning change)

- **A2:** a fake-out and a breakout, ≈ −$1.50 combined (shadows). Swoop entries are now 1 for / 2 against this week; the breakout entries carry the setup. Supports the owner proposal on a swoop stop (beyond the poke extreme, as used today), and argues for logging swoop and breakout results separately.
- **A2 exit (change 7):** today the old flat +50% would have made +$44 vs +$20.50 for half + trail. The tally is now 1 for / 2 against / 1 neutral in 4 signals; the review stays at 10 signals or 12/1.
- **E trend grind:** 6 armed E closes were through their levels but under 1.5× volume. The 2 with real volume closed $1.18–1.49 past the level (beyond even the $0.75 extended band). Together with 11/19, this is the strongest case yet for the queued replay (ATR-scaled band + flush-excluded volume average). **Next action: run that replay (≥ 20 sessions) before Monday's open.** No change without it.
- **Change 1 (extended band):** past its 2-week mark; neutral (no signal landed in $0.31–0.75). Keep, pending the replay above.
- Pending owner decisions are listed in the weekly review (journal/paper-trades.md).

## 2026-11-23 EOD — observations (no tuning change)

- **A2 late cross:** #62 crossed at 10:20 and had 40 minutes to 11:00; with a $6.8 stop distance and theta, +50% needed ≈ $4 of SPY in 40 minutes. Queued for the next A2 backtest: (a) the cross cutoff at 10:15 vs 10:30; (b) skipping A2 when the range is > 1.2% of price (today 1.6%, a gap day). Owner's rule, so a proposal only.
- **A2 exit (change 7):** #62 never reached +50%, so it was neutral between the old and new exits (both −$64). Tally: 1 for / 2 against / 2 neutral.
- **E/F gates on a chop day:** 3 price triggers (11:35/11:40, 12:40, 1:20) were blocked by the band, R/R or volume, and all 3 reversed within 15 minutes. These are evidence **for** the current gates on range days, vs 11/19–11/20 trend days, where the same gates missed moves. The queued ATR-band replay must split trend vs range days.

## 2026-11-24 EOD — observations (no tuning change)

- **A2 (shadow, over budget):** a direction-right call stopped by the midpoint stop on the fade after +34%. 2nd day running that the +50% half-target didn't print before a reversal (11/23 +27%, 11/24 +34%). Queued for the A2 backtest: half at +30% vs +50% (A2 is the owner's rule → a proposal only).
- **A2 exit (change 7):** neutral today (neither exit reached its target; both stopped). Tally 1 for / 2 against / 3 neutral.
- **Gates:** the VWAP-slope checklist blocked a 1:55 E short that would have lost; the 1.47× volume miss at 10:40 (PDL) would also have reversed. Range-day evidence for the gates again (see 11/23).
- **Budget mechanics:** the weekly budget ($86) below the A2 contract cost ($90) forced a shadow. No change (CLAUDE.md rule).

## 2026-11-25 — Owner: keep what works, scrap what doesn't; A2 sized closer to ATM

Owner's decisions (CLAUDE.md and playbook), on 8 weeks of paper results:
- **A2 contract $1.25–1.75** (was $0.75–1.25); A2 cap 17.5% ($175).
- **Loss limits:** daily $175 (was $100), weekly $250 (was $150), so a full A2 loss can still count. The total open risk cap stays at 20%; the $700 drawdown breaker is unchanged.
- **A2 entry window 9:45–10:15** (was 10:30). Evidence: late crosses (11/23 #62 at 10:20, 11/24) lost to decay before +50%.
- **A2 swoops exempt from 0DTE checklist item 1** (VWAP direction). Evidence: swoops won on 11/18 and 11/25 (2 of 2; small sample, review after 10 signals).
- **Retired:** setup A (ORB flag; A-grade 0W/2L, −$53.96), setup D (no signal passed its gates in 8 weeks), and QQQ stand-alone contracts (6 trades, −$12.93; QQQ is now confirmation only).
- **Kept:** A2 (half at +50%, trail, out by 11:00; change 7 continues), B, C, E, F.
- **Next:** trend-day vs range-day replay of the E/F gates (≥ 20 sessions), tonight after EOD. Trend-day gates loosen only if it beats the current rule.
- Review: A2 at the new size and window after 10 signals or 2 weeks (12/9).

## 2026-11-25 EOD — observations (no tuning change beyond the owner's)
- **A2:** the swoop shadow won (+$60); both swoop signals (11/18, 11/25) were profitable. Change 7 (half + trail): today the trail beat flat +50% (+$60 vs +$40) → tally 2 for / 2 against / 3 neutral.
- **E (change 1, extended band):** two afternoon signals landed in $0.31–0.75 (12:40 at 0.77×, 1:40 at 0.85×), both blocked by the 1.2× volume rule, and the trend continued after both. **Two signals against the 1.2× volume requirement on a trend day.** Today is the third trend day (11/19, 11/20, 11/25) where every E leg was missed. It goes into the trend-day vs range-day replay (next).

## 2026-11-25 — Change 8 (E/F): extended-band volume 1.2× → 1.0×
- Evidence: `journal/backtests/2026-11-25-e-trend-gates.md` (173 sessions). A $0.75 band at 1.0× gave +0.30R/trade in trend state and +0.15 in range state, positive in both halves. The current 1.2× gave +0.12 / +0.00. The QQQ condition is kept.
- Review after 10 signals or 2 weeks (12/9). Revert if extended-band entries underperform in-band ones.
- **Process correction (my error):** armed E lines have used a 1.5× volume bar (at least 11/20–11/25) instead of setup E's 1.0×. Today, the 1:25 SPY line (close 715.02, in band, 1.47×) should have fired. Played forward, the 1:30 low of 712.73 hit the 713.24 stop → about −1R. It is not added to the scoreboard (no option fill was recorded); it is noted for the owner. Section 10 now states the bar explicitly.

## 2026-11-27 EOD + weekly — observations (no tuning change)
- **A2 swoop (owner rule, 11/25):** today's swoop lost (#63 −$45): price went back through the wick within 11 minutes. Swoop record 2–1. The backtest (+$579 over 74 swoops) still supports it; 10-signal review.
- **Change 8:** no qualifying extended-band signal (best 0.54×). Holiday volume makes today a poor test; not counted.
- **Change 7:** neutral (stopped before +50%).
- No new changes; holiday sessions are excluded from tuning evidence.

### 2026-11-30 EOD observations (no changes)
- **A2:** two more losses (#64 swoop call −$41; put shadow ≈ −$65). Counted A2 is now 0W/4L (−$212). The **swoop record is 2W/2L** (11/18 W, 11/25 W, 11/27 L, 11/30 L). Today's swoop came off a shallow low wick, and the $0.10-past-wick stop sat inside the noise. Still waiting on the owner's call on the swoop stop; no change until then.
- **Process lesson (R/R at arming):** two lines (11:15 call, 12:10 F call) were armed without the R/R check and then blocked at the fill. From now on, check R/R at the **far edge of the close band** when arming, not only at the fill.
- **Watch (no change):** the 10:35 PDH reclaim missed the 1.0× volume bar at 0.97× and ran $3.8. One day isn't evidence; I'll count near-misses (0.9–1.0×) in the 12/9 change-8 review.
- **Change 8** (extended band at 1.0×): no signal today; review 12/9.

### 2026-12-01 EOD observations (no changes)
- **A2:** #66 swoop put −$11 and the call-cross shadow ≈ −$90. Counted A2 is 0W/5L (−$223); the **swoop record is 2W/3L**.
  - Today's swoop was a $0.01 poke over the mark. **Proposal for the owner:** require the poke to clear the mark by a minimum (e.g., $0.05) before it counts as a swoop. Untested; I'll backtest it before any change.
- **R/R filter:** it blocked three call breakouts into the 739.76–739.90 highs (10:55, 11:00–12:00, 2:00). Two faded and the 10:55 one made only $0.08 more before reversing. Keep.
- **Two near-misses on the 1.0× volume bar:** today's 0.89× (10:10 put, also past the band) and 0.90× (10:30 VWAP reclaim, +$3.1 after); 11/30 had 0.97× (+$3.8). These count toward the change-8 volume review on 12/9.
- **ISM 10:00 (unverified):** the reversal at 10:00 stopped the A2 call shadow. Event filter idea: no A2 entries in the 5 minutes before a scheduled 10:00 release. That's CLAUDE.md 0DTE item 3 territory → owner's call.

### 2026-12-02 EOD observations (no changes)
- **A2 counted 0W/6L (−$315).** Today's cross was right (+$2.05 SPY, +32% on the option) and reversed before +50%. The mid-based stop ($2.2 below the entry) gave back everything.
  - **A2 exits and stop:** how many of the 6 counted trades were green before being stopped is to be checked in the replay (#67 was +32%; #66 never was).
  - **Proposal for the owner:** a replay of a +30% first scale (instead of +50%), or a stop moved to entry once the option is +25%. I'll run it on the 8-month A2 data before Friday's review.
  - This touches the owner's A2 exit rule, so I won't change it without an OK.
- **Weekly loss budget:** $64 left after 2 days. The rest of the week is shadow only.
- **F (squeeze):** one shadow fired (+$21). Both unarmed breakouts (12:25 up, 1:30 down) stalled within ≈ $1.30; the R/R and VWAP-slope filters held up. Keep.

### 2026-12-03 EOD observations (no changes)
- **A2 11:00 time stop:** today the shadow call was right in direction, but the move came at 11:00–11:05, just after the exit. One day; I'll check in the A2 exit replay (proposed 12/2) whether "out by 11:00" vs "out by 11:30 if above entry" changes results. Owner's rule, so a proposal only.
- **Pivot levels as R/R blockers:** the R/R filter blocked three call lines (pivot 738.98, R1 741.21). The 11:00 move went *through* the pivot without stopping, the R1 cap held (high 740.74). Mixed; keep.
- **E close band (put):** missed by $0.10 on a 2.3× bar that then bounced; the band did its job. Keep.

### 2026-12-04 EOD + weekly observations (no changes)
- **A2:** the put cross shadow hit +50% in 2 minutes (+$40). The runner was stopped at entry on a 1-bar bounce, then the leg ran $3.2 further. That's the third straight day the A2 exit, not the entry, decided the outcome (12/2 reversed before +50%; 12/3 the time stop came before the move; 12/4 the runner was stopped at entry). **The A2 exit replay, promised for today, was not run.** It's the first job next week, before the 12/9 review. The exit is the owner's rule, so the result goes to the owner as a proposal.
- **Swoop QQQ-conflict check:** it skipped a swoop that would have been stopped in 2 minutes. Swoop record 2W/4L (counted + shadow, excluding 2 skips).
- **B:** one signal this week, +$72 shadow, on a trend day (pullback to a falling VWAP on 1.6×, QQQ confirming). Keep.
- **Change 8 (E/F extended band at 1.0×):** no qualifying extended-band entry this week. Near-miss volume bars (0.89–0.97×) go into the 12/9 review. Status: open, review 12/9.
- **Change 7 (A2 half + trail):** this week 1 for / 2 against / 2 neutral (running ≈ 3 / 3 / 6). Still inconclusive; it feeds into the exit replay.

### 2026-12-07 EOD observations (no playbook changes)
- **A2 exit replay done** (`journal/backtests/2026-12-07-a2-exit-replay.md`). The current exit is best over 8 months (+$484, DD −$379).
  - A +30% first scale: −$54.
  - Stop to entry at +25%: +$257.
  - 11:30 time stop if green: +$296.
  - No stop-to-entry after the half: +$470 (≈ the same).
  - **Verdict: keep.** It's the owner's rule, so this is a report, not a change. Cross entries are the weak part (−$95 here), which backs the open swoops-only proposal.
- **Volume-bar near-misses for the 12/9 change-8 review:** B put 11:55 at 0.82× (about flat after). A single spike bar (11:45, 360k ≈ 2.3×) lifted the 10-bar average.
  - **Idea to test before 12/9:** a median-based volume average, so one spike can't block the next bars. Needs a 20+ session replay; not changed.
- **R/R filter at arming:** 3 blocks today (11:25 +$0.64 after, 1:10 +$0.51, 1:55 a fake). It held up. Keep.
- **Change 8 (E/F extended band at 1.0×):** no qualifying extended-band entry today. The 11:25 F put was in the extended band at 1.2× but was blocked by R/R first. Review 12/9.

### 2026-12-08 EOD observations (no playbook changes)
- **A2:** #68 cross call −$55. Counted A2 is **0W/7L (−$370)**. The 12/7 replay already showed crosses are the weak half (−$95 over 8 months; swoops +$579). Today's cross ran straight into the PDH and reversed off it.
  - **Owner question (not changed):** should an A2 cross be skipped when the PDH/PDL sits within ≈ $1.25 of the entry (no room to +50%)? Needs a replay first.
- **PDH/PDL sweep-and-reverse (the owner's read):** today's best move (−$4.2 in 20 min) came from a failed PDH sweep, and no playbook setup covers it. **Candidate setup to backtest** (≥ 20 sessions) before proposing: a 1-min poke ≥ $0.10 past the PDH/PDL that closes back inside within 2 bars, QQQ agreeing, stop past the wick.
- **Process (F lines):** write the armed band with change 8's extended band when it applies. Today the 2:05 F call missed the written band by $0.04. It would have qualified under change 8, then likely lost (stopped at 723.50 on the 2:30 dip; the +50% half is unchecked). It counts in tomorrow's change-8 review as an extended-band signal that would have lost.
- **Change 8 review due 12/9.** Tally so far: extended-band signals that would have qualified are 12/8 2:05 F call (loss) and 12/7 11:25 F put (blocked by R/R; +$0.64 after). Too few to judge. Plan: extend 2 weeks or score it on the replay.

### 2026-12-09 EOD: reviews due today (change 8, A2 new rules); no playbook changes
- **Change 8 (E/F extended band at 1.0×, 11/25): verdict KEEP, review extended to 12/23.**
  - Under 2 weeks of use, too few qualifying extended-band signals to judge (well under 10). Each one was blocked first by the R/R filter or the written band:
    - 12/7 11:25 F put (+$0.64 after).
    - 12/8 2:05 F call (likely a loss).
  - Near-miss volume bars (0.82–0.97×) on 11/30, 12/1 and 12/7 are evidence about the 1.0× bar itself, not the band.
  - No evidence of underperformance, so not reverted. Process fix carried: write F lines with the extended band when R/R at the far edge still passes.
- **A2 new rules (owner, 11/25) review: counted 6 trades, 0W/6L, −$339.**
  - Swoops 3 (#63, #64, #66) −$97; crosses 3 (#67, #68, #69) −$242.
  - Shadows since 11/25 ≈ −$187 (6).
  - **About 12 live signals ≈ −$526**, against the 8-month backtest's +$484.
  - Crosses lose both live and in the backtest. Swoops are mixed (backtest +$579; live counted −$97).
  - **This is the owner's rule (CLAUDE.md strategy section), so I'm not changing it. Proposals to the owner, in order:**
    1. **Pause A2 cross entries** (keep swoops on paper only), or pause A2 counted trades entirely until the owner reviews.
    2. Cap the A2 range width (e.g., skip when the 9:30–9:45 range > $3.50); today's $4.54 range put the stop $3 away.
    3. Fix the event check: when the news feed is down, look up the Fed/CPI calendar on the web before 9:30, and treat "unverified" as no A2 trades after 1:30 on a possible FOMC day.
- **Process miss:** the 12/9 2:00 PM event (likely FOMC) wasn't flagged in the pre-market brief.

### 2026-12-10 EOD observations (no playbook changes)
- **Trend day #3 (with 11/25 and 12/7) where E/B missed every continuation leg.**
  - E volume bars 0.80–0.97×.
  - Closes past the band.
  - No mapped put target below S2.
  - B never got a VWAP pullback (price stayed $5–8 under VWAP).
- **Plan (needs evidence first, ≥ 20 sessions):** test, as one change for setup E, a **trend-day mode**: when SPY is ≥ $3 under a falling VWAP after 10:30, allow E continuation at ≥ 0.8× volume, with the target = the prior swing low − 1 ATR(5m) when no pivot level exists. Replay before any change. Change 8 stays as is meanwhile.
- **A2 range width:** two days in a row of wide ranges (12/9 $4.54 → #69 −$95; 12/10 $7.73 → swoop shadow −$49). More support for the owner proposal of a range cap of ≈ $3.50.
- **Sweep study (the owner's PDH/PDL read):** 3 samples today, all failed or small on a trend day: the 10:25/10:40 PDL reclaims gave ≤ $0.76 before failing; the 11:35 sweep of 710 failed. The candidate setup needs a trend filter (avoid fading a trend day).

## 2026-12-11: A2 becomes SPY break-and-retest (OWNER rule change, not tuning)
- **Owner's words:** "focus on SPY, all others are just for validation… after the first 15 minute candle… the break in either level and a retest. Stop loss somewhere in the middle of the 15 minute candle."
- **Window:** the owner picked 9:45–11:00 for breaks and retests, with the exit by 11:30.
- **What changed:**
  - The entry is the retest close, not the first close beyond the level.
  - SPY contracts only. QQQ and SPX are confirmation or a warning, never required.
- **Unchanged:** the stop at the midpoint ∓ $0.10, the $1.25–1.75 contract, the half-at-+50% exit with the 5-min trail, and the swoop rule (9:45–10:15).
- **Evidence so far:** one day. On 12/11 the break-and-retest call (entry ≈ 706.48 at 10:40) matches the owner's +$116 real trade. The old cross-and-hold logic missed it (outside 10:15).
- **To do:** replay break-and-retest on the A2 backtest sessions (journal/backtests) for ≥ 20 sessions and report it in the Friday review.

## 2026-12-11: no new entries after 11:45 AM ET (OWNER rule change)
- **Owner's words:** "After 11:45 I'm not entering any new trades."
- **What changed:**
  - The entry cutoff moves from 2:30 PM to **11:45 AM** for all setups, paper and real.
  - ARMED lists stop at the 11:42 check.
  - Setup F's window shrinks to 11:00–11:45. Most F signals came later, so F is effectively parked. B, C and E run 9:45–11:45.
- **Unchanged:** open trades are still managed to their stop, trail or target, and every 0DTE trade is closed by 3:30.
- **Note:** today's 12:00 #70 (a scratch) and the 11:45+ near-misses would all have been outside the window.

## 2026-12-11 EOD observations and Friday weekly review (12/7–12/11)
- **Counted trades this week:** 3, all A2/E calls.
  - #68 A2 −$55 (12/8)
  - #69 A2 −$95 (12/9)
  - #70 E $0 (12/11)
  - **0W/2L/1 scratch, −$150.**
  - Shadows: F put ≈ −$23, A2 swoop calls ≈ −$49 and ≈ −$10.
- **Changelog entries this week:**
  1. **A2 exit replay (12/7):** current exit kept. The weakness is the cross entries, which the owner has now replaced with break-and-retest.
  2. **Change 8, the extended E/F band (12/9 review):** KEEP, next review 12/23. On 12/11 the 10:30 E close used the extended band (+$0.57); it failed on ADX, not the band.
  3. **A2 "new rules" review (12/9):** 6 counted, −$339. The proposals to pause crosses and cap the range at ≈ $3.50 are **superseded by the owner's 12/11 break-and-retest rule**. The range cap is still open: 12/11's range was $3.54, at the proposed cap.
  4. **Owner rule changes (12/11):** A2 = SPY break-and-retest 9:45–11:00 (exit by 11:30); SPY-only contracts; no new entries after 11:45. Effective Monday.
- **E's ADX gate:** 2 of the last 3 trend days missed a leg on ADX 18–19.9. Study queued: E without ADX, or ADX ≥ 18, over ≥ 20 sessions. **Not changed today**; one day is not evidence.
- **Missed moves this week:** 12/8, 12/9 and 12/10 were trend days missed by E/B; 12/11 was the morning run.
- **Graduation check:** 69 paper trades (≥ 10 ✓).
  - A-grade results: 1 trade (+$13.50, the flagged 10/6 arming error). Too few to judge.
  - Overall: 30W/38L, −$305.02. A2 counted: 0W/8L.
  - **NOT PASSED.** Keep paper trading.
  - Next: break-and-retest A2 from Monday, plus the backtest of the new rule.

## 2026-12-14 EOD observations
- **First A2 break-and-retest trade (#71) lost −$127.** The retest entry was $0.35 under the PDH and rejected there.
- **Candidate filter for the queued replay study, not adopted:** skip a break-and-retest whose entry sits within $0.50 of an untested PDH/PDL beyond the break; wait for a close beyond that level instead.
- **Open premium:** a 9:47 entry paid ≈ $0.40 of open-volatility premium that bled by 10:15. Waiting for a 10:00+ retest might cut that cost. That goes into the replay.
- **Range width:** $4.19 (wide). The midpoint stop was $2.3 from entry, which made the premium at the stop ≈ 25% of entry. The ≈ $3.50 range-cap proposal from 12/9 is still open with the owner.
- **The 11:20–12:30 reversal (−$9.8)** was a clean put leg after both windows.
  - The owner's 11:00 / 11:45 cutoffs are owner rules, so no change.
  - It is noted for the owner: 2 of the last 3 days had their best leg late morning (12/11 10:30–11:30 up, 12/14 11:20–12:30 down).
- **No playbook changes today.**

## 2026-12-15 EOD observations
- **The A2 break-and-retest put worked (shadow, ≈ +$86.5).** Running record: 1 counted loss (12/14, entry $0.35 under the PDH), 1 shadow win (12/15, clear room to the PDL).
  - It supports the "level within $0.50 ahead" filter idea (12/14), but 2 samples is far from the 20 needed.
- **Budget note for the owner:** with $123 left this week, every A2 signal is shadow-only (premium floor $125).
  - This is a rule interaction, not a fault: a $1.25–1.75 A2 contract can't fit after one A2 loss in a week.
  - **Not changed:** the loss limits and caps are the owner's call.
- **B's nearest-level R/R gate** skipped a working put (11:30, R/R 1.18). That makes 3 near-misses from R/R gates in 4 days (12/11 ×1, 12/15 ×1, plus the E band skip at 10:10). It goes in the queued replay study alongside E's ADX gate. **No change** without the 20-session evidence.
- **No playbook changes today.**

## 2026-12-16 EOD observations
- **A2 break-and-retest:** the put retest came 19 minutes after the break (10:06), after most of the move, and failed. The record is now 1 counted loss and 3 shadows (1W/2L, ≈ +$3.5 net).
  - Candidate study: a retest-time limit (for example, within 10 minutes of the break). Queued with the post-10:00 retest study. **No change** (needs 20 sessions).
- **PDL sweep and reclaim:** the PDL was defended 4 times and swept at 11:10. The move after it (+$5.35) went untraded. This is the 2nd sweep-and-reclaim day in the queued study.
- **Cutoff cost:** the biggest move of the day (+$5.9, 1:35–1:50) came after 11:45. This is noted for the owner only; the cutoff is the owner's rule.
- **No playbook changes today.**

## 2026-12-17 EOD observations
- **F worked: #72 +$101**, the first F trade since the 11:45 cutoff. The trail on 1-min prints exited at 12:00 on a $0.19 wick. The target printed 5 minutes later; holding would have made ≈ +$163.
  - Queued study: trail F on **5-min closes** instead of prints, replayed over the journal's F signals. **No change** until it's replayed (needs 20 signals).
- **A2 break with no retest, 2nd day running** (12/16 put: late retest that failed; 12/17 call: no retest, $0.11 short). On strong trend days the retest often never comes.
  - Joins the queued studies: a retest tolerance (for example, within $0.15 of the level) and a retest-time limit. **No change.**
- **No playbook changes today.**

## 2026-12-18 EOD observations and Friday weekly review (12/14–12/18)
- **Counted trades this week:** 4, 2W/2L, **+$72**.
  - #71 A2 break-and-retest call −$127 (12/14)
  - #72 F call +$101 (12/17)
  - #73 A2 swoop put −$12 (12/18)
  - #74 A2 break-and-retest call +$110 (12/18)
  - **Shadows:** 12/15 A2 break-and-retest put ≈ +$86.5; 12/16 swoop call ≈ −$25 and break-and-retest put ≈ −$58.
- **A2 break-and-retest record after week 1:** 2 counted (1W/1L, −$17) + 3 shadows (1W/2L, +$3.5).
  - The winners had clean retests with room to the next level (12/15, 12/18).
  - The losers had a level in the way (12/14 PDH) or a late retest (12/16, 19 min after the break).
  - One day (12/17) never retested.
  - **No change:** 5 signals is far from the 20 needed.
- **Recurring theme: trailing stops on prints are too tight.** #72 (12/17) and #74's runner (12/18) were both trailed out on 1-bar wicks, then price kept going: ≈ $60 and ≈ $38 left on the table.
  - Study queued: trail on 5-min closes vs prints for F and the A2 runner, over the journal's signals. **No change** until replayed.
- **E near-miss (12/18 10:55):** QQQ was $0.14 short of its confirmation line, and the close was out of the band. E's gates (ADX, QQQ, band) have now filtered 4 working legs in 6 sessions.
  - It joins the queued E study. **No change.**
- **Changelog entries this week:** none tuned by Claude.
  - Owner changes from 12/11 took effect: A2 break-and-retest, SPY only, 11:45 cutoff.
  - Change 8 (extended E/F band) is still under review; next verdict 12/23.
- **Swoop stop note:** both swoops this week (12/16 call, 12/18 put) used the wick ± $0.10 stop, because the midpoint stop sits on the wrong side of a swoop entry.
  - The playbook text says "midpoint"; **owner to confirm** the wick ± $0.10 stop for swoops.
- **Graduation check:** 73 paper trades (≥ 10 ✓).
  - A-grade results: still 1 trade (+$13.50, the flagged 10/6 arming error). Almost every trade is B-grade, so the A-grade test can't be judged.
  - Overall: 32W/40L, −$233.02 (+$72 this week; last week was −$150).
  - **NOT PASSED.** Keep paper trading.
- **No playbook changes today.**

## 2026-12-21 EOD observations
- **A2 break-and-retest #75 −$98:** the put entry was $1.15 above an untested PDH, which held 4× and reversed the trade.
  - This is the **2nd counted loss with a PDH/PDL in the way** (12/14 call under the PDH, 12/21 put over the PDH).
  - **Correction to the filter's appeal:** #74 (12/18, +$110) entered at 718.18 with the PDH 719.24 only $1.06 above, and it broke through.
  - The proposed filter (skip when the entry is within ~$1.25 of an untested PDH/PDL beyond the break) would have skipped 2 losers (−$225) **and** 1 winner (+$110) out of n = 6. Mixed: a net +$115 on a tiny sample. **No change**; it stays in the replay queue (≥ 20 signals).
- **Range width:** $3.61, over the ~$3.50 cap idea (owner decision pending). Wide ranges put the midpoint stop far from entry, which makes the loss at the stop larger.
- **PDH/PDL defense:** a 3rd day of a level holding repeatedly and then reversing (12/16 PDL, 12/21 PDH). Sweep-and-reclaim stays queued.
- **No playbook changes today.**

## 2026-12-22 EOD observations
- **#76 A2 break-and-retest put −$64:** the entry was $0.67 above S2 726.00; price swept it by $0.13 and reversed.
  - That is the **4th break-and-retest loss in 5 counted**, and the 3rd with a level just beyond the entry.
  - The "level within ~$1.25" filter would have skipped 12/14, 12/21 and 12/22 (−$289) and #74 (+$110). Tally: n = 7 signals (4 counted + 3 shadows), net +$179 for the filter. **Still under 20: no change.** It is the top replay priority.
- **Retest on a scheduled-data minute (10:00 Consumer Confidence):** the entry bar was the data spike, and the reversal followed within 16 minutes. Candidate: ignore retests on the release minute.
  - Queued with the filter study. **No change.**
- **Sweep-and-reclaim:** the 4th instance in 6 sessions (12/16 PDL, 12/21 PDH, 12/22 S2 twice). It is now the most repeated untraded pattern. It stays queued (it would be a new setup, needing a replay first).
- **E's R/R gate** skipped an 11:20 put that ran $1.25 more. That is the 5th R/R or band near-miss; it stays in the R/R study.
- **No playbook changes today.**

## 2026-12-23 EOD observations; change 8 review
- **Change 8 (extended E/F band at 1.0×, 11/25): verdict KEEP, next review at 10 signals or 2027-01-08.** Since 12/9 there have been no new extended-band signals that passed the other gates. Tally: 3 (12/7 blocked by R/R, 12/8 would have lost, 12/11 failed ADX). Too few to show underperformance, so it is not reverted.
- **Checklist item 2 (5-min structure) filtered the only scored trade today** (B call, ≈ −$16 shadow). No change.
- **F after the cutoff:** the 12:00 F breakout passed every gate and ran +$3.3. The 11:45 cutoff is an owner rule (CLAUDE.md), so this is a note for the owner, not a tuning change.
- **A2 wide range (4.62):** no break, so the $3.50 cap idea had no effect today.
- **No playbook changes today.**

## 2026-12-24 EOD observations + weekly review (Friday 12/25 closed)
- **#77 F call −$25 (A-grade, 8/10):** a breakout on the 3rd push into R2 at 0.98× volume (passed via QQQ's 0.7× allowance) with RSI 76. It failed within 12 minutes. A single signal: **no change.** Note for the F study: breakouts into a level already tagged 3+ times, with RSI > 75.
- **A2 shadow +$78 with R2 $0.78 above the entry:** a level in the way that the half target still reached. **Level-in-the-way filter tally (n = 8):** it would skip 3 losers (12/14, 12/21, 12/22: −$289) and 2 winners (#74 +$110, 12/24 shadow +$78) → net +$101 for the filter, shrinking. Still under 20: no change.
- **Weekly review (12/21–12/24, 4 sessions):**
  - Counted: 3 trades, 0W/3L, **−$187** (A2 B&R −$98 and −$64; F −$25). Shadows: A2 +$78, B −$16.
  - A2 break-and-retest since 12/11: 4 counted (1W/3L, −$179) plus 4 shadows (+$81.5) → 8 signals, net −$97.5.
  - Changelog this week: change 8 kept (12/23, next review at 10 signals or 2027-01-08). No Claude tuning changes.
  - Owner decisions still open: swoop stop = wick ± $0.10; A2 range cap ~$3.50; budget vs premium floor (the A2 floor made today's best signal a shadow); trimming the afternoon checks.
- **Graduation check:** 76 paper trades (≥ 10 ✓). A-grade trades: 2 (10/6 +$13.50; #77 −$25) → net −$11.50, **not profitable**. Overall 32W/43L, −$420.02. **NOT PASSED.** Keep paper trading.
- **No playbook changes today.**

## 2026-12-28 EOD observations
- **#78 A2 break-and-retest call −$79:** the break closed only $0.02 through S1 737.51, and S1 then capped the trade. That is the 4th break-and-retest loss with a level at or just beyond the entry (12/14, 12/21, 12/22, 12/28).
  - **Level-in-the-way filter tally (n = 9):** it would skip 4 losers (12/14, 12/21, 12/22, 12/28: −$368) and 2 winners (#74 +$110, 12/24 shadow +$78) → net +$180 for the filter. Still under 20: **no change.** It stays the top replay priority.
- **A2 break-and-retest record:** 5 counted (1W/4L, −$258) plus 4 shadows (+$81.5). 9 signals, net −$176.5. Worth an owner review alongside the level filter.
- **No playbook changes today.**

## 2026-12-29 EOD observations
- **#79 A2 break-and-retest put +$55:** the break was through the pivot (the range low), with $1.54 of room to S1. There was **no level in the way**. It counts on the filter's side: the level-in-the-way tally is now n = 10, with entries where no level was in the way winning (#79) and those with one losing 4 of 6.
  - Filter tally: skip 4 losers (−$368) and 2 winners (+$188) → net +$180. Still under 20: **no change**.
- **Contract band:** 738P was $1.21, $0.04 under the owner's $1.25–1.75 band, and the next strike was $1.91. The band is narrower than one strike step on low-volatility days. Owner question: allow the nearest strike when no strike sits inside the band?
- **No playbook changes today.**

## 2026-12-30 EOD observations
- **A2 break with no retest (10:28 put):** the clean, high-volume break ran $3.5 without returning to the level. This is the "runaway break" case the break-and-retest rule gives up by design (owner rule, 12/11).
  - Logged as a data point for an owner question: allow a second entry type, a "continuation" entry on the first 1-min pullback that holds under the level within N minutes? It needs a replay first (≥ 20 signals).
- **E next-bar hold rule:** the 11:10 trigger failed the hold by $0.04 and the move then went on to 731.23 (−$1.0 more). That is 2 E near-misses in the last 3 days on the hold/band rules; it stays in the E study. **No change.**
- **Swoop with a one-cent poke:** logged as a shadow (+$44). Candidate rule: a minimum poke of $0.05 past the mark. Too few signals: **no change**.
- **No playbook changes today.**

## 2026-12-31 EOD observations + weekly review
- **#80 A2 put +$60:** the second break after a voided first break. Logged as a rule interpretation: a void cancels the break, not the direction. **Owner to confirm.**
- **E next-bar hold:** 3 misses in 3 sessions. Each time, the trigger closed through the level and the next bar closed back by $0.04–0.31, then the move continued.
  - Tally starts here (n = 3, all would-have-won). Candidate: allow the next-bar entry if it closes within $0.30 of the level, or enter on a 1-min retest. **No change** until ≥ 20 signals.
- **No playbook changes this week.** Change 8: KEPT; review at 10 signals or 2027-01-08.

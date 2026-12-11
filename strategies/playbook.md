# Trading Playbook

How TraderBot finds, scores, and manages trades. The risk and 0DTE rules in
`../CLAUDE.md` always come first: a perfect score never overrides a risk limit.
Everything here is analysis to support the owner's decisions, not investment
advice.

## 1. Daily routine (times ET)

| When | What |
|---|---|
| 8:30–9:25 | **Pre-market brief (SPY and QQQ):** overnight/pre-market move, news and sentiment, today's scheduled events (CPI, jobs, FOMC, Fed speakers, big earnings), key levels (below). Set a bias: bullish, bearish, or no bias. |
| 9:30–9:45 | **Watch only.** Mark the first 15-minute candle (high and low) for SPY and QQQ: the ORB range (setup A: break on high volume, then trade the flag break). No entries. |
| 9:45–11:45 | **Hunt (entry cutoff 11:45, owner 2026-12-11; was 2:30):** score setups with the confluence card. Only A-grade or B-grade setups get proposed. Checks every 15 minutes; each one replays and re-arms its triggers (section 10). |
| By 3:30 | **Flat:** every 0DTE position closed. |
| After close | **Journal:** log each trade, update running totals and the day-trade count. |

## 2. Key levels (mark before the open)

Mark these for **SPY and QQQ** (QQQ added 2026-10-27, owner request).

- Previous day high, low, close
- Pre-market high and low
- Opening range high and low (9:30–9:45)
- Classic pivot points: P, R1, S1 (`pivot_points` indicator, daily)
- 50-day and 20-day moving averages (daily)
- Round numbers (e.g. $760, $765, $770 on SPY)

Levels that stack within about $1 of each other count as one **strong level**.

## 3. Confluence score card

Score every setup before proposing it. A factor scores a point only if it
points the **same way** as the trade.

| # | Factor | How to check | Point if (bullish example; flip for bearish) |
|---|---|---|---|
| 1 | **VWAP** (required) | `vwap`, 5-min | Price holding above VWAP, VWAP sloping up |
| 2 | **Trend strength** (required) | `adx`, 5-min, period 14 | ADX above 20 (a trending day, not chop) |
| 3 | **EMA stack** | `ema` 9 and 21, 5-min | Price > 9 EMA > 21 EMA |
| 4 | **Candle structure** | 5-min bars | Higher highs and higher lows, plus a confirming candle |
| 5 | **Key level** | Section 2 | Breaking and holding above a level, or bouncing off support; not buying straight into resistance |
| 6 | **Volume** | 5-min bars | Breakout candle volume above the average of the prior 10 bars |
| 7 | **Momentum** | `rsi` 14 and `macd`, 5-min | RSI 50–70 (not overbought) and MACD above its signal line |
| 8 | **Higher timeframe** | 15-min / hourly trend, daily vs 50-day SMA | Bigger trend points the same way |
| 9 | **Market agreement** | QQQ (and IWM) vs their own VWAP | The rest of the market moves the same way |
| 10 | **News** | Sentiment, calendar | News supports the direction; no event due before exit that could flip it |

**Grades**
- **A (8–10 points):** propose the trade at normal size (5% default).
- **B (6–7 points):** propose only as a smaller trade, or wait for one more factor.
- **C (under 6), or either required factor missing:** no trade.

Show the filled score card in every trade proposal and copy it into the
journal entry.

## 4. Setups

**Active setups from 2026-11-25 (owner): A2 (primary), B, C, E, F.** A and D are retired (kept below for reference).

Setups A–C, E and F trade with the trend. Setup D trades the reversal after a
4-hour manipulation move, and only after the sweep, the reclaim, and a shift
in structure have all happened. Other "catch the reversal" trades are left out
on purpose: they lose more often, and 0DTE leaves no time to be wrong.

### A. ORB break, then flag break — RETIRED 2026-11-25 (owner)

Scrapped after 8 weeks: 0W/2L on A-grade trades, rarely fires, and trades the
same levels as A2. Kept below for reference only; do not score, arm or log it.

#### (retired) ORB break, then flag break (first 15-minute candle, 1-minute execution)

Owner's method (2026-10-27; switched to 1-minute bars the same day). Runs on
SPY and QQQ separately. The 15-minute candle only sets the levels; the break,
the flag and the entry are all read on **1-minute** bars. The ORB break
itself is **not** the entry; it only tells us which way to look.

1. **Mark the range:** the high and low of the **first 15-minute candle**
   (9:30–9:45). Fixed at 9:45.
2. **Watch for the break (9:45–11:00):** a **1-min** candle closes outside the
   range on **high volume**: at least **1.5×** the average of the prior 20
   one-minute bars. No entry on this bar.
3. **Wait for the flag:** after the break, price pauses for **3–10 one-minute
   bars** in a tight range or a small drift against the break (a **2-bar**
   flag also counts if both bars drift against the break; 2026-11-02), on lighter
   volume, and **stays outside the ORB range** (a 1-min close back inside the
   range cancels the setup for that side). Flag high/low = the high/low of
   those pause bars.
4. **Enter on the flag break:** a **1-min** close beyond the flag's high
   (long) or low (short), on volume above the flag bars' average, by
   **11:30**. Entry = that close. Skip it if the close is more than **$0.30**
   past the flag edge (no chase).
5. **Stop:** the other side of the flag ($0.10 beyond the flag low for a
   long, flag high for a short), never closer than **$0.30** to the entry.
6. **Target:** trail trigger at **+1.5R**, then the section 7 trailing exit
   (trail on 1-min closes for this setup). Reference target (owner-approved
   2026-11-02, replacing the flag break + 1× pole): the **next mapped level**
   beyond the entry; if none is mapped, the flag break + **2× the pole** (the
   pole is the move from the ORB edge to the flag's extreme). (10/27–10/30:
   the 1× pole gate passed no entries in 5 days.)
7. One long and one short setup per symbol per day. Reward/risk ≥ 1.5 to that
   reference target and a B or better on the score card, as for every setup.

### A2. Owner's ORB direct read (owner, 2026-11-13; PRIMARY setup from 2026-11-17)

> **CURRENT RULES: SPY break and retest (owner, 2026-12-11). These override
> steps 2, 5 and 6 below where they differ.**
> - **SPY only.** The trade is always a SPY 0DTE contract at $1.25–1.75.
>   QQQ and SPX are noted only as confirmation or a warning; they are never
>   required and never traded.
> - **Break:** after 9:45, a 1-min close beyond the 9:30–9:45 high (calls)
>   or low (puts).
> - **Retest = the entry:** after the break, price comes back to the broken
>   level, touching it or wicking through it, and a 1-min candle **closes
>   back beyond the level** in the break direction. Enter at that close.
>   - No retest, no trade.
>   - A 1-min close back past the midpoint stop before a retest voids it.
> - **Stop:** the range midpoint ∓ $0.10, unchanged ("somewhere in the
>   middle of the 15-minute candle").
> - **Window:** breaks and retests from 9:45 to **11:00**. One trade per
>   direction per day.
> - **Exit:** step 4 below (half at +50%, trail one 5-min bar), out by **11:30**.
> - **The swoop rule (step 2, third bullet) is unchanged.** Its window is
>   still 9:45–10:15.
> - **Example (12/11):**
>   - Range 702.65–706.19, midpoint 704.42.
>   - The 10:30 bar broke the high (close 706.76).
>   - The 10:35/10:40 bars retested: lows 705.53/705.95 wicked under 706.19,
>     and they closed back above it (706.48).
>   - Entry ≈ 706.48, stop 704.32. SPY ran to 711.43 by 11:30.
>   - This is the owner's own +$116 trade (711C, $0.84 → $2.00).
>

The owner's own way of trading the first 15-minute candle. From 2026-11-17 it
is the primary setup (owner: "focus on options trading and my rules"): checked
first at every morning check, before A–F. It is still logged as its own setup
next to A, so the two can be compared on the same days.

1. **Mark the range:** the high and low of 9:30–9:45 (the same as A), plus
   the **previous day's high and low** (the owner's green and red lines) as the
   next levels and targets. Contract cost **$1.25–1.75** (owner, 2026-11-25; was $0.75–1.25).
2. **Watch from 9:45 on 1-minute bars** (30-second bars for detail) and
   **enter when it crosses a mark and holds** after 9:45 (owner, 2026-11-13:
   "once it crosses the blue either way and holds after 9:45, I put in calls or
   puts"):
   - **Break of the high → calls**, at the first 1-min close above the high.
   - **Break of the low → puts**, at the first 1-min close below the low.
   - **Swoop and come back → the other way.** If price only pokes past a mark
     (no close beyond it, or a close beyond that is undone right away) and
     comes back, trade the other direction once it is back inside.
     **Owner's read (2026-11-25 chart, 30-second bars):** a thin wick through
     a mark right at/after 9:45 (no body close beyond it), then the **first
     closed candle after 9:45 closes the other way, between the two marks** →
     enter on that candle's close. 11/25 example: wick to 695.45 under the
     696.0 low, then the first closed candle after 9:45 was green inside the
     range → calls. The owner draws the marks on the 30-second chart, so they
     can differ by a few cents from the 1-min/5-min bars (11/25: 703.77 /
     696.08 vs 703.70 / 696.00).
   No waiting for an extra "hold" bar (that was the first draft's rule).
3. **Stop:** the **middle of the 9:30–9:45 range** ∓ $0.10 (calls: midpoint
   − $0.10; puts: midpoint + $0.10). Owner OK 2026-11-13. In the 23-session
   5-min re-run it went 9 W / 14 L, against 5 / 18 with a stop $0.10 past the
   broken mark.
4. **Exit (changed 2026-11-17 after the 9-month test; owner asked for it):** at **+50%** on the
   premium, **sell half**. Trail the stop on the other half **one 5-min bar behind**: the prior
   bar's low for calls / high for puts, never looser than entry. Out at the trail or **11:00 AM ET**.
   The stop is hit first → the whole contract is out at the midpoint stop.
   (Test `journal/backtests/2026-11-17-a2-exits-9mo.md`: 125 trades. This exit beat the old flat +50%
   in every period, −$83 vs −$725 over 9 months, and had the smallest drawdown. Holding everything to
   11:00 only won in the last 6 weeks.)
5. **Entry window:** 9:45–**10:15** (owner, 2026-11-25; was 10:30: late
   crosses lost to decay before +50% printed). One trade per day per
   direction (the first signal). Swoops are exempt from 0DTE checklist item 1
   (CLAUDE.md, 2026-11-25).
6. **SPX, SPY and QQQ combined (owner, 2026-11-17):** A2 is read on all three
   as **one signal**, because they move together and three trades the same
   way would be the same bet three times.
   - Mark the 9:30–9:45 range and the previous day's high/low on each.
   - **The trade is SPXW** (the owner's own instrument; a $1.25–1.75 0DTE
     contract) when SPX crosses a mark and holds. The stop is SPX's range
     midpoint ∓ 1.0 point (SPY's $0.10 × 10).
   - SPY and QQQ crossing the same way within a few minutes are logged as
     **confirmation** (noted, not required, until the journal shows whether
     waiting for it helps). If SPX hasn't crossed but SPY has, the trade is
     the SPY contract.
   - One A2 trade per day per direction across all three. SPX has no volume,
     so setup A (volume-based) stays on SPY/QQQ only.
7. **Open point:** "comes back" means a 1-min close back inside the range.
   A 1-min replay of 10/14–11/13 is queued (weekend of 11/14).
7. Real trades still need a B or better on the score card and the CLAUDE.md
   risk and 0DTE rules (premium cap, no entries before 9:45). During paper
   trading every A2 signal is logged with its result, graded or not, so its
   record can be compared with A's.

### B. VWAP Pullback (trend continuation)
- **Setup:** a clear trend (ADX above 20, EMAs stacked). Price pulls back to
  VWAP or the 9 EMA and holds: a candle wicks into it and closes back in the
  trend direction.
- **Entry:** above the high (calls) or below the low (puts) of that holding
  candle.
- **Invalidation:** a 5-min close on the wrong side of VWAP.
- **No close cap (2026-10-08):** the holding candle may close any distance
  past VWAP, as long as reward/risk is at least 1.5 **at its actual close**.
  The old "no more than VWAP + $0.15" cap rejected the strongest reclaim bars
  (10/6 10:35 and 10/7 11:15, which missed by $0.0075 and then hit its target).
  In the replay, removing the cap changed nothing; reward/risk does the
  filtering.
- **Best when:** it's the first or second pullback of the day. Later
  pullbacks fail more often.

### C. Key Level Break and Retest
- **Setup:** price breaks a strong level from section 2 (for example the
  previous day's high), comes back to test it, and the level holds as
  support (or resistance, for puts).
- **Entry:** on the confirming candle off the retest. The confirming candle's
  volume must be at least **1.0×** the prior 10-bar average.
- **Stop:** at least **$0.30 beyond the level**, or **$0.15 beyond the retest
  extreme**, whichever is farther. A stop inside normal noise is not a stop.
  (2026-10-02: a $0.10 buffer and 0.7× volume lost.)
- **Invalidation:** a 5-min close back through the stop level above.

### D. 4-Hour Manipulation (Power of 3) — RETIRED 2026-11-25 (owner)

Scrapped: in 8 weeks no D signal passed its volume and R/R gates. The 4-hour
phase may still be noted as context; do not score, arm or log D trades.

#### (retired) 4-Hour Manipulation (Power of 3)

Each 4-hour candle tends to move in three phases: **accumulation** (a range
near the open), **manipulation** (a fake push to one side that sweeps
liquidity), then **distribution** (the real move the other way). Wait for the
manipulation; trade the distribution.

- **4H candles (ET):** 8:00 AM–12:00 PM (includes pre-market) and
  12:00–4:00 PM, as Robinhood's `4hour` bars with extended bounds.
- **Manipulation:** price pushes away from the 4H open and **sweeps** a
  liquidity level: the prior 4H candle's high/low, the pre-market high/low,
  the previous day's high/low, or the opening range. Then it **fails**: a
  5-min candle closes back inside the level.
- **Entry (after all three):**
  1. Sweep of the level.
  2. 5-min close back through it (the reclaim).
  3. **Shift in structure:** after a sweep low, a 5-min close above the last
     lower high (bullish); after a sweep high, a close below the last higher
     low (bearish). Enter on that close or the first pullback that holds.
- **Never enter during the manipulation leg.** A push through a level with no
  reclaim is either a real breakout (setups A/C) or nothing yet.
- **Stop:** beyond the sweep extreme, plus about $0.10 on SPY.
- **Target:** the other side of the 4H range, or the next strong level.
  Reward/risk at least 1.5.
- **Level just ahead (owner-approved 2026-11-02):** if the next strong level
  is within **0.5R** of the entry, measure reward to the level **after** it,
  and enter only on a 5-min close through that first level (that close is the
  entry; the stop stays beyond the sweep extreme). (10/23: a D long skipped at
  0.4R to the PDL ran +$4.3 through it.)
- **Score it:** the sweep and reclaim count as the key-level factor. The VWAP
  requirement is met once price **reclaims VWAP** in the new direction; until
  then it is not an entry.
- **Best when:** the distribution direction matches the daily trend, and the
  sweep happens into a strong level (section 2).
- **Example (2026-09-29):** the 12–4 PM candle opened $763.25, swept below
  the morning 4H low ($762.57) to $762.35, reclaimed, and ran to $765.30. A
  clean bullish Power of 3. Entry on the structure shift (~$763.6, over the
  $763.56 lower high) with a stop at $762.25 gave only about 1.2:1 to the
  $765.30 high, so it would have been skipped under the 1.5 rule.

### E. Momentum Run (volume breakout)

For fast run-ups and run-downs that never pull back to VWAP. Catch the start
of the move, not the middle of it.

- **Trigger:** after 9:45, a 5-min candle **closes through** VWAP or a strong
  level (section 2) in the trend direction, with volume at least **1.0× the
  average of the prior 10 bars** (or at least **0.7×** when QQQ closes through
  its own 45-min range edge on the same bar), ADX at least 20 and rising, and
  QQQ moving the same way. (Lowered from 1.5× on 2026-10-08, owner-approved:
  the 9/29–10/6 replay went from −1.99R to +2.58R, and quiet trend days kept
  failing the 1.5× bar. See `journal/backtests/2026-10-06-rules-replay.md`.)
- **Entry:** the close of the **next** 5-min candle if it holds beyond the
  level, or the first pullback to the 9 EMA that holds, whichever comes first.
- **Don't chase:** skip it if price is already more than **$1.50** past the
  breakout level, or already at the next strong level.
- **Stop (swing stop, owner-approved 2026-11-02):** the farther of (a) the
  breakout candle's low (bullish) or high (bearish) plus $0.10 and (b) the
  last 5-min swing low/high before the trigger plus **$0.05**, but never
  closer than **$0.40** to the entry. Reward/risk and the trail are measured
  from this stop; size the fractional leg so risk stays within 5%. (10/30:
  the fixed $0.40 stop on #48 was hit by $0.07 just before a −$7 leg.)
- **Target:** the next strong level. Reward/risk at least 1.5, as always.
- **Example (2026-10-01):** the 1:20 PM candle closed back above the broken
  $762.2–762.7 zone and VWAP on about 2× volume, QQQ ripping. Entry ~$763.70,
  stop $762.45, but the next strong level ($764.7–765.1) was only ~1.2R away,
  so it would have been skipped; price stalled at $765.32, right at that level.

### F. Midday Squeeze Breakout

From the missed-move review (journal/missed-moves.md): 4 of 7 sessions had
this, each worth $2.70–4.60.

- **When:** 11:00–11:45 AM ET (owner's 11:45 entry cutoff, 2026-12-11; was 2:30 PM).
- **Squeeze:** SPY stays inside a range no wider than **$2.50** for at least
  **45 minutes** (tighter is better). Mark the range high and low.
- **Trigger:** a 5-min candle **closes outside** the range on at least **1.0×**
  the prior 10-bar average volume (or at least **0.7×** when QQQ breaks its
  own range on the same bar), with QQQ breaking the same way.
  (Lowered from 2× on 2026-10-02: that day's real breakdown ran $5.5 on
  1.5–1.6×. Lowered from 1.5× on 2026-10-08 with setup E.)
- **Entry:** on the trigger candle's close if it is within **$0.75** of the
  range edge; otherwise wait for the first pullback toward the edge that
  holds (do not chase).
- **Stop:** back inside the range: the range midpoint or the breakout
  candle's opposite end, whichever is closer, plus about $0.10.
- **Target:** the **measured move**: range edge + 2× the range height
  (bullish; minus for bearish). Take it earlier if price stalls at a strong
  level.
- **Examples:** 9/24 range $763.39–764.65 → target $767.17, reached $768.95.
  9/28 range $764.66–765.83 → target $768.17, reached $769.54. 9/29 range
  $762.35–763.56 → target $765.98, reached $765.30 (fell short; trail the
  stop under each higher low).
- **Speed:** these moves finish in 15–30 minutes. Each check reports the
  current range edges; in the real-money phase, price alerts sit on them.

## 5. No-trade filters

Skip the day or the setup if any of these apply:
- ADX under 20, or price crossing VWAP back and forth (chop).
- A major scheduled event before the planned exit time.
- SPY and QQQ disagree on direction.
- Two losing trades already today: done for the day.
- The trade would break any rule in `CLAUDE.md` (size, day-trade count, time
  window).
- Feeling the need to "make it back": no revenge trades.

## 6. Contract selection (0DTE)

- **Strike:** at the money or 1–2 strikes out of the money.
- **Spread:** bid-ask no wider than 10% of the option's price.
- **Liquidity:** open interest and volume in the thousands on SPY; skip thin
  strikes.
- **Budget reality:** with the premium capped at $25–50 (5–10% of $500), SPY
  0DTE contracts often have to be further out of the money, especially early
  in the day. Those win less often. Never buy a cheaper, farther strike just
  to fit the budget if it breaks the rules above; skip the trade instead.

## 7. Trade management

- **Stop on the option:** a broker stop order at about 40–50% below the entry
  price, placed right after the fill.
- **Invalidation stop:** if the underlying hits the setup's invalidation
  point first, close the trade even if the option stop hasn't triggered.
- **Time stop:** if the trade hasn't moved in your favor within 30 minutes,
  close it. Time decay is working against you.
- **Protecting profit** (stops only move up):
  - Option up 30%: raise the stop to break-even.
  - Option up 60%: raise the stop to lock in about +30%.
  - **Trailing exit (owner's method, 2026-10-21; replaces the fixed 1.5R /
    +50% sale of 2026-10-08):** do **not** sell at +1.5R on SPY. When SPY
    first reaches +1.5R, the stop jumps to **1.5R behind the best SPY price
    since entry** (break-even at the trigger; widened from 1R on 2026-11-02,
    owner-approved), then follows that best
    price up (longs) or down (shorts), never moving back. Exit when SPY
    trades through the trailing stop, or at the hard exit. Before +1.5R the
    normal stop and the 30-minute time stop apply. For a real option, keep a
    broker stop-limit on the option and raise it each time the SPY trail
    moves, as the owner did on 10/20 (770C bought ≈ $0.42, trailed out at
    $2.35, +$193, vs the bot's fixed exit +$44 on the same signal).
    Backtest (`../journal/backtests/2026-10-21-trailing-exit.md`): E lines
    +18.2R → +44.8R, VWAP-reclaim longs +14.9R → +20.0R, VWAP-reclaim
    shorts +6.8R → +10.1R, with the same win rates and both halves of the
    year better.
- **Hard exit:** closed by 3:30 PM ET, win or lose.

### Trend days: runner exit

From 2026-10-05: the owner's 774C went $0.28 → $0.50 (sold), back to $0.29
twice, then to $1.01 as SPY trended all day. A single fixed exit either takes
the small win or gets shaken out. On trend days, split the exit.

**Trend-day check (every check from 10:30 AM, report "trend day: yes/no"):**
all of these must be true.
1. No 5-min close on the wrong side of VWAP since 10:00, and VWAP sloping
   the trade's way.
2. Each pullback makes a higher low (longs) or lower high (shorts): at least
   two in a row.
3. Pullbacks come on below-average volume.
4. QQQ is on the same side of its own VWAP.
5. Price has cleared and held a key level (previous day's high/low, opening
   range, pivot).

If any is false, it's a normal or chop day: use the standard exits in this
section (first target, quick profit).

**Runner exit (trend day = yes):**
- **Size:** 2 contracts, but the **total** premium must still fit the cap
  (each ≤ $25 at the $25–50 cap). If 2 don't fit, take 1 and use the
  standard exit.
- **First half:** sell 1 contract at +50–80% (limit).
- **Runner:** move its stop to the entry price right away (it can no longer
  lose), then trail it on **SPY, not the option price**: exit when SPY closes
  a 5-min bar below the last higher low (longs) or above the last lower high
  (shorts), or on the wrong side of VWAP.
- **Re-entry:** if fully out and the day is still a trend day, a pullback to
  VWAP or a broken level that holds on a 5-min close is a new B/C entry
  (new plan, new score card).
- **Fractional:** the same idea: sell half at the first target, trail the
  rest on the SPY level, and exit by 3:45 PM.
- Time rules still win: no new 0DTE entries after 2:30, all closed by 3:30.

## 8. Weekly review

Every weekend, from `../journal/trades.md`:
- Win rate and average win vs average loss, per setup (A, B, C).
- Win rate by confluence grade: are A-grade trades actually better?
- Rule breaks: which rules were broken, and what they cost.
- Keep what works, cut what doesn't, and update this playbook.

### Ongoing tuning (owner's standing rule, 2026-11-02)

Claude keeps improving the playbook on its own, within the limits in
CLAUDE.md "Standing rules". Every change is logged in `changelog.md` with
the date, what changed, why, and the evidence. Each change is judged after
at least 10 signals or 2 weeks: keep it if it beats the old rule on the same
signals (replayed), revert it if not. The Friday review lists every change
made that week and its result so far.

## 9. Fractional share trades (dollar-based) — RETIRED

**Stopped by the owner on 2026-11-17: options only.** No fractional entries,
paper or real. The section is kept for the record only; past fractional
results stay in the journal (30 trades, +$6.17).

A second, lower-risk way to trade the same confluence signals: buy a dollar
amount of an ETF instead of an option. Moves are smaller than 0DTE, but so is
the risk, and there is no time decay.

### Instruments (all fractional-tradable on the Agentic account)

| Direction | Buy | Tracks |
|---|---|---|
| Bullish S&P 500 | **SPY** | S&P 500 |
| Bearish S&P 500 | **SH** | Inverse (−1x daily) S&P 500 |
| Bullish Nasdaq | **QQQ** | Nasdaq 100 |
| Bearish Nasdaq | **PSQ** | Inverse (−1x daily) Nasdaq 100 |

Fractional shares cannot be sold short, so bearish trades buy an inverse ETF.
Only 1x inverse funds: leveraged 2x/3x inverse funds decay and can move too
fast for alert-based stops.

### How fractional orders work here

- **Market orders only, regular hours only** (9:30 AM–4:00 PM ET). No limit,
  stop, or after-hours orders on fractional shares.
- **No broker stop order.** The stop is a Robinhood **price alert** at the
  stop level; when it fires, the position is sold at market. Real fills can
  land below the stop in a fast move.

### Sizing

- **Position size: at most 50% of the account** ($250 at $500).
- **Risk = position × distance to stop**, and must stay within 5% of the
  account ($25). With structure-based stops on SPY (usually 0.3–1% away), real
  risk is often $1–3 per trade.
- **Reward/risk at least 1.5:** the next key level must be at least 1.5× as
  far as the stop, or skip the trade.
- **Exit: the trailing exit** (section 7, 2026-10-21): at +1.5R the alert
  stop moves to 1.5R behind the best SPY price and follows it; out on the
  trail, or by 3:45 PM.

### Same-day only

The owner exits every candle trade by the end of the day: no overnight holds.

- **Candles:** 5-min for entries, 15-min for context. Hourly and daily charts
  set direction and key levels only.
- **Entries:** 9:45 AM–2:30 PM ET, same window as 0DTE.
- **Exit:** by **3:45 PM ET** at the latest (fractional orders only fill in
  regular hours, so leave room before the 4:00 close).
- **One approach per signal:** pick the better of the fractional or 0DTE
  version for each setup; do not take both on the same signal.
- **Stop level is set on SPY (or QQQ), not on the fund you hold.** For SH/PSQ,
  put the price alert on SPY/QQQ at the setup's stop and sell the inverse fund
  when it fires. Inverse-fund prices carry tracking noise that tripped two
  stops by a cent in week 1.
- **Stop:** the price alert, checked at every check-in; if the alert fires,
  sell at market right away.
- **Best days:** strong trend days (ADX over 25), where a candle move has room
  to run before the close.

### Candle patterns

A pattern only counts **at a key level (section 2)** and **after the next
candle confirms it** (trades through the pattern's high for bullish, low for
bearish). A pattern in the middle of nowhere is noise.

| Bullish (buy SPY/QQQ) | Bearish (buy SH/PSQ) | What it shows |
|---|---|---|
| Hammer | Shooting star | Long wick rejects a level; body closes away from it |
| Bullish engulfing | Bearish engulfing | Second candle's body swallows the first: control flips |
| Morning star | Evening star | Three-candle turn: push, pause (small body), reversal |
| Bull flag breakout | Bear flag breakdown | Sharp move, tight pullback, break in the trend direction |
| Inside-bar breakout up | Inside-bar breakdown | Tight candle inside the prior one, then a break out of it |

- **Stop:** just beyond the pattern's extreme (below a hammer's low, above a
  shooting star's high), plus a small buffer (about $0.10 on SPY).
- **Target:** the next strong key level, or trail the stop under each new
  higher low (bullish) / above each lower high (bearish). Stops only move in
  the trade's favor.
- **Score it:** the pattern must still pass the confluence card (section 3).
  It counts as the "candle structure" factor; the other factors still apply.

### Paper trading

During the paper phase, log fractional setups next to options setups with the
instrument, dollar amount, entry, alert-stop, target, and result, so the two
approaches can be compared.

## 10. Armed triggers (catching moves between checks)

Most missed moves (see `../journal/missed-moves.md`) fired between check-ins
and were already too far to chase by the next check. The fix: every check
**arms** its triggers in writing before they happen, and the next check
**replays** the bars to see whether one fired.

### Arming (every check, 9:45–11:42 AM ET; owner's 11:45 entry cutoff, 2026-12-11)

End each check with an **Armed** list, at most 3 lines, each a complete plan.
**Volume bar on E and F lines = the setup's own bar (1.0×, or 0.7× with the QQQ
range break), not 1.5×** (1.5× is only the retired ORB watch). Corrected
2026-11-25 after armed lines drifted to 1.5×.

`ARMED <setup> <long/short>: trigger = 5-min close <above/below> $X on ≥ N× the prior 10-bar volume [+ QQQ condition]; entry = trigger close; stop = $S; target = $T; valid until HH:MM`

- **QQQ condition (default):** QQQ is on the same side of **its own VWAP** as
  the trade (above for longs, below for shorts), matching score-card factor 9.
  Do not require QQQ to break its own range or high unless the setup says so
  (setup F). (2026-10-05: requiring QQQ above its own OR high blocked the
  10:05 ORB long that the owner traded for +$22 / +79%.)

- Only arm what the current score card would grade A or B if the trigger
  fires (the trigger supplies the candle and, for E and F, the volume factor).
- Reward/risk must be at least 1.5 at the trigger price, or don't arm it.
- **Close bands** (widened 2026-10-20, owner-approved): E and F lines fire on
  a close from the level up to **$0.30** past it; C lines keep **$0.10**.
  The 2026-10-08 replay (6 days) favored $0.10, but the 198-session backtest
  (`../journal/backtests/2026-10-20-bar-range-cap.md`) gave +18.2R at $0.30
  vs +10.8R at $0.10, positive in both halves of the year, and trend days
  (10/14, 10/16) kept closing past the $0.10 band.
  **Extended band (owner-approved 2026-11-02):** an E or F close from $0.31
  up to **$0.75** past the level also fires when the trigger bar's volume is
  at least **1.0×** (lowered from 1.2× on 2026-11-25, change 8; see
  `../journal/backtests/2026-11-25-e-trend-gates.md`) the prior 10-bar average **and** QQQ closes through its
  own matching level on the same bar (no 0.7× allowance here). This matches
  setup F's $0.75 entry rule. A close past the band is still a miss. B (VWAP pullback) lines have **no** close cap; instead, write
  the line so that it fires only if reward/risk at the actual close is ≥ 1.5.
- **Stops on E and F lines:** the swing stop from setup E (2026-11-02):
  farther of the breakout bar's far end + $0.10 and the last 5-min swing +
  $0.05, at least $0.40 from entry. F keeps its own stop rule but never
  closer than $0.40.
- **Trigger-bar range:** E and F lines skip a trigger bar whose high–low range
  is over **$1.00** (no chasing big bars). Kept on 2026-10-20: in the same
  backtest every higher cap lowered the result (no cap: the extra big-bar
  trades won 5 of 22, −9.5R).
- **Trail trigger on every line:** +1.5R on SPY, written as a price. Reaching
  it starts the trailing exit (section 7); it is not a sale.
- Valid until: the next check, or 11:45 AM, whichever is sooner. A check
  re-arms or drops each line.

### ORB flag lines (setup A, from 2026-10-27; 1-minute bars) — RETIRED with setup A, 2026-11-25

Each check replays **1-minute** bars (`get_equity_historicals`
interval=minute) for setup A and tracks it for SPY and QQQ in stages:

- **Before the break:** `WATCH ORB <SPY|QQQ>: break = 1-min close above $H / below $L (the 9:30–9:45 high/low) on ≥ 1.5× the prior 20-bar volume, by 11:00` (no entry; it starts the flag watch).
- **After the break:** find the flag (3–10 one-minute bars outside the range, or 2 counter-drift bars), then `ARMED ORB-FLAG <SPY|QQQ> <long/short>: trigger = 1-min close $0.01–0.30 beyond the flag high/low $F on volume above the flag bars' average, by 11:30; entry = trigger close; stop = other side of the flag ∓ $0.10 (≥ $0.30); trail trigger = entry ± 1.5R; cancel if a 1-min bar closes back inside the ORB range`.

Because the whole sequence can happen between two checks, the replay walks
the 1-minute bars in order (break → flag → flag break → stop/trail) and logs
the first complete sequence exactly as written, no partial credit.

### SPY and QQQ together (from 2026-10-27)

**From 2026-11-25 (owner): no QQQ contracts.** QQQ is scored and armed only as
confirmation for SPX/SPY signals; the rules below apply to SPY/SPX trades.

- Every check scores and arms **both** SPY and QQQ (at most 3 lines each).
- **One trade per direction, per setup:** SPY and QQQ move together, so the
  same setup firing the same way on both is the same bet twice. If both fire
  the same setup the same way, take the one with the higher score (a tie goes
  to the one that fired first). Opposite directions are allowed.
- **Different setups may both trade (owner-approved 2026-11-02):** a second
  symbol may open in the same direction when it comes from a **different
  setup** (e.g. QQQ ORB flag while SPY holds an E long), as long as the
  CLAUDE.md caps hold: at most 3 open positions and 20% total open risk per
  (options only since 2026-11-17). (10/27: the
  rule blocked a QQQ ORB-flag winner, +0.74R shadow.)
- QQQ options: QQQ has daily expirations; same section 6 rules (at the money
  or 1–2 strikes out, premium ≤ $100; A2 $1.25–1.75). Not traded from 2026-11-25.
- The scoreboard tracks SPY and QQQ separately (options only from
  2026-11-17; the fractional track is closed).

### Standing line: VWAP reclaim call (owner request, 2026-10-15)

On 10/15 SPY flushed to $764.44, reclaimed VWAP on the 10:00 bar and ran
+$6.6 to $771.07 by 11:15. No call line was armed, because the morning bias was
bearish and setup B needs an existing trend. From now on, **whenever SPY is
below VWAP after making a new day low (9:45 AM–2:15 PM), every check also
arms this call line**, whatever the bias:

`ARMED VWAP reclaim long: (1) a 5-min close above VWAP + $0.10 with QQQ also closing above its own VWAP, then (2) the first later bar (within 30 min) whose low holds at or above VWAP − $0.05 and closes green; entry = bar (2)'s close; stop = bar (2)'s low − $0.10; trail trigger = entry + 1.5R, then the section 7 trailing exit; valid until the next check`

- Bar (1) is the reclaim and is **not** the entry. It is usually a big bar
  (10/15: $1.82 range), which breaks the $1.00 no-chase limit, and it comes
  right after VWAP chop, which fails 0DTE checklist item 1. Bar (2) is the
  first higher low that holds VWAP: the checklist's "VWAP pullback that holds".
- Volume: bar (1) ≥ 1.0× the prior 10-bar average (or ≥ 0.7× with QQQ
  reclaiming its VWAP in the same bar). Bar (2) has no volume rule.
- Room: at least 1.5R to the next key level above, as usual.
- Contract: the nearest 0DTE call with a premium of $100 or less (usually 2–3
  strikes out of the money). The risk rules do not change.
- The mirror (a put after a new day high and a VWAP loss) is armed the same way.
- 10/15 replay: bar (1) 10:00 (close $766.92, 366k ≈ 0.9× with QQQ reclaiming
  its VWAP); bar (2) 10:05 (low $766.80, close $767.32). Stop $766.70,
  target $768.25, hit on the 10:35 bar; the stop was never touched. The 769C
  was ≈ $1.03 at entry and ≈ $1.20 at the SPY target: **+$17 on the standard
  exit**. Holding into 11:15 ($2.64) would have made about +$160; that is
  the trend-day runner question (section 7), not a different entry.

### Replaying (start of every check)

1. Pull the 5-min bars since the last check.
2. For each armed line, find the **first** bar that meets the trigger exactly
   as written. No rewording after the fact, and no partial credit (1.4× is
   not 1.5×).
3. If one fired, log the paper trade **as of that bar's close**: SPY entry =
   that close; option entry = the option's 5-min bar close at the same time
   (from option historicals) plus half the current bid-ask spread; fractional
   entry = SH/PSQ/SPY/QQQ 5-min close at the same time.
4. Then play the trade forward bar by bar: stop, target, invalidation, and
   time stop, as in section 7. If both the stop and the target sit inside one
   bar, count the **stop** (worst case).
5. Mark it `(armed, replayed)` in the journal, so replayed trades can be
   compared with trades taken live at a check.

### Real-money phase

Each armed line becomes a Robinhood price alert at the trigger level, so the
owner is pinged the moment it fires. Entries still need the owner's OK and a
fresh preview (CLAUDE.md rule 4).

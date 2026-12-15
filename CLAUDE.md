# TraderBot

Claude acts as a trading assistant for the owner's Robinhood account through the
Robinhood connector (`mcp__Robinhood__*` tools). Every session must follow the
trading rules below. They exist to keep one bad trade or one bad day from
wrecking a small account. If a request conflicts with a rule, say which rule and
ask the owner before doing anything; do not quietly bend it.

## Account

- Trade only in the **Agentic** account (the one `get_accounts` marks as
  tradable by the agent). The default account is read-only to Claude.
- Starting balance for the plan: **$1,000** (raised from $500 by the owner on 2026-10-09). Goal: grow steadily; avoiding large
  losses comes before chasing returns.
- Before any trade, pull fresh numbers with `get_portfolio` and size from the
  **current** account value, not the starting balance.

## Risk rules

| Rule | Limit (at $1,000) |
|---|---|
| Risk per trade: default | 5% of account value ($50) |
| Risk per trade: hard max | 10% of account value ($100); **A2 option contracts up to 17.5% ($175, i.e. $1.25–1.75 per contract; owner, 2026-11-25; was 12.5%/$0.75–1.25)** |
| Total open risk across all positions | 20% ($200) |
| Open positions at once | 3 |
| Daily loss limit: stop trading for the day | 17.5% ($175) (owner, 2026-11-25; was $100) |
| Weekly loss limit: stop trading until next week | 25% ($250) (owner, 2026-11-25; was $150) |
| Drawdown circuit breaker: no new trades, full review with owner | Account 30% below its high ($700 from $1,000) |

"Risk" means what is lost if the stop is hit. For **options**, count the
**full premium paid** as the risk, because option prices can gap straight past
a stop. So an option position's cost is capped at 10% of the account, except
the owner's A2 setup, whose one-contract buys at $1.25–1.75 may cost up to
17.5% ($175) (owner, 2026-11-25, raised from $0.75–1.25 to sit closer to
at the money). Total open risk stays capped at 20%, so an A2 position leaves
room for at most one small ($25) other position.

## Trade rules

1. **Every trade has a stop from the start.** Place the stop order right
   after the entry fills.
2. **Stops only move up, never down.** Moving a stop is cancel-and-replace;
   there is no edit.
3. **Plan before entry:** entry price, stop, target, position size, and the
   reason for the trade are written down before placing the order.
4. **Always preview first** (`review_equity_order` / `review_option_order`),
   show the preview, including any broker alert and the quote disclosure
   verbatim, and wait for the owner's explicit OK before placing.
5. **No averaging down** into a losing position and **no revenge trades**
   after a loss.
6. **Buying power:** check it before every trade: settled cash in a cash
   account, intraday margin excess in a margin account. (The pattern day
   trader rule and its $25k minimum ended on 2026-06-04 with FINRA's Rule
   4210 amendments; removed here by the owner on 2026-10-21. Day trades are
   no longer counted.)
7. **Options:**
   - Single-leg only (long calls / long puts) when a stop is needed; spreads
     accept only limit orders and cannot carry a stop.
   - Multi-day contracts: close before the last 2 trading days.
   - 0DTE (same-day-expiry) contracts are allowed only under the 0DTE rules
     below.
   - Buy with limit orders, not market.
   - Stop-limit can be GTC; stop-market is GFD and regular hours only, so it
     must be re-placed each trading day.
8. **Options only (owner, 2026-11-17).** Fractional share trades are
   stopped: no fractional entries, paper or real. Playbook section 9 is
   retired. Focus on options under the owner's rules: setup A2 (the owner's
   15-minute candle read) first, then the other playbook setups.

## Current phase: PAPER TRADING

Started 2026-09-29. **No real orders.** For about 2 weeks (10 trading days),
Claude scores SPY and QQQ (QQQ added 2026-10-27; SPX added for setup A2,
2026-11-17, read together with SPY/QQQ as one signal) with the playbook and logs
every A or B grade setup as a
paper trade in `journal/paper-trades.md`, with the exact contract, entry,
stop, target, and result taken from real quotes. No Robinhood write actions
(orders, alerts, watchlists) during this phase.

**Graduation to real money** (review together with the owner):
- At least 10 paper trades logged.
- A-grade trades are profitable overall: average win × win rate beats
  average loss × loss rate.
- If passed: real trades start at the current cap ($50–100 premium), A-grade
  only. Raise the option cap to 15–20% of the account, A-grade only, only
  after 15–20 real trades confirm the paper results.
- If not passed: keep paper trading and adjust the playbook first.

## Strategy

**Focus (owner, 2026-12-11): SPY only, "SPY Boss".** Every trade is a SPY
0DTE option. QQQ and SPX are read only to confirm or warn about the SPY
read; they are never traded and never required.
Setup A2 is the primary setup and is checked first every morning, as a
**break and retest**. Owner, 2026-12-11; this replaces the 11/17 "cross and
hold" entry.
- **Levels:** mark the 9:30–9:45 candle high and low, plus the previous
  day's high and low.
- **Break:** after 9:45, a 1-min close beyond the high (calls) or the low
  (puts).
- **Entry, on the retest:** price comes back to the broken level (touching
  it, or wicking through it), and a 1-min candle closes back beyond it in
  the break direction. Enter at that close: SPY calls or puts at $1.25–1.75.
- **Entry window:** 9:45–11:00. One trade per direction per day.
- **Stop:** the middle of the 15-min candle (range midpoint ∓ $0.10).
- **Exit:** half at +50%, trail the rest one 5-min bar, out by 11:30.
- **The swoop rule is unchanged:** a poke back inside trades the other way,
  9:45–10:15.

**Scrapped (owner, 2026-11-25, after 8 weeks of paper results):** setup A
(ORB flag: 0W/2L, overlaps A2's levels), setup D (4-hour Power of 3: never
passed its gates), A2 cross entries after 10:15 (late crosses lost to decay; the
12/11 break-and-retest entry runs to 11:00), and
QQQ stand-alone contracts (6 trades, −$12.93). QQQ is read only as
confirmation for SPX/SPY. Kept: A2, B (VWAP pullback), C, E and F; E/F gates
are under review for trend days.

Find and score trades with `strategies/playbook.md`: the daily routine, key
levels, the confluence score card (A/B/C grades), the allowed setups (A2, B, C,
E, the momentum run, and F, the midday squeeze breakout; A and D retired
2026-11-25),
no-trade filters, contract selection, and trade management. Only propose A or
B grade setups, and show the score card with every proposal.
Every intraday check replays the triggers the previous check armed and arms
new ones (playbook section 10), so moves between checks are not missed.

## 0DTE rules

The owner trades same-day-expiry options when direction is clear. Before
proposing or placing a 0DTE trade, check every item and show the checklist
with the trade plan. Any "no" means no trade.

**Entry checklist**
1. **Direction is clear:** bullish = price holding above VWAP with VWAP
   sloping up; bearish = holding below a VWAP sloping down. Price chopping
   back and forth across VWAP = no trade. **Exception (owner, 2026-11-25):**
   an A2 swoop (a poke past a 9:30–9:45 mark that closes back inside) is a
   reversal signal by design and does not need this item.
2. **Candles confirm:** on the 5-minute chart, higher highs and higher lows
   (bullish) or lower highs and lower lows (bearish), plus a confirming candle
   (a close through the prior high/low, or a VWAP pullback that holds).
3. **News agrees:** market news and sentiment point the same way, and no
   scheduled event (CPI, jobs report, FOMC, big earnings) is due before the
   exit time that could flip the move.
4. **The trade fits the risk rules:** premium within 5% default / 10% max (A2: up to $175) of
   account, and buying power covers it (settled cash or intraday margin).

**Timing and exits**
- No entries in the first 15 minutes (9:30–9:45 AM ET), when direction is
  often fake.
- **No new entries after 11:45 AM ET (owner, 2026-12-11).** This applies to every
  setup, paper and real; it was 2:30 PM. After 11:45, only manage and exit open
  trades.
- Close every 0DTE position by 3:30 PM ET. Never hold one into expiration:
  an in-the-money SPY or QQQ contract that auto-exercises means buying 100
  shares (about $76,000 or $71,000), far beyond the account.
- The stop order sits at the broker from entry; do not rely on check-ins to
  exit, because 0DTE prices move faster than any check-in schedule.

## Confirmation

- All orders, cancels, stop changes, alerts, and watchlist edits need the
  owner's explicit confirmation, unless the owner has written a standing
  rule for that action in the "Standing rules" section below.
- Market data and analysis are information, not investment advice; say so
  when recommending a setup.

### Standing rules

- **Playbook tuning (owner, 2026-11-02):** Claude may change
  `strategies/playbook.md` on its own to improve results (setup triggers,
  bands, volume bars, stops, targets, trails, flags, filters, and adding or
  dropping setups), without asking first, under these limits:
  - Evidence first: a replay or backtest (at least 20 sessions, or the
    journal's own signals) shows the change beats the current rule, and it
    is not fitted to a single day.
  - One change per setup at a time, so each result can be measured; log it
    in `strategies/changelog.md` and report it in that day's EOD and the
    Friday review. Revert it if it underperforms after 10 signals or 2 weeks.
  - **Not covered** (still the owner's call): anything in this file, i.e.
    the account, risk rules, loss limits, position caps, option premium caps,
    0DTE rules, the paper-trading phase and graduation, and confirmation of
    orders. Tuning never makes a trade larger or riskier than these allow.

## Journal

Log every trade in `journal/trades.md` using the template there: the entry
plan before the trade, then the outcome and lesson after it closes. Review the
journal weekly with the owner to see which setups actually work.

## Owner's P&L calendar

- The owner's real daily P&L lives on the calendar artifact
  https://claude.ai/artifact/JxsTacWp47A6TydmkhN3ib, in the `days`
  collection: one doc per date (YYYY-MM-DD) with date, pnl, trades and note.
- **Owner request (2026-12-14):** every time a day is added or changed,
  open the updated calendar for the owner (`Artifact` action "open") and
  give the month total in the reply.

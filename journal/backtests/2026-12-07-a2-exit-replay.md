# A2 exit replay: 8 months, 5-min SPY, modeled 0DTE contract (proposed 12/2, run 12/7)

Script: `a2_exit2.py`. Signals and option model are the same as `a2_v2.py` variant 5 (new rules: $1.25–1.75, entries by 10:15, cross + swoop). There are 173 sessions, 2026-03-23 to 11-25, and 119 trades. Only the exit changes.

| Exit | Win | Total | Max DD | Without top 3 | 1st half | 2nd half | Crosses | Swoops |
|---|---|---|---|---|---|---|---|---|
| **D: current** (half +50%, stop → entry, trail 1 bar, out 11:00) | 46% | **+$484** | **−$379** | −$196 | +$194 | +$290 | −$95 | +$579 |
| E: first scale at +30% | 51% | −$54 | −$722 | −$665 | −$401 | +$347 | −$211 | +$156 |
| F: stop → entry at +25% | 36% | +$257 | −$680 | −$424 | −$69 | +$325 | **+$94** | +$163 |
| G: out 11:30 if green at 11:00 | 43% | +$296 | −$491 | −$385 | +$128 | +$168 | −$111 | +$407 |
| H: no stop → entry after the half | 46% | +$470 | −$379 | −$211 | +$180 | +$290 | −$95 | +$565 |
| I: E + G | 51% | −$78 | −$730 | −$688 | −$379 | +$301 | −$204 | +$126 |

## Findings
1. **The current exit is the best of the six.**
   - It has the highest total and the smallest drawdown, and it is best or tied in both halves of the sample.
   - None of the three proposals beats it overall:
     - a +30% scale: −$538 vs the current exit;
     - stop to entry at +25%: −$227;
     - a later time stop: −$188.
   - A quicker first scale raises the win rate (51%) but caps the winners that pay for the losers.
2. **Recent live misses don't generalize.** The 12/2 and 12/3 misses (no +50%; the move came after 11:00) and the 12/4 runner stop are real, but each is a single day. Over 8 months, the later time stop gives back more on the days it holds losers than it makes on the days it catches late moves.
3. **Dropping stop-to-entry after the half (H)** is nearly identical to the current exit (−$14), so there's no case for changing it.
4. **Crosses only:** stop-to-entry at +25% (F) turns crosses from −$95 to +$94, but it cuts swoops from +$579 to +$163. Splitting the exit by signal type would be fitted to this sample. It's noted as a hypothesis only, not proposed.

**Verdict:** keep the A2 exit as is. The weakness is in **cross entries** (−$95 here, −$531 with crosses alone in the 11/25 test), not in the exit. That supports the open swoops-only proposal more than any exit change.

**Limits:** these are model prices (Black-Scholes on realized vol) and 5-min bars. Live A2 uses 1-min bars, and the 11/26–12/7 sessions aren't in the data file. Compare the rows against each other, not as dollar forecasts.

# GB Power Analyst: 12-week course

**Goal:** by the end of March 2027, be able to explain, predict and defend GB power prices well enough to interview for an analyst role in power trading, battery optimisation or market risk.

## How every week works

| Day | What | Time |
|---|---|---|
| Every day | `python review.py` (vocab quiz) | 2 min |
| Monday | Price call for the week in the README | 10 min |
| Tue to Thu | Lessons and one build task, set by the daily check-in | 30 to 45 min a day |
| Friday | Weekly exam, then weekly report | 20 min + 30 min |

## Rules

1. **Minimum day: 10 minutes.** The vocab quiz plus one line in the README. A short day counts. A zero day doesn't.
2. **Pass mark: 70%.** Fail an exam and you resit it on Monday with new questions. A fail isn't a stop, it shows what to revisit.
3. **Never do double to catch up.** If a week goes badly, the whole course moves back a week. You get two moves before the March finish date changes.
4. **New ideas go under "Later"** in the README, not into this week.

## The course

### Week 0: Christmas (24 Dec to 3 Jan), light
- Write why your 22 Dec call was wrong
- Vocab quiz most days. Nothing else is required.

### Module 1: How a power price is set
| Week | Dates | Topic | Build | Exam |
|---|---|---|---|---|
| 1 | 4 to 8 Jan | Merit order and marginal cost with live gas and carbon prices | Gas plant cost line on the price chart | Exam 1 |
| 2 | 11 to 15 Jan | Wind, solar and residual demand | `fetch_wind.py`; residual demand vs price | Exam 2 |
| 3 | 18 to 22 Jan | The gas market: NBP, TTF, LNG, Norway, storage, carbon | First weekly gas note | **Module 1 exam (spoken):** explain any day's high and low in 60 seconds |

**Direction check (Fri 22 Jan):** after the Module 1 exam, decide in one go: carry on with power, or move to gas or crude for Modules 2 to 4. No re-deciding before or after this date.

### Module 2: How the market runs
| Week | Dates | Topic | Build | Exam |
|---|---|---|---|---|
| 4 | 25 to 29 Jan | Forwards, day-ahead, intraday, gate closure, baseload and peak | Baseload and peak prices from your data | Exam 4 |
| 5 | 1 to 5 Feb | Balancing Mechanism, system price, imbalance, long and short | System price vs market index price | Exam 5 |
| 6 | 8 to 12 Feb | Interconnectors, constraints, curtailment, negative prices, CfDs | Interconnector flows | **Module 2 exam (spoken):** follow one MWh from forward sale to imbalance settlement |

### Module 3: Predict and be scored
| Week | Dates | Topic | Build | Exam |
|---|---|---|---|---|
| 7 | 15 to 19 Feb | Baselines and forecast error | "Same as yesterday" baseline and a scorecard | Exam 7 |
| 8 | 22 to 26 Feb | A simple price model and backtesting | Model on residual demand and gas | Exam 8 |
| 9 | 1 to 5 Mar | Overfitting, bias, where models fail | Interactive dashboard (your reward) | **Module 3 exam:** defend your model's results to a sceptic |

### Module 4: Think like a desk, and get hired
| Week | Dates | Topic | Build | Exam |
|---|---|---|---|---|
| 10 | 8 to 12 Mar | Batteries: revenue streams, cycling, arbitrage | Battery backtest on your price data | Exam 10 |
| 11 | 15 to 19 Mar | P&L explain, hedging a wind farm, capture price, PPAs, VaR | CV rewritten around this project | Exam 11 |
| 12 | 22 to 26 Mar | Final review | Applications sent | **Final exam:** mock interview, technical questions plus a case |

Also running through the course: one conversation with someone in energy by 29 Jan, then two a month.

## Progress

| Exam | Date | Score | Pass? |
|---|---|---|---|
| Exam 0 (baseline) | 24 Dec | 2.5/5| |

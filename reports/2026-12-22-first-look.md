# First look: GB power price vs demand

**Period:** 15 to 21 December 2026 | **Written:** 22 December 2026

![GB price vs demand](2026-12-22-price-vs-demand.png)

## Key takeaways

1. **Price and demand are clearly related, but demand is only part of the story.** The correlation across the week is 0.60.
2. **Some days track much more closely than others.** The daily correlation ranges from 0.55 on Monday 21 December to 0.95 on Saturday 19 December.
3. **Demand follows a regular daily pattern.** It peaks between 17:00 and 18:00 and is lowest between 04:00 and 05:30.

| Day | Price/demand correlation | Demand peak | Demand low |
|---|---|---|---|
| Tue 15 Dec | 0.61 | 17:00 | 04:30 |
| Wed 16 Dec | 0.80 | 17:30 | 04:30 |
| Thu 17 Dec | 0.78 | 17:00 | 05:00 |
| Fri 18 Dec | 0.69 | 17:00 | 05:00 |
| Sat 19 Dec | 0.95 | 18:00 | 05:30 |
| Sun 20 Dec | 0.85 | 17:00 | 05:30 |
| Mon 21 Dec | 0.55 | 17:00 | 04:00 |

## What demand does not explain

- **The highest demand did not bring the highest price.** Demand reached 41.0 GW on Monday 21 December, when the price was £143/MWh. On Saturday 19 December the price hit £214/MWh with demand at only 36.8 GW.
- **Similar overnight demand gave very different prices.** At its lowest point on Saturday, demand was 20.8 GW and the price was £51/MWh. On Sunday it was 21.8 GW and the price was £130/MWh.

## Next step

At least one other factor must be moving the price. The first one to test is wind generation: does demand minus wind (residual demand) explain the price better than demand alone?

## Data

- Price: Elexon Market Index Price (APXMIDP), half-hourly. This is a short-term traded price, not the day-ahead auction price.
- Demand: Elexon Initial Demand Outturn, half-hourly. This is demand on the transmission system, so small local generation shows up as lower demand.
- Times are the start of each half-hour, in UTC. One week is a small sample, so these are early observations.

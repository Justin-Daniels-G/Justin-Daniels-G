# Portfolio benchmarks

Each project links to the exact report or ledger behind its published demo. The forecasting and county studies use public observations. The other examples use synthetic records. Values within a row share a comparison basis. There is no composite score.

| Evidence | Evaluation set | Result | Limitation or check |
|---|---|---|---|
| [Headwaters · four gauges](https://github.com/Justin-Daniels-G/public-data-lab/blob/ff5df6c7ad0af9e903ad52b8f5b77be96f2ffb28/studies/paired.json) | 2,801 overlapping five-day windows in 2024–25 | Trees reduced mean absolute error by 28–37% at three gauges versus repeating the last reading. The Poudre estimate of 10.9% was less certain. | The 95% ranges for the error difference between the single Transformer and trees include zero at 4 of 4 gauges. |
| [Poudre · reporting delay](https://github.com/Justin-Daniels-G/public-data-lab/blob/ff5df6c7ad0af9e903ad52b8f5b77be96f2ffb28/studies/evidence.json) | 3,480 five-day windows in water years 2017–26 | Mean absolute error fell from 65.30 to 59.70 ft³/s with a one-day fresher input. Detected 26 of 109 crossings versus 17. | Historical what-if using revised observations. First release times are unverified. |
| [Morning flow · ten years](https://github.com/Justin-Daniels-G/public-data-lab/blob/ff5df6c7ad0af9e903ad52b8f5b77be96f2ffb28/studies/morning-years.csv) | 14,119 overlapping forecasts, four gauges in water years 2017–26 | Morning trees reduced MAE versus trees with yesterday’s flow in 40 of 40 gauge-years. Median reduction 10.0%. | Annual refits. Revised observations may have arrived too late for real forecasts. |
| [Morning flow · fixed fits](https://github.com/Justin-Daniels-G/public-data-lab/blob/ff5df6c7ad0af9e903ad52b8f5b77be96f2ffb28/studies/morning.json) | 51 crossing windows, 11 gauge and date combinations in 2024–25 | Morning trees caught 14 windows with 2 false alarms. | Only 2 dates had the crossing timed within a day at least three calendar days ahead. |
| [Climate and local trends](https://github.com/Justin-Daniels-G/public-data-lab/blob/ff5df6c7ad0af9e903ad52b8f5b77be96f2ffb28/studies/climate.csv) | 40 gauge-years versus the morning model | El Niño and La Niña index reduced error in 17. Median change +0.08%. Local 30-day trends gave -0.36%. | Few independent climate cycles. Both additions remain offline. |
| [Poudre · seven days](https://github.com/Justin-Daniels-G/public-data-lab/blob/ff5df6c7ad0af9e903ad52b8f5b77be96f2ffb28/studies/calendar.json) | 723 overlapping seven-day windows in 2024–25 | Mean absolute error in ft³/s — persistence 54.079, ridge 44.552, Transformer 53.105 | Two-day reporting lag at both split boundaries. The Transformer’s 80% intervals covered 77.0% of outcomes. |
| [Gridshift](https://github.com/Justin-Daniels-G/gridshift/blob/7ecf89caf00e8af068dbd6487aaf221ea9fbbef9/reports/02.json) | 240 typical days per policy | Planner $251.68 → learned $264.79 per day | Earlier peak produced 21 negative days out of 240. |
| [Next Shift](https://github.com/Justin-Daniels-G/urban-mobility-forecasting/blob/20e2c70b982d6d4c797f7194d9042e4fd614985c/output/metrics.json) | 271 of 276 five-hour windows | Mean absolute error fell from 442.1 to 321.6 rentals | The 80% bands covered 74.5% of outcomes. Recheck calibration. |
| [Fulfillment](https://github.com/Justin-Daniels-G/fulfillment-intelligence/blob/1c1e6461beb7b638ee32b180e77368475212e378/results/summary.json) | 1,240,177 scans for 200,000 orders | 200,000 order rows after removing 24,317 repeated scans | Flexible pickup up to two hours earlier at Cedar brought 4,018 simulated orders back on time assuming transit times stayed fixed. |
| [Public Data Lab](https://github.com/Justin-Daniels-G/public-data-lab/blob/ff5df6c7ad0af9e903ad52b8f5b77be96f2ffb28/reports/audit.json) | 16 Colorado counties | Swapping two rates changed the estimate by 23,809 households | Source checks flagged the swap. Duplicate rejection preserved the prior snapshot. |
| [Relay](https://github.com/Justin-Daniels-G/agent-evaluation-lab/blob/f137071d819c43c28abfcec435cc252c19dc88cc/reports/metrics.json) | 36 requests at a development cutoff of 40% | Missed transfers 8 → 1, unnecessary transfers 3 → 5 | Hold release while any required transfer is missed. |
| [Analytics Control Room](https://github.com/Justin-Daniels-G/analytics-control-room/blob/02b2eb03d450cc21caf91ab10c7dde38ec8ddb00/reports/audit.json) | March billing reconciliation | Incorrect join overstated the total by $3,168 | 89 mismatches with the faulty join, 0 after correction. Two offsetting $20 plan errors also blocked approval. |

[How the calendar changed](https://github.com/Justin-Daniels-G/public-data-lab/blob/main/studies/calendar.md) explains the revised seven-day test and five-day ranges. The four-gauge comparison uses the revised dates. The original v1.5 study and the June replay retain their launch calendars.

## Follow-up checks

| Study | What the additional check showed |
|---|---|
| [Fulfillment](https://justin-daniels-g.github.io/Justin-Daniels-G/fulfillment.html#receipts) | At week close, 2,535 overdue orders lacked confirmation. Requiring 15 minutes for loading reduced Cedar’s two-hour estimate to 3,725. |
| [Relay](https://justin-daniels-g.github.io/Justin-Daniels-G/relay.html#release) | The fixed policy missed two of 12 required transfers in 24 new synthetic cases. Hold release. |
| [Gridshift](https://justin-daniels-g.github.io/Justin-Daniels-G/gridshift.html#benchmarks) | Moving the peak three hours on the same 240 days produced 20 learned-policy losses averaging $31.14. The original 21 losses above use independent days. |
| [Next Shift](https://justin-daniels-g.github.io/Justin-Daniels-G/mobility.html#months) | December evening forecasts averaged 305.5 rentals too high. A partial year cannot establish recurring seasonality. |
| [Broadband](https://justin-daniels-g.github.io/Justin-Daniels-G/broadband.html#profile) | Denver stays first by count under rounding alone. With independent ±2 percentage point changes, it could rank first through third. This is an assumed range. |

## Tracking changes

[Forecast log](https://justin-daniels-g.github.io/Justin-Daniels-G/headwaters.html#monitor) compares the primary morning forecast with eight alternatives on matched dates. The earlier weather study keeps its own record. The log weights distinct target dates equally within a gauge. [Weather test](https://justin-daniels-g.github.io/Justin-Daniels-G/headwaters.html#research) weights forecast–target pairs equally. Both differ from the historical comparisons above.

[Headwaters’ earlier regional experiment](https://github.com/Justin-Daniels-G/public-data-lab/tree/main/headwaters#five-day-regional-experiment) compares five-day predictions on two rivers. Its regional scores use a different forecast horizon from the seven-day Poudre study above.

[Gridshift’s benchmark history](https://justin-daniels-g.github.io/Justin-Daniels-G/gridshift.html#benchmarks) compares two actual revisions on fixed days. The [seven-day Poudre record](https://justin-daniels-g.github.io/Justin-Daniels-G/headwaters.html#record) scores issued forecasts as observations arrive. The remaining rows establish starting points. Their comparisons describe alternative policies, controls or observations within a study.

For a new revision, preserve the previous result, verify the evaluation population and record a downside measure alongside the primary score. Use new evaluation data for a fresh generalization claim after selecting changes against published results. A data pipeline can improve by catching a new error while preserving every correct row.

The site checks regenerate this table from the [demo revisions](.github/demos.json). Run `python .github/benchmarks.py --write` after updating a pinned project, review the diff and run `python .github/check_site.py`. Pass `--local ..` to both commands to use sibling checkouts.

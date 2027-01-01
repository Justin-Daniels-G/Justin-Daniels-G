# Portfolio benchmarks

Each project links to the exact report or ledger behind its published demo. The forecasting and county studies use public observations. The other examples use synthetic records. Values within a row share a comparison basis. There is no composite score.

| Evidence | Evaluation set | Result | Limitation or check |
|---|---|---|---|
| [Headwaters · four gauges](https://github.com/Justin-Daniels-G/public-data-lab/blob/832d3b54cd52fdee08a12cf97779bf4ee1f2fdf5/headwaters/pooled.json) | Overlapping five-day windows | Trees had lower MAE at 4 of 4 gauges across 2,809 windows in 2024–25. Trees had lower MAE at 2 of 4 gauges across 1,359 windows in 2026. | Shared Transformer versus local trees. No forecast weather. |
| [Poudre · reporting delay](https://github.com/Justin-Daniels-G/public-data-lab/blob/832d3b54cd52fdee08a12cf97779bf4ee1f2fdf5/studies/evidence.json) | 3,480 five-day windows in water years 2017–26 | Mean absolute error fell from 65.30 to 59.70 ft³/s with a one-day fresher input. Detected 26 of 109 crossings versus 17. | Historical what-if using revised observations. First release times are unverified. |
| [Poudre · seven days](https://github.com/Justin-Daniels-G/public-data-lab/blob/832d3b54cd52fdee08a12cf97779bf4ee1f2fdf5/studies/calendar.json) | 723 overlapping seven-day windows in 2024–25 | Mean absolute error in ft³/s — persistence 54.079, ridge 44.552, Transformer 53.105 | Two-day reporting lag at both split boundaries. The Transformer’s 80% intervals covered 77.0% of outcomes. |
| [Gridshift](https://github.com/Justin-Daniels-G/gridshift/blob/acef0e3319c6c4104a3e3466373790fa2101df7a/reports/02.json) | 240 typical days per policy | Planner $251.68 → learned $264.79 per day | Earlier peak produced 21 negative days out of 240. |
| [Next Shift](https://github.com/Justin-Daniels-G/urban-mobility-forecasting/blob/2953e38146621f8965752b401875d285adfa6690/output/metrics.json) | 271 of 276 five-hour windows | Mean absolute error fell from 442.1 to 321.6 rentals | The 80% bands covered 74.5% of outcomes. Recheck calibration. |
| [Fulfillment](https://github.com/Justin-Daniels-G/fulfillment-intelligence/blob/633c70665c6cdf07fd96a3449a334cef6f9ea34b/results/summary.json) | 1,240,177 scans for 200,000 orders | 200,000 order rows after removing 24,317 repeated scans | Reducing waits by up to two hours at Cedar brought 4,018 simulated orders back on time assuming transit times stayed fixed. |
| [Public Data Lab](https://github.com/Justin-Daniels-G/public-data-lab/blob/7f068f9ec532a1b3a6150233a2c0db0e92fa7709/reports/audit.json) | 16 Colorado counties | Swapping two rates changed the estimate by 23,809 households | Source checks flagged the swap. Duplicate rejection preserved the prior snapshot. |
| [Relay](https://github.com/Justin-Daniels-G/agent-evaluation-lab/blob/68f28927eaef1ed2d1d29149ba76a30f4aef7719/reports/metrics.json) | 36 requests at a development cutoff of 40% | Missed transfers 8 → 1, unnecessary transfers 3 → 5 | Hold release while any required transfer is missed. |
| [Analytics Control Room](https://github.com/Justin-Daniels-G/analytics-control-room/blob/13af3260614f38efdce6b9315c9f2e6901e24f34/reports/audit.json) | March billing reconciliation | Incorrect join overstated the total by $3,168 | 89 mismatches with the faulty join, 0 after correction. Two offsetting $20 plan errors also blocked approval. |

[How the calendar changed](https://github.com/Justin-Daniels-G/public-data-lab/blob/main/studies/calendar.md) explains the revised seven-day test and five-day ranges. The four-gauge comparison above uses the original paired point forecasts from v1.5.

## Tracking changes

[Live weather scores](https://justin-daniels-g.github.io/Justin-Daniels-G/headwaters.html#monitor) compare the three five-day forecasts on new dates. The monitor weights distinct target dates equally within a gauge. [Weather test](https://justin-daniels-g.github.io/Justin-Daniels-G/headwaters.html#research) weights forecast–target pairs equally. Both differ from the historical comparisons above.

[Headwaters’ earlier regional experiment](https://github.com/Justin-Daniels-G/public-data-lab/tree/main/headwaters#five-day-regional-experiment) compares five-day predictions on two rivers. Its regional scores use a different forecast horizon from the seven-day Poudre study above.

[Gridshift’s benchmark history](https://justin-daniels-g.github.io/Justin-Daniels-G/gridshift.html#benchmarks) compares two actual revisions on fixed days. The [seven-day Poudre record](https://justin-daniels-g.github.io/Justin-Daniels-G/headwaters.html#record) scores issued forecasts as observations arrive. The remaining rows establish starting points. Their comparisons describe alternative policies, controls or observations within a study.

For a new revision, preserve the previous result, verify the evaluation population and record a downside measure alongside the primary score. Use new evaluation data for a fresh generalization claim after selecting changes against published results. A data pipeline can improve by catching a new error while preserving every correct row.

The site checks regenerate this table from the [demo revisions](.github/demos.json). Run `python .github/benchmarks.py --write` after updating a pinned project, review the diff and run `python .github/check_site.py`. Pass `--local ..` to both commands to use sibling checkouts.

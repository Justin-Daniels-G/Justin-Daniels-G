**[Interactive portfolio](https://justin-daniels-g.github.io/Justin-Daniels-G/)**  ·  [River forecast results](https://justin-daniels-g.github.io/Justin-Daniels-G/headwaters.html#results)  ·  [Trace a SQL error](https://justin-daniels-g.github.io/Justin-Daniels-G/controls.html)  ·  [justin.gallegos.data@gmail.com](mailto:justin.gallegos.data@gmail.com)

<picture>
  <source media="(max-width: 940px)" srcset="https://raw.githubusercontent.com/Justin-Daniels-G/Justin-Daniels-G/main/profile-mobile.svg">
  <img src="https://raw.githubusercontent.com/Justin-Daniels-G/Justin-Daniels-G/main/profile.svg" alt="Justin Gallegos, data science and analytics engineering. ASCII self-portrait and profile. Skills and education are available in text below.">
</picture>

I’m Justin Gallegos. I build reporting pipelines in Python and SQL and help teams decide whether they can trust the results. I’ve migrated reports between cloud warehouses, automated recurring analyses, and built models to forecast customer adoption. My current focus is evaluating how models behave when conditions change.

<details>
<summary>Experience, tools, and education</summary>

I build Python tools that validate inputs, track runs, and flag changes in recurring reports. I’ve worked with finance, sales, and engineering teams to reconcile conflicting results and explain what changed.

- **Languages** · Python, SQL, R, C++, Java
- **Data engineering** · SQL, DuckDB, Snowflake, Databricks, BigQuery, API ingestion, orchestration, regression testing
- **Analysis and BI** · Jupyter, pandas, NumPy, advanced Excel, Power BI, Tableau, Looker, ThoughtSpot
- **Machine learning** · scikit-learn, PyTorch, XGBoost, TensorFlow, Hugging Face Transformers, reinforcement learning
- **Web and document formats** · HTML, CSS, JSON, LaTeX

I earned an M.S. in Data Science at Stevens Institute of Technology with a 3.89 GPA. At the University of Northern Colorado, I earned a B.S. in Applied Mathematics with a minor in Computer Science and was named Student of the Semester during my sophomore year.

I’m interested in moving applied research into production, especially how to evaluate a model before and after release. I also enjoy automata theory and advanced mathematics.

</details>

## Selected projects

**[Headwaters](https://justin-daniels-g.github.io/Justin-Daniels-G/headwaters.html)** · [Examine the missed rise](https://justin-daniels-g.github.io/Justin-Daniels-G/headwaters.html#rises) · [Forecast log](https://justin-daniels-g.github.io/Justin-Daniels-G/headwaters.html#monitor) · [Code](https://github.com/Justin-Daniels-G/public-data-lab/tree/main/headwaters)<br>
In a [2024–25 replay](https://justin-daniels-g.github.io/Justin-Daniels-G/headwaters.html#results), boosted trees cut five-day mean absolute error by **28–37%** at three Colorado gauges compared with repeating the last reading. The estimated 10.9% gain on the Poudre was less certain. In a [ten-year replay](https://github.com/Justin-Daniels-G/public-data-lab/blob/main/studies/morning.md), morning readings reduced error by a median **10%** versus using yesterday’s mean. The daily forecast uses morning trees and compares eight alternatives on the same dates. [Research notes](https://github.com/Justin-Daniels-G/public-data-lab/tree/main/headwaters#experiment-history) · [Poudre seven-day record](https://justin-daniels-g.github.io/Justin-Daniels-G/headwaters.html#record)

**[Analytics Control Room](https://justin-daniels-g.github.io/Justin-Daniels-G/controls.html)** · [Corrected SQL](https://github.com/Justin-Daniels-G/analytics-control-room/blob/main/sql/report.sql) · [Code](https://github.com/Justin-Daniels-G/analytics-control-room)<br>
A join inflated monthly billings by $3,168 in a fictional ledger. I traced the error to individual bills and fixed the query by aggregating each input before joining.

**[Fulfillment Intelligence](https://justin-daniels-g.github.io/Justin-Daniels-G/fulfillment.html)** · [Notebook](https://github.com/Justin-Daniels-G/fulfillment-intelligence/blob/main/Fulfillment.ipynb) · [Code](https://github.com/Justin-Daniels-G/fulfillment-intelligence)<br>
I used DuckDB to trace 1.24 million scans to 200,000 simulated orders. Moving Cedar’s truck two hours earlier would bring 3,725 orders back on time if crews need 15 minutes to load. At week close, 2,535 overdue orders across all sites still lacked confirmation.

## More studies

**[Relay](https://justin-daniels-g.github.io/Justin-Daniels-G/relay.html)** · [Behavioral tests](https://github.com/Justin-Daniels-G/agent-evaluation-lab/blob/main/src/behavior.py) · [Code](https://github.com/Justin-Daniels-G/agent-evaluation-lab)<br>
“Please call me back” and “No callback needed” should lead to different actions. In a simulated support study, I adapted the [CheckList paper](https://arxiv.org/abs/2005.04118) to test how a support classifier handled both.

**[Gridshift](https://justin-daniels-g.github.io/Justin-Daniels-G/gridshift.html)** · [Benchmark history](https://justin-daniels-g.github.io/Justin-Daniels-G/gridshift.html#benchmarks) · [Excel audit](https://github.com/Justin-Daniels-G/gridshift/blob/main/reports/Gridshift.xlsx) · [Code](https://github.com/Justin-Daniels-G/gridshift)<br>
I trained a battery controller on 1,500 synthetic days. It beat the planner by $13.11 per day on average, yet finished below zero on 21 of 240 simulated days when the price peak moved earlier. [Try running a shift](https://justin-daniels-g.github.io/Justin-Daniels-G/gridshift.html#challenge).

**[Next Shift · Bike rentals](https://justin-daniels-g.github.io/Justin-Daniels-G/mobility.html)** · [Notebook](https://github.com/Justin-Daniels-G/urban-mobility-forecasting/blob/main/Next-Shift.ipynb) · [Code](https://github.com/Justin-Daniels-G/urban-mobility-forecasting)<br>
Ridge regression cut mean absolute error by 27.3% compared with using last week’s rentals. [Leave out December 8–14](https://justin-daniels-g.github.io/Justin-Daniels-G/mobility.html#stability) to see how the ranking changes.

**[Colorado broadband](https://justin-daniels-g.github.io/Justin-Daniels-G/broadband.html)** · [Tests](https://github.com/Justin-Daniels-G/public-data-lab/blob/main/tests/test_lab.py) · [Code](https://github.com/Justin-Daniels-G/public-data-lab)<br>
I mapped Census Bureau estimates for 16 Colorado counties. Denver had the highest estimated count of households without broadband subscriptions. Fremont had the highest percentage.

The river, bike and county studies use public data. I used synthetic records for the other demos. [See the benchmarks and their limitations](https://github.com/Justin-Daniels-G/Justin-Daniels-G/blob/main/BENCHMARKS.md).

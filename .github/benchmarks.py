"""Render pinned evidence with the same manifest used to verify each demo."""
from argparse import ArgumentParser
import csv
import json
from pathlib import Path
from statistics import median
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[1]
OWNER = 'Justin-Daniels-G'


def build(local=None):
    versions = json.loads((ROOT/'.github/demos.json').read_text())
    rows = []
    covered = set()

    def read(key, filename, name):
        v = versions[key+'.html']
        covered.add(key+'.html')
        repo, rev = v['repo'], v['revision']
        if local:
            text = (local/repo/filename).read_text(encoding='utf-8')
        else:
            url = f'https://raw.githubusercontent.com/{OWNER}/{repo}/{rev}/{filename}'
            with urlopen(url,timeout=30) as source:
                text = source.read().decode('utf-8')
        link = f'https://github.com/{OWNER}/{repo}/blob/{rev}/{filename}'
        rows.append(f'| [{name}]({link}) | ')
        return json.loads(text) if filename.endswith('.json') else list(csv.DictReader(text.splitlines()))

    history = read('headwaters', 'studies/paired.json', 'Headwaters · four gauges')
    runs = [v['2024'] for v in history['sites'].values()]
    def gain(r):
        return 100*(1-r['models']['trees']['mae']/r['models']['persistence']['mae'])
    gains = [gain(r) for r in runs if r['models']['persistence']['ci']['30'][0] > 0]
    poudre = history['sites']['poudre']['2024']
    lo, hi = poudre['models']['persistence']['ci']['30']
    if len(gains) != 3 or not lo <= 0 <= hi:
        raise ValueError('Review the headline against the revised persistence intervals')
    ranges = [r['models']['shared']['ci']['30'] for r in runs]
    uncertain = sum(lo <= 0 <= hi for lo, hi in ranges)
    rows[-1] += (f"{sum(r['n'] for r in runs):,} overlapping five-day windows in 2024–25 | "
                 f"Trees reduced mean absolute error by {min(gains):.0f}–{max(gains):.0f}% at three gauges versus repeating the last reading. The Poudre estimate of {gain(poudre):.1f}% was less certain. "
                 f"| The 95% ranges for the error difference between the single Transformer and trees include zero at {uncertain} of {len(runs)} gauges. |")
    rise = read('headwaters', 'studies/evidence.json', 'Poudre · reporting delay')
    page = ((local/'public-data-lab'/'headwaters'/'index.html') if local else ROOT/'docs'/'headwaters.html').read_text()
    if json.loads(page.split('id="pairedData">')[1].split('</script>')[0]) != history:
        raise ValueError('The four-gauge results differ from their source')
    if json.loads(page.split('id="riseData">')[1].split('</script>')[0]) != rise:
        raise ValueError('The rapid-rise display differs from its source')
    base, fresh = (rise['comparison']['models'][k] for k in ('current', 'yesterday'))
    rows[-1] += (f"{rise['comparison']['n']:,} five-day windows in water years 2017–26 | "
                 f"Mean absolute error fell from {base['mae']:.2f} to {fresh['mae']:.2f} ft³/s with a one-day fresher input. "
                 f"Detected {fresh['hits']} of {rise['risk']['crossings']} crossings versus {base['hits']}. | "
                 "Historical what-if using revised observations. First release times are unverified. |")
    annual = read('headwaters', 'studies/morning-years.csv', 'Morning flow · ten years')
    expected = [{k:(v if k=='site' else float(v)) for k,v in row.items()} for row in annual]
    if json.loads(page.split('id="rollingData">')[1].split('</script>')[0]) != expected:
        raise ValueError('The ten-year chart differs from its source')
    changes = [100*(1-r['morning']/r['fresh']) for r in expected]
    wins = sum(x>0 for x in changes)
    if len(changes) != 40 or wins != 40 or round(median(changes), 1) != 10:
        raise ValueError('Review the morning headline')
    rows[-1] += (f"{sum(int(r['windows']) for r in annual):,} overlapping forecasts, four gauges in water years 2017–26 | "
                 f"Morning trees reduced MAE versus trees with yesterday’s flow in {wins} of {len(changes)} gauge-years. "
                 f"Median reduction {median(changes):.1f}%. | "
                 "Annual refits. Revised observations may have arrived too late for real forecasts. |")
    morning = read('headwaters', 'studies/morning.json', 'Morning flow · fixed fits')
    if json.loads(page.split('id="morningData">')[1].split('</script>')[0]) != morning:
        raise ValueError('The morning study differs from its source')
    early = morning['pooled']['2024']
    rows[-1] += (f"{early['crossings']} crossing windows, {early['distinct']} gauge and date combinations in 2024–25 | "
                 f"Morning trees caught {early['models']['morning']['hits']} windows with "
                 f"{early['models']['morning']['false_alarms']} false alarms. | "
                 f"Only {early['models']['morning']['early_within_one_dates']} dates had the crossing timed within a day "
                 "at least three calendar days ahead. |")
    climate = read('headwaters', 'studies/climate.csv', 'Climate and local trends')
    mei = [100*(float(r['mei'])/float(r['morning'])-1) for r in climate]
    trend = [100*(float(r['local30'])/float(r['morning'])-1) for r in climate]
    rows[-1] += (f"{len(mei)} gauge-years versus the morning model | "
                 f"El Niño and La Niña index reduced error in {sum(x<0 for x in mei)}. "
                 f"Median change {median(mei):+.2f}%. Local 30-day trends gave {median(trend):+.2f}%. | "
                 "Few independent climate cycles. Both additions remain offline. |")
    river = read('headwaters', 'studies/calendar.json', 'Poudre · seven days')['seven']
    models = river["models"]
    rows[-1] += (f"{river['origins']} overlapping seven-day windows in 2024–25 | "
                 f"Mean absolute error in ft³/s — persistence {models['Persistence']['mae']:.3f}, "
                 f"ridge {models['Ridge']['mae']:.3f}, Transformer {models['Transformer']['mae']:.3f} | "
                 f"Two-day reporting lag at both split boundaries. The Transformer’s 80% intervals covered "
                 f"{models['Transformer']['coverage']:.1%} of outcomes. |")

    result = read('gridshift','reports/02.json','Gridshift')
    trial, stress = result['test'], result['shift']
    rows[-1] += (f"{trial['days']} typical days per policy | Planner ${trial['planner']:.2f} → "
                 f"learned ${trial['learned']:.2f} per day | Earlier peak produced "
                 f"{stress['negative_days']} negative days out of {stress['days']}. |")

    f = read('mobility','output/metrics.json','Next Shift')['windows']['All']
    rows[-1] += (f"{f['n']} of {f['scheduled']} five-hour windows | Mean absolute error fell from "
                 f"{f['baseline_mae']:.1f} to {f['mae']:.1f} rentals | The 80% bands covered "
                 f"{f['coverage']:.1%} of outcomes. Recheck calibration. |")

    ops = read('fulfillment','results/summary.json','Fulfillment')
    c = ops['counts']
    rows[-1] += (f"{c['scans']:,} scans for {c['orders']:,} orders | "
                 f"{c['order_facts']:,} order rows after removing {c['replays']:,} repeated scans | "
                 f"Flexible pickup up to two hours earlier at Cedar brought {ops['comparison']['Cedar']['recovered']:,} simulated orders back on time "
                 "assuming transit times stayed fixed. |")

    a = read('broadband','reports/audit.json','Public Data Lab')
    gap = abs(a['swap']['approved_gap'] - a['swap']['swapped_gap'])
    rows[-1] += (f"{len(a['rows'])} Colorado counties | Swapping two rates changed the estimate by "
                 f"{gap:,} households | Source checks flagged the swap. Duplicate rejection "
                 f"{'preserved' if a['replay']['preserved'] else 'failed to preserve'} the prior snapshot. |")

    lab = read('relay','reports/metrics.json','Relay')
    old = lab['test']['baseline']
    new = lab['test']['sweep'][str(lab['threshold'])]
    rows[-1] += (f"{new['n']} requests at a development cutoff of {lab['threshold']}% | Missed transfers "
                 f"{old['missed']} → {new['missed']}, unnecessary transfers {old['extra']} → {new['extra']} | "
                 "Hold release while any required transfer is missed. |")

    controls = read('controls','reports/audit.json','Analytics Control Room')['runs']['2025-03']
    swap = controls['swap']
    offsets = [x['charged'] - x['expected'] for x in swap['exceptions']]
    if sorted(offsets) != [-2000, 2000] or swap['status'] != 'blocked':
        raise ValueError('Two offsetting plan errors must block approval')
    error, clean = (controls[k]['audit'] for k in ('fanout','clean'))
    rows[-1] += (f"March billing reconciliation | Incorrect join overstated the total by "
                 f"${(error['proposed']-error['control'])/100:,.0f} | "
                 f"{error['errors']} mismatches with the faulty join, {clean['errors']} after correction. Two offsetting $20 plan errors also blocked approval. |")

    if covered != {k for k, v in versions.items() if not v.get('legacy')}:
        raise ValueError('Add evidence for each published project')
    return """# Portfolio benchmarks

Each project links to the exact report or ledger behind its published demo. The forecasting and county studies use public observations. The other examples use synthetic records. Values within a row share a comparison basis. There is no composite score.

| Evidence | Evaluation set | Result | Limitation or check |
|---|---|---|---|
""" + '\n'.join(rows) + """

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
"""


if __name__ == '__main__':
    parser = ArgumentParser()
    parser.add_argument('--write', action='store_true')
    parser.add_argument('--local', type=Path)
    args = parser.parse_args()
    content = build(args.local)
    if args.write:
        (ROOT/'BENCHMARKS.md').write_text(content,encoding='utf-8')
    else:
        print(content)

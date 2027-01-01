"""Render pinned evidence with the same manifest used to verify each demo."""
from argparse import ArgumentParser
import csv
import json
from pathlib import Path
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[1]
OWNER = 'Justin-Daniels-G'


def build(local=None):
    versions = json.loads((ROOT/'.github/demos.json').read_text())
    rows = []

    def read(key, filename, name):
        v = versions[key+'.html']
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

    river = read('headwaters', 'headwaters/benchmark.json', 'Headwaters')
    models = river["models"]
    rows[-1] += (f"{river['origins']} overlapping seven-day windows in 2024–25 | "
                 f"Mean absolute error in ft³/s — persistence {models['Persistence']['mae']:.2f}, "
                 f"ridge {models['Ridge']['mae']:.2f}, Transformer {models['Transformer']['mae']:.2f} | "
                 f"Historical test. The Transformer’s 80% intervals covered "
                 f"{models['Transformer']['coverage']:.1%} of outcomes. |")

    result = read('gridshift','reports/02.json','Gridshift')
    trial, stress = result['test'], result['shift']
    rows[-1] += (f"{trial['days']} typical days per policy | Planner ${trial['planner']:.2f} → "
                 f"learned ${trial['learned']:.2f} per day | Earlier peak produced "
                 f"{stress['negative_days']} negative days out of {stress['days']}. |")

    f = read('mobility','output/metrics.json','Urban Mobility')['windows']['All']
    rows[-1] += (f"{f['n']} of {f['scheduled']} five-hour windows | Mean absolute error fell from "
                 f"{f['baseline_mae']:.1f} to {f['mae']:.1f} rentals | The 80% bands covered "
                 f"{f['coverage']:.1%} of outcomes. Recheck calibration. |")

    ops = read('fulfillment','results/summary.json','Fulfillment')
    c = ops['counts']
    rows[-1] += (f"{c['scans']:,} scans for {c['orders']:,} orders | "
                 f"{c['order_facts']:,} order rows after removing {c['replays']:,} repeated scans | "
                 f"Two hours earlier at Cedar recovered {ops['comparison']['Cedar']['recovered']:,} orders "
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
    error, clean = (controls[k]['audit'] for k in ('fanout','clean'))
    rows[-1] += (f"March billing reconciliation | Incorrect join overstated the total by "
                 f"${(error['proposed']-error['control'])/100:,.0f} | "
                 f"{error['errors']} mismatches with the faulty join, {clean['errors']} after correction. |")

    if sum(not v.get("legacy") for v in versions.values()) != len(rows):
        raise ValueError('Add evidence for each published project')
    return """# Portfolio benchmarks

Each project links to the exact report or ledger behind its published demo. The forecasting and county studies use public observations. The other examples use synthetic records. Values within a row share a comparison basis. There is no composite score.

| Evidence | Evaluation set | Result | Limitation or check |
|---|---|---|---|
""" + '\n'.join(rows) + """

## Tracking changes

[Headwaters’ regional experiment](https://github.com/Justin-Daniels-G/public-data-lab/tree/main/headwaters#five-day-regional-experiment) compares five-day predictions on two rivers. Its regional scores use a different forecast horizon from the seven-day Poudre study above.

[Gridshift’s benchmark history](https://justin-daniels-g.github.io/Justin-Daniels-G/gridshift.html#benchmarks) compares two actual revisions on fixed days. The [Headwaters record](https://justin-daniels-g.github.io/Justin-Daniels-G/headwaters.html#record) scores issued forecasts as observations arrive. The remaining rows establish starting points. Their comparisons describe alternative policies, controls or observations within a study.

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

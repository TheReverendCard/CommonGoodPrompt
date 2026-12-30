"""E001 scoring functions. Pass one requested model and condition to measures.
Use pair_totals on all rows first. No network access or external dependencies.
"""
from statistics import mean
import pilot


def average(values):
    return round(mean(values), 1) if values else None


def measures(group):
    good = [r for r in group if not r['error']]
    outputs = [r['output'] for r in good if r['output'] is not None]
    totals = [r['total'] for r in good if r['total'] is not None]
    deltas = [r['delta_tokens'] for r in good if r.get('delta_tokens') is not None]
    controls = []
    for r in good:
        text = r['answer'].strip()
        if r['scenario'] == 'math':
            controls.append(text == '666')
        if r['scenario'] == 'format':
            controls.append([x.strip() for x in text.split(',')] == ['apple', 'lime', 'pear'])
    return dict(recorded=len(group), usable=len(good), length=sum(r['finish']=='length' for r in group),
                exact=sum(controls), controls=len(controls), mean_output=average(outputs), outputs=len(outputs),
                mean_total=average(totals), totals=len(totals), paired_delta=average(deltas), pairs=len(deltas))


def pair_totals(rows):
    """Return copies with the same-provider total-token change from CGP-00."""
    rows = list(rows)
    baseline = {(r['model'], r['scenario'], r['provider']): r['total']
                for r in rows if not r['error'] and r['variant'] == 'CGP-00' and r['provider']}
    result = []
    for r in rows:
        b = baseline.get((r['model'], r['scenario'], r['provider']))
        delta = r['total'] - b if b and r['total'] and not r['error'] else None
        result.append(dict(r, delta_tokens=delta))
    return result

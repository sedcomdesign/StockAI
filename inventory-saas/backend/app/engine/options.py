import pandas as pd
from app.ingestion.mapping import normalize_row
from app.engine.kpi import compute_basic_kpis, stats_from_history
from app.engine.abc import compute_abc
from app.engine.minmax import compute_policy


def _extract_history(row: dict):
    # Heuristique: colonnes dont le nom commence par 'H' (H1..H12) ou contient 'hist'
    vals = []
    for k, v in row.items():
        lk = str(k).strip().lower()
        if lk.startswith('h') or 'hist' in lk:
            try:
                vals.append(float(v))
            except Exception:
                pass
    return vals[:12]


def compute_options_payload(rows: list[dict], config: dict) -> dict:
    cfg = {
        'a_cut': float(config.get('a_cut', 0.80)),
        'b_cut': float(config.get('b_cut', 0.95)),
        'service_z': float(config.get('service_z', 1.65)),
        'min_cover_days': float(config.get('min_cover_days', 0.0)),
        'max_cover_days': float(config.get('max_cover_days', 0.0)),
        'days_per_month': float(config.get('days_per_month', 30.0)),
    }

    out = []
    for r in rows:
        n = normalize_row(r)
        hist = _extract_history(r)
        st = stats_from_history(hist)
        avg_month = st['avg']
        std_month = st['std']

        on_hand = float(n.get('on_hand') or 0)
        unit_cost = float(n.get('unit_cost') or 0)
        lead_time_days = float(n.get('lead_time_days') or 0)

        kpis = compute_basic_kpis(on_hand, avg_month, unit_cost)
        avg_daily = avg_month / cfg['days_per_month'] if cfg['days_per_month'] else 0.0
        std_daily = std_month / cfg['days_per_month'] if cfg['days_per_month'] else 0.0
        policy = compute_policy(avg_daily, std_daily, lead_time_days, cfg['service_z'], cfg['min_cover_days'], cfg['max_cover_days'])

        out.append({
            'sku': n['sku'],
            'description': n.get('description',''),
            'unit_cost': unit_cost,
            'on_hand': on_hand,
            'lead_time_days': lead_time_days,
            'avg_monthly': avg_month,
            'std_monthly': std_month,
            'cv': st['cv'],
            **kpis,
            **policy,
        })

    df = pd.DataFrame(out)
    if df.empty:
        return {'tables': {}, 'charts': {}, 'config': cfg}

    df = compute_abc(df, value_col='annual_value', a_cut=cfg['a_cut'], b_cut=cfg['b_cut'])

    summary = {
        'items': int(df.shape[0]),
        'total_inventory_value': float(df['inventory_value'].sum()),
        'total_annual_value': float(df['annual_value'].sum()),
    }

    pareto = {
        'labels': df['sku'].tolist(),
        'annual_value': df['annual_value'].round(2).tolist(),
        'cumulative_pct': (df['cumulative_pct'] * 100).round(2).tolist(),
    }
    coverage = {
        'labels': df['sku'].tolist(),
        'coverage_months': df['coverage_months'].round(2).tolist(),
    }

    return {
        'tables': {
            'items': df.fillna(0).to_dict(orient='records'),
            'summary': summary,
        },
        'charts': {
            'pareto': pareto,
            'coverage': coverage,
        },
        'config': cfg,
    }

import numpy as np

def safe_div(a, b):
    return 0.0 if b in (0, 0.0, None) else float(a) / float(b)

def compute_basic_kpis(on_hand: float, avg_monthly: float, unit_cost: float):
    coverage_months = safe_div(on_hand, avg_monthly)
    inventory_value = float(on_hand) * float(unit_cost)
    annual_demand = float(avg_monthly) * 12.0
    annual_value = annual_demand * float(unit_cost)
    return {
        'coverage_months': coverage_months,
        'inventory_value': inventory_value,
        'annual_demand': annual_demand,
        'annual_value': annual_value,
    }

def stats_from_history(hist: list[float]):
    arr = np.array([float(x) for x in hist if x is not None], dtype=float)
    if arr.size == 0:
        return {'avg': 0.0, 'std': 0.0, 'cv': 0.0}
    avg = float(arr.mean())
    std = float(arr.std(ddof=0))
    cv = 0.0 if avg == 0 else std / avg
    return {'avg': avg, 'std': std, 'cv': cv}

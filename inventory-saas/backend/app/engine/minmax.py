import math

def compute_policy(avg_daily: float, std_daily: float, lead_time_days: float, service_z: float = 1.65,
                   min_cover_days: float = 0.0, max_cover_days: float = 0.0):
    lt = max(0.0, float(lead_time_days))
    avg_d = max(0.0, float(avg_daily))
    std_d = max(0.0, float(std_daily))
    safety_stock = service_z * std_d * math.sqrt(lt) if lt > 0 else 0.0
    rop = avg_d * lt + safety_stock
    stock_min = rop if min_cover_days <= 0 else avg_d * float(min_cover_days) + safety_stock
    stock_max = stock_min if max_cover_days <= 0 else avg_d * float(max_cover_days) + safety_stock
    return {
        'safety_stock': safety_stock,
        'reorder_point': rop,
        'stock_min': stock_min,
        'stock_max': stock_max,
    }

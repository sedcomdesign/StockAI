def _find_key(d: dict, candidates: list[str]):
    keys = {str(k).strip().lower(): k for k in d.keys()}
    for c in candidates:
        if c.lower() in keys:
            return keys[c.lower()]
    return None


def normalize_row(r: dict) -> dict:
    sku_k = _find_key(r, ['sku','item','part','article','code','item number','part number'])
    desc_k = _find_key(r, ['description','desc','item description'])
    cost_k = _find_key(r, ['unit cost','cost','cout','coût','prix unitaire'])
    onhand_k = _find_key(r, ['on hand','stock','current stock','qty','quantite','quantité'])
    lt_k = _find_key(r, ['lead time','delai','délai','lt','leadtime','lead time (days)'])

    first_key = list(r.keys())[0]
    sku = str(r.get(sku_k) if sku_k else r.get(first_key,'')).strip()
    return {
        'sku': sku,
        'description': str(r.get(desc_k,'')).strip() if desc_k else '',
        'unit_cost': r.get(cost_k, 0) if cost_k else 0,
        'on_hand': r.get(onhand_k, 0) if onhand_k else 0,
        'lead_time_days': r.get(lt_k, 0) if lt_k else 0,
    }

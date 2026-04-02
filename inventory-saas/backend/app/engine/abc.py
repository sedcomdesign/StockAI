import pandas as pd

def compute_abc(df: pd.DataFrame, value_col='annual_value', a_cut=0.80, b_cut=0.95):
    out = df.copy().sort_values(value_col, ascending=False).reset_index(drop=True)
    total = float(out[value_col].sum() or 0.0)
    if total == 0.0:
        out['cumulative_pct'] = 0.0
        out['abc'] = 'C'
        return out
    out['cumulative_pct'] = out[value_col].cumsum() / total
    out['abc'] = 'C'
    out.loc[out['cumulative_pct'] <= a_cut, 'abc'] = 'A'
    out.loc[(out['cumulative_pct'] > a_cut) & (out['cumulative_pct'] <= b_cut), 'abc'] = 'B'
    return out

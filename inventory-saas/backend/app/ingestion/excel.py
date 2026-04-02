import io
import pandas as pd


def parse_details_sheet(content: bytes) -> list[dict]:
    bio = io.BytesIO(content)
    df = pd.read_excel(bio, sheet_name='details', engine='openpyxl')
    df = df.iloc[:, :34]  # A→AH
    df = df.dropna(how='all')
    if df.empty:
        return []
    df.columns = [str(c).strip() for c in df.columns]
    return df.fillna(0).to_dict(orient='records')

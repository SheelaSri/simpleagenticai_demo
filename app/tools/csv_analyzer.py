import pandas as pd

def analyze_csv(path: str) -> str:
    df = pd.read_csv(path)
    return df.describe().to_string()

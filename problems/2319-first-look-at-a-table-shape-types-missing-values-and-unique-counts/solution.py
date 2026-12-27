import pandas as pd


def first_look(df):
    """Return (shape, summary) where summary has one row per column of df."""
    shape = df.shape

    summary = pd.DataFrame({
        "column": df.columns,
        "dtype": [str(dtype) for dtype in df.dtypes],
        "missing": df.isna().sum().to_numpy(),
        "unique": df.nunique(dropna=True).to_numpy(),
    })

    return shape, summary
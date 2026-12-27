"""Simple data quality checks for a pandas DataFrame."""
import pandas as pd


def check_data(df: pd.DataFrame) -> dict:
    """Return total rows/columns, missing values, duplicates and summary."""
    missing = df.isna().sum()
    return {
        "total_rows": len(df),
        "total_columns": len(df.columns),
        "missing_by_column": {str(k): int(v) for k, v in missing.items()},
        "total_missing": int(missing.sum()),
        "duplicate_rows": int(df.duplicated().sum()),
        "columns": [str(c) for c in df.columns],
    }


def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    """Remove exact duplicate rows and trim text spaces."""
    cleaned = df.drop_duplicates().copy()
    for col in cleaned.select_dtypes(include="object").columns:
        cleaned[col] = cleaned[col].apply(lambda x: x.strip() if isinstance(x, str) else x)
    return cleaned

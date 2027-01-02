import re

import pandas as pd

MISSING_TOKENS = {"", "n/a", "na", "null", "none", "-"}


def is_missing(value: object) -> bool:
    """Return True if value should be treated as missing."""
    if value is None or pd.isna(value):
        return True
    text = str(value).strip().lower()
    return text in MISSING_TOKENS


def normalize_whitespace(value: object) -> str:
    """Trim leading/trailing spaces and collapse multiple spaces into one."""
    if is_missing(value):
        return ""
    return re.sub(r"\s+", " ", str(value).strip())


def find_exact_duplicates(
    df: pd.DataFrame, ignore_cols: list[str] | None = None
) -> pd.Series:
    """Return a boolean Series marking exact duplicate rows (excluding first occurrence)."""
    cols = [c for c in df.columns if not ignore_cols or c not in ignore_cols]
    return df.duplicated(subset=cols, keep="first")

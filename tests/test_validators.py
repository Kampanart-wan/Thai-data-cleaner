import pandas as pd

from src.validators import find_exact_duplicates, is_missing, normalize_whitespace


def test_is_missing():
    assert is_missing("") is True
    assert is_missing("   ") is True
    assert is_missing("N/A") is True
    assert is_missing("-") is True
    assert is_missing("สมชาย") is False


def test_normalize_whitespace():
    assert normalize_whitespace("  กนกวรรณ   สายลม  ") == "กนกวรรณ สายลม"
    assert normalize_whitespace("N/A") == ""


def test_find_exact_duplicates():
    df = pd.DataFrame(
        [
            {"id": "1", "full_name": "สมชาย ใจดี", "phone": "081-234-5678"},
            {"id": "2", "full_name": "สมชาย ใจดี", "phone": "081-234-5678"},
            {"id": "3", "full_name": "ชนิกา บัวขาว", "phone": "081-234-5678"},
        ]
    )
    dups = find_exact_duplicates(df, ignore_cols=["id"])
    assert dups.tolist() == [False, True, False]

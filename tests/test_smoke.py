import pandas as pd


def test_pandas_works():
    assert pd.Series([1, 2, 3]).sum() == 6

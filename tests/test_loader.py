import pytest

from insightx import config
from insightx.data.loader import DataLoadError, load_csv


def test_load_valid_utf8():
    df = load_csv("a,b\n1,2\n3,4\n".encode("utf-8"))
    assert list(df.columns) == ["a", "b"]
    assert len(df) == 2


def test_load_gbk_encoding():
    raw = "品类,销售额,地区\n电子产品,100,华东\n".encode("gbk")
    df = load_csv(raw)
    assert list(df.columns) == ["品类", "销售额", "地区"]


def test_column_names_are_stripped():
    df = load_csv(b" a , b \n1,2\n")
    assert list(df.columns) == ["a", "b"]


def test_empty_file_rejected():
    with pytest.raises(DataLoadError, match="空"):
        load_csv(b"  \n")


def test_header_only_rejected():
    with pytest.raises(DataLoadError, match="没有数据行"):
        load_csv(b"a,b\n")


def test_binary_file_rejected():
    with pytest.raises(DataLoadError, match="文本"):
        load_csv(b"\x89PNG\x00\x00data")


def test_too_large_rejected(monkeypatch):
    monkeypatch.setattr(config, "MAX_FILE_BYTES", 10)
    with pytest.raises(DataLoadError, match="超过"):
        load_csv(b"a,b\n1,2\n3,4\n")


def test_too_many_rows_rejected(monkeypatch):
    monkeypatch.setattr(config, "MAX_ROWS", 2)
    with pytest.raises(DataLoadError, match="行数"):
        load_csv(b"a,b\n1,2\n3,4\n5,6\n")

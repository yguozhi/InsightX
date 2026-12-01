"""读取用户上传的 CSV，并做基本的安全检查。"""
import io

import pandas as pd

from insightx import config


class DataLoadError(Exception):
    """读取失败时抛出，消息可以直接展示给用户。"""


def load_csv(raw: bytes) -> pd.DataFrame:
    """把上传文件的原始字节读成 DataFrame。"""
    if len(raw) > config.MAX_FILE_BYTES:
        mb = config.MAX_FILE_BYTES // 1024 // 1024
        raise DataLoadError(f"文件超过 {mb}MB 的限制")
    if not raw.strip():
        raise DataLoadError("文件是空的")
    if b"\x00" in raw[:4096]:
        raise DataLoadError("这看起来不是文本格式的 CSV 文件")

    df = None
    for encoding in config.ENCODINGS:
        try:
            df = pd.read_csv(io.BytesIO(raw), encoding=encoding)
            break
        except UnicodeDecodeError:
            continue  # 这种编码不对，换下一种
        except (pd.errors.EmptyDataError, pd.errors.ParserError) as e:
            raise DataLoadError(f"CSV 格式有误：{e}") from e
    if df is None:
        raise DataLoadError("无法识别文件编码，请另存为 UTF-8 格式的 CSV")

    df.columns = [str(c).strip() for c in df.columns]  # 去掉列名首尾空格
    if len(df) == 0:
        raise DataLoadError("文件只有表头，没有数据行")
    if len(df) > config.MAX_ROWS:
        raise DataLoadError(f"行数超过 {config.MAX_ROWS} 行的限制")
    if df.shape[1] > config.MAX_COLS:
        raise DataLoadError(f"列数超过 {config.MAX_COLS} 列的限制")
    return df

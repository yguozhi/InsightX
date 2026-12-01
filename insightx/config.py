"""全局限制常量。集中放在这里，方便统一修改。"""

MAX_FILE_BYTES = 5 * 1024 * 1024  # 文件最大 5MB
MAX_ROWS = 50_000                 # 最多 5 万行
MAX_COLS = 100                    # 最多 100 列
ENCODINGS = ("utf-8-sig", "gbk")  # 依次尝试的编码

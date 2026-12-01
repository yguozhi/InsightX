"""生成示例电商订单数据。固定随机种子，每次结果一致。"""
import numpy as np
import pandas as pd

CATEGORY_BASE_PRICE = {
    "电子产品": 800, "家居": 200, "服饰": 150, "美妆": 100, "食品": 40,
}
REGIONS = ["华东", "华北", "华南", "西部"]


def generate_sample_orders(n_rows: int = 2000, seed: int = 42) -> pd.DataFrame:
    rng = np.random.default_rng(seed)

    days = rng.integers(0, 730, n_rows)  # 2024-01-01 起的两年
    dates = pd.Timestamp("2024-01-01") + pd.to_timedelta(days, unit="D")
    categories = rng.choice(
        list(CATEGORY_BASE_PRICE), n_rows, p=[0.15, 0.2, 0.25, 0.2, 0.2]
    )
    base = np.array([CATEGORY_BASE_PRICE[c] for c in categories])
    unit_price = np.round(base * rng.uniform(0.8, 1.2, n_rows), 2)
    quantity = rng.integers(1, 6, n_rows)
    discount = rng.choice([0, 0, 0, 0.05, 0.1, 0.2], n_rows)

    # 销售额：随时间缓慢增长，11 月有促销高峰
    growth = 1 + days / 1460 + np.where(dates.month == 11, 0.4, 0)
    sales = np.round(quantity * unit_price * (1 - discount) * growth, 2)

    # 约 2% 的地区故意留空，用来测试缺失值检测
    region = rng.choice(REGIONS, n_rows).astype(object)
    region[rng.random(n_rows) < 0.02] = np.nan

    df = pd.DataFrame({
        "order_date": dates.strftime("%Y-%m-%d"),  # 存成文本，和用户上传的 CSV 一致
        "category": categories,
        "region": region,
        "quantity": quantity,
        "unit_price": unit_price,
        "discount": discount,
        "sales": sales,
    })
    df = df.sort_values("order_date", kind="stable").reset_index(drop=True)
    df.insert(0, "order_id", [f"ORD{i + 1:05d}" for i in range(len(df))])
    return df

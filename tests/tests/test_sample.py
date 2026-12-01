from insightx.data.sample import generate_sample_orders


def test_row_count_and_columns():
    df = generate_sample_orders(n_rows=100)
    assert len(df) == 100
    assert list(df.columns) == [
        "order_id", "order_date", "category", "region",
        "quantity", "unit_price", "discount", "sales",
    ]


def test_same_seed_same_data():
    a = generate_sample_orders(n_rows=50, seed=1)
    b = generate_sample_orders(n_rows=50, seed=1)
    assert a.equals(b)


def test_has_some_missing_regions():
    df = generate_sample_orders(n_rows=2000)
    assert 0 < df["region"].isna().sum() < 200


def test_sales_are_positive():
    assert (generate_sample_orders(n_rows=500)["sales"] > 0).all()

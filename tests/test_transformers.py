import pandas as pd

from core.transformers import clean_orders


def test_clean_orders_applies_business_rules():
    source = pd.DataFrame(
        {
            "order_id": [1, 2, 3],
            "customer_id": [101, 102, 103],
            "customer_name": ["Alice", " Rahul ", "Priya"],
            "order_amount": [1200, None, 850],
            "order_date": ["2026-07-01", "2026-07-02", "2026-07-03"],
        }
    )

    result = clean_orders(source)

    assert result["customer_name"].tolist() == ["ALICE", "RAHUL", "PRIYA"]
    assert result["order_amount"].tolist() == [1200.0, 0.0, 850.0]
    assert result["discount"].tolist() == [100.0, 0.0, 0.0]
    assert result["final_amount"].tolist() == [1100.0, 0.0, 850.0]

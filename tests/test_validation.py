import pandas as pd
import pytest

from core.validation import validate_cleaned_orders


def test_validation_rejects_duplicate_order_ids():
    df = pd.DataFrame(
        {
            "order_id": [1, 1],
            "customer_id": [101, 102],
            "customer_name": ["A", "B"],
            "order_amount": [100.0, 200.0],
            "order_date": [pd.Timestamp("2026-01-01").date()] * 2,
            "discount": [0.0, 0.0],
            "final_amount": [100.0, 200.0],
            "load_date": [pd.Timestamp("2026-01-02").date()] * 2,
        }
    )

    with pytest.raises(ValueError, match="Duplicate order_id"):
        validate_cleaned_orders(df)

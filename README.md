# Multi-Platform Data Engineering Demo

This repository runs the same pandas transformation against either Databricks or Snowflake.

## ETL rule

- Null `order_amount` becomes `0`.
- `customer_name` becomes uppercase.
- Orders above `1000` receive a fixed `100` discount.
- `final_amount = order_amount - discount`.
- `load_date` is the current date.

## Setup

```bash
python3 -m venv venv
source venv/bin/activate
python -m pip install -r requirements.txt
cp .env.example .env
```

Fill `.env` with your own connection details. Never commit `.env`.

### Databricks OAuth

Install and authenticate the Databricks CLI first:

```bash
brew tap databricks/tap
brew trust databricks/tap
brew install databricks
databricks auth login --host https://<your-host>
```

Run `sql/databricks_setup.sql` in Databricks SQL Editor, then:

```bash
python -m platforms.databricks.connection_test
python -m platforms.databricks.main
# or
python main.py --platform databricks
```

### Snowflake

Run `sql/snowflake_setup.sql` in a Snowflake worksheet. Add Snowflake values to `.env`, then:

```bash
python -m platforms.snowflake.connection_test
python -m platforms.snowflake.main
# or
python main.py --platform snowflake
```

## Tests

```bash
pytest -q
```

## Verify output

Databricks:

```sql
SELECT * FROM workspace.data_engineering_demo.cleaned_orders ORDER BY order_id;
```

Snowflake:

```sql
SELECT * FROM RETAIL_DB.DATA_ENGINEERING_DEMO.CLEANED_ORDERS ORDER BY ORDER_ID;
```

The original uploaded code is retained as `original_working_code.zip` for reference.

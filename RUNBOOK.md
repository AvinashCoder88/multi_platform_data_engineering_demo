# Runbook

## 1. Activate Python

```bash
cd multi_platform_data_engineering_demo
python3 -m venv venv
source venv/bin/activate
python -m pip install -r requirements.txt
```

## 2. Configure secrets

```bash
cp .env.example .env
```

Edit `.env`. Do not paste secrets into chat or commit them to Git.

## 3. Databricks

1. Run `sql/databricks_setup.sql`.
2. Log in with the Databricks CLI OAuth flow.
3. Test:

```bash
python -m platforms.databricks.connection_test
```

4. Run:

```bash
python main.py --platform databricks
```

## 4. Snowflake

1. Run `sql/snowflake_setup.sql`.
2. Test:

```bash
python -m platforms.snowflake.connection_test
```

3. Run:

```bash
python main.py --platform snowflake
```

## 5. Troubleshooting

- `ModuleNotFoundError`: activate `venv` and reinstall requirements.
- Missing environment variable: confirm `.env` is in the repository root.
- Unresolved column: compare the source table definition with the SELECT statement.
- Authentication failure: regenerate credentials or repeat the OAuth login.
- Destination mismatch: run `DESCRIBE TABLE` and ensure it has the eight output columns.

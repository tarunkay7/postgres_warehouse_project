# postgres_warehouse_project

dbt models (`foodflow/`) on a Postgres warehouse.

## Layout
- `foodflow/` - dbt project: `models/sources` (raw), `models/staging`, `models/analytics` (dims, facts, marts), `macros/`
- `scripts/test_db_connection.py` - quick check that the database is reachable

## Setup
```
uv sync
```
Set `PGPASSWORD` (and other connection values) in a `.env` file. Never commit it.

## Run
```
cd foodflow
uv run dbt build
```

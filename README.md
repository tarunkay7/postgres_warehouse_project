# postgres_warehouse_project

dbt models (`foodflow/`) and Great Expectations data-quality checks (`scripts/`) on a Postgres warehouse.

## Layout
- `foodflow/` - dbt project: `models/sources` (raw), `models/staging`, `models/analytics` (dims, facts, marts), `macros/`
- `scripts/` - Great Expectations setup and validation scripts (run from inside `scripts/`)

## Setup
```
uv sync
```
Set `PGPASSWORD` (and other connection values) in a `.env` file. Never commit it.

## Run
```
cd foodflow
uv run dbt build
cd ../scripts
uv run python run_gx_validation.py
```

# MFG-CP-01 – Material Requirements Planning API

## 1. Project overview

Flask REST API for item master maintenance, BOM management, MPS CSV import,
MRP execution, planned-order retrieval, exception retrieval, and run comparison.

## 2. Technology stack

Python, Flask, Flask-SQLAlchemy, Flask-Migrate/Alembic, SQLAlchemy, MySQL,
PyMySQL, python-dotenv, pytest, and Postman.

## 3. Setup (Windows PowerShell)

```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Create a local `.env` from the template:

```powershell
Copy-Item .env.example .env
notepad .env
```

Set `DATABASE_URL` to your MySQL connection string and set a strong `SECRET_KEY`.
URL-encode special characters in the database password (for example, `@` becomes
`%40`). Never commit or share `.env`.

Create the database once in MySQL:

```sql
CREATE DATABASE cp_mrp_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

## 4. Database migrations

The repository already contains a migration history. Do **not** run `flask db init`
again. Apply migrations with:

```powershell
.\.venv\Scripts\python.exe -m flask --app app db upgrade
```

To inspect migration state:

```powershell
.\.venv\Scripts\python.exe -m flask --app app db current
.\.venv\Scripts\python.exe -m flask --app app db history
```

If tables already exist but Alembic reports an inconsistent revision, stop and
inspect the database before stamping or dropping anything.

## 5. Run the API

```powershell
py -3.14 -m flask --app app run --debug
```

Base URL: `http://127.0.0.1:5000`

## 6. API endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| PUT | `/api/v1/items/{item_id}` | Create or update item |
| PUT | `/api/v1/bom/{parent_item}/lines` | Replace BOM lines |
| POST | `/api/v1/mps/import` | Import MPS CSV (`file` form field) |
| POST | `/api/v1/mrp/runs` | Start full or net-change MRP run |
| GET | `/api/v1/mrp/runs/{run_id}/planned-orders` | Retrieve planned orders; optional `item_id` |
| GET | `/api/v1/mrp/runs/{run_id}/exceptions` | Retrieve run exceptions |
| GET | `/api/v1/mrp/runs/{run_id}/diff?against={run_id}` | Compare requirement rows |

### Item request example

```json
{
  "description": "Finished Product",
  "make_or_buy": "make",
  "lot_size_rule": "L4L",
  "lead_time_days": 7,
  "foq_qty": null,
  "poq_periods": null,
  "safety_stock": 10,
  "moq": 1,
  "unit_cost": 100
}
```

### BOM request example

```json
[
  {
    "child_item": "COMP-001",
    "qty_per": 2,
    "scrap_pct": 5,
    "operation_seq": 1,
    "effective_from": "2026-01-01",
    "effective_to": null
  }
]
```

### MPS CSV format

The exact header order is `item_id,week_start,quantity`. `week_start` must be a Monday.

```csv
item_id,week_start,quantity
FG-001,2026-12-21,100
```

Upload as multipart form-data using the key `file`.

### Start an MRP run

```json
{
  "mode": "full",
  "horizon_weeks": 26
}
```

Allowed modes: `full`, `net_change`.

**Implementation note:** Both modes currently execute a deterministic full recalculation.
A selective net-change run requires persisted input snapshots/change tracking, which is
not represented by the current schema; it must not be described as selective until that
data model is added.

## 7. Tests

```powershell
.\.venv\Scripts\python.exe -m pytest .\tests -v
```

Acceptance coverage includes:
- T-01 BOM explosion with scrap
- T-02 L4L lot sizing
- T-03 FOQ lot sizing
- T-04 safety stock
- T-05 BOM effectivity
- T-06 shortage and past-due exceptions
- T-07 BOM cycle detection
- T-08 deterministic planning output

## 8. Postman

Import `MFG-CP-01.postman_collection.json` into Postman. The collection uses a
`baseUrl` variable set to `http://127.0.0.1:5000`. Run **Start MRP Run** first,
then use its returned `run_id` in the GET requests.

## 9. Security

Keep `.env` private. The repository includes `.env.example` only. Rotate any
database password or secret key that has been pasted into a chat, ticket, or
repository.

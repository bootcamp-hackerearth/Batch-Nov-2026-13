# MFG-CP-01 – Material Requirements Planning API

## 1. Project Overview

MFG-CP-01 is a Flask REST API for Material Requirements Planning (MRP).

The application supports item master maintenance, Bill of Materials (BOM) management, Master Production Schedule (MPS) CSV import, MRP execution, planned-order retrieval, exception retrieval, and MRP run comparison.

## 2. Technology Stack

- Python 3.14
- Flask
- Flask-SQLAlchemy
- Flask-Migrate / Alembic
- SQLAlchemy
- MySQL
- PyMySQL
- python-dotenv
- Pytest
- Postman

## 3. Prerequisites

Install the following software before running the project:

1. Python 3.14
2. MySQL Server
3. MySQL Workbench (optional)
4. Postman (for API testing)

Ensure Python and MySQL are installed and MySQL Server is running.

## 4. Project Setup (Windows PowerShell)

### Step 1: Extract the Project

Extract the project ZIP file.

Open PowerShell or VS Code terminal inside the `MFG-CP-01` project folder.

### Step 2: Create a Virtual Environment

```powershell
py -3.14 -m venv .venv
```

### Step 3: Install Dependencies

```powershell
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

## 5. MySQL Database Configuration

### Step 1: Create the Database

Open MySQL Workbench or MySQL command line and execute:

```sql
CREATE DATABASE cp_mrp_db
CHARACTER SET utf8mb4
COLLATE utf8mb4_unicode_ci;
```

### Step 2: Configure Environment Variables

Create a `.env` file from the provided template.

```powershell
Copy-Item .env.example .env
notepad .env
```

Update the database credentials and secret key:

```env
DATABASE_URL=mysql+pymysql://USERNAME:PASSWORD@localhost:3306/cp_mrp_db
SECRET_KEY=your-strong-secret-key
```

Replace `USERNAME` and `PASSWORD` with your MySQL credentials.

If the database password contains special characters, URL-encode them. For example, `@` should be represented as `%40`.

**Important:** Never upload or share your `.env` file. Only `.env.example` should be included in the project ZIP.

## 6. Database Migrations

The project already contains migration files.

Do not run `flask db init` or create new migrations during normal setup.

Apply the existing migrations:

```powershell
.\.venv\Scripts\python.exe -m flask --app app db upgrade
```

To check the current migration version:

```powershell
.\.venv\Scripts\python.exe -m flask --app app db current
```

## 7. Seed the Database

After successfully applying migrations, populate the database with sample data.

Run:

```powershell
.\.venv\Scripts\python.exe .\scripts\seed.py
```

The seed script generates:

- 2,000 items
- 2,105 BOM lines
- 2,000 inventory records
- 2,600 MPS records
- 26-week MPS planning horizon

**Important:** Run the seed script only once on an empty database. It checks for existing or partial data and stops to prevent duplicate records.

## 8. Run the Flask Application

Start the application using:

```powershell
.\.venv\Scripts\python.exe -m flask --app app run --debug
```

The API will be available at:

`http://127.0.0.1:5000`

Keep the terminal running while testing the APIs.

## 9. API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| PUT | `/api/v1/items/{item_id}` | Create or update item |
| PUT | `/api/v1/bom/{parent_item}/lines` | Replace BOM lines |
| POST | `/api/v1/mps/import` | Import MPS CSV |
| POST | `/api/v1/mrp/runs` | Start MRP run |
| GET | `/api/v1/mrp/runs/{run_id}/planned-orders` | Retrieve planned orders |
| GET | `/api/v1/mrp/runs/{run_id}/exceptions` | Retrieve exceptions |
| GET | `/api/v1/mrp/runs/{run_id}/diff?against={run_id}` | Compare MRP runs |

### Item Request Example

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

### BOM Request Example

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

### MPS CSV Format

The CSV file must contain the following headers in the exact order:

```csv
item_id,week_start,quantity
FG-001,2026-12-21,100
```

The `week_start` value must be a Monday.

Upload the CSV using multipart form-data with the key `file`.

### Start an MRP Run

```json
{
  "mode": "full",
  "horizon_weeks": 26
}
```

Supported modes:

- `full`
- `net_change`

**Implementation Note:** Both modes currently execute a deterministic full recalculation. Selective net-change processing requires persisted input snapshots and change tracking, which are not currently implemented.

## 10. MRP Features

The application supports:

- BOM explosion with scrap percentage
- Lot-for-Lot (L4L) planning
- Fixed Order Quantity (FOQ) planning
- Period Order Quantity (POQ) planning
- Safety stock calculation
- BOM effectivity validation
- Shortage and past-due exception handling
- BOM cycle detection
- Reproducible MRP execution

## 11. Automated Testing

The project includes automated acceptance tests using Pytest.

Run the tests:

```powershell
.\.venv\Scripts\python.exe -m pytest .\tests -v
```

The acceptance tests cover:

- T-01: BOM explosion with scrap
- T-02: Lot-for-Lot calculation
- T-03: Fixed Order Quantity calculation
- T-04: Safety stock
- T-05: BOM effectivity
- T-06: Shortage exception
- T-07: BOM cycle rejection
- T-08: Reproducibility

Expected result: 8 tests passed.

## 12. Postman Testing

1. Open Postman.
2. Import `MFG-CP-01.postman_collection.json`.
3. Check that the `baseUrl` variable is set to `http://127.0.0.1:5000`.
4. Start the Flask application.
5. Execute the API requests.

Run **Start MRP Run** first.

Copy the returned `run_id` and use it in the planned-orders, exceptions, and diff requests.

## 13. Error Handling

The API includes validation and error handling for invalid requests.

Common expected responses include:

- 400 – Invalid CSV header or request format.
- 404 – Requested resource or MRP run not found.
- 409 – Another MRP run is already running.
- 422 – Invalid input values, lot-size configuration, BOM cycle, or other validation errors.

## 14. Security

- Database credentials are stored in `.env`.
- The secret key is configured through environment variables.
- `.env` must never be committed to GitHub or shared in the ZIP.
- `.env.example` provides the configuration template.
- `.gitignore` excludes sensitive files, virtual environments, caches, and local database files.

## 15. Conclusion

MFG-CP-01 implements the backend for a Material Requirements Planning application using Flask and MySQL.

It provides database management, REST API endpoints, MRP calculations, input validation, automated testing, and Postman integration.

This backend serves as the foundation for future frontend integration.
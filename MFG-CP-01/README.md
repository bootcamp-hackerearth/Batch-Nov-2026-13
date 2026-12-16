# MFG-CP-01 – Material Requirements Planning API

## 1. Project Overview

MFG-CP-01 is a Flask-based Material Requirements Planning (MRP) API.

The application supports:
- Item creation and updates
- Bill of Materials (BOM) management
- Master Production Schedule (MPS) CSV import
- MRP execution
- Planned order retrieval
- MRP exception retrieval
- Comparison of two MRP runs

## 2. Technology Stack

- Python
- Flask
- SQLAlchemy
- Flask-Migrate
- MySQL
- PyMySQL
- python-dotenv
- Postman

## 3. Project Setup

### Prerequisites

- Python installed
- MySQL Server installed and running
- Postman installed

### Create and activate virtual environment

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

### Install dependencies

```powershell
python -m pip install Flask Flask-SQLAlchemy Flask-Migrate PyMySQL python-dotenv
```

## 4. Environment Configuration

Create a `.env` file in the project root.

Add the following variables:

```env
DB_PASSWORD=your_mysql_password
SECRET_KEY=your_secret_key
```

Replace the placeholder values with your local configuration.

Do not commit `.env` or expose its secret values.

## 5. Database Configuration

Create the MySQL database:

```sql
CREATE DATABASE mfg_cp_01;
```

The application uses the following database configuration:

- Database: mfg_cp_01
- Username: root
- Host: localhost
- Port: 3306

The database password is loaded from `.env`.

## 6. Database Migrations

Initialize migrations only if the migrations directory does not already exist:

```powershell
python -m flask --app app db init
```

Generate a migration when model or schema changes are made:

```powershell
python -m flask --app app db migrate -m "Initial migration"
```

Apply migrations:

```powershell
python -m flask --app app db upgrade
```

Check the current migration:

```powershell
python -m flask --app app db current
```

## 7. Run the Application

```powershell
python app.py
```

The Flask development server runs at:

`http://127.0.0.1:5000`

## 8. API Endpoints

All endpoints use the `/api/v1` prefix.

| Method | Endpoint | Description |
|---|---|---|
| PUT | `/api/v1/items/{item_id}` | Create or update an item |
| PUT | `/api/v1/bom/{parent_item}/lines` | Replace BOM lines |
| POST | `/api/v1/mps/import` | Import MPS data from CSV |
| POST | `/api/v1/mrp/runs` | Start an MRP run |
| GET | `/api/v1/mrp/runs/{run_id}/planned-orders` | Get planned orders |
| GET | `/api/v1/mrp/runs/{run_id}/exceptions` | Get MRP exceptions |
| GET | `/api/v1/mrp/runs/{run_id}/diff?against={other_run_id}` | Compare two MRP runs |

### 8.1 Create or Update Item

Method: `PUT`

Endpoint:

`/api/v1/items/{item_id}`

Example request:

```json
{
  "description": "Finished Product",
  "make_or_buy": "make",
  "lot_size_rule": "L4L",
  "lead_time": 7,
  "foq_qty": null,
  "poq_periods": null,
  "safety_stock": 10,
  "moq": 1,
  "unit_cost": 100
}
```

Supported lot size rules: `L4L`, `FOQ`, `POQ`.

### 8.2 Replace BOM Lines

Method: `PUT`

Endpoint:

`/api/v1/bom/{parent_item}/lines`

Example request:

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

### 8.3 Import MPS CSV

Method: `POST`

Endpoint:

`/api/v1/mps/import`

Send a multipart form-data request with the key `file` and attach a CSV file.

Required CSV columns, in this order:

```csv
item_id,week_start,quantity
```

The week_start date must be a Monday.

### 8.4 Start MRP Run

Method: `POST`

Endpoint:

`/api/v1/mrp/runs`

Example request:

```json
{
  "mode": "full",
  "horizon_weeks": 26
}
```

Supported modes: `full`, `net_change`.

The response contains the MRP run details, including the run ID.

### 8.5 Get Planned Orders

Method: `GET`

Endpoint:

`/api/v1/mrp/runs/{run_id}/planned-orders`

Optional query parameter: `item_id`.

### 8.6 Get MRP Exceptions

Method: `GET`

Endpoint:

`/api/v1/mrp/runs/{run_id}/exceptions`

Returns exceptions for the specified MRP run.

### 8.7 Compare MRP Runs

Method: `GET`

Endpoint:

`/api/v1/mrp/runs/{run_id}/diff?against={other_run_id}`

Returns added, removed, and changed requirement records.

## 9. API Testing with Postman

The exported Postman collection is available in:

`MFG-CP-01.postman_collection.json`

To test the APIs:

1. Open Postman.
2. Import the collection JSON file.
3. Start the Flask application.
4. Set the request base URL to `http://127.0.0.1:5000`.
5. Execute the requests in the collection.

For MRP GET requests, use valid run IDs returned by the MRP run endpoint.

## 10. Testing

Run the project tests using:

```powershell
python -m pytest -v
```

## 11. Security Notes

- Keep `.env` private.
- Do not commit database passwords or secret keys.
- Use environment variables for sensitive configuration.
- Do not share credentials in Postman exports.


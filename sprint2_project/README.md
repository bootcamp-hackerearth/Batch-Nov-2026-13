# MRP Project – Sprint 2

## Overview
Material Requirements Planning (MRP) project developed using Python, Flask, MySQL, and SQLAlchemy.

## Sprint 2 – Day 16
Implemented the Item Master and Bill of Materials (BOM) database models.

## Technologies
- Python 3.12
- Flask
- Flask-SQLAlchemy
- MySQL 8.0
- PyMySQL
- pytest

## Database Tables

### 1. item
Stores item master information, including:
- Item ID and description
- Make or buy
- Lot sizing rules
- Lead time
- Safety stock
- Minimum order quantity
- Unit cost

### 2. bom_line
Stores Bill of Materials information, including:
- Parent item
- Child item
- Quantity per
- Scrap percentage
- Operation sequence
- Effective dates

## Project Structure
- `app/` – Flask application and SQLAlchemy models
- `tests/` – Automated tests
- `requirements.txt` – Python dependencies
- `.env.example` – Sample environment configuration

## Setup

1. Create and activate a virtual environment.
2. Install dependencies using `pip install -r requirements.txt`.
3. Create the MySQL database `mrp_db`.
4. Configure your local `.env` file using `.env.example`.
5. Run tests using `pytest -v`.

## Test Results
11 automated tests passed for model structure, primary keys, foreign keys, and check constraints.

## Day 17 – MPSLine and Inventory Models

Implemented two additional SQLAlchemy models:

### MPSLine
- Stores weekly production plans.
- Uses `mps_line_id` as the primary key.
- References the Item table through `item_id`.
- Stores week start date, planned quantity, and source.

### Inventory
- Stores current stock information.
- Uses `item_id` as its primary key and foreign key.
- Stores on-hand quantity.
- Stores scheduled receipts using MySQL JSON.
- Stores inventory timestamp.

### Database
Created and verified the following MySQL tables:
- item
- bom_line
- mps_line
- inventory

### Testing
- 19 pytest tests passed.
- Python to MySQL connection verified.

## Day 18 – MRP Run and Requirement Models

### Completed Tasks

- Created the `MRPRun` SQLAlchemy model.
- Created the `Requirement` SQLAlchemy model.
- Registered both models in `app/models/__init__.py`.
- Created the `mrp_run` table in MySQL.
- Created the `requirement` table in MySQL.
- Added primary key, composite primary key, foreign key, and CHECK constraints.

### Database Tables

**mrp_run**
- Primary key: `run_id`
- Stores MRP execution mode, planning horizon, timestamps, and status.
- CHECK constraints validate mode, status, and planning horizon.

**requirement**
- Composite primary key: `run_id`, `item_id`, `week_start`
- Foreign keys reference `mrp_run` and `item`.
- Stores gross requirements, scheduled receipts, projected stock, net requirements, planned receipts, and release week.

### Testing

- Total tests: 26
- Passed: 26
- Failed: 0

Command used:

```bash
pytest -v
```

### MySQL Verification

Verified all six project tables:

1. `item`
2. `bom_line`
3. `mps_line`
4. `inventory`
5. `mrp_run`
6. `requirement`

**Status:** Day 18 model implementation and MySQL table creation completed successfully.

## Day 19 – Exception Model and Items API

### 1. Exception Model
- Created the `MRPException` SQLAlchemy model.
- Added the `exception` MySQL table.
- Added a foreign key from `run_id` to `mrp_run.run_id`.
- Added a CHECK constraint for exception types: `shortage` and `past_due`.

### 2. Items API
- Implemented `PUT /api/v1/items/<item_id>`.
- Supports creating a new item and updating an existing item.
- Validates `lot_size_rule` (`L4L`, `FOQ`, `POQ`).
- Validates `lead_time_days` (0–365).
- Returns HTTP 422 for invalid values.

### 3. Testing
- Added API tests for item creation, updating, and validation errors.
- Verified the complete test suite.

**Test result:** 32 passed.



## Day 20 – BOM Replacement and MPS CSV Import

### 1. BOM API
Implemented `PUT /api/v1/bom/<parent_item>/lines`.

Features:
- Replaces BOM lines for a parent item.
- Validates child items, quantities, and scrap percentages.
- Detects circular BOM relationships.
- Recomputes item low-level codes.
- Returns HTTP 422 for cycles and invalid scrap percentages.

### 2. MPS CSV Import API
Implemented `POST /api/v1/mps/import`.

Features:
- Accepts CSV file uploads.
- Validates required CSV headers:
  - item_id
  - week_start
  - quantity
  - source
- Imports valid MPS records.
- Counts rejected rows.
- Returns HTTP 400 for invalid CSV headers.

### 3. Testing

Added:
- `tests/test_bom_api.py`
- `tests/test_mps_api.py`

Complete test suite:

```bash
pytest -v
```

**Result: 40 tests passed, 0 failed.**

## Day 21 – MRP Run API and Database Migrations

### 1. Flask-Migrate Integration
- Installed and configured Flask-Migrate.
- Initialized the migrations directory.
- Generated the initial migration for all seven MRP database tables.
- Established the existing `mrp_db` schema as the migration baseline.

### 2. MRP Run API
Implemented `POST /api/v1/mrp/runs`.

Features:
- Starts an MRP calculation.
- Supports `full` and `net_change` modes.
- Validates the planning horizon.
- Prevents a new run when another run is already running.
- Tracks run status.

### 3. Planned Orders API
Implemented `GET /api/v1/mrp/runs/<run_id>/planned-orders`.

Features:
- Retrieves planned requirements for an MRP run.
- Supports optional filtering by `item_id`.
- Returns 404 for an unknown run.

### 4. Exceptions API
Implemented `GET /api/v1/mrp/runs/<run_id>/exceptions`.

Features:
- Retrieves exceptions associated with an MRP run.
- Returns 404 for an unknown run.

### 5. MRP Run Diff API
Implemented `GET /api/v1/mrp/runs/<run_id>/diff?against=<run_id>`.

Features:
- Compares two MRP runs.
- Identifies added, removed, and changed requirement records.
- Verified reproducibility by comparing two runs with identical inputs.

### 6. Testing

Complete test suite:

```bash
pytest -v
```

**Result: 52 tests passed, 0 failed.**

Three non-blocking `datetime.utcnow()` deprecation warnings remain.

### Status
Day 21 API implementation, migration setup, and automated testing completed. SQL aggregates and remaining acceptance-test coverage are subject to verification.


## Day 22 – SQL JOINs and MRP Run APIs

### MRP Project Tasks

Implemented and verified the following APIs:

1. `GET /api/v1/mrp/runs/{run_id}/exceptions`
   - Retrieves shortages and past-due exceptions for an MRP run.
   - Returns 404 if the MRP run does not exist.

2. `GET /api/v1/mrp/runs/{run_id}/diff?against={run_id}`
   - Compares requirements between two MRP runs.
   - Returns added, removed, and changed records.
   - Returns 404 if either MRP run does not exist.

### Verification

- Successfully created MRP runs.
- Verified the Exceptions API.
- Verified the Diff API using two valid runs.
- Verified 404 responses for unknown runs.
- Full automated test suite: **54 passed**.

### Test Coverage

Added tests:
- `test_get_exceptions_unknown_run`
- `test_get_run_diff_unknown_run`


## Day 23 – MRP Acceptance Tests (T-01 to T-04)

### Acceptance Tests Implemented

1. **T-01: BOM Explosion with Scrap**
   - Verified parent demand of 100.
   - Component quantity per parent: 2.
   - Scrap percentage: 5%.
   - Expected component gross requirement: 210.

2. **T-02: Lot-for-Lot (L4L)**
   - Verified net requirement of 37.
   - Planned receipt: 37.

3. **T-03: Fixed Order Quantity (FOQ)**
   - Verified net requirement of 37.
   - Fixed order quantity: 50.
   - Planned receipt: 50.

4. **T-04: Safety Stock**
   - Gross requirement: 30.
   - On-hand inventory: 10.
   - Safety stock: 15.
   - Net requirement: 35.
   - Planned receipt: 35.
   - Projected on-hand: 15.

### Test Verification

- MRP engine tests: 9 passed.
- Complete project test suite: 58 passed.
- SQLite test database verified through a safety assertion.
- MySQL project database protected from test cleanup.

### Result

Acceptance tests T-01 through T-04 passed successfully.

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
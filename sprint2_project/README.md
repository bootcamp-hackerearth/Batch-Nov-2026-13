# MRP Sprint 2 – Flask REST API

## 1. Project Description

This project is part of the Material Requirements Planning (MRP) application, MFG-CP-01.

Sprint 2 focuses on developing a Flask REST API connected to a MySQL database. The application manages item details, Bill of Materials (BOM), Master Production Schedule (MPS), inventory, and Material Requirements Planning (MRP) runs.

The backend provides APIs for managing production data, calculating material requirements, generating planned orders, handling exceptions, and comparing MRP runs.

## 2. Technologies Used

- Python 3.12
- Flask
- MySQL
- Flask-SQLAlchemy
- Flask-Migrate
- SQLAlchemy
- PyMySQL
- Python-dotenv
- Postman
- Pytest

## 3. Project Structure

```text
sprint2_project/
│
├── app/
│   ├── __init__.py
│   ├── config.py
│   ├── models/
│   ├── routes/
│   │   ├── items.py
│   │   ├── bom.py
│   │   ├── mps.py
│   │   └── mrp.py
│   └── services/
│       └── mrp_engine.py
│
├── migrations/
├── tests/
├── .env
├── .env.example
├── .gitignore
├── requirements.txt
├── seed_data.sql
├── valid_mps.csv
├── invalid_mps.csv
├── MRP.postman_collection.json
└── README.md
```

## 4. Database Tables

The project uses seven main application tables:

1. `item` – Stores item details, lot sizing rules, and lead times.
2. `bom_line` – Stores Bill of Materials components and their quantities.
3. `mps_line` – Stores Master Production Schedule details.
4. `inventory` – Stores available inventory and stock information.
5. `mrp_run` – Stores MRP run information.
6. `requirement` – Stores calculated material requirements and planned orders.
7. `exception` – Stores MRP planning exceptions.

Flask-Migrate also maintains an `alembic_version` table to track database migrations.

## 5. Project Setup

### Step 1: Open the Project

Extract the project and open the `sprint2_project` folder in VS Code.

Open the terminal inside this folder.

### Step 2: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 3: Activate the Virtual Environment

For Windows:

```bash
venv\Scripts\activate
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

## 6. MySQL Database Configuration

Create the project database in MySQL:

```sql
CREATE DATABASE mrp_db;
```

Create a `.env` file inside the `sprint2_project` folder.

Configure the database URL and secret key:

```env
DATABASE_URL=mysql+pymysql://USERNAME:PASSWORD@localhost:3306/mrp_db
SECRET_KEY=your-secret-key
```

Replace `USERNAME` and `PASSWORD` with your MySQL credentials.

The application loads these environment variables using Python-dotenv.

**Security:** Never commit your actual `.env` file, database password, or secret key to GitHub. Use `.env.example` as a configuration template.

## 7. Database Migrations

The project uses Flask-Migrate and Alembic to manage database schema changes.

The migrations folder is already included in the project.

To check the current migration:

```bash
flask --app app db current
```

To check available migration heads:

```bash
flask --app app db heads
```

When making new model changes, generate and apply a migration:

```bash
flask --app app db migrate -m "Describe schema changes"
flask --app app db upgrade
```

**Note:** Run `flask db init` only when setting up migrations for the first time. Do not initialize migrations again when the migrations folder already exists.

## 8. Running the Flask Application

Activate the virtual environment and make sure you are inside the `sprint2_project` folder.

Start the application using:

```bash
flask --app app run --debug
```

The Flask development server will start at:

```text
http://127.0.0.1:5000
```

The application uses the Flask application factory defined in `app/__init__.py`.

## 9. API Features

The application provides the following major API operations:

### Items API
- Create and update item details.
- Validate item information.
- Manage lot sizing rules and lead times.

### BOM API
- Manage Bill of Materials components.
- Replace BOM lines for a parent item.
- Validate quantities, scrap percentages, and effectivity dates.
- Detect circular BOM relationships.

### MPS API
- Import production schedule data through CSV files.
- Validate CSV headers and input data.
- Handle invalid CSV uploads.

### MRP API
- Create full and net-change MRP runs.
- Calculate material requirements.
- Retrieve planned orders.
- Retrieve MRP exceptions.
- Compare two MRP runs.

Refer to the Flask route definitions and `MRP.postman_collection.json` for exact endpoint URLs, HTTP methods, and request formats.

## 10. API Validation and Error Handling

The application includes input validation and error handling.

Expected error responses include:

- `400 Bad Request` – Invalid request data or CSV header.
- `404 Not Found` – Requested resource or MRP run does not exist.
- `409 Conflict` – An MRP run is already running.
- `422 Unprocessable Entity` – Invalid input values, such as an invalid lot rule, lead time, BOM cycle, or scrap percentage.

## 11. MRP Calculation Requirements

The MRP engine supports:

- BOM explosion and component requirements.
- Scrap percentage calculations.
- Lot-for-Lot (L4L) planning.
- Fixed Order Quantity (FOQ) planning.
- Period Order Quantity (POQ) planning.
- Safety stock calculation.
- BOM effectivity validation.
- Lead-time-based planning.
- Inventory and net requirement calculations.
- Shortage and past-due exception handling.
- BOM cycle detection.
- Reproducibility of MRP runs.

## 12. Automated Testing

The project uses Pytest for automated testing.

The acceptance tests cover the following requirements:

| Test ID | Description |
|---|---|
| T-01 | Scrap BOM explosion |
| T-02 | Lot-for-Lot calculation |
| T-03 | Fixed Order Quantity calculation |
| T-04 | Safety stock |
| T-05 | BOM effectivity |
| T-06 | Shortage exception |
| T-07 | Cycle rejection |
| T-08 | Reproducibility |

Run the complete test suite from the `sprint2_project` folder:

```bash
pytest -v
```

The project test suite previously completed with **62 passing tests**.

## 13. Postman API Testing

The project includes a Postman collection:

`MRP.postman_collection.json`

Import this file into Postman to test the APIs.

The collection includes requests for:

- Update Item
- Replace BOM Lines
- Import MPS CSV
- Create MRP Run
- Get Planned Orders
- Get MRP Exceptions
- Compare MRP Runs

Configure the collection variables:

```text
base_url = http://127.0.0.1:5000
item_id = RM001
parent_item = FG001
```

The MRP run ID can be captured from the Create MRP Run response and used in subsequent requests.

The project also includes:

- `valid_mps.csv` – Sample CSV with valid MPS data.
- `invalid_mps.csv` – Sample CSV with an invalid header for validation testing.

## 14. Security

- Database credentials are stored in the local `.env` file.
- The secret key is loaded through environment variables.
- `.env` is excluded from Git using `.gitignore`.
- `.env.example` provides a safe configuration template.
- The virtual environment and generated cache files are excluded from version control.

## 15. Conclusion

Sprint 2 develops the backend API for the MFG-CP-01 Material Requirements Planning application using Flask and MySQL.

The application provides database management, REST API endpoints, MRP calculations, input validation, exception handling, database migrations, automated testing, and Postman API verification.

This backend serves as the foundation for further development and frontend integration in the upcoming sprint.
# Manufacturing – Production Planning & Scheduling (MFG-CP-01)

## 1. Project Overview

MFG-CP-01 is a Manufacturing Production Planning and Scheduling project based on Material Requirements Planning (MRP).

The project focuses on managing the materials and components required for bicycle manufacturing.

It uses Python Flask for backend API development and MySQL for storing manufacturing data.

The system is designed to manage items, Bill of Materials (BOM), production schedules, inventory, MRP runs, material requirements and planned orders.

**Current project coverage: W4D1 to W5D1 (Sprint 2).**

---

## 2. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | REST API development |
| MySQL | Database management |
| SQL | Database queries and operations |
| Flask-SQLAlchemy | Database ORM |
| Postman | API testing |
| Git and GitHub | Version control |
| VS Code | Code editor |

---

## 3. How the Project Works

The project follows a manufacturing material-planning workflow.

### Step 1: Item Management

The system stores information about manufacturing items, such as:

- Mountain Bicycle
- Road Bicycle
- City Bicycle
- Frame
- Wheels
- Tyres
- Handlebar
- Seat
- Brake Set
- Chain

Each item has details such as item code, item name, item type, lead time and lot-sizing rule.

### Step 2: Bill of Materials (BOM)

The BOM defines which components are required to manufacture a finished product.

Example:

| Component | Quantity Required |
|---|---:|
| Frame | 1 |
| Wheels | 2 |
| Tyres | 2 |
| Handlebar | 1 |
| Seat | 1 |
| Brake Set | 1 |
| Chain | 1 |

If the production schedule requires 10 Mountain Bicycles, the BOM helps calculate the required component quantities.

### Step 3: Master Production Schedule (MPS)

The MPS stores planned production quantities and dates.

Example:

| Product | Production Date | Planned Quantity |
|---|---|---:|
| Mountain Bicycle | 2026-12-20 | 10 |
| Road Bicycle | 2026-12-22 | 5 |
| City Bicycle | 2026-12-25 | 8 |

The MPS data can be imported through the CSV import functionality.

### Step 4: Inventory Management

The inventory module stores the available quantity of raw materials and components.

The system uses inventory information when determining material requirements.

### Step 5: Material Requirements Planning

MRP combines production schedules, BOM information and inventory data to determine material requirements.

The planning process is designed to calculate:

- Gross requirements
- Scheduled receipts
- Available inventory
- Safety stock
- Net requirements
- Planned orders
- Material shortages and exceptions

### Step 6: MRP Run Management

An MRP run represents one execution of the material planning process.

The project includes API functionality for starting an MRP run and retrieving its planned orders.

### Step 7: Planned Orders and Exceptions

Planned orders represent suggested quantities for future production or purchasing.

Exceptions represent problems such as material shortages or other planning issues.

---

## 4. Project Folder Structure

The intended project structure is:

```text
MFG-CP-01/
│
├── run.py
├── config.py
├── extensions.py
├── requirements.txt
├── .env
├── .env.example
├── README.md
│
├── app/
│   ├── __init__.py
│   ├── errors.py
│   └── routes/
│
├── routes/
│   ├── __init__.py
│   ├── item_routes.py
│   ├── bom_routes.py
│   ├── mps_routes.py
│   └── mrp_routes.py
│
└── models/
    ├── __init__.py
    ├── item.py
    ├── bom_line.py
    ├── mps_line.py
    ├── inventory.py
    ├── mrp_run.py
    ├── requirement.py
    ├── exception.py
    └── planned_order.py
```

The actual folder structure may contain additional files depending on implementation.

---

## 5. Database Design

The project uses MySQL to store manufacturing information.

| Table | Purpose |
|---|---|
| item | Stores product and component details |
| bom_line | Stores BOM parent-component relationships |
| mps_line | Stores production schedule information |
| inventory | Stores available stock |
| mrp_run | Stores MRP execution information |
| requirement | Stores material requirement details |
| exception | Stores MRP exceptions |
| planned_order | Stores planned production or purchase orders |

A separate `library_db` database was also used for practising SQL concepts during Sprint 2.

Its tables are:

- books
- members
- loans

---

## 6. How to Run the Project

Follow these steps on Windows using PowerShell and VS Code.

### Step 1: Open the project folder

Open VS Code.

Go to:

**File → Open Folder → MFG-CP-01**

Open the VS Code terminal:

**Terminal → New Terminal**

### Step 2: Create a virtual environment

Run:

```powershell
python -m venv venv
```

### Step 3: Activate the virtual environment

```powershell
.\venv\Scripts\Activate.ps1
```

If activation is successful, the terminal should show `(venv)`.

### Step 4: Install dependencies

Run:

```powershell
pip install Flask Flask-SQLAlchemy Flask-Cors python-dotenv PyMySQL
```

### Step 5: Create the MySQL database

Open MySQL Workbench and execute:

```sql
CREATE DATABASE mrp_db;
```

### Step 6: Configure the database connection

Create a `.env` file in the `MFG-CP-01` root folder.

Add:

```env
SECRET_KEY=your-secret-key
DATABASE_URL=mysql+pymysql://root:your_password@localhost/mrp_db
```

Replace `your_password` with your actual MySQL password.

Make sure your `config.py` reads the `DATABASE_URL` environment variable and uses it as the SQLAlchemy database URI.

Do not upload your real `.env` file or database password to GitHub.

### Step 7: Check requirements.txt

Make sure your `requirements.txt` includes the packages used by the project.

For example:

```text
Flask
Flask-SQLAlchemy
Flask-Cors
python-dotenv
PyMySQL
```

Install them with:

```powershell
pip install -r requirements.txt
```

### Step 8: Create database tables

The application must have its models registered and database tables created before database APIs can work.

If your current application uses `db.create_all()`, make sure it runs inside the Flask application context after all models are imported.

If you have already configured Flask-Migrate, use your existing migration process instead.

### Step 9: Start the Flask application

From the `MFG-CP-01` folder, run:

```powershell
python run.py
```

If the application starts successfully, you should see a local server address similar to:

```text
http://127.0.0.1:5000/
```

Keep the terminal running while testing APIs.

---

## 7. API Testing Using Postman

Open Postman and create requests using the local Flask server.

Base URL:

```text
http://127.0.0.1:5000
```

### Item API

| Method | Endpoint | Purpose |
|---|---|---|
| PUT | `/api/v1/items/{item_id}` | Update item details |

### BOM API

| Method | Endpoint | Purpose |
|---|---|---|
| PUT | `/api/v1/bom/{parent_item}/lines` | Replace BOM component lines |

### MPS API

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/api/v1/mps/import` | Import MPS data from CSV |

### MRP APIs

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/api/v1/mrp/runs` | Create an MRP run |
| GET | `/api/v1/mrp/runs/{run_id}/planned-orders` | Retrieve planned orders |

Example requests:

**1. Start an MRP run**

```http
POST http://127.0.0.1:5000/api/v1/mrp/runs
```

**2. Get planned orders**

```http
GET http://127.0.0.1:5000/api/v1/mrp/runs/1/planned-orders
```

**3. Filter planned orders by item**

```http
GET http://127.0.0.1:5000/api/v1/mrp/runs/1/planned-orders?item_id=1
```

The run ID and item ID must exist in the database.

---

## 8. HTTP Status Codes

| Code | Meaning |
|---|---|
| 200 | Request successful |
| 201 | Resource created |
| 400 | Bad request |
| 404 | Resource not found |
| 409 | Conflict |
| 422 | Validation error |
| 500 | Internal server error |

---

## 9. SQL Practice Completed

During W4D4, W4D5 and W5D1, SQL concepts were practised using the separate library database.

### W4D4 – SQL DDL

- CREATE DATABASE
- CREATE TABLE
- Primary Key
- Foreign Key
- UNIQUE constraint
- NOT NULL constraint
- CHECK constraint

### W4D5 – SQL DML

- INSERT
- UPDATE
- DELETE
- SELECT
- WHERE
- COMMIT
- ROLLBACK

### W5D1 – SQL Aggregates and Grouping

- COUNT()
- SUM()
- AVG()
- MIN()
- MAX()
- GROUP BY
- HAVING
- CASE

---

## 10. Current Project Progress

| Week/Day | Topic | Coverage |
|---|---|---|
| W4D1 | Flask Basics & HTTP Essentials | Completed learning task |
| W4D2 | Blueprints & App Factory | Completed learning task |
| W4D3 | CRUD APIs, Validation & CORS | Completed learning task |
| W4D4 | SQL DDL | Completed learning task |
| W4D5 | SQL DML | Completed learning task |
| W5D1 | SQL Aggregates & Grouping | Completed learning task |

**Important implementation note:** Starting an MRP run and retrieving existing planned orders are API operations. They do not by themselves prove that the full BOM explosion and MRP calculation engine is implemented. Verify the calculation logic and database records separately before claiming a complete end-to-end MRP workflow.

---

## 11. Learning Outcomes

Through this project, I practised:

- Python backend development.
- Flask application creation.
- REST API development.
- HTTP methods and status codes.
- Flask Blueprints and application structure.
- CRUD operations.
- Request validation and error handling.
- MySQL database creation.
- SQL DDL and DML.
- Database transactions.
- SQL aggregate functions and grouping.
- API testing using Postman.
- Git and GitHub version control.

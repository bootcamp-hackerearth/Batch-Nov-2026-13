# MRP Sprint 2 – Flask API

## 1. Project Description

This project is part of the Material Requirements Planning (MRP) application.

Sprint 2 focuses on developing a Flask REST API connected to a MySQL database. The API allows users to manage items, Bill of Materials (BOM), Master Production Schedule (MPS), inventory, and MRP runs.

## 2. Technologies Used

- Python
- Flask
- MySQL
- Flask-SQLAlchemy
- Flask-Migrate
- Python dotenv
- Postman
- Pytest

## 3. Database Tables

The project uses the following seven database tables:

1. `item` – Stores item details.
2. `bom_line` – Stores Bill of Materials components.
3. `mps_line` – Stores production schedule details.
4. `inventory` – Stores available inventory.
5. `mrp_run` – Stores MRP run information.
6. `requirement` – Stores material requirements.
7. `exception` – Stores MRP exceptions.

## 4. Project Setup

### Step 1: Extract the Project

Extract the project ZIP file and open the project folder in Command Prompt or VS Code.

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

## 5. MySQL Database Configuration

Create a MySQL database for the MRP project.

Create a `.env` file in the project folder and configure the database connection and secret key.

Example:

```env
DATABASE_URL=mysql+pymysql://USERNAME:PASSWORD@localhost/mrp_database
SECRET_KEY=your-secret-key
```

Replace `USERNAME` and `PASSWORD` with your own MySQL credentials.

Do not upload your actual database password or secret key to GitHub.

## 6. Database Migrations

The project uses Flask-Migrate to manage database changes.

If migrations have not been initialized, run:

```bash
flask db init
```

Then create and apply migrations:

```bash
flask db migrate -m "Initial migration"
flask db upgrade
```

If a migrations folder already exists, do not initialize it again.

## 7. Running the Application

Activate the virtual environment and start the Flask application.

Use the project's configured entry point. For example, if the application starts from `app.py`:

```bash
python app.py
```

The Flask server should start and display its local address in the terminal.

## 8. API Features

The API provides the following main operations:

- Create and update item details.
- Create and update BOM components.
- Import MPS data from a CSV file.
- Run Material Requirements Planning.
- View planned orders.
- View exceptions.
- Compare MRP runs.

Refer to the project's Flask route definitions and Postman collection for the exact endpoint URLs and request formats.

## 9. API Validation and Error Handling

The API includes validation and error handling for invalid requests.

Expected error cases include:

- `400 Bad Request` – Invalid CSV header.
- `404 Not Found` – Requested run does not exist.
- `409 Conflict` – Another MRP run is already running.
- `422 Unprocessable Entity` – Invalid input values, such as an invalid lot rule, lead time, cycle, or scrap percentage.

## 10. MRP Requirements

The application supports important MRP calculations and validations, including:

- BOM component requirements and scrap percentage.
- Lot-for-Lot (L4L) planning.
- Fixed Order Quantity (FOQ) planning.
- Safety stock calculation.
- BOM effectivity.
- Shortage exception handling.
- Cycle validation.
- Reproducibility of MRP runs.

## 11. Automated Testing

The project includes automated tests using Pytest.

The acceptance tests cover the main MRP requirements:

- T-01: Scrap BOM explosion.
- T-02: Lot-for-Lot calculation.
- T-03: Fixed Order Quantity calculation.
- T-04: Safety stock.
- T-05: BOM effectivity.
- T-06: Shortage exception.
- T-07: Cycle rejection.
- T-08: Reproducibility.

Run the tests using:

```bash
pytest
```

## 12. Postman Testing

The API can be tested using Postman.

Import the provided Postman collection and execute the requests to test the API operations.

Postman can be used to check:

- Request and response data.
- API status codes.
- Input validation.
- Error handling.
- MRP run results.

## 13. Security

- Database credentials are stored in the `.env` file.
- The secret key is configured using environment variables.
- The `.env` file should not be committed to GitHub.
- A `.gitignore` file should be used to exclude sensitive files and the virtual environment.

## 14. Conclusion

Sprint 2 develops the backend API for the Material Requirements Planning application using Flask and MySQL.

It provides database management, API endpoints, MRP calculations, input validation, automated testing, and Postman testing. This backend can be used as the foundation for the frontend application in the next sprint.
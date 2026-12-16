# Material Requirements Planning (MRP) System
### Batch-Nov-2026-13

## Project Overview

The Material Requirements Planning (MRP) System is designed to simplify and automate manufacturing production planning. It helps manage materials, Bill of Materials (BOM), inventory, and production schedules to identify material requirements and generate planned orders.

This project is developed as part of the Batch-Nov-2026-13 training program.

## Project Objectives

- Manage item and material information.
- Maintain Bill of Materials (BOM).
- Track inventory levels.
- Manage Master Production Schedule (MPS).
- Calculate material requirements.
- Identify material shortages.
- Generate planned purchase and production orders.
- Provide APIs for manufacturing planning operations.

## Technologies Used

### Backend
- Python
- Flask
- SQLAlchemy
- Flask-Migrate

### Database
- MySQL

### API Testing
- Postman

### Version Control
- Git
- GitHub

## Project Structure

```text
Batch-Nov-2026-13/
│
├── Daily_Tasks/
│
└── MFG-CP-01/
    ├── models/
    ├── routes/
    ├── services/
    ├── scripts/
    ├── migrations/
    ├── tests/
    ├── app.py
    ├── config.py
    ├── extensions.py
    ├── requirements.txt
    ├── .env.example
    └── README.md
```

## Setup Instructions

### 1. Clone the Repository

```bash
git clone https://github.com/bootcamp-hackerearth/Batch-Nov-2026-13.git
cd Batch-Nov-2026-13
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate the environment:

**Windows:**
```bash
.venv\Scripts\activate
```

**Linux/macOS:**
```bash
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r MFG-CP-01/requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file inside the `MFG-CP-01` folder using `.env.example` as the reference.

Configure your MySQL database connection details.

### 5. Run Database Migrations

From the `MFG-CP-01` directory:

```bash
flask db upgrade
```

### 6. Seed the Database

```bash
python scripts/seed.py
```

### 7. Start the Application

```bash
python app.py
```

The API server will be available at:

```text
http://127.0.0.1:5000
```

## API Modules

| Module | Description |
|---|---|
| Items | Create, retrieve, and update item information |
| BOM | Manage Bill of Materials and component details |
| MPS | Import and manage Master Production Schedule |
| MRP | Calculate material requirements |
| Planned Orders | Retrieve generated planned orders |
| Exceptions | Identify material planning exceptions |
| Diff | View planning differences |

## API Testing

APIs can be tested using Postman.

Import the Postman collection available in the project folder and configure the local API base URL.

## Running Tests

```bash
pytest
```

## Team

**Batch-Nov-2026-13**

This project is developed collaboratively as part of the training and sprint activities.

## Note

- Each developer should configure their own `.env` file.
- Do not commit database passwords or other sensitive credentials.
- Ensure MySQL is running before starting the application.
- Follow the setup instructions before executing the application.

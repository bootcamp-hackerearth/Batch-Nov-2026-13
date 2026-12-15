
# MFG-CP-01

## Sprint 2 - Week 4 Day 1

### Flask Basics and HTTP Essentials

### Technologies Used
- Python
- Flask
- Flask-SQLAlchemy
- MySQL
- Postman

### Features
1. Flask application setup.
2. Hello World route.
3. GET all items.
4. GET item by ID.
5. POST new item.
6. JSON request and response handling.
7. HTTP status code handling.

### API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | / | Home |
| GET | /items | Get all items |
| GET | /items/1 | Get item by ID |
| POST | /items | Create item |

### Run Application

Install dependencies:

```bash
pip install -r requirements.txt
```

Run application:

```bash
python app.py
```

Server:

```text
http://127.0.0.1:5000
```

### Testing

All endpoints are tested using Postman.

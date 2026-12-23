# Day 24 – Assignment 1: Wire Every Route to the ORM

This is a standalone Flask + SQLAlchemy implementation of Assignment 1:
- List trainees with status filtering and pagination
- Get one trainee
- Create, replace/update, and delete trainees
- MySQL persistence
- Stretch: batches and `batch.trainees` relationship

## 1. Requirements

Python 3.10+ and MySQL 8+ are recommended.

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

On macOS/Linux, activate with `source venv/bin/activate`.

## 2. Configure MySQL

Create the database:

```sql
CREATE DATABASE day24_db;
```

Set the database URL before starting the app.

Windows CMD:
```cmd
set DATABASE_URL=mysql+pymysql://root:YOUR_PASSWORD@localhost:3306/day24_db
```

PowerShell:
```powershell
$env:DATABASE_URL="mysql+pymysql://root:YOUR_PASSWORD@localhost:3306/day24_db"
```

Replace `YOUR_PASSWORD` with your MySQL password. Do not commit real credentials.

## 3. Start the app

```bash
python app.py
```

The app is available at `http://127.0.0.1:5000`.

Tables are created automatically for this learning exercise. For an existing database with schema changes, use Flask-Migrate rather than relying on `create_all()`.

## 4. API endpoints

Base URL: `http://127.0.0.1:5000/api/v1`

| Method | Endpoint | Success |
|---|---|---:|
| GET | `/trainees` | 200 |
| GET | `/trainees/<id>` | 200 |
| POST | `/trainees` | 201 |
| PUT | `/trainees/<id>` | 200 |
| DELETE | `/trainees/<id>` | 204 |
| GET | `/batches/<id>/trainees` | 200 |

### Create a trainee

POST `/api/v1/trainees`

```json
{
  "name": "Arun",
  "email": "arun@example.com",
  "score": 85
}
```

`email` must be unique. Status is calculated from score: 60 or above is `passing`; below 60 is `failing`.

### Filter and paginate

```text
GET /api/v1/trainees?status=passing
GET /api/v1/trainees?page=1&per_page=2
GET /api/v1/trainees?status=failing&page=1&per_page=5
```

`per_page` must be between 1 and 100.

### Update

PUT `/api/v1/trainees/1`

```json
{
  "name": "Arun Kumar",
  "email": "arun@example.com",
  "score": 95
}
```

### Delete

DELETE `/api/v1/trainees/1`

A successful delete returns HTTP 204 with an empty response body.

## 5. Stretch: batch relationship

Create a batch and associate a trainee:

```sql
INSERT INTO batches (name) VALUES ('Python Batch 1');
UPDATE trainees SET batch_id = 1 WHERE id = 1;
```

Then request:

```text
GET /api/v1/batches/1/trainees
```

The route reads `batch.trainees` through the SQLAlchemy relationship.

## 6. Persistence verification

1. POST a trainee and record its ID.
2. Stop Flask with Ctrl+C.
3. Start Flask again.
4. GET `/api/v1/trainees/<recorded-id>`.
5. Confirm the record is still returned.

Do not write a successful evidence claim in the source comments until you have actually performed this test. A ready-to-fill evidence template is in `api/routes/trainees.py`.

## 7. Important adaptation note

This package is a self-contained Assignment 1 implementation. If you are integrating it into your existing Day 18 project, preserve your instructor's exact validation rules, JSON envelope, field names, and status codes. Those original Day 18 files were not included when this package was generated, so they cannot be matched automatically.

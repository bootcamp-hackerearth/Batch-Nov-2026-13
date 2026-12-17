# Trainee API — Assignments 1–4 (combined project)

## Included
1. Five trainee CRUD operations backed by SQLAlchemy/MySQL; status filtering and page/per_page pagination.
2. JSON 404/500 and domain exception handlers; IntegrityError -> 409.
3. Explicit Flask-CORS origins plus a GET/POST-only stretch endpoint.
4. Pytest integration suite configured for a separate MySQL test schema.
5. Batch-Trainee relationship route using `batch.trainees`.

## Setup (PowerShell)
```powershell
py -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```
Run `database_setup.sql` in MySQL Workbench. It creates `trainee_api` and `trainee_api_test`.
Edit `.env.example` with your MySQL password and save as `.env` (or set `DATABASE_URL` and `TEST_DATABASE_URL` in your environment).

Start:
```powershell
python run.py
```
Create tables once (after editing connection config):
```powershell
python -c "from app import create_app, db; from api.models import Trainee, Batch; app=create_app(); app.app_context().push(); db.create_all()"
```

## Endpoints
- GET/POST `/api/v1/trainees`
- GET/PUT/PATCH/DELETE `/api/v1/trainees/<id>`
- GET `/api/v1/batches/<id>/trainees`

Example POST JSON: `{"name":"Arun","score":82}`.
`passing` means score >= 50; `failing` means score < 50.
Pagination: `/api/v1/trainees?status=passing&page=1&per_page=10`.

## Assignment 2 evidence
- Bad route: GET `/api/v1/not-a-route` returns JSON 404.
- Deliberate 500: GET `/api/v1/debug/raise-500` returns JSON 500.
Capture actual JSON bodies from Postman and paste into your submission comments. No environment-specific response has been fabricated.

## Assignment 3 CORS
Allowed origins are explicitly `http://localhost:5500` and `http://127.0.0.1:5500` (VS Code Live Server variants), and `http://localhost:3000` (local frontend dev server). Remove origins your frontend does not use.
Serve `cors_demo.html` using `python -m http.server 5500`, then open `http://localhost:5500/cors_demo.html`.
To capture the original failure, temporarily disable CORS configuration, restart API, click the button, and copy the actual browser console error. Restore CORS and repeat to capture success. Exact browser text depends on browser and origin, so it is not invented here.
Stretch: `/api/v1/cors-limited` allows GET/POST for origin `http://localhost:5501`; test a PUT preflight from that origin.

## Assignment 4: Real MySQL tests
Set a separate test DB URL, for example:
```powershell
$env:TEST_DATABASE_URL="mysql+pymysql://root:YOUR_MYSQL_PASSWORD@localhost/trainee_api_test"
pytest -v
pytest --cov=api --cov-report=term-missing
pytest
pytest
```
`tests/conftest.py` uses `create_app("config.TestConfig")`, creates and drops tables for each test. **Never point TEST_DATABASE_URL at your development database**: teardown drops test tables.
The exact coverage report must be generated locally and pasted into your submission; it depends on execution and is not fabricated.

## Persistence proof
POST a trainee, note its ID, stop Flask, restart it, then GET that ID. The record remains in MySQL. Paste your actual before/after Postman responses into comments. The old Day 18 in-memory list would reset on restart.

## Reflections
- ORM wiring: URL paths, HTTP methods, request parsing, validation, response envelope, status codes and serialization remain; only data-access operations change.
- Error handlers ensure API clients receive predictable JSON rather than Flask's HTML error page.
- Python requests is not subject to browser same-origin CORS enforcement; browsers enforce it for cross-origin JavaScript.
- Mock tests prove isolated request/application behavior; MySQL integration tests prove real SQL, schema constraints, transactions and database connectivity.

## Genuine evidence still to capture
The precise browser CORS console error/success, actual restart Postman responses and pytest-cov report must be captured on your machine. These vary by environment and are intentionally not faked.

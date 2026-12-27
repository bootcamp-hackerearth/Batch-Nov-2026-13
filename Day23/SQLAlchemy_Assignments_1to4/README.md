# SQLAlchemy Assignments 1–4 (one combined project)

This project combines all four assignments in one Flask + Flask-SQLAlchemy application and one MySQL database: `library_practice`.

## Project files

- `app.py`, `extensions.py`, `.env`: shared Flask and database setup.
- `api/models/author.py`: Author model (Assignment 1).
- `api/models/book.py`, `api/models/review.py`: relationships (Assignment 2).
- `assignment1.py`: create/read a sample Author.
- `assignment2.py`: demonstrate lazy loading (N+1) and `joinedload`.
- `assignment3.py`: add, update, delete, commit, rollback, and unique-email error recovery.
- `queries.py`: five `select()` query examples, `session.get()`, and stretch query.
- `database_setup.sql`: MySQL database and table setup.

## Setup (Windows PowerShell)

1. Create and activate a virtual environment if needed:

   ```powershell
   py -m venv venv
   .\venv\Scripts\Activate.ps1
   ```

2. Install packages:

   ```powershell
   python -m pip install -r requirements.txt
   ```

3. Open `.env` and replace `YOUR_MYSQL_PASSWORD` with your MySQL password.

4. In MySQL Workbench, open and execute `database_setup.sql`.

5. From this folder, create any missing tables:

   ```powershell
   python create_tables.py
   ```

## Run each assignment

```powershell
python assignment1.py
python assignment2.py
python assignment3.py
python queries.py
```

Run each script from the project root. The scripts use the same database and shared models.

## Important notes

- The SQL setup uses `CREATE TABLE IF NOT EXISTS`; it does not drop tables.
- Assignment 3 uses a unique email to trigger a real integrity error. The `authors.email` column must exist and be unique; the SQL file creates it.
- Assignment 2's query counts depend on how many author records are in your database. The script prints actual observed counts.
- Assignment 4's original SQL comments are illustrative translations for the Author/Book schema. Replace them with the exact SQL statements from your Day 20/21 work if they differ.
- Avoid running Assignment 3 repeatedly with the same sample email values unless you first clean up those sample rows or change the emails. The script's fixed email values are intended for a first demonstration.
- `db.create_all()` creates missing tables; it does not update an existing table's schema. If your existing `authors` table does not have `email`, run the SQL setup file (or add the column) before running Assignment 3.

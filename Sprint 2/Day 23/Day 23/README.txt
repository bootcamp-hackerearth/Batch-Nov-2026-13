DAY 23 - SQLAlchemy Assignments 1 to 4

1. Extract this folder.
2. Open the folder in VS Code.
3. Create a virtual environment if needed:
   python -m venv venv
4. Activate it on Windows:
   venv\Scripts\activate
5. Install dependencies:
   pip install -r requirements.txt
6. Copy .env.example to .env and enter your MySQL password.
7. Confirm your library_practice database and existing authors/books tables match
   the model definitions before running the scripts.

Run:
   python test_author.py
   python test_relationships.py
   python test_sessions.py
   python queries.py

IMPORTANT:
- The sample authors/books column definitions are based on the Day 19 table
  definitions used in the assignment example. Check them against your actual
  SHOW CREATE TABLE authors; and SHOW CREATE TABLE books; output.
- db.create_all() creates missing tables; it does not alter existing tables.
- Assignment 2 expects books.author_id to reference authors.id. If that foreign
  key does not already exist, add it once using an appropriate ALTER TABLE.
- The Review model is a stretch task and creates a new reviews table.
- The scripts insert and delete test rows, but the transaction script leaves
  its committed "Transaction Author" and "Transaction Book" records in place.

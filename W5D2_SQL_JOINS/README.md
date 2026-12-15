# W5D2 – SQL JOINs

## Objective

Practise combining related records from multiple database tables using SQL JOINs.

## Database

`library_db`

## Tables used

- books
- members
- loans
- authors (additional lookup table for the four-table report)

## File

`joins.sql`

Contains 10 documented SQL queries.

## Topics covered

1. INNER JOIN
2. LEFT JOIN
3. LEFT JOIN with IS NULL
4. SELF JOIN
5. Four-table JOIN
6. Table aliases
7. GROUP BY with JOIN
8. COUNT with JOIN

## Execution steps

1. Open MySQL Workbench.
2. Connect to the MySQL server.
3. Select `library_db`.
4. Create and populate the authors lookup table.
5. Open `joins.sql`.
6. Execute each query separately.
7. Verify the result grids.

## Expected learning

- Retrieve loan details with book and member information.
- Find members who have never borrowed books.
- Find books written by the same author.
- Generate a report using four related tables.

## Evidence

Capture screenshots of:

- INNER JOIN report.
- Members without loans.
- SELF JOIN result.
- Four-table report.
- All 10 SQL queries in the editor.

# W5D1 – SQL Aggregates & Grouping

## Objective

Practise aggregate functions, grouping, filtering grouped results, and conditional classification using SQL.

## Database

`library_db`

## Tables used

- books
- members
- loans

## File

`aggregates.sql`

Contains 10 documented SQL queries.

## Topics covered

1. COUNT()
2. AVG()
3. GROUP BY
4. HAVING
5. INNER JOIN
6. CASE
7. DATEDIFF()
8. DATE_ADD()

## Execution steps

1. Open MySQL Workbench.
2. Connect to the MySQL server.
3. Select library_db.
4. Open aggregates.sql.
5. Execute each query separately.
6. Verify the output in the result grid.

## Expected learning

- Calculate book, member, and loan statistics.
- Group books by author.
- Find members based on their loan count.
- Classify loans as returned on time, returned late, overdue, or not yet due.

## Note

The loan classification example assumes a 14-day loan period for practice. Replace this assumption if a different due period is specified.

## Evidence

Capture screenshots of:
- Aggregate query results.
- Books grouped by author.
- Members grouped by loan count with HAVING.
- Loan classification using CASE.
- All 10 queries in the SQL file.

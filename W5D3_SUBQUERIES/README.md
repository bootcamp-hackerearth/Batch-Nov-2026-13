# W5D3 – Subqueries & Correlated Subqueries

## Objective

Practise subqueries, correlated subqueries, EXISTS, NOT EXISTS, and Common Table Expressions.

## Database

`library_db`

## Tables used

- books
- members
- loans

## File

`subqueries.sql`

Contains eight documented practice queries.

## Topics covered

1. Scalar subqueries
2. Multiple-level subqueries
3. EXISTS
4. NOT EXISTS
5. Correlated subqueries
6. MAX() inside a correlated subquery
7. WITH and CTE
8. Rewriting correlated reports using CTEs

## Execution steps

1. Open MySQL Workbench.
2. Connect to the MySQL server.
3. Select `library_db`.
4. Open `subqueries.sql`.
5. Execute each query separately.
6. Verify the results.

## Expected learning

- Find books borrowed above average.
- Find members with active loans.
- Find the latest loan for each member.
- Find members and books without matching loan records.
- Rewrite reports using CTEs.

## Evidence

Capture screenshots of:

- Scalar subquery result.
- EXISTS result.
- Correlated subquery result.
- Active-loan CTE report.
- Latest-loan CTE report.
- All queries in the SQL editor.

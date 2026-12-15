# W4D5 – SQL DML, Queries & Transactions

## Objective

Practise SQL DML commands, SELECT queries, joins, grouping, and database transactions.

## Database

`library_db`

## Tables

- books
- members
- loans

## Files

| File | Purpose |
|---|---|
| seed_data.sql | Inserts sample records |
| queries.sql | Contains 10 SELECT queries |
| transaction.sql | Demonstrates ROLLBACK |

## Execution steps

1. Open MySQL Workbench.
2. Connect to the MySQL server.
3. Select the `library_db` database.
4. Execute `seed_data.sql`.
5. Execute and verify the queries in `queries.sql`.
6. Execute the transaction statements in `transaction.sql` one step at a time.
7. Confirm that the loan count remains unchanged after ROLLBACK.

## Expected learning

- Insert seed data into multiple tables.
- Retrieve records using SELECT.
- Filter and sort data.
- Group and join related records.
- Understand START TRANSACTION, COMMIT, and ROLLBACK.

## Evidence

Save screenshots showing:

1. Sample records inserted.
2. SELECT query results.
3. JOIN query results.
4. The duplicate ISBN error.
5. The unchanged loan count after ROLLBACK.

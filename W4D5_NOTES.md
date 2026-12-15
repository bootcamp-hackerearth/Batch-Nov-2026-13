# W4D5 – SQL DML, Queries & Transactions

## 1. What is SQL DML?

DML stands for Data Manipulation Language.

It is used to insert, retrieve, update, and delete records in database tables.

Main DML commands:

- `INSERT` – Adds new records.
- `SELECT` – Retrieves records.
- `UPDATE` – Modifies existing records.
- `DELETE` – Removes records.

## 2. What is a SQL Query?

A query is an instruction given to a database to perform an operation or retrieve information.

Example:

```sql
SELECT * FROM books;
```

This displays all records from the books table.

## 3. Important SQL clauses

- `WHERE` – Filters records based on a condition.
- `ORDER BY` – Sorts records.
- `GROUP BY` – Groups records with similar values.
- `HAVING` – Filters grouped results.
- `JOIN` – Combines data from multiple tables.
- `COUNT()` – Counts records.
- `SUM()` – Calculates the total.
- `AVG()` – Calculates the average.

## 4. What is a SQL Transaction?

A transaction is a group of database operations treated as one logical unit.

For example, when a library member borrows a book, we insert a loan record. If an error occurs during the operation, we can cancel the transaction.

Important transaction commands:

- `START TRANSACTION` – Begins a transaction.
- `COMMIT` – Permanently saves transaction changes.
- `ROLLBACK` – Cancels uncommitted changes.
- `SAVEPOINT` – Creates a point to which we can roll back.

## 5. ACID Properties

- Atomicity – All operations succeed or none are applied.
- Consistency – Data remains valid according to database rules.
- Isolation – Concurrent transactions are kept appropriately separate.
- Durability – Committed changes survive a database restart.

## 6. Where is this used in MFG-CP-01?

In the Manufacturing Resource Planning application:

- `INSERT` is used to import MPS records and create planning data.
- `SELECT` is used to retrieve BOM, inventory, and MPS information.
- `UPDATE` is used to modify existing records.
- `DELETE` is used when records need to be removed.
- Transactions help keep related database changes consistent.
- Validation prevents invalid BOM lines and incorrect MPS imports.

## 7. Practical MFG-CP-01 example

When importing an MPS CSV file, the application reads its rows and inserts valid records into the MPS table.

If an error occurs during the import, a database transaction can roll back the inserted records so that incomplete data is not left in the database.

## 8. What I learned today

1. DML commands are used to manage table records.
2. SELECT queries help retrieve and analyse information.
3. JOIN combines related information from multiple tables.
4. Transactions help manage multiple database operations safely.
5. COMMIT saves changes and ROLLBACK cancels uncommitted changes.

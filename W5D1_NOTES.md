# W5D1 – SQL Aggregates & Grouping

## 1. What are Aggregate Functions?

Aggregate functions perform calculations on multiple rows and return a single result.

They are useful when we want to calculate totals, averages, minimums, maximums, or counts.

Main aggregate functions:

- `COUNT()` – Counts records.
- `SUM()` – Calculates the total.
- `AVG()` – Calculates the average.
- `MIN()` – Finds the smallest value.
- `MAX()` – Finds the largest value.

Example:

```sql
SELECT COUNT(*) FROM books;
```

This returns the total number of book records.

## 2. What is GROUP BY?

`GROUP BY` groups records that have the same value in a particular column.

Example:

```sql
SELECT author, COUNT(*) AS total_books
FROM books
GROUP BY author;
```

This displays the number of books written by each author.

## 3. What is HAVING?

`HAVING` filters grouped results after GROUP BY.

Example:

```sql
SELECT member_id, COUNT(*) AS total_loans
FROM loans
GROUP BY member_id
HAVING COUNT(*) > 1;
```

This displays members who have borrowed more than one book.

## 4. WHERE vs HAVING

- `WHERE` filters individual rows before grouping.
- `HAVING` filters groups after grouping.

## 5. What is CASE?

`CASE` is used to apply conditional logic inside SQL queries.

Example:

```sql
SELECT
    loan_id,
    CASE
        WHEN return_date IS NULL THEN 'Not Returned'
        ELSE 'Returned'
    END AS loan_status
FROM loans;
```

This classifies each loan based on its return date.

## 6. What is JOIN?

JOIN combines information from related tables.

Example:

```sql
SELECT books.title, loans.loan_date
FROM books
INNER JOIN loans
ON books.book_id = loans.book_id;
```

This displays book titles with their loan dates.

## 7. Where is this used in MFG-CP-01?

In the Manufacturing Resource Planning application:

- COUNT can calculate the number of planned orders.
- SUM can calculate total required material quantities.
- AVG can calculate average demand.
- GROUP BY can group planned orders by item.
- HAVING can identify items with high total requirements.
- CASE can classify orders based on their status.

## 8. Practical MFG-CP-01 example

Suppose an item is required in multiple planned orders.

We can use:

```sql
SELECT item_id, SUM(quantity) AS total_required
FROM requirement
GROUP BY item_id;
```

This calculates the total material requirement for each item.

The actual table and column names should match the MFG-CP-01 database schema.

## 9. What I learned today

1. Aggregate functions calculate summaries from multiple records.
2. GROUP BY groups similar records.
3. HAVING filters grouped results.
4. CASE classifies records using conditions.
5. These concepts help analyse material requirements and planned orders in MFG-CP-01.

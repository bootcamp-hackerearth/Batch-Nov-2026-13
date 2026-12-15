# W5D3 – Subqueries & Correlated Subqueries

## 1. What is a Subquery?

A subquery is a SQL query written inside another SQL query.

The inner query executes to provide a result that the outer query uses.

Example:

```sql
SELECT *
FROM books
WHERE published_year > (
    SELECT AVG(published_year)
    FROM books
);
```

The inner query calculates the average publication year. The outer query finds books published after that average.

## 2. Types of Subqueries

### Scalar Subquery

Returns one value.

Example:

```sql
SELECT *
FROM books
WHERE published_year > (
    SELECT AVG(published_year)
    FROM books
);
```

### Multiple-row Subquery

Returns multiple values.

Example:

```sql
SELECT *
FROM books
WHERE book_id IN (
    SELECT book_id
    FROM loans
);
```

### Correlated Subquery

A correlated subquery depends on a value from the outer query.

It is logically evaluated for each relevant outer row.

Example:

```sql
SELECT *
FROM members m
WHERE EXISTS (
    SELECT 1
    FROM loans l
    WHERE l.member_id = m.member_id
);
```

The inner query refers to `m.member_id` from the outer query.

## 3. What is EXISTS?

`EXISTS` checks whether the inner query returns at least one row.

It returns TRUE if a matching record exists.

It is useful for finding members who have borrowed books.

## 4. What is NOT EXISTS?

`NOT EXISTS` finds records for which no matching record exists.

Example:

```sql
SELECT *
FROM members m
WHERE NOT EXISTS (
    SELECT 1
    FROM loans l
    WHERE l.member_id = m.member_id
);
```

This finds members who have never borrowed a book.

## 5. What is a CTE?

CTE stands for Common Table Expression.

It is created using the `WITH` keyword and provides a temporary named result for a single SQL statement.

Example:

```sql
WITH loan_counts AS (
    SELECT member_id, COUNT(*) AS total_loans
    FROM loans
    GROUP BY member_id
)
SELECT *
FROM loan_counts;
```

CTEs make complex queries easier to read and maintain.

## 6. Important terms

- Inner query – Query written inside another query.
- Outer query – Main query that uses the inner result.
- Correlation – Connection between inner and outer queries.
- EXISTS – Checks whether matching records exist.
- NOT EXISTS – Checks whether matching records do not exist.
- WITH – Defines a CTE.
- CTE – A named temporary result for one statement.

## 7. Where is this used in MFG-CP-01?

Subqueries can help in:

- Finding items whose material requirement exceeds available inventory.
- Finding MRP runs that contain shortages.
- Checking whether an item has BOM components.
- Finding items with no planned orders.
- Checking whether safety stock is sufficient.

Correlated subqueries can compare each item's requirement with its own inventory or policy values.

## 8. Practical MFG-CP-01 example

Illustrative example: Find items whose total requirements are greater than their on-hand inventory.

```sql
SELECT i.item_id
FROM item i
WHERE (
    SELECT COALESCE(SUM(r.quantity), 0)
    FROM requirement r
    WHERE r.item_id = i.item_id
) > (
    SELECT COALESCE(inv.on_hand, 0)
    FROM inventory inv
    WHERE inv.item_id = i.item_id
);
```

The actual table names and columns must match the project schema.

## 9. What I learned today

1. A subquery is a query inside another query.
2. A scalar subquery returns one value.
3. A correlated subquery refers to the outer query.
4. EXISTS checks whether matching records are available.
5. CTEs using WITH make complex SQL easier to understand.

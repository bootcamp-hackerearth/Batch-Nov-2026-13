# W5D2 – SQL JOINs

## 1. What is a SQL JOIN?

A JOIN is used to combine records from two or more tables using a related column.

For example, the books table stores book details, while the loans table stores borrowing details.

We use JOIN to display information from both tables together.

## 2. Types of SQL JOINs

### INNER JOIN

Returns only records that have matching values in both tables.

Example:

```sql
SELECT books.title, loans.loan_date
FROM books
INNER JOIN loans
ON books.book_id = loans.book_id;
```

### LEFT JOIN

Returns all records from the left table and matching records from the right table.

If no matching record exists, the right table columns contain NULL.

Example:

```sql
SELECT members.member_name, loans.loan_id
FROM members
LEFT JOIN loans
ON members.member_id = loans.member_id;
```

### RIGHT JOIN

Returns all records from the right table and matching records from the left table.

### FULL OUTER JOIN

Returns matching and non-matching records from both tables.

MySQL does not directly support FULL OUTER JOIN. It can be achieved using LEFT JOIN and RIGHT JOIN with UNION.

### SELF JOIN

A table is joined with itself.

It is useful when comparing records within the same table.

Example:

```sql
SELECT
    b1.title AS book1,
    b2.title AS book2,
    b1.author
FROM books b1
JOIN books b2
ON b1.author = b2.author
AND b1.book_id < b2.book_id;
```

This displays different books written by the same author.

## 3. Important JOIN terms

- Primary Key – Uniquely identifies a record.
- Foreign Key – Connects a record to another table.
- Matching column – The common column used to join tables.
- Alias – A short name given to a table.
- UNION – Combines results from multiple SELECT queries.

## 4. Why are JOINs used?

JOINs help us retrieve related information stored in separate tables.

Without JOINs, we would need multiple separate queries to get related information.

## 5. Where are JOINs used in MFG-CP-01?

In the Manufacturing Resource Planning application:

- Items can be joined with BOM lines.
- MPS records can be joined with item details.
- MRP runs can be joined with requirements.
- Requirements can be joined with planned orders and inventory.
- MRP run comparisons can retrieve related records from different runs.

## 6. Practical MFG-CP-01 example

Suppose we want to display each component in a bicycle BOM along with its description.

We can join the BOM lines table with the item table using the component item ID.

Illustrative query:

```sql
SELECT
    b.parent_item,
    b.child_item,
    i.description
FROM bom_line b
INNER JOIN item i
ON b.child_item = i.item_id;
```

The actual table and column names must match the project database.

## 7. What I learned today

1. JOIN combines related data from multiple tables.
2. INNER JOIN returns matching records.
3. LEFT JOIN helps find records without matching entries.
4. SELF JOIN compares records in the same table.
5. JOINs help MFG-CP-01 generate reports about materials, inventory, requirements, and planned orders.

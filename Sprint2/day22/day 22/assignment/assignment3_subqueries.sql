
USE library_practice;

-- TASK 1: SCALAR SUBQUERY
-- Books priced above overall average price

SELECT title, price
FROM books
WHERE price > (
    SELECT AVG(price)
    FROM books
);


-- TASK 2: TABLE SUBQUERY
-- Books written by Indian authors

SELECT title, author_id
FROM books
WHERE author_id IN (
    SELECT author_id
    FROM authors
    WHERE country = 'India'
);


-- TASK 3: SELECT-LIST SUBQUERY
-- Show every book with overall average price

SELECT
    title,
    price,
    (SELECT AVG(price) FROM books) AS overall_avg
FROM books;


-- TASK 4: DERIVED TABLE
-- Average price per author, greater than 100

SELECT author_id, avg_price
FROM (
    SELECT
        author_id,
        AVG(price) AS avg_price
    FROM books
    GROUP BY author_id
) AS author_averages
WHERE avg_price > 100;


-- STRETCH: Equivalent INNER JOIN

SELECT DISTINCT b.title, b.author_id
FROM books AS b
INNER JOIN authors AS a
    ON b.author_id = a.author_id
WHERE a.country = 'India';

-- Compare this result with Task 2.
-- Both should return the same books.
-- Row order may differ.


-- REFLECTION:
-- A derived table is a subquery used in the FROM clause.
-- MySQL requires an alias to identify the derived table.
-- Without an alias, MySQL raises a syntax error.

-- To test the error separately, execute:
-- SELECT * FROM (SELECT AVG(price) FROM books);
-- Paste the exact MySQL error here as a comment.

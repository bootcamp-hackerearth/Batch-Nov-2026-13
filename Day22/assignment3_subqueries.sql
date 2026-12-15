USE library_practice;

-- TASK 1: SCALAR SUBQUERY

SELECT
    id,
    title,
    price
FROM books
WHERE price > (
    SELECT AVG(price)
    FROM books
)
ORDER BY price DESC;


-- TASK 2: TABLE SUBQUERY USING IN
-- Find books written by authors from India.
-- The subquery returns a list of author IDs.

SELECT
    b.id,
    b.title,
    b.price,
    b.author_id
FROM books AS b
WHERE b.author_id IN (
    SELECT a.id
    FROM authors AS a
    WHERE a.country = 'India'
)
ORDER BY b.id;


-- TASK 3: SELECT-LIST SUBQUERY
-- Display each book's price alongside the overall average price.
-- The scalar subquery is evaluated as a computed output column.
SELECT
    b.id,
    b.title,
    b.price,
    (
        SELECT AVG(price)
        FROM books
    ) AS overall_average_price
FROM books AS b
ORDER BY b.id;

-- TASK 4: DERIVED TABLE (FROM-CLAUSE SUBQUERY)
-- Calculate average book price per author, then filter the result.
-- Threshold chosen: average price greater than 300.00.
SELECT
    author_averages.author_id,
    author_averages.author_name,
    author_averages.average_price
FROM (
    SELECT
        a.id AS author_id,
        a.name AS author_name,
        AVG(b.price) AS average_price
    FROM authors AS a
    INNER JOIN books AS b
        ON b.author_id = a.id
    GROUP BY a.id, a.name
) AS author_averages
WHERE author_averages.average_price > 300.00
ORDER BY author_averages.average_price DESC;

-- STRETCH: REWRITE TASK 2 USING INNER JOIN


SELECT
    b.id,
    b.title,
    b.price,
    b.author_id
FROM books AS b
INNER JOIN authors AS a
    ON a.id = b.author_id
WHERE a.country = 'India'
ORDER BY b.id;


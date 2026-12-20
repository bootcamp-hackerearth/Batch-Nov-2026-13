
USE library_practice;

-- TASK 1: CORRELATED SUBQUERY
-- Books priced above the average price of books
-- written by the SAME author.

SELECT
    outer_b.title,
    outer_b.price,
    outer_b.author_id
FROM books AS outer_b
WHERE outer_b.price > (
    SELECT AVG(inner_b.price)
    FROM books AS inner_b
    WHERE inner_b.author_id = outer_b.author_id
);


-- TASK 2: EQUIVALENT DERIVED TABLE JOIN

SELECT
    b.title,
    b.price,
    b.author_id
FROM books AS b
INNER JOIN (
    SELECT
        author_id,
        AVG(price) AS avg_price
    FROM books
    GROUP BY author_id
) AS author_avg
ON b.author_id = author_avg.author_id
WHERE b.price > author_avg.avg_price;

-- Both queries should return the same rows.
-- First query uses a correlated subquery.
-- Second query calculates averages and joins them.


-- TASK 3: ANOTHER CORRELATED SUBQUERY
-- Authors who have more books than their own mentor.

SELECT
    a.author_name,
    a.mentor_id
FROM authors AS a
WHERE a.mentor_id IS NOT NULL
AND (
    SELECT COUNT(*)
    FROM books AS b
    WHERE b.author_id = a.author_id
) > (
    SELECT COUNT(*)
    FROM books AS mentor_books
    WHERE mentor_books.author_id = a.mentor_id
);


-- REFLECTION:
-- The inner query uses the author_id of the current outer row.
-- Its result changes depending on which author's books
-- are being checked. Therefore it cannot produce one
-- fixed answer independently.

-- STRETCH: Compare execution plans
EXPLAIN
SELECT outer_b.title, outer_b.price
FROM books AS outer_b
WHERE outer_b.price > (
    SELECT AVG(inner_b.price)
    FROM books AS inner_b
    WHERE inner_b.author_id = outer_b.author_id
);

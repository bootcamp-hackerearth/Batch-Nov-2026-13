USE library_practice;

SELECT id, title, author_id, price
FROM books
ORDER BY author_id, id;


-- TASK 1: Correlated subquery
-- For each book, compare its price with the average price of books
-- written by the SAME author.
-- The inner query uses b.author_id from the current outer row.
SELECT
    b.id,
    b.title,
    b.author_id,
    b.price,
    (
        SELECT AVG(b2.price)
        FROM books AS b2
        WHERE b2.author_id = b.author_id
    ) AS same_author_average_price
FROM books AS b
WHERE b.price > (
    SELECT AVG(b2.price)
    FROM books AS b2
    WHERE b2.author_id = b.author_id
)
ORDER BY b.author_id, b.id;


-- TASK 2: Same question using a derived-table JOIN
-- The derived table calculates one average per author, then joins that
-- average to each book by author_id.
SELECT
    b.id,
    b.title,
    b.author_id,
    b.price,
    author_average.average_price AS same_author_average_price
FROM books AS b
INNER JOIN (
    SELECT
        author_id,
        AVG(price) AS average_price
    FROM books
    GROUP BY author_id
) AS author_average
    ON author_average.author_id = b.author_id
WHERE b.price > author_average.average_price
ORDER BY b.author_id, b.id;


-- TASK 2 CHECK: Compare the two result sets.
-- Run Task 1 and Task 2 separately and confirm the same book IDs are returned.
-- The ORDER BY clauses make the displayed order comparable.



-- TASK 3: A second correlated subquery of my own design
-- Find authors who have written more books than the average number of books
-- written by authors in the authors table.
-- The inner COUNT query is linked to the current outer author through
-- b.author_id = a.id. The average subquery also calculates each author's
-- book count, so the count being tested changes for each outer author.
SELECT
    a.id,
    a.name,
    (
        SELECT COUNT(*)
        FROM books AS b
        WHERE b.author_id = a.id
    ) AS books_written
FROM authors AS a
WHERE (
    SELECT COUNT(*)
    FROM books AS b
    WHERE b.author_id = a.id
) > (
    SELECT AVG(author_book_counts.book_count)
    FROM (
        SELECT COUNT(*) AS book_count
        FROM books
        GROUP BY author_id
    ) AS author_book_counts
)
ORDER BY a.id;


-- STRETCH: Compare execution plans with EXPLAIN.
-- EXPLAIN does not provide an elapsed-time measurement; it shows the plan.
EXPLAIN
SELECT
    b.id,
    b.title,
    b.author_id,
    b.price
FROM books AS b
WHERE b.price > (
    SELECT AVG(b2.price)
    FROM books AS b2
    WHERE b2.author_id = b.author_id
);

EXPLAIN
SELECT
    b.id,
    b.title,
    b.author_id,
    b.price
FROM books AS b
INNER JOIN (
    SELECT
        author_id,
        AVG(price) AS average_price
    FROM books
    GROUP BY author_id
) AS author_average
    ON author_average.author_id = b.author_id
WHERE b.price > author_average.average_price;


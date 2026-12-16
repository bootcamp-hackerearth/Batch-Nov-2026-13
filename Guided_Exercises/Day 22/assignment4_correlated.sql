
USE library_practice;

SELECT
    b.id,
    b.title,
    b.author_id,
    b.price
FROM books b
WHERE b.price > (
    SELECT AVG(b2.price)
    FROM books b2
    WHERE b2.author_id = b.author_id
);

SELECT
    b.id,
    b.title,
    b.author_id,
    b.price
FROM books b
INNER JOIN (
    SELECT
        author_id,
        AVG(price) AS average_price
    FROM books
    GROUP BY author_id
) AS author_avg
ON b.author_id = author_avg.author_id
WHERE b.price > author_avg.average_price;


SELECT
    a.id,
    a.name,
    (
        SELECT COUNT(*)
        FROM books b
        WHERE b.author_id = a.id
    ) AS total_books
FROM authors a
WHERE (
    SELECT COUNT(*)
    FROM books b
    WHERE b.author_id = a.id
) > (
    SELECT AVG(book_count)
    FROM (
        SELECT COUNT(*) AS book_count
        FROM books
        GROUP BY author_id
    ) AS author_counts
);


EXPLAIN
SELECT
    b.id,
    b.title,
    b.price
FROM books b
WHERE b.price > (
    SELECT AVG(b2.price)
    FROM books b2
    WHERE b2.author_id = b.author_id
);


EXPLAIN
SELECT
    b.id,
    b.title,
    b.price
FROM books b
INNER JOIN (
    SELECT
        author_id,
        AVG(price) AS average_price
    FROM books
    GROUP BY author_id
) AS author_avg
ON b.author_id = author_avg.author_id
WHERE b.price > author_avg.average_price;


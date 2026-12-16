
USE library_practice;


SELECT id, title, price
FROM books
WHERE price > (
    SELECT AVG(price)
    FROM books
);


SELECT id, title, price, author_id
FROM books
WHERE author_id IN (
    SELECT id
    FROM authors
    WHERE country = 'India'
);


SELECT
    title,
    price,
    (SELECT AVG(price) FROM books) AS average_price
FROM books;


SELECT
    author_id,
    average_price
FROM (
    SELECT
        author_id,
        AVG(price) AS average_price
    FROM books
    GROUP BY author_id
) AS author_averages
WHERE average_price > 300;

SELECT id, title, author_id
FROM books
WHERE author_id IN (
    SELECT id
    FROM authors
    WHERE country = 'India'
);


SELECT b.id, b.title, b.author_id
FROM books b
INNER JOIN authors a
ON b.author_id = a.id
WHERE a.country = 'India';

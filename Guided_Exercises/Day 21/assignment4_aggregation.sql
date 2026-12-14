
USE library_practice;

SELECT COUNT(*) AS total_books
FROM books;


SELECT AVG(rating) AS average_rating
FROM reviews;


SELECT MIN(published_year) AS earliest_year
FROM books;


SELECT MAX(published_year) AS latest_year
FROM books;


INSERT INTO reviews (book_id, rating)
SELECT id, NULL
FROM books
ORDER BY id
LIMIT 1;


SELECT COUNT(*) AS total_review_rows
FROM reviews;

SELECT COUNT(rating) AS non_null_ratings
FROM reviews;


SELECT
    a.id AS author_id,
    a.name AS author_name,
    COUNT(b.id) AS book_count,
    AVG(b.published_year) AS avg_published_year
FROM authors a
LEFT JOIN books b
    ON a.id = b.author_id
GROUP BY a.id, a.name;

SELECT
    a.id AS author_id,
    a.name AS author_name,
    COUNT(b.id) AS book_count
FROM authors a
INNER JOIN books b
    ON a.id = b.author_id
GROUP BY a.id, a.name
HAVING COUNT(b.id) > 1;


SELECT
    a.id AS author_id,
    a.name AS author_name,
    COUNT(b.id) AS book_count,
    AVG(b.published_year) AS avg_published_year
FROM authors a
INNER JOIN books b
    ON a.id = b.author_id
WHERE b.published_year > 2000
GROUP BY a.id, a.name
HAVING COUNT(b.id) >= 2
ORDER BY book_count DESC;


SELECT
    a.id AS author_id,
    a.name AS author_name,
    COUNT(DISTINCT b.id) AS book_count
FROM authors a
INNER JOIN books b
    ON a.id = b.author_id
INNER JOIN reviews r
    ON b.id = r.book_id
GROUP BY a.id, a.name
HAVING AVG(r.rating) > 4;


SELECT * FROM authors;


SELECT * FROM books;


SELECT * FROM reviews;

USE library_practice;

SELECT
    b.title AS book_title,
    r.rating AS book_rating
FROM books b
LEFT JOIN reviews r
    ON b.id = r.book_id;

SELECT COUNT(*) AS left_join_count
FROM books b
LEFT JOIN reviews r
    ON b.id = r.book_id;


SELECT
    b.id,
    b.title AS book_title
FROM books b
LEFT JOIN reviews r
    ON b.id = r.book_id
WHERE r.book_id IS NULL;

SELECT
    b.title AS book_title,
    r.rating AS book_rating
FROM reviews r
RIGHT JOIN books b
    ON r.book_id = b.id;

SELECT
    b.title AS book_title,
    r.rating AS book_rating
FROM books b
LEFT JOIN reviews r
    ON b.id = r.book_id;

SELECT
    a.name AS author_name,
    b.title AS book_title,
    r.rating AS book_rating
FROM authors a
LEFT JOIN books b
    ON a.id = b.author_id
LEFT JOIN reviews r
    ON b.id = r.book_id;



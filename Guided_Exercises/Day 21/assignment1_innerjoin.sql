USE library_practice;


SELECT
    b.title AS book_title,
    a.name AS author_name
FROM books b
INNER JOIN authors a
    ON b.author_id = a.id;


CREATE TABLE IF NOT EXISTS reviews (
    id INT AUTO_INCREMENT PRIMARY KEY,
    book_id INT NOT NULL,
    rating INT,
    FOREIGN KEY (book_id)
        REFERENCES books(id)
);

DELETE FROM reviews;



INSERT INTO reviews (book_id, rating)
SELECT id, 5
FROM books
ORDER BY id
LIMIT 1;

INSERT INTO reviews (book_id, rating)
SELECT id, 4
FROM books
ORDER BY id
LIMIT 1 OFFSET 1;

SELECT * FROM reviews;


SELECT
    a.name AS author_name,
    b.title AS book_title,
    r.rating AS book_rating
FROM authors a
INNER JOIN books b
    ON a.id = b.author_id
INNER JOIN reviews r
    ON b.id = r.book_id;


SELECT COUNT(*) AS inner_join_count
FROM authors a
INNER JOIN books b
    ON a.id = b.author_id
INNER JOIN reviews r
    ON b.id = r.book_id;


SELECT COUNT(*) AS total_book_count
FROM books;


SELECT
    b.title AS book_title,
    CASE
        WHEN EXISTS (
            SELECT 1
            FROM reviews r
            WHERE r.book_id = b.id
        )
        THEN 'Has Reviews'
        ELSE 'No Reviews'
    END AS review_status
FROM books b;

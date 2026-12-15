
-- ASSIGNMENT 1: INNER JOIN

-- TASK 1: Books and Authors
SELECT
    b.title AS book_title,
    a.author_name AS author_name
FROM books AS b
INNER JOIN authors AS a
    ON b.author_id = a.author_id;


-- TASK 2: Create Reviews table
CREATE TABLE IF NOT EXISTS reviews (
    review_id INT AUTO_INCREMENT PRIMARY KEY,
    book_id INT,
    rating INT,
    FOREIGN KEY (book_id) REFERENCES books(book_id)
);


-- Insert sample reviews only if they do not already exist
INSERT INTO reviews (book_id, rating)
SELECT b.book_id, 5
FROM books AS b
WHERE NOT EXISTS (
    SELECT 1 FROM reviews AS r WHERE r.book_id = b.book_id
)
ORDER BY b.book_id
LIMIT 3;


-- TASK 3: Three-table INNER JOIN
SELECT
    a.author_name,
    b.title,
    r.rating
FROM authors AS a
INNER JOIN books AS b
    ON a.author_id = b.author_id
INNER JOIN reviews AS r
    ON b.book_id = r.book_id;


-- Count rows from three-table JOIN
SELECT COUNT(*) AS joined_row_count
FROM authors AS a
INNER JOIN books AS b
    ON a.author_id = b.author_id
INNER JOIN reviews AS r
    ON b.book_id = r.book_id;


-- Compare with total books
SELECT COUNT(*) AS total_books
FROM books;


-- Explanation:
-- INNER JOIN displays only matching records.
-- Books without reviews are excluded.
-- Multiple reviews for one book can increase the JOIN row count.


-- STRETCH: EXISTS without GROUP BY
SELECT
    b.title AS book_title,
    CASE
        WHEN EXISTS (
            SELECT 1
            FROM reviews AS r
            WHERE r.book_id = b.book_id
        )
        THEN 'Has Reviews'
        ELSE 'No Reviews'
    END AS review_status
FROM books AS b;


-- REFLECTION:
-- Three-table INNER JOIN requires matching author,
-- book and review records.
-- Books without reviews are excluded.
-- Hence joined row count may differ from total book count.

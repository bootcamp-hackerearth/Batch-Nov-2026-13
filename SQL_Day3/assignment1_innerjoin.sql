-- ASSIGNMENT 1: INNER JOIN
USE library_practice;

-- 1. Two-table INNER JOIN: books and authors
SELECT
    b.title AS book_title,
    a.name AS author_name
FROM books AS b
INNER JOIN authors AS a
    ON b.author_id = a.id;

-- 2. Create the reviews table
CREATE TABLE IF NOT EXISTS reviews (
    id INT PRIMARY KEY AUTO_INCREMENT,
    book_id INT,
    rating INT,
    FOREIGN KEY (book_id) REFERENCES books(id)
);

-- Add sample reviews to the first two books.
-- NOT EXISTS prevents duplicate sample rows when this script is rerun.
-- Keep at least 3 books in your books table to demonstrate an unreviewed book.
INSERT INTO reviews (book_id, rating)
SELECT b.id, 5
FROM books AS b
WHERE b.id IN (
    SELECT chosen.id
    FROM (
        SELECT id FROM books ORDER BY id LIMIT 2
    ) AS chosen
)
AND NOT EXISTS (
    SELECT 1 FROM reviews AS r WHERE r.book_id = b.id
);

-- View the sample reviews
SELECT r.id AS review_id, b.title AS book_title, r.rating
FROM reviews AS r
INNER JOIN books AS b ON r.book_id = b.id;

-- 3. Three-table INNER JOIN: authors -> books -> reviews
SELECT
    a.name AS author_name,
    b.title AS book_title,
    r.rating AS review_rating
FROM authors AS a
INNER JOIN books AS b ON b.author_id = a.id
INNER JOIN reviews AS r ON r.book_id = b.id;

-- Count rows returned by the three-table INNER JOIN
SELECT COUNT(*) AS three_table_join_row_count
FROM authors AS a
INNER JOIN books AS b ON b.author_id = a.id
INNER JOIN reviews AS r ON r.book_id = b.id;

-- Count all books for comparison
SELECT COUNT(*) AS total_books_count
FROM books;

-- Explanation:
-- The three-table INNER JOIN includes only books with a matching author
-- and at least one matching review. Books with no reviews are excluded.
-- If a book has multiple reviews, it appears once per review. Therefore,
-- the join count may be lower or higher than the total number of books.

-- STRETCH: Check whether each book has any reviews, without GROUP BY
SELECT
    b.title AS book_title,
    CASE
        WHEN EXISTS (
            SELECT 1 FROM reviews AS r WHERE r.book_id = b.id
        ) THEN 'Has reviews'
        ELSE 'No reviews'
    END AS review_status
FROM books AS b;

-- REFLECTION:
-- Some books have zero reviews. INNER JOIN returns only matching rows,
-- so books without reviews are not included. Multiple reviews for one
-- book can create multiple result rows. That is why the three-table
-- join count is not necessarily equal to COUNT(*) FROM books.

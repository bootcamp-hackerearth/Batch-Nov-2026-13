
-- ASSIGNMENT 4: AGGREGATION

-- TASK 1: Whole table aggregate functions

SELECT COUNT(*) AS total_books
FROM books;

SELECT AVG(rating) AS average_rating
FROM reviews;

SELECT
    MIN(published_year) AS earliest_year,
    MAX(published_year) AS latest_year
FROM books;


-- TASK 2: COUNT(*) vs COUNT(rating)

-- Insert one NULL rating for an existing book
INSERT INTO reviews (book_id, rating)
SELECT b.book_id, NULL
FROM books AS b
WHERE NOT EXISTS (
    SELECT 1
    FROM reviews AS r
    WHERE r.book_id = b.book_id
      AND r.rating IS NULL
)
ORDER BY b.book_id
LIMIT 1;

SELECT
    COUNT(*) AS total_review_rows,
    COUNT(rating) AS non_null_ratings
FROM reviews;

-- Explanation:
-- COUNT(*) counts every row.
-- COUNT(rating) ignores NULL values.


-- TASK 3: GROUP BY author
SELECT
    a.author_name,
    COUNT(b.book_id) AS book_count,
    AVG(b.published_year) AS avg_published_year
FROM authors AS a
LEFT JOIN books AS b
    ON a.author_id = b.author_id
GROUP BY a.author_id, a.author_name;


-- TASK 4: HAVING - Authors with more than one book

-- First attempt using WHERE:
-- SELECT a.author_name, COUNT(b.book_id)
-- FROM authors AS a
-- INNER JOIN books AS b
-- ON a.author_id = b.author_id
-- WHERE COUNT(b.book_id) > 1
-- GROUP BY a.author_id, a.author_name;
--
-- Expected error:
-- Invalid use of group function

-- Correct query using HAVING:
SELECT
    a.author_name,
    COUNT(b.book_id) AS book_count
FROM authors AS a
INNER JOIN books AS b
    ON a.author_id = b.author_id
GROUP BY a.author_id, a.author_name
HAVING COUNT(b.book_id) > 1;


-- TASK 5: WHERE + GROUP BY + HAVING + ORDER BY

SELECT
    a.author_name,
    COUNT(b.book_id) AS book_count
FROM authors AS a
INNER JOIN books AS b
    ON a.author_id = b.author_id
WHERE b.published_year > 2000
GROUP BY a.author_id, a.author_name
HAVING COUNT(b.book_id) >= 2
ORDER BY book_count DESC;


-- TASK 6: STRETCH - HAVING on AVG rating
SELECT
    a.author_name,
    COUNT(r.review_id) AS review_count
FROM authors AS a
INNER JOIN books AS b
    ON a.author_id = b.author_id
INNER JOIN reviews AS r
    ON b.book_id = r.book_id
GROUP BY a.author_id, a.author_name
HAVING AVG(r.rating) > 4;


-- REFLECTION:
-- WHERE filters individual rows before grouping.
-- GROUP BY creates groups based on common values.
-- HAVING filters the grouped results.
-- ORDER BY sorts the final result.
-- Execution order:
-- WHERE -> GROUP BY -> HAVING -> ORDER BY.

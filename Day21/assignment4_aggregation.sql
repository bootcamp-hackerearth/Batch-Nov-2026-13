USE library_practice;

-- ASSIGNMENT 4: AGGREGATION, GROUP BY, AND HAVING
-- Run this file section by section in MySQL Workbench.

-- =========================================================
-- TASK 1: AGGREGATES OVER THE WHOLE TABLE
-- =========================================================

-- 1A. Total number of books.
SELECT COUNT(*) AS total_book_count
FROM books;

-- 1B. Average rating across all reviews.
-- AVG ignores NULL rating values.
SELECT AVG(rating) AS average_review_rating
FROM reviews;

-- 1C. Earliest and latest published years.
SELECT
    MIN(published_year) AS earliest_published_year,
    MAX(published_year) AS latest_published_year
FROM books;

-- 1D. Make sure at least one NULL rating exists so the
-- COUNT(*) versus COUNT(rating) difference can be demonstrated.
-- This inserts one NULL-rated review only if no such row exists.
INSERT INTO reviews (book_id, rating)
SELECT b.id, NULL
FROM books AS b
WHERE NOT EXISTS (
    SELECT 1
    FROM reviews AS r
    WHERE r.rating IS NULL
)
ORDER BY b.id
LIMIT 1;

-- COUNT(*) counts every row, including rows where rating is NULL.
-- COUNT(rating) counts only rows where rating is NOT NULL.
SELECT
    COUNT(*) AS total_review_rows,
    COUNT(rating) AS reviews_with_non_null_rating
FROM reviews;

-- Explanation:
-- The two counts differ when at least one rating is NULL.
-- COUNT(*) counts the row; COUNT(rating) ignores its NULL value.


-- =========================================================
-- TASK 2: GROUP BY AND HAVING
-- =========================================================

-- 2A. Per-author book count and average publication year.
-- LEFT JOIN also shows authors who do not have any books.
SELECT
    a.id AS author_id,
    a.name AS author_name,
    COUNT(b.id) AS book_count,
    AVG(b.published_year) AS avg_published_year
FROM authors AS a
LEFT JOIN books AS b
    ON b.author_id = a.id
GROUP BY a.id, a.name
ORDER BY a.name;

-- 2B. First attempt: this is intentionally incorrect.
-- MySQL error:
-- Error Code: 1111. Invalid use of group function
-- Reason: aggregate functions such as COUNT() cannot be used in WHERE.
-- Run the following statement separately to see the error.
-- SELECT a.id, a.name, COUNT(b.id) AS book_count
-- FROM authors AS a
-- LEFT JOIN books AS b ON b.author_id = a.id
-- WHERE COUNT(b.id) > 1
-- GROUP BY a.id, a.name;

-- Correct version: use HAVING to filter grouped results.
SELECT
    a.id AS author_id,
    a.name AS author_name,
    COUNT(b.id) AS book_count
FROM authors AS a
LEFT JOIN books AS b
    ON b.author_id = a.id
GROUP BY a.id, a.name
HAVING COUNT(b.id) > 1
ORDER BY book_count DESC;


-- 2C. WHERE + GROUP BY + HAVING + ORDER BY.
-- Keep only books published after 2000,
-- group the qualifying books by author,
-- keep authors with at least 2 qualifying books,
-- then sort by book_count descending.
SELECT
    a.id AS author_id,
    a.name AS author_name,
    COUNT(b.id) AS book_count
FROM authors AS a
INNER JOIN books AS b
    ON b.author_id = a.id
WHERE b.published_year > 2000
GROUP BY a.id, a.name
HAVING COUNT(b.id) >= 2
ORDER BY book_count DESC, a.name ASC;


-- =========================================================
-- STRETCH: HAVING WITH AN AGGREGATE NOT IN SELECT
-- =========================================================

-- SELECT shows the book count, but HAVING filters by
-- the average review rating (a different aggregate).
SELECT
    a.id AS author_id,
    a.name AS author_name,
    COUNT(DISTINCT b.id) AS book_count
FROM authors AS a
INNER JOIN books AS b
    ON b.author_id = a.id
INNER JOIN reviews AS r
    ON r.book_id = b.id
GROUP BY a.id, a.name
HAVING AVG(r.rating) > 4
ORDER BY book_count DESC;


-- =========================================================
-- REFLECTION: LOGICAL QUERY PROCESSING ORDER
-- =========================================================
-- 1. WHERE filters individual book rows before grouping;
--    only books published after 2000 remain.
-- 2. GROUP BY collects the remaining rows for each author.
-- 3. HAVING filters those author groups, keeping groups
--    with at least 2 qualifying books.
-- 4. ORDER BY sorts the final author groups by book_count
--    from highest to lowest.
--
-- Note: MySQL's logical processing order also includes
-- FROM/JOIN before WHERE, and SELECT after HAVING.

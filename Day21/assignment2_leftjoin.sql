-- ASSIGNMENT 2: LEFT JOIN - FINDING WHAT'S MISSING
USE library_practice;

-- 1. Every book, reviewed or not
SELECT b.id AS book_id, b.title AS book_title,
       r.id AS review_id, r.rating AS review_rating
FROM books AS b
LEFT JOIN reviews AS r ON r.book_id = b.id
ORDER BY b.id, r.id;

-- Compare LEFT JOIN row count with INNER JOIN row count
SELECT COUNT(*) AS left_join_row_count
FROM books AS b
LEFT JOIN reviews AS r ON r.book_id = b.id;

SELECT COUNT(*) AS inner_join_row_count
FROM books AS b
INNER JOIN reviews AS r ON r.book_id = b.id;

-- Explanation:
-- LEFT JOIN keeps books even when they have no review (review columns are NULL).
-- Books with multiple reviews appear multiple times. Therefore, the LEFT JOIN
-- count is at least the INNER JOIN count, but is not necessarily equal to books count.

-- 2. ONLY books with zero reviews
SELECT b.id AS book_id, b.title AS book_title
FROM books AS b
LEFT JOIN reviews AS r ON r.book_id = b.id
WHERE r.id IS NULL
ORDER BY b.id;

-- 3A. RIGHT JOIN: preserve every book
SELECT b.id AS book_id, b.title AS book_title,
       r.id AS review_id, r.rating AS review_rating
FROM reviews AS r
RIGHT JOIN books AS b ON r.book_id = b.id
ORDER BY b.id, r.id;

-- 3B. Equivalent LEFT JOIN with table order swapped
SELECT b.id AS book_id, b.title AS book_title,
       r.id AS review_id, r.rating AS review_rating
FROM books AS b
LEFT JOIN reviews AS r ON r.book_id = b.id
ORDER BY b.id, r.id;

-- Confirmation: Both queries preserve every book and return matching review
-- information, so their result sets are equivalent.

-- STRETCH: Every author, including authors with no books or no reviewed books
SELECT a.id AS author_id, a.name AS author_name,
       b.id AS book_id, b.title AS book_title,
       r.id AS review_id, r.rating AS review_rating
FROM authors AS a
LEFT JOIN books AS b ON b.author_id = a.id
LEFT JOIN reviews AS r ON r.book_id = b.id
ORDER BY a.id, b.id, r.id;

-- REFLECTION:
-- Question: Which books have never received a review?
-- INNER JOIN cannot show these books because it removes rows with no matching
-- review. The LEFT JOIN + WHERE r.id IS NULL query in section 2 answers this.

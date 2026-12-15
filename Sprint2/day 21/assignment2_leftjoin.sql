
-- ASSIGNMENT 2: LEFT JOIN AND RIGHT JOIN

-- TASK 1: LEFT JOIN - Display every book, including books without reviews
SELECT
    b.title AS book_title,
    r.rating AS review_rating
FROM books AS b
LEFT JOIN reviews AS r
    ON b.book_id = r.book_id;


-- TASK 2: Compare LEFT JOIN row count with INNER JOIN
SELECT COUNT(*) AS left_join_count
FROM books AS b
LEFT JOIN reviews AS r
    ON b.book_id = r.book_id;

SELECT COUNT(*) AS inner_join_count
FROM books AS b
INNER JOIN reviews AS r
    ON b.book_id = r.book_id;

-- Explanation:
-- LEFT JOIN preserves all books, even without reviews.
-- INNER JOIN returns only books with matching reviews.
-- Therefore LEFT JOIN includes more rows here.


-- TASK 3: Find books without reviews
SELECT
    b.title AS book_title
FROM books AS b
LEFT JOIN reviews AS r
    ON b.book_id = r.book_id
WHERE r.review_id IS NULL;


-- TASK 4: RIGHT JOIN
SELECT
    b.title AS book_title,
    r.rating AS review_rating
FROM reviews AS r
RIGHT JOIN books AS b
    ON r.book_id = b.book_id;


-- Equivalent LEFT JOIN with swapped table order
SELECT
    b.title AS book_title,
    r.rating AS review_rating
FROM books AS b
LEFT JOIN reviews AS r
    ON b.book_id = r.book_id;


-- TASK 5: STRETCH - Display every author, including authors
-- without books and books without reviews
SELECT
    a.author_name,
    b.title AS book_title,
    r.rating AS review_rating
FROM authors AS a
LEFT JOIN books AS b
    ON a.author_id = b.author_id
LEFT JOIN reviews AS r
    ON b.book_id = r.book_id;


-- REFLECTION:
-- INNER JOIN cannot show books without reviews.
-- LEFT JOIN displays all books from the left table.
-- RIGHT JOIN displays all books from the right table.
-- LEFT JOIN with IS NULL identifies books without reviews.
-- RIGHT JOIN and swapped LEFT JOIN return equivalent results.

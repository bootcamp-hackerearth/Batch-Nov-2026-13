USE library_practice;

-- Add price column if it does not exist
ALTER TABLE books ADD COLUMN price DECIMAL(10,2) DEFAULT 100.00;

-- 1. Single-row UPDATE
-- Before
SELECT * FROM books WHERE isbn = 'ISBN-DAY20-001';

UPDATE books
SET price = 150.00
WHERE isbn = 'ISBN-DAY20-001';

-- After
SELECT * FROM books WHERE isbn = 'ISBN-DAY20-001';


-- 2. Multi-column UPDATE
-- Before
SELECT * FROM books WHERE isbn = 'ISBN-DAY20-002';

UPDATE books
SET price = 200.00,
    status = 'available'
WHERE isbn = 'ISBN-DAY20-002';

-- After
SELECT * FROM books WHERE isbn = 'ISBN-DAY20-002';


-- 3. Batch UPDATE
-- Before
SELECT * FROM books WHERE published_year < 1950;

UPDATE books
SET price = price + 10
WHERE published_year < 1950;

-- After
SELECT * FROM books WHERE published_year < 1950;


-- 4. Unsafe UPDATE demonstration on a COPY table
CREATE TABLE books_update_safety_copy LIKE books;

INSERT INTO books_update_safety_copy
SELECT * FROM books;

START TRANSACTION;

SELECT * FROM books_update_safety_copy;

UPDATE books_update_safety_copy
SET price = 999
WHERE 1 = 1;

SELECT * FROM books_update_safety_copy;

ROLLBACK;

-- Verify rollback
SELECT * FROM books_update_safety_copy;


-- 5. DELETE selected book
-- Before
SELECT * FROM books WHERE isbn = 'ISBN-DAY20-005';

DELETE FROM books
WHERE isbn = 'ISBN-DAY20-005';

-- After
SELECT * FROM books WHERE isbn = 'ISBN-DAY20-005';


-- 6. Attempt to delete parent author
-- Before
SELECT * FROM authors WHERE author_name = 'George Orwell';

SELECT * FROM books
WHERE author_id = (
    SELECT author_id FROM authors
    WHERE author_name = 'George Orwell'
);

-- Expected: Foreign key RESTRICT prevents deletion
DELETE FROM authors
WHERE author_name = 'George Orwell';

-- Confirm child rows remain
SELECT * FROM books
WHERE author_id = (
    SELECT author_id FROM authors
    WHERE author_name = 'George Orwell'
);


-- 7. Stretch: CASE expression
SELECT title, published_year,
CASE
    WHEN published_year >= 2020 THEN 'Recent'
    WHEN published_year >= 2000 THEN 'Modern'
    ELSE 'Classic'
END AS book_category
FROM books;


-- Reflection:
-- SELECT before UPDATE or DELETE helps verify the exact rows.
-- It prevents accidental modification or deletion of unwanted data.
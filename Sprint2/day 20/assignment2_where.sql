USE library_practice;

-- 1. Comparison operator
SELECT * FROM books
WHERE published_year > 2015;

-- 2. BETWEEN
SELECT * FROM books
WHERE published_year BETWEEN 2000 AND 2025;

-- 3. IN
SELECT * FROM books
WHERE author_id IN (1, 2, 3);

-- 4. LIKE - titles starting with A
SELECT * FROM books
WHERE title LIKE 'A%';

-- 5. NULL handling - incorrect method
SELECT * FROM books
WHERE publisher = NULL;

-- 6. Correct NULL handling
SELECT * FROM books
WHERE publisher IS NULL;

-- 7. Combined AND / OR with parentheses
SELECT * FROM books
WHERE published_year > 2000
AND (status = 'available' OR status = 'unrated');

-- Reflection:
-- Python-la filter conditions use pannuvom.
-- SQL WHERE clause database-la matching rows mattum retrieve pannum.
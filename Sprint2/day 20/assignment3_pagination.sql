USE library_practice;

-- 1. Sorting: published_year DESC, title ASC
SELECT *
FROM books
ORDER BY published_year DESC, title ASC;

-- 2. Page 1: 2 records
SELECT *
FROM books
ORDER BY book_id
LIMIT 2 OFFSET 0;

-- 3. Page 2: 2 records
SELECT *
FROM books
ORDER BY book_id
LIMIT 2 OFFSET 2;

-- 4. Page 3: 2 records
SELECT *
FROM books
ORDER BY book_id
LIMIT 2 OFFSET 4;

-- 5. Filter + Sorting + Pagination
SELECT *
FROM books
WHERE published_year > 2015
ORDER BY published_year DESC
LIMIT 3 OFFSET 0;

-- 6. Stretch: Additional tie-breaker
SELECT *
FROM books
ORDER BY published_year DESC, title ASC, book_id ASC;

-- Reflection:
-- Page 3 with 4 records per page:
-- OFFSET = (page number - 1) * records per page
-- OFFSET = (3 - 1) * 4 = 8
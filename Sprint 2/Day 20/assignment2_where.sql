
USE library_practice;



SELECT *
FROM books
WHERE published_year > 2015;



SELECT *
FROM books
WHERE published_year BETWEEN 1980 AND 2023;



SELECT *
FROM books
WHERE author_id IN (1, 2, 3);

SELECT *
FROM books
WHERE title LIKE 'H%';

ALTER TABLE books
ADD COLUMN description VARCHAR(255) NULL;



UPDATE books
SET description = NULL
WHERE id IN (1, 2);


SELECT *
FROM books
WHERE description = NULL;


SELECT *
FROM books
WHERE description IS NULL;

SELECT *
FROM books
WHERE (published_year > 2000 AND author_id = 2)
   OR author_id = 3;


SELECT *
FROM books
WHERE published_year BETWEEN 1990 AND 2025
AND author_id IN (2, 3)
AND (title LIKE 'H%' OR title LIKE 'T%');

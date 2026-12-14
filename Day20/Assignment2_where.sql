
USE library_practice;

SELECT id, title, published_year, isbn, author_id, rating
FROM books
WHERE published_year > 2015;


SELECT id, title, published_year, isbn, author_id, rating
FROM books
WHERE published_year BETWEEN 1990 AND 2010;


SELECT id, title, published_year, isbn, author_id, rating
FROM books
WHERE author_id IN (1, 2, 4);


SELECT id, title, published_year, isbn, author_id, rating
FROM books
WHERE title LIKE 'H%';


ALTER TABLE books
ADD COLUMN description VARCHAR(200) NULL;


UPDATE books
SET description = NULL
WHERE description IS NULL;


SELECT id, title, description
FROM books
WHERE description = NULL;


SELECT id, title, description
FROM books
WHERE description IS NULL;


SELECT id, title, published_year, author_id, rating
FROM books
WHERE published_year > 2000
AND (author_id = 1 OR author_id = 4);


SELECT id, title, published_year, author_id, rating
FROM books
WHERE published_year BETWEEN 1990 AND 2020
AND author_id IN (1, 2, 4)
AND (title LIKE 'H%' OR title LIKE 'M%');

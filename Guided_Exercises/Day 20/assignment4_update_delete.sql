
USE library_practice;

SELECT * FROM books
WHERE id = 1;

UPDATE books
SET published_year = 1983
WHERE id = 1;


SELECT * FROM books
WHERE id = 1;

SELECT * FROM books
WHERE id = 2;


UPDATE books
SET title = 'The Guide - Updated',
    published_year = 1960
WHERE id = 2;



SELECT * FROM books
WHERE id = 2;

SELECT * FROM books
WHERE published_year < 2000;


UPDATE books
SET description = 'Classic book'
WHERE published_year < 2000;


SELECT * FROM books
WHERE description = 'Classic book';



ALTER TABLE books
ADD COLUMN status VARCHAR(20);

UPDATE books
SET status = CASE
    WHEN published_year < 2000 THEN 'classic'
    ELSE 'modern'
END;

SELECT id, title, published_year, status
FROM books;


SELECT *
FROM books
WHERE id = 5;



DELETE FROM books
WHERE id = 5;



SELECT *
FROM books
WHERE id = 5;



SELECT *
FROM authors
WHERE id = 1;

SELECT *
FROM books
WHERE author_id = 1;



DELETE FROM authors
WHERE id = 1;


SELECT *
FROM authors
WHERE id = 1;



SELECT *
FROM books
WHERE author_id = 1;


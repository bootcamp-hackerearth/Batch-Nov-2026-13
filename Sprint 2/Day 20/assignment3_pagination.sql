
USE library_practice;

SELECT *
FROM books
ORDER BY published_year DESC, title ASC;

SELECT *
FROM books
ORDER BY id
LIMIT 2 OFFSET 0;

SELECT *
FROM books
ORDER BY id
LIMIT 2 OFFSET 2;


SELECT *
FROM books
ORDER BY id
LIMIT 2 OFFSET 4;


SELECT *
FROM books
WHERE published_year > 2015
ORDER BY published_year DESC, id ASC
LIMIT 3 OFFSET 0;


SELECT *
FROM books
ORDER BY published_year DESC, id ASC
LIMIT 2 OFFSET 2;

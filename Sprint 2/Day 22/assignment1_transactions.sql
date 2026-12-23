
USE library_practice;

START TRANSACTION;

INSERT INTO authors (name, country)
VALUES ('Robert Martin', 'USA');

SET @new_author_id = LAST_INSERT_ID();

INSERT INTO books (title, published_year, isbn, author_id, price)
VALUES ('Clean Code', 2008, '9780132350884', @new_author_id, 550.00);

SELECT * FROM authors WHERE id = @new_author_id;

SELECT * FROM books WHERE author_id = @new_author_id;



COMMIT;

SELECT id, title, price FROM books;

START TRANSACTION;

UPDATE books
SET price = price + 100
WHERE price > 0;

SELECT id, title, price FROM books;


ROLLBACK;

SELECT id, title, price FROM books;


START TRANSACTION;

INSERT INTO authors (name, country)
VALUES ('Transaction Test Author', 'India');

SET @test_author_id = LAST_INSERT_ID();

INSERT INTO books (title, published_year, isbn, author_id, price)
VALUES ('Transaction Test Book 1', 2020,
'9781111111111', @test_author_id, 200.00);

INSERT INTO books (title, published_year, isbn, author_id, price)
VALUES ('Transaction Test Book 2', 2021,
'9781111111111', @test_author_id, 250.00);

ROLLBACK;

SELECT * FROM authors
WHERE name = 'Transaction Test Author';

SELECT * FROM books
WHERE isbn = '9781111111111'
AND author_id = @test_author_id;

USE library_practice;

-- TASK 1: INSERT AN AUTHOR AND THEIR FIRST BOOK, THEN COMMIT

START TRANSACTION;

INSERT INTO authors (name, country)
VALUES ('Transaction Test Author', 'India');

-- Save the automatically generated author ID.
SET @new_author_id = LAST_INSERT_ID();

INSERT INTO books
    (title, published_year, isbn, author_id, rating, status, publisher)
VALUES
    ('Transaction Test Book', 2026, 'TXN-2026-001',
     @new_author_id, 5.00, 'unrated', 'Practice Publisher');

-- Verify BOTH inserts while the transaction is still open.
SELECT id, name, country
FROM authors
WHERE id = @new_author_id;

SELECT id, title, published_year, isbn, author_id, rating, status, publisher
FROM books
WHERE isbn = 'TXN-2026-001';

COMMIT;

SELECT a.id AS author_id, a.name, b.id AS book_id, b.title, b.isbn
FROM authors AS a
JOIN books AS b ON b.author_id = a.id
WHERE b.isbn = 'TXN-2026-001';

-- TASK 2: UPDATE SEVERAL ROWS, VERIFY, THEN ROLLBACK

SELECT id, title, status
FROM books
ORDER BY id;

START TRANSACTION;

UPDATE books
SET status = 'txn_test'
WHERE id IS NOT NULL;

SELECT id, title, status
FROM books
ORDER BY id;

ROLLBACK;

SELECT id, title, status
FROM books
ORDER BY id;


START TRANSACTION;

INSERT INTO authors (name, country)
VALUES ('Stretch Rollback Author', 'India');

SET @stretch_author_id = LAST_INSERT_ID();

INSERT INTO books
    (title, published_year, isbn, author_id, rating, status, publisher)
VALUES
    ('Stretch Rollback Book', 2026, 'TXN-STRETCH-001',
     @stretch_author_id, 5.00, 'unrated', 'Practice Publisher');

-- Third INSERT: deliberately fails because this ISBN is already used above.
INSERT INTO books
    (title, published_year, isbn, author_id, rating, status, publisher)
VALUES
    ('Duplicate ISBN Test Book', 2026, 'TXN-STRETCH-001',
     @stretch_author_id, 4.00, 'unrated', 'Practice Publisher');


USE library_practice;

-- TASK 1 & 2: INSERT TWO BOOKS, FAIL ON THIRD, RECOVER

START TRANSACTION;

-- Insert Book 1.
-- Use an ISBN that is not already present in your books table.
INSERT INTO books
    (title, published_year, isbn, author_id, rating, status, publisher)
VALUES
    ('Savepoint Book One', 2026, 'SP-2026-001',
     (SELECT id FROM authors ORDER BY id LIMIT 1), 5.00, 'unrated', 'Practice Publisher');

SAVEPOINT after_book_one;

-- Insert Book 2.
INSERT INTO books
    (title, published_year, isbn, author_id, rating, status, publisher)
VALUES
    ('Savepoint Book Two', 2026, 'SP-2026-002',
     (SELECT id FROM authors ORDER BY id LIMIT 1), 4.50, 'unrated', 'Practice Publisher');

SAVEPOINT after_book_two;

INSERT INTO books
    (title, published_year, isbn, author_id, rating, status, publisher)
VALUES
    ('Savepoint Book Three - Deliberate Failure', 2026, 'SP-2026-002',
     (SELECT id FROM authors ORDER BY id LIMIT 1), 3.00, 'unrated', 'Practice Publisher');

-- After the duplicate ISBN error, run the following statement:
ROLLBACK TO SAVEPOINT after_book_two;

-- The first two inserts still exist in the open transaction.
SELECT id, title, isbn, author_id
FROM books
WHERE isbn IN ('SP-2026-001', 'SP-2026-002')
ORDER BY isbn;

-- Now retry the third insert with a corrected, unique ISBN.
INSERT INTO books
    (title, published_year, isbn, author_id, rating, status, publisher)
VALUES
    ('Savepoint Book Three', 2026, 'SP-2026-003',
     (SELECT id FROM authors ORDER BY id LIMIT 1), 5.00, 'unrated', 'Practice Publisher');

SAVEPOINT after_book_three;

-- Verify all three books inside the transaction.
SELECT id, title, isbn, author_id
FROM books
WHERE isbn IN ('SP-2026-001', 'SP-2026-002', 'SP-2026-003')
ORDER BY isbn;

COMMIT;

SELECT id, title, isbn, author_id
FROM books
WHERE isbn IN ('SP-2026-001', 'SP-2026-002', 'SP-2026-003')
ORDER BY isbn;

-- STRETCH: LAYERED SAVEPOINTS; ROLL BACK TO THE FIRST ONE

START TRANSACTION;

INSERT INTO books
    (title, published_year, isbn, author_id, rating, status, publisher)
VALUES
    ('Layered Savepoint Book One', 2026, 'SP-STRETCH-001',
     (SELECT id FROM authors ORDER BY id LIMIT 1), 5.00, 'unrated', 'Practice Publisher');

SAVEPOINT first_savepoint;

INSERT INTO books
    (title, published_year, isbn, author_id, rating, status, publisher)
VALUES
    ('Layered Savepoint Book Two', 2026, 'SP-STRETCH-002',
     (SELECT id FROM authors ORDER BY id LIMIT 1), 4.00, 'unrated', 'Practice Publisher');

SAVEPOINT second_savepoint;

INSERT INTO books
    (title, published_year, isbn, author_id, rating, status, publisher)
VALUES
    ('Layered Savepoint Book Three', 2026, 'SP-STRETCH-003',
     (SELECT id FROM authors ORDER BY id LIMIT 1), 3.00, 'unrated', 'Practice Publisher');

SAVEPOINT third_savepoint;

ROLLBACK TO SAVEPOINT first_savepoint

SELECT id, title, isbn
FROM books
WHERE isbn IN ('SP-STRETCH-001', 'SP-STRETCH-002', 'SP-STRETCH-003')
ORDER BY isbn;

COMMIT;

SELECT id, title, isbn
FROM books
WHERE isbn IN ('SP-STRETCH-001', 'SP-STRETCH-002', 'SP-STRETCH-003')
ORDER BY isbn;


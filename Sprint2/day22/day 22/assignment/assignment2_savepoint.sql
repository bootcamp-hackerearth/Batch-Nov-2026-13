
USE library_practice;

START TRANSACTION;

-- BOOK 1
INSERT INTO books
(title, isbn, published_year, status, author_id, publisher, price)
VALUES
('Day22 Savepoint Book 1', 'DAY22-SP-001', 2026,
 'available', 1, 'UST Practice', 150.00);

SAVEPOINT after_book1;

-- BOOK 2
INSERT INTO books
(title, isbn, published_year, status, author_id, publisher, price)
VALUES
('Day22 Savepoint Book 2', 'DAY22-SP-002', 2026,
 'available', 2, 'UST Practice', 180.00);

SAVEPOINT after_book2;

-- BOOK 3: DELIBERATE FAILURE
-- Duplicate ISBN causes a UNIQUE constraint error.
INSERT INTO books
(title, isbn, published_year, status, author_id, publisher, price)
VALUES
('Day22 Failed Book', 'ISBN001', 2026,
 'available', 1, 'UST Practice', 200.00);

-- Expected error: Duplicate entry for ISBN001

-- Recover to the second savepoint
ROLLBACK TO SAVEPOINT after_book2;

-- Retry corrected third book
INSERT INTO books
(title, isbn, published_year, status, author_id, publisher, price)
VALUES
('Day22 Savepoint Book 3', 'DAY22-SP-003', 2026,
 'available', 3, 'UST Practice', 220.00);

-- Verify all three
SELECT * FROM books
WHERE isbn IN (
    'DAY22-SP-001',
    'DAY22-SP-002',
    'DAY22-SP-003'
);

COMMIT;

-- REFLECTION:
-- ROLLBACK removes the entire transaction.
-- ROLLBACK TO SAVEPOINT removes only changes after that
-- savepoint. Books 1 and 2 survive and remain staged.
-- COMMIT finally saves all three books.


USE library_db;

-- Step 1: Check the number of loans before transaction
SELECT COUNT(*) AS loans_before
FROM loans;

-- Step 2: Start transaction
START TRANSACTION;

-- Step 3: Insert one valid loan
INSERT INTO loans
(book_id, member_id, loan_date, return_date)
VALUES
(1, 2, '2026-12-15', NULL);

-- Step 4: Force an error using a duplicate ISBN
-- This statement should fail because ISBN1001 already exists.
INSERT INTO books
(title, author, isbn, published_year)
VALUES
('Duplicate Book', 'Test Author', 'ISBN1001', 2024);

-- Step 5: Execute this separately after the error
ROLLBACK;

-- Step 6: Verify that the loan count is unchanged
SELECT COUNT(*) AS loans_after
FROM loans;

-- Step 7: Check the loan records
SELECT * FROM loans;

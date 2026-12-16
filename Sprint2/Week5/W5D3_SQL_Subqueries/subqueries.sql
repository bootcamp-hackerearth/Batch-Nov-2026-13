
-- W5D3: Subqueries and Correlated Subqueries
-- Database: library_db

USE library_db;

-- 1. SCALAR SUBQUERY
-- Find books borrowed more times than the average borrowing count
-- per book.

SELECT
    b.book_id,
    b.title,
    (
        SELECT COUNT(*)
        FROM loans AS l
        WHERE l.book_id = b.book_id
    ) AS total_borrowed
FROM books AS b
WHERE (
    SELECT COUNT(*)
    FROM loans AS l
    WHERE l.book_id = b.book_id
) > (
    SELECT AVG(book_loan_count)
    FROM (
        SELECT COUNT(*) AS book_loan_count
        FROM loans
        GROUP BY book_id
    ) AS loan_counts
);


-- 2. EXISTS
-- Find members who currently have an active borrowed book.

SELECT
    m.member_id,
    m.member_name,
    m.email
FROM members AS m
WHERE EXISTS (
    SELECT 1
    FROM loans AS l
    WHERE l.member_id = m.member_id
      AND l.status = 'BORROWED'
);


-- 3. CORRELATED SUBQUERY
-- Find the latest loan record for each member.

SELECT
    m.member_id,
    m.member_name,
    l.loan_id,
    l.book_id,
    l.loan_date,
    l.status
FROM members AS m
INNER JOIN loans AS l
    ON l.member_id = m.member_id
WHERE l.loan_date = (
    SELECT MAX(l2.loan_date)
    FROM loans AS l2
    WHERE l2.member_id = m.member_id
);


-- 4. CTE (WITH)
-- Show members and their total number of loans.

WITH member_loan_counts AS (
    SELECT
        member_id,
        COUNT(*) AS total_loans
    FROM loans
    GROUP BY member_id
)
SELECT
    m.member_id,
    m.member_name,
    COALESCE(c.total_loans, 0) AS total_loans
FROM members AS m
LEFT JOIN member_loan_counts AS c
    ON m.member_id = c.member_id;


-- 5. CTE (WITH)
-- Show books whose loan count is greater than the average loan count.

WITH book_loan_counts AS (
    SELECT
        b.book_id,
        b.title,
        COUNT(l.loan_id) AS total_loans
    FROM books AS b
    LEFT JOIN loans AS l
        ON b.book_id = l.book_id
    GROUP BY b.book_id, b.title
),
average_loans AS (
    SELECT AVG(total_loans) AS avg_loans
    FROM book_loan_counts
)
SELECT
    blc.book_id,
    blc.title,
    blc.total_loans
FROM book_loan_counts AS blc
CROSS JOIN average_loans AS a
WHERE blc.total_loans > a.avg_loans;

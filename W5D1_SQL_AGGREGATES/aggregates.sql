
USE library_db;

-- Query 1: Count all books
SELECT COUNT(*) AS total_books
FROM books;

-- Query 2: Count all members
SELECT COUNT(*) AS total_members
FROM members;

-- Query 3: Count all loan records
SELECT COUNT(*) AS total_loans
FROM loans;

-- Query 4: Count books that have been borrowed
SELECT COUNT(DISTINCT book_id) AS books_borrowed
FROM loans;

-- Query 5: Count loans that have been returned
SELECT COUNT(return_date) AS returned_loans
FROM loans;

-- Query 6: Calculate the average number of days
-- taken to return books
SELECT AVG(DATEDIFF(return_date, loan_date)) AS avg_loan_days
FROM loans
WHERE return_date IS NOT NULL;

-- Query 7: Count books written by each author
SELECT
    author,
    COUNT(*) AS total_books
FROM books
GROUP BY author;

-- Query 8: Find members who have borrowed at least one book
SELECT
    members.member_id,
    members.member_name,
    COUNT(loans.loan_id) AS total_loans
FROM members
INNER JOIN loans
    ON members.member_id = loans.member_id
GROUP BY members.member_id, members.member_name
HAVING COUNT(loans.loan_id) >= 1;

-- Query 9: Classify loans based on a 14-day loan period.
-- This exercise assumes a book is due 14 days after loan_date.
SELECT
    loan_id,
    loan_date,
    return_date,
    CASE
        WHEN return_date IS NOT NULL
             AND return_date <= DATE_ADD(loan_date, INTERVAL 14 DAY)
            THEN 'Returned on time'
        WHEN return_date IS NOT NULL
             AND return_date > DATE_ADD(loan_date, INTERVAL 14 DAY)
            THEN 'Returned late'
        WHEN return_date IS NULL
             AND CURDATE() > DATE_ADD(loan_date, INTERVAL 14 DAY)
            THEN 'Overdue'
        ELSE 'Not yet due'
    END AS loan_status
FROM loans;

-- Query 10: Count loans by their current status
-- using the same assumed 14-day loan period.
SELECT
    CASE
        WHEN return_date IS NOT NULL
             AND return_date <= DATE_ADD(loan_date, INTERVAL 14 DAY)
            THEN 'Returned on time'
        WHEN return_date IS NOT NULL
             AND return_date > DATE_ADD(loan_date, INTERVAL 14 DAY)
            THEN 'Returned late'
        WHEN return_date IS NULL
             AND CURDATE() > DATE_ADD(loan_date, INTERVAL 14 DAY)
            THEN 'Overdue'
        ELSE 'Not yet due'
    END AS loan_status,
    COUNT(*) AS total_loans
FROM loans
GROUP BY loan_status;

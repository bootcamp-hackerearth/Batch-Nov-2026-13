
USE library_db;

-- Query 1: Find books borrowed more than the average
-- borrowing count across all books.

SELECT
    b.book_id,
    b.title,
    COUNT(l.loan_id) AS total_borrowed
FROM books b
LEFT JOIN loans l
    ON b.book_id = l.book_id
GROUP BY b.book_id, b.title
HAVING COUNT(l.loan_id) > (
    SELECT AVG(book_loan_count)
    FROM (
        SELECT
            COUNT(l2.loan_id) AS book_loan_count
        FROM books b2
        LEFT JOIN loans l2
            ON b2.book_id = l2.book_id
        GROUP BY b2.book_id
    ) AS average_counts
);



-- Query 2: Find members who currently have an active loan

SELECT
    m.member_id,
    m.member_name
FROM members m
WHERE EXISTS (
    SELECT 1
    FROM loans l
    WHERE l.member_id = m.member_id
      AND l.return_date IS NULL
);



-- Query 3: Find the latest loan for each member

SELECT
    l.loan_id,
    l.member_id,
    m.member_name,
    l.book_id,
    l.loan_date,
    l.return_date
FROM loans l
INNER JOIN members m
    ON l.member_id = m.member_id
WHERE l.loan_date = (
    SELECT MAX(l2.loan_date)
    FROM loans l2
    WHERE l2.member_id = l.member_id
);

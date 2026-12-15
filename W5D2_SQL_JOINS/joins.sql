
USE library_db;

-- Query 1: Display each loan with member and book details
SELECT
    loans.loan_id,
    members.member_name,
    books.title,
    books.author,
    loans.loan_date,
    loans.return_date
FROM loans
INNER JOIN members
    ON loans.member_id = members.member_id
INNER JOIN books
    ON loans.book_id = books.book_id;
